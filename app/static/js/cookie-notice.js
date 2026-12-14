/* Informačná cookie lišta — nie je to súhlas (appka používa len nevyhnutné
   session cookie + funkčný localStorage; analytika je cookieless). Zobrazí sa raz,
   po zatvorení sa uloží do localStorage a už sa neukáže. Dvojjazyčná (SK/EN).

   Patrí len na verejné stránky a prihlásenie — do appky sa inak dostať nedá.
   Obrazovky po prihlásení ju nenačítavajú: majú dole hlavné tlačidlá („Ďalej",
   „Viem", „Vytvoriť") a lišta ich prekrývala. Verejnej stránke vyhradí dole
   miesto, takže sa dá všetko doscrollovať nad ňu. */
(function () {
  if (localStorage.getItem('cookieNoticeDismissed') === '1') return;

  var lang = localStorage.getItem('preferredLang') || 'sk';
  var T = {
    sk: {
      msg: 'Iba nevyhnutné cookies a anonymné meranie.',
      more: 'Viac',
      ok: 'Rozumiem'
    },
    en: {
      msg: 'Essential cookies and anonymous stats only.',
      more: 'More',
      ok: 'Got it'
    }
  };
  var t = T[lang] || T.sk;

  var bar = document.createElement('div');
  bar.id = 'cookieNotice';
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', 'Cookies');
  bar.style.cssText = [
    'position:fixed', 'left:0', 'right:0', 'bottom:0', 'z-index:900',
    'background:rgba(11,43,44,.97)', 'color:#ecfbf8',
    'box-shadow:0 -4px 24px rgba(0,0,0,.25)',
    'padding:.4rem 1rem calc(.4rem + env(safe-area-inset-bottom))', 'display:flex',
    'align-items:center', 'justify-content:center', 'gap:1rem',
    'font-family:Inter,system-ui,sans-serif', 'font-size:.82rem', 'line-height:1.35'
  ].join(';');

  var text = document.createElement('span');
  text.textContent = t.msg + ' ';

  var link = document.createElement('a');
  link.href = '/privacy';
  link.textContent = t.more;
  link.style.cssText = 'color:#fbe700;font-weight:600;text-decoration:underline;';
  text.appendChild(link);

  var btn = document.createElement('button');
  btn.type = 'button';
  btn.textContent = t.ok;
  btn.style.cssText = [
    'background:#fbe700', 'color:#123a37',
    'border:none', 'border-radius:10px', 'padding:0 1.1rem', 'min-height:44px',
    'font-weight:700', 'font-size:.85rem', 'cursor:pointer', 'white-space:nowrap'
  ].join(';');
  btn.addEventListener('click', function () {
    localStorage.setItem('cookieNoticeDismissed', '1');
    window.removeEventListener('resize', reserveSpace);
    bar.remove();
    root.style.removeProperty('--cookie-h');
    root.style.paddingBottom = '';
  });

  /* Výška závisí od šírky okna, preto sa meria. `--cookie-h` si berú obrazovky,
     ktoré majú presnú výšku okna (učenie v deme). */
  var root = document.documentElement;
  function reserveSpace() {
    var height = bar.offsetHeight + 'px';
    root.style.setProperty('--cookie-h', height);
    root.style.paddingBottom = height;
  }

  bar.appendChild(text);
  bar.appendChild(btn);
  document.body.appendChild(bar);
  reserveSpace();
  window.addEventListener('resize', reserveSpace);
})();
