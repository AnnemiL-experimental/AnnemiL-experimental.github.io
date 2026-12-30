// 美国秦岭: one long drive. The page's scroll is the distance; every place waits beside the post it belongs to.
(() => {
  const cv = document.querySelector('.drive'); if (!cv) return;
  const g = cv.getContext('2d'), still = matchMedia('(prefers-reduced-motion: reduce)').matches, SPEED = 2.1, A = {}, base = cv.dataset.src;
  const SIZE = { h0: [2000, 900, 0, 1], h1: [2000, 900, 0, 1], h2: [2000, 900], h3: [2000, 900], bank: [2000, 900], bridge: [2000, 900], dig: [2000, 900], glow: [2000, 900, 0, 1], butt: [280, 900], viaduct: [1400, 470], mouth: [900, 900], car: [270, 92], incline: [44, 40], ny: [3200, 760, -20], 'ny-lit': [3200, 760, -20], jam: [1880, 96, -4], 'jam-lit': [1880, 96, -4], yale: [2100, 640, 100], 'yale-lit': [2100, 640, 100], pit: [3600, 720, 40], 'pit-lit': [3600, 720, 40], home: [960, 360, 380], 'home-lit': [960, 360, 380] };
  let turn, lift = 0, W, H, k, dpr, at = {}, end = 1, ready = false, asked = false, stars;
  const clamp = (x) => Math.max(0, Math.min(1, x)), ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
  const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
  // top of the sky, its foot, and how much of what colour lies over the land
  const SKY = [[[150, 200, 220], [244, 236, 212], [255, 255, 255, 0]], [[112, 122, 168], [250, 178, 112], [196, 92, 66, .3]], [[34, 42, 88], [176, 104, 118], [34, 34, 88, .56]], [[7, 11, 30], [30, 42, 84], [8, 14, 42, .74]]];

  const measure = () => {
    W = innerWidth; H = innerHeight; k = H / 900; dpr = Math.min(devicePixelRatio || 1, 1.6);
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    const mid = (id) => { const e = document.getElementById(id); if (!e) return 0; const b = e.getBoundingClientRect(); return (b.top + scrollY + Math.min(b.height, H) / 2 - H / 2) * SPEED; };
    const gap = (a, b) => (mid(a) + mid(b)) / 2;
    end = (document.documentElement.scrollHeight - H) * SPEED;
    turn = document.querySelector('.turn'); at = { t1: gap('t0605-1305', 't0608-2123'), t2: gap('t0614-2016', 't0621-2049'), ny: mid('t0622-1800'), yale: mid('t0623-1915'), t3: mid('t0624-1910') - 1700, pit: mid('t0624-1910') + 900, cmu: mid('t0621-2049') };
    draw();
  };
  const load = () => {
    // paint each strip once, at the size it is shown
    const s = Math.min(1.6, k * dpr);
    return Promise.all(Object.entries(SIZE).map(([n, [w, h, y = 0, soft]]) => new Promise((done) => { const im = new Image(); im.onload = () => { const q = soft ? s * .7 : s, c = document.createElement('canvas'); c.width = Math.round(w * q); c.height = Math.round(h * q); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); A[n] = { c, w, h, y }; done(); }; im.onerror = done; im.src = `${base}${n}.svg`; })));
  };
  const put = (n, x, s = 1, y = null, flip = false) => { const a = A[n]; if (!a) return; const w = a.w * s, V = W / k; if (x > V || x + w < 0) return; const yy = y ?? a.y; if (flip) { g.save(); g.translate(x + w, 0); g.scale(-1, 1); g.drawImage(a.c, 0, yy, w, a.h * s); g.restore(); } else g.drawImage(a.c, x, yy, w, a.h * s); };
  const tile = (n, off, from = 0, to = W / k) => {
    from = Math.max(0, from); to = Math.min(W / k, to); if (to <= from) return;
    g.save(); g.beginPath(); g.rect(from, -20, to - from, 940); g.clip();
    // edges on whole pixels, so two strips meet without a seam
    const a = A[n], z = k * dpr, on = (x) => Math.round(x * z) / z; if (a) for (let x = -(((off % 2000) + 2000) % 2000); x < to; x += 2000) if (x + 2000 > from) g.drawImage(a.c, on(x), a.y, on(x + 2000) - on(x), a.h);
    g.restore();
  };

  // everywhere but the mountains with tunnels in them: they hide the towns' lights
  const outside = (inside, V) => { g.beginPath(); inside.forEach(([a, b]) => { if (b < 0 || a > V) return; const up = (x) => 686 - 760 * (Math.max(0, x) / 780) ** .72; g.rect(0, -20, V, 940); g.moveTo(a + 120, 940); for (let x = 0; x <= 780; x += 20) g.lineTo(a + 120 + x, up(x)); for (let x = 780; x >= 0; x -= 20) g.lineTo(b - 120 - x, up(x)); g.lineTo(b - 120, 940); g.closePath(); g.clip('evenodd'); g.beginPath(); }); };

  function draw() {
    if (!ready) return;
    const d = scrollY * SPEED, V = W / k, c = V / 2, me = Math.min(V * .07, 110), beat = still ? 0 : Math.sin(d / 26) * 1.1;
    // how late it is, 0 to 3
    const late = d < at.ny ? ease((d - at.cmu) / (at.ny - at.cmu || 1)) : d < at.yale ? 1 + ease((d - at.ny) / (at.yale - at.ny || 1)) * .9 : 1.9 + 1.1 * ease((d - at.yale) / ((at.t3 - at.yale) || 1));
    const i = Math.min(2, Math.floor(late)), f = late - i, top = mix(SKY[i][0], SKY[i + 1][0], f), foot = mix(SKY[i][1], SKY[i + 1][1], f), over = mix(SKY[i][2], SKY[i + 1][2], f), lamps = clamp((late - .75) * 1.1);
    const town = Math.max(ease(1 - (Math.abs(d - at.ny) - 1500) / 1500), ease(1 - (Math.abs(d - at.yale) - 1300) / 1500)), hills = 1 - town;
    const X = (D, p, w) => c - w / 2 + (D - d) * p;
    const ways = [[at.t1, 3000], [at.t2, 3000], [at.t3, 3000]], inside = ways.map(([m, l]) => [m - l / 2 - d + c, m + l / 2 - d + c]);
    const near = hills * ease((Math.abs(d - at.pit) - 1900) / 1400), hidden = inside.some(([a, b]) => a + 820 < 0 && b - 820 > V);
    g.setTransform(dpr * k, 0, 0, dpr * k, 0, 0); g.clearRect(0, 0, V, 900);
    if (!hidden) {
      g.globalAlpha = 1 - town * .92; tile('h0', d * .04 + 300);
      g.globalAlpha = 1 - town; tile('h1', d * .1 + 520); put('viaduct', X(1500, .16, 1400) + 260, .8, 330); g.globalAlpha = 1;
      put('ny', X(at.ny + 700, .34, 3200)); put('yale', X(at.yale + 900, .42, 2100));
      const pit = X(at.pit, .46, 3600); 
      g.globalAlpha = hills * ease((Math.abs(d - at.pit) - 1500) / 1600); tile('h2', d * .22 + 760); g.globalAlpha = 1;
      const gone = ease((end - d - 700) / 900); g.globalAlpha = gone; put('pit', pit); g.globalAlpha = 1;
      if (pit < V && pit > -2000) { const y = 520 + Math.sin(d / 520) * 170; put('incline', pit + 905 + (y - 330) * .62 - 22, 1, y - 24); }
      g.globalAlpha = near; tile('h3', d * .5); g.globalAlpha = 1;
      // solid ground, and the tall bridges between
      const spans = [[700, at.t1 - 900], [at.t1 + 1700, at.t2 - 900], [at.t3 - 3600, at.t3 - 900]].map(([a, b]) => [a - d + c, b - d + c]).filter(([a, b]) => b - a > 600);
      let from = 0; spans.forEach(([a, b]) => { tile('bank', d, from, a); tile('bridge', d, a, b); { const l = g.createLinearGradient(0, 800, 0, 900); l.addColorStop(0, 'rgba(234,241,234,0)'); l.addColorStop(1, 'rgba(234,241,234,.95)'); g.fillStyle = l; g.fillRect(a, 800, b - a, 100); } put('butt', a - 2); put('butt', b - 278, 1, null, true); from = Math.max(from, b); }); tile('bank', d, from, V);
      put('home', end + c + 20 - d - (V < 700 ? 330 : 180), 1, 366);
    }
    inside.forEach(([a, b]) => { tile('dig', -a, a + 890, b - 890); put('mouth', a); put('mouth', b - 900, 1, null, true); g.fillStyle = '#F2C541'; for (let x = 20 - (((d) % 125) + 125) % 125; x < V; x += 125) if (x > a + 190 && x + 60 < b - 190) g.fillRect(x, 725, 60, 3.6); });
    // the evening falls on the land, not on the sky
    g.globalCompositeOperation = 'source-atop'; g.fillStyle = `rgba(${over.slice(0, 3).map(Math.round)},${over[3].toFixed(3)})`; g.fillRect(0, 0, V, 900);
    // the queue in Manhattan hardly moves
    const q = X(at.ny + 300, .55, 1880); g.globalCompositeOperation = 'source-over'; put('jam', q, .82, 632);
    if (lamps > 0) { g.globalAlpha = lamps; put('jam-lit', q, .82, 632); if (!hidden) { g.save(); outside(inside, V); g.globalAlpha = lamps * town ** 1.6; put('ny-lit', X(at.ny + 700, .34, 3200)); put('yale-lit', X(at.yale + 900, .42, 2100)); g.globalAlpha = lamps * (1 - near) * ease((end - d - 700) / 900); put('pit-lit', X(at.pit, .46, 3600)); g.restore(); } g.globalAlpha = 1; }
    inside.forEach(([a, b]) => tile('glow', -a, a + 200, b - 200));
    const dark = inside.some(([a, b]) => a + 180 < me + 240 && b - 180 > me + 40), done = ease((d - end + 260) / 200), beams = Math.max(dark ? 1 : 0, clamp(late - 1.2)) * (1 - done);
    if (late > 2) { g.globalAlpha = clamp(late - 2); put('home-lit', end + c + 20 - d - (V < 700 ? 330 : 180), 1, 366); g.globalAlpha = 1; }
    if (beams > 0) { const l = g.createLinearGradient(me + 222, 0, me + 620, 0); l.addColorStop(0, `rgba(255,240,186,${.62 * beams})`); l.addColorStop(1, 'rgba(255,240,186,0)'); g.fillStyle = l; g.beginPath(); g.moveTo(me + 222, 696); g.lineTo(me + 620, 662); g.lineTo(me + 620, 752); g.lineTo(me + 222, 706); g.fill(); }
    g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.ellipse(me + 118, 736, 112, 6, 0, 0, 7); g.fill();
    put('car', me, .9, 654 + beat);
    // and the sky goes in behind everything
    g.globalCompositeOperation = 'destination-over';
    if (late > 1.8) { g.fillStyle = `rgba(255,248,226,${clamp((late - 1.8) * .9)})`; stars.forEach(([x, y, r]) => { g.beginPath(); g.arc(x * V, y * 420, r, 0, 7); g.fill(); }); }
    const s = g.createLinearGradient(0, 0, 0, 640); s.addColorStop(0, `rgb(${top.map(Math.round)})`); s.addColorStop(1, `rgb(${foot.map(Math.round)})`); g.fillStyle = s; g.fillRect(0, 0, V, 900);
    g.globalCompositeOperation = 'source-over';
  }
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; stars = Array.from({ length: 120 }, () => [rnd(), rnd() ** 1.4, .6 + rnd() * 1.3]);
  const rise = () => { const b = turn.getBoundingClientRect().top, n = Math.max(0, Math.min(H * .3, H * .865 - b)); if (n !== lift) { lift = n; cv.style.transform = n ? `translateY(${-n.toFixed(1)}px)` : ''; } };
  const ask = () => { if (!asked) { asked = true; requestAnimationFrame(() => { asked = false; draw(); rise(); }); } };
  measure(); load().then(() => { ready = true; draw(); cv.classList.add('on'); });
  addEventListener('scroll', ask, { passive: true });
  let w0 = innerWidth, h0 = innerHeight, t; const again = () => { clearTimeout(t); t = setTimeout(() => { const big = Math.abs(innerHeight - h0) > 160 || innerWidth !== w0; w0 = innerWidth; h0 = innerHeight; measure(); if (big) load().then(draw); }, 160); };
  addEventListener('resize', again); new ResizeObserver(again).observe(document.querySelector('main'));
})();
