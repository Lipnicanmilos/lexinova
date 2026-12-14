"""Načítavacia čiara navrchu (`static/js/load-bar.js`): po klepnutí hneď vidno,
že appka pracuje."""
import io

import pytest


def _script(name):
    return io.open(f"app/static/js/{name}.js", encoding="utf-8").read()


@pytest.mark.parametrize("path", ["/", "/login", "/pricing"])
def test_pages_load_the_bar(client, path):
    assert '<script defer src="/static/js/load-bar.js' in client.get(path).text


@pytest.mark.parametrize("page, leave, waits", [
    ("page-feed", "async function leave(", "await submitBeforeLeaving()"),
    ("page-learn", "async function leave(", "await Promise.race("),
    ("page-flashcard_test", "async function goDashboard(", "await Promise.race("),
])
def test_bar_starts_before_waiting_for_the_save(page, leave, waits):
    """Krížik čaká na uloženie aj tri sekundy; bez čiary vyzeral nestlačený."""
    body = _script(page)
    body = body[body.index(leave):]
    assert body.index("LoadBar?.start()") < body.index(waits)
