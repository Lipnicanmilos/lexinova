"""Vyrobí obrázky triedy na stránku /pre-ucitelov (app/static/img/trieda-*.webp).

Spustí appku nad dočasnou databázou, založí v nej ukážkovú triedu a odfotí
skutočnú obrazovku /classes. Prezývky aj čísla sú vymyslené a do žiadnej inej
databázy sa nezapíše nič. Keď sa obrazovka triedy zmení, stačí spustiť znova:

    venv\\Scripts\\python.exe scripts\\make_teacher_shot.py

Vzniknú štyri obrázky: slovenský a anglický, každý pre počítač a pre telefón.
"""
import base64
import os
import secrets
import sys
import tempfile
import threading
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "app" / "static" / "img"
PORT = 8019
BASE = f"http://localhost:{PORT}"

# Natvrdo, nie setdefault: skript nesmie siahnuť na databázu z prostredia.
_tmp = tempfile.mkdtemp(prefix="lexinova-shot-")
os.environ["DATABASE_URL"] = f"sqlite:///{Path(_tmp).as_posix()}/shot.db"
os.environ["DEBUG"] = "false"
os.environ.setdefault("SECRET_KEY", secrets.token_hex(32))
for key, value in {"MAIL_USERNAME": "x", "MAIL_PASSWORD": "x", "MAIL_FROM": "x@example.com"}.items():
    os.environ.setdefault(key, value)
sys.path.insert(0, str(ROOT))

import uvicorn  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

from app.database.connection import Base, SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.models.category import Category  # noqa: E402
from app.models.school_class import ClassCategory, ClassMember, SchoolClass  # noqa: E402
from app.models.test_session import TestSession  # noqa: E402
from app.models.user import User  # noqa: E402
from app.models.word import KnowledgeLevel, Word  # noqa: E402
from app.models.word_progress import WordProgress  # noqa: E402
from app.services.auth_service import hash_password  # noqa: E402

CLASS_NAME = {"sk": "7.B angličtina", "en": "7.B English"}
CODE = "JAZYK7"
SETS = {"sk": ["Na letisku", "Jedlo a varenie"], "en": ["At the airport", "Food and cooking"]}
WORDS_PER_SET = 20
# Slová v „Čo triede nejde": slovo, preklad, koľkokrát sa naň odpovedalo a zle.
HARD_WORDS = [
    ("boarding pass", "palubný lístok", 14, 9),
    ("luggage", "batožina", 12, 7),
    ("delayed", "meškajúci", 11, 6),
    ("aisle", "ulička", 10, 4),
]

# prezývka, deň pripojenia (september), posledná aktivita (december), testy,
# správne zo 100 odpovedí, koľko slov vie v prvej a druhej sade
STUDENTS = [
    ("Kika", 7, (11, 17, 42), 14, 92, 18, 13),
    ("Samo", 7, (11, 16, 5), 11, 84, 15, 11),
    ("Lea", 7, (10, 18, 20), 9, 88, 16, 9),
    ("Tobi", 8, (9, 15, 31), 6, 71, 10, 5),
    ("Nela", 9, (11, 19, 8), 12, 79, 14, 12),
]


def seed(lang: str, password: str) -> str:
    """Založí učiteľa s jednou triedou a vráti jeho prihlasovací e-mail."""
    email = f"ucitel-{lang}@example.com"
    db = SessionLocal()
    teacher = User(email=email, name="Ukážka", password=hash_password(password))
    db.add(teacher)
    db.flush()
    school_class = SchoolClass(
        name=CLASS_NAME[lang], teacher_id=teacher.id,
        # Kód je v databáze jedinečný, anglická trieda ho dostane až po slovenskej.
        join_code=CODE,
    )
    db.add(school_class)
    db.flush()

    word_ids = []
    for name in SETS[lang]:
        category = Category(name=name, user_id=teacher.id)
        db.add(category)
        db.flush()
        db.add(ClassCategory(class_id=school_class.id, category_id=category.id))
        # Ťažké slová idú na koniec prvej sady: žiaci vedia slová od začiatku.
        texts = [(f"word {i}", f"slovo {i}") for i in range(WORDS_PER_SET)]
        if not word_ids:
            texts[-len(HARD_WORDS):] = [(word, translation) for word, translation, _, _ in HARD_WORDS]
        words = [Word(original_word=original, translation=translation,
                      category_id=category.id, user_id=teacher.id) for original, translation in texts]
        db.add_all(words)
        db.flush()
        word_ids.append((category.id, [w.id for w in words]))

    for nickname, joined, (day, hour, minute), tests, correct, *known in STUDENTS:
        student = User(name=nickname, is_pseudonymous=True, password="-")
        db.add(student)
        db.flush()
        db.add(ClassMember(class_id=school_class.id, user_id=student.id, nickname=nickname,
                           joined_at=datetime(2026, 9, joined, 8, 10 + len(nickname))))
        for i in range(tests):
            last = i == tests - 1
            db.add(TestSession(
                user_id=student.id, category_id=word_ids[0][0],
                total=100 if last else 0, correct=correct if last else 0,
                created_at=datetime(2026, 12, day, hour, minute) if last else datetime(2026, 11, 1 + i),
            ))
        for (_, ids), count in zip(word_ids, known):
            db.add_all(WordProgress(user_id=student.id, word_id=word_id,
                                    knowledge_level=KnowledgeLevel.KNOW) for word_id in ids[:count])
    # Odpovede stačí zapísať poslednému žiakovi, prehľad ich sčíta za triedu.
    hard_ids = word_ids[0][1][-len(HARD_WORDS):]
    for word_id, (_, _, answers, wrong) in zip(hard_ids, HARD_WORDS):
        db.add(WordProgress(user_id=student.id, word_id=word_id, times_tested=answers,
                            times_correct=answers - wrong, knowledge_level=KnowledgeLevel.DONT_KNOW))
    db.commit()
    db.close()
    return email


def free_code() -> None:
    db = SessionLocal()
    for school_class in db.query(SchoolClass).all():
        db.delete(school_class)
    db.commit()
    db.close()


def save_webp(page, png: bytes, path: Path) -> None:
    """Playwright vie len PNG a JPEG, do WebP obrázok prevedie samotný prehliadač."""
    data = page.evaluate(
        """async (src) => {
            const img = new Image(); img.src = 'data:image/png;base64,' + src; await img.decode();
            const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
            c.getContext('2d').drawImage(img, 0, 0);
            return [c.toDataURL('image/webp', .86).split(',')[1], img.width, img.height];
        }""", base64.b64encode(png).decode())
    path.write_bytes(base64.b64decode(data[0]))
    print(f"{path.relative_to(ROOT)}  {data[1]}x{data[2]}  {path.stat().st_size // 1024} kB")


def shoot(browser, lang: str, email: str, password: str) -> None:
    # Na telefóne len karta triedy s kódom a ťažké slová: celý detail by bol
    # vysoký ako štyri obrazovky.
    phone_css = "#classDetail > .card:not(#hardCard), .class-open, .card-tools{display:none!important}"
    for name, width, first, last, css in (("", 900, "#classDetail", "#classDetail", ""),
                                          ("-mobil", 390, ".class-card", "#hardCard", phone_css)):
        context = browser.new_context(
            viewport={"width": width, "height": 1400}, device_scale_factor=2, service_workers="block")
        context.add_init_script(
            f"localStorage.setItem('preferredLang','{lang}'); localStorage.setItem('cookieNoticeDismissed','1');")
        page = context.new_page()
        page.goto(f"{BASE}/login")
        status = page.evaluate(
            """async ([email, password]) => (await fetch('/api/v1/login', {
                method: 'POST', headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({email, password})})).status""", [email, password])
        if status != 200:
            sys.exit(f"Prihlásenie ukážkového učiteľa zlyhalo ({status}).")
        page.goto(f"{BASE}/classes")
        page.wait_for_selector("#overviewTable tbody tr", state="attached")
        page.evaluate("document.fonts.ready")
        page.add_style_tag(content="#toast,.app-tabs{display:none!important}" + css)
        page.wait_for_timeout(400)
        top = page.locator(first).bounding_box()["y"]
        box = page.locator(last).bounding_box()
        png = page.screenshot(full_page=True, clip={
            "x": 0, "y": top - 16, "width": width, "height": box["y"] + box["height"] - top + 32})
        save_webp(page, png, OUT / f"trieda-{lang}{name}.webp")
        context.close()


def main() -> None:
    Base.metadata.create_all(bind=engine)
    server = uvicorn.Server(uvicorn.Config(app, port=PORT, log_level="warning"))
    threading.Thread(target=server.run, daemon=True).start()
    while not server.started:
        time.sleep(.2)
    password = secrets.token_urlsafe(16) + "Aa1"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for lang in ("sk", "en"):
            shoot(browser, lang, seed(lang, password), password)
            free_code()
        browser.close()
    server.should_exit = True


if __name__ == "__main__":
    main()
