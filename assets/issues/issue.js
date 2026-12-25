(() => {
  const $$ = (s, r = document) => [...r.querySelectorAll(s)], body = document.body;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Watches: the one in 2025 runs more than an hour slow.
  const slow = body.classList.contains('i-moon') ? 64 : 0;
  const tick = () => $$('.watch').forEach((w) => {
    const d = new Date(Date.now() - slow * 60000), s = d.getSeconds(), m = d.getMinutes() + s / 60, h = d.getHours() % 12 + m / 60;
    const fixed = w.classList.contains('still');
    [['h', fixed ? 305 : h * 30], ['m', fixed ? 55 : m * 6], ['s', fixed ? 210 : s * 6]].forEach(([k, a]) => w.querySelector('.' + k).setAttribute('transform', `rotate(${a})`));
  });
  if ($$('.watch').length) { tick(); setInterval(tick, 1000); }

  const top = (el) => el.getBoundingClientRect().top;
  const marks = {
    'i-watch': () => { body.classList.toggle('scrolled', scrollY > innerHeight * .8); body.classList.toggle('after', top(document.getElementById('t0404-0616')) < innerHeight * .75); },
    'i-moon': () => body.classList.toggle('darkpage', top(document.getElementById('m11')) < 0),
    'i-bed': () => body.classList.toggle('covered', top(document.getElementById('t1121-0138')) < innerHeight * .5),
  };
  marks['i-maze'] = () => { const s = document.querySelector('.stack'), e = document.querySelector('.posts').getBoundingClientRect(); s.style.setProperty('--t', Math.max(0, Math.min(1, (innerHeight * .6 - e.top) / e.height)).toFixed(4)); };
  const frac = () => Math.max(0, Math.min(1, scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight)));
  marks['i-road'] = () => body.style.setProperty('--t', frac().toFixed(5));

  // The noodle: it swings to the empty side of every post and is pulled longer as you scroll.
  if (body.classList.contains('i-dough')) {
    const run = document.querySelector('.run'), svg = document.querySelector('.noodle'), ps = $$('path', svg); let L = 0, Y = [];
    const lay = () => {
      const o = run.getBoundingClientRect(), W = o.width, small = W < 800, B = document.querySelector('.bowl').getBoundingClientRect();
      svg.setAttribute('viewBox', `0 0 ${W} ${o.height}`); svg.style.height = o.height + 'px';
      const p = [[W / 2, -4]], e = document.querySelector('.epi p').getBoundingClientRect();
      if (small) p.push([26, e.top - o.top - 12], [26, e.bottom - o.top]); else p.push([W * .7, e.top - o.top], [W * .7, e.bottom - o.top]);
      $$('.post').forEach((a, i) => {
        const r = a.getBoundingClientRect(), t = r.top - o.top, h = r.height;
        const wob = Math.sin(i * 2.4) * (small ? 4 : W * .035);
        const x = small ? (i % 2 ? 17 : 34) : (a.classList.contains('l') ? (r.right - o.left + W) / 2 : (r.left - o.left) / 2) + wob;
        p.push([x, t + 6]); const n = Math.max(1, Math.floor(h / 330));
        if (h > 90) for (let k = 1; k <= n; k++) p.push([x + (k % 2 ? 1 : -1) * (small ? 5 : W * .03), t + h * k / (n + 1)]);
        p.push([x, t + h - 6]);
      });
      p.push([W / 2, B.top - o.top + B.height * .3]);
      let d = `M${p[0]}`; for (let i = 1; i < p.length; i++) { const [a, b] = p[i - 1], [c, e2] = p[i], k = Math.max(20, (e2 - b) * (Math.abs(c - a) > 110 ? .95 : .5)); d += `C${a} ${b + k} ${c} ${e2 - k} ${c} ${e2}`; }
      ps.forEach((x) => x.setAttribute('d', d)); L = ps[0].getTotalLength();
      Y = Array.from({ length: 601 }, (_, i) => ps[0].getPointAtLength(L * i / 600).y);
      ps.forEach((x) => x.style.strokeDasharray = `${L} ${L}`); pull();
    };
    const pull = () => {
      const y = innerHeight * .72 - run.getBoundingClientRect().top; let i = Y.findIndex((v) => v > y); if (i < 0) i = 600; if (frac() > .995) i = 600;
      const a = Y[i - 1] ?? 0, f = i && i < 600 ? (i - 1 + (y - a) / Math.max(1, Y[i] - a)) / 600 : i / 600;
      ps.forEach((x) => x.style.strokeDashoffset = still ? 0 : L * (1 - Math.max(0, f)));
    };
    marks['i-dough'] = pull; new ResizeObserver(lay).observe(run); document.fonts.ready.then(lay);
  }

  // Lilies: painted here stroke by stroke, the same painting every time.
  const paint = (cv, w, h, from = 0, whole = w) => {
    const r = Math.min(devicePixelRatio || 1, 1.5), g = cv.getContext('2d'); cv.width = w * r; cv.height = h * r; g.scale(r, r); g.translate(-from * whole, 0);
    let s = 1914; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, u = h / 560, x0 = from * whole - 40, x1 = from * whole + w + 40;
    const hash = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
    const noise = (x, y) => { const a = Math.floor(x), b = Math.floor(y), f = x - a, k = y - b, p = f * f * (3 - 2 * f), q = k * k * (3 - 2 * k); return (hash(a, b) * (1 - p) + hash(a + 1, b) * p) * (1 - q) + (hash(a, b + 1) * (1 - p) + hash(a + 1, b + 1) * p) * q; };
    const fbm = (x, y) => noise(x, y) * .55 + noise(x * 2.1 + 7, y * 2.1) * .3 + noise(x * 4.3, y * 4.3 + 3) * .15;
    const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * Math.max(0, Math.min(1, t)));
    const ink = (c, a, j = 16) => { const k = (R() - .5) * 2 * j; return `rgba(${c.map((v) => Math.round(v + k + (R() - .5) * 10)).join()},${a})`; };
    g.fillStyle = '#35527F'; g.fillRect(x0, 0, x1 - x0, h); g.lineCap = 'round';
    const cloud = (X, y) => { const t = X / whole; return fbm(X / (250 * u), y / (170 * u)) + .24 * Math.exp(-(((t - .52) / .2) ** 2)) - .16 * (y / h) - .1; };
    // First broad soft washes, then the water, then the light lying on it.
    const water = (x, y, n, e, d) => { const t = x / whole; let c = mix([32, 74, 84], [52, 86, 156], t * 3 + n * 1.3 - .6); c = mix(c, [98, 128, 120], (t - .66) * 4.4); c = mix(c, [118, 106, 176], (n - .52) * 5); if (e > .8) c = mix(c, [72, 164, 172], .7); if (e < .14) c = mix(c, [18, 42, 62], .7); return c; };
    const light = (n, d, e) => { const c = mix(mix([214, 150, 180], [240, 186, 154], n * 1.8 - .3), [248, 224, 172], d * d); return e > .82 ? [170, 164, 212] : c; };
    const pass = (gap, long, thick, a0, a1, kind) => {
      for (let i = 0, N = Math.round(whole * h / (gap * u * u)); i < N; i++) {
        const x = R() * whole, y = R() * h, a = R(), b = R(), c = R(), d = R(), e = R(), v = R();
        if (x < x0 || x > x1) { R(); R(); R(); R(); continue; }
        const n = fbm(x / (150 * u) + 40, y / (90 * u)), edge = cloud(x, y) + (v - .5) * (kind ? .1 : .16), lit = edge > .55;
        if (kind === 2 && !lit) { R(); R(); R(); R(); continue; }
        const flat = v * .7 + .12 > y / h, len = (.5 + a) * long * u, col = lit ? light(n, d, e) : water(x, y, n, e, d);
        const ang = lit ? (kind === 2 ? d * 6.3 : (d - .5) * 1.6) : flat ? (d - .5) * .45 : Math.PI / 2 + (d - .5) * .8 + (n - .5) * 2;
        const dx = Math.cos(ang) * len / 2, dy = Math.sin(ang) * len / 2, k = (e - .5) * (lit && kind === 2 ? 2.4 : .6);
        g.strokeStyle = ink(col, a0 + c * (a1 - a0), lit ? 12 : 18); g.lineWidth = (.5 + b) * thick * u;
        g.beginPath(); g.moveTo(x - dx, y - dy); g.quadraticCurveTo(x - dy * k, y + dx * k, x + dx, y + dy); g.stroke();
      }
    };
    pass(260, 46, 22, .25, .5, 0); pass(120, 24, 8, .25, .6, 1); pass(70, 15, 3, .3, .75, 1); pass(190, 26, 2.6, .5, .85, 2);
    s = 77;
    for (let k = 0; k < 24; k++) {
      const t0 = (k + R()) / 24, y0 = (.14 + R() * .76) * h, m = 7 + Math.floor(R() * 12);
      for (let i = 0; i < m; i++) {
        const x = t0 * whole + (R() - .5) * 330 * u, y = Math.max(16 * u, Math.min(h - 14 * u, y0 + (R() - .5) * 96 * u)), rx = (11 + 27 * y / h) * u * (.75 + R() * .5), ry = rx * (.24 + .16 * y / h), warm = R(), fl = R();
        g.fillStyle = ink([46, 104, 98], .5); g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill();
        for (let q2 = 0; q2 < 5; q2++) { const a = R() * 6.3; g.strokeStyle = ink(warm > .82 ? [196, 170, 190] : [142, 204, 182], .5 + R() * .4, 24); g.lineWidth = (1.4 + R() * 2.8) * u; g.beginPath(); g.ellipse(x + (R() - .5) * 4 * u, y + (R() - .5) * 3 * u, rx * (.7 + R() * .35), ry * (.6 + R() * .5), (R() - .5) * .12, a, a + 1.4 + R() * 2.6); g.stroke(); }
        if (fl > .84) {
          const z = (5 + 11 * y / h) * u, red = R() > .45;
          for (let q3 = -4; q3 <= 4; q3++) { const a = -Math.PI / 2 + q3 * .34 + (R() - .5) * .16; g.strokeStyle = ink(red ? [232, 112, 144] : [252, 236, 236], .92, 14); g.lineWidth = z * .42; g.beginPath(); g.moveTo(x, y - ry * .3); g.lineTo(x + Math.cos(a) * z * 1.25, y - ry * .3 + Math.sin(a) * z); g.stroke(); }
          g.fillStyle = '#F7D46A'; g.beginPath(); g.arc(x, y - ry * .3 - z * .3, z * .26, 0, 7); g.fill();
        }
      }
    }
  };
  const big = document.querySelector('.lilies');
  if (big) {
    const walk = document.querySelector('.walk'), strip = document.querySelector('.strip'), room = document.querySelector('.room'); let far = 0, sw = 0;
    const lay = () => { if (sw === innerWidth) return; sw = innerWidth; const h = big.clientHeight, w = Math.round(h * 4.5); big.style.width = w + 'px'; paint(big, w, h); far = strip.scrollWidth - innerWidth; walk.style.height = far + room.clientHeight + 'px'; step(); };
    const step = () => strip.style.transform = `translateX(${-Math.max(0, Math.min(far, -top(walk)))}px)`;
    marks['i-lily'] = step; lay(); addEventListener('resize', lay);
    // A touch on the water makes a ring.
    big.addEventListener('pointerdown', (e) => { const o = big.getBoundingClientRect(), i = document.createElement('i'); i.className = 'ring'; i.style.left = big.offsetLeft + e.clientX - o.left + 'px'; i.style.top = big.offsetTop + e.clientY - o.top + 'px'; strip.append(i); setTimeout(() => i.remove(), 4000); });
  }
  const others = $$('[data-lilies]:not(.lilies)');
  if (others.length) { const eye = new IntersectionObserver((es) => es.forEach((e) => { if (!e.isIntersecting) return; eye.unobserve(e.target); const c = e.target, w = c.clientWidth, h = c.clientHeight; paint(c, w, h, +c.dataset.from, Math.max(h * 4.5, w * 2.6)); }), { rootMargin: '400px' }); others.forEach((c) => eye.observe(c)); }

  // Li 42: paw prints come down the page behind her; touch her and the tail becomes a propeller.
  if (body.classList.contains('i-dog')) {
    const box = document.querySelector('.prints'); let paws = [];
    const PAW = '<svg viewBox="-30 -34 60 62"><path d="M0-2C12-2 21 9 18 18C15 27 6 22 0 22S-15 27-18 18C-21 9-12-2 0-2Z"/><ellipse cx="-20" cy="-6" rx="6.4" ry="9" transform="rotate(-24 -20 -6)"/><ellipse cx="-8" cy="-20" rx="6.8" ry="10" transform="rotate(-7 -8 -20)"/><ellipse cx="8" cy="-20" rx="6.8" ry="10" transform="rotate(7 8 -20)"/><ellipse cx="20" cy="-6" rx="6.4" ry="9" transform="rotate(24 20 -6)"/></svg>';
    const lay = () => {
      const w = box.clientWidth, h = box.clientHeight, small = innerWidth < 800, step = small ? 74 : 92; let html = ''; paws = [];
      const at = (y) => w * (.5 + (small ? .12 : .3) * Math.sin(y / (small ? 330 : 520)) + .14 * Math.sin(y / 210 + 1));
      for (let y = 40, k = 0; y < h - 60; y += step, k++) {
        const a = Math.atan2(at(y + 12) - at(y - 12), 24), s = k % 2 ? 1 : -1, off = small ? 8 : 25;
        paws.push(y); html += `<i style="left:${(at(y) + Math.cos(a) * s * off).toFixed(0)}px;top:${y}px;rotate:${(180 - a * 57.3 + s * 6).toFixed(0)}deg">${PAW}</i>`;
      }
      box.innerHTML = html; step2();
    };
    const step2 = () => { const y = innerHeight * .74 - top(box), k = box.children; for (let i = 0; i < k.length; i++) k[i].classList.toggle('on', paws[i] < y); };
    marks['i-dog'] = step2; lay(); let H = 0; new ResizeObserver(() => { if (Math.abs(box.clientHeight - H) > 4) { H = box.clientHeight; lay(); } }).observe(box.parentElement);
    $$('.dog').forEach((d) => d.addEventListener('click', () => d.classList.toggle('spin')));
  }

  // Rain on the asphalt. It comes down properly once they say it is raining.
  const wet = document.querySelector('.rain');
  if (wet) {
    const g = wet.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), hue = ['#FF5C6C', '#FFB45C', '#F5EE7A', '#67E0B0', '#6CB6FF', '#B48CFF']; let W, H, rings = [], hard = 0, trail = [];
    const size = () => { W = innerWidth; H = innerHeight; wet.width = W * r; wet.height = H * r; }; size(); addEventListener('resize', size);
    marks['i-rain'] = () => { hard = top(document.getElementById('t0812-1735')) < innerHeight * .8 ? 1 : 0; };
    const drop = (x = Math.random() * W, y = Math.random() * H, m = 18 + Math.random() * 46) => rings.push({ x, y, m, t: 0 });
    const draw = (dt) => {
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H);
      rings = rings.filter((o) => (o.t += dt * .9) < 1);
      for (const o of rings) for (const k of [0, .3]) { const q = o.t - k; if (q <= 0) continue; g.globalAlpha = (1 - q) * .55; g.strokeStyle = '#A9BAC6'; g.lineWidth = 1.4; g.beginPath(); g.ellipse(o.x, o.y, o.m * q, o.m * q * .42, 0, 0, 7); g.stroke(); }
      if (hard) { g.globalAlpha = .3; g.strokeStyle = '#C6D3DC'; g.lineWidth = 1; g.beginPath(); for (let i = 0; i < W / 16; i++) { const x = Math.random() * W, y = Math.random() * H; g.moveTo(x, y); g.lineTo(x - 5, y + 30); } g.stroke(); }
      trail = trail.filter((p) => (p.t += dt * .7) < 1); g.lineCap = 'round';
      for (let i = 1; i < trail.length; i++) { const a = trail[i - 1], b = trail[i]; if (b.cut) continue; hue.forEach((c, k) => { g.globalAlpha = (1 - b.t) * .5; g.strokeStyle = c; g.lineWidth = 3; g.beginPath(); g.moveTo(a.x, a.y + k * 3); g.lineTo(b.x, b.y + k * 3); g.stroke(); }); }
      g.globalAlpha = 1;
    };
    addEventListener('pointermove', (e) => { const l = trail[trail.length - 1]; trail.push({ x: e.clientX, y: e.clientY, t: 0, cut: !l || Math.hypot(l.x - e.clientX, l.y - e.clientY) > 160 }); if (Math.random() < .12) drop(e.clientX, e.clientY, 50); }, { passive: true });
    let then = 0; const run = (ms) => { const dt = Math.min(.05, (ms - then) / 1000); then = ms; if (Math.random() < dt * (hard ? 46 : 9)) drop(); draw(dt); requestAnimationFrame(run); };
    if (still) { for (let i = 0; i < 14; i++) { drop(); rings[i].t = .2 + Math.random() * .5; } draw(0); } else requestAnimationFrame(run);
    const eye = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && e.target.classList.add('cut')), { threshold: .5 }); $$('.swish').forEach((x) => eye.observe(x));
  }

  // A cup of your own.
  const blank = document.querySelector('.blank canvas');
  if (blank) {
    const g = blank.getContext('2d'), pens = $$('.pens button:not(.new)'); let ink = '#17130F', on = null; blank.width = 800; blank.height = 640; g.lineCap = g.lineJoin = 'round';
    const at = (e) => { const o = blank.getBoundingClientRect(); return [(e.clientX - o.left) / o.width * 800, (e.clientY - o.top) / o.height * 640]; };
    const go = (p) => { g.strokeStyle = ink; g.lineWidth = 15; g.beginPath(); g.moveTo(...on); g.lineTo(...p); g.stroke(); on = p; };
    blank.addEventListener('pointerdown', (e) => { blank.setPointerCapture(e.pointerId); on = at(e); go([on[0] + .1, on[1]]); });
    blank.addEventListener('pointermove', (e) => { if (on) go(at(e)); });
    ['pointerup', 'pointercancel'].forEach((t) => blank.addEventListener(t, () => { on = null; }));
    pens.forEach((b) => b.addEventListener('click', () => { ink = b.style.getPropertyValue('--c'); pens.forEach((x) => x.setAttribute('aria-pressed', x === b)); }));
    document.querySelector('.new').addEventListener('click', () => g.clearRect(0, 0, 800, 640));
  }

  const mark = marks[body.className.split(' ')[0]];
  if (mark) { mark(); addEventListener('scroll', mark, { passive: true }); }

  // Leaves going past the moon.
  const c = document.querySelector('.fall');
  if (c) {
    const g = c.getContext('2d');
    const shape = new Path2D('M0-104 L10-80 24-86 19-58 17-40 Q18-34 24-39 L38-54 43-74 54-66 88-70 78-50 92-38 66-24 46-14 Q41-9 48-8 L64-4 82 6 62 14 48 28 26 20 Q8 18 3 26 L5 60 Q8 82 18 100 L12 103 Q1 84 -1 60 L-3 26 Q-8 18 -26 20 L-48 28 -62 14 -82 6 -64-4 -48-8 Q-41-9 -46-14 L-66-24 -92-38 -78-50 -88-70 -54-66 -43-74 -38-54 -24-39 Q-18-34 -17-40 L-19-58 -24-86 -10-80Z');
    const vein = new Path2D('M0 24V-84M0 22L62-52M0 22L-62-52M0 23L56 6M0 23L-56 6');
    const inks = [['#B4301F', '#741A12'], ['#D56A27', '#8E3D12'], ['#E2A03A', '#A4641A'], ['#EBCB92', '#B58A4E'], ['#6A1F2B', '#3D0F18']];
    let W, H, r = devicePixelRatio || 1;
    const size = () => { W = innerWidth; H = innerHeight; c.width = W * r; c.height = H * r; };
    size();
    const R = Math.random, n = W < 800 ? 7 : 13;
    const leaves = Array.from({ length: n }, (_, i) => ({ x: .42 + R() * .6, y: (i + R()) / n * 1.2 - .1, s: .16 + R() * .26, a: R() * 6.3, va: (R() - .5) * .5, v: .022 + R() * .03, p: R() * 6.3, f: R() * 6.3, k: i % 5 }));
    const draw = (t) => {
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H);
      for (const l of leaves) {
        g.save(); g.translate((l.x + Math.sin(t * .45 + l.p) * .035) * W, l.y * H); g.rotate(l.a + Math.sin(t * .7 + l.p) * .5);
        g.scale(l.s, l.s * (.62 + .38 * Math.cos(t * .8 + l.f)));
        g.fillStyle = inks[l.k][0]; g.fill(shape); g.strokeStyle = inks[l.k][1]; g.lineWidth = 2.4; g.stroke(vein); g.restore();
      }
    };
    let then = 0;
    const run = (ms) => {
      const t = ms / 1000, dt = Math.min(.05, t - then); then = t;
      for (const l of leaves) { l.y += l.v * dt; l.x -= .006 * dt; l.a += l.va * dt; if (l.y > 1.1) { l.y = -.1; l.x = .42 + R() * .6; } }
      draw(t); requestAnimationFrame(run);
    };
    still ? draw(0) : requestAnimationFrame(run);
    addEventListener('resize', () => { size(); if (still) draw(0); });
  }

  // The mouse: it always goes on, and the pencil line behind it is rubbed out.
  const z = document.querySelector('.maze');
  if (z) {
    const g = z.getContext('2d'), hero = z.parentElement, U = 28, C = U * 2, r = devicePixelRatio || 1;
    let W, H, open, inside, m, walls;
    const key = (a, b, c, d) => a < c || b < d ? `${a},${b},${c},${d}` : `${c},${d},${a},${b}`;
    const D = [[1, 0], [0, 1], [-1, 0], [0, -1]];
    const lay = () => {
      const w = hero.clientWidth, h = hero.clientHeight; z.width = w * r; z.height = h * r; z.style.width = w + 'px'; z.style.height = h + 'px';
      W = Math.floor((w - document.querySelector('.ruler').offsetWidth) / C); H = Math.floor(h / C); open = new Set();
      const b = hero.querySelector('.hole').getBoundingClientRect(), o = hero.getBoundingClientRect();
      const x0 = Math.floor((b.left - o.left) / C), x1 = Math.ceil((b.right - o.left) / C), y0 = Math.floor((b.top - o.top) / C), y1 = Math.ceil((b.bottom - o.top) / C);
      inside = (x, y) => x >= 0 && y >= 1 && x < W && y < H && !(x >= x0 && x < x1 && y >= y0 && y < y1);
      let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
      const seen = new Set(['0,1']), st = [[0, 1]];
      while (st.length) {
        const [x, y] = st[st.length - 1], near = D.map(([a, c]) => [x + a, y + c]).filter(([a, c]) => inside(a, c) && !seen.has(a + ',' + c));
        if (!near.length) { st.pop(); continue; }
        const n = near[Math.floor(rnd() * near.length)]; seen.add(n + ''); st.push(n); open.add(key(x, y, ...n));
      }
      walls = new Path2D();
      const line = (a, b2, c, d) => { const q = () => (rnd() - .5) * 2.2; walls.moveTo(a + q(), b2 + q()); walls.quadraticCurveTo((a + c) / 2 + q(), (b2 + d) / 2 + q(), c + q(), d + q()); };
      for (let x = 0; x <= W; x++) for (let y = 1; y <= H; y++) {
        if ((inside(x, y) || inside(x - 1, y)) && !open.has(key(x - 1, y, x, y))) line(x * C, y * C, x * C, (y + 1) * C);
        if ((inside(x, y) || inside(x, y - 1)) && !open.has(key(x, y - 1, x, y))) line(x * C, y * C, (x + 1) * C, y * C);
      }
      m = { x: 0, y: 1, d: 0, t: 0, a: 0, trail: [] }; m.n = next();
    };
    const next = () => {
      const can = D.map((v, i) => i).filter((i) => open.has(key(m.x, m.y, m.x + D[i][0], m.y + D[i][1])));
      const on = can.filter((i) => i !== (m.d + 2) % 4), pick = on.length ? on : can;
      return pick[Math.floor(Math.random() * pick.length)];
    };
    const draw = (px, py) => {
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, z.width, z.height);
      g.lineCap = g.lineJoin = 'round';
      for (let i = 1; i < m.trail.length; i++) { const a = m.trail[i - 1], c = m.trail[i]; g.globalAlpha = (i / m.trail.length) ** 1.4 * .75; g.strokeStyle = '#5B646D'; g.lineWidth = 2.4; g.beginPath(); g.moveTo(...a); g.lineTo(...c); g.stroke(); }
      g.globalAlpha = 1; g.strokeStyle = '#3A4148'; g.lineWidth = 2.2; g.stroke(walls);
      g.save(); g.translate(px, py); g.rotate(m.a + Math.PI / 2);
      const w = Math.sin(performance.now() / 130) * 5;
      g.strokeStyle = '#E88A9A'; g.lineWidth = 2.6; g.beginPath(); g.moveTo(0, 13); g.bezierCurveTo(-w, 22, w * 1.6, 28, w, 38); g.stroke();
      g.strokeStyle = '#3A4148'; g.lineWidth = 1.7; g.fillStyle = '#fff'; g.beginPath(); g.moveTo(0, -21); g.bezierCurveTo(9, -14, 13, 4, 8, 12); g.quadraticCurveTo(0, 18, -8, 12); g.bezierCurveTo(-13, 4, -9, -14, 0, -21); g.fill(); g.stroke();
      g.fillStyle = '#F3B3BE'; for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 7, -9, 4.6, 0, 7); g.fill(); g.stroke(); }
      g.fillStyle = '#3A4148'; for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 2.8, -14.5, 1.2, 0, 7); g.fill(); }
      g.fillStyle = '#E88A9A'; g.beginPath(); g.arc(0, -21, 1.9, 0, 7); g.fill(); g.restore();
    };
    const at = () => [(m.x + .5 + D[m.n][0] * m.t) * C, (m.y + .5 + D[m.n][1] * m.t) * C];
    let then = 0;
    const run = (ms) => {
      const dt = Math.min(.05, (ms - then) / 1000); then = ms;
      if (hero.getBoundingClientRect().bottom > 0) {
        m.t += dt * 2.1;
        if (m.t >= 1) { m.x += D[m.n][0]; m.y += D[m.n][1]; m.d = m.n; m.t = 0; m.n = next(); }
        let da = m.n * Math.PI / 2 - m.a; da = Math.atan2(Math.sin(da), Math.cos(da)); m.a += da * Math.min(1, dt * 11);
        const p = at(); m.trail.push(p); if (m.trail.length > 420) m.trail.shift(); draw(...p);
      }
      requestAnimationFrame(run);
    };
    lay(); document.fonts.ready.then(() => { lay(); draw(...at()); });
    if (!still) requestAnimationFrame(run);
    let ww = innerWidth; addEventListener('resize', () => { if (innerWidth !== ww) { ww = innerWidth; lay(); draw(...at()); } });
  }

  // Pictures open large.
  const links = $$('a[data-lightbox]');
  if (links.length) {
    const v = document.createElement('dialog'); v.className = 'view'; v.setAttribute('aria-label', 'Picture');
    v.innerHTML = '<div class="stage"><img alt=""></div><button class="v-x">Close</button><button class="v-p" aria-label="Previous picture">←</button><button class="v-n" aria-label="Next picture">→</button>';
    body.append(v);
    const img = v.querySelector('img'); let set = [], i = 0;
    img.onload = () => img.classList.toggle('long', img.naturalHeight > img.naturalWidth * 2.4);
    const show = (k) => { i = (k + set.length) % set.length; img.src = set[i].href; img.alt = set[i].querySelector('img').alt; $$('.v-p,.v-n', v).forEach((b) => b.hidden = set.length < 2); };
    links.forEach((a) => a.addEventListener('click', (e) => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); set = links.filter((x) => x.dataset.lightbox === a.dataset.lightbox); show(set.indexOf(a)); v.showModal(); }));
    v.addEventListener('click', (e) => { if (e.target.matches('.v-p')) show(i - 1); else if (e.target.matches('.v-n')) show(i + 1); else if (e.target !== img) v.close(); });
    v.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') show(i - 1); if (e.key === 'ArrowRight') show(i + 1); });
  }
})();
