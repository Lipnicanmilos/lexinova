"""Jedno učenie: výber slov na dnes a úloha ku každému z nich.

Používateľ si nevyberá sadu, skupinu slov ani režim. Server vezme, čo je na rade
(naprieč sadami, so zámkom free účtu), a ku každému slovu zvolí úlohu podľa toho,
ako dobre ho už vie: nové slovo sa ukáže na kartičke a o chvíľu sa naň opýta,
potom sa spoznáva medzi možnosťami alebo sluchom a nakoniec dopĺňa do vety.
Úlohy sa v učení striedajú.

Slová z vlastných sád majú pokrok na `words`, slová zo spoločných sád (trieda,
zapnutý balíček) na `word_progress`, lebo patria niekomu inému. Obidve cesty sa tu spájajú do `Entry`.
Nad vzdialenou databázou platíme za počet dotazov, preto ani jeden nie je v cykle.
"""
import math
import random
from collections import Counter
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from typing import Optional

from fastapi import HTTPException
from sqlalchemy import and_, case, func, or_, select
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.user import User
from app.models.word import KnowledgeLevel, Word
from app.models.word_progress import WordProgress
from app.services.class_access import shared_category_ids
from app.services.cloze import BLANK_OPTIONS, ClozePools, build_task, is_phrase, pick_options
from app.services.limits import unlocked_own_category_ids
from app.utils import utcnow

# Koľko slov má jedno učenie (asi štyri minúty).
SESSION_SIZE = 12
# Koľko miest v ňom patrí novým slovám, aj keď na opakovanie čaká viac, než sa
# zmestí. Bez nich by sa nová sada pri stovkách starých slov nedostala na rad.
NEW_MIN = 3
# A koľko najviac, aj keď na opakovanie nečaká nič. Nové slovo má v učení dve
# úlohy, kartičku a otázku, a dvanásť nových naraz si nikto nezapamätá.
NEW_MAX = 6
# Najviac koľko nových kartičiek ide za sebou, kým prídu otázky na ne.
NEW_BLOCK = 3
# Koľko slov sa dá naraz prelistovať. Listovanie má koniec, inak by sa točili tie isté.
FEED_SIZE = 40

CARD = "card"
CHOICE = "choice"
CLOZE = "cloze"
LISTEN = "listen"


@dataclass
class Scope:
    """Z čoho sa smie vyberať. `own_ids` None = všetky vlastné sady (PLUS)."""
    own_ids: Optional[list]
    shared_ids: list


@dataclass
class Entry:
    word: Word
    box: int
    due_at: Optional[datetime]
    last_tested: Optional[datetime]


def _shared_ids(db: Session, user_id: int) -> list:
    rows = (
        db.query(Category.id)
        .filter(Category.id.in_(shared_category_ids(user_id)), Category.user_id != user_id)
        .all()
    )
    return [row[0] for row in rows]


def user_scope(db: Session, user: User) -> Scope:
    """Všetko, čo sa používateľ smie učiť. Free účet má odomknutých päť
    najnovších vlastných sád, sady triedy a balíčky vždy — rovnako ako `_check_category_access`."""
    own_ids = None
    if not user.is_plus:
        own_ids = unlocked_own_category_ids(db, user.id)
    return Scope(own_ids=own_ids, shared_ids=_shared_ids(db, user.id))


def category_scope(db: Session, user: User, category_id: int) -> Scope:
    """Učenie jednej sady, so zámkom free účtu."""
    owner = db.query(Category.user_id).filter(Category.id == category_id).first()
    if owner is None:
        raise HTTPException(status_code=404, detail="Category not found")
    if owner[0] == user.id:
        if not user.is_plus and category_id not in unlocked_own_category_ids(db, user.id):
            raise HTTPException(status_code=403, detail="Táto sada je zamknutá. Odomkne ju PLUS.")
        return Scope(own_ids=[category_id], shared_ids=[])
    if category_id not in _shared_ids(db, user.id):
        raise HTTPException(status_code=404, detail="Category not found")
    return Scope(own_ids=[], shared_ids=[category_id])


def _own_filter(query, user_id: int, scope: Scope):
    query = query.filter(Word.user_id == user_id)
    if scope.own_ids is not None:
        query = query.filter(Word.category_id.in_(scope.own_ids))
    return query


def _shared_join(query, user_id: int, scope: Scope):
    return query.outerjoin(
        WordProgress, and_(WordProgress.word_id == Word.id, WordProgress.user_id == user_id)
    ).filter(Word.category_id.in_(scope.shared_ids))


def _has_own(scope: Scope) -> bool:
    return scope.own_ids is None or bool(scope.own_ids)


def new_slots(due: int, size: int = SESSION_SIZE) -> int:
    """Koľko nových slov patrí do učenia, keď na opakovanie čaká `due` slov."""
    return max(NEW_MIN, min(NEW_MAX, size - due))


def get_today_summary(db: Session, user: User, now: Optional[datetime] = None) -> dict:
    """Koľko slov je na rade, koľko nových čaká a koľko príde do 24 hodín.
    `session_words` a `session_new` je veľkosť najbližšieho učenia, rovnaká, akú
    poskladá `select_entries`.

    `tomorrow` ide tým istým dotazom ako ostatné čísla — Dnes ním ukazuje, že
    zajtra je dôvod vrátiť sa, a databáza je za oceánom (rátame round-tripy)."""
    now = now or utcnow()
    soon = now + timedelta(days=1)
    scope = user_scope(db, user)
    due = new = tomorrow = 0
    if _has_own(scope):
        row = _own_filter(
            db.query(
                func.count(case((Word.due_at <= now, 1))),
                func.count(case((Word.due_at.is_(None), 1))),
                func.count(case((and_(Word.due_at > now, Word.due_at <= soon), 1))),
            ),
            user.id, scope,
        ).one()
        due, new, tomorrow = int(row[0] or 0), int(row[1] or 0), int(row[2] or 0)
    if scope.shared_ids:
        row = _shared_join(
            db.query(
                func.count(case((WordProgress.due_at <= now, 1))),
                func.count(case((WordProgress.due_at.is_(None), 1))),
                func.count(case((and_(WordProgress.due_at > now, WordProgress.due_at <= soon), 1))),
            ).select_from(Word),
            user.id, scope,
        ).one()
        due += int(row[0] or 0)
        new += int(row[1] or 0)
        tomorrow += int(row[2] or 0)
    session_new = min(new, new_slots(due))
    return {
        "due": due, "new": new, "tomorrow": tomorrow, "session_size": SESSION_SIZE,
        "session_words": min(SESSION_SIZE, due + session_new), "session_new": session_new,
    }


def _null_first(column):
    """NULL na začiatok zoradenia — Postgres a SQLite ho inak radia každý inde."""
    return case((column.is_(None), 0), else_=1)


def _waiting(model, now: datetime):
    """Čo je na rade."""
    return or_(model.due_at <= now, model.due_at.is_(None))


def _due_and_new(query, model, size: int):
    """Z čakajúcich slov najviac `size` na opakovanie a `size` nových.

    Jeden LIMIT nad všetkým by nové slová odrezal, sú až za tými s termínom.
    Dva poddotazy v jednom dotaze preto, že databáza je za oceánom."""
    ids = query.with_entities(Word.id.label("id"))
    order = (Word.category_id.desc(), Word.id)
    due = ids.filter(model.due_at.isnot(None)).order_by(model.due_at, *order).limit(size).subquery()
    new = ids.filter(model.due_at.is_(None)).order_by(*order).limit(size).subquery()
    return query.filter(or_(Word.id.in_(select(due.c.id)), Word.id.in_(select(new.c.id))))


def select_entries(
    db: Session, user: User, scope: Scope, extra: bool = False,
    size: int = SESSION_SIZE, now: Optional[datetime] = None,
) -> list:
    """Slová do jedného učenia.

    Najprv, čo je na rade (najstarší termín prvý), voľné miesta doplnia nové
    slová — z najnovšej sady, v poradí, v akom v nej stoja. Koľko ich je
    najmenej a najviac, určuje `new_slots`. `extra` je učenie
    navyše: čo si používateľ najdlhšie neskúšal, bez ohľadu na termín.
    """
    now = now or utcnow()
    entries: list[Entry] = []

    if _has_own(scope):
        query = _own_filter(db.query(Word), user.id, scope)
        if extra:
            query = query.order_by(_null_first(Word.last_tested), Word.last_tested, Word.id).limit(size)
        else:
            query = _due_and_new(query.filter(_waiting(Word, now)), Word, size)
        for word in query.all():
            entries.append(Entry(word, word.box or 0, word.due_at, word.last_tested))

    if scope.shared_ids:
        query = _shared_join(db.query(Word, WordProgress), user.id, scope)
        if extra:
            query = query.order_by(
                _null_first(WordProgress.last_tested), WordProgress.last_tested, Word.id
            ).limit(size)
        else:
            query = _due_and_new(query.filter(_waiting(WordProgress, now)), WordProgress, size)
        for word, progress in query.all():
            entries.append(Entry(
                word,
                (progress.box or 0) if progress else 0,
                progress.due_at if progress else None,
                progress.last_tested if progress else None,
            ))

    if extra:
        entries.sort(key=lambda e: (e.last_tested is not None, e.last_tested or now))
        return entries[:size]
    entries.sort(key=lambda e: (e.due_at or now, -e.word.category_id, e.word.id))
    due = [e for e in entries if e.due_at is not None]
    new = [e for e in entries if e.due_at is None]
    new = new[:new_slots(len(due), size)]
    return due[:size - len(new)] + new


@dataclass
class CategoryPools:
    """Z čoho sa v jednej sade berú nesprávne možnosti."""
    cloze: ClozePools
    plain_translations: list
    phrase_translations: list

    def translations_like(self, headword: str) -> list:
        """Preklady rovnakého druhu: pri fráze frázy, pri slove slová —
        jedna veta medzi slovami by sa dala uhádnuť na prvý pohľad."""
        own = self.phrase_translations if is_phrase(headword) else self.plain_translations
        # Jediná fráza v sade by inak nemala z čoho vyberať.
        return own if len(own) >= BLANK_OPTIONS else self.plain_translations + self.phrase_translations

    def headwords_like(self, headword: str) -> list:
        if is_phrase(headword):
            phrases = [w for w in self.cloze.headwords if is_phrase(w)]
            return phrases if len(phrases) >= BLANK_OPTIONS else self.cloze.headwords
        plain = self.cloze.plain
        return plain if len(plain) >= BLANK_OPTIONS else self.cloze.headwords


def pools_from_pairs(pairs: list) -> CategoryPools:
    """Možnosti z dvojíc (heslo, preklad) jednej sady."""
    return CategoryPools(
        cloze=ClozePools.from_headwords([o for o, _ in pairs]),
        plain_translations=[t for o, t in pairs if not is_phrase(o)],
        phrase_translations=[t for o, t in pairs if is_phrase(o)],
    )


def load_pools(db: Session, category_ids: set) -> dict:
    """Heslá a preklady všetkých dotknutých sád jedným dotazom."""
    if not category_ids:
        return {}
    grouped: dict = {}
    rows = (
        db.query(Word.category_id, Word.original_word, Word.translation)
        .filter(Word.category_id.in_(category_ids))
        .all()
    )
    for category_id, original, translation in rows:
        grouped.setdefault(category_id, []).append((original, translation))
    return {category_id: pools_from_pairs(pairs) for category_id, pairs in grouped.items()}


def exercises_for(box: int, can_choose: bool, can_cloze: bool) -> list:
    """Úlohy, ktoré sa na slovo hodia, od najvhodnejšej.

    Nové slovo treba najprv uvidieť, až potom ho spoznať medzi možnosťami alebo
    sluchom. Použiť ho vo vete príde na rad, keď ho človek už trochu vie. Keď
    v sade niet z čoho skladať možnosti, ostáva kartička.
    """
    if box <= 0 or not can_choose:
        return [CARD]
    if box == 1:
        return [CHOICE, LISTEN]
    if box == 2:
        return [CLOZE, CHOICE, LISTEN] if can_cloze else [CHOICE, LISTEN]
    return [LISTEN, CLOZE] if can_cloze else [LISTEN, CHOICE]


def build_item(
    entry: Entry, pools: Optional[CategoryPools], rng=random, used: Optional[Counter] = None
) -> dict:
    """Slovo s úlohou. `used` počíta typy úloh v jednom učení: vyberie sa ten,
    ktorý v ňom zatiaľ bol najmenej. Bez neho je to najvhodnejšia úloha."""
    word = entry.word
    item = {
        "id": word.id,
        "exercise": CARD,
        "original_word": word.original_word,
        "translation": word.translation,
        "language_from": word.language_from,
        "language_to": word.language_to,
        "example_sentence": word.example_sentence,
        "example_translation": word.example_translation,
    }
    if not pools:
        return item

    choice_options = pick_options(word.translation, pools.translations_like(word.original_word), rng)
    listen_options = pick_options(word.original_word, pools.headwords_like(word.original_word), rng)
    task = build_task(
        word.original_word, word.translation, word.example_sentence, word.example_translation,
        pools.cloze, rng,
    )
    options = exercises_for(entry.box, bool(choice_options and listen_options), bool(task))
    exercise = options[0]
    if used is not None:
        exercise = min(options, key=lambda kind: used[kind])
        used[exercise] += 1
    item["exercise"] = exercise
    if exercise == CHOICE:
        item.update(options=choice_options, answer=word.translation)
    elif exercise == LISTEN:
        item.update(options=listen_options, answer=word.original_word)
    elif exercise == CLOZE:
        item.update(
            options=task.options, answer=task.answer,
            sentence_before=task.before, sentence_hidden=task.hidden, sentence_after=task.after,
            sentence_translation=task.translation,
        )
    return item


def mix_exercises(items: list, rng=random) -> list:
    """Náhodné poradie, v ktorom sa rovnaké úlohy nehromadia za sebou.

    Vždy príde na rad typ, ktorého ostáva najviac, okrem toho posledného."""
    groups: dict = {}
    for item in rng.sample(items, len(items)):
        groups.setdefault(item["exercise"], []).append(item)
    mixed: list = []
    while groups:
        last = mixed[-1]["exercise"] if mixed else None
        kinds = [kind for kind in groups if kind != last] or list(groups)
        kind = max(kinds, key=lambda k: len(groups[k]))
        mixed.append(groups[kind].pop())
        if not groups[kind]:
            del groups[kind]
    return mixed


def introduce(entry: Entry, pools: Optional[CategoryPools], rng=random, used: Optional[Counter] = None) -> tuple:
    """Nové slovo: kartička a otázka, ktorá príde o chvíľu po nej, ako na slovo
    z prvej priehradky. V sade bez možností na výber ostane len kartička (None)."""
    card = build_item(entry, None)
    question = build_item(replace(entry, box=1), pools, rng, used)
    card["is_new"] = question["is_new"] = True
    return card, question if question["exercise"] != CARD else None


def weave_new(reviews: list, introduced: list, rng=random) -> list:
    """Vloží nové slová medzi opakovanie: blok kartičiek, chvíľa opakovania, otázky.

    Bez otázky v tom istom učení prešiel nový človek samé kartičky, skončil na
    nule a slová uvidel až na druhý deň. Čo sa medzi bloky nezmestí, ide na
    začiatok, aby sa nové slovo nevrátilo až po desiatich iných.
    """
    if not introduced:
        return reviews
    blocks = math.ceil(len(introduced) / NEW_BLOCK)
    between = min(NEW_BLOCK, len(reviews) // blocks)
    done = len(reviews) - between * blocks
    items = reviews[:done]
    for i in range(blocks):
        block = introduced[len(introduced) * i // blocks:len(introduced) * (i + 1) // blocks]
        items += [card for card, _ in block]
        items += reviews[done:done + between]
        done += between
        questions = [question for _, question in block if question]
        rng.shuffle(questions)
        # Otázka na slovo z poslednej kartičky by hneď po nej nič nepreverila.
        if not between and len(questions) > 1 and questions[0]["id"] == block[-1][0]["id"]:
            questions.append(questions.pop(0))
        items += questions
    return items


def build_session(
    db: Session, user: User, category_id: Optional[int] = None, extra: bool = False, rng=random
) -> list:
    """Hotové úlohy na jedno učenie. Opakovanie je premiešané a čo najpestrejšie:
    slová bývajú na rovnakej priehradke, samé rovnaké úlohy by unudili. Nové slová
    idú v poradí, v akom stoja v sade, a každé má kartičku aj otázku.

    Sada otvorená zo stránky sady sa dá učiť vždy: keď v nej nič nie je na rade,
    prejde sa do učenia navyše. Obrazovka Dnes tak nerobí — tam prázdna dávka
    znamená „na dnes hotovo".
    """
    scope = category_scope(db, user, category_id) if category_id else user_scope(db, user)
    entries = select_entries(db, user, scope, extra=extra)
    if not entries and category_id:
        entries = select_entries(db, user, scope, extra=True)
    pools = load_pools(db, {e.word.category_id for e in entries})
    known = [e for e in entries if e.box > 0]
    # Druhá priehradka má najširší výber, preto ide posledná a vyrovná zvyšok.
    rng.shuffle(known)
    known.sort(key=lambda e: e.box == 2)
    used: Counter = Counter()
    reviews = [build_item(e, pools.get(e.word.category_id), rng, used) for e in known]
    introduced = [
        introduce(e, pools.get(e.word.category_id), rng, used) for e in entries if e.box <= 0
    ]
    return weave_new(mix_exercises(reviews, rng), introduced, rng)


def _unknown_entries(db: Session, user: User, scope: Scope, size: int, rng) -> list:
    """Slová, ktoré človek nevie: náhodne a z každej sady rovnakým dielom.

    Podľa termínu by dávku zaplnila jedna sada a posunutie nič nezapisuje, takže
    by sa dookola ukazovali tie isté. Poradie v rámci sady dá databáza, aby sa
    neťahali všetky slová: najprv prvé z každej sady, potom druhé z každej."""
    turn = func.row_number().over(partition_by=Word.category_id, order_by=func.random())

    def unknown(model):
        return or_(model.knowledge_level.is_(None), model.knowledge_level != KnowledgeLevel.KNOW)

    picked = []
    if _has_own(scope):
        query = _own_filter(db.query(Word, turn.label("turn")), user.id, scope).filter(unknown(Word))
        picked += [(number, Entry(word, word.box or 0, word.due_at, word.last_tested))
                   for word, number in query.order_by("turn").limit(size)]
    if scope.shared_ids:
        query = _shared_join(db.query(Word, turn.label("turn")), user.id, scope).filter(unknown(WordProgress))
        # Listovanie pokrok nepotrebuje, kartu tvorí len slovo.
        picked += [(number, Entry(word, 0, None, None))
                   for word, number in query.order_by("turn").limit(size)]
    rng.shuffle(picked)
    picked.sort(key=lambda pair: pair[0])
    return [entry for _, entry in picked[:size]]


def build_feed(db: Session, user: User, category_id: Optional[int] = None, rng=random) -> list:
    """Slová na prelistovanie: len tie, ktoré človek nevie, bez úloh.

    Na termíne nezáleží. Známe slovo, ktorému prišiel čas na opakovanie, patrí
    do učenia; tu by vyzeralo, že dvojité klepnutie („Viem") nič neurobilo.
    Na rozdiel od učenia sa sada, kde všetko vie, neprepne na učenie navyše:
    prázdne listovanie znamená „nič také tu nemáš"."""
    scope = category_scope(db, user, category_id) if category_id else user_scope(db, user)
    items = [build_item(entry, None) for entry in _unknown_entries(db, user, scope, FEED_SIZE, rng)]
    rng.shuffle(items)
    return items
