"""Hotové balíčky slovíčok, ktoré si človek zapne jedným klikom.

Anglické balíčky sú tie isté témy ako verejné stránky `/slovicka/…`
(services/seo_topics.py), aby sa slová neudržiavali dvakrát. Ostatné jazyky
majú vlastné slová v services/pack_words_<jazyk>.py.

Balíček je spoločná sada, rovnako ako sada triedy: slová patria účtu appky,
pokrok každého človeka je vo `word_progress`. Nepočíta sa do limitu sád.

Témy sú v každom jazyku rovnaké, líšia sa slová. Len po anglicky je Maturita
a veľké balíčky (services/pack_words_en_plus.py). Kľúč balíčka sa začína
jazykom, aby sa „v hoteli" po anglicky a po nemecky nemiešali.

Veľký balíček má lekcie po 20 slov a každá lekcia je pre appku samostatný
balíček. Prvá je zadarmo, ostatné vyžadujú PLUS. Kto o PLUS príde, tomu sa
zamknú (services/class_access.py), pokrok v nich ostáva.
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
from app.services.pack_words_de import WORDS as GERMAN_WORDS
from app.services.pack_words_en_plus import LESSONS as ENGLISH_LESSONS
from app.services.pack_words_es import WORDS as SPANISH_WORDS
from app.services.pack_words_fr import WORDS as FRENCH_WORDS
from app.services.pack_words_it import WORDS as ITALIAN_WORDS
from app.services.pack_words_zh import WORDS as CHINESE_WORDS
from app.services.seo_topics import get_topic

OWNER_NAME = "LexiNova balíčky"


@dataclass(frozen=True)
class PackDef:
    key: str
    name: str
    icon: str
    words: tuple  # (slovo, preklad, veta) a pri čínštine ešte preklad vety
    language_from: str = "en"
    language_to: str = "sk"
    topic: Optional[str] = None  # slug verejnej stránky s tými istými slovami
    set_name: Optional[str] = None  # názov sady, ak sa má líšiť od názvu v zozname
    plus: bool = False  # lekcia veľkého balíčka, ktorú odomyká PLUS


# (id, po slovensky, po anglicky, [(téma, názov, ikona)]) — rovnaké v každom jazyku
_TOPIC_GROUPS = [
    ("travel", "Cestovanie", "Travel", [
        ("cestovanie-a-letisko", "Letisko a cestovanie", "fa-solid fa-plane-departure"),
        ("v-hoteli", "V hoteli", "fa-solid fa-bed"),
        ("v-restauracii", "V reštaurácii", "fa-solid fa-utensils"),
        ("v-meste-a-doprava", "Mesto a doprava", "fa-solid fa-train-subway"),
        ("nakupovanie", "Nakupovanie", "fa-solid fa-bag-shopping"),
    ]),
    ("daily", "Každý deň", "Everyday life", [
        ("jedlo-a-potraviny", "Jedlo a potraviny", "fa-solid fa-carrot"),
        ("rodina", "Rodina", "fa-solid fa-people-roof"),
        ("byvanie-a-domacnost", "Bývanie", "fa-solid fa-house-chimney"),
        ("pocasie", "Počasie", "fa-solid fa-cloud-sun"),
        ("telo", "Ľudské telo", "fa-solid fa-person"),
        ("u-lekara", "U lekára", "fa-solid fa-stethoscope"),
        ("oblecenie-a-moda", "Oblečenie", "fa-solid fa-shirt"),
        ("cas-a-datumy", "Čas a dátumy", "fa-solid fa-calendar-days"),
        ("cislovky", "Číslovky", "fa-solid fa-hashtag"),
        ("farby-a-tvary", "Farby a tvary", "fa-solid fa-shapes"),
    ]),
    ("work", "Práca", "Work", [
        ("pracovny-pohovor", "Pracovný pohovor", "fa-solid fa-handshake"),
        ("praca-a-kancelaria", "Kancelária", "fa-solid fa-briefcase"),
        ("telefonovanie-a-emaily", "Telefón a e-maily", "fa-solid fa-envelope"),
        ("peniaze-a-banka", "Peniaze a banka", "fa-solid fa-coins"),
        ("pocitac-a-internet", "Počítač a internet", "fa-solid fa-laptop"),
    ]),
    ("school", "Škola a záľuby", "School and hobbies", [
        ("skola", "Škola", "fa-solid fa-school"),
        ("zvierata", "Zvieratá", "fa-solid fa-paw"),
        ("priroda-a-zivotne-prostredie", "Príroda", "fa-solid fa-leaf"),
        ("sport-a-fitness", "Šport", "fa-solid fa-dumbbell"),
        ("volny-cas-a-konicky", "Voľný čas", "fa-solid fa-guitar"),
        ("emocie-a-pocity", "Emócie", "fa-solid fa-face-smile-beam"),
    ]),
]


def _english_pack(slug: str, name: str, icon: str) -> PackDef:
    words = tuple((w["en"], w["sk"], w["example"]) for w in get_topic(slug)["words"])
    return PackDef(key=f"en-{slug}", name=name, icon=icon, words=words, topic=slug)


def _maker(language: str, label: str, words: dict):
    """Balíčky jazyka, ktorý má vlastný zoznam slov. Názov sady nesie aj jazyk."""
    def make(slug: str, name: str, icon: str) -> PackDef:
        return PackDef(
            key=f"{language}-{slug}", name=name, icon=icon, words=words[slug],
            language_from=language, set_name=f"{name} – {label}",
        )
    return make


def _lessons(pack_id: str, label: str) -> list[PackDef]:
    """Lekcie veľkého balíčka. Číslo v kľúči je poradie, novú lekciu pridávať na koniec."""
    return [
        PackDef(
            key=f"en-{pack_id}-{number}", name=f"{number}. {name}", icon=icon, words=words,
            set_name=f"{label}: {name}", plus=number > 1,
        )
        for number, (name, icon, words) in enumerate(ENGLISH_LESSONS[pack_id], start=1)
    ]


_LANGUAGES = [
    ("en", _english_pack),
    ("de", _maker("de", "nemčina", GERMAN_WORDS)),
    ("es", _maker("es", "španielčina", SPANISH_WORDS)),
    ("it", _maker("it", "taliančina", ITALIAN_WORDS)),
    ("fr", _maker("fr", "francúzština", FRENCH_WORDS)),
    ("zh", _maker("zh", "čínština", CHINESE_WORDS)),
]


_TOPIC_PACKS = [
    (language, group_id, name_sk, name_en, [make(*topic) for topic in topics])
    for language, make in _LANGUAGES
    for group_id, name_sk, name_en, topics in _TOPIC_GROUPS
]
# (jazyk, id, po slovensky, po anglicky, balíčky), v poradí, v akom sa ukážu.
# Cestovanie je prvé: Dnes nový účet posiela po „letisko alebo hotel" a veľké
# balíčky, kde je zadarmo len prvá lekcia, by mu ho odsunuli pod obrazovku.
GROUPS = _TOPIC_PACKS[:1] + [
    # Maturita je len po anglicky: ostatné jazyky majú témy spoločné, túto nie.
    ("en", "exam", "Maturita", "School-leaving exam", [
        _english_pack("maturita", "Slovíčka na maturitu", "fa-solid fa-graduation-cap"),
    ]),
    ("en", "maturita-b1", "Maturita B1", "School-leaving exam B1", _lessons("maturita-b1", "Maturita B1")),
    ("en", "praca-v-zahranici", "Práca v zahraničí", "Working abroad", _lessons("praca-v-zahranici", "Práca v zahraničí")),
    ("en", "frazove-slovesa", "Frázové slovesá", "Phrasal verbs", _lessons("frazove-slovesa", "Frázové slovesá")),
] + _TOPIC_PACKS[1:]
PACKS = {pack.key: pack for *_, packs in GROUPS for pack in packs}
PLUS_KEYS = [pack.key for pack in PACKS.values() if pack.plus]
# Ikona v zozname, kde je veľký balíček jeden rozbaľovací riadok.
_LESSON_GROUP_ICONS = {
    "maturita-b1": "fa-solid fa-graduation-cap",
    "praca-v-zahranici": "fa-solid fa-briefcase",
    "frazove-slovesa": "fa-solid fa-comments",
}

# Sem patrí jazyk, ktorého slová ešte nie sú skontrolované. Nedá sa zapnúť:
# sada sa vytvorí pri prvom zapnutí a neskoršia oprava by sa do nej nepreniesla.
HIDDEN_LANGUAGES: set[str] = set()


def list_packs(db: Session, user: User) -> list[dict]:
    """Všetky balíčky po skupinách a ktoré z nich má človek zapnuté."""
    enabled = dict(
        db.query(Pack.key, Pack.category_id)
        .join(UserPack, UserPack.category_id == Pack.category_id)
        .filter(UserPack.user_id == user.id)
        .all()
    )
    if not user.is_plus:
        # Zapnuté z čias, keď PLUS mal: učiť sa z nich nedá, tak nech to ani nevyzerá.
        for key in PLUS_KEYS:
            enabled.pop(key, None)
    return [
        {
            "id": group_id,
            "language": language,
            "name_sk": name_sk,
            "name_en": name_en,
            "lessons_icon": _LESSON_GROUP_ICONS.get(group_id),
            "packs": [
                {
                    "key": pack.key,
                    "name": pack.name,
                    "icon": pack.icon,
                    "total_words": len(pack.words),
                    "sample": [word for word, *_ in pack.words[:3]],
                    "enabled": pack.key in enabled,
                    "locked": pack.plus and not user.is_plus,
                    "category_id": enabled.get(pack.key),
                    "topic_url": f"/slovicka/{pack.topic}" if pack.topic else None,
                }
                for pack in packs
            ],
        }
        for language, group_id, name_sk, name_en, packs in GROUPS
        if language not in HIDDEN_LANGUAGES
    ]


def _get_def(key: str) -> PackDef:
    pack = PACKS.get(key)
    if pack is None or pack.language_from in HIDDEN_LANGUAGES:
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
    category = Category(name=pack.set_name or pack.name, user_id=owner_id)
    db.add(category)
    db.flush()
    db.add(Pack(key=pack.key, category_id=category.id))
    db.add_all([
        Word(
            original_word=word, translation=translation,
            example_sentence=clean_example(example),
            example_translation=clean_example(example_translation[0]) if example_translation else None,
            language_from=pack.language_from, language_to=pack.language_to,
            category_id=category.id, user_id=owner_id,
        )
        for word, translation, example, *example_translation in pack.words
    ])
    db.flush()
    return category.id


def enable_pack(db: Session, user: User, key: str) -> int:
    """Zapne balíček a vráti ID jeho sady. Druhé zapnutie nič nezmení."""
    pack = _get_def(key)
    if pack.plus and not user.is_plus:
        raise HTTPException(status_code=403, detail="Túto lekciu odomkne PLUS.")
    user_id = user.id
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
