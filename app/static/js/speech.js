/* Spoločné čítanie slovíčok (Web Speech API) — jediný zdroj pravdy pre kartičky,
   opakovanie aj demo. Predtým mala každá stránka vlastnú kópiu a rozchádzali sa:
   `repeat` mapoval jazyk na locale a vyberal konkrétny hlas, kartičky a demo
   posielali holé „sk"/„en" bez hlasu — prehliadač potom čítal slovenský text
   anglickým hlasom, alebo mlčal.

   Globál: `window.LexiSpeech`. */
(function (global) {
    'use strict';

    var synth = ('speechSynthesis' in global) ? global.speechSynthesis : null;

    /* Krátky kód z DB („en") → locale pre Web Speech („en-US"). Bez regiónu je
       priradenie hlasu na prehliadači a časť z nich ho nenájde vôbec. */
    var LOCALE_BY_CODE = {
        en: 'en-US', sk: 'sk-SK', de: 'de-DE', fr: 'fr-FR', es: 'es-ES', cs: 'cs-CZ',
        it: 'it-IT', pl: 'pl-PL', ru: 'ru-RU', hu: 'hu-HU', pt: 'pt-PT', nl: 'nl-NL',
        uk: 'uk-UA', ro: 'ro-RO', sv: 'sv-SE', da: 'da-DK', no: 'nb-NO', fi: 'fi-FI',
        tr: 'tr-TR', el: 'el-GR', hr: 'hr-HR', sr: 'sr-RS', bg: 'bg-BG', sl: 'sl-SI',
        zh: 'zh-CN',
    };

    function toLocale(code, fallback) {
        if (!code) return fallback;
        if (code.indexOf('-') !== -1) return code;
        return LOCALE_BY_CODE[code.toLowerCase()] || fallback;
    }

    /* Zoznam hlasov sa v Chrome plní asynchrónne — preto cache + onvoiceschanged. */
    var voices = [];
    function refreshVoices() {
        try { voices = synth ? synth.getVoices() : []; } catch (e) { voices = []; }
        return voices;
    }
    if (synth) {
        refreshVoices();
        synth.addEventListener
            ? synth.addEventListener('voiceschanged', refreshVoices)
            : (synth.onvoiceschanged = refreshVoices);
    }

    /* Zariadenie má pre jeden jazyk často viac hlasov a prvý v zozname býva ten
       najstarší, robotický. Poznáme ich len podľa mena: Edge „Online (Natural)",
       Apple „(Premium)" / „(Enhanced)", Chrome „Google …". */
    var GOOD_VOICE = [[/natural|premium|neural/i, 40], [/enhanced|siri/i, 30], [/^google/i, 20]];
    // Žartovné hlasy macOS a eSpeak: horšie než ktorýkoľvek bežný hlas jazyka.
    var BAD_VOICE = /espeak|^(albert|bad news|bahh|bells|boing|bubbles|cellos|eddy|flo|fred|good news|grandma|grandpa|jester|junior|kathy|organ|ralph|reed|rocko|sandy|shelley|superstar|trinoids|whisper|wobble|zarvox)\b/i;
    function voiceScore(voice, sameRegion) {
        var name = String(voice.name || '');
        var score = sameRegion ? 100 : 0;
        if (BAD_VOICE.test(name)) score -= 150;
        for (var i = 0; i < GOOD_VOICE.length; i++) {
            if (GOOD_VOICE[i][0].test(name)) { score += GOOD_VOICE[i][1]; break; }
        }
        // Hlas zo servera bez internetu mlčí a kartičky fungujú aj offline.
        if (voice.localService === false && global.navigator && global.navigator.onLine === false) score -= 1000;
        return score;
    }

    function pickVoice(lang) {
        if (!voices.length) refreshVoices();
        if (!voices.length) return null;
        var want = String(lang || '').toLowerCase().replace('_', '-');
        var base = want.split('-')[0];
        var norm = function (v) { return String(v.lang || '').toLowerCase().replace('_', '-'); };
        var best = null, bestScore = -Infinity;
        for (var i = 0; i < voices.length; i++) {
            var vl = norm(voices[i]);
            if (vl.split('-')[0] !== base) continue;
            var score = voiceScore(voices[i], vl === want);
            if (score > bestScore) { best = voices[i]; bestScore = score; }
        }
        return best;
    }

    function hasVoiceFor(lang) { return !!pickVoice(lang); }

    /* Dá sa na čítanie spoľahnúť? Bez hlasu pre daný jazyk by úloha „Čo počuješ?"
       mlčala. Prázdny zoznam hlasov znamená „ešte neviem", vtedy to skúsime. */
    function canSpeak(lang) {
        if (!synth) return false;
        return !!pickVoice(lang) || !voices.length;
    }

    /* Tempo reči si používateľ nastavuje v Opakovaní; kartičky ho odteraz rešpektujú
       (jedno nastavenie pre celú appku, žiadne druhé UI). */
    var RATE_KEY = 'wk_repeat_play_settings';
    var DEFAULT_RATE = 0.85;
    function getRate(fallback) {
        var def = typeof fallback === 'number' ? fallback : DEFAULT_RATE;
        try {
            var saved = JSON.parse(global.localStorage.getItem(RATE_KEY) || '{}');
            var rate = parseFloat(saved.rate);
            return (rate >= 0.5 && rate <= 2) ? rate : def;
        } catch (e) { return def; }
    }

    /* Chýbajúci systémový hlas je najčastejšia príčina „nečíta to" / „číta to divne".
       Bez upozornenia to vyzerá ako chyba appky, pritom sa hlas inštaluje v systéme.
       Hlásime raz za jazyk a reláciu — a len keď hlasy vôbec načítané sú (prázdny
       zoznam znamená „ešte neviem", nie „nie je hlas"). */
    var warned = {};
    function warnMissingVoice(lang) {
        if (!lang || warned[lang] || !voices.length) return;
        warned[lang] = true;
        var sk = (function () {
            try { return (global.localStorage.getItem('preferredLang') || 'en') === 'sk'; }
            catch (e) { return false; }
        })();
        var name = lang;
        try { name = new Intl.DisplayNames([sk ? 'sk' : 'en'], { type: 'language' }).of(lang.split('-')[0]) || lang; } catch (e) {}
        var text = sk
            ? 'Pre jazyk ' + name + ' nie je v zariadení nainštalovaný hlas — čítanie nemusí znieť správne.'
            : 'No voice for ' + name + ' is installed on this device — playback may sound wrong.';

        var box = global.document.createElement('div');
        box.setAttribute('role', 'status');
        box.style.cssText = [
            // Hore a bez klikania: dole by zakrylo tlačidlo Ďalej.
            'position:fixed', 'left:50%', 'top:4rem', 'transform:translateX(-50%)', 'pointer-events:none',
            'width:max-content',
            'z-index:2000', 'max-width:min(90vw,26rem)', 'padding:.75rem 1rem',
            'border-radius:14px', 'font-size:.85rem', 'line-height:1.45', 'font-weight:600',
            'text-align:center', 'box-shadow:0 8px 28px rgba(15,23,42,.25)',
            'background:var(--card,#fff)', 'color:var(--text-main,#0f172a)',
            'border:1px solid var(--border,#e2e8f0)',
        ].join(';');
        box.textContent = '🔇 ' + text;
        global.document.body.appendChild(box);
        setTimeout(function () { box.remove(); }, 6000);
    }

    /* Za čínskymi znakmi je v zátvorke pinyin („出发 (chūfā)"); nahlas by sa
       slovo prečítalo dvakrát, druhý raz po písmenách. */
    function withoutReading(text, lang) {
        return /^zh\b/i.test(lang || '') ? String(text).replace(/\s*\([^)]*\)/g, '') : text;
    }

    /* Slovo na veľkej kartičke: pinyin ide menším písmom pod znaky. Text prvku
       ostáva celý, číta sa z neho aj nahlas. */
    function showWord(el, text, lang) {
        el.lang = lang || '';
        el.textContent = text || '';
        var parts = /^zh\b/i.test(lang || '') && /^([^(]+)(\s\([^)]*\))$/.exec(text || '');
        if (!parts) return;
        var reading = global.document.createElement('small');
        reading.className = 'word-reading';
        reading.textContent = parts[2];
        el.replaceChildren(parts[1], reading);
    }

    function buildUtterance(text, lang, rate) {
        text = withoutReading(text, lang);
        var u = new global.SpeechSynthesisUtterance(text);
        if (lang) u.lang = lang;
        u.rate = typeof rate === 'number' ? rate : getRate();
        var voice = pickVoice(lang);
        if (voice) u.voice = voice;
        else warnMissingVoice(lang);
        return u;
    }

    /* Jednorazové prečítanie (ťuknutie na 🔊). Predošlú reč ruší, ale `cancel()`
       a `speak()` v tom istom ticku Chrome občas zhltne — preto odklad. */
    function speak(text, lang, options) {
        if (!synth || !text) return;
        var opts = options || {};
        var u = buildUtterance(text, lang, opts.rate);
        var start = function () { try { synth.speak(u); } catch (e) {} };
        if (synth.speaking || synth.pending) {
            try { synth.cancel(); } catch (e) {}
            setTimeout(start, 60);
        } else {
            start();
        }
        return u;
    }

    /* Vráti promise, ktorý dobehne až koncom reči — sekvenciu tak riadi skutočná
       dĺžka slova, nie pevný časovač. Nikdy neruší prebiehajúcu reč (volajúci
       si poradie serializuje sám). `onBoundary` (voliteľné) dostane udalosť
       začiatku slova — nie každý hlas ju posiela (vzdialené hlasy Chrome nie). */
    function speakAsync(text, lang, rate, onBoundary) {
        return new Promise(function (resolve) {
            if (!synth || !text) { resolve(); return; }
            var done = false;
            var guard;
            var finish = function () { if (done) return; done = true; clearTimeout(guard); resolve(); };
            var u = buildUtterance(text, lang, rate);
            u.onend = finish;
            u.onerror = finish;
            if (typeof onBoundary === 'function') u.onboundary = onBoundary;
            // Poistka: Chrome občas onend nezavolá a utterance sa stratí vo fronte.
            var estMs = (String(text).length / 12) * 1000 / (u.rate || 1);
            guard = setTimeout(finish, Math.max(2500, estMs + 4000));
            try { synth.speak(u); } catch (e) { finish(); }
        });
    }

    /* Dlhší text na kúsky po celých vetách. Hlasy zo servera v Chrome po asi
       15 sekundách stíchnu; krátky text ostáva vcelku, aby medzi vetami nevznikali
       medzery. Skratka („Mr.") vetu nekončí. */
    var CHUNK_CHARS = 120;
    var ABBREVIATION = /(^|\s)(mr|mrs|ms|dr|st|prof|hr|fr|sr|sra|sig|vs|etc|napr|tzv)\.$/i;
    function chunks(text) {
        var parts = [], current = '';
        (String(text || '').match(/\S+\s*/g) || []).forEach(function (word) {
            current += word;
            var trimmed = current.trim();
            if (/[.!?…]["'”“»)]*$/.test(trimmed) && !ABBREVIATION.test(trimmed)) {
                parts.push(trimmed);
                current = '';
            }
        });
        if (current.trim()) parts.push(current.trim());
        return parts.reduce(function (out, sentence) {
            var last = out.length - 1;
            if (last >= 0 && out[last].length + sentence.length < CHUNK_CHARS) out[last] += ' ' + sentence;
            else out.push(sentence);
            return out;
        }, []);
    }

    function cancel() { try { if (synth) synth.cancel(); } catch (e) {} }

    global.LexiSpeech = {
        available: !!synth,
        LOCALE_BY_CODE: LOCALE_BY_CODE,
        toLocale: toLocale,
        refreshVoices: refreshVoices,
        pickVoice: pickVoice,
        hasVoiceFor: hasVoiceFor,
        canSpeak: canSpeak,
        showWord: showWord,
        getRate: getRate,
        speak: speak,
        speakAsync: speakAsync,
        chunks: chunks,
        cancel: cancel,
    };
})(window);
