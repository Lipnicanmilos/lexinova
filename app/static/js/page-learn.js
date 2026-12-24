/* Jedno učenie: server pošle dávku úloh, stránka ich prejde a odpovede zapíše
   cez ten istý `/test/submit` ako test — priehradky, séria aj graf sa tak rátajú
   na jednom mieste. Spoločné veci sú v app-core.js. */
const _q = new URLSearchParams(location.search);
const CATEGORY = parseInt(_q.get('category') || '', 10) || null;
const EXTRA = _q.get('extra') === '1';
/* Späť vedie tam, odkiaľ učenie začalo. */
const BACK_URL = CATEGORY ? `/category/${CATEGORY}/words` : '/dashboard';

const T = {
    sk: {
        askChoice: 'Čo to znamená?', askCloze: 'Doplň do vety', clozeWord: 'Hľadané slovo', askListen: 'Čo počuješ?', askRecall: 'Ako sa to povie?',
        score: (right, total) => `${right} z ${total} správne`,
        praise: ['Správne!', 'Výborne!', 'Presne tak!', 'Super!'], notYet: 'Nevadí, príde znova.',
        doneGreat: 'Výborne!', doneGood: 'Dobrá práca', doneOk: 'Hotovo',
        newWord: 'Nové slovo', again: 'Ešte raz',
        newWords: n => n === 1 ? '1 nové slovo' : n < 5 ? `${n} nové slová` : `${n} nových slov`,
        practised: n => `Precvičené slová: ${n}`,
        newExplain: 'Zajtra prídu znova. Čo budeš vedieť aj vtedy, zaráta sa medzi slová, ktoré vieš.',
        tomorrowTitle: 'Zopakuješ zajtra', allRight: 'Všetko správne. Tieto slová sa vrátia až o pár dní.',
        backSet: 'Späť na sadu', backToday: 'Späť na Dnes',
        emptyTitle: 'Na dnes hotovo', emptyText: 'Ďalšie slová prídu zajtra.',
        emptySetTitle: 'Zatiaľ tu nie je čo sa učiť', emptySetText: 'Pridaj do sady prvé slová.',
        leaveTitle: 'Ukončiť učenie?', leaveWarn: 'Doterajšie odpovede sa uložia. Zvyšné slová prídu nabudúce.',
        leaveStay: 'Zostať', leaveConfirm: 'Ukončiť',
        errorTitle: 'Slová sa nenačítali', errorText: 'Učenie potrebuje pripojenie. Skús to o chvíľu znova.',
    },
    en: {
        askChoice: 'What does it mean?', askCloze: 'Fill in the sentence', clozeWord: 'Missing word', askListen: 'What do you hear?', askRecall: 'How do you say it?',
        score: (right, total) => `${right} of ${total} correct`,
        praise: ['Correct!', 'Great!', 'Exactly!', 'Nice!'], notYet: 'No worries, it will come back.',
        doneGreat: 'Great job!', doneGood: 'Well done', doneOk: 'Done',
        newWord: 'New word', again: 'Once more',
        newWords: n => n === 1 ? '1 new word' : `${n} new words`,
        practised: n => `Words practised: ${n}`,
        newExplain: 'They come back tomorrow. The ones you still know then count as words you know.',
        tomorrowTitle: 'Coming back tomorrow', allRight: 'All correct. These words come back in a few days.',
        backSet: 'Back to the set', backToday: 'Back to Today',
        emptyTitle: 'Done for today', emptyText: 'More words will come tomorrow.',
        emptySetTitle: 'Nothing to learn here yet', emptySetText: 'Add the first words to this set.',
        leaveTitle: 'End the session?', leaveWarn: 'Your answers so far will be saved. The remaining words will come next time.',
        leaveStay: 'Stay', leaveConfirm: 'End',
        errorTitle: 'The words did not load', errorText: 'Learning needs a connection. Please try again shortly.',
    },
};
function t(key) { return T[currentLang === 'en' ? 'en' : 'sk'][key]; }

let items = [];
let idx = 0;
let answers = [];        // { word_id, is_correct }, každé slovo raz
const awaiting = new Set();  // nové slová z kartičky, na ktoré ešte neprišla otázka
let pendingFrom = 0;     // prvá ešte neodoslaná odpoveď (poistka proti dvojitému zápisu)
let rightCount = 0;
let wrongItems = [];
let answered = false;    // na aktuálnu otázku už padla odpoveď
let revealed = false;    // kartička je otočená
let muted = false;       // „Teraz nemôžem počúvať": platí do konca tohto učenia
let guardArmed = false;  // v histórii je strážna položka kvôli tlačidlu späť

const $ = id => document.getElementById(id);

function showView(id) {
    ['loadingView', 'cardView', 'questionView', 'doneView', 'emptyView'].forEach(view => { $(view).hidden = view !== id; });
    $('learnTop').hidden = id === 'doneView' || id === 'emptyView';
}

function itemLocale(item) { return LexiSpeech.toLocale(item.language_from, 'en-US'); }
function speak(text, item) { if (LexiSpeech.available) LexiSpeech.speak(text, itemLocale(item)); }

/* ── NAČÍTANIE ── */
async function loadSession() {
    const params = new URLSearchParams();
    if (CATEGORY) params.set('category_id', CATEGORY);
    if (EXTRA) params.set('extra', 'true');
    try {
        const res = await fetch(`/api/v1/learn/session?${params}`, { credentials: 'same-origin' });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        items = await res.json();
    } catch (e) {
        console.warn('[WK] Učenie sa nenačítalo:', e);
        showEmpty(t('errorTitle'), t('errorText'));
        return;
    }
    if (!items.length) {
        showEmpty(CATEGORY ? t('emptySetTitle') : t('emptyTitle'), CATEGORY ? t('emptySetText') : t('emptyText'));
        return;
    }
    armHistoryGuard();
    showItem();
}

function showEmpty(title, text) {
    $('emptyTitle').textContent = title;
    $('emptyText').textContent = text;
    $('emptyBack').textContent = CATEGORY ? t('backSet') : t('backToday');
    $('emptyBack').href = BACK_URL;
    showView('emptyView');
}

function updateProgress() {
    $('learnFill').style.width = `${Math.round(idx / items.length * 100)}%`;
    $('learnCount').textContent = `${idx + 1} / ${items.length}`;
}

function showItem() {
    answered = false;
    revealed = false;
    updateProgress();
    if (items[idx].exercise === 'card') showCard(items[idx]);
    else showQuestion(items[idx]);
}

/* Chyba sa ešte raz vráti na konci, s možnosťami v inom poradí. Do výsledku sa
   ráta prvá odpoveď, druhá je už len na zapamätanie. */
function retryOf(item) {
    return { ...item, retry: true, options: [...(item.options || [])].sort(() => Math.random() - .5) };
}

/* Otázka na nové slovo, ktoré je práve na kartičke; -1, keď v sade nemá z čoho byť. */
function questionIndex(item) {
    return item.is_new ? items.findIndex((other, i) => i > idx && other.id === item.id) : -1;
}

/* ── KARTIČKA ── */
function showCard(item) {
    $('cardTag').textContent = t(item.retry ? 'again' : 'newWord');
    $('cardTag').hidden = !item.retry && !item.is_new;
    LexiSpeech.showWord($('cardWord'), item.original_word, item.language_from);
    $('cardWord').classList.toggle('long', longestWordLength(item.original_word) >= 14);
    $('cardTranslation').textContent = item.translation;
    $('cardExample').textContent = item.example_sentence || '';
    $('cardExample').lang = item.language_from;
    $('cardExampleTr').textContent = item.example_translation || '';
    $('cardBack').hidden = true;
    $('cardHint').hidden = false;
    $('cardAnswers').hidden = true;
    $('cardNewAnswers').hidden = true;
    $('cardSpeak').hidden = !LexiSpeech.available;
    $('flashcard').classList.remove('flipped');
    // Kartička sa sama nečíta: zvuk pustí až tlačidlo s reproduktorom.
    showView('cardView');
}

function revealCard() {
    if (revealed || items[idx]?.exercise !== 'card') return;
    revealed = true;
    $('cardBack').hidden = false;
    $('cardHint').hidden = true;
    // Nové slovo sa nehodnotí na kartičke, opýta sa naň otázka o chvíľu.
    const asksLater = questionIndex(items[idx]) >= 0;
    $('cardAnswers').hidden = asksLater;
    $('cardNewAnswers').hidden = !asksLater;
    $('flashcard').classList.add('flipped');
}

/* ── OTÁZKA ──
   Počúvanie bez hlasu pre jazyk slova nejde, a nejde ani tomu, kto si teraz
   zvuk pustiť nemôže; namiesto neho sa ukáže preklad a hľadá sa to isté slovo
   medzi tými istými možnosťami. */
function showQuestion(item) {
    const listen = item.exercise === 'listen' && !muted && LexiSpeech.canSpeak(itemLocale(item));
    const recall = item.exercise === 'listen' && !listen;
    const cloze = item.exercise === 'cloze';

    $('questionTag').hidden = !item.retry;
    $('questionAsk').textContent = t(cloze ? 'askCloze' : listen ? 'askListen' : recall ? 'askRecall' : 'askChoice');
    $('questionPlay').hidden = !listen;
    $('btnCantListen').hidden = !listen;
    $('questionPrompt').hidden = listen;
    $('questionFeedback').hidden = true;
    $('btnNext').hidden = true;

    const main = $('promptMain');
    // Jazyk textu rozhoduje, akým písmom sa nakreslia znaky (čínske, nie japonské).
    main.lang = item.language_from;
    $('questionOptions').lang = item.exercise === 'choice' ? item.language_to : item.language_from;
    if (cloze) {
        const gap = document.createElement('span');
        gap.className = 'learn-gap';
        gap.id = 'clozeGap';
        main.replaceChildren(document.createTextNode(item.sentence_before || ''), gap,
                             document.createTextNode(item.sentence_after || ''));
    } else {
        LexiSpeech.showWord(main, recall ? item.translation : item.original_word,
                            recall ? item.language_to : item.language_from);
    }
    // Bez prekladu vety by do nej často pasovalo viac možností, preto aspoň
    // význam hľadaného slova (balíčky preklad viet nemajú).
    $('promptSub').textContent = !cloze ? '' :
        item.sentence_translation || `${t('clozeWord')}: ${item.translation}`;

    $('questionOptions').replaceChildren(...item.options.map((option, i) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'learn-option';
        btn.textContent = option;
        btn.addEventListener('click', () => chooseOption(i));
        return btn;
    }));
    showView('questionView');
    if (listen) speak(item.original_word, item);
}

/* Bez zvuku sa úloha nepreskočí ani neráta ako chyba, len sa opýta inak.
   Ďalšie počúvania v tomto učení sa už zmenia samy. */
function cantListen() {
    if (answered || !items[idx]) return;
    muted = true;
    LexiSpeech.cancel();
    showQuestion(items[idx]);
}

function chooseOption(i) {
    const item = items[idx];
    if (answered || !item || i < 0 || i >= item.options.length) return;
    answered = true;
    $('btnCantListen').hidden = true;
    const correct = item.options[i] === item.answer;

    document.querySelectorAll('#questionOptions .learn-option').forEach((btn, n) => {
        btn.disabled = true;
        if (item.options[n] === item.answer) btn.classList.add('right');
        else if (n === i) btn.classList.add('wrong');
    });
    if (item.exercise === 'cloze') {
        const gap = $('clozeGap');
        gap.textContent = item.sentence_hidden;
        gap.classList.add('filled');
        if (!muted) speak(item.sentence_before + item.sentence_hidden + item.sentence_after, item);
    }
    // Po odpovedi vždy obe strany slova: to je chvíľa, keď si ho človek zapamätá.
    // Pred nimi krátka pochvala, aby správna odpoveď nebola len zmena farby.
    const feedback = $('questionFeedback');
    const verdict = document.createElement('strong');
    verdict.className = correct ? 'learn-verdict ok' : 'learn-verdict';
    const praise = t('praise');
    verdict.textContent = correct ? praise[rightCount % praise.length] : t('notYet');
    feedback.replaceChildren(verdict, document.createTextNode(`${item.original_word} — ${item.translation}`));
    feedback.hidden = false;
    if (correct) document.querySelector('#questionOptions .learn-option.right')?.classList.add('pop');
    buzz(correct);
    recordAnswer(item, correct);
    $('btnNext').hidden = false;
    $('btnNext').focus();
}

/* Krátke cvaknutie pri správnej, dvojité pri zlej. iPhone vibrácie z webu
   nepodporuje, tam sa nestane nič. */
function buzz(correct) {
    // Bez ťuknutia (napr. odpoveď klávesnicou hneď po načítaní) Chrome vibráciu
    // zablokuje a vypíše chybu do konzoly.
    if (!navigator.vibrate || navigator.userActivation?.hasBeenActive === false) return;
    try { navigator.vibrate(correct ? 15 : [25, 60, 25]); } catch (e) { /* nič */ }
}

/* ── ODPOVEDE ── */
/* `selfRated`: človek sám povedal „Viem". Na otázke to o slove ešte nerozhodne,
   tam sa ako „Viem" zaráta až správna odpoveď v ďalší deň. */
function recordAnswer(item, correct, selfRated = false) {
    if (item.retry) return;
    awaiting.delete(item.id);
    answers.push({ word_id: item.id, is_correct: correct, self_rated: selfRated });
    if (correct) rightCount++;
    else {
        wrongItems.push(item);
        items.push(retryOf(item));
    }
}

function nextItem() {
    idx++;
    if (idx >= items.length) finish();
    else showItem();
}

function answerCard(correct) {
    if (!revealed || answered) return;
    answered = true;
    recordAnswer(items[idx], correct, true);
    window.throwCard?.(correct);
    nextItem();
}

/* Nové slovo: „Už viem" otázku naň vyhodí, „Ďalej" ju nechá prísť o chvíľu. */
function answerNewCard(known) {
    const item = items[idx];
    const question = item ? questionIndex(item) : -1;
    if (!revealed || answered || question < 0) return;
    answered = true;
    if (known) {
        items.splice(question, 1);
        recordAnswer(item, true, true);
    } else awaiting.add(item.id);
    window.throwCard?.(true);
    nextItem();
}

/* Čo ešte server nemá. Nové slovo, na ktoré otázka už nestihla prísť, sa zapíše
   ako Neviem, takže príde zajtra. */
function takeUnsent() {
    const unsent = answers.slice(pendingFrom)
        .concat([...awaiting].map(id => ({ word_id: id, is_correct: false })));
    pendingFrom = answers.length;
    awaiting.clear();
    return unsent;
}

async function submitResults() {
    const payload = takeUnsent();
    if (!payload.length) return;
    try {
        if (!navigator.onLine) throw new Error('offline');
        const res = await fetch('/api/v1/words/test/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload),
            keepalive: true,
        });
        if (!res.ok) throw new Error('HTTP ' + res.status);
    } catch (e) {
        // Offline / výpadok → do fronty; odošle sa automaticky po pripojení.
        console.warn('[WK] Odpovede idú do fronty:', e);
        if (window.WKOfflineCache) WKOfflineCache.queueTestResults(payload);
    }
}

function finish() {
    $('learnFill').style.width = '100%';
    const total = answers.length;
    const ratio = total ? rightCount / total : 0;
    const fresh = items.filter(item => item.is_new && item.exercise === 'card' && !item.retry);
    const onlyNew = fresh.length === total;
    // Prvé učenie končilo na „0 %". Pri samých nových slovách (a keď nevyšlo nič)
    // kruh ukáže, koľko slov má človek za sebou, nie koľko percent.
    const asCount = onlyNew || !rightCount;
    const percent = Math.round(ratio * 100);
    $('doneTitle').textContent = ratio >= .8 ? t('doneGreat') : ratio >= .5 || onlyNew ? t('doneGood') : t('doneOk');
    $('doneRing').style.setProperty('--p', asCount ? 100 : percent);
    $('doneRingValue').textContent = asCount ? total : `${percent} %`;
    $('doneScore').textContent = onlyNew ? t('newWords')(total)
        : [asCount ? t('practised')(total) : t('score')(rightCount, total),
           fresh.length ? t('newWords')(fresh.length) : ''].filter(Boolean).join(' · ');
    if (onlyNew) $('doneExplain').textContent = t('newExplain');
    // Zajtra príde všetko nové, aj to, čo vyšlo, a k tomu chyby z opakovania.
    const tomorrow = [...fresh, ...wrongItems.filter(item => !item.is_new)];
    $('doneWrongTitle').textContent = tomorrow.length ? t('tomorrowTitle') : t('allRight');
    $('doneWrongTitle').classList.toggle('all-right', !tomorrow.length);
    $('doneWrong').replaceChildren(...tomorrow.map(item => {
        const li = document.createElement('li');
        const word = document.createElement('b');
        word.textContent = item.original_word;
        li.append(word, document.createTextNode(` — ${item.translation}`));
        return li;
    }));
    $('doneWrong').hidden = !tomorrow.length;
    $('doneBack').textContent = CATEGORY ? t('backSet') : t('backToday');
    $('doneBack').href = BACK_URL;
    showView('doneView');
    submitResults();
}

/* Odchod krížikom alebo tlačidlom späť: uprostred učenia sa opýta rovnako ako
   kartičky, čo je zodpovedané, ostáva. */
function isLearning() { return items.length > 0 && idx < items.length; }

async function leave(e) {
    if (e) e.preventDefault();
    if (isLeaveModalOpen()) return;
    if (isLearning() && !(await confirmLeave(T[currentLang === 'en' ? 'en' : 'sk']))) return;
    window.LoadBar?.start();
    await Promise.race([submitResults(), new Promise(resolve => setTimeout(resolve, 3000))]);
    window.location.href = BACK_URL;
}

/* Tlačidlo späť (aj na telefóne) vyberie z histórie strážnu položku namiesto
   stránky. Rovnaký postup ako v page-flashcard_test.js. */
function armHistoryGuard() {
    if (guardArmed) return;
    history.pushState({ lexiLearnGuard: true }, '');
    guardArmed = true;
}

window.addEventListener('popstate', () => {
    const wasArmed = guardArmed;
    guardArmed = false;
    if (isLearning()) {
        armHistoryGuard();
        leave(null);
    } else if (wasArmed) history.back();
});

/* Zavretá karta, prepnutie appky na telefóne: doteraz nezapísané
   odpovede pošle beacon, ten prežije zánik stránky. */
window.addEventListener('pagehide', () => {
    const payload = takeUnsent();
    if (!payload.length) return;
    try {
        navigator.sendBeacon('/api/v1/words/test/submit',
            new Blob([JSON.stringify(payload)], { type: 'application/json' }));
    } catch (err) { /* stránka končí — viac sa spraviť nedá */ }
});

/* ── OVLÁDANIE ── */
$('closeBtn').href = BACK_URL;
$('closeBtn').addEventListener('click', leave);
$('flashcard').addEventListener('click', revealCard);
$('cardSpeak').addEventListener('click', e => {
    e.stopPropagation();
    speak(items[idx].original_word, items[idx]);
});
$('btnKnow').addEventListener('click', () => answerCard(true));
$('btnDont').addEventListener('click', () => answerCard(false));
$('btnAlready').addEventListener('click', () => answerNewCard(true));
$('btnGotIt').addEventListener('click', () => answerNewCard(false));
$('btnNext').addEventListener('click', nextItem);
$('questionPlay').addEventListener('click', () => speak(items[idx].original_word, items[idx]));
$('btnCantListen').addEventListener('click', cantListen);

document.addEventListener('keydown', e => {
    const item = items[idx];
    if (!item || isLeaveModalOpen() || e.ctrlKey || e.metaKey || e.altKey) return;
    if (item.exercise === 'card') {
        const asksLater = questionIndex(item) >= 0;
        if (e.key === ' ' || e.key === 'Enter') {
            if (e.target.closest?.('.learn-answers')) return;  // zaostrené tlačidlo rieši prehliadač
            e.preventDefault();
            if (!revealed) revealCard();
            else if (asksLater) answerNewCard(false);
        }
        // 1 je ľavé tlačidlo, 2 pravé.
        else if (e.key === '1') asksLater ? answerNewCard(true) : answerCard(false);
        else if (e.key === '2') asksLater ? answerNewCard(false) : answerCard(true);
        return;
    }
    if (/^[1-9]$/.test(e.key)) chooseOption(Number(e.key) - 1);
    // Enter na zaostrenom „Ďalej" rieši prehliadač, inak by preskočil dve úlohy.
    else if (e.key === 'Enter' && answered && e.target.id !== 'btnNext') nextItem();
});

setLang(currentLang);
loadSession();
