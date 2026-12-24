"""Ľudský hlas Lexi: Google Cloud Text-to-Speech.

Zapína ho `LEXI_VOICE`; bez neho (alebo po vyčerpaní mesačného stropu) číta
odpovede hlas prehliadača, appka teda beží rovnako ako predtým:

- `chirp`   — Chirp 3 HD, najprirodzenejší. Tá istá osoba hovorí všetkými
              jazykmi vrátane slovenčiny. Podmienky Google Cloud zakazujú
              generatívnu AI v službách pre ľudí do 18 rokov a nie je potvrdené,
              či sa to týka aj Chirp 3.
- `neural2` — staršie hlasy (slovenčina WaveNet), menej živé.

Prihlasuje sa servisným účtom Cloud Runu, žiadny kľúč netreba; v projekte musí
byť zapnuté „Cloud Text-to-Speech API". Google dáva milión znakov mesačne
zadarmo, potom účtuje, preto `VOICE_MONTHLY_CHARS` (tabuľka `voice_usage`).
"""
import asyncio
import base64
import os
import time
from typing import Optional

import httpx
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.tutor import VoiceUsage
from app.services.runtime import logger
from app.utils import utcnow

_LOCALES = {"en": "en-US", "de": "de-DE", "fr": "fr-FR", "es": "es-ES", "it": "it-IT", "sk": "sk-SK"}
_CHIRP_VOICE = "Leda"
VOICES = {
    "chirp": {code: f"{locale}-Chirp3-HD-{_CHIRP_VOICE}" for code, locale in _LOCALES.items()},
    "neural2": {
        "en": "en-US-Neural2-F", "de": "de-DE-Neural2-G", "fr": "fr-FR-Neural2-F",
        "es": "es-ES-Neural2-E", "it": "it-IT-Neural2-A", "sk": "sk-SK-Wavenet-B",
    },
}
TTS_URL = "https://texttospeech.googleapis.com/v1/text:synthesize"
TOKEN_URL = "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"
# Pod miliónom, ktorý je zadarmo: Google počíta mesiac v inom časovom pásme.
MONTHLY_CHARS_DEFAULT = 900_000
VOICE_TEXT_MAX_LENGTH = 400
VOICE_TIMEOUT_S = 6


class VoiceUnavailable(Exception):
    """Hlas je vypnutý alebo je vyčerpaný strop — klient prejde na hlas prehliadača."""


def _family() -> Optional[dict]:
    return VOICES.get(os.getenv("LEXI_VOICE", "").strip().lower())


def is_enabled() -> bool:
    return _family() is not None and _month() != _exhausted_month


def monthly_limit() -> int:
    try:
        return max(0, int(os.getenv("VOICE_MONTHLY_CHARS", MONTHLY_CHARS_DEFAULT)))
    except ValueError:
        return MONTHLY_CHARS_DEFAULT


def _month() -> str:
    return utcnow().strftime("%Y-%m")


# Mesiac, v ktorom sa strop minul: ďalšie požiadavky už netreba ani počítať.
_exhausted_month: Optional[str] = None


def reserve(db: Session, characters: int) -> bool:
    """Pripočíta znaky k mesiacu, ak sa zmestia pod strop. Jeden atomický UPDATE,
    aby strop platil aj naprieč súbežnými inštanciami."""
    global _exhausted_month
    month, limit = _month(), monthly_limit()

    def add() -> bool:
        changed = (
            db.query(VoiceUsage)
            .filter(VoiceUsage.month == month, VoiceUsage.characters + characters <= limit)
            .update({VoiceUsage.characters: VoiceUsage.characters + characters}, synchronize_session=False)
        )
        db.commit()
        return changed > 0

    if add():
        return True
    if db.query(VoiceUsage.month).filter(VoiceUsage.month == month).first() is None:
        try:
            db.add(VoiceUsage(month=month, characters=0))
            db.commit()
        except IntegrityError:   # riadok medzitým založila iná inštancia
            db.rollback()
        if add():
            return True
    _exhausted_month = month
    logger.warning("Lexi voice: monthly limit of %s characters reached (%s)", limit, month)
    return False


_token = {"value": "", "expires": 0.0}


async def _access_token(client: httpx.AsyncClient) -> str:
    if time.monotonic() < _token["expires"]:
        return _token["value"]
    resp = await client.get(TOKEN_URL, headers={"Metadata-Flavor": "Google"})
    resp.raise_for_status()
    body = resp.json()
    _token.update(value=body["access_token"], expires=time.monotonic() + max(0, int(body["expires_in"]) - 120))
    return _token["value"]


async def _synthesize(text: str, language: str, rate: float) -> bytes:
    name = _family()[language]
    async with httpx.AsyncClient(timeout=VOICE_TIMEOUT_S) as client:
        resp = await client.post(
            TTS_URL,
            headers={"Authorization": f"Bearer {await _access_token(client)}"},
            json={
                "input": {"text": text},
                "voice": {"languageCode": _LOCALES[language], "name": name},
                "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate},
            },
        )
    if resp.status_code >= 400:
        # Text chyby od Google povie, či nie je zapnuté API alebo chýba právo.
        raise RuntimeError(f"Google TTS {resp.status_code}: {resp.text[:300]}")
    return base64.b64decode(resp.json()["audioContent"])


async def speak(db: Session, text: str, language: str, rate: float = 1.0) -> bytes:
    """Text → MP3. Strop sa overuje súbežne s výrobou zvuku, aby naň Lexi
    nečakala; nad strop tak môže prejsť nanajvýš pár práve bežiacich viet."""
    if not is_enabled() or language not in _LOCALES:
        raise VoiceUnavailable()
    audio = asyncio.ensure_future(_synthesize(text, language, rate))
    try:
        allowed = await asyncio.to_thread(reserve, db, len(text))
        if not allowed:
            raise VoiceUnavailable()
        return await audio
    finally:
        if not audio.done():
            audio.cancel()
        elif not audio.cancelled():
            audio.exception()   # prečítaná, nech asyncio nehlási zabudnutú chybu
