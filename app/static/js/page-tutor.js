/* Lexi (/tutor): rozhovor a pamäť. Pokyny („sprav mi sadu") rieši lexi-assistant.js.

   Bez PLUS beží rozhovor nad vlastnou sadou v jednoduchom režime (`state.lite`):
   ide cez /categories/{id}/chat, bez pamäte a hlasového vstupu, a server si nič
   nepamätá — históriu drží stránka, kým ju používateľ nezavrie.

   Hlas dnu: prehliadač nahráva (MediaRecorder) a sám pozná, kedy hovoríš —
   hlasitosť z mikrofónu porovnáva s hlukom v miestnosti. Po vete a krátkom
   tichu pošle nahrávku na /transcribe; Whisper vráti text aj jazyk, takže sa dá
   hovoriť po anglicky aj po slovensky bez prepínania. Funguje aj vo Firefoxe.
   „Plynulý rozhovor" nechá mikrofón zapnutý: po odpovedi Lexi sa znova počúva
   a keď začneš hovoriť počas jej reči, Lexi stíchne (skočenie do reči).

   Hlas von: LexiVoice (ľudský hlas zo servera, ak je zapnutý), inak LexiSpeech
   (syntéza reči prehliadača). Odpoveď číta hlas jazyka,
   ktorý sa učíš; pomoc po slovensky („ⓘ …") slovenský hlas, ak ho zariadenie má.

   Avatar má štyri stavy (data-state): idle, listening, thinking, speaking
   a náladu (data-mood): neutral, happy (pochvala), correcting (oprava chyby).
   Vzhľad je v CSS; JS len prepína atribúty, žmurká v náhodných intervaloch
   a hýbe perami podľa slov, ktoré hlas práve číta (udalosť `onboundary`).
   Presný lip-sync podľa hlások by potreboval zvuk, a ten hlas prehliadača
   nedáva — tvar úst sa preto odhaduje zo samohlások slova.

   Rozhovor drží server; po načítaní stránky sa rozbehnutá relácia obnoví
   z /api/v1/tutor/state. Zavretie stránky reláciu neukončí — zhrnie sa pri
   ďalšom štarte, takže sa nič nestratí. */
(function () {
    'use strict';

    var API = '/api/v1/tutor';
    var lang = (function () { try { return localStorage.getItem('preferredLang') || 'sk'; } catch (e) { return 'sk'; } })();

    /* 1 slovíčko, 2–4 slovíčka, 5+ slovíčok */
    function skPlural(n, one, few, many) { return n === 1 ? one : (n >= 2 && n <= 4 ? few : many); }

    var T = {
        sk: {
            loading: 'Načítavam…', ready: 'Som pripravená. Začneme?', listening: 'Počúvam…',
            thinking: 'Premýšľam…', speaking: 'Hovorím…', yourTurn: 'Tvoj rad.',
            unavailable: 'Lexi teraz nie je dostupná.', ended: 'Rozhovor je uložený v pamäti.',
            saving: 'Ukladám rozhovor do pamäte…', netError: 'Chyba spojenia. Skús to znova.',
            correction: 'Oprava', you: 'Ty', sessions: function (n) { return n + ' ' + skPlural(n, 'rozhovor', 'rozhovory', 'rozhovorov') + ' v pamäti'; },
            left: function (s, d) { return 'Zostáva ' + s + ' správ v rozhovore · ' + d + ' dnes'; },
            nothingYet: 'Zatiaľ nič — porozprávajte sa.', confirmForget: 'Naozaj má Lexi zabudnúť všetko, čo si o tebe pamätá? Nedá sa to vrátiť.',
            forgotten: 'Lexi zabudla všetko.', wordsAdded: function (n) { return n ? ' Do sady „AI tútor“ ' + (n === 1 ? 'pribudlo' : n < 5 ? 'pribudli' : 'pribudlo') + ' ' + n + ' ' + skPlural(n, 'slovíčko', 'slovíčka', 'slovíčok') + '.' : ''; },
            noMic: 'Hlasový vstup tento prehliadač nevie — píš, prosím. Funguje v aktuálnom Chrome, Edge, Firefoxe aj Safari.',
            micDenied: 'Prístup k mikrofónu je zakázaný. Povoľ ho v nastaveniach prehliadača (ikona zámku vedľa adresy) a skús znova.',
            newSession: 'Nový rozhovor', level: 'Úroveň',
            speakNow: 'Počúvam — hovor po anglicky alebo po slovensky.', transcribing: 'Prepisujem…',
            notHeard: 'Nepočula som ťa. Skús to znova, trochu bližšie k mikrofónu.',
            continuousOn: 'Mikrofón ostáva zapnutý. Keď začneš hovoriť, Lexi stíchne. Najlepšie to ide so slúchadlami.',
            setFocus: function (name) { return 'Rozhovor nad sadou „' + name + '“ — Lexi do neho zapojí jej slovíčka.'; },
            help: 'Po slovensky',
            noNativeVoice: 'Tento prehliadač nemá slovenský hlas, slovenské vety preto len uvidíš. Skús Edge alebo Chrome.',
            leftLite: function (n) { return 'Zostáva ' + n + ' ' + skPlural(n, 'správa', 'správy', 'správ'); },
            overLite: 'Rozhovor je na konci. Začni nový.', newLite: 'Nový rozhovor',
        },
        en: {
            loading: 'Loading…', ready: "I'm ready. Shall we start?", listening: 'Listening…',
            thinking: 'Thinking…', speaking: 'Speaking…', yourTurn: 'Your turn.',
            unavailable: 'Lexi is not available right now.', ended: 'The conversation is saved to memory.',
            saving: 'Saving the conversation to memory…', netError: 'Connection error. Please try again.',
            correction: 'Correction', you: 'You', sessions: function (n) { return n === 1 ? '1 conversation in memory' : n + ' conversations in memory'; },
            left: function (s, d) { return s + ' messages left in this conversation · ' + d + ' today'; },
            nothingYet: 'Nothing yet — have a chat.', confirmForget: 'Really make Lexi forget everything about you? This cannot be undone.',
            forgotten: 'Lexi forgot everything.', wordsAdded: function (n) { return n ? ' ' + n + (n === 1 ? ' new word was' : ' new words were') + ' added to your “AI tútor” set.' : ''; },
            noMic: 'This browser cannot record your voice — please type. Works in current Chrome, Edge, Firefox and Safari.',
            micDenied: 'Microphone access is blocked. Allow it in your browser settings (lock icon next to the address) and try again.',
            newSession: 'New conversation', level: 'Level',
            speakNow: 'Listening — speak English or Slovak.', transcribing: 'Transcribing…',
            notHeard: "I didn't hear you. Try again, a bit closer to the microphone.",
            continuousOn: 'The microphone stays on. When you start talking, Lexi stops. Works best with headphones.',
            setFocus: function (name) { return 'Conversation over your set “' + name + '” — Lexi will weave in its words.'; },
            help: 'In Slovak',
            noNativeVoice: 'This browser has no Slovak voice, so Slovak sentences are only shown. Try Edge or Chrome.',
            leftLite: function (n) { return n === 1 ? '1 message left' : n + ' messages left'; },
            overLite: 'This conversation is over. Start a new one.', newLite: 'New conversation',
        },
    };
    function t(key) { return (T[lang] || T.sk)[key]; }

    var $ = function (id) { return document.getElementById(id); };
    var avatar = $('tutorAvatar');
    var statusEl = $('tutorStatus');

    var state = {
        sessionId: null,
        languageFrom: 'en',
        languageTo: 'sk',
        level: 'A2',
        busy: false,
        messagesLeft: 0,
        messagesLeftToday: 0,
        // Sada, zo stránky ktorej používateľ prišiel (?set=), a slovíčka relácie nad ňou.
        setId: null,
        focus: null,
        // Zvyšuje sa pri každom začatí aj prerušení reči — dobehnutá stará reč
        // tak nezmení stav avatara ani nezapne mikrofón.
        speechTurn: 0,
        replying: Promise.resolve(),  // odpoveď, ktorá ešte prichádza
        voiceErrors: 0,  // chyby prepisu a odpovede za sebou
        // Jednoduchý rozhovor bez PLUS: lístok od servera a história správ.
        lite: false,
        liteToken: null,
        liteMessages: [],
    };
    var urlSet = parseInt(new URLSearchParams(window.location.search).get('set'), 10) || null;

    /* ── stav avatara ── */
    function setAvatar(mode, text) {
        avatar.setAttribute('data-state', mode);
        if (text) statusEl.textContent = text;
    }

    var reduceMotion = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);

    /* Nálada po odpovedi: oprava → sústredený výraz, pochvala → úsmev. `ms` = po
       koľkých milisekundách sa vráti na neutral (0 = ostane). */
    var PRAISE = /\b(výborne|skvel|presne|paráda|bravó|great|well done|good job|nice|excellent|perfect|awesome|wonderful|fantastic|exactly|super|toll|prima|genau|sehr gut|très bien|parfait|bravo|génial|muy bien|perfecto|excelente|genial|ottimo|perfetto|esatto)(?![a-z])/i;
    var moodTimer = null;
    function setMood(mood, ms) {
        clearTimeout(moodTimer);
        avatar.setAttribute('data-mood', mood);
        if (ms) moodTimer = setTimeout(function () { avatar.setAttribute('data-mood', 'neutral'); }, ms);
    }
    function moodFor(text, correction) {
        if (correction) return 'correcting';
        return PRAISE.test(text || '') ? 'happy' : 'neutral';
    }

    /* Žmurkanie v náhodných intervaloch, občas dvakrát — pravidelné pôsobí strojovo. */
    function blinkOnce() {
        avatar.classList.add('blink');
        setTimeout(function () { avatar.classList.remove('blink'); }, 120);
    }
    function scheduleBlink() {
        setTimeout(function () {
            if (!document.hidden) {
                blinkOnce();
                if (Math.random() < 0.2) setTimeout(blinkOnce, 260);
            }
            scheduleBlink();
        }, 2500 + Math.random() * 3500);
    }

    /* Pery: na začiatku každého slova sa rozvrhnú tvary úst podľa jeho
       samohlások (jedna skupina samohlások ≈ jedna slabika). Dĺžka slabiky sa
       priebežne dolaďuje podľa skutočného odstupu medzi slovami. */
    var lip = { timers: [], msPerSyllable: 210, lastAt: 0, lastSyllables: 0 };
    var VOWELS = /[aáàâäåeéèêëěiíìîïyýoóòôöőuúùûüůű]+/g;

    function mouthShapes(word) {
        return (word.toLowerCase().match(VOWELS) || ['e']).map(function (group) {
            var c = group.charAt(0);
            if ('aáàâäå'.indexOf(c) >= 0) return 'a';
            if ('oóòôöő'.indexOf(c) >= 0) return 'o';
            if ('uúùûüůű'.indexOf(c) >= 0) return 'u';
            return 'e';
        });
    }
    function clearLip() {
        lip.timers.forEach(clearTimeout);
        lip.timers = [];
    }
    function resetLip() {
        clearLip();
        lip.lastAt = 0;
        avatar.removeAttribute('data-lipsync');
        avatar.setAttribute('data-mouth', 'rest');
    }
    function onWord(event, text) {
        if (event.name && event.name !== 'word') return;
        var match = text.slice(event.charIndex || 0).match(/^[^\s.,!?;:"“”„()…–-]+/);
        if (!match) return;
        var shapes = mouthShapes(match[0]);
        var now = Date.now();
        if (lip.lastAt && lip.lastSyllables) {
            var perSyllable = (now - lip.lastAt) / lip.lastSyllables;
            // Odstup cez čiarku či bodku je pauza, nie rýchlosť reči — ten ignorujeme.
            if (perSyllable >= 100 && perSyllable <= 400) lip.msPerSyllable = lip.msPerSyllable * 0.6 + perSyllable * 0.4;
        }
        lip.lastAt = now;
        lip.lastSyllables = shapes.length;
        avatar.setAttribute('data-lipsync', '');
        clearLip();
        var step = lip.msPerSyllable;
        shapes.forEach(function (shape, i) {
            lip.timers.push(setTimeout(function () { avatar.setAttribute('data-mouth', shape); }, i * step));
        });
        lip.timers.push(setTimeout(function () { avatar.setAttribute('data-mouth', 'rest'); }, (shapes.length - 0.35) * step));
    }

    /* ── API ── */
    function api(path, options) {
        var opts = options || {};
        opts.headers = Object.assign({ 'Content-Type': 'application/json' }, opts.headers || {});
        opts.credentials = 'same-origin';
        return fetch(API + path, opts).then(function (res) {
            if (res.status === 401) { window.location.href = '/login'; throw new Error('401'); }
            if (opts.stream && res.ok) return res;
            return res.json().catch(function () { return {}; }).then(function (body) {
                if (!res.ok) {
                    var detail = body && body.detail;
                    if (Array.isArray(detail)) detail = detail.map(function (d) { return d.msg; }).join(', ');
                    var err = new Error(detail || t('netError'));
                    err.status = res.status;
                    throw err;
                }
                return body;
            });
        });
    }

    /* Odpoveď po vetách (SSE cez POST, na to EventSource nestačí). `onEvent`
       dostáva opravu a vety; promise vráti udalosť `done`. */
    function apiStream(path, options, onEvent) {
        return api(path, Object.assign({ stream: true }, options)).then(function (res) {
            var reader = res.body.getReader();
            var decoder = new TextDecoder();
            var buffer = '', done = null;
            function take() {
                var end;
                while ((end = buffer.indexOf('\n\n')) !== -1) {
                    var event = JSON.parse(buffer.slice(0, end).replace(/^data: /, ''));
                    buffer = buffer.slice(end + 2);
                    if (event.type === 'error') throw new Error(event.detail || t('netError'));
                    if (event.type === 'done') done = event; else onEvent(event);
                }
            }
            function read() {
                return reader.read().then(function (chunk) {
                    if (chunk.value) { buffer += decoder.decode(chunk.value, { stream: true }); take(); }
                    if (done) return done;
                    if (chunk.done) throw new Error(t('netError'));
                    return read();
                });
            }
            return read();
        });
    }

    /* ── prepis rozhovoru ── */
    var chatLog = $('chatLog');

    /* Odpoveď tútora: prvý riadok „✔ …" = oprava, riadky „ⓘ …" = pomoc po
       slovensky. Rovnako ako `split_reply` na serveri (pre správy z histórie). */
    function splitReply(raw) {
        var lines = String(raw || '').split('\n');
        var correction = null;
        if (lines.length > 1 && lines[0].trim().indexOf('✔') === 0) correction = lines.shift().replace('✔', '').trim() || null;
        var isHelp = function (l) { return l.trim().indexOf('ⓘ') === 0; };
        var help = lines.filter(isHelp).map(function (l) { return l.replace('ⓘ', '').trim(); }).filter(Boolean).join(' ');
        var rest = lines.filter(function (l) { return !isHelp(l); }).join('\n').trim();
        if (!rest) return { reply: raw, correction: null, help: null };
        return { reply: rest, correction: correction, help: help || null };
    }

    /* Dva jazyky v jednej odpovedi: učený jazyk píše Lexi do {zátvoriek}. Vráti
       časti `{text, target}`; `inside` = predošlá veta zátvorku neuzavrela.
       Odpoveď bez zátvoriek (starší rozhovor, alebo ich AI vynechala) sa odhadne. */
    var TARGET_HINTS = {
        en: /\b(the|you|you're|your|is|are|i'm|it's|what|how|my|and|have|did|let's|with|like|nice|this|that|it|we|can|yes)\b/i,
        de: /\b(ich|du|ist|und|das|wie|der|die|dein|bist|hast)\b/i,
        fr: /\b(vous|est|les|c'est|une|des|avec|bonjour|suis)\b/i,
        es: /\b(el|que|los|muy|eres|qué|hola|tienes)\b/i,
        it: /\b(che|sei|il|una|sono|ciao|hai|come)\b/i,
    };
    function isTarget(text) {
        if (state.languageTo === 'sk' && /[ľščťžňďĺŕ]/i.test(text)) return false;
        var hints = TARGET_HINTS[state.languageFrom];
        return !bilingual() || !!(hints && hints.test(text));
    }
    function languageParts(text, inside) {
        var parts = [];
        var marked = inside || /[{}]/.test(text);
        var target = !!inside;
        String(text || '').split(/([{}])/).forEach(function (piece) {
            if (piece === '{') target = true;
            else if (piece === '}') target = false;
            else if (piece) parts.push({ text: piece, target: marked ? target : isTarget(piece), marked: marked });
        });
        parts.inside = target;
        return parts;
    }
    function plain(text) { return text ? text.replace(/[{}]/g, '') : text; }

    function addBubble(role, text, correction, help, spokenLang) {
        correction = plain(correction);
        help = plain(help);
        if (correction) {
            var fix = document.createElement('div');
            fix.className = 'bubble-correction';
            var label = document.createElement('span');
            label.textContent = '✔ ' + t('correction') + ': ';
            fix.appendChild(label);
            fix.appendChild(document.createTextNode(correction));
            chatLog.appendChild(fix);
        }
        var bubble = document.createElement('div');
        bubble.className = 'bubble ' + (role === 'user' ? 'from-user' : 'from-tutor');
        var body = document.createElement('div');
        body.className = 'bubble-text';
        if (role === 'user') body.textContent = text;
        else languageParts(text).forEach(function (part) {
            var node = document.createTextNode(part.text);
            if (part.marked && part.target) {
                var word = document.createElement('span');
                word.className = 'bubble-target';
                word.lang = state.languageFrom;
                word.appendChild(node);
                node = word;
            }
            body.appendChild(node);
        });
        bubble.appendChild(body);
        // Hovoril po slovensky (podľa Whispera) — nech vidí, že to Lexi pochopila.
        if (role === 'user' && spokenLang && spokenLang !== state.languageFrom) {
            var tag = document.createElement('span');
            tag.className = 'bubble-lang';
            tag.textContent = spokenLang.toUpperCase();
            bubble.appendChild(tag);
        }
        if (role !== 'user' && window.LexiSpeech && LexiSpeech.available) {
            var replay = document.createElement('button');
            replay.type = 'button';
            replay.className = 'bubble-replay';
            replay.setAttribute('aria-label', '🔊');
            replay.innerHTML = '<i class="fa-solid fa-volume-high"></i>';
            replay.addEventListener('click', function () { say(text, help); });
            bubble.appendChild(replay);
        }
        chatLog.appendChild(bubble);
        if (help) {
            var note = document.createElement('div');
            note.className = 'bubble-help';
            var label = document.createElement('span');
            label.textContent = 'ⓘ ' + t('help') + ': ';
            note.appendChild(label);
            note.appendChild(document.createTextNode(help));
            chatLog.appendChild(note);
        }
        chatLog.scrollTop = chatLog.scrollHeight;
        (chatLog.lastElementChild || bubble).scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }

    function addStoredMessage(message) {
        if (message.role === 'assistant') {
            var parts = splitReply(message.text);
            addBubble('assistant', parts.reply, parts.correction, parts.help);
            return;
        }
        addBubble(message.role, message.text);
    }

    function renderFocus() {
        var box = $('focusWords');
        box.innerHTML = '';
        box.hidden = !(state.focus && state.focus.words && state.focus.words.length);
        if (box.hidden) return;
        state.focus.words.forEach(function (w) {
            var chip = document.createElement('span');
            chip.className = 'focus-chip';
            chip.textContent = w.word;
            chip.title = w.translation;
            box.appendChild(chip);
        });
    }

    function updateLeft() {
        if (state.lite) {
            $('chatLeft').textContent = state.messagesLeft > 0 ? t('leftLite')(state.messagesLeft) : t('overLite');
            $('messageInput').disabled = state.messagesLeft <= 0;
            return;
        }
        $('chatLeft').textContent = t('left')(state.messagesLeft, state.messagesLeftToday);
    }

    /* ── hlas von ── */
    // Začiatočník potrebuje pomalšiu reč; od B2 hovorí Lexi bežným tempom.
    var RATE_BY_LEVEL = { A1: 0.8, A2: 0.87, B1: 0.94 };

    function nativeLocale() { return LexiSpeech.toLocale(state.languageTo, 'sk-SK'); }

    function hush() {
        if (window.LexiSpeech) LexiSpeech.cancel();
        LexiVoice.stop();
    }

    /* Pery podľa skutočnej hlasitosti (pri hlase prehliadača sa odhadujú zo slov). */
    function onVoiceLevel(level) {
        avatar.setAttribute('data-lipsync', '');
        avatar.setAttribute('data-mouth', level < 0.015 ? 'rest' : level < 0.05 ? 'e' : level < 0.11 ? 'o' : 'a');
    }

    /* Reč, do ktorej sa vety pridávajú postupne, ako ich server posiela. `end`
       prečíta pomoc po slovensky (iným hlasom) a vráti promise, ktorý dobehne po
       poslednej vete. Ak reč prerušíš (skočíš do nej), `speechTurn` sa zmení
       a zvyšok sa už neprečíta. */
    function openSpeech() {
        hush();
        resetLip();
        var turn = ++state.speechTurn;
        var chain = Promise.resolve();
        var started = false;
        var inside = false;   // veta skončila uprostred {zátvoriek}
        var rate = RATE_BY_LEVEL[state.level] || 1;
        function queue(text, locale, speed) {
            LexiSpeech.chunks(text).forEach(function (part) {
                // Ľudský hlas sa sťahuje hneď, kým ešte znejú predošlé vety.
                var human = LexiVoice.prepare(part, locale, speed);
                chain = chain.then(function () { return human; }).then(function (audio) {
                    if (turn !== state.speechTurn) return;
                    resetLip();
                    return audio ? LexiVoice.play(audio, reduceMotion ? null : onVoiceLevel) : false;
                }).then(function (played) {
                    if (played || turn !== state.speechTurn) return;
                    // Slovenčina cudzím hlasom by bola nezrozumiteľná, radšej ticho.
                    if (locale === nativeLocale() && !LexiSpeech.hasVoiceFor(locale)) {
                        if (bilingual()) showVoiceHint(t('noNativeVoice'));
                        return;
                    }
                    var onBoundary = reduceMotion ? null : function (event) { onWord(event, part); };
                    return LexiSpeech.speakAsync(part, locale, speed, onBoundary);
                });
            });
        }
        return {
            turn: turn,
            push: function (text) {
                if (turn !== state.speechTurn) return;
                if (!started) {
                    started = true;
                    setAvatar('speaking', t('speaking'));
                    if (mic.phase === 'paused') mic.phase = 'watch';
                }
                var parts = languageParts(text, inside);
                inside = parts.inside;
                parts.forEach(function (part) {
                    if (!/[^\s.,;:!?…"'„“”‚‘’()\-–—]/.test(part.text)) return;   // samotná čiarka či bodka
                    if (part.target) queue(part.text.trim(), LexiSpeech.toLocale(state.languageFrom, 'en-US'), rate);
                    // Čiarka pred zátvorkou patrí k predošlej časti, hlas by ju čítal ako prázdno.
                    else queue(part.text.replace(/^[\s.,;:!?…)]+/, '').trim(), nativeLocale(), 1);
                });
            },
            end: function (help) {
                if (help) queue(plain(help), nativeLocale(), 1);
                return chain.then(function () {
                    if (turn !== state.speechTurn) return;
                    resetLip();
                    if (mic.phase === 'watch') mic.phase = 'paused';
                    setAvatar('idle', t('yourTurn'));
                });
            },
        };
    }

    function say(text, help) {
        if (!window.LexiSpeech || !LexiSpeech.available || !text) return Promise.resolve();
        var speech = openSpeech();
        speech.push(text);
        return speech.end(help);
    }

    function bilingual() { return $('bothToggle').checked && !state.lite; }

    function continuous() { return $('handsFreeToggle').checked && canRecord && !state.lite; }

    function canGoOn() {
        return continuous() && !!state.sessionId && state.messagesLeft > 0 && state.messagesLeftToday > 0;
    }

    /* Prepis alebo odpoveď zlyhali. V plynulom rozhovore sa počúva ďalej, nech
       netreba siahať na telefón; po troch chybách za sebou (alebo keď rozhovor
       už nejde, 4xx okrem 429) sa mikrofón zavrie. */
    var VOICE_ERRORS_MAX = 3;
    function afterVoiceError(err) {
        toast(err.message, 'error');
        state.voiceErrors++;
        var hopeless = err.status >= 400 && err.status < 500 && err.status !== 429;
        if (canGoOn() && !hopeless && state.voiceErrors < VOICE_ERRORS_MAX) { listen(); return; }
        state.voiceErrors = 0;
        if (mic.phase !== 'off') closeMic();
        setAvatar('idle', t('yourTurn'));
    }

    /* Po odpovedi: nálada sa ustáli a v plynulom rozhovore sa začne počúvať. */
    function afterReply(spoken, mood) {
        var turn = state.speechTurn;
        return spoken.then(function () {
            if (mood !== 'neutral') setMood(mood, 3500);
            // Skočil do reči → už sa nahráva, netreba nič zapínať.
            if (mic.phase === 'armed' || mic.phase === 'speech') return;
            if (state.speechTurn !== turn) return;
            if (canGoOn()) listen();
        });
    }

    function respond(text, correction, help) {
        addBubble('assistant', text, correction, help);
        var mood = moodFor(text, correction);
        setMood(mood);
        if ($('voiceToggle').checked) return afterReply(say(text, help), mood);
        setAvatar('idle', t('yourTurn'));
        return afterReply(Promise.resolve(), mood);
    }

    /* Odpoveď, ktorá prichádza po vetách: každú hneď ukáže aj prečíta. Bublina
       sa pri ďalšej vete vymení za dlhšiu. `drop` odpoveď zahodí (chyba). */
    function openReply() {
        var speech = $('voiceToggle').checked && window.LexiSpeech && LexiSpeech.available ? openSpeech() : null;
        var before = chatLog.childNodes.length;
        var text = '', correction = null;
        function clear() { while (chatLog.childNodes.length > before) chatLog.lastChild.remove(); }
        return {
            correction: function (value) { correction = value; },
            sentence: function (value) {
                text += (text ? ' ' : '') + value;
                clear();
                addBubble('assistant', text, correction);
                setMood(moodFor(text, correction));
                if (speech) speech.push(value);
            },
            done: function (body) {
                clear();
                addBubble('assistant', body.reply, body.correction, body.help);
                var mood = moodFor(body.reply, body.correction);
                setMood(mood);
                if (!speech) {
                    // Hlas je vypnutý; ak si medzitým začal hovoriť, stav nechaj tak.
                    if (mic.phase !== 'armed' && mic.phase !== 'speech') setAvatar('idle', t('yourTurn'));
                    return afterReply(Promise.resolve(), mood);
                }
                if (!text) speech.push(body.reply);
                var spoken = speech.end(body.help);
                // Prerušená reč: o ďalšom počúvaní už rozhodol ten, kto ju prerušil.
                return speech.turn === state.speechTurn ? afterReply(spoken, mood) : spoken;
            },
            drop: function () {
                clear();
                if (!speech || speech.turn !== state.speechTurn) return;
                state.speechTurn++;
                hush();
                resetLip();
                if (mic.phase === 'watch') mic.phase = 'paused';
            },
        };
    }

    /* ── hlas dnu: nahrávka → /transcribe (Whisper) ──
       Fázy mikrofónu: off (zatvorený), paused (otvorený, nepočúva — čaká sa na
       AI), armed (počúva, čaká na začiatok reči), speech (hovoríš, čaká sa na
       ticho), watch (hovorí Lexi, sleduje sa, či do nej neskočíš). */
    var canRecord = !!(window.MediaRecorder && navigator.mediaDevices && navigator.mediaDevices.getUserMedia);
    var VAD = {
        frameMs: 50,
        startMs: 150,        // toľko hlasitej reči za sebou = začal hovoriť
        // Toľko ticha po reči = dohovoril. Začiatočník hľadá slová dlhšie; pri
        // kratšom tichu by mu Lexi skákala do reči.
        endSilenceMs: { A1: 1400, A2: 1200, B1: 1000 },
        endSilenceDefaultMs: 900,
        maxMs: 30000,        // najdlhšia nahrávka
        bargeMs: 350,        // toľko hlasitej reči počas Lexi = skáčeš jej do reči
        // Nahráva sa, až keď začneš hovoriť: dlhé ticho na začiatku kazí prepis aj
        // rozpoznanie jazyka. Zvuk pre nahrávku preto mešká o toľkoto, aby v nej bol
        // aj začiatok vety. Musí byť kratšie než ticho na konci.
        preRollMs: 500,
    };
    var mic = {
        phase: 'off', stream: null, delayed: null, ctx: null, analyser: null, buf: null, timer: 0,
        recorder: null, chunks: [], noise: 0.006, echo: 0, loudMs: 0, quietMs: 0,
        startedAt: 0, finishing: false,
    };

    function showVoiceHint(text) {
        var hint = $('voiceHint');
        hint.textContent = text || '';
        hint.hidden = !text;
    }

    function setMicButton(on) { $('micBtn').setAttribute('aria-pressed', on ? 'true' : 'false'); }

    function openMic() {
        if (mic.stream) return Promise.resolve();
        return navigator.mediaDevices.getUserMedia({
            audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true },
        }).then(function (stream) {
            mic.stream = stream;
            LexiVoice.setSession(true);
            var AudioCtx = window.AudioContext || window.webkitAudioContext;
            mic.ctx = new AudioCtx();
            var source = mic.ctx.createMediaStreamSource(stream);
            mic.analyser = mic.ctx.createAnalyser();
            mic.analyser.fftSize = 1024;
            source.connect(mic.analyser);
            var delay = mic.ctx.createDelay(1);
            var delayedOut = mic.ctx.createMediaStreamDestination();
            delay.delayTime.value = VAD.preRollMs / 1000;
            source.connect(delay);
            delay.connect(delayedOut);
            mic.delayed = delayedOut.stream;
            mic.buf = new Float32Array(mic.analyser.fftSize);
            mic.phase = 'paused';
            mic.timer = setInterval(tick, VAD.frameMs);
            showVoiceHint('');
        });
    }

    function closeMic() {
        clearInterval(mic.timer);
        if (mic.recorder && mic.recorder.state !== 'inactive') {
            mic.recorder.onstop = null;
            try { mic.recorder.stop(); } catch (e) {}
        }
        mic.recorder = null;
        if (mic.stream) mic.stream.getTracks().forEach(function (track) { track.stop(); });
        if (mic.ctx) { try { mic.ctx.close(); } catch (e) {} }
        mic.stream = mic.ctx = mic.analyser = mic.delayed = null;
        mic.phase = 'off';
        LexiVoice.setSession(false);
        setMicButton(false);
    }

    function level() {
        mic.analyser.getFloatTimeDomainData(mic.buf);
        var sum = 0;
        for (var i = 0; i < mic.buf.length; i++) sum += mic.buf[i] * mic.buf[i];
        return Math.sqrt(sum / mic.buf.length);
    }

    function tick() {
        if (!mic.analyser) return;
        var r = level();
        var speakThr = Math.max(0.012, mic.noise * 3);
        // Počas reči Lexi mikrofón počuje aj ju (z reproduktora) — prah na
        // skočenie do reči je preto vysoko nad jej ozvenou.
        var bargeThr = Math.max(0.04, mic.noise * 6, mic.echo * 2.5);
        if (r < speakThr && mic.phase !== 'watch') mic.noise = mic.noise * 0.97 + r * 0.03;
        var now = Date.now();

        if (mic.phase === 'armed') {
            mic.loudMs = r > speakThr ? mic.loudMs + VAD.frameMs : 0;
            if (mic.loudMs >= VAD.startMs) startRecording();
        } else if (mic.phase === 'speech') {
            mic.quietMs = r < speakThr ? mic.quietMs + VAD.frameMs : 0;
            if (mic.quietMs >= (VAD.endSilenceMs[state.level] || VAD.endSilenceDefaultMs) || now - mic.startedAt > VAD.maxMs) finishRecording(true);
        } else if (mic.phase === 'watch') {
            if (r < bargeThr) mic.echo = mic.echo * 0.9 + r * 0.1;
            mic.loudMs = r > bargeThr ? mic.loudMs + VAD.frameMs : 0;
            if (mic.loudMs >= VAD.bargeMs) bargeIn();
        }
    }

    function pickMime() {
        var types = ['audio/webm;codecs=opus', 'audio/ogg;codecs=opus', 'audio/mp4', 'audio/webm', 'audio/ogg'];
        for (var i = 0; i < types.length; i++) {
            if (MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(types[i])) return types[i];
        }
        return '';
    }

    function arm() {
        mic.loudMs = 0;
        mic.phase = 'armed';
        setMicButton(true);
        setAvatar('listening', t('speakNow'));
    }

    function startRecording() {
        var mime = pickMime();
        var recorder = mime ? new MediaRecorder(mic.delayed, { mimeType: mime }) : new MediaRecorder(mic.delayed);
        var chunks = [];
        mic.recorder = recorder;
        mic.chunks = chunks;
        recorder.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
        recorder.start();
        mic.startedAt = Date.now();
        mic.loudMs = mic.quietMs = 0;
        mic.phase = 'speech';
        setMicButton(true);
        setAvatar('listening', t('speakNow'));
    }

    /* Dohovoril (alebo ťukol na mikrofón): nahrávka ide na prepis.
       `send=false` ju zahodí. `byHand`: ukončil ju ťuknutím, teda
       bez ticha na konci — oneskorená nahrávka musí ešte dobehnúť. */
    function finishRecording(send, byHand) {
        var recorder = mic.recorder;
        var chunks = mic.chunks;
        var wait = send && byHand ? VAD.preRollMs : 0;
        mic.phase = mic.stream ? 'paused' : 'off';
        mic.recorder = null;
        setMicButton(false);
        if (!recorder || recorder.state === 'inactive') {
            // Vypol počúvanie skôr, než začal hovoriť.
            if (!continuous()) closeMic();
            if (!state.busy) setAvatar('idle', t('yourTurn'));
            return;
        }
        recorder.onstop = function () {
            mic.finishing = false;
            var blob = new Blob(chunks, { type: recorder.mimeType || 'audio/webm' });
            if (!continuous()) closeMic();
            if (send && blob.size) transcribe(blob);
            else if (!state.busy) setAvatar('idle', t('yourTurn'));
        };
        var stop = function () { try { recorder.stop(); } catch (e) { mic.finishing = false; } };
        if (!wait) { stop(); return; }
        mic.finishing = true;
        setTimeout(stop, wait);
    }

    function bargeIn() {
        state.speechTurn++;
        hush();
        resetLip();
        startRecording();
    }

    function transcribe(blob) {
        if (state.busy) {
            state.replying.then(function () { setTimeout(function () { if (state.sessionId) transcribe(blob); }, 50); });
            return;
        }
        state.busy = true;
        setAvatar('thinking', t('transcribing'));
        api('/transcribe?languages=' + state.languageFrom + ',' + state.languageTo, { method: 'POST', body: blob, headers: { 'Content-Type': blob.type } }).then(function (body) {
            state.busy = false;
            var text = (body.text || '').trim();
            if (!text) {
                toast(t('notHeard'), 'error');
                if (continuous()) listen(); else setAvatar('idle', t('yourTurn'));
                return;
            }
            sendMessage(text, body.language);
        }).catch(function (err) {
            state.busy = false;
            afterVoiceError(err);
        });
    }

    /* Začni počúvať (ťuknutie na mikrofón alebo po odpovedi v plynulom režime). */
    function listen() {
        if (!canRecord) { showVoiceHint(t('noMic')); return; }
        if (state.busy || mic.finishing || !state.sessionId) return;
        if (mic.phase === 'armed' || mic.phase === 'speech') return;
        hush();
        state.speechTurn++;
        resetLip();
        setMood('neutral');
        openMic().then(arm).catch(function (err) {
            closeMic();
            $('handsFreeToggle').checked = false;
            var denied = err && (err.name === 'NotAllowedError' || err.name === 'SecurityError');
            showVoiceHint(denied ? t('micDenied') : t('noMic'));
            setAvatar('idle', t('yourTurn'));
        });
    }

    function stopListening() {
        if (mic.phase === 'speech') finishRecording(true, true);
        else if (mic.phase === 'armed') finishRecording(false);
    }

    /* ── rozhovor bez PLUS ──
       Rovnaké okno, iná cesta: /categories/{id}/chat. Odpovede a chyby idú
       cez to isté `respond` a `toast` ako pri rozhovore s pamäťou. */
    function liteRequest(path, body) {
        return fetch('/api/v1/categories/' + state.setId + '/chat/' + path, {
            method: 'POST', credentials: 'same-origin',
            headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
        }).then(function (res) {
            if (res.status === 401) { window.location.href = '/login'; throw new Error('401'); }
            return res.json().catch(function () { return {}; }).then(function (data) {
                if (!res.ok) throw new Error(typeof data.detail === 'string' ? data.detail : t('netError'));
                return data;
            });
        });
    }

    /* Úroveň rozhovoru bez PLUS si pamätá prehliadač: účet nemá profil tútora. */
    var LITE_LEVEL_KEY = 'wk_chat_level';
    function savedLiteLevel() {
        var saved = null;
        try { saved = localStorage.getItem(LITE_LEVEL_KEY); } catch (e) {}
        return /^(A1|A2|B1|B2|C1)$/.test(saved || '') ? saved : 'A2';
    }

    function startLite() {
        try { localStorage.setItem(LITE_LEVEL_KEY, $('levelSelect').value); } catch (e) {}
        state.busy = true;
        $('startBtn').disabled = true;
        setAvatar('thinking', t('thinking'));
        if (window.LexiSpeech && LexiSpeech.available) { try { LexiSpeech.speak(' ', 'en-US'); } catch (e) {} }
        liteRequest('start', { level: $('levelSelect').value }).then(function (body) {
            state.liteToken = body.token;
            state.liteMessages = [{ role: 'assistant', text: body.reply }];
            state.languageFrom = body.language_from || 'en';
            state.languageTo = body.language_to || 'sk';
            state.level = $('levelSelect').value;
            state.messagesLeft = body.messages_left;
            state.sessionId = 'lite';
            state.focus = { name: state.setName, words: body.words.map(function (w) {
                return { word: w.original_word, translation: w.translation };
            }) };
            chatLog.innerHTML = '';
            renderFocus();
            showChat();
            updateLeft();
            state.busy = false;
            return respond(body.reply);
        }).catch(function (err) {
            state.busy = false;
            setAvatar('idle', t('ready'));
            toast(err.message, 'error');
        }).then(function () { $('startBtn').disabled = false; });
    }

    function sendLite(text) {
        state.busy = true;
        $('sendBtn').disabled = true;
        $('messageInput').value = '';
        autosize();
        addBubble('user', text);
        setAvatar('thinking', t('thinking'));
        var history = state.liteMessages.concat([{ role: 'user', text: text }]);
        liteRequest('reply', { token: state.liteToken, messages: history }).then(function (body) {
            state.liteMessages = history.concat([{ role: 'assistant', text: body.reply }]);
            state.messagesLeft = body.messages_left;
            updateLeft();
            state.busy = false;
            var parts = splitReply(body.reply);
            return respond(parts.reply, parts.correction, parts.help);
        }).catch(function (err) {
            state.busy = false;
            var last = chatLog.lastElementChild;
            if (last && last.classList.contains('from-user')) last.remove();
            $('messageInput').value = text;
            autosize();
            setAvatar('idle', t('yourTurn'));
            toast(err.message, 'error');
        }).then(function () { $('sendBtn').disabled = false; });
    }

    function endLite() {
        state.speechTurn++;
        hush();
        resetLip();
        state.sessionId = null;
        state.liteToken = null;
        state.liteMessages = [];
        chatLog.innerHTML = '';
        $('messageInput').disabled = false;
        showSetup();
    }

    /* ── akcie ── */
    function startSession() {
        if (state.busy) return;
        if (state.lite) { startLite(); return; }
        state.busy = true;
        $('startBtn').disabled = true;
        setAvatar('thinking', t('thinking'));
        // Prvá reč musí začať v ťuknutí používateľa (iOS) — „odomkneme" syntézu prázdnou vetou.
        if (window.LexiSpeech && LexiSpeech.available) { try { LexiSpeech.speak(' ', 'en-US'); } catch (e) {} }
        // Mikrofón (a AudioContext) treba otvoriť v ťuknutí — neskôr by ho prehliadač nemusel pustiť.
        if (continuous()) openMic().catch(function () { $('handsFreeToggle').checked = false; showVoiceHint(t('micDenied')); });

        api('/sessions', {
            method: 'POST',
            body: JSON.stringify({
                level: $('levelSelect').value, language_from: $('languageSelect').value, category_id: state.setId,
                bilingual: bilingual(),
            }),
        }).then(function (body) {
            state.sessionId = body.session_id;
            state.languageFrom = body.language_from;
            state.level = body.level;
            state.messagesLeft = body.messages_left;
            state.messagesLeftToday = body.messages_left_today;
            state.focus = body.focus || null;
            chatLog.innerHTML = '';
            renderFocus();
            showChat();
            updateLeft();
            state.busy = false;
            return respond(body.reply);
        }).catch(function (err) {
            state.busy = false;
            setAvatar('idle', t('ready'));
            toast(err.message, 'error');
        }).then(function () { $('startBtn').disabled = false; });
    }

    /* `spokenLang` = jazyk, ktorý rozpoznal Whisper (pri písaní nič). */
    function sendMessage(text, spokenLang) {
        text = (text || '').trim();
        if (!text || state.busy || !state.sessionId) return;
        if (state.lite) { if (state.messagesLeft > 0) sendLite(text); return; }
        // Napísal správu, kým mikrofón počúval — nahrávka sa zahodí.
        if (mic.phase === 'armed' || mic.phase === 'speech') finishRecording(false);
        state.busy = true;
        $('sendBtn').disabled = true;
        $('messageInput').value = '';
        autosize();
        addBubble('user', text, null, null, spokenLang);
        setAvatar('thinking', t('thinking'));

        var reply = null;
        var request = apiStream('/sessions/' + state.sessionId + '/messages/stream', {
            method: 'POST', body: JSON.stringify({ text: text, bilingual: bilingual() }),
        }, function (event) {
            if (!reply) reply = openReply();
            reply[event.type](event.text);
        });
        // Kto skočí Lexi do reči skôr, než odpoveď dopíše, počká s prepisom na jej koniec.
        state.replying = request.catch(function () {});
        request.then(function (body) {
            state.messagesLeft = body.messages_left;
            state.messagesLeftToday = body.messages_left_today;
            state.voiceErrors = 0;
            updateLeft();
            state.busy = false;
            return (reply || openReply()).done(body);
        }).catch(function (err) {
            state.busy = false;
            if (reply) reply.drop();
            // Neodoslaná správa sa vráti do poľa, nech ju netreba písať znova.
            var last = chatLog.lastElementChild;
            if (last && last.classList.contains('from-user')) last.remove();
            $('messageInput').value = text;
            autosize();
            afterVoiceError(err);
        }).then(function () { $('sendBtn').disabled = false; });
    }

    function endSession() {
        if (state.busy || !state.sessionId) return;
        if (state.lite) { endLite(); return; }
        state.busy = true;
        closeMic();
        state.speechTurn++;
        hush();
        $('endBtn').disabled = true;
        setAvatar('thinking', t('saving'));

        api('/sessions/' + state.sessionId + '/end', { method: 'POST' }).then(function (body) {
            state.sessionId = null;
            state.busy = false;
            toast(t('ended') + t('wordsAdded')(body.words_added || 0), 'success');
            return loadState();
        }).catch(function (err) {
            state.busy = false;
            setAvatar('idle', t('yourTurn'));
            toast(err.message, 'error');
        }).then(function () { $('endBtn').disabled = false; });
    }

    function forgetEverything() {
        if (!window.confirm(t('confirmForget'))) return;
        closeMic();
        api('/memory', { method: 'DELETE' }).then(function () {
            toast(t('forgotten'), 'success');
            state.sessionId = null;
            chatLog.innerHTML = '';
            return loadState();
        }).catch(function (err) { toast(err.message, 'error'); });
    }

    /* ── zobrazenie ── */
    /* Výška hlavičky do CSS — rozhovor sa podľa nej zmestí presne na obrazovku. */
    function measureHeader() {
        var header = document.querySelector('.header');
        if (header) document.documentElement.style.setProperty('--header-h', header.offsetHeight + 'px');
    }

    function showChat() {
        $('setupCard').hidden = true;
        $('chatCard').hidden = false;
        measureHeader();
        document.querySelector('.tutor-page').classList.add('chatting');
        window.scrollTo(0, 0);
        // Bez nahrávania tlačidlo neschovávame potichu — povieme prečo. Rozhovor
        // bez PLUS hlasový vstup nemá, tam je to zámer, nie chyba.
        $('handsFreeWrap').hidden = !canRecord || state.lite;
        $('micBtn').hidden = !canRecord || state.lite;
        $('bothWrap').hidden = state.lite;
        if (!canRecord && !state.lite) showVoiceHint(t('noMic'));
        $('memoryCard').hidden = true;
        $('endLabel').textContent = state.lite ? t('newLite') : $('endLabel').getAttribute('data-' + lang);
        $('continuousNote').hidden = !continuous();
        var meta = t('level') + ' ' + state.level + ' · ' + state.languageFrom.toUpperCase();
        if (state.focus && state.focus.name) meta += ' · ' + state.focus.name;
        $('tutorMeta').textContent = meta;
    }

    function showSetup() {
        document.querySelector('.tutor-page').classList.remove('chatting');
        $('chatCard').hidden = true;
        $('setupCard').hidden = false;
        $('setupFocus').hidden = !state.setId;
        if (state.setId) $('setupFocus').textContent = t('setFocus')(state.setName);
        // Nad sadou sa hovorí jazykom jej slovíčok — výber jazyka by klamal.
        $('languageField').hidden = !!state.setId;
        $('speakField').hidden = state.lite;
        // Pokyny sú len s pamäťou a len na úvodnej obrazovke, nie nad sadou.
        $('commandBox').hidden = state.lite || !!state.setId;
        $('memoryCard').hidden = state.lite;
        // Bez PLUS je úroveň jediná voľba rozhovoru, nech je na očiach.
        $('talkOptions').open = state.lite;
        $('levelC2').hidden = $('levelC2').disabled = state.lite;
        if (state.lite && $('levelSelect').value === 'C2') $('levelSelect').value = 'C1';
        setAvatar('idle', t('ready'));
        if (!state.lite && !state.setId && window.LexiCommands) LexiCommands.reset();
    }

    function fillList(el, text) {
        el.innerHTML = '';
        var items = (text || '').split('\n').map(function (l) { return l.replace(/^-\s*/, '').trim(); }).filter(Boolean);
        if (!items.length) {
            var li = document.createElement('li');
            li.className = 'muted';
            li.textContent = t('nothingYet');
            el.appendChild(li);
            return;
        }
        items.forEach(function (item) {
            var li = document.createElement('li');
            li.textContent = item;
            el.appendChild(li);
        });
    }

    function loadState() {
        setAvatar('thinking', t('loading'));
        return api('/state' + (urlSet ? '?set=' + urlSet : '')).then(function (body) {
            if (!body.available && body.lite) {
                state.lite = true;
                state.setId = body.set.id;
                state.setName = body.set.name;
                $('tutorMeta').textContent = '';
                $('levelSelect').value = savedLiteLevel();
                showSetup();
                return;
            }
            if (!body.available) {
                var plus = /PLUS/.test(body.reason || '');
                document.querySelector('.tutor-page').classList.remove('chatting');
                $('unavailableCard').hidden = false;
                $('unavailableReason').textContent = body.reason || t('unavailable');
                $('unavailablePlus').hidden = !plus;
                $('setupCard').hidden = true;
                $('chatCard').hidden = true;
                $('memoryCard').hidden = true;
                setAvatar('idle');
                statusEl.textContent = plus ? '' : t('unavailable');
                return;
            }
            var profile = body.profile;
            state.languageFrom = profile.language_from;
            state.languageTo = profile.language_to || 'sk';
            state.level = profile.level;
            // Cudzia či neexistujúca sada v adrese sa ticho ignoruje.
            state.setId = body.set ? body.set.id : null;
            state.setName = body.set ? body.set.name : '';
            state.messagesLeftToday = body.messages_left_today;
            LexiVoice.enable(body.voice);
            $('levelSelect').value = profile.level;
            $('languageSelect').value = profile.language_from;

            $('memoryCard').hidden = false;
            fillList($('memoryFacts'), profile.facts);
            fillList($('memoryMistakes'), profile.mistakes);
            $('tutorMeta').textContent = profile.sessions_count ? t('sessions')(profile.sessions_count) : '';

            // Prišiel zo stránky inej sady, než nad ktorou beží rozbehnutý rozhovor →
            // ponúkneme nový nad touto sadou (starý sa pri štarte zhrnie do pamäte).
            var sessionFocusId = body.session && body.session.focus ? body.session.focus.category_id : null;
            var resume = body.session && (!state.setId || sessionFocusId === state.setId);
            if (resume) {
                state.sessionId = body.session.id;
                state.messagesLeft = body.session.messages_left;
                state.focus = body.session.focus || null;
                chatLog.innerHTML = '';
                body.session.messages.forEach(addStoredMessage);
                renderFocus();
                showChat();
                updateLeft();
                setAvatar('idle', t('yourTurn'));
            } else {
                showSetup();
            }
        }).catch(function (err) {
            setAvatar('idle', t('netError'));
            toast(err.message, 'error');
        });
    }

    /* ── drobnosti ── */
    function autosize() {
        var el = $('messageInput');
        el.style.height = 'auto';
        el.style.height = Math.min(el.scrollHeight, 140) + 'px';
    }

    var toastTimer = null;
    function toast(text, kind) {
        var box = $('toast');
        $('toastText').textContent = text;
        $('toastIcon').className = 'fa-solid ' + (kind === 'error' ? 'fa-triangle-exclamation' : 'fa-check-circle');
        box.className = 'show ' + (kind || '');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () { box.className = ''; }, 5000);
    }

    function setLang(next) {
        lang = next;
        try { localStorage.setItem('preferredLang', next); } catch (e) {}
        document.documentElement.lang = next;
        document.querySelectorAll('[data-en]').forEach(function (el) {
            var value = el.getAttribute('data-' + next);
            if (value) el.textContent = value;
        });
        document.querySelectorAll('[data-en-label]').forEach(function (el) {
            var value = el.getAttribute('data-' + next + '-label');
            if (value) { el.title = value; el.setAttribute('aria-label', value); }
        });
        document.querySelectorAll('[data-en-placeholder]').forEach(function (el) {
            var value = el.getAttribute('data-' + next + '-placeholder');
            if (value) el.placeholder = value;
        });
        if (state.sessionId) updateLeft();
    }

    /* ── väzby ── */
    $('startBtn').addEventListener('click', startSession);
    $('endBtn').addEventListener('click', endSession);
    $('forgetBtn').addEventListener('click', forgetEverything);
    $('micBtn').addEventListener('click', function () {
        if (mic.phase === 'armed' || mic.phase === 'speech') stopListening(); else listen();
    });
    $('handsFreeToggle').addEventListener('change', function () {
        $('continuousNote').hidden = !this.checked;
        if (this.checked) {
            if (state.sessionId && !state.busy && mic.phase !== 'watch') listen();
            else if (canRecord) openMic().catch(function () { showVoiceHint(t('micDenied')); });
        } else {
            closeMic();
            if (!state.busy) setAvatar('idle', t('yourTurn'));
        }
    });
    window.addEventListener('resize', measureHeader);
    // Skrytá karta nemá počúvať — mikrofón sa zavrie (plynulý režim treba zapnúť znova).
    document.addEventListener('visibilitychange', function () {
        if (document.hidden && mic.phase !== 'off') {
            closeMic();
            $('handsFreeToggle').checked = false;
            $('continuousNote').hidden = true;
            if (!state.busy) setAvatar('idle', t('yourTurn'));
        }
    });
    $('composer').addEventListener('submit', function (e) {
        e.preventDefault();
        sendMessage($('messageInput').value);
    });
    $('messageInput').addEventListener('input', autosize);
    $('messageInput').addEventListener('keydown', function (e) {
        if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(this.value); }
    });
    $('voiceToggle').addEventListener('change', function () {
        if (this.checked || !window.LexiSpeech) return;
        // Zvýšenie `speechTurn` zastaví aj ďalšie vety odpovede, nielen tú práve čítanú.
        state.speechTurn++;
        hush();
        resetLip();
        if (mic.phase === 'watch') {
            mic.phase = 'paused';
            // Kým odpoveď ešte prichádza, `listen` by nič nespravil.
            if (canGoOn()) { state.replying.then(function () { setTimeout(listen, 0); }); return; }
        }
        var talking = avatar.getAttribute('data-state') === 'speaking';
        if (mic.phase !== 'armed' && mic.phase !== 'speech' && (talking || !state.busy)) setAvatar('idle', t('yourTurn'));
    });

    // Preferencie hlasu si pamätáme len v tomto prehliadači.
    try {
        var saved = JSON.parse(localStorage.getItem('wk_tutor_voice') || '{}');
        if (typeof saved.voice === 'boolean') $('voiceToggle').checked = saved.voice;
        if (typeof saved.handsFree === 'boolean') $('handsFreeToggle').checked = saved.handsFree;
        if (typeof saved.both === 'boolean') $('bothToggle').checked = saved.both;
    } catch (e) {}
    // Jedna voľba na dvoch miestach: výber pred rozhovorom, prepínač v ňom.
    $('speakSelect').value = $('bothToggle').checked ? 'both' : 'target';
    $('speakSelect').addEventListener('change', function () {
        $('bothToggle').checked = this.value === 'both';
        $('bothToggle').dispatchEvent(new Event('change'));
    });
    $('bothToggle').addEventListener('change', function () { $('speakSelect').value = this.checked ? 'both' : 'target'; });
    ['voiceToggle', 'handsFreeToggle', 'bothToggle'].forEach(function (id) {
        $(id).addEventListener('change', function () {
            try {
                localStorage.setItem('wk_tutor_voice', JSON.stringify({
                    voice: $('voiceToggle').checked, handsFree: $('handsFreeToggle').checked,
                    both: $('bothToggle').checked,
                }));
            } catch (e) {}
        });
    });

    // Pokyn „poďme sa rozprávať" začne rozhovor rovno, bez ďalšieho klikania.
    window.LexiTalk = { start: startSession };

    setLang(lang);
    setMood('neutral');
    resetLip();
    if (!reduceMotion) scheduleBlink();
    loadState();
})();
