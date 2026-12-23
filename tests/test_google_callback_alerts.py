"""E-mail o chybe príde len pri skutočnom zlyhaní prihlásenia cez Google.

Google vráti vždy `code` alebo `error`. Kto otvorí adresu návratu bez nich,
z Google neprišiel (najskôr robot), a taký e-mail len zakrýval skutočné chyby.
Upozornenie posiela logger pri úrovni ERROR, preto testy sledujú ju.
"""
import logging

import pytest

from app.routers.auth import OAUTH_STATE_COOKIE

CALLBACK = "/auth/google/callback"


def _open(client, caplog, url):
    with caplog.at_level(logging.INFO):
        response = client.get(url, follow_redirects=False)
    # Len hlášky o Google: plánovač v testoch nemá svoju tabuľku a hlási to tiež.
    alerts = [
        r.getMessage() for r in caplog.records
        if r.levelno >= logging.ERROR and "Google" in r.getMessage()
    ]
    return response, alerts


@pytest.mark.parametrize("url", [CALLBACK, f"{CALLBACK}?state=abc", f"{CALLBACK}?code="])
def test_visit_that_did_not_come_from_google_is_only_logged(client, caplog, url):
    response, alerts = _open(client, caplog, url)

    assert response.headers["location"] == "/login"
    assert alerts == []
    assert "bez code aj error" in caplog.text


def test_it_does_not_break_a_login_running_next_to_it(client, caplog):
    client.cookies.set(OAUTH_STATE_COOKIE, "rozbehnute-prihlasenie")

    response, _ = _open(client, caplog, CALLBACK)

    assert OAUTH_STATE_COOKIE not in response.headers.get("set-cookie", "")


def test_signed_in_person_goes_to_the_dashboard(client, caplog):
    client.post("/api/v1/register", json={"email": "cb-in@example.com", "password": "Abcdef12"})

    response, alerts = _open(client, caplog, CALLBACK)

    assert response.headers["location"] == "/dashboard"
    assert alerts == []


@pytest.mark.parametrize("query", ["code=abc&state=neznamy", "error=server_error"])
def test_real_failure_still_sends_an_alert(client, caplog, query):
    response, alerts = _open(client, caplog, f"{CALLBACK}?{query}")

    assert response.headers["location"] == "/login?error=google_auth_failed"
    assert len(alerts) == 1 and alerts[0].startswith("Google auth error:")
