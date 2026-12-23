/* Obrazovka Dnes: jedna hlavná akcia a týždeň. Sady sú v page-sets.js,
   čísla a graf v page-stats.js. Spoločné veci sú v app-core.js. */

/* ── INIT ── */
window.addEventListener('pageshow', async () => {
    setLang(currentLang);
    document.body.classList.add('stats-loading');
    await loadDashboard();
    // Predohrev offline stránok až po dátach — inak súťaží o linku práve
    // vtedy, keď čakáme na štatistiky.
    warmOfflinePages();
    setTimeout(() => document.body.classList.add('theme-ready'), 100);
});

/* Online: predohrej SW cache pre navigačné stránky, aby boli dostupné offline.
   Aj s ich skriptami a štýlmi: adresa má ?v=<verzia>, takže stránka, ktorú človek
   v tejto verzii ešte neotvoril, by sa offline otvorila bez nich. */
async function warmOfflinePages() {
    if (!navigator.onLine) return;
    const assets = new Set();
    for (const path of ['/sady', '/profile', '/listovanie', '/test', '/repeat']) {
        try {
            const html = await (await fetch(path, { credentials: 'include' })).text();
            for (const [, url] of html.matchAll(/(?:src|href)="(\/static\/[^"]+\.(?:js|css)[^"]*)"/g)) assets.add(url);
        } catch (e) { /* skúsi sa pri ďalšom otvorení */ }
    }
    assets.forEach(url => fetch(url).catch(() => {}));
}

async function loadDashboard() {
    const { stats, today, fromServer, failure } = await fetchDashboard(true);
    renderToday(stats, today, failure);
    renderWeek(stats);
    renderProgress(stats, today);
    document.body.classList.remove('stats-loading');
    if (fromServer) schedulePrefetch(allCategories);
}

/* Prefetch beží raz za načítanie stránky, až po `load` a potom v nečinnosti:
   timeout 4 s vynucoval spustenie aj vtedy, keď prehliadač ešte pracoval, a
   súťažil o to isté jedno vCPU s dotazmi, na ktoré používateľ čaká. */
let prefetchScheduled = false;
function schedulePrefetch(categories) {
    if (prefetchScheduled) return;
    prefetchScheduled = true;
    const run = () => prefetchAllWords(categories);
    const idle = () => 'requestIdleCallback' in window
        ? requestIdleCallback(run, { timeout: 15000 })
        : setTimeout(run, 5000);
    if (document.readyState === 'complete') idle();
    else window.addEventListener('load', idle, { once: true });
}

async function prefetchAllWords(categories) {
    if (!navigator.onLine || !categories?.length) return;
    if (window.WKOfflineCache) WKOfflineCache.prefetchAllCategories(categories);
}

/* ── ČO DNES ──
   Dávku skladá server naprieč sadami (services/learning.py), tu sa len povie,
   koľko jej je. „Hotovo" je jedna dávka za deň, nie prázdna fronta: komu na
   opakovanie čakajú stovky slov, ten by sa „hotovo" nedočkal nikdy. Hotovo je aj
   vtedy, keď sa dnes učilo a na opakovanie nič nečaká. */
function hasOpenWords() {
    const unlockedIds = unlockedOwnIds(allCategories);
    return allCategories.some(c => !isCategoryLocked(c, unlockedIds) && c.total_words > 0);
}

function cardsToday(stats) {
    const today = new Date().toISOString().slice(0, 10);
    return (stats?.activity || []).find(a => a.date === today)?.cards || 0;
}

function setTodayCard({ title, meta, button, href, quiet = false }) {
    // Vrchná kartička kôpky: po dnešnom učení fajka.
    document.getElementById('deckTop').innerHTML = quiet ? '<i class="fa-solid fa-check"></i>' : 'Aa';
    document.getElementById('todayTitle').textContent = title;
    document.getElementById('todayMeta').textContent = meta;
    document.getElementById('todayBtnText').textContent = button;
    const btn = document.getElementById('todayBtn');
    btn.href = href;
    btn.classList.toggle('primary', !quiet);
    btn.classList.toggle('outline', quiet);
}

function renderToday(stats, today, failure) {
    const sk = currentLang === 'sk';
    document.getElementById('heroStack').hidden = !!failure;

    if (failure === 'offline') {
        setTodayCard({
            title: sk ? 'Si offline' : "You're offline",
            meta: sk ? 'Učenie potrebuje pripojenie. Kartičky zo sád fungujú aj bez neho.'
                     : 'Learning needs a connection. Flashcards in your sets work without one.',
            button: sk ? 'Sady' : 'Sets',
            href: '/sady',
        });
        return;
    }
    if (!today) {
        // Kód chyby na karte: bez neho sa výpadok na diaľku nedá rozlíšiť.
        setTodayCard({
            title: sk ? 'Nepodarilo sa načítať' : "Couldn't load your words",
            meta: sk ? `Server teraz neodpovedá (${failure}). Skús to o chvíľu znova.`
                     : `The server is not responding (${failure}). Try again in a moment.`,
            button: sk ? 'Skúsiť znova' : 'Try again',
            href: '/dashboard',
        });
        return;
    }
    if (!allCategories.length) {
        setTodayCard({
            title: sk ? 'Čo sa chceš učiť?' : 'What do you want to learn?',
            meta: sk ? 'Zapni si hotový balíček slov, napríklad letisko alebo hotel. Vlastné slová si pridáš v Sadách.'
                     : 'Switch on a ready-made pack, such as the airport or a hotel. Add your own words in Sets.',
            button: sk ? 'Vybrať balíček' : 'Pick a pack',
            href: '/sady#balicky',
        });
        return;
    }
    if (!hasOpenWords()) {
        setTodayCard({
            title: sk ? 'Pridaj si slová' : 'Add some words',
            meta: sk ? 'V tvojich sadách zatiaľ nie je čo sa učiť.' : 'There is nothing to learn in your sets yet.',
            button: sk ? 'Sady' : 'Sets',
            href: '/sady',
        });
        return;
    }

    const learned = cardsToday(stats);
    const n = today.session_words;
    if (learned < today.session_size && (today.due > 0 || (today.new > 0 && !learned))) {
        // Nové slovo má v učení dve úlohy, kartičku a otázku.
        const minutes = Math.max(1, Math.ceil((n + today.session_new) / 3));
        setTodayCard({
            title: `${n} ${wordsLabel(n)}`,
            meta: sk ? `Asi ${minutes} min. Vyberiem ich za teba.` : `About ${minutes} min. I'll pick them for you.`,
            button: sk ? 'Začať' : 'Start',
            href: '/ucenie',
        });
        return;
    }
    // Slová čakajú aj po dnešnom učení; bez nich ide učenie navyše.
    const more = n > 0 ? '/ucenie' : '/ucenie?extra=1';
    const tomorrow = n > 0 || today.tomorrow > 0;
    setTodayCard(learned ? {
        title: sk ? 'Na dnes hotovo' : 'Done for today',
        meta: sk ? `Dnes máš za sebou ${learned} ${wordsLabel(learned)}.${tomorrow ? ' Zajtra ťa čakajú ďalšie.' : ''}`
                 : `You did ${learned} ${wordsLabel(learned)} today.${tomorrow ? ' More will be waiting tomorrow.' : ''}`,
        button: n > 0 ? (sk ? `Ešte ${n} ${wordsLabel(n)}` : `${n} more ${wordsLabel(n)}`)
                      : (sk ? 'Chcem ešte' : 'I want more'),
        href: more,
        quiet: true,
    } : {
        title: sk ? 'Dnes nič nečaká' : 'Nothing due today',
        meta: sk ? 'Všetko máš zopakované.' : 'You are all caught up.',
        button: sk ? 'Chcem ešte' : 'I want more',
        href: more,
        quiet: true,
    });
}

/* Pokrok pod týždňom: séria, zvládnuté slová, čo príde zajtra a najbližší
   odznak. Odznak je ten nezískaný, ktorému chýba najmenší kus. */
function renderProgress(stats, today) {
    const card = document.getElementById('progressCard');
    if (!stats || !today || !allCategories.length) { card.hidden = true; return; }
    const sk = currentLang === 'sk';
    const streak = stats.streak_days || 0;
    const know = stats.words_by_level?.know || 0;
    document.getElementById('tileStreak').textContent = streak;
    document.getElementById('tileStreakLabel').textContent = sk
        ? (streak === 1 ? 'deň v rade' : streak >= 2 && streak <= 4 ? 'dni v rade' : 'dní v rade')
        : (streak === 1 ? 'day streak' : 'days streak');
    document.getElementById('tileKnow').textContent = know;
    document.getElementById('tileKnowLabel').textContent = sk ? `${wordsLabel(know)} vieš` : `${wordsLabel(know)} you know`;
    document.getElementById('tileTomorrow').textContent = today.tomorrow || 0;

    const next = (stats.badges || [])
        .filter(b => !b.earned && b.target > 0)
        .sort((a, b) => (b.current / b.target) - (a.current / a.target))[0];
    const box = document.getElementById('nextBadge');
    box.hidden = !next;
    if (next) {
        document.getElementById('nextBadgeIcon').textContent = next.icon;
        document.getElementById('nextBadgeLabel').textContent = sk ? next.label_sk : next.label_en;
        document.getElementById('nextBadgeCount').textContent = `${Math.min(next.current, next.target)} / ${next.target}`;
        document.getElementById('nextBadgeFill').style.width =
            `${Math.round(Math.min(1, next.current / next.target) * 100)}%`;
    }
    card.hidden = false;
}

/* Týždeň od pondelka. Dni aktivity ráta server v UTC, preto aj tu. */
function renderWeek(stats) {
    const active = new Set((stats?.activity || [])
        .filter(a => (a.tests || 0) + (a.reviews || 0) > 0).map(a => a.date));
    const now = new Date();
    const todayIndex = (now.getUTCDay() + 6) % 7;
    const names = currentLang === 'sk'
        ? ['Po', 'Ut', 'St', 'Št', 'Pi', 'So', 'Ne']
        : ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'];
    let done = 0;
    document.getElementById('weekDots').innerHTML = names.map((name, i) => {
        const day = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() - todayIndex + i));
        const on = active.has(day.toISOString().slice(0, 10));
        if (on) done++;
        return `<div class="week-day ${on ? 'on' : ''} ${i === todayIndex ? 'today' : ''}"><span></span>${name}</div>`;
    }).join('');
    document.getElementById('weekCount').textContent = currentLang === 'sk' ? `${done} z 7 dní` : `${done} of 7 days`;
}
