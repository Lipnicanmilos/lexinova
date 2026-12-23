"""Registrácia cez Google sa meria a prihlásenie nie.

Merala sa len registrácia e-mailom. Google vracia nového aj starého človeka na tú
istú adresu, takže ich vie rozlíšiť len server; stránke to povie značkou za
mriežkou.
"""
from types import SimpleNamespace

import pytest

import app.routers.auth as auth
from app.models.user import User


@pytest.fixture
def google(client, monkeypatch):
    """Celý návrat z Google s podstrčeným účtom; vráti konečnú adresu."""

    class NoMail:
        def __init__(self, *args):
            pass

        async def send_message(self, message):
            pass

    monkeypatch.setattr(auth, "FastMail", NoMail)

    def come_back(email, next_path=None):
        async def authorize_access_token(request):
            return {"access_token": "x"}

        async def userinfo(token):
            return {"email": email, "name": "Nova"}

        fake = SimpleNamespace(authorize_access_token=authorize_access_token, userinfo=userinfo)
        monkeypatch.setattr(auth, "oauth", SimpleNamespace(google=fake))
        client.cookies.clear()
        if next_path:
            client.cookies.set(auth.OAUTH_NEXT_COOKIE, auth._next_signer.dumps(next_path))
        finalize = client.get("/auth/google/callback?state=s&code=c", follow_redirects=False)
        assert finalize.headers["location"].startswith("/auth/finalize?t=")
        done = client.get(finalize.headers["location"], follow_redirects=False)
        assert done.status_code == 303
        return done.headers["location"]

    return come_back


def test_first_visit_is_marked_and_the_next_one_is_not(google, db_factory):
    assert google("g-new@example.com") == "/dashboard#registracia=google"
    with db_factory() as db:
        assert db.query(User).filter(User.email == "g-new@example.com").count() == 1

    assert google("g-new@example.com") == "/dashboard"


def test_signing_in_to_an_email_account_is_not_a_signup(client, google):
    client.post("/api/v1/register", json={"email": "g-old@example.com", "password": "Abcdef12"})

    assert google("g-old@example.com") == "/dashboard"


@pytest.mark.parametrize(
    "next_path, expected",
    [
        ("/slovicka/na-maturitu?ucit=1", "/slovicka/na-maturitu?ucit=1#registracia=google"),
        ("/s/ABC123", "/s/ABC123#registracia=google"),
        # Cieľ, ktorý mriežku už má, o ňu nesmie prísť.
        ("/sady#balicky", "/sady#balicky&registracia=google"),
    ],
)
def test_mark_keeps_where_the_person_was_going(google, next_path, expected):
    assert google(f"g-{len(next_path)}@example.com", next_path) == expected


@pytest.mark.parametrize("path", ["/login", "/slovicka/v-restauracii", "/demo"])
def test_pages_read_the_mark_and_remove_it(client, path):
    page = client.get(path, follow_redirects=True).text
    head = page.split("</head>")[0]

    assert "/[#&]registracia=google$/" in head
    assert "history.replaceState" in head
    assert "lexiTrack('Registracia', { metoda: 'google' })" in head
