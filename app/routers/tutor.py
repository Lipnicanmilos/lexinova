"""AI tútor s pamäťou (/tutor) — API.

- `GET  /api/v1/tutor/state`                  — prístup, profil, rozbehnutá relácia, zostatok správ
- `POST /api/v1/tutor/sessions`               — nová relácia (staršie nezhrnuté najprv zhrnie), pozdrav tútora
- `POST /api/v1/tutor/sessions/{id}/messages` — správa používateľa → odpoveď tútora
- `POST /api/v1/tutor/sessions/{id}/messages/stream` — to isté po vetách (SSE), nech Lexi začne hovoriť skôr
- `POST /api/v1/tutor/sessions/{id}/end`      — zhrnutie relácie do pamäte + nové slovíčka do sady
- `POST /api/v1/tutor/transcribe`             — nahrávka reči → text a rozpoznaný jazyk (Whisper)
- `POST /api/v1/tutor/speak`                  — veta → MP3 ľudským hlasom (Google), ak je zapnutý
- `DELETE /api/v1/tutor/memory`               — zabudni všetko (profil, relácie, spomienky)

Relácia môže bežať nad vlastnou sadou (`category_id` pri štarte): vybrané
slovíčka sa uložia ako riadok `role="focus"` v `tutor_messages` — patria
k relácii, netreba na ne nový stĺpec ani migráciu. Do histórie sa nepočítajú.

Prístup: PLUS alebo admin, nikdy pseudonymný (žiacky) účet — žiaci môžu byť
deti a tútor si o človeku ukladá osobné údaje. Rozhovor ide zo spoločnej
(bezplatnej) kvóty Gemini, preto má každý používateľ denný strop správ a relácia
vlastný strop.
"""
import asyncio
import json
import os
import time as clock
from datetime import datetime, time
from typing import List, Optional, Tuple

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import Response, StreamingResponse
from sqlalchemy import or_
from sqlalchemy.exc import OperationalError, ProgrammingError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.category import Category
from app.models.tutor import TutorMemory, TutorMessage, TutorProfile, TutorSession
from app.models.user import User
from app.models.word import KnowledgeLevel, Word
from app.routers.ai_chat import _pick_words, _word_rows
from app.schemas.tutor import (
    TutorEndResponse,
    TutorMessageRequest,
    TutorMessageResponse,
    TutorSpeakRequest,
    TutorStartRequest,
    TutorStartResponse,
)
from app.services import tutor_service as svc
from app.services import voice_service
from app.services.ai_category_service import GeminiRateLimited
from app.services.runtime import ADMIN_EMAILS, limiter, logger
from app.services.session_auth import get_authenticated_user
from app.services.word_dedupe import headword_key, merge_translations
from app.utils import utcnow

router = APIRouter(prefix="/api/v1/tutor", tags=["tutor"])

TUTOR_DAILY_MESSAGES_DEFAULT = 100
# Strop na súhrn zabudnutej relácie pri štarte — pozdrav naň čaká.
LAZY_SUMMARY_TIMEOUT_S = 20
# Hľadanie v starších spomienkach smie odpoveď zdržať najviac toľkoto; profil
# a posledné súhrny idú do pokynov aj bez neho.
MEMORY_SEARCH_TIMEOUT_S = 1.2
# „Yes, I do." nemá podľa čoho hľadať — také správy na vektor nečakajú.
MEMORY_SEARCH_MIN_WORDS = 4
# Správ používateľa v jednom rozhovore. Do AI ide aj tak len posledných
# TUTOR_HISTORY_MESSAGES, takže dlhý rozhovor nezdražuje každú správu.
try:
    TUTOR_SESSION_MAX_USER_MESSAGES = max(1, int(os.getenv("TUTOR_SESSION_MESSAGES", 300)))
except ValueError:
    TUTOR_SESSION_MAX_USER_MESSAGES = 300
TUTOR_CATEGORY_NAME = "AI tútor"

_ENDED = "Táto relácia už skončila. Začni prosím novú."
_BUSY = "AI tútor je práve vyťažený. Skús to prosím o chvíľu."


def daily_message_limit() -> int:
    try:
        return max(1, int(os.getenv("TUTOR_DAILY_MESSAGES", TUTOR_DAILY_MESSAGES_DEFAULT)))
    except ValueError:
        return TUTOR_DAILY_MESSAGES_DEFAULT


def _is_admin(user: User) -> bool:
    return bool(ADMIN_EMAILS) and (user.email or "").lower().strip() in ADMIN_EMAILS


def access_problem(user: User) -> Optional[str]:
    """None = smie; inak dôvod, prečo nie (text pre používateľa)."""
    if user.is_pseudonymous:
        return "Lexi nie je dostupná pre žiacke účty."
    if not (user.is_plus or _is_admin(user)):
        return "Lexi s pamäťou je súčasťou PLUS."
    if not svc.is_configured():
        return "Lexi nie je nakonfigurovaná (chýba API kľúč pre AI)."
    return None


def _require_access(user: User) -> None:
    problem = access_problem(user)
    if problem:
        status = 503 if "nakonfigurovaná" in problem else 403
        raise HTTPException(status_code=status, detail=problem)


def _messages_today(db: Session, user_id: int) -> int:
    midnight = datetime.combine(utcnow().date(), time.min)
    return (
        db.query(TutorMessage)
        .filter(TutorMessage.user_id == user_id, TutorMessage.role == "user",
                TutorMessage.created_at >= midnight)
        .count()
    )


def _get_profile(db: Session, user_id: int) -> TutorProfile:
    profile = db.get(TutorProfile, user_id)
    if profile is None:
        profile = TutorProfile(user_id=user_id, level="A2", language_from="en", language_to="sk",
                               sessions_count=0)
        db.add(profile)
        db.commit()
    return profile


FOCUS_ROLE = "focus"


def _history(db: Session, session_id: int, limit: Optional[int] = None) -> List[dict]:
    query = db.query(TutorMessage).filter(
        TutorMessage.session_id == session_id, TutorMessage.role != FOCUS_ROLE
    )
    if limit:
        rows = query.order_by(TutorMessage.created_at.desc(), TutorMessage.id.desc()).limit(limit).all()
        rows.reverse()
    else:
        rows = query.order_by(TutorMessage.created_at, TutorMessage.id).all()
    return [{"role": m.role, "text": m.text} for m in rows]


def _focus(db: Session, session_id: int) -> Optional[dict]:
    """Slovíčka sady, nad ktorou relácia beží, alebo None."""
    row = (
        db.query(TutorMessage.text)
        .filter(TutorMessage.session_id == session_id, TutorMessage.role == FOCUS_ROLE)
        .first()
    )
    return None if row is None else _parse_focus(row.text)


def _history_and_focus(db: Session, session_id: int, limit: int) -> Tuple[List[dict], Optional[dict]]:
    """Posledné správy aj slovíčka sady jedným dotazom (každý stojí ~112 ms)."""
    last = (
        db.query(TutorMessage.id)
        .filter(TutorMessage.session_id == session_id, TutorMessage.role != FOCUS_ROLE)
        .order_by(TutorMessage.created_at.desc(), TutorMessage.id.desc())
        .limit(limit)
        .subquery()
    )
    rows = (
        db.query(TutorMessage)
        .filter(TutorMessage.session_id == session_id,
                or_(TutorMessage.role == FOCUS_ROLE, TutorMessage.id.in_(db.query(last.c.id))))
        .order_by(TutorMessage.created_at, TutorMessage.id)
        .all()
    )
    focus = next((_parse_focus(m.text) for m in rows if m.role == FOCUS_ROLE), None)
    return [{"role": m.role, "text": m.text} for m in rows if m.role != FOCUS_ROLE], focus


def _parse_focus(text: str) -> Optional[dict]:
    try:
        data = json.loads(text)
    except (TypeError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _set_focus(db: Session, user_id: int, category_id: int) -> dict:
    """Vyberie slovíčka vlastnej sady do relácie. Sada triedy ani cudzia sada
    nejde (žiaci môžu byť deti) — rovnako ako rozhovor s AI na stránke sady."""
    rows = _word_rows(db, user_id, category_id)
    if not rows:
        raise HTTPException(status_code=404, detail="Sada neexistuje alebo nemá žiadne slovíčka.")
    name = db.query(Category.name).filter(Category.id == category_id).scalar()
    words = _pick_words(rows)
    return {
        "category_id": category_id,
        "name": name or "",
        "language_from": (words[0].language_from or "").lower(),
        "words": [{"word": w.original_word, "translation": w.translation} for w in words],
    }


def _owned_session(db: Session, user_id: int, session_id: int) -> TutorSession:
    session = db.get(TutorSession, session_id)
    if session is None or session.user_id != user_id:
        raise HTTPException(status_code=404, detail="Relácia neexistuje.")
    return session


def _add_words(db: Session, user_id: int, profile: TutorProfile, words: List[dict]) -> int:
    """Nové slovíčka z relácie do sady „AI tútor" — opakujú sa potom ako
    každá iná sada. Rovnaké heslo sa nepridá druhýkrát, len sa doplní preklad."""
    if not words:
        return 0
    category = (
        db.query(Category)
        .filter(Category.user_id == user_id, Category.name == TUTOR_CATEGORY_NAME)
        .first()
    )
    if category is None:
        category = Category(
            name=TUTOR_CATEGORY_NAME, user_id=user_id,
            description="Slovíčka, ktoré ti chýbali v rozhovoroch s AI tútorom.",
        )
        db.add(category)
        db.flush()

    existing = {
        headword_key(w.original_word): w
        for w in db.query(Word).filter(Word.category_id == category.id).all()
    }
    added = 0
    for item in words:
        key = headword_key(item["word"])
        if key in existing:
            merged = merge_translations(existing[key].translation, item["translation"])
            if merged:
                existing[key].translation = merged
            continue
        word = Word(
            original_word=item["word"], translation=item["translation"],
            language_from=profile.language_from, language_to=profile.language_to,
            category_id=category.id, user_id=user_id,
            knowledge_level=KnowledgeLevel.DONT_KNOW,
        )
        db.add(word)
        existing[key] = word
        added += 1
    return added


async def finalize_session(
    db: Session, session: TutorSession, profile: TutorProfile, *, keep_level: bool = False,
) -> dict:
    """Zhrnie reláciu do pamäte. Vyhodí výnimku, ak AI zlyhá — relácia potom
    ostane otvorená a dá sa zhrnúť znova. `keep_level`: úroveň si človek práve
    zvolil, odhad AI zo staršieho rozhovoru ju nesmie prepísať."""
    history = _history(db, session.id)
    if session.user_messages <= 0 or not any(m["role"] == "user" for m in history):
        # Len pozdrav, používateľ nič nenapísal — nie je čo pamätať.
        session.ended_at = utcnow()
        db.commit()
        return {"summary": None, "words_added": 0, "level": profile.level}

    data = await svc.summarize_session(profile=profile, history=history)

    summary = " ".join(data["summary"].split())[:1000]
    facts = svc.as_bullets(data.get("facts"), max_items=25)
    mistakes = svc.as_bullets(data.get("mistakes"), max_items=12)
    new_facts = [f for f in (data.get("new_facts") or []) if isinstance(f, str) and f.strip()][:10]
    level = data.get("level") if data.get("level") in svc.TUTOR_LEVELS else profile.level

    texts = [summary] + [" ".join(f.split())[:200] for f in new_facts]
    vectors = await asyncio.gather(*(svc.embed_text(t) for t in texts))

    db.add(TutorMemory(user_id=session.user_id, session_id=session.id, kind="summary",
                       text=summary, embedding=vectors[0]))
    for fact_text, vector in zip(texts[1:], vectors[1:]):
        db.add(TutorMemory(user_id=session.user_id, session_id=session.id, kind="fact",
                           text=fact_text, embedding=vector))

    if facts:
        profile.facts = facts
    if mistakes:
        profile.mistakes = mistakes
    if not keep_level:
        profile.level = level
    profile.sessions_count = (profile.sessions_count or 0) + 1
    session.summary = summary
    session.ended_at = utcnow()

    words_added = _add_words(db, session.user_id, profile, svc.clean_new_words(data.get("new_words")))
    db.commit()
    return {"summary": summary, "words_added": words_added, "level": profile.level}


@router.get("/state")
async def tutor_state(request: Request, set: Optional[int] = None, db: Session = Depends(get_db)):
    """`set` = id sady, zo stránky ktorej používateľ prišiel — vráti jej názov,
    aby stránka vedela ponúknuť rozhovor nad ňou."""
    user = get_authenticated_user(request, db)
    problem = access_problem(user)
    if problem:
        body = {"available": False, "reason": problem}
        # Bez PLUS sa dá rozprávať nad vlastnou sadou, bez pamäte a hlasu
        # (routers/ai_chat.py). Žiacke účty to nemajú: žiaci môžu byť deti.
        info = _set_info(db, user.id, set) if set and "PLUS" in problem else None
        if info:
            body.update(lite=True, set=info)
        return body

    user_id = user.id
    try:
        profile = _get_profile(db, user_id)
        session = svc.active_session(db, user_id)
        used = _messages_today(db, user_id)
    except (ProgrammingError, OperationalError):
        db.rollback()
        logger.exception("Tutor tables missing — run migrations/2026-10-28_tutor_memory.sql")
        return {"available": False, "reason": "AI tútor ešte nie je pripravený (chýba migrácia databázy)."}

    return {
        "available": True,
        "profile": {
            "level": profile.level,
            "language_from": profile.language_from,
            "language_to": profile.language_to,
            "facts": profile.facts,
            "mistakes": profile.mistakes,
            "sessions_count": profile.sessions_count or 0,
        },
        "session": None if session is None else {
            "id": session.id,
            "messages": _history(db, session.id),
            "messages_left": max(0, TUTOR_SESSION_MAX_USER_MESSAGES - (session.user_messages or 0)),
            "focus": _focus(db, session.id),
        },
        "set": _set_info(db, user_id, set) if set else None,
        "messages_left_today": max(0, daily_message_limit() - used),
        # Ľudský hlas; bez neho číta odpovede hlas prehliadača.
        "voice": voice_service.is_enabled(),
    }


def _set_info(db: Session, user_id: int, category_id: int) -> Optional[dict]:
    """Názov vlastnej sady (cudzia či sada triedy → None)."""
    name = (
        db.query(Category.name)
        .filter(Category.id == category_id, Category.user_id == user_id)
        .scalar()
    )
    return None if name is None else {"id": category_id, "name": name}


@router.post("/sessions", response_model=TutorStartResponse)
@limiter.limit("20/hour")
async def start_session(payload: TutorStartRequest, request: Request, db: Session = Depends(get_db)):
    user = get_authenticated_user(request, db)
    _require_access(user)
    user_id = user.id

    focus = _set_focus(db, user_id, payload.category_id) if payload.category_id else None

    profile = _get_profile(db, user_id)
    if payload.level:
        profile.level = payload.level
    if focus and focus["language_from"] in svc.TUTOR_LANGUAGES:
        # Rozhovor nad sadou je v jazyku jej slovíčok, nech si zvolil čokoľvek.
        profile.language_from = focus["language_from"]
    elif payload.language_from:
        profile.language_from = payload.language_from
    db.commit()

    # Reláciu, ktorú používateľ len zavrel, zhrnieme teraz — inak by sa jej obsah
    # do pamäte nikdy nedostal. Súhrn beží SÚBEŽNE s pozdravom a má strop, takže
    # štart nečaká dve AI volania za sebou. Zhŕňa sa len posledná taká relácia;
    # staršie (a tá, ktorej súhrn zlyhá) sa uzavrú bez súhrnu, aby sa za ne
    # neplatilo kvótou pri každom štarte dookola.
    open_sessions = db.query(TutorSession).filter(
        TutorSession.user_id == user_id, TutorSession.ended_at.is_(None)
    ).order_by(TutorSession.started_at.desc(), TutorSession.id.desc()).all()
    for old in open_sessions[1:]:
        old.ended_at = utcnow()
    db.commit()

    instructions = svc.build_instructions(profile, focus, bilingual=payload.bilingual)
    notes = svc.build_memory_notes(profile, svc.recent_summaries(db, user_id), [])
    calls = [svc.generate_reply(instructions=instructions, notes=notes, history=[])]
    if open_sessions:
        calls.append(asyncio.wait_for(
            finalize_session(db, open_sessions[0], profile, keep_level=bool(payload.level)),
            LAZY_SUMMARY_TIMEOUT_S,
        ))
    reply, *summary_result = await asyncio.gather(*calls, return_exceptions=True)
    if summary_result and isinstance(summary_result[0], BaseException):
        old = open_sessions[0]
        db.rollback()
        logger.warning("Tutor: lazy summary of session %s failed: %r", old.id, summary_result[0])
        old.ended_at = utcnow()
        db.commit()

    if isinstance(reply, GeminiRateLimited):
        raise HTTPException(status_code=429, detail=_BUSY)
    if isinstance(reply, BaseException):
        logger.error("Tutor: greeting failed", exc_info=reply)
        raise HTTPException(status_code=502, detail="AI tútor neodpovedal. Skús to prosím znova.")

    session = TutorSession(user_id=user_id, started_at=utcnow(), user_messages=0)
    db.add(session)
    db.flush()
    now = utcnow()
    if focus:
        focus_json = json.dumps({k: focus[k] for k in ("category_id", "name", "words")}, ensure_ascii=False)
        db.add(TutorMessage(session_id=session.id, user_id=user_id, role=FOCUS_ROLE,
                            text=focus_json, created_at=now))
    db.add(TutorMessage(session_id=session.id, user_id=user_id, role="assistant", text=reply, created_at=now))
    db.commit()

    return TutorStartResponse(
        session_id=session.id,
        reply=reply,
        level=profile.level,
        language_from=profile.language_from,
        messages_left=TUTOR_SESSION_MAX_USER_MESSAGES,
        messages_left_today=max(0, daily_message_limit() - _messages_today(db, user_id)),
        focus=None if not focus else {k: focus[k] for k in ("category_id", "name", "words")},
    )


async def _prepare_message(db: Session, user: User, session_id: int, raw_text: str, bilingual: bool) -> dict:
    """Kontroly a podklady pre AI, spoločné pre odpoveď naraz aj po vetách.
    Vráti `{text, used, call}`, kde `call` sú argumenty pre AI."""
    user_id = user.id
    session = _owned_session(db, user_id, session_id)
    if session.ended_at is not None:
        raise HTTPException(status_code=400, detail=_ENDED)
    if (session.user_messages or 0) >= TUTOR_SESSION_MAX_USER_MESSAGES:
        raise HTTPException(status_code=400, detail="Relácia je na konci. Ukonči ju a začni novú.")
    text = raw_text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Správa je prázdna.")
    if len(text) > svc.TUTOR_MESSAGE_MAX_LENGTH:
        raise HTTPException(
            status_code=400, detail=f"Správa je príliš dlhá (najviac {svc.TUTOR_MESSAGE_MAX_LENGTH} znakov)."
        )
    used = _messages_today(db, user_id)
    if used >= daily_message_limit():
        raise HTTPException(status_code=429, detail="Na dnes je limit správ vyčerpaný. Pokračujme zajtra.")

    def load():
        return (_get_profile(db, user_id), svc.recent_summaries(db, user_id),
                *_history_and_focus(db, session_id, svc.TUTOR_HISTORY_MESSAGES))

    async def query_vector():
        if len(text.split()) < MEMORY_SEARCH_MIN_WORDS:
            return None
        try:
            return await asyncio.wait_for(svc.embed_text(text, task="RETRIEVAL_QUERY"), MEMORY_SEARCH_TIMEOUT_S)
        except asyncio.TimeoutError:
            logger.info("Tutor: memory search skipped, embedding took over %s s", MEMORY_SEARCH_TIMEOUT_S)
            return None

    # Databáza ide vo vlákne, aby vektor otázky vznikal súbežne s ňou.
    (profile, summaries, history, focus), vector = await asyncio.gather(asyncio.to_thread(load), query_vector())
    relevant = svc.find_relevant_memories(db, user_id, vector, exclude_ids={m.id for m in summaries})
    return {
        "text": text,
        "used": used,
        "call": {
            "instructions": svc.build_instructions(profile, focus, bilingual=bilingual),
            "notes": svc.build_memory_notes(profile, summaries, relevant),
            "history": history + [{"role": "user", "text": text}],
        },
    }


def _store_exchange(db: Session, user_id: int, session_id: int, prepared: dict, reply: str) -> TutorMessageResponse:
    """Obe správy sa ukladajú až po úspešnej odpovedi — pri zlyhaní AI v histórii
    neostane otázka bez odpovede a správa sa nezapočíta do limitu."""
    session = db.get(TutorSession, session_id)
    now = utcnow()
    db.add(TutorMessage(session_id=session_id, user_id=user_id, role="user", text=prepared["text"], created_at=now))
    db.add(TutorMessage(session_id=session_id, user_id=user_id, role="assistant", text=reply, created_at=now))
    count = (session.user_messages or 0) + 1
    session.user_messages = count
    db.commit()

    parts = svc.split_reply(reply)
    return TutorMessageResponse(
        reply=parts["reply"],
        correction=parts["correction"],
        help=parts["help"],
        messages_left=max(0, TUTOR_SESSION_MAX_USER_MESSAGES - count),
        messages_left_today=max(0, daily_message_limit() - prepared["used"] - 1),
    )


_NO_REPLY = "AI tútor neodpovedal. Skús to prosím znova."


@router.post("/sessions/{session_id}/messages", response_model=TutorMessageResponse)
@limiter.limit("200/hour")
async def send_message(
    session_id: int, payload: TutorMessageRequest, request: Request, db: Session = Depends(get_db)
):
    user = get_authenticated_user(request, db)
    _require_access(user)
    user_id = user.id
    prepared = await _prepare_message(db, user, session_id, payload.text, payload.bilingual)
    try:
        reply = await svc.generate_reply(**prepared["call"])
    except GeminiRateLimited:
        raise HTTPException(status_code=429, detail=_BUSY)
    except Exception:
        logger.exception("Tutor: reply failed (session %s)", session_id)
        raise HTTPException(status_code=502, detail=_NO_REPLY)
    return _store_exchange(db, user_id, session_id, prepared, reply)


def _event(kind: str, **data) -> str:
    return f"data: {json.dumps({'type': kind, **data}, ensure_ascii=False)}\n\n"


@router.post("/sessions/{session_id}/messages/stream")
@limiter.limit("200/hour")
async def stream_message(
    session_id: int, payload: TutorMessageRequest, request: Request, db: Session = Depends(get_db)
):
    """Odpoveď po vetách, aby Lexi začala hovoriť skôr, než AI dopíše celú.

    Udalosti SSE: `correction` a `sentence` (`text`), nakoniec `done` (to isté čo
    vracia `/messages`) alebo `error` (`detail`). Kým AI nepošle prvý text, chyba
    je obyčajný HTTP stav. `text/event-stream` GZipMiddleware nekomprimuje, inak
    by vety čakali v jeho zásobníku."""
    started = clock.perf_counter()
    user = get_authenticated_user(request, db)
    _require_access(user)
    user_id = user.id
    prepared = await _prepare_message(db, user, session_id, payload.text, payload.bilingual)
    prepared_ms = (clock.perf_counter() - started) * 1000

    pieces = svc.stream_reply(**prepared["call"])
    try:
        first = await anext(pieces)
    except GeminiRateLimited:
        raise HTTPException(status_code=429, detail=_BUSY)
    except Exception:
        logger.exception("Tutor: reply failed (session %s)", session_id)
        raise HTTPException(status_code=502, detail=_NO_REPLY)
    # Podľa tohto riadku v logoch sa pozná, či brzdí databáza a pamäť, alebo AI.
    logger.info("Tutor stream: prepared in %.0f ms, first text after %.0f ms",
                prepared_ms, (clock.perf_counter() - started) * 1000)

    async def events():
        splitter = svc.ReplySplitter()
        try:
            for kind, text in splitter.feed(first):
                yield _event(kind, text=text)
            try:
                async for piece in pieces:
                    for kind, text in splitter.feed(piece):
                        yield _event(kind, text=text)
                raw = splitter.raw
            except Exception:
                # Spojenie s AI spadlo uprostred: platí, čo už zaznelo.
                logger.exception("Tutor: stream broke (session %s)", session_id)
                raw = splitter.complete_part()
            else:
                for kind, text in splitter.finish():
                    yield _event(kind, text=text)
            reply = svc.clean_reply(raw)
            if not reply:
                yield _event("error", detail=_NO_REPLY)
                return
            done = _store_exchange(db, user_id, session_id, prepared, reply)
            yield _event("done", **done.model_dump())
        except Exception:
            logger.exception("Tutor: storing the reply failed (session %s)", session_id)
            yield _event("error", detail=_NO_REPLY)
        finally:
            await pieces.aclose()

    return StreamingResponse(events(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"})


@router.post("/sessions/{session_id}/end", response_model=TutorEndResponse)
@limiter.limit("30/hour")
async def end_session(session_id: int, request: Request, db: Session = Depends(get_db)):
    user = get_authenticated_user(request, db)
    _require_access(user)
    user_id = user.id

    session = _owned_session(db, user_id, session_id)
    if session.ended_at is not None:
        return TutorEndResponse(summary=session.summary, words_added=0, already_ended=True)

    profile = _get_profile(db, user_id)
    try:
        result = await finalize_session(db, session, profile)
    except GeminiRateLimited:
        db.rollback()
        raise HTTPException(status_code=429, detail=_BUSY)
    except Exception:
        db.rollback()
        logger.exception("Tutor: summary failed (session %s)", session_id)
        raise HTTPException(status_code=502, detail="Zhrnutie sa nepodarilo. Skús to prosím znova.")
    return TutorEndResponse(summary=result["summary"], words_added=result["words_added"],
                            level=result["level"])


@router.post("/transcribe")
@limiter.limit("150/hour")
async def transcribe(request: Request, languages: str = "", db: Session = Depends(get_db)):
    """Nahrávka reči (telo požiadavky, `Content-Type: audio/...`) → `{text, language}`.

    Prepis robí Whisper (Groq), ktorý sám rozpozná jazyk — používateľ tak môže
    tútorovi hovoriť po anglicky aj po slovensky bez prepínania. `languages`
    („en,sk" = učený, materinský) zúži, z čoho sa vyberá. Funguje v každom
    prehliadači s MediaRecorderom, aj vo Firefoxe. Nahrávku neukladáme."""
    user = get_authenticated_user(request, db)
    _require_access(user)

    mime = (request.headers.get("content-type") or "").split(";")[0].strip().lower()
    if mime not in svc.AUDIO_MIME_EXT:
        raise HTTPException(status_code=415, detail="Nepodporovaný formát nahrávky.")
    declared = request.headers.get("content-length")
    if declared and declared.isdigit() and int(declared) > svc.TUTOR_AUDIO_MAX_BYTES:
        raise HTTPException(status_code=413, detail="Nahrávka je príliš dlhá.")
    # Telo čítame po kúskoch so stropom — Content-Length sa dá vynechať.
    data = bytearray()
    async for chunk in request.stream():
        data.extend(chunk)
        if len(data) > svc.TUTOR_AUDIO_MAX_BYTES:
            raise HTTPException(status_code=413, detail="Nahrávka je príliš dlhá.")
    if not data:
        raise HTTPException(status_code=400, detail="Nahrávka je prázdna.")
    if not svc.can_transcribe():
        raise HTTPException(status_code=503, detail="Prepis reči nie je nakonfigurovaný.")

    try:
        expected = tuple(code for code in languages.lower().split(",") if code in svc.LANGUAGE_NAMES)[:2]
        result = await svc.transcribe_audio(bytes(data), mime, expected)
    except GeminiRateLimited:
        raise HTTPException(status_code=429, detail=_BUSY)
    except Exception:
        logger.exception("Tutor: transcription failed")
        raise HTTPException(status_code=502, detail="Reč sa nepodarilo prepísať. Skús to prosím znova.")
    return {"text": result["text"][: svc.TUTOR_MESSAGE_MAX_LENGTH], "language": result["language"]}


@router.post("/speak")
# Dvojjazyčná odpoveď sú aj štyri kúsky (každý jazyk iným hlasom).
@limiter.limit("1200/hour")
async def speak(payload: TutorSpeakRequest, request: Request, db: Session = Depends(get_db)):
    """Veta → MP3. 503 = ľudský hlas nie je k dispozícii (vypnutý alebo mesačný
    strop) a klient má čítať hlasom prehliadača. Zvuk ani text neukladáme."""
    user = get_authenticated_user(request, db)
    _require_access(user)
    text = " ".join(payload.text.split())
    if not text:
        raise HTTPException(status_code=400, detail="Text je prázdny.")
    try:
        audio = await voice_service.speak(db, text, payload.language.split("-")[0].lower(), payload.rate)
    except voice_service.VoiceUnavailable:
        raise HTTPException(status_code=503, detail="Ľudský hlas teraz nie je k dispozícii.")
    except Exception:
        logger.exception("Tutor: voice failed")
        raise HTTPException(status_code=502, detail="Hlas sa nepodarilo pripraviť.")
    return Response(audio, media_type="audio/mpeg", headers={"Cache-Control": "no-store"})


def delete_tutor_data(db: Session, user_id: int) -> None:
    """Zmaže všetko, čo si tútor o používateľovi pamätá. Volá sa aj pri zmazaní
    účtu (v PG by to spravila FK kaskáda, v SQLite testoch nie)."""
    db.query(TutorMemory).filter(TutorMemory.user_id == user_id).delete(synchronize_session=False)
    db.query(TutorMessage).filter(TutorMessage.user_id == user_id).delete(synchronize_session=False)
    db.query(TutorSession).filter(TutorSession.user_id == user_id).delete(synchronize_session=False)
    db.query(TutorProfile).filter(TutorProfile.user_id == user_id).delete(synchronize_session=False)


@router.delete("/memory")
@limiter.limit("10/hour")
async def forget_everything(request: Request, db: Session = Depends(get_db)):
    """Zabudni všetko. Sada „AI tútor" so slovíčkami ostáva — je to bežná sada
    používateľa a zmazať si ju môže sám."""
    user = get_authenticated_user(request, db)
    delete_tutor_data(db, user.id)
    db.commit()
    return {"message": "Tútor zabudol všetko, čo si o tebe pamätal."}
