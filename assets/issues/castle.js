// 静谧城堡: a small lit boat goes down through the rooms with whoever is reading.
(() => {
  const house = document.querySelector('.house7'), boat = document.querySelector('.boat7'), rooms = [...document.querySelectorAll('.room7')]; if (!house) return; const lake = document.querySelector('.lake7');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches; let legs = [], x = 0, y = 0, tx = 0, ty = 0, on = 0, W = 0;
  const measure = () => { W = house.clientWidth; const m = W < 800 ? 26 : 58; legs = rooms.map((r, i) => { const right = i % 2; return { y: r.offsetTop + r.offsetHeight - 40, from: right ? W - m : m, to: right ? m : W - m }; }); legs.push({ y: lake.offsetTop + lake.offsetHeight * .6, from: legs[legs.length - 1].to, to: W * .5 }); aim(); if (!on) { x = tx; y = ty; } draw(); };
  const ease = (t) => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); };
  const aim = () => { const top = house.offsetTop, eye = scrollY - top + innerHeight * .72; let i = legs.findIndex((l) => l.y > eye); if (i < 0) i = legs.length; if (scrollY + innerHeight > top + lake.offsetTop + lake.offsetHeight * .8) i = legs.length; const a = legs[i - 1], b = legs[i];
    if (!a) { tx = b.from; ty = Math.max(-40, Math.min(b.y, eye)); return; }
    const gone = b ? eye - a.y : 1e6, cross = innerHeight * .42, room = b ? b.y - a.y : cross, c = Math.min(cross, room * .7); tx = a.from + (a.to - a.from) * ease(gone / c); ty = a.y + (b && gone > c ? (b.y - a.y) * Math.pow((gone - c) / (room - c), 1.4) : 0); };
  const draw = () => { boat.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`; };
  const step = () => { x += (tx - x) * .11; y += (ty - y) * .16; draw(); if (Math.abs(tx - x) + Math.abs(ty - y) > .4) requestAnimationFrame(step); else on = 0; };
  addEventListener('scroll', () => { aim(); if (calm) { x = tx; y = ty; draw(); } else if (!on) { on = 1; requestAnimationFrame(step); } }, { passive: true });
  addEventListener('resize', measure); addEventListener('load', measure); if (document.fonts) document.fonts.ready.then(measure); new ResizeObserver(measure).observe(house); measure();
  const seen = new IntersectionObserver((all) => all.forEach((e) => e.target.classList.toggle('on7', e.isIntersecting)), { rootMargin: '60px' }); [document.querySelector('.hero7'), ...rooms, lake].forEach((r) => seen.observe(r));
})();
