from app.database.connection import Base
from app.utils import utcnow
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import backref, relationship


class Pack(Base):
    """Hotový balíček slovíčok (obsah je v services/packs.py).

    Slová má v bežnej sade, ktorej vlastník je účet appky. Sada vznikne, keď si
    balíček prvý človek zapne, potom ju majú všetci spoločnú.
    """
    __tablename__ = "packs"

    key = Column(String(60), primary_key=True)
    category_id = Column(Integer, ForeignKey("categories.id", ondelete="CASCADE"), nullable=False, unique=True)


class UserPack(Base):
    """Zapnutý balíček. Vypnutie zmaže len tento riadok: pokrok je vo
    word_progress a po opätovnom zapnutí sa pokračuje tam, kde človek skončil."""
    __tablename__ = "user_packs"
    __table_args__ = (
        UniqueConstraint("user_id", "category_id", name="uq_user_packs_user_category"),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id", ondelete="CASCADE"), nullable=False, index=True)
    created_at = Column(DateTime, default=utcnow)

    user = relationship("User", backref=backref("packs", cascade="all, delete-orphan"))
