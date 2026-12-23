"""Skratky po podržaní ikony appky.

„Opakovanie“ viedlo na `/repeat` bez sady a človek uvidel len „Invalid
parameters“. Skratka nemá odkiaľ vedieť, o ktorú sadu ide, takže smie viesť len
na obrazovku, ktorá sa bez nej zaobíde.
"""
import json
from pathlib import Path

import pytest

STATIC = Path(__file__).parent.parent / "app" / "static"
SHORTCUTS = json.loads((STATIC / "manifest.json").read_text(encoding="utf-8"))["shortcuts"]


@pytest.mark.parametrize("shortcut", SHORTCUTS, ids=lambda s: s["url"])
def test_shortcut_opens_a_screen_that_needs_no_set(client, shortcut):
    client.post("/api/v1/register", json={"email": "shortcut@example.com", "password": "Abcdef12"})
    client.post("/api/v1/login", json={"email": "shortcut@example.com", "password": "Abcdef12"})

    assert shortcut["url"] != "/repeat"
    assert client.get(shortcut["url"], follow_redirects=False).status_code == 200


def test_listening_without_a_set_sends_people_to_their_sets(client):
    """Staré inštalácie majú skratku na `/repeat` uloženú ďalej. Server pritom
    presmerovať nesmie: `/repeat` bez parametrov je kostra pre offline."""
    script = (STATIC / "js" / "page-repeat.js").read_text(encoding="utf-8")
    assert "Invalid parameters" not in script
    assert "if (!categoryId) { window.location.replace('/sady'); return; }" in script

    client.post("/api/v1/register", json={"email": "listen@example.com", "password": "Abcdef12"})
    client.post("/api/v1/login", json={"email": "listen@example.com", "password": "Abcdef12"})
    assert client.get("/repeat", follow_redirects=False).status_code == 200
