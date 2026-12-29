/* gallery.html — on a computer the runway is pinned while the pictures walk past.
   With touch or reduced motion it stays an ordinary sideways row. */
(function () {
  const room = document.querySelector('.room.r-runway');
  if (!room) return;
  const row = room.querySelector('.hang');
  const ok = window.matchMedia('(hover: hover) and (min-width: 721px) and (min-height: 520px)');
  let far = 0;

  function walk() {
    if (!room.classList.contains('is-walk')) return;
    const x = Math.min(far, Math.max(0, -room.getBoundingClientRect().top));
    row.style.transform = `translateX(${-x}px)`;
  }
  function measure() {
    const on = ok.matches && document.documentElement.dataset.motion !== 'reduce';
    room.classList.toggle('is-walk', on);
    if (!on) { room.style.height = row.style.transform = ''; return; }
    row.scrollLeft = 0;
    far = Math.max(0, row.offsetWidth - document.documentElement.clientWidth);
    room.style.height = `${window.innerHeight + far}px`;
    walk();
  }
  // Tabbing to a picture brings it on stage.
  row.addEventListener('focusin', (e) => {
    if (!room.classList.contains('is-walk') || !e.target.matches(':focus-visible')) return;
    const f = e.target.closest('figure');
    room.querySelector('.room-in').scrollLeft = 0;
    const x = Math.min(far, Math.max(0, f.offsetLeft - (document.documentElement.clientWidth - f.offsetWidth) / 2));
    window.scrollTo({ top: room.getBoundingClientRect().top + window.scrollY + x, behavior: 'auto' });
  });
  window.addEventListener('scroll', walk, { passive: true });
  window.addEventListener('resize', measure);
  // Pinning makes the page longer, so a link to a room below it has to be aimed again.
  let touched = false;
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((t) => window.addEventListener(t, () => { touched = true; }, { once: true, passive: true }));
  const settle = () => {
    measure();
    const at = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    if (at && !touched) at.scrollIntoView({ behavior: 'instant' });
  };
  window.addEventListener('load', settle);
  if (document.fonts) document.fonts.ready.then(settle);
  measure();
})();
