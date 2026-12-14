"""Limity pre Free vs PLUS účet (Fáza 5 — PLUS benefity).

- Free: max CATEGORY_LIMIT_FREE kategórií, WORD_LIMIT_FREE slov/kategóriu,
  AI_DAILY_LIMIT_FREE AI generovaní za deň (prompt + fotka spolu).
  Učiť sa dá z CATEGORY_LIMIT_FREE najnovších sád. Viac ich má len ten, komu
  skončilo PLUS — staršie sa mu zamknú, ale nezmažú.
- PLUS: všetko neobmedzene.
"""
import os
from typing import Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.user import User
from app.utils import utcnow


def _env_int(name: str, default: int) -> int:
    try:
        return max(1, int(os.getenv(name, default)))
    except ValueError:
        return default


CATEGORY_LIMIT_FREE = 5
WORD_LIMIT_FREE = 30
# Dá sa meniť premennou na Cloud Rune bez zmeny kódu (načíta sa pri štarte).
AI_DAILY_LIMIT_FREE = _env_int("AI_DAILY_LIMIT_FREE", 3)


def unlocked_own_category_ids(db: Session, user_id: int) -> list[int]:
    """Vlastné sady, z ktorých sa smie učiť Free účet, od najnovšej.

    To isté pravidlo má prehliadač v app-core.js (`unlockedOwnIds`)."""
    rows = (
        db.query(Category.id)
        .filter(Category.user_id == user_id)
        .order_by(Category.created_at.desc(), Category.id.desc())
        .limit(CATEGORY_LIMIT_FREE)
        .all()
    )
    return [row[0] for row in rows]


def word_limit_for(user: User) -> Optional[int]:
    """None = neobmedzene (PLUS)."""
    return None if user.is_plus else WORD_LIMIT_FREE


def consume_ai_quota(db: Session, user: User) -> None:
    """Započíta jedno AI generovanie do denného limitu Free účtu.

    PLUS = neobmedzene (no-op). Pri Free účte resetuje počítadlo pri zmene dňa
    a vyhodí HTTP 429, ak je limit vyčerpaný. Volať PRED samotným AI volaním."""
    if user.is_plus:
        return

    today = utcnow().date()
    if user.ai_uses_date != today:
        user.ai_uses_date = today
        user.ai_uses_count = 0

    if (user.ai_uses_count or 0) >= AI_DAILY_LIMIT_FREE:
        raise HTTPException(
            status_code=429,
            detail=(
                f"Máš vyčerpaný denný limit {AI_DAILY_LIMIT_FREE} AI generovaní. "
                "Skús to zajtra alebo aktivuj PLUS pre neobmedzené generovanie."
            ),
        )

    user.ai_uses_count = (user.ai_uses_count or 0) + 1
    db.commit()


def refund_ai_quota(db: Session, user: User) -> None:
    """Vráti jedno AI generovanie do denného limitu Free účtu.

    Volať, keď AI generovanie ZLYHALO (všetci provideri padli / kvóta providera
    vyčerpaná) — neúspešný pokus nemá používateľovi ukrojiť z denného limitu.
    Kvóta sa stále odpočítava PRED volaním AI (consume_ai_quota), aby dva
    paralelné requesty limit neobišli; refund je až kompenzácia po zlyhaní."""
    if user.is_plus:
        return

    today = utcnow().date()
    if user.ai_uses_date != today or (user.ai_uses_count or 0) <= 0:
        return

    user.ai_uses_count = user.ai_uses_count - 1
    db.commit()
