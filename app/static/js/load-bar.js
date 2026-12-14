/* Načítavacia čiara navrchu: po klepnutí hneď vidno, že appka pracuje. Beží pri
   odchode na inú stránku a pri ukladaní, ktoré trvá dlhšie než okamih.

   Prechody si zachytí sama. `LoadBar.start()` volajú len miesta, ktoré pred
   odchodom ešte čakajú na uloženie (krížik v učení), lebo tam by prišla neskoro. */
(function () {
    const SAVE_DELAY_MS = 200;      // rýchle uloženie nemá na okamih bliknúť
    const GIVE_UP_MS = 30000;       // prechod, ktorý sa nikdy nedokončil
    const BACKGROUND = '/api/v1/words/test/';   // výsledky a offline zásoba idú na pozadí

    let bar = null;
    let leaving = false;
    let saving = 0;
    let giveUp = 0;

    function render() {
        const on = leaving || saving > 0;
        if (!bar) {
            if (!on) return;
            bar = document.createElement('div');
            bar.className = 'load-bar';
            bar.setAttribute('aria-hidden', 'true');
            bar.append(document.createElement('span'));
            document.body.append(bar);
        }
        bar.hidden = !on;
    }

    function start() {
        leaving = true;
        clearTimeout(giveUp);
        giveUp = setTimeout(stop, GIVE_UP_MS);
        render();
    }

    function stop() {
        leaving = false;
        clearTimeout(giveUp);
        render();
    }

    /* ── PRECHODY ── */
    if (window.navigation) {
        // Vie aj o `location.href`, tlačidle späť a obnovení stránky.
        navigation.addEventListener('navigate', e => {
            if (e.hashChange || e.destination.sameDocument || e.downloadRequest !== null) return;
            if (new URL(e.destination.url).origin !== location.origin) return;
            start();
            e.signal.addEventListener('abort', stop);   // človek prechod zastavil
        });
    } else {
        // Staršie Safari a Firefox: aspoň odkazy.
        document.addEventListener('click', e => {
            if (e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
            const link = e.target.closest('a[href]');
            if (!link || link.hasAttribute('download') || (link.target && link.target !== '_self')) return;
            if (link.origin !== location.origin) return;
            if (link.hash && link.pathname + link.search === location.pathname + location.search) return;
            start();
        });
    }

    // Návrat tlačidlom späť vytiahne stránku z pamäte aj s bežiacou čiarou.
    window.addEventListener('pageshow', e => { if (e.persisted) stop(); });

    /* ── UKLADANIE ── */
    const originalFetch = window.fetch;
    window.fetch = function (input, options) {
        const request = originalFetch.apply(this, arguments);
        const method = (options && options.method || 'GET').toUpperCase();
        const url = String(input);
        if (method === 'GET' || !url.startsWith('/') || url.startsWith(BACKGROUND)) return request;

        let shown = false;
        const timer = setTimeout(() => { shown = true; saving++; render(); }, SAVE_DELAY_MS);
        const done = () => {
            clearTimeout(timer);
            if (shown) { saving--; render(); }
        };
        request.then(done, done);
        return request;
    };

    window.LoadBar = { start, stop };
})();
