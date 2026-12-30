// 一簇野火: grass in document space on one fixed canvas. A row catches when it comes up the window, and burns across once.
(() => {
  const cv = document.querySelector('.field9a'); if (!cv) return;
  const g = cv.getContext('2d'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, rnd = ((s) => () => (s = (s * 16807) % 2147483647) / 2147483647)(907), R = (a, b) => a + (b - a) * rnd();
  const paint = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c; };
  const tuft = (cols, n, tall, lean) => paint(200, 240, (x) => { for (let i = 0; i < n; i++) { const a = R(72, 128), h = R(tall * .5, tall), l = R(-.25, .55) * h * lean, w = R(2, 4.6); x.fillStyle = cols[(rnd() * cols.length) | 0]; x.beginPath(); x.moveTo(a - w, 238); x.quadraticCurveTo(a - w * .6 + l * .15, 238 - h * .7, a + l, 238 - h); x.quadraticCurveTo(a + w * .8 + l * .3, 238 - h * .6, a + w, 238); x.fill(); } const m = x.createLinearGradient(0, 238 - tall * .3, 0, 238); m.addColorStop(0, 'rgba(0,0,0,0)'); m.addColorStop(1, '#000'); x.globalCompositeOperation = 'destination-out'; x.fillStyle = m; x.fillRect(0, 238 - tall * .3, 200, tall * .3 + 2); });
  const set = (cols, n, tall, lean) => Array.from({ length: 5 }, () => tuft(cols, n, tall, lean));
  const cold = set(['#2B3E39', '#374C43', '#45594C', '#556450', '#22322F'], 34, 215, .8), warm = set(['#D98A3B', '#F0B45C', '#B5622A', '#FFD489', '#8E4A22'], 34, 215, .8), ash = set(['#0B0A09', '#1B1714', '#29231E', '#100D0B'], 15, 74, 1.2), green = set(['#7FA35A', '#9CBF6A', '#5E8747', '#B9D488', '#6E9650'], 13, 120, .6);
  const puff = ['255,240,190', '255,205,105', '255,150,50', '232,92,28', '160,44,18', '70,40,34'].map((c, i) => paint(64, 64, (x) => { const r = x.createRadialGradient(32, 32, 0, 32, 32, 32); r.addColorStop(0, `rgba(${c},${[.3, .34, .34, .3, .22, .12][i]})`); r.addColorStop(1, `rgba(${c},0)`); x.fillStyle = r; x.fillRect(0, 0, 64, 64); }));
  const halo = paint(256, 256, (x) => { const r = x.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, 'rgba(255,150,60,.5)'); r.addColorStop(.4, 'rgba(220,90,30,.17)'); r.addColorStop(1, 'rgba(220,90,30,0)'); x.fillStyle = r; x.fillRect(0, 0, 256, 256); });
  let W, H, D, hero, rows, shoots, parts = [], wind = .6, push = 0, last = 0, px = null, live = 0;
  const line = (y, k, step) => { const a = []; for (let x = -30; x < W + 40; x += step * R(.7, 1.3)) a.push({ x, y: y + R(-8, 8) * k, k: k * R(.75, 1.15), v: (rnd() * 5) | 0, p: R(0, 6.3) }); return a; };
  const top = (e) => e.getBoundingClientRect().top + scrollY;
  const lay = () => {
    D = Math.min(devicePixelRatio || 1, 1.5); W = document.documentElement.clientWidth; H = innerHeight; cv.width = W * D; cv.height = H * D; const s = Math.min(1, .55 + W / 2600), h = document.querySelector('.hero').offsetHeight;
    hero = { fx: W * (W < 800 ? .5 : .67), fy: h * .9, k: s, back: [...line(h * .77, .3 * s, 13), ...line(h * .82, .44 * s, 19), ...line(h * .885, .62 * s, 26)], front: [...line(h * .965, .82 * s, 36), ...line(h * 1.05, 1.05 * s, 46)] };
    const was = rows || []; rows = [...document.querySelectorAll('.row9a')].map((e, i) => ({ y: top(e) + e.offsetHeight * .8, t: was[i] ? was[i].t : -1, dir: i % 2 ? -1 : 1, g: [...line(top(e) + e.offsetHeight * .72, .52 * s, 24), ...line(top(e) + e.offsetHeight * .82, .68 * s, 32)] }));
    const f = document.querySelector('.after9a'), y = top(f), fh = f.offsetHeight; shoots = { y, h: fh, g: Array.from({ length: 11 }, (_, i) => line(y + fh * (.36 + i * .064), (.3 + i * .075) * s, 34 + i * 6).map((b) => ({ ...b, y: b.y + R(-.03, .03) * fh }))).flat().sort((a, b) => a.y - b.y) };
  };
  const spark = (x, y, k, lift = 1, o = .72) => { if (parts.length < 760) parts.push({ x: x + R(-16, 16) * k, y: y + R(-6, 6) * k, vx: R(-14, 14) * k, vy: -R(150, 400) * k * lift, a: 0, l: R(.45, 1), s: R(26, 54) * k, e: rnd() < .035, o }); };
  const blade = (set, b, y, bend, al = 1, hk = 1) => { g.globalAlpha = al; g.setTransform(D * b.k, 0, -bend * b.k * D, D * b.k * hk, b.x * D, y * D); g.drawImage(set[b.v], -100, -238); };
  const frame = (now) => {
    const dt = Math.min(.05, (now - last) / 1000 || .016), t = now / 1000, S = scrollY; last = now; push *= .95;
    // the wind drops, then leans on it until it is nearly out
    wind = .55 + .32 * Math.sin(t * .7) + .28 * Math.sin(t * 1.9 + 1) + push; const gust = Math.max(0, wind - .75);
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, cv.width, cv.height);
    const sway = (b) => .1 + wind * .3 + Math.sin(t * 2.1 + b.p + b.x * .006) * .07, inHero = S < hero.fy + 260, fl = .86 + .14 * Math.sin(t * 11) * Math.sin(t * 7.3) - gust * .35;
    const glow = (x, y, r, a) => { g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.max(0, a); g.setTransform(D, 0, 0, D, 0, 0); g.drawImage(halo, x - r, y - r * .75, r * 2, r * 1.5); g.globalCompositeOperation = 'source-over'; };
    const patch = (list) => { for (const b of list) { const y = b.y - S; if (y < -10 || y > H + 270) continue; const w = sway(b); blade(cold, b, y, w); const d = Math.hypot(b.x - hero.fx, (b.y - hero.fy) * 1.6) / (430 * hero.k); if (d < 1) blade(warm, b, y, w, (1 - d) * fl); } };
    if (inHero) { glow(hero.fx + 60 * wind, hero.fy - S - 90, 520 * hero.k, .8 * fl); patch(hero.back); for (let i = 0; i < 9; i++) { const u = R(-1, 1); spark(hero.fx + u * 66 * hero.k, hero.fy, 1.5 * hero.k, (1.45 - Math.abs(u) * .7) * (1 - gust * .5), .1); } }
    for (const r of rows) {
      const y = r.y - S; if (r.t < 0 && y < H * .66) r.t = y < -60 || calm ? 9 : 0; if (y < -150 || y > H + 200) { if (r.t >= 0 && y < -150) r.t = 9; continue; }
      if (r.t >= 0 && r.t < 9) r.t += dt / 3.4; const at = r.t < 0 ? -1 : r.t * 1.25, u = (x) => r.dir > 0 ? x / W : 1 - x / W;
      for (const b of r.g) { const f = at - u(b.x), yy = b.y - S, w = sway(b); if (r.t < 0 || f < 0) { blade(cold, b, yy, w); if (r.t >= 0 && f > -.14) blade(warm, b, yy, w, 1 + f / .14); } else if (f < .1) { blade(ash, b, yy, w * .4); blade(warm, b, yy, w, 1 - f / .1, 1 - f * 6); if (rnd() < .42) spark(b.x, b.y - 18, .72 * hero.k, .95); } else blade(ash, b, yy, w * .25); }
      if (at >= 0 && at < 1.1) glow((r.dir > 0 ? at : 1 - at) * W, y - 40, 260 * hero.k, .7);
    }
    if (shoots.y < S + H) for (const b of shoots.g) { const y = b.y - S; if (y < -80 || y > H + 200) continue; blade(ash, b, y, .05); const up = calm ? 1 : Math.max(0, Math.min(1, (H * 1.3 - y) / (H * .5) - (b.p % 1) * .45)); if (up > 0) blade(green, b, y, sway(b) * .35 * up, 1, up * (2 - up)); }
    g.globalCompositeOperation = 'lighter'; parts = parts.filter((p) => (p.a += dt / p.l) < 1);
    for (const p of parts) {
      p.vx += (wind * 330 - p.vx) * dt * (p.e ? 1.6 : 1.1 + p.a * 2); p.x += p.vx * dt; p.y += p.vy * dt * (p.e ? 1.5 : 1); const y = p.y - S; if (y < -60 || y > H + 60) continue;
      if (p.e) { g.globalAlpha = 1 - p.a; g.setTransform(D, 0, 0, D, 0, 0); g.fillStyle = '#FFB861'; g.fillRect(p.x, y, 2.4, 2.4); continue; }
      const z = p.s * (1.1 - p.a * .78); g.globalAlpha = (p.a < .1 ? p.a * 10 : 1 - p.a * .55) * (p.o + (1 - p.o) * Math.min(1, p.a * 1.8)); const n = Math.hypot(p.vx, p.vy) || 1, ux = p.vx / n * D, uy = p.vy / n * D; g.setTransform(-uy, ux, -ux, -uy, p.x * D, y * D); g.drawImage(puff[Math.min(5, Math.max(p.o < .5 ? 1 : 0, (p.a * 6.2) | 0))], -z * .5, -z * 1.7, z, z * 2.7);
    }
    g.globalCompositeOperation = 'source-over'; if (inHero) patch(hero.front); g.globalAlpha = 1;
    if (calm) { if (live++ < 40) requestAnimationFrame(frame); } else requestAnimationFrame(frame);
  };
  addEventListener('pointermove', (e) => { if (px !== null) push = Math.max(-1.3, Math.min(1.1, push + (e.clientX - px) * .004)); px = e.clientX; }, { passive: true });
  let W0 = 0; const again = () => { if (document.documentElement.clientWidth !== W0 || Math.abs(innerHeight - H) > 130) { W0 = document.documentElement.clientWidth; lay(); } }; again(); addEventListener('resize', again); addEventListener('load', lay); document.fonts && document.fonts.ready.then(lay);
  if (calm) addEventListener('scroll', () => { live = 39; requestAnimationFrame(frame); }, { passive: true });
  requestAnimationFrame(frame);
})();
