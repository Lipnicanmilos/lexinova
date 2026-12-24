from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status, Query, Request, UploadFile, File, Form
from sqlalchemy import func, update
from sqlalchemy.exc import OperationalError, ProgrammingError
from sqlalchemy.orm import Session
from typing import List, Optional
import pandas as pd
import io

from app.database.connection import get_db
from app.models.user import User
from app.models.category import Category
from app.models.word import Word, KnowledgeLevel
from app.models.test_session import TestSession
from app.models.word_progress import WordProgress
from app.services.class_access import (
    get_shared_category,
    get_progress_map,
    is_shared_category,
)
from app.services.limits import WORD_LIMIT_FREE
from app.services.runtime import logger
from app.services.srs import apply_answer, apply_manual_level, is_known
from app.services.stats_service import level_value, record_level_changes
from app.services.session_auth import get_authenticated_user
from app.utils import utcnow
from app.services.cloze import ClozePools, build_task
from app.schemas.word import (
    WordCreate, WordResponse, WordUpdate, WordListResponse,
    TestConfig, TestResult, KnowledgeLevelUpdate, ReviewSession, ClozeItem, ClozeReady
)

router = APIRouter(prefix="/api/v1/words", tags=["words"])

# Limit veľkosti Excel importu (ochrana pamäte — pandas načíta celý súbor).
EXCEL_MAX_BYTES = 5 * 1024 * 1024  # 5 MB

# ZÁKLADNÉ CRUD OPERÁCIE
@router.post("", response_model=WordResponse)
def create_word(
    word_data: WordCreate,
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Vytvorí nové slovíčko"""
    # Skontrolujte či kategória existuje a patrí prihlásenému userovi
    category = db.query(Category).filter(
        Category.id == word_data.category_id,
        Category.user_id == current_user.id
    ).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # Free účet: limit slov na kategóriu (PLUS = neobmedzene)
    if not current_user.is_plus:
        word_count = (
            db.query(func.count(Word.id))
            .filter(Word.category_id == word_data.category_id, Word.user_id == current_user.id)
            .scalar()
            or 0
        )
        if word_count >= WORD_LIMIT_FREE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    f"Máš maximum {WORD_LIMIT_FREE} slov v sade. "
                    "Aktivuj PLUS pre neobmedzené slová."
                ),
            )

    # Vytvorte nové slovíčko
    new_word = Word(
        original_word=word_data.original_word,
        translation=word_data.translation,
        category_id=word_data.category_id,
        language_from=word_data.language_from,
        language_to=word_data.language_to,
        example_sentence=word_data.example_sentence,
        example_translation=word_data.example_translation,
        user_id=current_user.id if current_user else None  # Ak máte user systém
    )
    
    db.add(new_word)
    db.commit()
    db.refresh(new_word)
    
    return create_word_response(new_word)

@router.get("", response_model=WordListResponse)
def get_words(
    request: Request,
    category_id: Optional[int] = Query(None, description="Filter by category"),
    knowledge_level: Optional[KnowledgeLevel] = Query(None, description="Filter by knowledge level"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Získa zoznam slovíčok s filtrami"""
    # Sada triedy (cudzia kategória, člen triedy): slová učiteľa + overlay pokrok žiaka.
    class_category = (
        get_shared_category(db, current_user, category_id) if category_id else None
    )
    if class_category:
        words = db.query(Word).filter(Word.category_id == class_category.id).all()
        progress_map = get_progress_map(db, current_user.id, [w.id for w in words])
        if knowledge_level:
            words = [
                w
                for w in words
                if (
                    progress_map[w.id].knowledge_level
                    if w.id in progress_map
                    else KnowledgeLevel.DONT_KNOW
                )
                == knowledge_level
            ]
        total = len(words)
        words = words[skip:skip + limit]
        return WordListResponse(
            words=[
                create_word_response(word, overlay=True, progress=progress_map.get(word.id))
                for word in words
            ],
            total=total,
        )

    query = db.query(Word)

    # Filtre
    if category_id:
        query = query.filter(Word.category_id == category_id)

    if knowledge_level:
        query = query.filter(Word.knowledge_level == knowledge_level)

    # Ak máte user systém, pridajte filter podľa usera
    if current_user:
        query = query.filter(Word.user_id == current_user.id)

    total = query.count()
    words = query.offset(skip).limit(limit).all()

    return WordListResponse(
        words=[create_word_response(word) for word in words],
        total=total
    )

@router.get("/{word_id}", response_model=WordResponse)
def get_word(
    word_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Získa konkrétne slovíčko"""
    word = db.query(Word).filter(Word.id == word_id).first()
    
    if not word:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Word not found"
        )
    
    # ✅ OPRAVA: Overiť vlastníctvo
    if word.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    return create_word_response(word)

@router.put("/{word_id}", response_model=WordResponse)
def update_word(
    word_id: int,
    word_data: WordUpdate,
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Aktualizuje slovíčko"""
    word = db.query(Word).filter(Word.id == word_id).first()
    
    if not word:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Word not found"
        )
    
    # ✅ OPRAVA: Overiť vlastníctvo
    if word.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # Aktualizovať polia
    update_data = word_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(word, field, value)
    
    word.updated_at = utcnow()
    db.commit()
    db.refresh(word)
    
    return create_word_response(word)

@router.delete("/{word_id}")
def delete_word(
    word_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Zmaze slovíčko"""
    word = db.query(Word).filter(Word.id == word_id).first()
    
    if not word:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Word not found"
        )
    
    # ✅ OPRAVA: Overiť vlastníctvo
    if word.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    db.delete(word)
    db.commit()
    
    return {"message": "Word deleted successfully"}

# POKROČILÉ FUNKCIE
@router.put("/{word_id}/knowledge-level", response_model=WordResponse)
def update_knowledge_level(
    word_id: int,
    knowledge_level_data: KnowledgeLevelUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Aktualizuje úroveň znalosti slovíčka"""
    word = db.query(Word).filter(Word.id == word_id).first()
    
    if not word:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Word not found"
        )
    
    # ✅ OPRAVA: Overiť vlastníctvo
    if word.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    previous_level = level_value(word.knowledge_level)
    new_level = level_value(knowledge_level_data.knowledge_level)
    word.knowledge_level = knowledge_level_data.knowledge_level
    word.box, word.due_at = apply_manual_level(word.box, new_level == KnowledgeLevel.KNOW.value)
    word.updated_at = utcnow()
    db.commit()
    db.refresh(word)

    # História úrovne (až po commite, nech si prípadný rollback nevezme zmenu
    # slova so sebou). Zapisujeme len skutočnú zmenu, nie potvrdenie tej istej.
    if new_level != previous_level:
        record_level_changes(db, [{
            "user_id": current_user.id,
            "word_id": word.id,
            "previous_level": previous_level,
            "level": new_level,
        }])

    return create_word_response(word)

@router.post("/test/start", response_model=List[WordResponse])
def start_test(
    test_config: TestConfig,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Začína test so slovíčkami podľa konfigurácie"""
    # Sada triedy: slová učiteľa, filter/sort podľa overlay pokroku žiaka (v Pythone —
    # triedne sady sú malé a SQL cesta nižšie ostáva nedotknutá pre vlastné slová).
    class_category = (
        get_shared_category(db, current_user, test_config.category_id)
        if test_config.category_id
        else None
    )
    if class_category:
        words = db.query(Word).filter(Word.category_id == class_category.id).all()
        progress_map = get_progress_map(db, current_user.id, [w.id for w in words])

        def _level(word):
            progress = progress_map.get(word.id)
            return progress.knowledge_level if progress else KnowledgeLevel.DONT_KNOW

        def _last_tested(word):
            progress = progress_map.get(word.id)
            return progress.last_tested if progress else None

        if test_config.knowledge_levels:
            # Pozor: schéma má vlastný KnowledgeLevel enum (str) — porovnávame hodnoty.
            wanted = {lv.value for lv in test_config.knowledge_levels}
            words = [w for w in words if _level(w).value in wanted]

        # Ako SQL cesta: podľa úrovne, potom najdlhšie netestované prvé (None = nikdy).
        words.sort(key=lambda w: (_level(w).value, _last_tested(w) or datetime.min))
        words = words[: test_config.limit]

        swap = test_config.test_direction == "translation_to_original"
        return [
            create_word_response(
                word, swap_direction=swap, overlay=True, progress=progress_map.get(word.id)
            )
            for word in words
        ]

    query = db.query(Word).filter(Word.user_id == current_user.id)

    # Filtre podľa konfigurácie
    if test_config.knowledge_levels:
        query = query.filter(Word.knowledge_level.in_(test_config.knowledge_levels))

    if test_config.category_id:
        # ✅ OPRAVA: Overiť, že kategória existuje A patrí prihlásenému userovi
        category = db.query(Category).filter(
            Category.id == test_config.category_id,
            Category.user_id == current_user.id
        ).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )
        query = query.filter(Word.category_id == test_config.category_id)

    # Zoradiť podľa úrovne znalostí a posledného testovania
    words = query.order_by(
        Word.knowledge_level,
        Word.last_tested.asc()  # Najprv slová ktoré boli testované najdlhšie
    ).limit(test_config.limit).all()

    # ✅ OPRAVA: Ak je test_direction "translation_to_original", swapneme polia
    # LEN v response objekte — NIKDY nemutujeme ORM entity (riziko zápisu do DB pri autoflush/commit)
    swap = test_config.test_direction == "translation_to_original"
    return [create_word_response(word, swap_direction=swap) for word in words]

def _load_for_cloze(db: Session, current_user: User, category_id: Optional[int]):
    """Slová na dopĺňanie do viet: (slová, úroveň slova, posledný test slova,
    úloha zo slova). Posledné tri sú funkcie; úloha je None, keď sa zo slova
    spraviť nedá.
    """
    overlay = False
    query = db.query(Word)
    if category_id:
        category = db.query(Category).filter(Category.id == category_id).first()
        if category and category.user_id != current_user.id:
            # Cudzia sada je prístupná len cez triedu; pokrok je potom v overlayi.
            overlay = is_shared_category(db, current_user.id, category.id)
            if not overlay:
                category = None
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )
        query = query.filter(Word.category_id == category.id)
    else:
        query = query.filter(Word.user_id == current_user.id)

    # Celá sada naraz: slová bez vety sú stále potrebné ako nesprávne možnosti.
    words = query.all()
    progress_map = get_progress_map(db, current_user.id, [w.id for w in words]) if overlay else {}

    def level_of(word):
        if overlay:
            progress = progress_map.get(word.id)
            return progress.knowledge_level if progress else KnowledgeLevel.DONT_KNOW
        return word.knowledge_level or KnowledgeLevel.DONT_KNOW

    def last_tested_of(word):
        if overlay:
            progress = progress_map.get(word.id)
            return progress.last_tested if progress else None
        return word.last_tested

    # Nesprávne možnosti sa berú zo sady, do ktorej slovo patrí: heslá pre
    # slová, jednotlivé slová fráz pre frázy.
    headwords_by_category: dict[int, list[str]] = {}
    for word in words:
        headwords_by_category.setdefault(word.category_id, []).append(word.original_word)
    pools_by_category = {
        category_id: ClozePools.from_headwords(headwords)
        for category_id, headwords in headwords_by_category.items()
    }

    def task_of(word):
        return build_task(
            word.original_word,
            word.translation,
            word.example_sentence,
            word.example_translation,
            pools_by_category[word.category_id],
        )

    return words, level_of, last_tested_of, task_of


@router.get("/cloze/ready", response_model=ClozeReady)
def cloze_ready(
    category_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Koľko slov sady sa dá práve teraz dopĺňať do viet.

    Ráta sa rovnakou cestou, akou úlohy vznikajú, a v tej istej skupine, akú
    režim otvorí: slová, ktoré človek nevie; keď z nich úloha spraviť nejde
    ani z jedného, celá sada.
    """
    words, level_of, _, task_of = _load_for_cloze(db, current_user, category_id)
    ready_ids = {word.id for word in words if task_of(word)}

    unknown = [word for word in words if level_of(word) != KnowledgeLevel.KNOW]
    unknown_only = any(word.id in ready_ids for word in unknown)
    group = unknown if unknown_only else words

    return ClozeReady(
        ready=sum(word.id in ready_ids for word in group),
        total=len(group),
        missing=sum(word.id not in ready_ids and not word.example_sentence for word in group),
        unknown_only=unknown_only,
    )


@router.post("/cloze/start", response_model=List[ClozeItem])
def start_cloze(
    test_config: TestConfig,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Úlohy dopĺňania do viet: veta s vynechaným slovom a výber z možností.

    Slovo potrebuje príkladovú vetu, v ktorej sa dá nájsť; fráza (heslo
    z viacerých slov) vetu nepotrebuje, vynechá sa slovo priamo z nej
    (viď services/cloze.py). Nesprávne možnosti sú z tej istej sady.
    Výsledok sa odosiela cez `/test/submit` rovnako ako pri kartičkách.
    """
    words, level_of, last_tested_of, task_of = _load_for_cloze(
        db, current_user, test_config.category_id
    )

    wanted = {lv.value for lv in test_config.knowledge_levels}
    items = []
    for word in words:
        if wanted and level_of(word).value not in wanted:
            continue
        task = task_of(word)
        if task:
            items.append((word, task))

    # Ako test kartičiek: podľa úrovne, potom najdlhšie netestované prvé.
    items.sort(key=lambda item: (level_of(item[0]).value, last_tested_of(item[0]) or datetime.min))

    return [
        ClozeItem(
            id=word.id,
            original_word=word.original_word,
            translation=word.translation,
            language_from=word.language_from,
            sentence_before=task.before,
            sentence_hidden=task.hidden,
            sentence_after=task.after,
            sentence_translation=task.translation,
            options=task.options,
            answer=task.answer,
        )
        for word, task in items[: test_config.limit]
    ]


@router.post("/test/submit")
def submit_test_results(
    results: List[TestResult],
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Spracuje výsledky testu a aktualizuje štatistiky slovíčok"""
    updated_words = []
    word_updates: list[dict] = []
    touched_words: list[Word] = []
    correct_count = 0
    category_ids = set()
    level_events = []
    # Cache prístupu k triednym kategóriám (jeden test = typicky jedna kategória).
    class_access_cache: dict[int, bool] = {}

    # Všetky slová jedným dotazom. Predtým sa načítavalo každé zvlášť, čo je pri
    # 21 kartičkách 21 ciest do databázy — nad vzdialenou DB ~2,4 s, počas ktorých
    # dashboard ukazoval staré čísla.
    word_ids = [r.word_id for r in results]
    words_by_id = {
        w.id: w for w in db.query(Word).filter(Word.id.in_(word_ids)).all()
    } if word_ids else {}

    # Pokrok k cudzím (triednym) slovám tiež naraz.
    progress_by_word = {
        pr.word_id: pr
        for pr in db.query(WordProgress).filter(
            WordProgress.user_id == current_user.id,
            WordProgress.word_id.in_(word_ids),
        ).all()
    } if word_ids else {}

    for result in results:
        word = words_by_id.get(result.word_id)
        if not word:
            continue

        if word.user_id == current_user.id:
            # Vlastné slovo — pokrok na Word stĺpcoch.
            word.times_tested += 1
            if result.is_correct:
                word.times_correct += 1
                correct_count += 1
            word.box, word.due_at = apply_answer(word.box, word.due_at, result.is_correct)
            previous_level = level_value(word.knowledge_level)
            known = is_known(previous_level == KnowledgeLevel.KNOW.value, word.box,
                             result.is_correct, result.self_rated)
            new_level = KnowledgeLevel.KNOW if known else KnowledgeLevel.DONT_KNOW
            if level_value(new_level) != previous_level:
                level_events.append({
                    "user_id": current_user.id,
                    "word_id": word.id,
                    "previous_level": previous_level,
                    "level": level_value(new_level),
                })
            word.knowledge_level = new_level
            word.last_tested = utcnow()
            word.updated_at = utcnow()
            # Hodnoty sú na objekte (odpoveď ich vracia), ale zapíšeme ich jedným
            # hromadným príkazom — SQLAlchemy by inak poslala UPDATE na každé slovo.
            word_updates.append({
                "id": word.id,
                "times_tested": word.times_tested,
                "times_correct": word.times_correct,
                "knowledge_level": word.knowledge_level,
                "box": word.box,
                "due_at": word.due_at,
                "last_tested": word.last_tested,
                "updated_at": word.updated_at,
            })
            touched_words.append(word)
            category_ids.add(word.category_id)
            updated_words.append(create_word_response(word))
            continue

        # Cudzie slovo — povolené len zo sady triedy; pokrok do word_progress.
        allowed = class_access_cache.get(word.category_id)
        if allowed is None:
            allowed = is_shared_category(db, current_user.id, word.category_id)
            class_access_cache[word.category_id] = allowed
        if not allowed:
            continue

        progress = progress_by_word.get(word.id)
        if not progress:
            progress = WordProgress(user_id=current_user.id, word_id=word.id)
            db.add(progress)
            progress_by_word[word.id] = progress
        progress.times_tested = (progress.times_tested or 0) + 1
        if result.is_correct:
            progress.times_correct = (progress.times_correct or 0) + 1
            correct_count += 1
        progress.box, progress.due_at = apply_answer(progress.box, progress.due_at, result.is_correct)
        previous_level = level_value(progress.knowledge_level)
        known = is_known(previous_level == KnowledgeLevel.KNOW.value, progress.box,
                         result.is_correct, result.self_rated)
        new_level = KnowledgeLevel.KNOW if known else KnowledgeLevel.DONT_KNOW
        if level_value(new_level) != previous_level:
            level_events.append({
                "user_id": current_user.id,
                "word_id": word.id,
                "previous_level": previous_level,
                "level": level_value(new_level),
            })
        progress.knowledge_level = new_level
        progress.last_tested = utcnow()
        progress.updated_at = utcnow()
        category_ids.add(word.category_id)
        updated_words.append(create_word_response(word, overlay=True, progress=progress))

    # Najprv ulož zmeny levelu slov (to je kritické). Jeden hromadný príkaz
    # namiesto UPDATE-u na každé slovo — pri teste na 21 kartičiek to je nad
    # vzdialenou databázou rozdiel medzi jednou cestou a dvadsiatimi jednou.
    if word_updates:
        # Cielene, nie expire_all(): pokrok k triednym slovám (WordProgress) musí
        # ostať v session ako zmenený, inak by ho commit neuložil. Slová expirujeme
        # preto, aby ich SQLAlchemy nezapísala ešte raz po jednom.
        for word in touched_words:
            db.expire(word)
        db.execute(update(Word), word_updates)
    db.commit()

    # História testu (pre streak, grafy, gamifikáciu) je „best effort" — ak tabuľka
    # test_sessions ešte neexistuje (deploy pred spustením migrácie), neohrozí
    # uloženie výsledkov vyššie.
    if updated_words:
        try:
            db.add(TestSession(
                user_id=current_user.id,
                category_id=next(iter(category_ids)) if len(category_ids) == 1 else None,
                total=len(updated_words),
                correct=correct_count,
            ))
            db.commit()
        except (ProgrammingError, OperationalError):
            db.rollback()

    record_level_changes(db, level_events)

    return {
        "message": f"Test results processed for {len(updated_words)} words",
        "updated_words": updated_words
    }

@router.post("/review/complete")
def complete_review(
    session: ReviewSession,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user),
):
    """Zapíše dokončené prehrávanie v Opakovaní.

    Opakovanie doteraz neposielalo nič, takže sa čas strávený učením nikde
    neprejavil — ani v sérii dní, ani v grafe aktivity. Ukladáme ho ako
    `kind='review'`: `correct` necháme na 0 a úspešnosť sa z týchto riadkov
    počítať nesmie, keďže pri prehrávaní sa neodpovedá.
    """
    # Kategória sa uloží len ak patrí používateľovi alebo je zo sady jeho triedy
    # — cudzie ID by inak viedlo na cudziu kategóriu v štatistikách.
    category_id = session.category_id
    if category_id is not None:
        owns = (
            db.query(Category.id)
            .filter(Category.id == category_id, Category.user_id == current_user.id)
            .first()
        )
        if not owns and not is_shared_category(db, current_user.id, category_id):
            category_id = None

    try:
        db.add(TestSession(
            user_id=current_user.id,
            category_id=category_id,
            kind="review",
            total=session.words_reviewed,
            correct=0,
        ))
        db.commit()
    except (ProgrammingError, OperationalError):
        # Stary deploy bez stlpca kind — opakovanie nesmie skoncit chybou.
        db.rollback()
        return {"message": "Review not recorded"}

    return {"message": "Review recorded", "words_reviewed": session.words_reviewed}


@router.get("/stats/category/{category_id}")
def get_category_stats(
    category_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Získa štatistiky slovíčok v kategórii"""
    # ✅ OPRAVA: Overiť, že kategória existuje A patrí prihlásenému userovi
    category = db.query(Category).filter(
        Category.id == category_id,
        Category.user_id == current_user.id
    ).first()
    
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    words = db.query(Word).filter(
        Word.category_id == category_id,
        Word.user_id == current_user.id
    ).all()
    
    total_words = len(words)
    if total_words == 0:
        return {
            "category_id": category_id,
            "category_name": category.name,
            "total_words": 0,
            "knowledge_levels": {},
            "average_success_rate": 0
        }
    
    # Počty podľa úrovní znalostí
    level_counts = {
        level.value: 0 for level in KnowledgeLevel
    }
    
    total_success = 0
    total_tested = 0
    
    for word in words:
        level_counts[word.knowledge_level.value] += 1
        total_success += word.times_correct
        total_tested += word.times_tested
    
    average_success_rate = total_success / total_tested if total_tested > 0 else 0
    
    return {
        "category_id": category_id,
        "category_name": category.name,
        "total_words": total_words,
        "knowledge_levels": level_counts,
        "average_success_rate": round(average_success_rate * 100, 2)  # v percentách
    }

@router.post("/import")
def import_words(
    request: Request,
    excelFile: UploadFile = File(...),
    category_id: int = Form(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_authenticated_user)
):
    """Importuje slovíčka z Excel súboru"""
    # ✅ OPRAVA: Overiť, že kategória existuje A patrí prihlásenému userovi
    category = db.query(Category).filter(
        Category.id == category_id,
        Category.user_id == current_user.id
    ).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # Skontrolovať typ súboru
    if not excelFile.filename.lower().endswith(('.xlsx', '.xls')):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only Excel files (.xlsx, .xls) are allowed"
        )

    try:
        # Načítať Excel súbor
        contents = excelFile.file.read()
        if len(contents) > EXCEL_MAX_BYTES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Súbor je príliš veľký (max {EXCEL_MAX_BYTES // (1024 * 1024)} MB).",
            )
        try:
            df = pd.read_excel(io.BytesIO(contents))
        except Exception as exc:
            # Poškodený/nečitateľný súbor je chyba používateľa (400), nie servera —
            # nesmie skončiť ako 500 + ERROR log (falošný e-mail alert pri každom
            # pokazenom súbore). Detail len do logu, nie klientovi.
            logger.warning(f"Excel import: unreadable file rejected: {exc}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=(
                    "Súbor sa nedá prečítať ako Excel. Skontroluj, či ide o "
                    "platný .xlsx/.xls súbor (1. riadok hlavička, 1. stĺpec slovo, "
                    "2. stĺpec preklad) a skús to znova."
                ),
            )

        # Skontrolovať štruktúru súboru
        if len(df.columns) < 2:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Excel file must have at least 2 columns"
            )

        imported_count = 0
        updated_count = 0
        errors = []
        limit_reached = False

        # Free účet: koľko nových slov ešte možno pridať (PLUS = neobmedzene)
        remaining_slots = None
        if not current_user.is_plus:
            existing_count = (
                db.query(func.count(Word.id))
                .filter(Word.category_id == category_id, Word.user_id == current_user.id)
                .scalar()
                or 0
            )
            remaining_slots = max(0, WORD_LIMIT_FREE - existing_count)

        # Spracovať každý riadok
        for index, row in df.iterrows():
            try:
                # Predpokladáme, že prvý stĺpec je anglické slovo, druhý slovenský preklad
                original_word = str(row.iloc[0]).strip()
                translation = str(row.iloc[1]).strip()

                # Preskočiť prázdne riadky
                if not original_word or not translation:
                    continue

                # Skontrolovať, či slovíčko už existuje v tejto kategórii
                existing_word = db.query(Word).filter(
                    Word.category_id == category_id,
                    Word.original_word == original_word,
                    Word.user_id == current_user.id
                ).first()

                if existing_word:
                    # Aktualizovať existujúce slovíčko
                    existing_word.translation = translation
                    existing_word.updated_at = utcnow()
                    updated_count += 1
                else:
                    # Free účet: nepridávaj nové slová nad limit
                    if remaining_slots is not None and remaining_slots <= 0:
                        limit_reached = True
                        continue
                    # Vytvoriť nové slovíčko
                    new_word = Word(
                        original_word=original_word,
                        translation=translation,
                        category_id=category_id,
                        language_from="en",  # Predpokladáme angličtinu
                        language_to="sk",    # Predpokladáme slovenčinu
                        user_id=current_user.id if current_user else None
                    )
                    db.add(new_word)
                    if remaining_slots is not None:
                        remaining_slots -= 1
                    imported_count += 1

            except Exception as e:
                errors.append(f"Row {index + 1}: {str(e)}")

        db.commit()

        message = f"Successfully imported {imported_count} words"
        if updated_count:
            message += f" ({updated_count} updated)"
        if limit_reached:
            message += (
                f". Limit {WORD_LIMIT_FREE} slov v sade dosiahnutý — "
                "časť slov nebola pridaná. Aktivuj PLUS pre neobmedzené slová."
            )

        return {
            "message": message,
            "imported_count": imported_count,
            "updated_count": updated_count,
            "errors": errors if errors else None
        }

    except HTTPException:
        # 400-ky (veľkosť, štruktúra) nesmú prepadnúť na generickú 500-ku nižšie.
        db.rollback()
        raise
    except Exception as exc:
        db.rollback()
        # Detail chyby len do logov — nie klientovi (žiadny str(exc) leak).
        logger.error(f"Excel import error: {exc}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing Excel file"
        )

def create_word_response(
    word: Word,
    swap_direction: bool = False,
    overlay: bool = False,
    progress: Optional[WordProgress] = None,
) -> WordResponse:
    """
    Pomocná funkcia pre vytvorenie WordResponse.

    Ak swap_direction=True, original_word a translation (+ language_from/language_to)
    sa vymenia LEN v response objekte. ORM entita `word` sa NIKDY nemení —
    predchádza to riziku, že sa zámena omylom zapíše do databázy.

    overlay=True: slovo z triednej sady (cudzí Word) — pokrok sa berie
    z word_progress záznamu žiaka (progress; None = ešte netestované).
    """
    if overlay:
        knowledge_level = progress.knowledge_level if progress else KnowledgeLevel.DONT_KNOW
        times_tested = (progress.times_tested if progress else 0) or 0
        times_correct = (progress.times_correct if progress else 0) or 0
        last_tested = progress.last_tested if progress else None
    else:
        knowledge_level = word.knowledge_level
        times_tested = word.times_tested
        times_correct = word.times_correct
        last_tested = word.last_tested

    success_rate = times_correct / times_tested if times_tested > 0 else 0

    original_word = word.original_word
    translation = word.translation
    language_from = word.language_from
    language_to = word.language_to

    if swap_direction:
        original_word, translation = translation, original_word
        language_from, language_to = language_to, language_from

    return WordResponse(
        id=word.id,
        original_word=original_word,
        translation=translation,
        language_from=language_from,
        language_to=language_to,
        # Veta ostáva v jazyku slova aj pri prehodenom smere — klient ju ukazuje
        # až po odkrytí kartičky, takže odpoveď neprezradí.
        example_sentence=word.example_sentence,
        example_translation=word.example_translation,
        category_id=word.category_id,
        user_id=word.user_id,
        knowledge_level=knowledge_level,
        times_tested=times_tested,
        times_correct=times_correct,
        last_tested=last_tested,
        success_rate=round(success_rate * 100, 2),  # v percentách
        created_at=word.created_at,
        updated_at=word.updated_at
    )