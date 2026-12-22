// ANNEMI — Marginalia index: the filter buttons, and packing the papers into a collage.
// Without this script the page still works: every post is shown, in rows.
(function () {
  'use strict';

  // On a phone the links scroll sideways: bring the current one (Marginalia) into view.
  const here = document.querySelector('nav ul a[aria-current]');
  if (here) { const ul = here.closest('ul'); ul.scrollLeft = here.offsetLeft - ul.clientWidth + here.offsetWidth + 24; }

  const grids = [...document.querySelectorAll('.bz-grid')];
  if (!grids.length) return;

  // Each paper spans as many 4px rows as it is tall, so they tuck in under one another.
  const UNIT = 4;
  const fit = (card) => {
    const gap = parseFloat(getComputedStyle(card.parentElement).getPropertyValue('--bz-gap')) || 40;
    card.style.setProperty('--rows', Math.ceil((card.firstElementChild.offsetHeight + gap) / UNIT));
  };
  const cards = [...document.querySelectorAll('.bz')];
  if ('ResizeObserver' in window) {
    const ro = new ResizeObserver((entries) => entries.forEach((e) => fit(e.target.parentElement)));
    cards.forEach((c) => { fit(c); ro.observe(c.firstElementChild); });
    grids.forEach((g) => g.classList.add('is-packed'));
  }

  const bar = document.querySelector('.bz-filter');
  if (!bar) return;
  const buttons = [...bar.querySelectorAll('button')];
  function show(kind, remember) {
    if (!buttons.some((b) => b.dataset.show === kind)) kind = '';
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.show === kind)));
    cards.forEach((c) => { c.hidden = !!kind && c.dataset.kind !== kind; });
    document.querySelectorAll('.bz-year').forEach((y) => { y.hidden = !y.querySelector('.bz:not([hidden])'); });
    if (remember) history.replaceState(null, '', kind ? '#' + kind : location.pathname);
  }
  bar.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (b) show(b.dataset.show, true);
  });
  const kindInHash = () => { const k = location.hash.slice(1); return buttons.some((b) => b.dataset.show === k) ? k : ''; };
  window.addEventListener('hashchange', () => { if (kindInHash()) show(kindInHash()); });
  show(location.hash.slice(1));   // /marginalia/2018/#thought opens on the thoughts
})();
