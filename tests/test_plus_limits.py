"""Fáza 5 — PLUS benefity: denný AI limit, limit slov na kategóriu, PLUS štatistiky."""

from datetime import timedelta

from app.models.category import Category
from app.models.user import User
from app.models.word import Word
from app.services import limits
from app.services.limits import AI_DAILY_LIMIT_FREE, CATEGORY_LIMIT_FREE, WORD_LIMIT_FREE
from app.utils import utcnow


def _user_by_email(db_factory, email):
    db = db_factory()
    try:
        return db.query(User).filter(User.email == email).first()
    finally:
        db.close()


def _set_plus(db_factory, email, value=True):
    db = db_factory()
    try:
        u = db.query(User).filter(User.email == email).first()
        u.is_plus = value
        db.commit()
    finally:
        db.close()


def _seed_words(db_factory, user_id, category_id, n):
    db = db_factory()
    try:
        for i in range(n):
            db.add(Word(original_word=f"w{i}", translation=f"t{i}",
                        category_id=category_id, user_id=user_id))
        db.commit()
    finally:
        db.close()


def _create_category(client, name, user_id):
    return client.post(
        "/api/v1/categories", json={"name": name, "description": "", "user_id": user_id}
    ).json()


# ── Limit slov na kategóriu (Free) ──

def test_free_word_limit_blocks_over_limit(client, db_factory):
    client.post("/api/v1/register", json={"email": "wl@example.com", "password": "Abcdef12"})
    user = _user_by_email(db_factory, "wl@example.com")
    cat = _create_category(client, "Cat A", user.id)
    _seed_words(db_factory, user.id, cat["id"], WORD_LIMIT_FREE)  # presne na limite

    res = client.post("/api/v1/words", json={
        "original_word": "extra", "translation": "navyse", "category_id": cat["id"],
    })
    assert res.status_code == 400
    assert str(WORD_LIMIT_FREE) in res.json()["detail"]


def test_plus_word_limit_unlimited(client, db_factory):
    client.post("/api/v1/register", json={"email": "wl2@example.com", "password": "Abcdef12"})
    user = _user_by_email(db_factory, "wl2@example.com")
    cat = _create_category(client, "Cat B", user.id)
    _seed_words(db_factory, user.id, cat["id"], WORD_LIMIT_FREE)
    _set_plus(db_factory, "wl2@example.com", True)

    res = client.post("/api/v1/words", json={
        "original_word": "extra", "translation": "navyse", "category_id": cat["id"],
    })
    assert res.status_code == 200


# ── Denný AI limit (Free) ──

def test_free_ai_daily_limit(client, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    async def _fake_gemini(**kwargs):
        return {
            "category_name": "AI Cat",
            "category_description": None,
            "words": [{"original_word": "go", "translation": "ist", "language_from": "en", "language_to": "sk"}],
        }

    monkeypatch.setattr("app.routers.categories.generate_category_and_words_gemini", _fake_gemini)
    client.post("/api/v1/register", json={"email": "ai@example.com", "password": "Abcdef12"})

    payload = {"prompt": "travel words", "language_from": "en", "language_to": "sk", "count": 5}
    for _ in range(AI_DAILY_LIMIT_FREE):
        assert client.post("/api/v1/categories/ai-preview", json=payload).status_code == 200

    # (AI_DAILY_LIMIT_FREE + 1)-té volanie už prekročí denný limit
    blocked = client.post("/api/v1/categories/ai-preview", json=payload)
    assert blocked.status_code == 429
    assert str(AI_DAILY_LIMIT_FREE) in blocked.json()["detail"]


def test_plus_ai_no_daily_limit(client, db_factory, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    async def _fake_gemini(**kwargs):
        return {"category_name": "AI Cat P", "category_description": None,
                "words": [{"original_word": "go", "translation": "ist", "language_from": "en", "language_to": "sk"}]}

    monkeypatch.setattr("app.routers.categories.generate_category_and_words_gemini", _fake_gemini)
    client.post("/api/v1/register", json={"email": "aip@example.com", "password": "Abcdef12"})
    _set_plus(db_factory, "aip@example.com", True)

    payload = {"prompt": "travel words", "language_from": "en", "language_to": "sk", "count": 5}
    for _ in range(AI_DAILY_LIMIT_FREE + 2):
        assert client.post("/api/v1/categories/ai-preview", json=payload).status_code == 200


# ── PLUS štatistiky ──

def test_stats_include_plus_for_plus_user(client, db_factory):
    client.post("/api/v1/register", json={"email": "st@example.com", "password": "Abcdef12"})
    _set_plus(db_factory, "st@example.com", True)
    data = client.get("/api/user/stats").json()
    assert data["is_plus"] is True
    # PLUS sekciu na dashboarde riadi príznak is_plus; metriky sú v koreni payloadu
    assert "avg_reviews_to_master" in data
    assert "tests_total" in data


def test_stats_no_plus_for_free_user(client):
    client.post("/api/v1/register", json={"email": "st2@example.com", "password": "Abcdef12"})
    data = client.get("/api/user/stats").json()
    assert data["is_plus"] is False


def test_ai_daily_limit_is_configurable_by_env(monkeypatch):
    """AI_DAILY_LIMIT_FREE sa dá nastaviť na Cloud Rune; nezmysel = predvolená hodnota."""
    monkeypatch.setenv("AI_DAILY_LIMIT_FREE", "10")
    assert limits._env_int("AI_DAILY_LIMIT_FREE", 3) == 10
    monkeypatch.setenv("AI_DAILY_LIMIT_FREE", "abc")
    assert limits._env_int("AI_DAILY_LIMIT_FREE", 3) == 3
    monkeypatch.setenv("AI_DAILY_LIMIT_FREE", "0")
    assert limits._env_int("AI_DAILY_LIMIT_FREE", 3) == 1


# ── Odomknuté sady bez PLUS ──

def _seed_sets(db_factory, user_id, n):
    """Vráti id sád od najstaršej po najnovšiu."""
    db = db_factory()
    try:
        sets = [Category(name=f"Sada {i}", user_id=user_id, created_at=utcnow() - timedelta(days=n - i))
                for i in range(n)]
        db.add_all(sets)
        db.commit()
        return [s.id for s in sets]
    finally:
        db.close()


def test_free_account_opens_all_five_sets(client, db_factory):
    """Cenník sľubuje 5 kategórií. Odomknutá bola len najnovšia, takže druhá
    sada pripravila človeka o prvú."""
    email = "five@example.com"
    client.post("/api/v1/register", json={"email": email, "password": "Abcdef12"})
    client.post("/api/v1/login", json={"email": email, "password": "Abcdef12"})
    ids = _seed_sets(db_factory, _user_by_email(db_factory, email).id, CATEGORY_LIMIT_FREE)

    for category_id in ids:
        res = client.get(f"/category/{category_id}/words", follow_redirects=False)
        assert res.status_code == 200, category_id


def test_older_sets_lock_after_plus_ends(client, db_factory):
    email = "expired@example.com"
    client.post("/api/v1/register", json={"email": email, "password": "Abcdef12"})
    client.post("/api/v1/login", json={"email": email, "password": "Abcdef12"})
    oldest, *rest = _seed_sets(db_factory, _user_by_email(db_factory, email).id, CATEGORY_LIMIT_FREE + 1)

    def opens(category_id):
        return client.get(f"/category/{category_id}/words", follow_redirects=False).status_code == 200

    assert not opens(oldest)
    assert all(opens(category_id) for category_id in rest)

    _set_plus(db_factory, email)
    assert opens(oldest)


def test_browser_unlocks_as_many_sets_as_the_server(client):
    script = client.get("/static/js/app-core.js").text
    assert f"const FREE_SETS = {CATEGORY_LIMIT_FREE};" in script


def test_pricing_matches_the_limits(client):
    sk = client.get("/pricing").text
    en = client.get("/en/pricing").text
    assert f"<strong>{CATEGORY_LIMIT_FREE} kategórií</strong>" in sk
    # Odpoveď o zrušení PLUS je v texte aj v dátach pre Google.
    assert sk.count(f"z {CATEGORY_LIMIT_FREE} najnovších kategórií") == 2
    assert en.count(f"your {CATEGORY_LIMIT_FREE} newest categories") == 2
    assert "Lexi s pamäťou" in sk and "Lexi with memory" in en
