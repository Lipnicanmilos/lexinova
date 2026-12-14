"""Súbežná náhrada AI: pomalý Gemini nesmie držať človeka minútu."""
import asyncio
import time

import pytest

from app.services.ai_category_service import GeminiRateLimited
from app.services.ai_race import first_answer, has_words, head_start_for


def _run(answers, head_start=0.05, **kwargs):
    """`answers`: {provider: (čakanie, výsledok alebo výnimka)}."""
    log = {"started": [], "cancelled": []}

    async def ask(provider):
        delay, result = answers[provider]
        log["started"].append(provider)
        try:
            await asyncio.sleep(delay)
        except asyncio.CancelledError:
            log["cancelled"].append(provider)
            raise
        if isinstance(result, Exception):
            raise result
        return result

    started = time.perf_counter()
    answer, rate_limited = asyncio.run(
        first_answer(list(answers), ask, what="Test", head_start=head_start, **kwargs)
    )
    return answer, rate_limited, log, time.perf_counter() - started


def test_fast_first_ai_is_the_only_one_asked():
    answer, _, log, _ = _run({"gemini": (0, "g"), "groq": (0, "q")})
    assert answer == "g" and log["started"] == ["gemini"]


def test_slow_first_ai_is_overtaken_and_cancelled():
    answer, _, log, took = _run({"gemini": (5, "g"), "groq": (0, "q")})
    assert answer == "q" and log["cancelled"] == ["gemini"] and took < 1


def test_first_ai_still_wins_when_it_answers_before_the_backup():
    answer, _, log, _ = _run({"gemini": (0.1, "g"), "groq": (5, "q")})
    assert answer == "g" and log["cancelled"] == ["groq"]


def test_failure_does_not_wait_for_the_head_start():
    answer, rate_limited, _, took = _run(
        {"gemini": (0, GeminiRateLimited("kvóta")), "groq": (0, "q")}, head_start=5,
    )
    assert answer == "q" and rate_limited and took < 1


def test_failed_backup_leaves_the_slow_first_ai_running():
    answer, _, log, _ = _run({"gemini": (0.2, "g"), "groq": (0, RuntimeError("413"))})
    assert answer == "g" and log["started"] == ["gemini", "groq"]


@pytest.mark.parametrize("empty", [None, {}, {"words": []}])
def test_answer_without_words_is_not_an_answer(empty):
    good = {"words": [{"original_word": "dog"}]}
    assert _run({"gemini": (0, empty), "groq": (0, good)}, usable=has_words)[0] == good


def test_everything_failed():
    answer, rate_limited, _, _ = _run({"gemini": (0, RuntimeError("x")), "groq": (0, None)})
    assert answer is None and not rate_limited
    assert _run({})[0] is None


def test_smaller_gemini_comes_before_groq(monkeypatch):
    from app.routers.categories import _provider_chain
    from app.services.ai_category_service import GEMINI_LITE_MODEL, gemini_model, model_for

    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setenv("GROQ_API_KEY", "k")
    chain = _provider_chain("gemini")
    assert chain == ["gemini", "gemini-lite", "groq"]
    assert model_for(chain[0]) == gemini_model() and model_for(chain[1]) == GEMINI_LITE_MODEL


def test_bigger_sets_get_more_time():
    assert head_start_for(20) < head_start_for(200) <= 30
