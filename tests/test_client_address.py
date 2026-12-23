"""Limity sa nedajú obísť vymyslenou adresou v hlavičke `X-Forwarded-For`.

Google hlavičku od návštevníka nechá a skutočnú adresu pridá na koniec. Appka
brala prvú, takže s vymyslenou adresou pri každej požiadavke neplatil žiadny
limit, ani ten, ktorý bráni hádaniu hesiel.
"""
import pytest
from starlette.requests import Request
from starlette.testclient import TestClient
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

from app.services.client_address import client_address
from app.services.runtime import limiter

VISITOR = "91.127.10.20"
NEIGHBOUR = "91.127.10.21"


def _request(*forwarded):
    return Request(
        {
            "type": "http",
            "method": "GET",
            "path": "/",
            "query_string": b"",
            "client": ("169.254.1.1", 0),
            "headers": [(b"x-forwarded-for", value.encode()) for value in forwarded],
        }
    )


@pytest.mark.parametrize(
    "forwarded, expected",
    [
        ([VISITOR], VISITOR),
        ([f"8.8.8.8, {VISITOR}"], VISITOR),
        ([f"8.8.8.8, 1.1.1.1,{VISITOR}"], VISITOR),
        (["8.8.8.8", VISITOR], VISITOR),  # hlavička poslaná dvakrát
        ([f"8.8.8.8, {VISITOR}, 169.254.1.1"], VISITOR),  # vnútorný server na konci
        ([f"nezmysel, , {VISITOR}"], VISITOR),
        ([f"::ffff:{VISITOR}"], VISITOR),
        ([], "169.254.1.1"),  # bez hlavičky (lokálne) platí spojenie
        (["nezmysel"], "169.254.1.1"),
    ],
)
def test_address_is_the_one_google_added(forwarded, expected):
    assert client_address(_request(*forwarded)) == expected


def test_ipv6_counts_by_household_not_by_device_address():
    first = client_address(_request("2a02:ab88:1:2:aaaa::1"))
    assert first == client_address(_request("2a02:ab88:1:2:bbbb::9"))
    assert first != client_address(_request("2a02:ab88:1:3:aaaa::1"))


@pytest.fixture
def production(rate_limited_client):
    """Appka za tým istým medzikusom, aký pre ňu v Dockerfile spúšťa uvicorn."""
    limiter.reset()
    yield TestClient(ProxyHeadersMiddleware(rate_limited_client.app, trusted_hosts="*"))
    limiter.reset()


def _wrong_login(client, forwarded):
    return client.post(
        "/api/v1/login",
        json={"email": "nikto@example.com", "password": "Zle12345"},
        headers={"X-Forwarded-For": forwarded},
    ).status_code


def test_made_up_address_does_not_help_guessing_passwords(production):
    codes = [_wrong_login(production, f"8.8.4.{i}, {VISITOR}") for i in range(12)]

    assert codes == [400] * 10 + [429] * 2


def test_one_blocked_visitor_does_not_block_the_others(production):
    for _ in range(11):
        blocked = _wrong_login(production, VISITOR)
    assert blocked == 429

    assert _wrong_login(production, NEIGHBOUR) == 400
    # Ani ten, za koho sa útočník vydáva, nesmie prísť o svoje pokusy.
    for _ in range(11):
        _wrong_login(production, f"8.8.8.8, {VISITOR}")
    assert _wrong_login(production, "8.8.8.8") == 400
