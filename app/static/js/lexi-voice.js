/* Ľudský hlas Lexi: MP3 zo servera (/api/v1/tutor/speak), prehráva Web Audio.

   Keď hlas nie je zapnutý, minul sa mesačný strop alebo sieť zlyhá, `prepare`
   vráti null a stránka prečíta vetu hlasom prehliadača (speech.js). Po dvoch
   chybách (alebo hneď po 503) sa ľudský hlas do obnovenia stránky vypne, aby sa
   hlasy v rozhovore nestriedali.

   Globál: `window.LexiVoice`. */
(function (global) {
    'use strict';

    var AudioCtx = global.AudioContext || global.webkitAudioContext;
    var MAX_ERRORS = 2;
    var FETCH_TIMEOUT_MS = 7000;
    var CACHE_SIZE = 40;   // tlačidlo 🔊 prehrá vetu znova bez ďalšej platby

    var on = false, errors = 0;
    var ctx = null, analyser = null, buf = null, current = null;
    var cache = new Map();

    function enabled() { return on && !!AudioCtx; }

    /* iPhone v tichom režime by Web Audio stlmil; s mikrofónom však musí ostať
       režim, ktorý dovolí aj nahrávať. */
    function setSession(recording) {
        try {
            if (enabled() && global.navigator.audioSession) {
                global.navigator.audioSession.type = recording ? 'play-and-record' : 'playback';
            }
        } catch (e) {}
    }

    /* Prehliadač pustí zvuk až po ťuknutí — kontext sa preto otvára v ňom. */
    function unlock() {
        if (!enabled()) return;
        if (!ctx) {
            ctx = new AudioCtx();
            analyser = ctx.createAnalyser();
            analyser.fftSize = 512;
            buf = new Float32Array(analyser.fftSize);
            analyser.connect(ctx.destination);
        }
        if (ctx.state !== 'running') ctx.resume().catch(function () {});
    }
    ['click', 'keydown', 'touchend'].forEach(function (type) {
        global.document.addEventListener(type, unlock, { capture: true, passive: true });
    });

    function download(text, language, rate) {
        var abort = new AbortController();
        var timer = setTimeout(function () { abort.abort(); }, FETCH_TIMEOUT_MS);
        return fetch('/api/v1/tutor/speak', {
            method: 'POST', credentials: 'same-origin', signal: abort.signal,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text, language: language, rate: rate }),
        }).then(function (res) {
            if (!res.ok) { if (res.status === 503) on = false; throw new Error('voice ' + res.status); }
            return res.arrayBuffer();
        }).then(function (bytes) {
            // Safari pozná len verziu s callbackmi.
            return new Promise(function (resolve, reject) { ctx.decodeAudioData(bytes, resolve, reject); });
        }).then(function (audio) {
            errors = 0;
            return audio;
        }).catch(function () {
            if (++errors >= MAX_ERRORS) on = false;
            return null;
        }).then(function (audio) { clearTimeout(timer); return audio; });
    }

    /* Začne sťahovať hneď; vráti promise zvuku, alebo null (čítaj inak). */
    function prepare(text, language, rate) {
        if (!enabled() || !ctx) return Promise.resolve(null);
        var key = [language, rate, text].join('|');
        if (!cache.has(key)) {
            cache.set(key, download(text, language, rate).then(function (audio) {
                if (!audio) cache.delete(key);
                return audio;
            }));
            if (cache.size > CACHE_SIZE) cache.delete(cache.keys().next().value);
        }
        return cache.get(key);
    }

    /* Prehrá zvuk. Vráti promise: true = dohral alebo ho niekto zastavil,
       false = prehliadač zvuk nepustil. `onLevel` dostáva hlasitosť pre pery. */
    function play(audio, onLevel) {
        stop();
        if (ctx.state !== 'running') {
            ctx.resume().catch(function () {});
            return new Promise(function (resolve) { setTimeout(resolve, 250); }).then(function () {
                return ctx.state === 'running' ? play(audio, onLevel) : false;
            });
        }
        return new Promise(function (resolve) {
            var source = ctx.createBufferSource();
            var timer = onLevel ? setInterval(function () {
                analyser.getFloatTimeDomainData(buf);
                var sum = 0;
                for (var i = 0; i < buf.length; i++) sum += buf[i] * buf[i];
                onLevel(Math.sqrt(sum / buf.length));
            }, 60) : 0;
            // Poistka: keby `onended` neprišlo, rozhovor by uviazol.
            var guard = setTimeout(finish, audio.duration * 1000 + 1500);
            function finish() {
                if (!source) return;
                var ended = source;
                source = null;
                clearInterval(timer);
                clearTimeout(guard);
                if (current === finish) current = null;
                try { ended.stop(); } catch (e) {}
                ended.disconnect();
                resolve(true);
            }
            current = finish;
            source.buffer = audio;
            source.connect(analyser);
            source.onended = finish;
            source.start();
        });
    }

    function stop() { if (current) current(); }

    global.LexiVoice = {
        enable: function (value) { on = !!value; errors = 0; setSession(false); },
        enabled: enabled,
        setSession: setSession,
        prepare: prepare,
        play: play,
        stop: stop,
    };
})(window);
