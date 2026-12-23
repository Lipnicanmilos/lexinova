"""Zmazanie účtu musí ukončiť aj predplatné v Paddle.

Predtým účet zmizol a predplatné bežalo ďalej: Paddle strhával platby človeku,
ktorý sa už nemal kde prihlásiť a zrušiť ich.
"""
import json

import httpx
import pytest

import app.routers.admin as admin_module
from app.models.user import User
from app.services import billing_service


@pytest.fixture
def paddle(monkeypatch):
    """Podstrčené Paddle API: `replies` určí odpovede, `calls` zapíše volania."""

    class Paddle:
        calls = []
        replies = {"POST": (200, {"data": {"status": "canceled"}})}

    fake = Paddle()
    fake.calls, fake.replies = [], dict(Paddle.replies)

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content) if request.content else None
        fake.calls.append((request.method, request.url.path, body))
        reply = fake.replies[request.method]
        if isinstance(reply, Exception):
            raise reply
        return httpx.Response(reply[0], json=reply[1])

    real_client = httpx.AsyncClient
    monkeypatch.setattr(
        billing_service.httpx,
        "AsyncClient",
        lambda **kwargs: real_client(transport=httpx.MockTransport(handler), **kwargs),
    )
    return fake


def _account(client, db_factory, email, subscription="sub_1", status="active"):
    client.post("/api/v1/register", json={"email": email, "password": "Abcdef12"})
    with db_factory() as db:
        user = db.query(User).filter(User.email == email).one()
        user.is_plus = status == "active"
        user.plus_status = status
        user.paddle_subscription_id = subscription
        db.commit()
        return user.id


def _exists(db_factory, email):
    with db_factory() as db:
        return db.query(User).filter(User.email == email).count() == 1


def test_delete_ends_subscription_right_away(client, db_factory, paddle):
    _account(client, db_factory, "del-sub@example.com")

    assert client.delete("/api/user").status_code == 200

    assert paddle.calls == [
        ("POST", "/subscriptions/sub_1/cancel", {"effective_from": "immediately"})
    ]
    assert not _exists(db_factory, "del-sub@example.com")


@pytest.mark.parametrize(
    "subscription, status", [(None, None), ("sub_old", "canceled")], ids=["bez-predplatneho", "uz-zrusene"]
)
def test_nothing_to_end_means_no_call(client, db_factory, paddle, subscription, status):
    email = f"del-none-{status}@example.com"
    _account(client, db_factory, email, subscription, status)

    assert client.delete("/api/user").status_code == 200

    assert paddle.calls == []
    assert not _exists(db_factory, email)


@pytest.mark.parametrize(
    "replies",
    [
        {"POST": httpx.ConnectError("spojenie zlyhalo")},
        {"POST": (500, {}), "GET": (500, {})},
        {"POST": (400, {}), "GET": (200, {"data": {"status": "active", "scheduled_change": None}})},
        {"POST": (403, {}), "GET": (403, {})},
    ],
    ids=["vypadok-siete", "chyba-paddle", "odmietnute-a-bezi", "zly-kluc"],
)
def test_account_stays_when_the_end_is_not_confirmed(client, db_factory, paddle, replies, request):
    email = f"del-fail-{request.node.callspec.id}@example.com"
    _account(client, db_factory, email)
    client.post("/api/v1/categories/", json={"name": "Ostane"})
    before = client.get("/api/user/export").json()["categories"]
    paddle.replies = replies

    r = client.delete("/api/user")

    assert r.status_code == 502
    assert "účet nezmazali" in r.json()["detail"]
    assert _exists(db_factory, email)
    # Nezmizlo ani nič z obsahu a človek ostal prihlásený.
    assert before and client.get("/api/user/export").json()["categories"] == before


@pytest.mark.parametrize(
    "replies",
    [
        {"POST": (400, {}), "GET": (200, {"data": {"status": "canceled"}})},
        {
            "POST": (400, {}),
            "GET": (200, {"data": {"status": "active", "scheduled_change": {"action": "cancel"}}}),
        },
        {"POST": (404, {})},
    ],
    ids=["zrusene", "zrusenie-naplanovane", "paddle-nepozna"],
)
def test_refused_cancel_is_fine_when_nothing_will_be_charged(client, db_factory, paddle, replies, request):
    email = f"del-ok-{request.node.callspec.id}@example.com"
    _account(client, db_factory, email)
    paddle.replies = replies

    assert client.delete("/api/user").status_code == 200
    assert not _exists(db_factory, email)


def test_admin_delete_ends_subscription_too(client, db_factory, paddle, monkeypatch):
    user_id = _account(client, db_factory, "del-by-admin@example.com", "sub_2")
    monkeypatch.setattr(admin_module, "ADMIN_EMAILS", {"del-admin@example.com"})
    client.post("/api/v1/register", json={"email": "del-admin@example.com", "password": "Abcdef12"})

    paddle.replies = {"POST": httpx.ConnectError("spojenie zlyhalo")}
    assert client.delete(f"/api/admin/users/{user_id}").status_code == 502
    assert _exists(db_factory, "del-by-admin@example.com")

    paddle.replies = {"POST": (200, {"data": {"status": "canceled"}})}
    assert client.delete(f"/api/admin/users/{user_id}").status_code == 200
    assert paddle.calls[-1][1] == "/subscriptions/sub_2/cancel"
    assert not _exists(db_factory, "del-by-admin@example.com")
