// safe or study: choose a word and he goes in to fetch it; the charm then hangs beside the page and swings as you walk down.
(() => {
  const top = document.querySelector('.top10'); if (!top) return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, foot = document.querySelector('.foot10'), hang = document.querySelector('.hang10'); let busy = 0, a = 0, v = 0, y0 = scrollY, on = 0;
  const ask = (w) => { if (busy) return; busy = 1; document.body.classList.toggle('study10', w === 'study'); top.classList.remove('got10', 'go10'); void top.getBoundingClientRect(); top.classList.add('go10'); setTimeout(() => { top.classList.add('got10'); top.classList.remove('go10'); busy = 0; }, calm ? 10 : 6400); };
  top.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => ask(b.dataset.w)));
  new IntersectionObserver((e) => foot.classList.toggle('rest10', !e[0].isIntersecting)).observe(foot);
  new IntersectionObserver((e) => top.classList.toggle('far10', !e[0].isIntersecting)).observe(top);
  const tick = () => { const d = scrollY - y0; y0 = scrollY; v += Math.max(-1.6, Math.min(1.6, d * .022)) - a * .011; v *= .975; a = Math.max(-34, Math.min(34, a + v)); hang.style.setProperty('--a', a.toFixed(2) + 'deg');
    const r = foot.getBoundingClientRect(); if (r.top < innerHeight) foot.style.setProperty('--go', Math.max(0, Math.min(1, (innerHeight - r.top) / (r.height + innerHeight * .1))).toFixed(4));
    if (Math.abs(a) + Math.abs(v) > .03 || d) requestAnimationFrame(tick); else on = 0; };
  const wake = () => { if (!on) { on = 1; requestAnimationFrame(tick); } }; if (calm) foot.style.setProperty('--go', .9); else { addEventListener('scroll', wake, { passive: true }); wake(); }
})();
