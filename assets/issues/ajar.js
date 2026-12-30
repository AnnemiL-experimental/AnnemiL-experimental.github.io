// 永远不会对我上锁: every door opens, and there is another room behind it.
(() => {
  const walks = [...document.querySelectorAll('.walk13')]; if (!walks.length) return;
  const root = document.documentElement, ease = (t) => t * t * (3 - 2 * t), clamp = (t) => Math.min(1, Math.max(0, t)); let u = 1, tick = 0;
  const all = walks.map((w) => ({ w, at: '', rooms: [...w.querySelectorAll('.room13')].map((r) => ({ r, leaf: r.querySelector('.leaf13'), sun: r.querySelector('[data-sun]'), petals: [...r.querySelectorAll('[data-petal]')] })) }));
  const size = () => { const w = root.clientWidth, h = innerHeight; u = w < h ? Math.max(w / 1600, h / 1500) : Math.max(w / 1600, h / 900); root.style.setProperty('--u', u + 'px'); for (const a of all) a.at = ''; draw(); };
  const draw = () => {
    tick = 0;
    for (const a of all) {
      const b = a.w.getBoundingClientRect(), h = innerHeight; if (b.bottom < -50 || b.top > h + 50) continue;
      const n = a.rooms.length - 1, p = clamp(-b.top / Math.max(1, b.height - h)) * n, key = p.toFixed(4); if (key === a.at) continue; a.at = key;
      const k = Math.min(n - 1, Math.floor(p)), t = p - k, open = ease(clamp((t - .06) / .4)), so = Math.pow(9.2, ease(clamp((t - .34) / .66))), si = Math.min(1, .46 * so), oy = 110 * u * (1 - (si - .46) / .54);
      a.rooms.forEach((o, i) => {
        const on = i === k || i === k + 1; o.r.style.visibility = on ? 'visible' : 'hidden'; if (!on) return;
        o.r.style.transform = i === k ? `translate(0,${oy - 110 * u * so}px) scale(${so})` : `translate(0,${oy}px) scale(${si})`; if (i === k) o.r.style.visibility = so > 9.1 ? 'hidden' : 'visible';
        o.leaf.style.transform = `perspective(${1000 * u}px) rotateY(${i === k ? open * 84 : 0}deg)`;
        const q = i === k ? .5 + t * .5 : t * .5;
        if (o.sun) { const s = clamp((q - .2) / .66), g = Math.PI * s; o.sun.setAttribute('transform', `translate(${(800 - Math.cos(g) * 330).toFixed(1)} ${(640 - Math.sin(g) * 440).toFixed(1)})`); }
        if (o.petals.length) { const s = ease(clamp((q - .3) / .5)); for (const e of o.petals) e.setAttribute('transform', `rotate(${(e.dataset.petal * (.1 + .9 * s)).toFixed(1)}) scale(${(.72 + .28 * s).toFixed(3)})`); }
      });
    }
  };
  addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(draw); }, { passive: true }); addEventListener('resize', size); size();
  // the snow
  for (const c of document.querySelectorAll('.snow13')) {
    const g = c.getContext('2d'), fl = Array.from({ length: c.dataset.n | 0 }, () => [Math.random(), Math.random(), .4 + Math.random() * .8, Math.random() * 6]); let on = false, raf = 0, last = 0;
    const paint = (now) => {
      raf = 0; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; const w = c.clientWidth, h = c.clientHeight, d = Math.min(2, devicePixelRatio || 1); if (c.width !== Math.round(w * d)) { c.width = Math.round(w * d); c.height = Math.round(h * d); }
      g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = '#fff'; const s = c.dataset.s * u;
      for (const f of fl) { f[1] += dt * f[2] * 60 * u / h; if (f[1] > 1.02) { f[1] = -.02; f[0] = Math.random(); } f[3] += dt; g.globalAlpha = .45 + f[2] * .4; g.beginPath(); g.arc(f[0] * w + Math.sin(f[3]) * 9 * u, f[1] * h, f[2] * s, 0, 7); g.fill(); }
      if (on && !matchMedia('(prefers-reduced-motion: reduce)').matches) raf = requestAnimationFrame(paint);
    };
    new IntersectionObserver((e) => { on = e[0].isIntersecting; if (on && !raf) raf = requestAnimationFrame(paint); }).observe(c);
  }
})();
