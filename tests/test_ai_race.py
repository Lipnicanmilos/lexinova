"""Súbežná náhrada AI: pomalý Gemini nesmie držať človeka minútu."""
import asyncio
import time

import pytest

from app.services.ai_category_service import GeminiRateLimited
from app.services.ai_race import first_answer, has_words, head_start_for, translated_well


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


def _words(*translations):
    return {"category_name": "Lyže", "words": [{"original_word": "x", "translation": t} for t in translations]}


CZECH, SLOVAK = _words("lyže", "lyžiarska hůl"), _words("lyže", "lyžiarska palica")
SK = {"usable": has_words, "good": translated_well("sk")}


def test_czech_answer_waits_for_a_better_one():
    answer, _, log, _ = _run({"gemini": (0.3, SLOVAK), "groq": (0, CZECH)}, **SK)
    assert answer == SLOVAK and log["started"] == ["gemini", "groq"]


def test_czech_answer_asks_the_next_ai_at_once():
    answer, _, _, took = _run({"gemini": (0, CZECH), "groq": (0, SLOVAK)}, head_start=5, **SK)
    assert answer == SLOVAK and took < 1


def test_czech_answer_is_better_than_none(monkeypatch):
    monkeypatch.setattr("app.services.ai_race.BETTER_ANSWER_S", 0.1)
    answer, _, log, took = _run({"gemini": (5, SLOVAK), "groq": (0, CZECH)}, **SK)
    assert answer == CZECH and log["cancelled"] == ["gemini"] and took < 1
    assert _run({"gemini": (0, RuntimeError("x")), "groq": (0, CZECH)}, **SK)[0] == CZECH


def test_second_ai_gets_half_the_head_start():
    _, _, _, took = _run(
        {"gemini": (0, GeminiRateLimited("kvóta")), "gemini-lite": (5, "l"), "groq": (0, "q")}, head_start=0.4,
    )
    assert 0.15 < took < 0.38


def test_czech_is_recognised_only_where_it_matters():
    sk = translated_well("sk")
    assert sk(SLOVAK) and not sk(CZECH) and not sk(_words("Řeka"))
    assert translated_well("cs")(CZECH)
    assert sk({"words": [{"original_word": "řeka", "translation": "rieka"}]})  # učí sa česky
    assert not sk({7: {"example_sentence": "It is big.", "example_translation": "Je to větší."}})
    assert sk({7: {"example_sentence": "It is big.", "example_translation": "Je to veľké."}})


def test_prompts_ask_for_slovak_not_czech():
    from app.services import ai_category_service as acs

    for prompt in (
        acs._build_prompt("lyže", "en", "sk", 10), acs._build_translate_prompt(["ski pole"], "en", "sk"),
        acs._build_examples_prompt([{"id": 1, "original_word": "a", "translation": "b"}], "en", "sk"),
        acs._build_image_prompt("en", "sk", 10), acs._build_video_prompt("t", "en", "sk", 10),
    ):
        assert "NOT Czech" in prompt
    assert "Czech" not in acs._build_prompt("lyže", "en", "cs", 10)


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
