"""Prístup k spoločným sadám: sady triedy a zapnuté balíčky.

Obidve sú live odkaz na cudzie kategórie — človek k nim má čítací prístup cez
členstvo v triede alebo zapnutý balíček a jeho pokrok sa ukladá do
word_progress (nie na cudzie Word riadky).
"""
from typing import Optional

from sqlalchemy import or_, select, union
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.pack import Pack, UserPack
from app.models.school_class import ClassCategory, ClassMember
from app.models.user import User
from app.models.word_progress import WordProgress
from app.services.packs import PLUS_KEYS


def shared_category_ids(user_id: int):
    """Poddotaz s ID sád, ktoré človek nevlastní, ale smie sa ich učiť.

    Jediné miesto s týmto pravidlom, aj so zámkom lekcií, ktoré vyžadujú PLUS.
    Je to poddotaz, nie zoznam, aby sa dal vložiť do `in_()` a nestál cestu
    do databázy navyše."""
    return union(
        select(ClassCategory.category_id)
        .join(ClassMember, ClassMember.class_id == ClassCategory.class_id)
        .where(ClassMember.user_id == user_id),
        select(UserPack.category_id)
        .join(Pack, Pack.category_id == UserPack.category_id)
        .join(User, User.id == UserPack.user_id)
        .where(UserPack.user_id == user_id, or_(User.is_plus, Pack.key.notin_(PLUS_KEYS))),
    )


def is_shared_category(db: Session, user_id: int, category_id: int) -> bool:
    """True, ak má user prístup ku kategórii cez triedu alebo zapnutý balíček."""
    return (
        db.query(Category.id)
        .filter(Category.id == category_id, Category.id.in_(shared_category_ids(user_id)))
        .first()
        is not None
    )


def get_shared_category(db: Session, user: User, category_id: int) -> Optional[Category]:
    """Vráti CUDZIU kategóriu, ku ktorej má user prístup cez triedu alebo
    zapnutý balíček, inak None.

    Vlastné kategórie vracia None — tie idú existujúcou (nezmenenou) cestou.
    """
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category or category.user_id == user.id:
        return None
    if not is_shared_category(db, user.id, category_id):
        return None
    return category


def get_progress_map(db: Session, user_id: int, word_ids: list[int]) -> dict[int, WordProgress]:
    """Mapa word_id -> WordProgress daného usera (chýbajúci záznam = netestované)."""
    if not word_ids:
        return {}
    rows = (
        db.query(WordProgress)
        .filter(WordProgress.user_id == user_id, WordProgress.word_id.in_(word_ids))
        .all()
    )
    return {progress.word_id: progress for progress in rows}
