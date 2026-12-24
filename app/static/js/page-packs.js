/* Záložka Balíčky na obrazovke Sady: hotové témy s prepínačom.
   Vypnutie slová len skryje, pokrok ostáva na serveri (services/packs.py). */
let packGroups = null;
let packLanguage = null;
const openLessons = new Set();  // rozbalené veľké balíčky, aby ich prekreslenie nezavrelo
const PACK_LANGUAGES = {
    en: { sk: 'Angličtina', en: 'English' },
    de: { sk: 'Nemčina', en: 'German' },
    es: { sk: 'Španielčina', en: 'Spanish' },
    it: { sk: 'Taliančina', en: 'Italian' },
    fr: { sk: 'Francúzština', en: 'French' },
    zh: { sk: 'Čínština', en: 'Chinese' },
};

function packsLabel(n) {
    if (currentLang !== 'sk') return n === 1 ? 'pack' : 'packs';
    return n === 1 ? 'balíček' : (n >= 2 && n <= 4) ? 'balíčky' : 'balíčkov';
}

function packSwitch(key, name, on) {
    const label = currentLang === 'sk' ? `Učiť sa balíček ${name}` : `Learn the pack ${name}`;
    return `<input type="checkbox" role="switch" class="switch" data-pack="${key}" aria-label="${escapeHtml(label)}"
                   ${on ? 'checked' : ''} onchange="togglePack(this)">`;
}

/* ── ZÁLOŽKY ──
   Záložka je v adrese, aby na balíčky viedol odkaz z Dnes a fungovalo Späť. */
function showSetsTab() {
    const packs = location.hash === '#balicky';
    document.getElementById('mySets').hidden = packs;
    document.getElementById('packs').hidden = !packs;
    document.querySelectorAll('.sets-tabs a').forEach(a => {
        if ((a.hash === '#balicky') === packs) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
    });
    if (packs && !packGroups) loadPacks();
}
window.addEventListener('hashchange', showSetsTab);

async function loadPacks() {
    try {
        const res = await fetch('/api/v1/packs');
        if (!res.ok) throw new Error('HTTP ' + res.status);
        packGroups = (await res.json()).groups;
        packLanguage = startPackLanguage();
        renderPacks();
    } catch (e) {
        console.warn('[WK] Balíčky sa nenačítali:', e);
        const sk = currentLang === 'sk';
        document.getElementById('packList').innerHTML = `
            <p class="packs-note">${sk ? 'Balíčky sa nepodarilo načítať. Skontroluj pripojenie.' : "Couldn't load the packs. Check your connection."}</p>
            <button type="button" class="app-btn outline" onclick="loadPacks()">${sk ? 'Skúsiť znova' : 'Try again'}</button>`;
    }
}

/* Naposledy zvolený jazyk, inak ten, v ktorom už je niečo zapnuté. */
function startPackLanguage() {
    let saved = null;
    try { saved = localStorage.getItem('packLanguage'); } catch (e) {}
    if (packGroups.some(g => g.language === saved)) return saved;
    return (packGroups.find(g => g.packs.some(p => p.enabled)) || packGroups[0]).language;
}

function setPackLanguage(language) {
    packLanguage = language;
    try { localStorage.setItem('packLanguage', language); } catch (e) {}
    renderPacks();
    document.querySelector('#packLanguages [aria-pressed="true"]')?.focus({ preventScroll: true });
}

function renderPackLanguages() {
    const codes = [...new Set(packGroups.map(g => g.language))];
    const box = document.getElementById('packLanguages');
    box.hidden = codes.length < 2;
    box.innerHTML = codes.map(code =>
        `<button type="button" aria-pressed="${code === packLanguage}" onclick="setPackLanguage('${code}')">${PACK_LANGUAGES[code]?.[currentLang] || code}</button>`
    ).join('');
}

function renderPacks() {
    const sk = currentLang === 'sk';
    renderPackLanguages();
    const groups = packGroups.filter(g => g.language === packLanguage);
    const big = groups.filter(g => g.lessons_icon);
    // Poradie určuje server; veľké balíčky majú spoločný nadpis na mieste prvého z nich.
    document.getElementById('packList').innerHTML = groups.map(g => {
        if (g.lessons_icon) return g === big[0] ? bigPacks(big) : '';
        return `
        <h2 class="pack-group">${escapeHtml(sk ? g.name_sk : g.name_en)}</h2>
        <ul class="pack-list">${packRows(g)}</ul>`;
    }).join('');
    renderPackSummary();
}

function packRows(g) {
    return g.packs.map(p => {
        const name = escapeHtml(p.name);
        const href = p.enabled ? `/category/${p.category_id}/words` : p.topic_url;
        return `
        <li class="pack-row">
            <span class="pack-icon ${g.id}"><i class="${p.icon}" aria-hidden="true"></i></span>
            <span class="pack-text">
                ${href ? `<a href="${href}">${name}</a>` : `<b>${name}</b>`}
                <span>${p.total_words} ${wordsLabel(p.total_words)}: ${escapeHtml(p.sample.join(', '))}…</span>
            </span>
            ${p.locked ? packLock(p.name) : packSwitch(p.key, p.name, p.enabled)}
        </li>`;
    }).join('');
}

function packLock(name) {
    const label = currentLang === 'sk' ? `PLUS odomkne lekciu ${name}` : `PLUS unlocks the lesson ${name}`;
    return `<a class="weak-plus" href="/profile" aria-label="${escapeHtml(label)}"><i class="fa-solid fa-lock" aria-hidden="true"></i> PLUS</a>`;
}

/* ── VEĽKÉ BALÍČKY ──
   Každý je jeden riadok a lekcie sa rozbalia až po ťuknutí: pätnásť riadkov
   naraz by odtlačilo témy, ktoré sú zadarmo. */
function bigPacks(groups) {
    const sk = currentLang === 'sk';
    const locked = groups.some(g => g.packs.some(p => p.locked));
    const note = locked
        ? (sk ? 'Slová rozdelené na lekcie, každé s vetou. Prvá lekcia je zadarmo, ostatné odomkne PLUS.'
              : 'Words split into lessons, each with a sentence. The first lesson is free, PLUS unlocks the rest.')
        : (sk ? 'Slová rozdelené na lekcie, každé s vetou a jej prekladom.' : 'Words split into lessons, each with a translated sentence.');
    return `
        <h2 class="pack-group">${sk ? 'Veľké balíčky' : 'Big packs'}</h2>
        <p class="packs-note">${note}</p>
        ${groups.map(g => {
            const words = g.packs.reduce((sum, p) => sum + p.total_words, 0);
            const on = g.packs.filter(p => p.enabled).length;
            const meta = `${words} ${wordsLabel(words)}, ${g.packs.length} ${sk ? 'lekcií' : 'lessons'}${on ? `, ${sk ? 'zapnuté' : 'on'}: ${on}` : ''}`;
            return `
            <details class="pack-list pack-big" ${openLessons.has(g.id) ? 'open' : ''} ontoggle="openLessons[this.open ? 'add' : 'delete']('${g.id}')">
                <summary class="pack-row">
                    <span class="pack-icon ${g.id}"><i class="${g.lessons_icon}" aria-hidden="true"></i></span>
                    <span class="pack-text"><b>${escapeHtml(sk ? g.name_sk : g.name_en)}</b><span>${meta}</span></span>
                    <i class="fa-solid fa-chevron-right" aria-hidden="true"></i>
                </summary>
                <ul>${packRows(g)}</ul>
            </details>`;
        }).join('')}`;
}

/* Lišta je tu stále, aj keď nie je nič zapnuté: keby sa zjavila až po prvom
   zapnutí, posunula by zoznam pod prstom a ďalšie ťuknutie by trafilo iný riadok. */
function renderPackSummary() {
    const sk = currentLang === 'sk';
    const on = packGroups.flatMap(g => g.packs).filter(p => p.enabled);
    const words = on.reduce((sum, p) => sum + p.total_words, 0);
    document.getElementById('packSummary').hidden = false;
    document.getElementById('packLearn').style.visibility = on.length ? '' : 'hidden';
    document.getElementById('packSummaryText').textContent = on.length
        ? `${sk ? 'Zapnuté' : 'On'}: ${on.length} ${packsLabel(on.length)}, ${words} ${wordsLabel(words)}`
        : (sk ? 'Zatiaľ nič nie je zapnuté' : 'Nothing is on yet');
}

/* Prepínač je v zozname balíčkov aj na karte zapnutého balíčka v Mojich sadách. */
async function togglePack(input) {
    const sk = currentLang === 'sk';
    const on = input.checked;
    input.disabled = true;
    try {
        const res = await fetch(`/api/v1/packs/${input.dataset.pack}`, { method: on ? 'PUT' : 'DELETE' });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        const data = await res.json();
        const pack = packGroups?.flatMap(g => g.packs).find(p => p.key === data.key);
        if (pack) {
            pack.enabled = data.enabled;
            pack.category_id = data.category_id || null;
            renderPacks();
            document.querySelector(`#packList [data-pack="${data.key}"]`)?.focus({ preventScroll: true });
        }
        showMessage(on
            ? (sk ? 'Zapnuté. Slová nájdeš v Dnes a v Listuj.' : 'On. Find the words in Today and Swipe.')
            : (sk ? 'Vypnuté. Čo už vieš, ostáva uložené.' : 'Off. What you already know stays saved.'));
        loadCategories();
    } catch (e) {
        console.warn('[WK] Prepnutie balíčka zlyhalo:', e);
        input.checked = !on;
        input.disabled = false;
        showMessage(sk ? 'Nepodarilo sa, skús to znova.' : 'That failed, please try again.', 'error');
    }
}
