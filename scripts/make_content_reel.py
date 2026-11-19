"""Obsahové video na Instagram zo šablóny scripts/brand/content.html.

Dva formáty:
  slova  päť slovíčok na tému (kartička, preklad, veta, výslovnosť)
  kviz   „Vieš, čo znamená…?" s tromi možnosťami, odpočtom a odpoveďou

Slová berie z hotových tém na webe (app/services/seo_topics.py, 26 tém po
20 slov s vetami), takže video aj stránka /slovicka/<tema> hovoria to isté.
Alebo z vlastného JSON súboru v tvare, aký čaká window.setData v šablóne.

    venv\\Scripts\\python.exe scripts\\make_content_reel.py --zoznam
    venv\\Scripts\\python.exe scripts\\make_content_reel.py slova --tema v-hoteli --pylib <priečinok>
    venv\\Scripts\\python.exe scripts\\make_content_reel.py slova --tema v-hoteli --od 5
    venv\\Scripts\\python.exe scripts\\make_content_reel.py kviz --tema v-hoteli --slovo receipt
    venv\\Scripts\\python.exe scripts\\make_content_reel.py slova --json moja-sada.json

Ffmpeg s H.264 hľadá rovnako ako make_reels.py (--pylib s imageio-ffmpeg alebo
--ffmpeg). Video je bez hlasu, zvuk je tichá stopa a hudbu pridáš v Meta
Business Suite. S --s-hlasom prečíta výslovnosť hlas Windowsu (System.Speech:
angličtina Zira, nemčina Hedda) a pri slove pribudne ikona reproduktora;
predvolene je vypnutý (od 19. 11. 2026), lebo znie roboticky.

Výstup ide do scripts/brand/instagram/ (v gite nie je): <názov>.mp4 a obálka
<názov>-cover.png s úvodnou otázkou, nie s logom.
"""
import argparse
import json
import random
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

from playwright.sync_api import sync_playwright

from make_reels import OUT, find_ffmpeg

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "brand" / "content.html"
sys.path.insert(0, str(ROOT.parent))

# Hlasy Windowsu podľa jazyka slov. Iné jazyky ostanú bez výslovnosti.
VOICES = {"en": "Microsoft Zira Desktop", "de": "Microsoft Hedda Desktop"}
# Čas na obálku: úvod je celý viditeľný, kartička ešte neprišla.
COVER_AT = {"slova": 1.9, "kviz": 1.0}


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch)).lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:60]


def topic_label(topic: dict) -> str:
    """„Anglické slovíčka: v hoteli" → „v hoteli"."""
    return topic["title"].split(":", 1)[-1].strip()


def load_topic(slug: str) -> dict:
    from app.services.seo_topics import TOPICS_BY_SLUG
    topic = TOPICS_BY_SLUG.get(slug)
    if not topic:
        sys.exit(f"Téma {slug!r} neexistuje. Zoznam: --zoznam")
    return topic


def data_from_topic(fmt: str, topic: dict, start: int, count: int, word: str, seed: int) -> dict:
    words = topic["words"]
    if fmt == "slova":
        chosen = words[start:start + count]
        if not chosen:
            sys.exit(f"Téma má {len(words)} slov, od {start} už nič nezostalo.")
        return {
            "format": "slova", "lang": "en", "topic": topic_label(topic),
            "words": [{"word": w["en"], "tr": w["sk"], "sentence": w.get("example")} for w in chosen],
        }
    rng = random.Random(seed)
    if word:
        target = next((w for w in words if w["en"].lower() == word.lower()), None)
        if not target:
            sys.exit(f"Slovo {word!r} v téme nie je.")
    else:
        target = rng.choice(words)
    # Zlé možnosti z tej istej témy, aby neboli zjavne mimo.
    others = rng.sample([w["sk"] for w in words if w is not target and w["sk"] != target["sk"]], 2)
    options = others + [target["sk"]]
    rng.shuffle(options)
    return {
        "format": "kviz", "lang": "en", "word": target["en"],
        "options": options, "answer": options.index(target["sk"]),
        "sentence": target.get("example"),
    }


def speak_to_wavs(items: list, folder: Path) -> list:
    """Každú repliku do WAV cez System.Speech. Vracia [(čas, cesta)]; ak hlas
    chýba, prázdny zoznam a video bude tiché."""
    jobs = [
        {"text": item["text"], "voice": VOICES[item["lang"]], "path": str(folder / f"v{i}.wav"), "t": item["t"]}
        for i, item in enumerate(items) if item.get("lang") in VOICES
    ]
    if not jobs:
        return []
    spec = folder / "voice.json"
    spec.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    script = (
        "Add-Type -AssemblyName System.Speech;"
        f"$jobs = Get-Content -Raw -Encoding UTF8 '{spec}' | ConvertFrom-Json;"
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate = -1;"
        "foreach ($j in $jobs) { $s.SelectVoice($j.voice); $s.SetOutputToWaveFile($j.path); $s.Speak($j.text) };"
        "$s.SetOutputToNull(); $s.Dispose()"
    )
    result = subprocess.run(["powershell", "-NoProfile", "-Command", script], capture_output=True, text=True)
    if result.returncode:
        print("Hlas sa nepodaril, video bude tiché:", result.stderr.strip()[:300])
        return []
    return [(job["t"], job["path"]) for job in jobs if Path(job["path"]).exists()]


def main():
    # Konzola na Windowse je v cp1250 a diakritiku by vypísala ako otazníky.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("format", nargs="?", choices=["slova", "kviz"])
    parser.add_argument("--tema", help="slug témy z seo_topics.py")
    parser.add_argument("--od", type=int, default=0, help="od ktorého slova témy (slova)")
    parser.add_argument("--pocet", type=int, default=5, help="koľko slov (slova)")
    parser.add_argument("--slovo", help="ktoré slovo (kviz); bez neho náhodné")
    parser.add_argument("--seed", type=int, default=1, help="náhoda pre kvíz")
    parser.add_argument("--json", help="vlastné dáta namiesto témy")
    parser.add_argument("--nazov", help="názov výstupného súboru bez prípony")
    parser.add_argument("--s-hlasom", action="store_true", help="výslovnosť hlasom Windowsu")
    parser.add_argument("--zoznam", action="store_true", help="vypíše témy a skončí")
    parser.add_argument("--ffmpeg")
    parser.add_argument("--pylib")
    parser.add_argument("--fps", type=int, default=30)
    args = parser.parse_args()

    if args.zoznam:
        from app.services.seo_topics import TOPICS
        for topic in TOPICS:
            print(f"{topic['slug']:32} {len(topic['words']):3} slov  {topic_label(topic)}")
        return
    if not args.format:
        parser.error("zadaj formát: slova alebo kviz")

    if args.json:
        data = json.loads(Path(args.json).read_text(encoding="utf-8"))
        data["format"] = args.format
        name = args.nazov or f"{args.format}-{slugify(Path(args.json).stem)}"
    elif args.tema:
        data = data_from_topic(args.format, load_topic(args.tema), args.od, args.pocet, args.slovo, args.seed)
        part = f"{args.od + 1}" if args.format == "slova" else slugify(data["word"])
        name = args.nazov or f"{args.format}-{args.tema}-{part}"
    else:
        parser.error("zadaj --tema alebo --json")

    ffmpeg = find_ffmpeg(args)
    OUT.mkdir(parents=True, exist_ok=True)
    video = OUT / f"{name}.mp4"

    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        tmp = Path(tmp)
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(PAGE.as_uri() + "?render")
        page.evaluate("document.fonts.ready")
        page.wait_for_load_state("networkidle")
        data["voice"] = args.s_hlasom
        page.evaluate("data => window.setData(data)", data)
        duration = page.evaluate("window.DURATION")
        voice = speak_to_wavs(page.evaluate("window.VOICE"), tmp) if args.s_hlasom else []
        frames = round(duration * args.fps)

        # Zvuk: tichá stopa celej dĺžky + každá replika posunutá na svoj čas.
        audio_in, filters, labels = [], [], []
        for i, (at, path) in enumerate(voice):
            audio_in += ["-i", path]
            ms = int(at * 1000)
            filters.append(f"[{i + 2}:a]aresample=44100,adelay={ms}|{ms},volume=1.6[v{i}]")
            labels.append(f"[v{i}]")
        mix = ";".join(filters + [f"[1:a]{''.join(labels)}amix=inputs={len(labels) + 1}:normalize=0[a]"])

        enc = subprocess.Popen([
            ffmpeg, "-y", "-loglevel", "error",
            "-f", "image2pipe", "-framerate", str(args.fps), "-i", "-",
            "-f", "lavfi", "-t", f"{duration:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
            *audio_in,
            "-filter_complex", mix, "-map", "0:v", "-map", "[a]",
            "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-crf", "18", "-preset", "slow", "-r", str(args.fps),
            "-c:a", "aac", "-b:a", "160k", "-t", f"{duration:.2f}",
            "-movflags", "+faststart", str(video),
        ], stdin=subprocess.PIPE)
        for i in range(frames):
            page.evaluate(f"window.render({i / args.fps})")
            enc.stdin.write(page.screenshot(type="png"))
            if i % args.fps == 0:
                print(f"\r{i // args.fps} / {round(duration)} s", end="", flush=True)
        enc.stdin.close()
        if enc.wait():
            sys.exit("ffmpeg zlyhal")

        page.evaluate(f"window.render({COVER_AT[data['format']]})")
        page.screenshot(path=str(OUT / f"{name}-cover.png"))
        browser.close()
    spoken = f", výslovnosť {len(voice)}×" if voice else ", bez hlasu"
    print(f"\nHotovo ({duration:.1f} s{spoken}): {video}")


if __name__ == "__main__":
    main()
