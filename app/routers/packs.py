"""Balíčky slovíčok: zoznam a prepínač (services/packs.py)."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.user import User
from app.services.packs import disable_pack, enable_pack, list_packs
from app.services.session_auth import get_authenticated_user

router = APIRouter(prefix="/api/v1/packs", tags=["packs"])


@router.get("")
def get_packs(db: Session = Depends(get_db), current_user: User = Depends(get_authenticated_user)):
    return {"groups": list_packs(db, current_user.id)}


@router.put("/{key}")
def turn_on(key: str, db: Session = Depends(get_db), current_user: User = Depends(get_authenticated_user)):
    return {"key": key, "enabled": True, "category_id": enable_pack(db, current_user.id, key)}


@router.delete("/{key}")
def turn_off(key: str, db: Session = Depends(get_db), current_user: User = Depends(get_authenticated_user)):
    disable_pack(db, current_user.id, key)
    return {"key": key, "enabled": False}
