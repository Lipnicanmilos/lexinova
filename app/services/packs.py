"""Hotové balíčky slovíčok, ktoré si človek zapne jedným klikom.

Anglické balíčky sú tie isté témy ako verejné stránky `/slovicka/…`
(services/seo_topics.py), aby sa slová neudržiavali dvakrát.

Balíček je spoločná sada, rovnako ako sada triedy: slová patria účtu appky,
pokrok každého človeka je vo `word_progress`. Nepočíta sa do limitu sád.

Ďalší jazyk = ďalšia skupina s iným `language` a vlastným zoznamom slov; kľúč
balíčka sa začína jazykom, aby sa „v hoteli" po anglicky a po nemecky nemiešali.
"""
from dataclasses import dataclass
from typing import Optional

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.pack import Pack, UserPack
from app.models.user import User
from app.models.word import Word, clean_example
from app.services.seo_topics import get_topic

OWNER_NAME = "LexiNova balíčky"


@dataclass(frozen=True)
class PackDef:
    key: str
    name: str
    icon: str
    words: tuple  # (slovo, preklad, veta)
    language_from: str = "en"
    language_to: str = "sk"
    topic: Optional[str] = None  # slug verejnej stránky s tými istými slovami


def _topic_pack(slug: str, name: str, icon: str) -> PackDef:
    words = tuple((w["en"], w["sk"], w["example"]) for w in get_topic(slug)["words"])
    return PackDef(key=f"en-{slug}", name=name, icon=icon, words=words, topic=slug)


# (id, po slovensky, po anglicky, balíčky)
GROUPS = [
    ("travel", "Cestovanie", "Travel", [
        _topic_pack("cestovanie-a-letisko", "Letisko a cestovanie", "fa-solid fa-plane-departure"),
        _topic_pack("v-hoteli", "V hoteli", "fa-solid fa-bed"),
        _topic_pack("v-restauracii", "V reštaurácii", "fa-solid fa-utensils"),
        _topic_pack("v-meste-a-doprava", "Mesto a doprava", "fa-solid fa-train-subway"),
        _topic_pack("nakupovanie", "Nakupovanie", "fa-solid fa-bag-shopping"),
    ]),
    ("daily", "Každý deň", "Everyday life", [
        _topic_pack("jedlo-a-potraviny", "Jedlo a potraviny", "fa-solid fa-carrot"),
        _topic_pack("rodina", "Rodina", "fa-solid fa-people-roof"),
        _topic_pack("byvanie-a-domacnost", "Bývanie", "fa-solid fa-house-chimney"),
        _topic_pack("pocasie", "Počasie", "fa-solid fa-cloud-sun"),
        _topic_pack("telo", "Ľudské telo", "fa-solid fa-person"),
        _topic_pack("u-lekara", "U lekára", "fa-solid fa-stethoscope"),
        _topic_pack("oblecenie-a-moda", "Oblečenie", "fa-solid fa-shirt"),
        _topic_pack("cas-a-datumy", "Čas a dátumy", "fa-solid fa-calendar-days"),
        _topic_pack("cislovky", "Číslovky", "fa-solid fa-hashtag"),
        _topic_pack("farby-a-tvary", "Farby a tvary", "fa-solid fa-shapes"),
    ]),
    ("work", "Práca", "Work", [
        _topic_pack("pracovny-pohovor", "Pracovný pohovor", "fa-solid fa-handshake"),
        _topic_pack("praca-a-kancelaria", "Kancelária", "fa-solid fa-briefcase"),
        _topic_pack("telefonovanie-a-emaily", "Telefón a e-maily", "fa-solid fa-envelope"),
        _topic_pack("peniaze-a-banka", "Peniaze a banka", "fa-solid fa-coins"),
        _topic_pack("pocitac-a-internet", "Počítač a internet", "fa-solid fa-laptop"),
    ]),
    ("school", "Škola a záľuby", "School and hobbies", [
        _topic_pack("skola", "Škola", "fa-solid fa-school"),
        _topic_pack("zvierata", "Zvieratá", "fa-solid fa-paw"),
        _topic_pack("priroda-a-zivotne-prostredie", "Príroda", "fa-solid fa-leaf"),
        _topic_pack("sport-a-fitness", "Šport", "fa-solid fa-dumbbell"),
        _topic_pack("volny-cas-a-konicky", "Voľný čas", "fa-solid fa-guitar"),
        _topic_pack("emocie-a-pocity", "Emócie", "fa-solid fa-face-smile-beam"),
    ]),
]
PACKS = {pack.key: pack for _, _, _, packs in GROUPS for pack in packs}


def list_packs(db: Session, user_id: int) -> list[dict]:
    """Všetky balíčky po skupinách a ktoré z nich má človek zapnuté."""
    enabled = dict(
        db.query(Pack.key, Pack.category_id)
        .join(UserPack, UserPack.category_id == Pack.category_id)
        .filter(UserPack.user_id == user_id)
        .all()
    )
    return [
        {
            "id": group_id,
            "name_sk": name_sk,
            "name_en": name_en,
            "packs": [
                {
                    "key": pack.key,
                    "name": pack.name,
                    "icon": pack.icon,
                    "total_words": len(pack.words),
                    "sample": [word for word, *_ in pack.words[:3]],
                    "enabled": pack.key in enabled,
                    "category_id": enabled.get(pack.key),
                    "topic_url": f"/slovicka/{pack.topic}" if pack.topic else None,
                }
                for pack in packs
            ],
        }
        for group_id, name_sk, name_en, packs in GROUPS
    ]


def _get_def(key: str) -> PackDef:
    pack = PACKS.get(key)
    if pack is None:
        raise HTTPException(status_code=404, detail="Taký balíček nemáme.")
    return pack


def _owner_id(db: Session, language: str) -> int:
    """Účet, ktorému patria sady balíčkov v jednom jazyku (názov sady je v rámci
    účtu jedinečný). Nemá e-mail ani použiteľné heslo, prihlásiť sa doň nedá."""
    row = (
        db.query(Category.user_id)
        .join(Pack, Pack.category_id == Category.id)
        .filter(Pack.key.startswith(f"{language}-"))
        .first()
    )
    if row:
        return row[0]
    owner = User(name=OWNER_NAME, email=None, is_pseudonymous=True, password="!")
    db.add(owner)
    db.flush()
    return owner.id


def _category_id(db: Session, pack: PackDef) -> int:
    """Sada balíčka; pri prvom zapnutí ju vytvorí."""
    row = db.query(Pack.category_id).filter(Pack.key == pack.key).first()
    if row:
        return row[0]
    owner_id = _owner_id(db, pack.language_from)
    category = Category(name=pack.name, user_id=owner_id)
    db.add(category)
    db.flush()
    db.add(Pack(key=pack.key, category_id=category.id))
    db.add_all([
        Word(
            original_word=word, translation=translation,
            example_sentence=clean_example(example),
            language_from=pack.language_from, language_to=pack.language_to,
            category_id=category.id, user_id=owner_id,
        )
        for word, translation, example in pack.words
    ])
    db.flush()
    return category.id


def enable_pack(db: Session, user_id: int, key: str) -> int:
    """Zapne balíček a vráti ID jeho sady. Druhé zapnutie nič nezmení."""
    pack = _get_def(key)
    # Dvaja naraz (alebo dvojklik) narazia na unikátny kľúč. Druhý pokus už
    # nájde, čo zapísal ten prvý.
    for attempt in (1, 2):
        try:
            category_id = _category_id(db, pack)
            exists = (
                db.query(UserPack.id)
                .filter(UserPack.user_id == user_id, UserPack.category_id == category_id)
                .first()
            )
            if not exists:
                db.add(UserPack(user_id=user_id, category_id=category_id))
            db.commit()
            return category_id
        except IntegrityError:
            db.rollback()
            if attempt == 2:
                raise


def disable_pack(db: Session, user_id: int, key: str) -> None:
    """Vypne balíček. Pokrok vo word_progress ostáva."""
    _get_def(key)
    row = db.query(Pack.category_id).filter(Pack.key == key).first()
    if row:
        db.query(UserPack).filter(
            UserPack.user_id == user_id, UserPack.category_id == row[0]
        ).delete(synchronize_session=False)
        db.commit()
