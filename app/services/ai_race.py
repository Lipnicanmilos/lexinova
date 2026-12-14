"""Prvá použiteľná odpoveď od viacerých AI.

Predtým sa náhradná AI (Groq) skúsila, až keď Gemini vypršal limit. Na produkcii
14. 12. 2026 tak sada z fotky trvala 100 s a sada z témy 77 s. Teraz má prvá AI
náskok; keď ho nestihne, pridá sa ďalšia a platí odpoveď, ktorá príde skôr.
Náskok nie je nulový naschvál: Groq prekladá horšie a má malú bezplatnú kvótu.
"""
import asyncio
import re
from typing import Any, Awaitable, Callable, Iterable, Tuple

from app.services.ai_category_service import GeminiRateLimited
from app.services.runtime import logger

# Zdravý Gemini odpovedá za 3 až 7 s.
HEAD_START_S = 10.0
# Krátka správa v rozhovore trvá menej a človek na ňu čaká netrpezlivejšie.
CHAT_HEAD_START_S = 7.0


# Koľko sa čaká na lepšiu odpoveď, keď už jednu použiteľnú (so slabinou) máme.
BETTER_ANSWER_S = 6.0

# Písmená, ktoré slovenčina nemá. Groq si ju mýli s češtinou: na produkcii
# 14. 12. 2026 opakovane preložil „ski pole" ako „lyžiarska hůl".
_CZECH_ONLY = re.compile("[ěřů]", re.IGNORECASE)


def has_words(answer: Any) -> bool:
    return isinstance(answer, dict) and bool(answer.get("words"))


def translated_well(language_to: str) -> Callable[[Any], bool]:
    """Kontrola pre `good`: slovenský preklad bez českých písmen. Pozerá len
    preklady, slovo v cudzom jazyku smie byť české."""
    def check(answer: Any) -> bool:
        if language_to != "sk" or not isinstance(answer, dict):
            return True
        # Sada má zoznam `words`, príkladové vety sú slovník {id: veta}.
        items = answer.get("words") or answer.values()
        texts = [answer.get("category_name")] + [
            item.get(key) for item in items if isinstance(item, dict)
            for key in ("translation", "example_translation")
        ]
        return not any(_CZECH_ONLY.search(text) for text in texts if isinstance(text, str))
    return check


def head_start_for(count: int) -> float:
    """Dlhšia sada sa píše dlhšie: 20 slov má náskok 12 s, 200 slov 30 s."""
    return HEAD_START_S + count / 10


async def first_answer(
    providers: Iterable[str],
    ask: Callable[[str], Awaitable[Any]],
    *,
    what: str,
    head_start: float = HEAD_START_S,
    usable: Callable[[Any], bool] = bool,
    good: Callable[[Any], bool] = lambda answer: True,
) -> Tuple[Any, bool]:
    """Vráti `(odpoveď, vyčerpaná_kvóta)`. Odpoveď je None, keď zlyhali všetky.

    Ďalšia AI sa spustí hneď po zlyhaní alebo prázdnej odpovedi predošlej, inak
    po uplynutí náskoku. Druhá a ďalšie majú náskok polovičný, lebo človek čaká
    od začiatku. Pomalšie volania sa po prvej dobrej odpovedi zrušia.

    Odpoveď, ktorá je `usable`, ale nie `good`, ostane v zálohe: ostatné AI
    dostanú ešte `BETTER_ANSWER_S` a keď nič lepšie nepríde, použije sa tá.
    """
    queue = list(providers)
    wait_s = head_start
    running: dict = {}
    rate_limited = False
    spare = None
    try:
        while queue or running:
            if queue:
                provider = queue.pop(0)
                running[asyncio.ensure_future(ask(provider))] = provider
            timeout = wait_s if queue else (None if spare is None else BETTER_ANSWER_S)
            wait_s = head_start / 2
            done, _ = await asyncio.wait(running, timeout=timeout, return_when=asyncio.FIRST_COMPLETED)
            # V poradí spustenia: keď dobehnú naraz, prednosť má lepšia AI.
            for task in [t for t in running if t in done]:
                provider = running.pop(task)
                try:
                    answer = task.result()
                except GeminiRateLimited:
                    rate_limited = True
                    logger.warning("%s: provider=%s has no quota left", what, provider)
                    continue
                except Exception as exc:
                    logger.error("%s failed (provider=%s)", what, provider, exc_info=exc)
                    continue
                if not usable(answer):
                    logger.warning("%s: provider=%s returned nothing usable", what, provider)
                    continue
                if good(answer):
                    return answer, rate_limited
                logger.warning("%s: provider=%s answered poorly, waiting for a better one", what, provider)
                # Ostáva prvá, neskoršia rovnako slabá odpoveď ju neprepíše.
                spare = answer if spare is None else spare
            if not done and not queue:
                break
            if not done:
                logger.warning("%s: %s is slow, asking %s too", what, ", ".join(running.values()), queue[0])
        return spare, rate_limited
    finally:
        for task in running:
            task.cancel()
        if running:
            await asyncio.gather(*running, return_exceptions=True)
