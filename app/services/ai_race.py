"""Prvá použiteľná odpoveď od viacerých AI.

Predtým sa náhradná AI (Groq) skúsila, až keď Gemini vypršal limit. Na produkcii
14. 12. 2026 tak sada z fotky trvala 100 s a sada z témy 77 s. Teraz má prvá AI
náskok; keď ho nestihne, pridá sa ďalšia a platí odpoveď, ktorá príde skôr.
Náskok nie je nulový naschvál: Groq prekladá horšie a má malú bezplatnú kvótu.
"""
import asyncio
from typing import Any, Awaitable, Callable, Iterable, Tuple

from app.services.ai_category_service import GeminiRateLimited
from app.services.runtime import logger

# Zdravý Gemini odpovedá za 3 až 7 s.
HEAD_START_S = 10.0
# Krátka správa v rozhovore trvá menej a človek na ňu čaká netrpezlivejšie.
CHAT_HEAD_START_S = 7.0


# Ďalšie v poradí už tak dlho nečakajú, človek čaká od začiatku.
NEXT_START_S = 5.0


def has_words(answer: Any) -> bool:
    return isinstance(answer, dict) and bool(answer.get("words"))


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
) -> Tuple[Any, bool]:
    """Vráti `(odpoveď, vyčerpaná_kvóta)`. Odpoveď je None, keď zlyhali všetky.

    Ďalšia AI sa spustí hneď po zlyhaní alebo prázdnej odpovedi predošlej, inak
    po uplynutí náskoku. Pomalšie volania sa po prvej dobrej odpovedi zrušia.
    """
    queue = list(providers)
    wait_s = head_start
    running: dict = {}
    rate_limited = False
    try:
        while queue or running:
            if queue:
                provider = queue.pop(0)
                running[asyncio.ensure_future(ask(provider))] = provider
            done, _ = await asyncio.wait(
                running, timeout=wait_s if queue else None, return_when=asyncio.FIRST_COMPLETED,
            )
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
                if usable(answer):
                    return answer, rate_limited
                logger.warning("%s: provider=%s returned nothing usable", what, provider)
            if not done and queue:
                wait_s = min(wait_s, NEXT_START_S)
                logger.warning("%s: %s is slow, asking %s too", what, ", ".join(running.values()), queue[0])
        return None, rate_limited
    finally:
        for task in running:
            task.cancel()
        if running:
            await asyncio.gather(*running, return_exceptions=True)
