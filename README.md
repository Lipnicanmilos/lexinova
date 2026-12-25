# LexiNova

[![CI](https://github.com/Lipnicanmilos/lexinova/actions/workflows/ci.yml/badge.svg)](https://github.com/Lipnicanmilos/lexinova/actions/workflows/ci.yml)

**LexiNova** je moderná webová aplikácia na učenie sa slovíčok s AI generovaním sád, flashcard testami a inteligentným opakovaním. Funguje aj offline ako PWA.

**Produkcia:** [lexinova.fun](https://lexinova.fun) — beží na Google Cloud Run ([alternatívna URL](https://lexinova-1096007793591.us-central1.run.app))
**Vyskúšaj bez registrácie:** [lexinova.fun/demo](https://lexinova.fun/demo)

---

## 🧭 Štruktúra appky

Po prihlásení má appka štyri záložky a profil v rohu (`partials/app_bar.html`, na telefóne pripnuté na spodok):

- **Dnes** (`/dashboard`) — jedna hlavná akcia a týždeň: koľko slov je na rade; „Začať" otvorí učenie (`/ucenie`)
- **Sady** (`/sady`) — zoznam sád; nová sada je jedno pole na `/sady/nova`; stránka sady `/category/{id}/words` má hore „Učiť sa" (`/ucenie?category=ID`), hneď pod tým slová; jednotlivé režimy sú zbalené
- **Listuj** (`/listovanie`) — hneď spustí listovanie slov, ktoré človek nevie, na celú obrazovku; krížik vráti na Dnes
- **Lexi** (`/tutor`) — jedno miesto na všetko s AI: pokyn hlasom alebo písaním, rozhovor a pamäť. Bez PLUS sa dá rozprávať nad vlastnou sadou (`/tutor?set=ID`), bez pamäte a hlasového vstupu
- **Profil** (`/profile`) — štatistiky, predplatné, triedy, jazyk, tmavý režim, účet

Obrazovky učenia (`/ucenie`, `/listovanie`, `/test`, `/repeat`, `/hra`) záložky nemajú, len cestu späť (`.focus-bar`). Na obrazovky Dnes, Sady a Štatistiky ide jeden request `/api/dashboard`; spoločné funkcie sú v `static/js/app-core.js`.

## ✨ Funkcie

- **Jedno pole na novú sadu** (`/sady/nova`) — napíš tému, vlož zoznam slov alebo odkaz na YouTube, prípadne odfoť stránku či priprav súbor (Excel, CSV, TXT). Čo sa vložilo, rozhodne `services/set_input.py`: riadky so slovom aj prekladom idú bez AI a bez kvóty, zoznam bez prekladu AI len preloží (heslá ostávajú presne tvoje), téma a video idú cez AI. Všetko končí náhľadom, do účtu ide až to, čo potvrdíš (`/ai-save`)
- **Opakovanie s rozostupmi** — Leitnerove priehradky (`services/srs.py`, stĺpce `box` a `due_at` na `words` aj `word_progress`): správna odpoveď slovo posunie a vráti sa o 1, 3, 7, 16 alebo 35 dní, chyba ho vráti na zajtra, správna odpoveď pred termínom ho neposúva
- **Jedno učenie** (`/ucenie`) — server zloží dávku najviac 12 slov naprieč sadami, so zámkom free účtu a so sadami tried (`services/learning.py`), z toho 3 až 6 nových, ak nejaké čakajú. Nové slovo príde na kartičke („Už viem" / „Ďalej") a po dvoch až troch kartičkách ako otázka; chyba sa ešte raz vráti na konci, ráta sa prvá odpoveď. Ku každému slovu server zvolí úlohu podľa priehradky: kartička, výber významu, počúvanie, dopĺňanie do vety. Typy úloh sa v učení striedajú. Odpovede idú cez `/test/submit`, takže séria, graf aj priehradky sa rátajú na jednom mieste
- **Listovanie** (`/listovanie`) — len slová, ktoré človek nevie, náhodne a z každej sady rovnakým dielom, na posúvanie ako na Instagrame: každé má celú obrazovku, klepnutie ukáže preklad, dvojité klepnutie znamená „Viem". Posunutie nič nezapisuje, „Viem" ide cez `/test/submit`. Má koniec (`FEED_SIZE` = 40 slov). Na karte sady nahradilo Kartičky; bez pripojenia ide zo sád, ktoré má prehliadač uložené
- **AI generovanie slovíčok** — napíš tému, vyber jazyky a AI vytvorí celú sadu (Gemini / Groq / Claude)
- **AI z fotky** — odfoť/nahraj stránku učebnice alebo screenshot a AI z nej vytiahne slovíčka (vision OCR)
- **AI z YouTube videa** (PLUS) — vlož odkaz na verejné video a AI z neho vytiahne slovíčka na učenie
- **Demo bez registrácie** — napíš tému a vyskúšaj to isté učenie ako v appke hneď na `/demo`
- **Autentifikácia** — email/heslo (so server-side validáciou sily hesla) alebo Google OAuth
- **Kategórie a slovíčka** — vytváranie, úprava, mazanie, organizácia do tematických sád
- **Flashcard testovanie** — 2 úrovne znalosti (viem / neviem), obojsmerne (originál → preklad aj naopak), ovládanie klávesnicou (medzerník prehrá slovíčko, ↑/↓ odkryje a skryje preklad, → posunie ďalej a označí „Neviem", 1/2 hodnotí Neviem/Viem), predčasné ukončenie so zápisom doterajších odpovedí
- **Príkladové vety** — každé slovíčko môže mať krátku vetu s prekladom. Pri sade z témy (do 50 slov) ju AI vráti rovno so slovom, k ostatným slovám sa dá doplniť tlačidlom na stránke sady; kartička ju ukáže po otočení, dá sa prehrať aj upraviť
- **Dopĺňanie do viet** — druhý režim testu: veta s vynechaným slovom, jej preklad a výber zo štyroch možností. Pri slove sa berie jeho príkladová veta, pri fráze či dialógu (heslo z troch a viac slov) sa vynechá slovo priamo z nej — sady fráz tak fungujú hneď. Bez volania AI
- **AI tútor s pamäťou** (`/tutor`, PLUS) — hlasový rozhovor s avatarom „Lexi" (Gemini, záloha Groq — zadarmo; Claude len cez `TUTOR_PROVIDER=claude`). Pamätá si používateľa naprieč rozhovormi: profil (fakty, typické chyby, úroveň), súhrny relácií a spomienky s vektorom v **pgvector**, ktoré sa k správe vyhľadajú podľa významu. Nové slovíčka z rozhovoru idú do sady „AI tútor". Reč ↔ text cez Web Speech API priamo v prehliadači
- **3D postavička Lexi** — namiesto 2D avatara si v nastaveniach Lexi vyberieš 3D postavičku (Polybot, Robert, Amazonas zo zbierky 100Avatars od Polygonal Mind, **CC0**). Three.js 0.180 + three-vrm 3.5.5 sú v `static/vendor/` (CSP nepustí CDN), modely v `static/avatars/`. Modul `lexi-avatar3d.js` sleduje atribúty 2D avatara (`data-state`, `data-mood`, `data-mouth`, `.blink`), takže ústa podľa samohlások, žmurkanie a naklonenie hlavy idú bez zmeny logiky rozhovoru; bez WebGL ostáva 2D. Výber si pamätá prehliadač
- **Pokyny pre Lexi** (PLUS) — na obrazovke Lexi čaká pole na pokyn hlasom alebo písaním, po slovensky aj po anglicky: „sprav mi 20 slovíčok o letisku" (návrh cez `/ai-preview`, uloží sa až po „áno"), „precvič ma z 12 lesson" (učenie), „poďme sa rozprávať" (tútor, aj nad sadou). Pokyn rozoberie AI (`POST /api/v1/assistant/command`, Gemini/Groq) na jednu akciu; id sady musí patriť používateľovi
- **Rozhovor nad sadou bez PLUS** — na obrazovke Lexi (`/tutor?set=ID`): AI (Gemini, záloha Groq) vedie krátky rozhovor v jazyku, ktorý sa používateľ učí, na zvolenej úrovni (A1 – C1), smeruje ho k desiatim slovíčkam zo sady a opravuje chyby. Jeden rozhovor = jedno AI generovanie, najviac 12 správ; len pri vlastných sadách, server si ho nepamätá
- **Počúvanie** — dedikovaný režim prehrávania podľa úrovne znalosti; ráta sa do série dní a grafu aktivity, ale nie do úspešnosti (pri prehrávaní sa neodpovedá)
- **Import slovíčok** — hromadné nahrávanie z Excelu/CSV
- **Zdieľanie sady linkom** — vygeneruj odkaz (`/s/KÓD`), ktokoľvek si sadu skopíruje do svojho účtu (základ učiteľského kanála)
- **Triedy pre učiteľov** (PLUS) — učiteľ založí triedu, žiaci sa pridajú kódom (`/c/KÓD`) aj bez e-mailu (pseudonymné účty à la Kahoot), sady triedy vidia live a učiteľ má prehľad pokroku žiakov aj 10 slov, v ktorých trieda chybuje najčastejšie
- **Štatistiky** — rozloženie znalosti, séria dní, mastery, „Naučené za 7 dní" (z histórie zmien úrovne), panel „Kde ti to nejde" s tromi najslabšími sadami a odkazom rovno do testu; vlastná obrazovka `/statistiky`, odkaz je v Profile
- **Dark mode + EN/SK** — svetlý/tmavý režim a dvojjazyčné rozhranie; jazyk verejných stránok určuje URL (`/` slovensky, `/en` anglicky) a aplikuje sa už na serveri
- **Plus verzia** — rozšírené limity kategórií
- **PWA** — inštalovateľná ako mobilná appka, funguje offline (Service Worker)
- **Email notifikácie** — uvítacie emaily, reset hesla, notifikácie o dotazoch
- **Kontaktný formulár** — v pätičke, bez prihlásenia
- **GDPR** — export dát (JSON, vrátane kontaktných správ), zmazanie účtu (ORM cascade + inquiries), Privacy Policy + Obchodné podmienky (SK/EN), informačná cookie lišta (len nevyhnutné cookies — banner súhlasu netreba)
- **Bezpečnosť** — rate limiting, security hlavičky (CSP/HSTS/…), self-hostované fonty
- **Admin panel** — správa používateľov, prehľad platieb, správa dopytov, logy, denné joby
- **Grafana dashboard** — biznis metriky (MRR/ARR, DAU, rast, tržby) naživo zo Supabase (viď `docs/grafana/`)

---

## 🛠️ Technológie

### Backend
- **FastAPI** 0.118.0 — Python web framework (s `lifespan` namiesto `on_event`)
- **SQLAlchemy** 2.0.43 — ORM
- **PostgreSQL** (Supabase) — databáza
- **Bcrypt** — hashovanie hesiel
- **Python-JOSE** — JWT tokeny
- **FastAPI-Mail** — email služba
- **Authlib** — Google OAuth
- **Anthropic SDK** — Claude AI
- **httpx** — async HTTP klient (Groq & Gemini REST API)
- **slowapi** — rate limiting

### AI poskytovatelia
| Poskytovateľ | Model (default) | Cena |
|--------------|-----------------|------|
| **Google Gemini** (predvolený) | `gemini-2.5-flash` | free tier cez AI Studio |
| **Groq** (automatický fallback) | `llama-3.3-70b-versatile` | free tier (~14 400 req/deň) |
| **Anthropic Claude** | `claude-opus-4-8` | platený — len na explicitné vyžiadanie |

Pri zlyhaní providera sa automaticky skúsi ďalší v poradí (`_provider_chain`) — **okrem generovania z videa**, ktoré zvláda jedine Gemini (YouTube odkaz cez `file_data.file_uri`, len na `v1beta`; Groq ani Claude video nestiahnu). Preto je video **len pre PLUS** a pri 429 vracia „skús neskôr" bez záložného providera.

> Do AI sa posiela **iba text zadania (prompt) + zvolené jazyky** — žiadne identifikačné údaje používateľa. Pri generovaní z fotky sa posiela nahraný obrázok, pri generovaní z videa **iba URL videa** (video sťahuje Google, nie naša appka), pri dopĺňaní príkladových viet **slovíčka danej sady a ich preklady**, pri rozhovore s AI **slovíčka vybrané do rozhovoru, zvolená úroveň a správy, ktoré používateľ napíše**. Rozhovor sa neukladá — server si ho nepamätá a klient ho drží len do zavretia stránky.

**Príkladové vety a veľkosť odpovede:** veta s prekladom zhruba strojnásobí výstup na slovo, preto sa pri tvorbe sady pýta len do `EXAMPLES_INLINE_MAX_COUNT = 50` slov — 200 slov by sa nezmestilo do limitu Groq (8192 tokenov) a Gemini by prekročilo 60 s timeout. Dopĺňanie k existujúcim slovám ide po dávkach `EXAMPLES_BATCH_SIZE = 40`; jedna dávka = jedno AI generovanie z denného limitu. Fotka a video vety nevracajú.

### Frontend
- **Jinja2** — template engine
- **Vanilla JavaScript** — bez frameworkov
- **CSS3** — moderný dizajn, dark mode, CSS premenné
- **Zdieľaný design system** — `static/css/design-system.css` je jediný zdroj pravdy pre vzhľad (tokeny, dark mode cez `data-theme`, komponenty `btn`/`card`/`pill`/`icon-tile`/`ds-nav`). Šablóny ho linkujú a **nedefinujú si vlastné `:root` bloky**.
- **Inter + Space Grotesk** — self-hostované variabilné fonty (Inter = text, Space Grotesk = nadpisy; žiadne volania na Google Fonts CDN)
- **Font Awesome 6.4** — self-hostované ikony v `static/vendor/fontawesome/` (žiadny CDN)
- **Chart.js 4.5** — self-hostované grafy v `static/vendor/chartjs/` (žiadny CDN)
- **Service Worker** — PWA / offline

> Aplikácia **nevolá žiadny externý CDN** — všetky fonty, ikony aj skripty sú self-hostované (GDPR-friendly, prísna CSP `'self'`).

---

## 🔒 Bezpečnosť a súkromie

- **Heslá** — bcrypt hash; server-side validácia sily (min. 8 znakov, veľké + malé písmeno, číslica) na registrácii aj resete
- **Validácia vstupov** — `EmailStr` na registrácii/prihlásení, Pydantic schémy
- **Rate limiting** (per IP, slowapi; adresa = posledná verejná v `X-Forwarded-For`, prvú si návštevník vie vymyslieť — `app/services/client_address.py`):
  - `register` 60/h (celá trieda ide spoza jednej školskej IP) · `login` 10/min · `forgot-password` 3/h · `reset-password` 5/h
  - `inquiry` 5/h · `ai-preview` 10/h · `preview` 10/h · `preview-image` 10/h · `preview-file` 20/h · `ai-save` 20/h · `ai-examples` 20/h · `chat/start` 10/h · `chat/reply` 120/h (ochrana AI kreditov)
- **Generovanie z videa** — prijímame len odkazy na YouTube domény; cudziu adresu parser odmietne, aby sa `file_uri` nedal nasmerovať inam. Verejnosť videa sa overí cez oEmbed **pred** volaním Gemini
- **Security hlavičky** (middleware): `Content-Security-Policy`, `Strict-Transport-Security` (v produkcii), `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`
- **CORS** — origins podľa prostredia (localhost len v DEBUG; vlastná doména cez env `FRONTEND_ORIGIN`)
- **Session** — `HttpOnly` + `Secure` (v produkcii) cookie, `SameSite=Lax`
- **Admin** — endpointy chránené allow-listom emailov (`ADMIN_EMAILS`)
- **Chyby** — interné detaily sa logujú, klientovi sa vracia generická hláška
- **GDPR** — self-hostované fonty (žiadny leak IP na Google), Privacy Policy (`/privacy`) s identifikáciou prevádzkovateľa a dobou uchovávania, Obchodné podmienky (`/terms`), export dát a zmazanie účtu

---

## 📋 Požiadavky

- Python 3.12+
- PostgreSQL databáza (Supabase)
- Gmail účet pre SMTP (email služba)
- Google Cloud projekt (pre OAuth)
- API kľúč pre AI (Gemini odporúčaný — zadarmo cez [AI Studio](https://aistudio.google.com); Groq ako fallback na [console.groq.com](https://console.groq.com))

---

## 🚀 Inštalácia a spustenie

```bash
# 1. Klonovanie
git clone https://github.com/Lipnicanmilos/lexinova.git
cd lexinova

# 2. Virtuálne prostredie
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# 3. Závislosti
pip install -r requirements.txt

# 4. Konfigurácia — vytvor .env (viď nižšie)

# 5. Spustenie
uvicorn app.main:app --reload --port 8000
# alebo: python -m app.main
```

Aplikácia beží na `http://localhost:8000`.

### `.env` súbor

```env
# Databáza
DATABASE_URL=postgresql://user:password@host:port/database

# Bezpečnosť
SECRET_KEY=your-super-secret-key-min-32-characters   # min. 32 znakov pri DEBUG=false

# Google OAuth
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback

# Email (Gmail SMTP)
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-specific-password
MAIL_FROM=your-email@gmail.com

# Prostredie
DEBUG=true                        # false v produkcii (zapne HSTS, secure cookies, vypne localhost CORS)
# FRONTEND_ORIGIN=https://tvoja-domena.sk   # voliteľné — pridá vlastnú doménu do CORS

# AI poskytovatelia (stačí jeden)
GEMINI_API_KEY=AIzaSy...          # Google Gemini — zadarmo cez AI Studio, predvolený
GROQ_API_KEY=gsk_...              # Groq — zadarmo, automatická záloha
ANTHROPIC_API_KEY=sk-ant-...      # Claude — platený API kredit (predplatné Pro ho nepokrýva); len na vyžiadanie

# Ľudský hlas Lexi (voliteľné) — Google Cloud Text-to-Speech cez servisný účet Cloud Runu
# LEXI_VOICE=chirp                # chirp (Chirp 3 HD) alebo neural2; prázdne = hlas prehliadača
# VOICE_MONTHLY_CHARS=900000      # mesačný strop znakov, potom sa číta hlasom prehliadača

# YouTube (voliteľné) — bez neho sa NEVYNUCUJE 20-min strop dĺžky videa
YOUTUBE_API_KEY=AIzaSy...         # YouTube Data API v3; jediný zdroj dĺžky videa

# Admin (voliteľné)
ADMIN_EMAILS=admin@example.com,other@example.com
INQUIRY_TO=admin@example.com      # kam posielať notifikácie o dotazoch

# Logy a monitoring (voliteľné)
ERROR_ALERT_EMAIL=admin@example.com   # e-mail upozornenia pri chybách (ERROR+); prázdne = vypnuté
# LOG_DIR=logs                        # priečinok pre rotujúce logy (default: ./logs)

# Analytika (voliteľné) — bez ANALYTICS_DOMAIN sa skript vôbec nevykreslí,
# takže lokálny vývoj ani testy neposielajú dáta. Na produkcii sa nastavuje
# v cloudbuild.yaml cez --update-env-vars, nie ručne v Cloud Rune.
# ANALYTICS_DOMAIN=lexinova.fun
# ANALYTICS_SRC=https://plausible.io/js/script.js   # zmeniť len pri self-hostingu

# Platby — Paddle (Merchant of Record; voliteľné, bez nich sú platby neaktívne)
BILLING_ENABLED=false                 # true = predaj PLUS zapnutý; false = profil ukáže „Už čoskoro"
PADDLE_ENV=sandbox                    # sandbox (default) alebo production
PADDLE_API_KEY=...                    # server API kľúč (pdl_sdbx_... / pdl_live_...)
PADDLE_CLIENT_TOKEN=...               # client-side token pre Paddle.js (test_... / live_...)
PADDLE_WEBHOOK_SECRET=...             # tajný kľúč na overenie webhookov
PADDLE_PRICE_MONTHLY=pri_...          # price ID pre PLUS Mesačne (€4,99)
PADDLE_PRICE_ANNUAL=pri_...           # price ID pre PLUS Ročne (€39,99)

# Migrácia — spusti create_all len pri explicitnom požiadaní
# RUN_DB_CREATE_ALL=1

# Override modelov (voliteľné)
# GEMINI_MODEL=gemini-2.5-flash
# GROQ_MODEL=openai/gpt-oss-120b      # pri 404 (vypnutý model) skúsi llama-3.1-8b-instant
# GROQ_VISION_MODEL=qwen/qwen3.6-27b
# CLAUDE_MODEL=claude-opus-4-8
# Lexi: rozhovor a pokyny (/tutor)
# TUTOR_PROVIDER=gemini                 # gemini → záloha Groq; groq = Groq prvý; claude = Claude API (platený kredit)
# TUTOR_GEMINI_MODEL=gemini-3.5-flash-lite  # rozhovor a pokyny; pri 404/429 ďalšie modely (každý má vlastnú kvótu)
# TUTOR_SUMMARY_GEMINI_MODEL=           # súhrn relácie do pamäte; prázdne = GEMINI_MODEL
# TUTOR_GROQ_MODEL=                     # Groq pre tútora; prázdne = GROQ_MODEL
# TUTOR_MODEL=claude-haiku-5-5          # len pri claude: rozhovor
# TUTOR_SUMMARY_MODEL=claude-sonnet-5-5 # len pri claude: súhrn relácie do pamäte
# GEMINI_EMBED_MODEL=gemini-embedding-001  # vektory spomienok (768 rozmerov)
# GROQ_STT_MODEL=whisper-large-v3 # prepis reči (po kvóte skúsi druhý model)
# TUTOR_DAILY_MESSAGES=100              # strop správ na používateľa a deň
# TUTOR_SESSION_MESSAGES=300            # strop správ v jednom rozhovore
# Limity Free účtu
# AI_DAILY_LIMIT_FREE=3                 # AI generovaní za deň (téma + fotka spolu)
```

---

## 🧪 Testy

Automatické testy (pytest) bežia proti dočasnej **SQLite** databáze — nepotrebujú Supabase ani internet, neposielajú reálne e-maily a rate limiting majú vypnutý (okrem testu, ktorý ho overuje).

### Príprava (raz)

```powershell
# Aktivuj virtuálne prostredie
.\venv\Scripts\Activate.ps1        # Windows PowerShell
# venv\Scripts\activate.bat        # Windows cmd
# source venv/bin/activate         # Linux/Mac

# Nainštaluj závislosti (vrátane pytest)
python -m pip install -r requirements.txt
```

### Spustenie

```bash
python -m pytest                       # všetky testy
python -m pytest -v                    # podrobný výpis (každý test zvlášť)
python -m pytest tests/test_auth.py    # konkrétny súbor
python -m pytest -k password           # len testy s "password" v názve
```

> Tip: `python -m pytest` (namiesto holého `pytest`) funguje vždy, aj keď bol venv premenovaný/presunutý.

Pokrývajú: načítanie verejných stránok, security hlavičky, self-hostované fonty, validáciu registrácie (email + sila hesla), prihlásenie, rate limiting (429), platby (Paddle webhooky), PLUS limity, štatistiky, denné joby (lazy scheduler + admin správa) aj AI generovanie z fotky a z videa (AI volania sú mockované — nikdy sa nevolá reálne API), zdieľanie sád linkom aj triedy (učiteľ/žiak, pseudonymné účty, pokrok žiakov cez `word_progress`), históriu zmien úrovne slovíčka, opakovanie v štatistikách, SEO základy verejných stránok (popis, canonical, náhľad pri zdieľaní, jeden H1, odkazy v HTML bez JS) a dvojjazyčné URL s hreflang. Ďalej strážia **počet dotazov do databázy** (ukladanie výsledkov testu, história aktivity, nástenka jedným requestom) — nad vzdialenou databázou rozhoduje počet ciest, nie cena dotazu — a **podmnožinu ikon** (nová ikona bez pregenerovania by sa ticho nevykreslila). Pribudli **resource hints** (preload fontov pred `fonts.css`, `crossorigin` na každom — bez neho sa font stiahne dvakrát), **offline fallback service workera** (cachovaná nástenka sa smie vrátiť len na stránkach za prihlásením, nie na landing page) a **prepínač jazyka** (jazyk určuje URL, nie `localStorage`, a je to `<a href>`, takže na anglické verzie vedie odkaz, ktorý crawler prejde). Najnovšie **príkladové vety** (prompt, uloženie, dopĺňanie po dávkach vrátane vrátenia kvóty pri zlyhaní AI), **dopĺňanie do viet** (hľadanie slova vo vete, výber možností, filter úrovne) a **rozhovor s AI** (podpísaný lístok rozhovoru sa nedá podvrhnúť ani preniesť na inú sadu či účet, strop správ, vrátenie kvóty pri zlyhaní, tvar požiadavky na Gemini). Aktuálne **828 testov**.

### 🌐 E2E smoke test (živý prehliadač proti produkcii)

`scripts/e2e_smoke.py` je end-to-end „smoke" test, ktorý **naozaj otvorí Chromium** (Playwright, viditeľné okno) a preklikaním celý užívateľský tok overí voči **živej produkcii** [`lexinova.fun`](https://lexinova.fun). Na rozdiel od pytestu nič nemockuje — reálna DB, reálne AI volania, reálne emaily nechodia len preto, že tok končí zmazaním účtu. Slúži na overenie po nasadení („deje sa naozaj to, čo má?").

**Čo prejde (plný beh, 23 krokov):**

1. registrácia → odhlásenie → login so zlým heslom (musí zlyhať) → login správnym heslom
2. perzistencia session po reloade · prepínač jazyka EN/SK
3. vytvorenie kategórie + ručné slovíčka · import z TXT a XLSX · duplicitný re-import (počet sa nesmie zmeniť) · import poškodeného súboru (musí hlásiť chybu)
4. flashcard test (všetky karty) · režim opakovania · úprava a zmazanie slovíčka
5. Free limit slov (import zastaví na 30, 31. slovo odmietnuté)
6. AI generovanie kategórie **z textu** aj **z fotky** (vision OCR nad vyrenderovaným PNG)
7. Free limity cez API: AI kvóta (429 na 4. generovaní), limit kategórií (400 na 6.)
8. zmazanie kategórie cez kôš · premenovanie cez ceruzku · zmena hesla na `/profile` + re-login
9. zmazanie účtu a kontrola, že sa ním už nedá prihlásiť (upratanie po sebe)

> ⚠️ **Poradie krokov je záväzné:** flashcard/import/limity musia bežať **pred** AI krokmi — Free účet má limit 5 kategórií (toľko najnovších má aj odomknutých) a AI kroky ich časť minú. AI kroky sú nedeterministické, preto sa overuje len *že pribudla nová kategória*, nie konkrétne slová.

**Odolnosť voči spadnutým behom:** ak z predošlého (prerušeného) behu zostal testovací účet, skript sa ním najprv prihlási (skúsi pôvodné aj zmenené heslo), zmaže ho a registráciu zopakuje.

**Report po každom behu** (aj po spadnutom):
- konzolový súhrn krokov s trvaniami (✅/❌ + koľko sa nespustilo)
- samostatný **HTML report** do koreňa repa — `e2e_report.html`: časy začiatku/konca, tabuľka krokov, tabuľka **HTTP volaní so stavovými kódmi** (200/303/4xx/5xx), pri zlyhaní chybová hláška + screenshot (`e2e_smoke_fail.png`)
- report sa **premaže hneď na štarte** (placeholder „BEŽÍ…"), takže sa nedá pomýliť s výsledkom minulého behu, a po skončení sa **automaticky otvorí v prehliadači**

> Oba artefakty (`e2e_report.html`, `e2e_smoke_fail.png`) sú v `.gitignore` — negitujú sa.

**Príprava (raz):**

```powershell
venv\Scripts\python.exe -m pip install playwright
venv\Scripts\python.exe -m playwright install chromium
```

**Spustenie:**

```powershell
venv\Scripts\python.exe scripts\e2e_smoke.py            # celý flow (23 krokov)
venv\Scripts\python.exe scripts\e2e_smoke.py --quick    # len účtový tok (7 krokov)
venv\Scripts\python.exe scripts\e2e_smoke.py --no-open   # neotvárať report v prehliadači
```

> Konštanty na začiatku skriptu (limity `WORD_LIMIT_FREE` / `CATEGORY_LIMIT_FREE` / `AI_DAILY_LIMIT_FREE`) musia sedieť s `app/services/limits.py` — ak sa zmenia limity v appke, uprav ich aj tu.

## 🕒 Denné joby (lazy scheduler)

Cloud Run škáluje na nulu a beží vo viacerých inštanciách — in-process cron
(APScheduler) preto nie je spoľahlivý. Namiesto neho appka používa **lazy
„anacron" vzor**: pri spracovaní requestov sa lacno skontroluje, či denný job
dnes už bežal, a ak nie (a je po jeho cieľovej hodine, default 03:00 UTC),
dobehne sa dodatočne.

**Ako to funguje:**

- **Registrácia jobov** — `app/services/jobs.py`; nový job = idempotentná funkcia
  `def moj_job(db): ...` + `register_job("moj_job", moj_job, run_after_hour=3)`.
- **Spúšťač** — middleware v `main.py` po každej odpovedi fire-and-forget spustí
  kontrolu (`app/services/scheduler.py`); DB sa dotkne max. **1× za 5 min na
  inštanciu**, samotná práca beží v threadpoole — requesty nič nespomaľuje.
- **Práve jeden beh denne** — atomický `UPDATE job_runs ... WHERE last_run_date < today`;
  medzi súbežnými inštanciami vyhrá tá, ktorej UPDATE zmenil riadok.
- **Stav v DB** — tabuľka `job_runs` (posledný beh, stav `ok`/`error`/`running`,
  posledná chyba). Migrácia: `migrations/2026-07-09_job_runs.sql`.
- **Chyby** — zachytia sa, zapíšu do `job_runs`, zalogujú ako ERROR (spustí
  e-mail alert) a nikdy nezhodia request. Job sa skúsi znova ďalší deň.

**Aktuálne joby:** `expire_subscriptions` — vypne PLUS používateľom s expirovaným
predplatným (inak by sa to stalo až pri ich ďalšom prihlásení).

**Správa v admin paneli** — záložka **Joby** v `/admin`: zoznam registrovaných
jobov (cieľová hodina, posledný beh, stav, chyba), **manuálne spustenie** ▶,
**prestavenie cieľovej hodiny** 🕐 (override v DB, null = default z kódu)
a **história behov** 🕘 (tabuľka `job_run_history`, auto aj manuálne behy).
Migrácia: `migrations/2026-07-09_job_runs_admin.sql`.

> Obmedzenie vzoru (akceptované): ak celý deň nepríde žiadny request, job
> dobehne až s prvou návštevou v nasledujúci deň.

## 📊 Logy a monitoring

- **Konzola** — všetky logy idú na stdout (na Cloud Run ich zbiera Cloud Logging).
- **Rotujúci súbor** — `logs/lexinova.log`, rotácia každú polnoc, **drží sa ~48h**, staršie sa automaticky mažú. Priečinok cez `LOG_DIR`.
- **Admin prehliadač logov** — záložka **Logy** v admin paneli (`/admin`) zobrazuje posledné riadky logu naživo (`GET /api/admin/logs`, len admin), s **filtrovaním podľa úrovne** (INFO/WARNING/ERROR/CRITICAL) a **textovým vyhľadávaním**, výberom počtu riadkov a voliteľnou auto-obnovou každých 10 s.
- **E-mail upozornenia** — pri chybách (`ERROR+`) sa pošle e-mail na `ERROR_ALERT_EMAIL` (cez Gmail SMTP, neblokujúco cez frontu). Aktívne iba ak je `ERROR_ALERT_EMAIL` aj MAIL údaje nastavené.

> ⚠️ Na **Cloud Run** je súborový systém efemérny — admin prehliadač ukáže logy len aktuálnej inštancie od posledného reštartu. Pre trvalé online logy (~30 dní) použi **Google Cloud Logging**.

### 📈 Grafana — biznis dashboard

Biznis metriky (používatelia, PLUS/MRR/ARR, testy, DAU, úspešnosť, tržby) beží
v **Grafana Cloud (free)** napojenej priamo na Supabase Postgres cez read-only
rolu `grafana_ro` — bez zmien v aplikácii, **0 € navyše**.

- Rola vidí z tabuľky `users` len bezpečné stĺpce (**bez** `password` / `reset_token`)
  a má iba `SELECT`; tabuľky s RLS majú pre ňu select-only policies.
- Pripojenie ide cez Supabase **Session pooler** (TLS `require`).
- Hotový dashboard (15 panelov) sa importuje z JSON-u.

Kompletný návod, SQL skripty aj dashboard JSON: [`docs/grafana/`](docs/grafana/README.md).

## 🗄️ Databázová štruktúra

- **Users** — `id`, `email` (unikátny), `name`, `password` (bcrypt), `is_plus`, `dark_mode`, `created_at`, `last_login`, `reset_token`, `reset_token_expires`
- **Categories** — `id`, `name`, `description`, `user_id` → users, `created_at`, `updated_at`
- **Words** — `id`, `original_word`, `translation`, `language_from`, `language_to`, `category_id` → categories (CASCADE), `user_id`, `knowledge_level` (enum `dont_know`/`learning`/`know` — UI používa 2 úrovne, `learning` sa mapuje na `dont_know`), `times_tested`, `times_correct`, `last_tested`, `example_sentence` + `example_translation` (nepovinná príkladová veta v jazyku slova a jej preklad, do 300 znakov), `created_at`, `updated_at`
- **Payments** — `id`, `user_id` → users (SET NULL), `email`, `provider`, `provider_payment_id`, `provider_subscription_id`, `status`, `amount`, `currency` (default `EUR`), `description`, `created_at`
- **Inquiries** — `id`, `name`, `email`, `message`, `page`, `user_agent`, `is_read`, `created_at`
- **JobRuns** — `job_name` (PK), `last_run_date`, `last_run_at`, `last_status`, `last_error`, `run_after_hour` (stav denných jobov — lazy scheduler)
- **JobRunHistory** — `id`, `job_name`, `started_at`, `finished_at`, `status`, `error`, `triggered_by` (história behov jobov)
- **TestSessions** — `id`, `user_id`, `category_id`, `kind` (`test` = test s odpoveďami, `review` = prehrávanie v Opakovaní), `total`, `correct`, `created_at`. Opakovania sa rátajú do série dní a aktivity, ale nikdy do úspešnosti — `correct` je pri nich vždy 0
- **WordProgress** — `id`, `user_id`, `word_id`, `knowledge_level`, `times_tested`, `times_correct`, `last_tested` (pokrok žiaka na cudzích slovách zo sady triedy — učiteľove `words` ostávajú nedotknuté)
- **WordLevelEvents** — `id`, `user_id`, `word_id`, `previous_level`, `level`, `created_at`. Riadok pribudne **len pri skutočnej zmene úrovne**, nie pri každom opakovaní karty — tabuľka rastie s učením, nie s používaním. Z nej sa počíta „Naučené za 7 dní"

---

## 🧬 Migrácie

Schéma sa **nevytvára automaticky** — `create_all` beží len pri `RUN_DB_CREATE_ALL=1`. Zmeny schémy sú SQL súbory v `migrations/`, spúšťajú sa ručne na produkčnej DB (Supabase SQL editor alebo `psql`):

```bash
psql "$DATABASE_URL" -f migrations/2026-08-18_word_level_events.sql
```

Kód je písaný tak, aby **prežil deploy pred migráciou**: zápis aj čítanie novej tabuľky/stĺpca sú v `try/except (ProgrammingError, OperationalError)` s rollbackom, takže chýbajúca migrácia funkciu len vypne (metrika ukáže 0), nezhodí aplikáciu.

> ⚠️ **Výnimka: nový stĺpec v tabuľke, ktorú model číta celú.** `2026-10-04_word_examples.sql` pridáva stĺpce do `words` a model `Word` ich má v každom `SELECT`e — kód nasadený pred migráciou by zhodil každú stránku so slovíčkami. Takúto migráciu treba spustiť **pred** pushom; opačné poradie je bezpečné, starý kód nové stĺpce ignoruje.

| Migrácia | Čo pridáva |
|---|---|
| `2026-06-30_test_sessions.sql` | história testov (séria dní, grafy aktivity) |
| `2026-07-09_job_runs*.sql` | stav a história denných jobov |
| `2026-07-17_category_share.sql` | zdieľací kód kategórie |
| `2026-07-17_teacher_classes.sql` | triedy, členovia, sady triedy, `word_progress` |
| `2026-08-18_word_level_events.sql` | história zmien úrovne slovíčka („Naučené za 7 dní") |
| `2026-08-18_test_sessions_kind.sql` | rozlíšenie testu od opakovania (`kind`) |
| `2026-10-04_word_examples.sql` | príkladová veta a jej preklad pri slovíčku (**spustiť pred nasadením**) |
| `2026-10-28_tutor_memory.sql` | AI tútor: zapne **pgvector**, tabuľky `tutor_profiles`, `tutor_sessions`, `tutor_messages`, `tutor_memories` (`vector(768)` + HNSW index). Bez nej je vypnutý len `/tutor` |
| `2026-12-24_voice_usage.sql` | mesačný počet znakov ľudského hlasu Lexi (**spustiť pred zapnutím `LEXI_VOICE`**) |

---

## 🌍 Jazyk a SEO

**Jazyk verejných stránok určuje URL, nie `localStorage`.** Slovenská verzia je na pôvodnej adrese (primárny trh SK/CZ), anglická pod `/en` — `/` a `/en`, `/pricing` a `/en/pricing`, atď. Crawler nemá `localStorage`, takže predtým videl vždy len jazyk zapečený v šablóne (na homepage angličtinu).

- `app/services/i18n_html.py` prepíše hotové HTML do požadovaného jazyka: aplikuje `data-en`/`data-sk` atribúty (to isté, čo v prehliadači robí `partials/lang_boot.html`), nechá len príslušný blok `#content-sk`/`#content-en`, nastaví `<html lang>`, `canonical`, `og:locale` a doplní `hreflang` alternatívy (`x-default` → SK).
- Vďaka práci nad hotovým HTML sa nemusel prepísať každý reťazec v šablónach na `{{ ... }}`.
- V appke (dashboard, kartičky) jazyk naďalej rieši `partials/lang_boot.html` — inline skript v `<head>`, ktorý preklad aplikuje **počas parsovania HTML**, aby stránka neblikla pôvodným jazykom.
- Prihlásené stránky majú `<meta name="google" content="notranslate">` — automatický preklad Chromu prepisoval vlastný EN/SK prepínač (aj popisku tlačidla „EN" na „SK").

**Obsahový kanál:** `/slovicka` + `/slovicka/{slug}` — 26 tematických stránok po 18–20 slovíčkach s príkladovými vetami, poznámkami k častým chybám a prelinkovaním na príbuzné témy. Rozšírenie o novú tému = jeden záznam v `TOPICS` (`app/services/seo_topics.py`), sitemap sa naplní sama.

### Verzia a cache statiky

Verzia je v `app/version.py` v tvare `MAJOR.MINOR.BUILD`; **BUILD prepisuje git hook** `.githooks/pre-commit` na počet commitov, takže s každým commitom stúpne o jeden. Po naklonovaní repozitára ho treba raz zapnúť (hooky sa neverzujú samy):

```bash
git config core.hooksPath .githooks
```

Verzia je vidno v pätičke (`site-footer.js` ju číta z `<meta name="app-version">`, ktorý vkladá `partials/app_version.html`) a na `/api/version` — praktické na overenie, či deploy už prešiel:

```bash
curl -s https://lexinova.fun/api/version
```

Vlastné JS a CSS sa načítavajú s `?v={{ app_version }}`, takže po každom commite majú novú URL a prehliadač aj Service Worker si ich stiahnu znova. Vendor knižnice a fonty verziu nemajú — nemenia sa a inak by sa pri každom deployi sťahovali zbytočne.

> ⚠️ **Pri zmene vendor súborov alebo fontov bumpni `CACHE_NAME` v `app/static/sw.js`** — tie verziu v URL nemajú, takže ich Service Worker drží cache-first až do bumpu.

---

## 📁 Štruktúra projektu

```
LexiNova/
├── app/
│   ├── database/connection.py   # DB pripojenie
│   ├── models/                  # SQLAlchemy modely (user, category, word, payment, inquiry)
│   ├── routers/                 # Endpointy a stránky
│   │   ├── pages.py             # HTML stránky
│   │   ├── auth.py · users.py · categories.py · words.py
│   │   ├── dashboard.py         # /api/dashboard — Dnes a Sady jedným requestom
│   │   ├── demo.py              # živé AI generovanie v ukážke (bez prihlásenia)
│   │   ├── ai_chat.py           # rozhovor s AI nad slovíčkami sady (/chat/start, /chat/reply)
│   │   ├── admin.py             # Admin panel
│   │   └── inquiry.py           # Kontaktné dopyty
│   ├── schemas/                 # Pydantic schémy
│   ├── services/                # Business logika
│   │   ├── auth_service.py · email_service.py · ai_category_service.py
│   │   ├── i18n_html.py         # jazyk verejných stránok na serveri (/ vs /en, hreflang)
│   │   ├── seo_topics.py        # obsah tematických stránok „slovíčka na tému X"
│   │   ├── youtube.py           # parsovanie + overenie YouTube odkazu (oEmbed, dĺžka)
│   │   ├── session_auth.py · stats_service.py · runtime.py
│   │   ├── word_dedupe.py       # zlučovanie rovnakých hesiel do jednej kartičky
│   │   ├── cloze.py             # dopĺňanie do viet: nájde slovo vo vete, vyberie možnosti
│   │   ├── ai_chat_service.py   # rozhovor s AI: pokyny pre model, volanie Gemini/Groq
│   │   ├── demo_service.py      # cache + denný strop AI v ukážke
│   │   ├── timing.py            # meranie času v DB pre hlavičku Server-Timing
│   │   ├── scheduler.py · jobs.py   # denné joby (lazy „anacron" scheduler)
│   ├── static/
│   │   ├── css/fonts.css        # @font-face pre self-hostovaný Inter
│   │   ├── css/design-system.css # zdieľané tokeny, dark mode, komponenty
│   │   ├── css/app-shell.css    # spoločná hlavička a ovládacie prvky appky
│   │   ├── css/icons.css        # podmnožina FontAwesome (generovaná skriptom)
│   │   ├── css/page-*.css       # štýly stránok (presunuté z inline <style>)
│   │   ├── fonts/               # Inter + Space Grotesk woff2 (latin + latin-ext)
│   │   ├── icons/ · img/
│   │   ├── js/                  # offline-cache.js, site-footer.js, speech.js, page-*.js
│   │   └── sw.js                # Service Worker (PWA)
│   ├── templates/               # Jinja2 šablóny (vrátane privacy.html, terms.html, for_teachers.html)
│   │   └── partials/            # lang_boot.html (jazyk pred vykreslením), seo_footer_links.html, analytics.html
├── migrations/                  # SQL migrácie — spúšťajú sa ručne na Supabase
├── scripts/                     # jednorazové úlohy a generátory
│   ├── build_icon_subset.py     # podmnožina FontAwesome (271 kB → 9 kB)
│   └── merge_duplicate_words.py # zlúči duplicitné heslá v starých dátach
│   └── main.py                  # Vstupný bod (lifespan, middleware, security hlavičky)
├── docs/grafana/                # Grafana biznis dashboard (SQL + JSON + návod)
├── requirements.txt
├── requirements-dev.txt         # nástroje pre vývoj (fonttools pre ikony)
├── runtime.txt                  # Python verzia
└── README.md
```

---

## 🌐 API Endpointy

### Autentifikácia
- `POST /api/v1/register` · `POST /api/v1/login` · `GET /api/v1/logout`
- `GET /auth/google` — Google OAuth
- `POST /api/v1/forgot-password` · `POST /api/v1/reset-password`

### Používateľ
- `GET /api/user` · `PATCH /api/user/plus` · `PATCH /api/user/dark-mode`
- `DELETE /api/user` — zmazať účet (vrátane všetkých dát); najprv ukončí predplatné v Paddle, inak vráti 502 a účet ostane
- `GET /api/user/stats` · `GET /api/user/export` — export dát (JSON)
- `GET /api/dashboard` — používateľ + štatistiky + kategórie **jedným requestom**

> Dnes a Sady volajú `/api/dashboard`. Tri samostatné requesty sa navzájom brzdili
> (merané na produkcii: tri súbežné 2220 ms každý oproti 1076 ms samostatne) a
> každý platil vlastnú réžiu. Pôvodné tri endpointy ostávajú — používajú ich iné
> stránky, offline cache aj čiastočné obnovenie po zmene sady. Obe cesty stavajú
> odpoveď z tých istých funkcií (`build_user_payload`, `build_stats_payload`,
> `build_categories_payload`), takže sa nemôžu rozísť.

### Kategórie
- `GET|POST /api/v1/categories` · `GET|PUT|DELETE /api/v1/categories/{id}`
- `GET /api/v1/categories/{id}/stats`
- `POST /api/v1/categories/ai-preview` — vygeneruje sadu z témy a **neuloží ju** (návrh na odsúhlasenie, používajú ho pokyny pre Lexi)

```json
{
  "prompt": "základné slovíčka pri cestovaní",
  "language_from": "en",
  "language_to": "sk",
  "count": 25,
  "ai_provider": "gemini"
}
```
> `ai_provider`: `"gemini"` (predvolený, fallback groq) · `"groq"` · `"claude"`

- `POST /api/v1/categories/preview-image` — návrh z fotky/screenshotu (multipart: `image`, `language_from`, `language_to`; max 5 MB, PNG/JPG/WEBP/GIF, max 60 slov)
- `POST /api/v1/categories/preview-file` — návrh z Excelu, CSV alebo TXT (multipart: `file`, `language_from`, `language_to`)
- `POST /api/v1/categories/ai-save` — uloží to, čo používateľ v náhľade nechal (bez volania AI)
- `POST /api/v1/categories/preview` — jedno pole na novú sadu: samo rozozná tému, zoznam slov, dvojice aj odkaz na YouTube video (video **len PLUS**, max 100 slov)

```json
{
  "text": "https://www.youtube.com/watch?v=8SoLpg_eYTg",
  "language_from": "en",
  "language_to": "sk"
}
```
> Prijme `watch?v=`, `youtu.be/`, `/shorts/`, `/embed/`, `/live/`. Video musí byť **verejné** (overuje sa cez oEmbed pred volaním AI) a max **20 min** (strop platí len ak je nastavený `YOUTUBE_API_KEY`).
> Odpovede: `403` free účet · `400` neplatný/súkromný/dlhý odkaz · `429` vyčerpaná Gemini kvóta · `502` AI zlyhalo

- `POST /api/v1/categories/{id}/ai-examples` — doplní príkladové vety slovám sady, ktoré žiadnu nemajú. Jedno volanie = jedna dávka (najviac 40 slov) = jedno AI generovanie; odpoveď `{filled, remaining}`, klient volá znova, kým niečo zostáva a dávka niečo doplnila. Existujúcu vetu neprepisuje; pri zlyhaní AI sa kvóta vráti (`502`, pri vyčerpanej kvóte providera `429`)

**Rozhovor s AI** (len vlastné sady):

- `POST /api/v1/categories/{id}/chat/start` — `{"level": "B1"}`; vyberie najviac 10 slovíčok (najprv tie na úrovni „Neviem"), odpočíta jedno AI generovanie a vráti `{token, words, reply, messages_left}`. Pri zlyhaní AI sa generovanie vráti (`502`, pri vyčerpanej kvóte providera `429`)
- `POST /api/v1/categories/{id}/chat/reply` — `{token, messages}`; `messages` je celá doterajšia história (`role`: `assistant` / `user`, začína AI, končí používateľ). Vráti `{reply, messages_left}` a denný limit už neodpočítava

> Server si rozhovor **nepamätá** — žiadna tabuľka, žiadna migrácia. `token` je podpísaný lístok (`itsdangerous`, platnosť 2 h) s id používateľa, sady, vybraných slov a úrovňou; pokyny pre AI sa z neho skladajú na serveri zo slov v databáze, klient ich nevidí ani nemení. Rozhovor má strop 12 správ používateľa po najviac 500 znakov, takže okno neslúži ako všeobecný chatbot.

**AI tútor s pamäťou** (PLUS alebo admin; nikdy žiacky účet):

- `GET /api/v1/tutor/state` — `{available, reason?}`, profil (úroveň, jazyk, fakty, chyby, počet relácií), rozbehnutá relácia s históriou, zostatok správ na dnes
- `POST /api/v1/tutor/sessions` — `{"level": "B1", "language_from": "en", "bilingual": true}` (všetko voliteľné; `bilingual` = Lexi hovorí po slovensky aj učeným jazykom, ten píše do `{}` a stránka ho číta iným hlasom); staršie nezhrnuté relácie najprv zhrnie, potom vráti pozdrav `{session_id, reply, level, language_from, messages_left, messages_left_today}`
- `POST /api/v1/tutor/sessions/{id}/messages` — `{"text": "...", "bilingual": true}` → `{reply, correction, messages_left, messages_left_today}`. Históriu drží server; obe správy sa uložia až po úspešnej odpovedi
- `POST /api/v1/tutor/sessions/{id}/messages/stream` — to isté po vetách (SSE): `correction`, `sentence`, nakoniec `done` alebo `error`; používa ho stránka Lexi, aby začala hovoriť skôr
- `POST /api/v1/tutor/sessions/{id}/end` — zhrnutie do pamäte: súhrn + nové fakty ako spomienky s vektorom, prepis faktov/chýb/úrovne v profile, nové slovíčka do sady „AI tútor" → `{summary, words_added, level}`
- `POST /api/v1/tutor/speak` — `{text, language, rate}` → MP3 ľudským hlasom; 503 = vypnutý alebo minutý mesačný strop, číta prehliadač
- `DELETE /api/v1/tutor/memory` — zabudni všetko (sada so slovíčkami ostáva)

> **Hlas:** prehliadač nahráva (MediaRecorder) a ticho po vete rozpozná sám (hlasitosť z `AnalyserNode` oproti hluku miestnosti); nahrávka ide na `POST /api/v1/tutor/transcribe` (telo = zvuk, `Content-Type: audio/webm|ogg|mp4`, max 3 MB) → **Groq Whisper** (`whisper-large-v3`, po kvóte turbo, potom Gemini) vráti `{text, language}` — jazyk vyberá len z `?languages=en,sk` (učený, materinský), takže sa dá hovoriť po anglicky aj po slovensky. Funguje aj vo Firefoxe. „Plynulý rozhovor" nechá mikrofón zapnutý, po odpovedi sa znova počúva a hlasná reč počas Lexi ju preruší. Nahrávka sa neukladá.
>
> **Pomoc po slovensky:** keď používateľ hovorí po slovensky alebo prosí o vysvetlenie, odpoveď končí riadkom „ⓘ …" v materinskom jazyku; API ho vracia zvlášť (`help`), klient ho ukáže pod odpoveďou a prečíta slovenským hlasom.
>
> **Nad sadou:** `POST /sessions` s `category_id` vlastnej sady vyberie 10 slovíčok (najprv neznáme) do pokynov; uložia sa ako riadok `role="focus"` v `tutor_messages` (bez migrácie). Tlačidlo na stránke sady vedie na `/tutor?set=ID`; bez PLUS ide rozhovor tam cez `/chat/start`.
>
> **Kto odpovedá:** `TUTOR_PROVIDER` (predvolene `gemini`, pri výpadku Groq; `claude` = Claude API s plateným kreditom — predplatné Claude Pro ho nepokrýva). Keď sú všetci vyťažení, API vráti 429.
>
> **Avatar:** SVG + CSS; JS prepína `data-state` / `data-mood`, žmurká v náhodných intervaloch a pri čítaní nahlas hýbe perami podľa udalosti `onboundary` (tvar úst zo samohlások slova). Hlas bez týchto udalostí ostáva pri slučke.
>
> **Ako funguje pamäť:** do pokynov pre AI ide pri každej správe (1) profil, (2) súhrny posledných 3 relácií a (3) 5 spomienok najbližších významom k práve napísanej správe — vektor správy z Gemini, triedenie `ORDER BY embedding <=> :q` v pgvectore. Vektory robí Gemini (`gemini-embedding-001`) aj vtedy, keď rozhovor vedie Claude — ten embedding model nemá. Embedding je best effort: pri výpadku sa spomienka uloží bez vektora a rozhovor beží ďalej s profilom a súhrnmi. Stropy: 600 znakov na správu, 300 správ na reláciu (`TUTOR_SESSION_MESSAGES`), `TUTOR_DAILY_MESSAGES` (100) na deň.

**Zdieľanie sady linkom** (Fáza 1 učiteľského kanála — free aj PLUS, zámerne bez paywallu):

- `POST /api/v1/categories/{id}/share` — vygeneruje (alebo vráti existujúci) zdieľací kód; odpoveď `{share_code, share_url}` (`/s/KÓD`)
- `DELETE /api/v1/categories/{id}/share` — zruší zdieľanie (link prestane fungovať, už importované kópie zostávajú)
- `GET /api/v1/categories/shared/{kód}` — verejný náhľad (meno, popis, počet slov, jazyky — bez slovíčok a bez identity vlastníka)
- `POST /api/v1/categories/import-shared` — `{"share_code": "..."}`; skopíruje sadu prihlásenému používateľovi (copy-on-import, štatistiky učenia sa nekopírujú)
- `GET /s/{kód}` — verejná landing stránka: náhľad + import jedným klikom (neprihlásený dostane CTA na login/registráciu s `?next=` späť)

> Kópia príde **celá aj nad limit 30 slov** (limit platí pre vlastnú tvorbu, rovnako ako pri XLSX importe), ale **počíta sa do limitu 5 kategórií**. Import vlastnej sady vracia `400`, duplicitné meno dostane sufix „(2)". Kód je 8 znakov bez zameniteľných písmen (O/0, I/1/L) — dá sa diktovať aj nahlas v triede.

### Slovíčka
- `GET|POST /api/v1/words` · `GET|PUT|DELETE /api/v1/words/{id}`
- `PATCH /api/v1/words/{id}/knowledge`
- `POST /api/v1/words/test/start` · `POST /api/v1/words/test/submit`
- `POST /api/v1/words/cloze/start` — úlohy dopĺňania do viet (rovnaké telo ako `test/start`): veta rozdelená na `sentence_before` / `sentence_hidden` / `sentence_after`, jej preklad a `options`. Slovo potrebuje príkladovú vetu, v ktorej sa dá nájsť (presne alebo ako ohnutý tvar — „travel" → „travelled"); fráza (heslo z troch a viac slov) vetu nepotrebuje, vynechá sa slovo z nej. Správnu možnosť nesie pole `answer`; výsledok sa odosiela cez `test/submit`. Stránka: `/test?category={id}&mode=cloze`
- `POST /api/v1/words/import` — import z Excelu/CSV

### Platby (Paddle)
- `GET /api/v1/billing/config` — konfigurácia pre Paddle.js overlay (token, price ID, prostredie)
- `GET /api/v1/subscription` — stav predplatného prihláseného používateľa
- `POST /api/v1/billing/cancel` — zruší predplatné ku koncu obdobia (prístup ostáva do expirácie)
- `GET /api/v1/billing/portal` — URL na správu predplatného (Paddle portal session, otvára sa v novej karte)
- `POST /api/webhooks/paddle` — webhooky (Paddle-Signature HMAC-SHA256 verifikácia)
- Admin `GET /api/admin/users` vracia aj stav predplatného (plán/status/expirácia) → stĺpec „Predplatné" v admin tabuľke

#### Testovanie platieb (Paddle sandbox)
Checkout beží cez Paddle.js overlay. V **sandbox** móde (`PADDLE_ENV=sandbox`) sa
neúčtujú reálne peniaze. Testovacie karty:

| Účel | Číslo karty | Exp. | CVC |
|------|-------------|------|-----|
| Úspešná platba (Visa) | `4242 4242 4242 4242` | hocijaký budúci dátum | hocijaké 3 čísla |
| Mastercard (success) | `5555 5555 5555 4444` | -//- | -//- |
| Vyžaduje 3DS overenie | `4000 0038 0000 0002` | -//- | -//- |
| Zamietnutá platba | `4000 0000 0000 0002` | -//- | -//- |

Predpoklady, aby sandbox checkout fungoval (jednorazové nastavenie v Paddle):
- **Approved domain** — Checkout settings → pridať doménu appky (bez `https://`/`www`)
- **Default payment link** — Checkout settings → URL na schválenej doméne (napr. `https://<doména>/profile`); bez neho Paddle vráti `transaction_default_checkout_url_not_set`
- DB migrácia spustená (stĺpce `paddle_*`), env premenné `PADDLE_*` nasadené na serveri

### Verejné / stránky
- `POST /api/inquiry` — kontaktný dotaz (bez prihlásenia)
- `GET /privacy` · `GET /terms` · `GET /refunds` — právne stránky (SK/EN)
- `GET /pricing` — cenník (Standard vs PLUS); vyžaduje ho Paddle pri website approval

### Admin (vyžaduje email v `ADMIN_EMAILS`)
- `GET /admin` — panel (HTML)
- `GET /api/admin/users` · `PATCH|DELETE /api/admin/users/{id}`
- `GET /api/admin/payments`
- `GET /api/admin/inquiries` · `PATCH|DELETE /api/admin/inquiries/{id}`
- `GET /api/admin/logs?lines=&level=&q=` — prehliadač logov (filter podľa úrovne + textu)
- `GET /api/admin/jobs` — denné joby (stav, hodina) · `PATCH /api/admin/jobs/{name}` — prestaviť hodinu
- `POST /api/admin/jobs/{name}/run` — spustiť hneď · `GET /api/admin/jobs/{name}/history` — história behov

---

## ☁️ Deployment (Google Cloud Run)

```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/lexinova
gcloud run deploy lexinova --image gcr.io/PROJECT_ID/lexinova --platform managed
```

V Cloud Run nastav environment variables (viď `.env` vyššie) — najmä `DATABASE_URL`, `SECRET_KEY`, OAuth, MAIL, aspoň jeden AI kľúč, `ADMIN_EMAILS` a `DEBUG=false`.

Prvotná migrácia schémy:

```bash
gcloud run jobs execute lexinova --update-env-vars RUN_DB_CREATE_ALL=1
```

> Pri bežnom štarte sa `create_all` nespúšťa — zrýchľuje to cold start a šetrí pripojenia na Supabase.

---

## ✅ Stav projektu

Aplikácia je pripravená na produkčnú prevádzku:

- **Autentifikácia & validácia:** email/heslo so server-side validáciou sily hesla + Google OAuth, Pydantic schémy na vstupoch
- **GDPR & súkromie:** Privacy Policy + Obchodné podmienky (SK/EN), export dát a zmazanie účtu, self-hostované fonty (žiadny externý CDN)
- **Kvalita:** pytest suite (665 testov), E2E smoke test proti produkcii (Playwright, 23 krokov), rotujúce logy (48h) + e-mail alerty + admin prehliadač logov, denné joby (lazy scheduler) so správou v admine
- **Doména:** `lexinova.fun` na Cloud Run (OAuth aj Paddle na nej fungujú)
- **Platby (Paddle):** 🟢 **LIVE a overené reálnou platbou (2026-07-10)** — doména schválená + KYC, live konfigurácia nasadená, E2E s reálnou kartou prešiel (checkout → webhook → aktivácia PLUS → zrušenie → refund). Predaj PLUS je ostrý.

- **Nájditeľnosť:** dvojjazyčné URL s hreflang, 26 tematických stránok + 4 dvojjazyčné články, sitemap 52 URL, štruktúrované dáta (WebApplication, FAQPage, LearningResource, Blog, BreadcrumbList, ItemList), property v Search Console

**Zostáva:** vyhodnotiť prvé dáta zo Search Console a podľa nich pridať ďalšie témy; obsah homepage (dnes ~200 slov); „Na zopakovanie" ako akčné tlačidlo a heatmapa série dní. Z auditu výkonu a SEO (20. 8. 2026): Brotli, subsetovanie fontov (~175 kB pri prvej návšteve), anglické tematické stránky a vlastný og:image. Voliteľne rozšírenie testov + Sentry. Po príkladových vetách a dopĺňaní do viet (4. 10. 2026): veta v Počúvaní, stĺpec s vetou v importe z Excelu, rozhovor s AI aj pre sady triedy (dnes len vlastné — žiaci môžu byť deti) a rozhodnúť, či má dopĺňanie meniť úroveň slova — pri štyroch možnostiach sa dá štvrtina trafiť naslepo.

Detailný zoznam úloh je v [`TODO.md`](TODO.md).

## 📄 Licencia

MIT License — voľne použiteľné pre osobné aj komerčné účely.

## 👤 Autor

**Miloš Lipničan**
- GitHub: [@Lipnicanmilos](https://github.com/Lipnicanmilos)
- Email: lipnicanmilos@gmail.com

## 🤝 Prispievanie

Pull requesty sú vítané! Pre väčšie zmeny prosím najprv otvor issue.
