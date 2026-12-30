// 想坐k3去紅場餵鴿子: reading moves the train. At the end there are pigeons; click, and crumbs are thrown there.
(() => {
  const land = document.querySelector('.land12'), end = document.querySelector('.end12'); if (!land || !end) return;
  const far = land.querySelector('.far12'), near = land.querySelector('.near12'), rail = land.querySelector('.rail12'), wheels = [...land.querySelectorAll('.wh12')], sky = document.querySelector('.sky12'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const skies = [[0, [186, 205, 214], [246, 226, 204]], [.2, [176, 202, 216], [248, 232, 196]], [.4, [160, 198, 222], [236, 238, 220]], [.55, [176, 204, 222], [240, 246, 248]], [.78, [190, 204, 220], [238, 238, 240]], [1, [160, 176, 206], [244, 214, 204]]];
  const mix = (p) => { let i = 0; while (i < skies.length - 2 && p > skies[i + 1][0]) i++; const [a, b] = [skies[i], skies[i + 1]], t = Math.min(1, Math.max(0, (p - a[0]) / (b[0] - a[0]))); return [1, 2].map((k) => `rgb(${a[k].map((v, j) => Math.round(v + (b[k][j] - v) * t)).join(' ')})`); };
  let tick = 0, x = 0, goal = 0;
  const place = () => {
    tick = 0; x += (goal - x) * (calm ? 1 : .16); if (Math.abs(goal - x) < .00002) x = goal; const w = innerWidth, nw = near.getBoundingClientRect().width, fw = far.getBoundingClientRect().width, d = x * (nw - w);
    near.style.transform = `translate3d(${-d}px,0,0)`; far.style.transform = `translate3d(${-x * (fw - w)}px,0,0)`; rail.style.transform = `translate3d(${-(d % 48)}px,0,0)`; const a = d / (15 * land.clientHeight / 460) * 57.3; for (const o of wheels) o.setAttribute('transform', `rotate(${(a % 360).toFixed(1)})`);
    const [t, b] = mix(x); sky.style.background = `linear-gradient(${t}, ${b} 72%)`; if (x !== goal) ask();
  };
  const ask = () => { if (!tick) tick = requestAnimationFrame(place); };
  const read = () => { goal = Math.min(1, Math.max(0, scrollY / Math.max(1, end.getBoundingClientRect().top + scrollY - innerHeight))); ask(); };
  addEventListener('scroll', read, { passive: true }); addEventListener('resize', read); read(); x = goal;
  // the pigeons
  const cv = end.querySelector('canvas'), g = cv.getContext('2d'), me = new Image(); me.src = end.dataset.me || document.querySelector('[data-me]').dataset.me;
  const p2 = (d) => new Path2D(d), body = p2('M-44 9L-20 -4Q-6 -16 10 -14Q22 -8 18 6Q8 17 -6 16Q-24 15 -44 9Z'), wing = p2('M-34 7Q-14 -10 6 -6Q4 8 -16 11Z'), bars = p2('M-22 4Q-8 -4 3 -1M-26 7Q-10 3 0 4'), neck = p2('M4 -8Q8 -28 20 -29Q30 -27 27 -17Q22 2 12 5Z'), sheen = p2('M6 -4Q14 2 20 -4Q17 5 12 5Q7 4 6 -4Z'), bill = p2('M27 -23L37 -18L26 -16Z'), up = p2('M-16 -4Q-26 -40 -8 -62Q10 -46 12 -8Z');
  const hues = ['#8E9AAA', '#8E9AAA', '#A7B0BC', '#7C8898', '#D9D3C8', '#6B7686']; let birds = [], crumbs = [], on = false, raf = 0, last = 0, wait = 1.2, m = { a: 1, e: 0, f: 0 };
  const hand = [1262, 632], R = Math.random, size = (y) => .42 + (y - 600) / 300 * 1.2;
  for (let i = 0; i < 40; i++) { const y = 630 + Math.pow(R(), .8) * 240; birds.push({ x: 60 + R() * 1480, y, c: hues[i % hues.length], f: R() < .5 ? -1 : 1, s: calm ? 'walk' : 'away', t: R() * 2.4, k: R() * 6, tx: 0, ty: 0, h: 0 }); }
  const mapIt = () => { const r = end.getBoundingClientRect(), s = Math.max(r.width / 1600, r.height / 900), small = r.width < r.height; m = { a: s, e: (r.width - 1600 * s) / 2, f: r.height - 900 * s }; if (small) m.e = Math.min(0, r.width * .74 - 1180 * s); end.querySelector('svg').setAttribute('viewBox', small ? `${-m.e / s} 0 ${r.width / s} 900` : '0 0 1600 900'); };
  const drop = (cx, cy, n = 5) => { for (let i = 0; i < n; i++) crumbs.push({ x: hand[0], y: hand[1], tx: cx + (R() - .5) * 90, ty: Math.min(885, Math.max(625, cy + (R() - .5) * 26)), t: 0, eaten: 0 }); if (crumbs.length > 60) crumbs.splice(0, crumbs.length - 60); };
  const bird = (b) => {
    const s = size(b.y); g.save(); g.translate(b.x, b.y);
    if (!b.h) { g.globalAlpha = .28; g.fillStyle = '#3E3848'; g.beginPath(); g.ellipse(-2 * s, 0, 28 * s, 4 * s, 0, 0, 7); g.fill(); g.globalAlpha = 1; }
    g.translate(0, -23 * s - b.h); g.scale(s * b.f, s);
    if (!b.h) { const q = b.s === 'walk' && b.go ? Math.sin(b.k * 9) * 6 : 0; g.strokeStyle = '#D9576A'; g.lineWidth = 2.6; g.beginPath(); g.moveTo(-2, 14); g.lineTo(-2 + q, 23); g.moveTo(7, 14); g.lineTo(7 - q, 23); g.stroke(); }
    const flap = b.h ? Math.sin(b.k * 26) : 0; if (b.h) { g.save(); g.scale(1, flap); g.fillStyle = '#5F6B7B'; g.fill(up); g.restore(); }
    g.fillStyle = b.c; g.fill(body); if (!b.h) { g.fillStyle = 'rgba(60,72,88,.55)'; g.fill(wing); g.strokeStyle = '#39424E'; g.lineWidth = 2.6; g.stroke(bars); }
    g.save(); const pk = b.s === 'peck' ? (.5 + .5 * Math.sin(b.k * 11)) * 1.15 : 0; g.translate(10 + (b.go ? Math.sin(b.k * 9) * 2.6 : 0), -4); g.rotate(pk); g.translate(-10, 4); g.fillStyle = '#4D7F7A'; g.fill(neck); g.fillStyle = '#7E5C93'; g.fill(sheen); g.fillStyle = '#D8C3A0'; g.fill(bill); g.fillStyle = '#F08A24'; g.beginPath(); g.arc(21.5, -22, 2.4, 0, 7); g.fill(); g.fillStyle = '#111'; g.beginPath(); g.arc(21.5, -22, 1.1, 0, 7); g.fill(); g.restore();
    if (b.h) { g.save(); g.scale(1, flap); g.fillStyle = b.c; g.fill(up); g.strokeStyle = '#39424E'; g.lineWidth = 2; g.stroke(up); g.restore(); }
    g.restore();
  };
  const go = (b, dt) => {
    b.k += dt; b.t -= dt; b.go = false; const s = size(b.y);
    if (b.s === 'away') { if (b.t > 0) { b.h = 9999; return; } if (b.h >= 9999) { b.h = 520 + R() * 160; b.v = (R() < .5 ? -1 : 1) * (240 + R() * 120); b.ox = b.v * 1.7; b.d = 1.7; b.p = 0; } b.p += dt / b.d; if (b.p >= 1) { b.s = 'walk'; b.h = 0; b.x0 = null; b.t = R(); return; } b.x0 = b.x0 ?? b.x; b.h0 = b.h0 || b.h; const q = 1 - b.p; b.x = b.x0 - b.ox * q * q; b.f = b.ox > 0 ? 1 : -1; b.h = b.h0 * q * q + .01; return; }
    // the nearest crumb that is on the ground
    let best = null, bd = 420 * 420; for (const c of crumbs) if (c.t >= 1 && !c.eaten) { const q = (c.tx - b.x) ** 2 + ((c.ty - b.y) * 3) ** 2; if (q < bd) { bd = q; best = c; } }
    if (best) { const ux = best.tx - 30 * s * Math.sign(best.tx - b.x || 1) - b.x, uy = best.ty - b.y, l = Math.hypot(ux, uy); if (l < 9) { b.f = best.tx > b.x ? 1 : -1; if (b.s !== 'peck') { b.s = 'peck'; b.t = .5 + R() * .5; b.k = 0; } if (b.t < 0) { best.eaten = 1; b.s = 'walk'; b.t = .3; b.tx = 0; } } else { b.s = 'walk'; b.go = true; const v = Math.min(l, 130 * s * dt); b.x += ux / l * v; b.y += uy / l * v; if (Math.abs(ux) > 4) b.f = ux > 0 ? 1 : -1; } return; }
    if (b.t < 0) { const r = R(); b.s = r < .45 ? 'peck' : 'walk'; b.t = .8 + R() * 2.4; b.tx = r < .75 ? 0 : (R() < .5 ? -1 : 1); }
    if (b.s === 'walk' && b.tx) { b.go = true; b.f = b.tx; b.x += b.tx * 34 * s * dt; if (b.x < 40) b.tx = 1; if (b.x > 1560) b.tx = -1; }
  };
  const draw = (now) => {
    raf = 0; const dt = Math.min(.05, last ? (now - last) / 1000 : .016); last = now; const r = end.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1), w = Math.round(r.width * d), h = Math.round(r.height * d); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; mapIt(); }
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, w, h); g.setTransform(m.a * d, 0, 0, m.a * d, m.e * d, m.f * d); g.lineCap = 'round';
    wait -= dt; if (wait < 0) { wait = 3 + R() * 2; drop(760 + R() * 420, 700 + R() * 150); }
    crumbs = crumbs.filter((c) => !c.eaten); g.fillStyle = '#B9702A'; for (const c of crumbs) { c.t = Math.min(1, c.t + dt * 1.7); const q = c.t, x = c.x + (c.tx - c.x) * q, y = c.y + (c.ty - c.y) * q - Math.sin(Math.PI * q) * 60; g.beginPath(); g.arc(x, y, 1.6 + (y - 600) / 300 * 2, 0, 7); g.fill(); }
    let her = false; const paint = () => { her = true; if (me.complete && me.naturalWidth) g.drawImage(me, 1180 - 80 * .84, 790 - 340 * .84, 210 * .84, 360 * .84); };
    for (const b of birds) if (!calm) go(b, dt); birds.sort((a, b) => a.y - b.y); for (const b of birds) { if (!her && b.y > 790) paint(); if (b.h < 9000) bird(b); } if (!her) paint();
    if (on && !calm) raf = requestAnimationFrame(draw); else last = 0;
  };
  me.onload = () => { if (!raf) raf = requestAnimationFrame(draw); };
  new IntersectionObserver((e) => { on = e[0].isIntersecting; if (on && !raf) raf = requestAnimationFrame(draw); }).observe(end);
  end.addEventListener('click', (e) => { const r = end.getBoundingClientRect(); drop((e.clientX - r.left - m.e) / m.a, (e.clientY - r.top - m.f) / m.a, 8); wait = 4; });
  addEventListener('resize', () => { mapIt(); if (!raf) raf = requestAnimationFrame(draw); }); mapIt();
})();
