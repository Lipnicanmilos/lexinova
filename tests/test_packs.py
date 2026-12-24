"""Hotové balíčky: spoločné slová, vlastný pokrok, zapnúť a vypnúť jedným klikom."""
import re

import pytest

from app.models.category import Category
from app.models.pack import Pack, UserPack
from app.models.user import User
from app.models.word import Word
from app.models.word_progress import WordProgress
from app.services.cloze import ClozePools, build_task
from app.services import packs as packs_service
from app.services.packs import PACKS, PLUS_KEYS
from app.services.seo_topics import TOPICS

HOTEL = "en-v-hoteli"
LESSONS = [f"en-{pack}-{n}" for pack in ("maturita-b1", "praca-v-zahranici", "frazove-slovesa") for n in range(1, 6)]


@pytest.fixture
def db(db_factory):
    session = db_factory()
    yield session
    session.close()


def _login(client, email):
    client.post("/api/v1/register", json={"email": email, "password": "Abcdef12"})
    client.post("/api/v1/login", json={"email": email, "password": "Abcdef12"})


def _on(client, key=HOTEL):
    res = client.put(f"/api/v1/packs/{key}")
    assert res.status_code == 200, res.text
    return res.json()["category_id"]


def _packs(client):
    return {p["key"]: p for g in client.get("/api/v1/packs").json()["groups"] for p in g["packs"]}


def test_every_topic_is_a_pack_in_every_language():
    slugs = {t["slug"] for t in TOPICS}
    assert {p.topic for p in PACKS.values() if p.language_from == "en" and p.topic} == slugs
    shared = slugs - {"maturita"}  # maturita je len po anglicky
    assert set(PACKS) == {"en-maturita"} | set(LESSONS) | {f"{lang}-{slug}" for lang in ("en", "de", "es", "it", "fr", "zh") for slug in shared}
    for pack in PACKS.values():
        assert pack.key.startswith(pack.language_from + "-")
        assert all(len(w) <= 100 and len(t) <= 100 for w, t, *_ in pack.words)


@pytest.mark.parametrize("key", [k for k in PACKS if not k.startswith(("en-", "zh-"))])
def test_words_with_articles_work_in_exercises(key):
    words = PACKS[key].words
    pools = ClozePools.from_headwords([w for w, _, _ in words])
    assert len({w for w, _, _ in words}) == len({t for _, t, _ in words}) == len(words)
    for word, translation, sentence in words:
        assert sentence[-1] in ".?!" or word in ("Mit freundlichen Grüßen", "Un saludo", "Cordiali saluti", "Cordialement")
        bare = re.sub(r"^((der|die|das|sich|el|la|los|las|il|lo|i|gli|le|les) |l')", "", word).strip(".?¿ ")
        assert re.search(rf"(?<!\w){re.escape(bare)}(?!\w)", sentence, re.IGNORECASE), word
        task = build_task(word, translation, sentence, None, pools)
        assert task and task.hidden.lower() not in ("der", "die", "das", "sich", "el", "la", "los", "las", "il", "lo", "i", "gli", "le", "les", "l"), word
        assert len(task.options) == 4, word


def test_exam_words_work_in_exercises():
    words = PACKS["en-maturita"].words
    pools = ClozePools.from_headwords([w for w, *_ in words])
    assert len({w for w, *_ in words}) == len({t for _, t, _ in words}) == len(words) == 40
    for word, translation, sentence in words:
        task = build_task(word, translation, sentence, None, pools)
        # Medzera je na celom hesle, nie na jednom slove z „on the one hand".
        assert task and task.answer == word and len(task.options) == 4, word
        assert task.hidden.lower().startswith(word.removeprefix("to ")[:-1]), (word, task.hidden)


@pytest.mark.parametrize("key", LESSONS)
def test_lesson_words_work_in_exercises(key):
    words = PACKS[key].words
    pools = ClozePools.from_headwords([w for w, *_ in words])
    assert len({w for w, *_ in words}) == len({t for _, t, *_ in words}) == len(words) == 20
    for word, translation, sentence, sentence_translation in words:
        assert sentence[-1] in ".?!" and sentence_translation[-1] in ".?!", word
        task = build_task(word, translation, sentence, sentence_translation, pools)
        # Medzera je na celom hesle, nie na jednom slove z „run out of".
        assert task and task.answer == word and len(task.options) == 4, word
        assert task.hidden.lower().removeprefix("to ").startswith(word.lower().removeprefix("to ")), (word, task.hidden)
        assert task.translation == sentence_translation


def test_lesson_words_do_not_repeat():
    words = [w.lower() for key in LESSONS for w, *_ in PACKS[key].words]
    assert len(set(words)) == len(words) == 300
    assert not set(words) & {w["en"].lower() for t in TOPICS for w in t["words"]}


def _set_plus(db, email, value):
    db.query(User).filter(User.email == email).update({"is_plus": value})
    db.commit()


def test_first_lesson_is_free_and_the_rest_need_plus(client, db):
    assert PLUS_KEYS == [key for key in LESSONS if not key.endswith("-1")]
    _login(client, "pack-lessons@example.com")
    packs = _packs(client)
    assert [key for key in LESSONS if packs[key]["locked"]] == PLUS_KEYS
    assert len(_packs(client)) == len(PACKS) and not packs[HOTEL]["locked"]
    _on(client, "en-maturita-b1-1")
    res = client.put("/api/v1/packs/en-maturita-b1-2")
    assert res.status_code == 403 and "PLUS" in res.json()["detail"]
    assert db.query(Pack).filter(Pack.key == "en-maturita-b1-2").count() == 0


def test_lessons_lock_when_plus_ends_and_keep_progress(client, db):
    email = "pack-lessons-plus@example.com"
    _login(client, email)
    _set_plus(db, email, True)
    assert not any(p["locked"] for p in _packs(client).values())
    free, paid = _on(client, "en-frazove-slovesa-1"), _on(client, "en-frazove-slovesa-2")
    [word] = [w for w in client.get("/api/v1/learn/feed").json() if w["original_word"] == "fall out"]
    client.post("/api/v1/words/test/submit", json=[{"word_id": word["id"], "is_correct": True}])

    _set_plus(db, email, False)
    assert [c["id"] for c in client.get("/api/dashboard").json()["categories"]] == [free]
    assert len(client.get("/api/v1/learn/feed").json()) == 20
    assert client.get(f"/category/{paid}/words", follow_redirects=False).status_code == 303
    lesson = _packs(client)["en-frazove-slovesa-2"]
    assert (lesson["locked"], lesson["enabled"], lesson["category_id"]) == (True, False, None)

    _set_plus(db, email, True)
    assert {c["id"] for c in client.get("/api/dashboard").json()["categories"]} == {free, paid}
    assert _packs(client)["en-frazove-slovesa-2"]["enabled"] is True
    assert client.get("/api/dashboard?today=1").json()["today"]["new"] == 39


def test_exam_pack_opens_for_free_account(client):
    _login(client, "pack-exam@example.com")
    # Cestovanie je navrchu, lebo naň posiela Dnes; maturita hneď pod ním, pred balíčkami pre PLUS.
    groups = client.get("/api/v1/packs").json()["groups"]
    assert [g["id"] for g in groups[:3]] == ["travel", "exam", "maturita-b1"]
    assert {g["language"] for g in groups[:3]} == {"en"}
    category_id = _on(client, "en-maturita")  # 40 slov, viac než limit vlastnej sady
    assert client.get(f"/ucenie?category={category_id}", follow_redirects=False).status_code == 200
    assert len(client.get("/api/v1/learn/feed").json()) == 40


@pytest.mark.parametrize("key", [k for k in PACKS if k.startswith("zh-")])
def test_chinese_words_work_in_exercises(key):
    words = PACKS[key].words
    pools = ClozePools.from_headwords([w for w, *_ in words])
    assert len({w for w, *_ in words}) == len({t for _, t, *_ in words}) == len(words)
    for word, translation, sentence, sentence_translation in words:
        signs = re.fullmatch(r"([\u4e00-\u9fff]+) \([a-zü'āáǎàēéěèīíǐìōóǒòūúǔùǚǜ ]+\)", word)
        assert signs, word
        # Medzery medzi slovami nie sú: druhý výskyt by bol v inom slove.
        assert sentence.count(signs[1]) == 1 and sentence[-1] in "。？！", word
        task = build_task(word, translation, sentence, sentence_translation, pools)
        assert task.hidden == signs[1] and task.translation == sentence_translation, word
        assert len(task.options) == 4 and word in task.options, word


def test_chinese_pack_keeps_sentence_translation(client):
    _login(client, "pack-zh@example.com")
    _on(client, "zh-v-hoteli")
    [word] = [w for w in client.get("/api/v1/learn/feed").json() if w["original_word"] == "电梯 (diàntī)"]
    assert (word["language_from"], word["example_sentence"]) == ("zh", "电梯在左边。")
    assert word["example_translation"] == "Výťah je vľavo."


def test_unchecked_languages_are_hidden(client, monkeypatch):
    _login(client, "pack-hidden@example.com")
    shown = {g["language"] for g in client.get("/api/v1/packs").json()["groups"]}
    assert shown == {"en", "de", "es", "it", "fr", "zh"}
    monkeypatch.setattr(packs_service, "HIDDEN_LANGUAGES", {"de"})
    shown = {g["language"] for g in client.get("/api/v1/packs").json()["groups"]}
    assert shown == {"en", "es", "it", "fr", "zh"}
    assert client.put("/api/v1/packs/de-v-hoteli").status_code == 404


def test_languages_do_not_mix(client):
    _login(client, "pack-langs@example.com")
    ids = {_on(client, f"{lang}-v-hoteli") for lang in ("en", "de", "es", "it", "fr", "zh")}
    assert len(ids) == 6
    cards = client.get("/api/dashboard").json()["categories"]
    assert {c["name"] for c in cards} == {"V hoteli", "V hoteli – nemčina", "V hoteli – španielčina", "V hoteli – taliančina",
                                          "V hoteli – francúzština", "V hoteli – čínština"}
    assert {g["language"] for g in client.get("/api/v1/packs").json()["groups"]} == {"en", "de", "es", "it", "fr", "zh"}
    words = client.get("/api/v1/learn/feed").json()
    assert {w["language_from"] for w in words} == {"en", "de", "es", "it", "fr", "zh"}


def test_packs_need_login(client):
    assert client.get("/api/v1/packs").status_code == 401
    assert client.put(f"/api/v1/packs/{HOTEL}").status_code == 401


def test_unknown_pack(client):
    _login(client, "pack-404@example.com")
    assert client.put("/api/v1/packs/en-nic").status_code == 404
    assert client.delete("/api/v1/packs/en-nic").status_code == 404


def test_turning_on_shows_the_pack_everywhere(client):
    _login(client, "pack-on@example.com")
    assert _packs(client)[HOTEL]["enabled"] is False
    assert client.get("/api/dashboard?today=1").json()["today"]["new"] == 0

    category_id = _on(client)
    assert _on(client) == category_id  # druhý klik nič nepokazí

    pack = _packs(client)[HOTEL]
    assert pack["enabled"] is True and pack["category_id"] == category_id
    data = client.get("/api/dashboard?today=1").json()
    [card] = data["categories"]
    assert (card["name"], card["total_words"], card["pack_key"], card["from_class"]) == ("V hoteli", 20, HOTEL, False)
    assert data["today"]["new"] == 20
    assert len(client.get("/api/v1/learn/session").json()) == 12
    assert len(client.get("/api/v1/learn/feed").json()) == 20
    page = client.get(f"/category/{category_id}/words", follow_redirects=False)
    assert page.status_code == 200 and "readonly: true" in page.text


def test_turning_off_hides_words_and_keeps_progress(client, db):
    _login(client, "pack-off@example.com")
    category_id = _on(client)
    word_id = client.get("/api/v1/learn/session").json()[0]["id"]
    client.post("/api/v1/words/test/submit", json=[{"word_id": word_id, "is_correct": True}])

    assert client.delete(f"/api/v1/packs/{HOTEL}").json()["enabled"] is False
    assert client.get("/api/dashboard").json()["categories"] == []
    assert client.get("/api/v1/learn/session").json() == []
    assert client.get(f"/category/{category_id}/words", follow_redirects=False).status_code == 303

    assert _on(client) == category_id
    user = db.query(User).filter(User.email == "pack-off@example.com").one()
    [progress] = db.query(WordProgress).filter(WordProgress.user_id == user.id).all()
    assert (progress.word_id, progress.times_tested) == (word_id, 1)
    assert client.get("/api/dashboard?today=1").json()["today"]["new"] == 19


def test_learning_from_packs_counts_in_stats(client, db):
    _login(client, "pack-stats@example.com")
    _on(client)
    word_id = client.get("/api/v1/learn/session").json()[0]["id"]
    for _ in range(3):
        client.post("/api/v1/words/test/submit", json=[{"word_id": word_id, "is_correct": True, "new_level": "know"}])
    stats = client.get("/api/user/stats").json()
    assert stats["words_by_level"]["know"] == 1
    assert stats["total_words"] == 1 and stats["mastery_pct"] == 100
    assert stats["tests_taken"] == 3 and stats["success_rate"] == 100


def test_two_people_share_words_but_not_progress(client, db):
    _login(client, "pack-a@example.com")
    first = _on(client)
    word_id = client.get("/api/v1/learn/session").json()[0]["id"]
    client.post("/api/v1/words/test/submit", json=[{"word_id": word_id, "is_correct": True}])
    client.post("/api/v1/logout")

    _login(client, "pack-b@example.com")
    assert _on(client) == first
    assert client.get("/api/dashboard?today=1").json()["today"]["new"] == 20
    assert db.query(Category).filter(Category.name == "V hoteli").count() == 1
    assert db.query(Word).filter(Word.category_id == first).count() == 20


def test_packs_do_not_use_up_free_sets(client):
    _login(client, "pack-limit@example.com")
    for key in [k for k in PACKS if k not in PLUS_KEYS][:6]:
        _on(client, key)
    for i in range(5):
        assert client.post("/api/v1/categories", json={"name": f"Sada {i}"}).status_code == 200
    assert client.post("/api/v1/categories", json={"name": "Šiesta"}).status_code == 400
    assert len(client.get("/api/dashboard").json()["categories"]) == 11


@pytest.mark.parametrize("method,path,body", [
    ("put", "/api/v1/categories/{c}", {"name": "Moje"}),
    ("delete", "/api/v1/categories/{c}", None),
    ("post", "/api/v1/categories/{c}/share", None),
    ("delete", "/api/v1/words/{w}", None),
])
def test_nobody_can_change_a_shared_pack(client, db, method, path, body):
    _login(client, "pack-edit@example.com")
    category_id = _on(client)
    word = db.query(Word).filter(Word.category_id == category_id).first()
    res = client.request(method, path.format(c=category_id, w=word.id), json=body)
    assert res.status_code in (403, 404)
    assert db.query(Word).filter(Word.category_id == category_id).count() == 20


def test_pack_owner_cannot_log_in_or_be_deleted(client, db, monkeypatch):
    import app.routers.admin as admin_module

    monkeypatch.setattr(admin_module, "ADMIN_EMAILS", {"pack-admin@example.com"})
    _login(client, "pack-admin@example.com")
    category_id = _on(client)
    owner = db.get(User, db.get(Category, category_id).user_id)
    assert owner.email is None and owner.password == "!"
    assert client.delete(f"/api/admin/users/{owner.id}").status_code == 400
    assert db.query(Pack).count() >= 1


def test_deleting_an_account_removes_its_switches_only(client, db):
    _login(client, "pack-gone@example.com")
    category_id = _on(client)
    user_id = db.query(User).filter(User.email == "pack-gone@example.com").one().id
    assert client.delete("/api/user").status_code == 200
    assert db.query(UserPack).filter(UserPack.user_id == user_id).count() == 0
    assert db.query(Word).filter(Word.category_id == category_id).count() == 20
