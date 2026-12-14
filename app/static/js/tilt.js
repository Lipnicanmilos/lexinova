/* Odpovedaná kartička odletí v priestore nabok (Viem doprava, Neviem doľava) a
   spod nej sa z kôpky zdvihne ďalšia. Volá sa PRED prekreslením na ďalšie slovo:
   odletí kópia, skutočná karta ostáva na mieste a hneď sa dá používať. */
window.throwCard = function (know) {
  var card = document.getElementById('flashcard');
  if (!card || !card.animate || !card.offsetWidth) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var box = card.getBoundingClientRect();
  var copy = card.cloneNode(true);
  copy.removeAttribute('id');
  copy.querySelectorAll('[id]').forEach(function (el) { el.removeAttribute('id'); });
  copy.setAttribute('aria-hidden', 'true');
  copy.inert = true;
  copy.classList.add('card-thrown', know ? 'know' : 'dont');
  copy.style.margin = '0';
  copy.style.left = box.left + 'px';
  copy.style.top = box.top + 'px';
  copy.style.width = card.offsetWidth + 'px';
  copy.style.height = card.offsetHeight + 'px';
  document.body.append(copy);

  var side = know ? 1 : -1;
  copy.animate([
    { transform: 'perspective(1000px) rotateY(0deg)', opacity: 1 },
    // Priehľadná až ku koncu, inak sa texty oboch kariet pomiešajú.
    { opacity: 1, offset: 0.7 },
    { transform: 'perspective(1000px) translate3d(' + side * 110 + '%, -6%, 120px) rotateY(' + side * 50 + 'deg) rotateZ(' + side * 12 + 'deg)', opacity: 0 }
  ], { duration: 420, easing: 'cubic-bezier(.4, 0, .8, .6)' }).finished
    .catch(function () {}).then(function () { copy.remove(); });

  card.animate([
    { transform: 'perspective(1000px) translate3d(0, 18px, -90px) rotateX(-12deg)' },
    { transform: 'perspective(1000px) translate3d(0, 0, 0) rotateX(0deg)' }
  ], { duration: 380, easing: 'cubic-bezier(.2, .9, .3, 1.2)' });
};

/* Naklonenie kariet za kurzorom: nastavuje --tilt-x a --tilt-y, zvyšok je v CSS.
   Poslucháč je na dokumente, lebo kartičky a zoznamy kreslí JS až po načítaní.
   Na dotyku a pri „obmedziť pohyb" sa nespustí, karty vtedy stoja rovno. */
(function () {
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var MAX_DEG = 6;
  var active = null;

  function reset(el) {
    el.style.removeProperty('--tilt-x');
    el.style.removeProperty('--tilt-y');
  }

  document.addEventListener('pointermove', function (e) {
    var el = e.target.closest ? e.target.closest('[data-tilt], .flashcard, .card-hover, .set-card') : null;
    if (active && active !== el) reset(active);
    active = el;
    if (!el) return;
    var box = el.getBoundingClientRect();
    var x = (e.clientX - box.left) / box.width - 0.5;
    var y = (e.clientY - box.top) / box.height - 0.5;
    el.style.setProperty('--tilt-x', (-y * 2 * MAX_DEG).toFixed(2) + 'deg');
    el.style.setProperty('--tilt-y', (x * 2 * MAX_DEG).toFixed(2) + 'deg');
  }, { passive: true });

  document.documentElement.addEventListener('pointerleave', function () {
    if (active) reset(active);
    active = null;
  });
})();
