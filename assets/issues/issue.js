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

  // Rain on the asphalt: near and far, with splashes. It pours once they say it is raining.
  const wet = document.querySelector('.rain');
  if (wet) {
    const g = wet.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), hue = ['#FF5C6C', '#FFB45C', '#F5EE7A', '#67E0B0', '#6CB6FF', '#B48CFF']; let W, H, rings = [], hard = 0, trail = [], falls = [], spray = [];
    const hero = document.querySelector('.hero'), fore = document.createElement('canvas'), f = fore.getContext('2d'); fore.className = 'fore'; hero.append(fore);
    const size = () => { W = innerWidth; H = innerHeight; wet.width = W * r; wet.height = H * r; fore.width = W * r; fore.height = hero.clientHeight * r; }; size(); addEventListener('resize', size);
    marks['i-rain'] = () => { hard = top(document.getElementById('t0812-1735')) < innerHeight * .8 ? 1 : 0; };
    const drop = (x = Math.random() * W, y = Math.random() * H, m = 18 + Math.random() * 46) => rings.push({ x, y, m, t: 0 });
    const draw = (dt) => {
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H);
      rings = rings.filter((o) => (o.t += dt * .9) < 1);
      for (const o of rings) for (const k of [0, .3]) { const q = o.t - k; if (q <= 0) continue; g.globalAlpha = (1 - q) * .55; g.strokeStyle = '#A9BAC6'; g.lineWidth = 1.4; g.beginPath(); g.ellipse(o.x, o.y, o.m * q, o.m * q * .42, 0, 0, 7); g.stroke(); }
      // z: 0 far, 1 near. The nearest third falls in front of the legs.
      const want = W * H / 1e6 * (hard ? 1250 : 820), seen = scrollY < fore.clientHeight;
      while (falls.length < want) { const z = Math.random(), y1 = H * (.12 + Math.random() * .95); falls.push({ z, x: Math.random() * W * 1.15, y: still ? Math.random() * y1 : -Math.random() * H, y1 }); }
      if (falls.length > want) falls.length = Math.floor(want);
      f.setTransform(r, 0, 0, r, 0, 0); if (seen) f.clearRect(0, 0, W, fore.clientHeight);
      const lines = [[g, 0, .34, .16, .8], [g, .34, .67, .24, 1.1], [seen ? f : g, .67, 1.01, .62, 1.7]];
      for (const p of falls) { const v = (900 + p.z * 1300) * dt; p.y += v; p.x -= v * .13; if (p.y > p.y1) { if (Math.random() < .2) drop(p.x, p.y1, 7 + p.z * 26); for (let i = 0; i < 1 + p.z * 3; i++) spray.push({ x: p.x, y: p.y1, u: (Math.random() - .5) * 130, v: -60 - Math.random() * 150 * (.4 + p.z), t: 0 }); p.y = -40 - Math.random() * H * .35; p.x = Math.random() * W * 1.15; p.y1 = H * (.12 + Math.random() * .95); } }
      for (const [k, lo, hi, a, w] of lines) { const dy = k === f ? scrollY : 0; k.globalAlpha = a; k.strokeStyle = k === f ? '#A9BCC9' : '#D3E0E8'; k.lineWidth = w; k.lineCap = 'round'; k.beginPath(); for (const p of falls) if (p.z >= lo && p.z < hi) { const l = 16 + p.z * 44; k.moveTo(p.x, p.y + dy); k.lineTo(p.x + l * .13, p.y - l + dy); } k.stroke(); }
      spray = spray.filter((p) => (p.t += dt * 3.2) < 1); g.fillStyle = '#DCE7EE';
      for (const p of spray) { p.v += 620 * dt; p.x += p.u * dt; p.y += p.v * dt; g.globalAlpha = (1 - p.t) * .7; g.fillRect(p.x, p.y, 1.7, 1.7); }
      trail = trail.filter((p) => (p.t += dt * .7) < 1); g.lineCap = 'round';
      for (let i = 1; i < trail.length; i++) { const a = trail[i - 1], b = trail[i]; if (b.cut) continue; hue.forEach((c, k) => { g.globalAlpha = (1 - b.t) * .5; g.strokeStyle = c; g.lineWidth = 3; g.beginPath(); g.moveTo(a.x, a.y + k * 3); g.lineTo(b.x, b.y + k * 3); g.stroke(); }); }
      g.globalAlpha = 1;
    };
    addEventListener('pointermove', (e) => { const l = trail[trail.length - 1]; trail.push({ x: e.clientX, y: e.clientY, t: 0, cut: !l || Math.hypot(l.x - e.clientX, l.y - e.clientY) > 160 }); if (Math.random() < .12) drop(e.clientX, e.clientY, 50); }, { passive: true });
    let then = 0; const run = (ms) => { const dt = Math.min(.05, (ms - then) / 1000); then = ms; if (Math.random() < dt * (hard ? 26 : 12)) drop(); draw(dt); requestAnimationFrame(run); };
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

  // The cat: rings of sound go out from its throat. Pet it and it purrs out loud.
  const pet = document.querySelector('.pet');
  if (pet) {
    const cv = document.querySelector('.rings'), g = cv.getContext('2d'), r = Math.min(2, devicePixelRatio || 1); let W, H, loud = 0, on = false, ac, vol;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * r; cv.height = H * r; };
    const draw = (t) => {
      const c = pet.getBoundingClientRect(), o = cv.getBoundingClientRect(), x0 = c.left - o.left + c.width * .55, y0 = c.top - o.top + c.height * .5, gap = 30, breath = .5 + .5 * Math.sin(t * 2.6);
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.strokeStyle = '#17171A'; g.lineWidth = 3;
      const far = Math.hypot(W, H);
      for (let i = 0, R = c.width * .34 + (t * 26) % gap; R < far; R += gap, i++) {
        const amp = (1.6 + loud * 5) * (.4 + .6 * breath) * Math.max(.25, 1 - R / far); g.globalAlpha = Math.max(0, .9 - R / far); g.beginPath();
        for (let a = Math.PI; a <= Math.PI * 2.5; a += .012) { const q = R + Math.sin(a * 90 + t * 60) * amp; g.lineTo(x0 + Math.cos(a) * q, y0 + Math.sin(a) * q); }
        g.stroke();
      }
      g.globalAlpha = 1;
    };
    const sound = () => {
      if (!ac) {
        ac = new AudioContext(); const n = ac.sampleRate * 2, buf = ac.createBuffer(1, n, ac.sampleRate), d = buf.getChannelData(0); let l = 0;
        for (let i = 0; i < n; i++) { l = l * .96 + (Math.random() * 2 - 1) * .04; d[i] = l * 6; }
        const src = ac.createBufferSource(); src.buffer = buf; src.loop = true;
        const low = ac.createBiquadFilter(); low.type = 'lowpass'; low.frequency.value = 420;
        const beat = ac.createGain(); beat.gain.value = .5; const lfo = ac.createOscillator(); lfo.type = 'sawtooth'; lfo.frequency.value = 25; const deep = ac.createGain(); deep.gain.value = .5; lfo.connect(deep).connect(beat.gain);
        const air = ac.createGain(); air.gain.value = .6; const br = ac.createOscillator(); br.frequency.value = .42; const bd = ac.createGain(); bd.gain.value = .35; br.connect(bd).connect(air.gain);
        vol = ac.createGain(); vol.gain.value = 0; src.connect(low).connect(beat).connect(air).connect(vol).connect(ac.destination); src.start(); lfo.start(); br.start();
      }
      ac.resume(); vol.gain.setTargetAtTime(on ? .55 : 0, ac.currentTime, .25);
    };
    pet.addEventListener('click', () => { on = !on; pet.setAttribute('aria-pressed', on); body.classList.toggle('loud', on); sound(); if (still) { loud = +on; draw(1); } });
    document.addEventListener('visibilitychange', () => { if (vol && document.hidden) { on = false; pet.setAttribute('aria-pressed', false); body.classList.remove('loud'); vol.gain.setTargetAtTime(0, ac.currentTime, .1); } });
    size(); addEventListener('resize', () => { size(); if (still) draw(1); });
    const run = (ms) => { loud += ((on ? 1 : 0) - loud) * .05; if (cv.getBoundingClientRect().bottom > 0) draw(ms / 1000); requestAnimationFrame(run); };
    still ? draw(1) : requestAnimationFrame(run);
    const eye = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle('on', e.isIntersecting))); $$('.purr').forEach((x) => eye.observe(x));
  }

  // The seagull is idling. Touch the page and a chip falls on the rail; it goes and eats it.
  const stand = document.querySelector('.stand');
  if (stand) {
    const pier = document.querySelector('.pier'), chips = []; let x = innerWidth * .72, busy = false;
    const put = () => { x = Math.max(0, Math.min(innerWidth - stand.offsetWidth, x)); stand.style.transform = `translateX(${x}px)`; };
    marks['i-gull'] = () => { body.classList.toggle('down', scrollY > innerHeight * .75); body.style.setProperty('--t', frac().toFixed(4)); };
    put(); addEventListener('resize', put);
    const go = () => {
      const c = chips[0]; if (!c || busy) return; busy = true;
      const w = stand.offsetWidth, right = c.x > x + w / 2, to = right ? c.x - w * .93 : c.x - w * .07, d = Math.abs(to - x), ms = still ? 0 : Math.max(250, d * 4.2);
      stand.classList.toggle('left', !right); stand.classList.add('walk'); stand.style.transitionDuration = ms + 'ms'; x = to; stand.style.transform = `translateX(${x}px)`;
      setTimeout(() => { stand.classList.remove('walk'); stand.classList.add('eat'); setTimeout(() => { c.el.remove(); chips.shift(); }, 330); setTimeout(() => { stand.classList.remove('eat'); busy = false; go(); }, 800); }, ms);
    };
    addEventListener('click', (e) => {
      if (!body.classList.contains('down') || e.target.closest('a, button, dialog, video, .turn') || String(getSelection())) return;
      const el = document.createElement('i'); el.className = 'chip'; el.style.left = e.clientX + 'px'; el.style.setProperty('--from', (e.clientY - pier.getBoundingClientRect().top) + 'px'); el.style.setProperty('--r', (Math.random() * 50 - 25) + 'deg'); pier.append(el);
      const c = { x: e.clientX, el }; setTimeout(() => { chips.push(c); go(); }, still ? 0 : 520);
    });
  }

  // Hakodate from the mountain: the harbour on the left, the strait curving in on the right.
  // Points are [across, down from the horizon], both 0 to 1.
  const round = (P, n) => { for (; n; n--) P = P.flatMap((a, i) => i === P.length - 1 ? [a] : [...(i ? [] : [a]), [a[0] * .75 + P[i + 1][0] * .25, a[1] * .75 + P[i + 1][1] * .25], [a[0] * .25 + P[i + 1][0] * .75, a[1] * .25 + P[i + 1][1] * .75]]); return P; };
  const HARBOUR = round([[-1, .13], [0, .145], [.09, .16], [.135, .163], [.15, .198], [.2, .222], [.205, .205], [.25, .218], [.3, .21], [.316, .188], [.37, .19], [.395, .225], [.402, .3], [.398, .345], [.415, .35], [.415, .37], [.398, .372], [.402, .42], [.44, .425], [.436, .455], [.4, .485], [.34, .495], [.292, .485], [.272, .43], [.252, .36], [.245, .35], [.165, .352], [.155, .362], [.1, .45], [.05, .462], [0, .47], [-1, .5]], 1);
  const STRAIT = round([[2, .02], [1, .035], [.9, .04], [.84, .047], [.785, .066], [.747, .095], [.73, .13], [.734, .17], [.755, .21], [.8, .25], [.89, .3], [1, .37], [2, .8]], 3);
  const SLOPE = round([[-1, .66], [0, .73], [.1, .715], [.2, .735], [.3, .78], [.42, .845], [.53, .875], [.62, .87], [.71, .82], [.8, .785], [.9, .78], [1, .8], [2, .76]], 3);
  const ROADS = [[[-.1, .6], [.1, .565], [.25, .55], [.38, .53], [.455, .47], [.455, .36], [.425, .25], [.405, .15], [.4, .06], [.405, .01]], [[.5, .9], [.53, .7], [.56, .5], [.55, .36], [.52, .24], [.5, .13], [.49, .03]], [[1.1, .62], [.94, .47], [.83, .345], [.75, .25], [.708, .18], [.705, .125], [.735, .075], [.8, .045], [.9, .03]], [[.25, .78], [.36, .63], [.455, .47], [.53, .36], [.6, .24], [.65, .13], [.67, .05]], [[.95, .8], [.8, .6], [.68, .45], [.55, .36]]].map((P) => round(P, 3));
  const within = (P, x, y) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
  const slope = (x) => { let i = 1; while (i < SLOPE.length - 1 && SLOPE[i][0] < x) i++; const [p, q] = [SLOPE[i - 1], SLOPE[i]]; return p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]); };
  const land = (x, y) => y > 0 && y < slope(x) && !within(HARBOUR, x, y) && !within(STRAIT, x, y);
  $$('canvas.city').forEach((cv) => {
    const g = cv.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), night = cv.hasAttribute('data-night'); let W, H, hz, X, Y, u, L = [], trees = [], haze = [], dot;
    const lay = () => {
      W = cv.clientWidth; H = cv.clientHeight; if (!W) return; cv.width = W * r; cv.height = H * r; hz = H * .4;
      let s = 822; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, pick = (c) => c[Math.floor(R() * c.length)];
      const wide = Math.max(W, H * .74), off = (W - wide) * .57; X = (x) => off + x * wide; Y = (y) => hz + y * (H - hz); u = Math.max(.5, Math.min(1.25, H / 800)); L = []; haze = [];
      const warm = ['#FFB054', '#FFC46B', '#FFA040', '#FFD98A'], mixed = ['#FFD98A', '#FFE9B8', '#FFF1CE', '#FFC46B', '#FFB054', '#DCEBFF'];
      const put = (x, y, c, k, b = 1) => { const px = X(x); if (px > -4 && px < W + 4) L.push([px, Y(y), (.55 + y * 1.35) * (.45 + R() * R() * 1.3) * u * b, c, k]); };
      // Streets run on a grid laid flat on the ground, so they close up toward the horizon.
      const N = Math.min(13000, W * H / 75 + 900), T = .52, co = Math.cos(T), si = Math.sin(T);
      for (let i = 0, n = 0; n < N && i < N * 6; i++) {
        let y = Math.pow(R(), 1.75) * .84 + .004, x = (R() * W - off) / wide; const m = R();
        if (m < .6) {
          const z = .5 / (y + .06), gx = (x - .5) * z * 2; let p = gx * co + z * si, q = z * co - gx * si; const st = .055;
          if (m < .36) p = (Math.round(p / st) + (R() - .5) * .16) * st; else q = (Math.round(q / st) + (R() - .5) * .16) * st;
          const gz = p * si + q * co, g2 = p * co - q * si; if (gz <= .3) continue; y = .5 / gz - .06; x = .5 + g2 / gz / 2;
        }
        if (!land(x, y) || y > slope(x) - .01) continue; n++; if (R() < .4 * Math.min(1, Math.hypot(x - .52, (y - .4) * .6) * 2.6)) continue; put(x, y, pick(R() < .4 ? warm : mixed), .1 + R() * .9); if (n % 40 === 0) haze.push([X(x), Y(y), (60 + y * 190) * u, .045]);
      }
      const along = (P, step, fn) => { for (let i = 1; i < P.length; i++) { const [ax, ay] = P[i - 1], [bx, by] = P[i], len = Math.hypot((bx - ax) * wide, (by - ay) * (H - hz)); for (let t = 0; t < len; t += step * (.35 + (ay + by) * .9)) fn(ax + (bx - ax) * t / len, ay + (by - ay) * t / len); } };
      ROADS.forEach((P) => along(P, 3.4 * u, (x, y) => { if (y > slope(x) || !land(x, y)) return; put(x + (R() - .5) * .007 * (y + .12), y + (R() - .5) * .005, pick(warm), R() * .35, 1.15); if (R() < .6) put(x + (R() - .5) * .04 * (y + .1), y + (R() - .5) * .03 * (y + .1), pick(warm), R() * .5); if (R() < .3) haze.push([X(x), Y(y), (5 + y * 26) * u, .16]); }));
      [HARBOUR, STRAIT].forEach((P) => along(P, 6 * u, (x, y) => { if (y < slope(x) && R() < .75) put(x, y, pick(R() < .6 ? warm : mixed), R() * .5, 1.05); }));
      trees = []; for (let px = 0; px <= W + 6; px += 5 * u) trees.push([px, Y(slope((px - off) / wide)) - R() * 7 * u]);
      draw(1);
    };
    dot = document.createElement('canvas'); dot.width = dot.height = 64; { const d = dot.getContext('2d'), b = d.createRadialGradient(32, 32, 0, 32, 32, 32); b.addColorStop(0, 'rgba(255,150,60,1)'); b.addColorStop(.4, 'rgba(255,140,60,.35)'); b.addColorStop(1, 'rgba(255,130,60,0)'); d.fillStyle = b; d.fillRect(0, 0, 64, 64); }
    const shape = (P) => { g.beginPath(); P.forEach(([x, y]) => g.lineTo(X(x), Y(y))); g.closePath(); };
    const draw = (q) => {
      if (!L.length) return; g.setTransform(r, 0, 0, r, 0, 0); g.lineJoin = g.lineCap = 'round';
      const fill = (y0, y1, st) => { const b = g.createLinearGradient(0, y0, 0, y1); st.forEach((c) => b.addColorStop(...c)); return b; };
      g.fillStyle = fill(0, hz, night ? [[0, '#060D22'], [.7, '#14264E'], [1, '#33406A']] : [[0, '#152C5E'], [.5, '#4A5C93'], [.8, '#C98A90'], [1, '#F6B27A']]); g.fillRect(0, 0, W, hz + 2);
      const hill = (h, c, p) => { g.fillStyle = c; g.beginPath(); g.moveTo(0, hz + 2); for (let x = 0; x <= W + 8; x += 8) { const v = (x - W / 2) / Math.max(W, H * .74) + .5; g.lineTo(x, hz + 2 - h * H * (.55 - .25 * v + .16 * Math.sin(v * 6 + p) + .1 * Math.sin(v * 15 + p * 2) + .04 * Math.sin(v * 43))); } g.lineTo(W + 8, hz + 2); g.fill(); };
      hill(.09, night ? '#18244A' : '#4B4F7E', 1); hill(.045, night ? '#0E1836' : '#2C3563', 4);
      g.fillStyle = night ? '#0A1128' : '#1A2448'; g.fillRect(0, hz, W, H - hz);
      g.fillStyle = fill(hz, Y(.55), night ? [[0, '#1C2A50'], [1, '#0B1634']] : [[0, '#7A7299'], [.3, '#4A5990'], [1, '#2B4077']]); shape(HARBOUR); g.fill(); shape(STRAIT); g.fill();
      g.globalCompositeOperation = 'lighter'; g.save(); g.beginPath(); g.rect(0, hz, W, H); g.clip();
      for (const [x, y, w, al] of haze) { g.globalAlpha = al * q; g.drawImage(dot, x - w, y - w * .5, w * 2, w); }
      g.globalAlpha = 1;
      g.restore();
      for (const [x, y, s, c, k] of L) if (k < q) { g.fillStyle = c; g.globalAlpha = .6 + k * .4; g.fillRect(x - s / 2, y - s / 2, s, s); if (k < .03) { g.globalAlpha = .5; g.drawImage(dot, x - s * 4, y - s * 4, s * 8, s * 8); } }
      g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
      g.fillStyle = night ? '#040814' : '#0A1129'; g.beginPath(); g.moveTo(0, H); trees.forEach(([x, y]) => g.lineTo(x, y)); g.lineTo(W, H); g.fill();
    };
    lay(); let w = innerWidth; addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; lay(); } });
    if (night || cv.closest('.cover') || still) return;
    let q = 0, at = 0; const run = (ms) => { at = at || ms; q = Math.min(1, .12 + (ms - at) / 5200); draw(q); if (q < 1) requestAnimationFrame(run); }; requestAnimationFrame(run);
  });

  // The island. There are no fireworks; touch the sky and one goes up.
  const sky = document.querySelector('.sky');
  if (sky) {
    const g = sky.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), inks = [['#FFE3A6', '#FFC96B'], ['#FFF4DC', '#F2B8A0'], ['#FFB45C', '#E8663C'], ['#FFF1C2', '#8FC7E8']]; let W, H, sea, up = [], bits = [], on = false, then = 0;
    const size = () => { W = sky.clientWidth; H = sky.clientHeight; sky.width = W * r; sky.height = H * r; const s = Math.max(W / 1600, H / 1000); sea = H - 440 * s; }; size(); addEventListener('resize', size);
    const burst = (x, y) => { const c = inks[Math.floor(Math.random() * inks.length)], n = 110, R = 150 + Math.random() * 130; for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, v = R * (i % 3 ? .82 + Math.random() * .2 : Math.random() * .6); bits.push({ x, y, u: Math.cos(a) * v, v: Math.sin(a) * v, t: 0, l: 1.5 + Math.random() * .9, c: c[i % 3 ? 0 : 1], p: [] }); } };
    const draw = (ms) => {
      const dt = Math.min(.04, (ms - then) / 1000 || .016); then = ms; g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.lineCap = 'round';
      up = up.filter((o) => { o.t += dt / .9; const q = 1 - (1 - Math.min(1, o.t)) ** 2, y = sea + (o.y - sea) * q; g.strokeStyle = '#FFE3A6'; g.lineWidth = 2.4; g.globalAlpha = .9; g.beginPath(); g.moveTo(o.x, y); g.lineTo(o.x, Math.min(sea, y + 34 * (1 - o.t) + 4)); g.stroke(); if (o.t >= 1) burst(o.x, o.y); return o.t < 1; });
      bits = bits.filter((o) => (o.t += dt) < o.l);
      for (const o of bits) { const k = Math.exp(-2.1 * dt); o.u *= k; o.v = o.v * k + 46 * dt; o.p.push([o.x, o.y]); if (o.p.length > 9) o.p.shift(); o.x += o.u * dt; o.y += o.v * dt; const a = 1 - (o.t / o.l) ** 2, [x, y] = o.p[0]; g.strokeStyle = o.c; g.lineWidth = 2.2; if (o.y < sea) { g.globalAlpha = a; g.beginPath(); g.moveTo(x, y); g.lineTo(o.x, o.y); g.stroke(); } const m = sea + (sea - o.y) * .55; if (m < H && o.y < sea) { g.globalAlpha = a * .22; g.beginPath(); g.moveTo(o.x - 7, m); g.lineTo(o.x + 7, m); g.stroke(); } }
      g.globalAlpha = 1; if (up.length || bits.length) requestAnimationFrame(draw); else { on = false; g.clearRect(0, 0, W, H); }
    };
    document.querySelector('.hero').addEventListener('click', (e) => { if (e.target.closest('a')) return; const o = sky.getBoundingClientRect(), y = Math.min(e.clientY - o.top, sea - 60); up.push({ x: e.clientX - o.left, y, t: still ? .99 : 0 }); if (!on) { on = true; then = performance.now(); requestAnimationFrame(draw); } });
    marks['i-isle'] = () => { const e = document.querySelector('.posts').getBoundingClientRect(); body.style.setProperty('--t', Math.max(0, Math.min(1, (innerHeight * .5 - e.top) / e.height)).toFixed(4)); };
  }

  // Pull-back cars.
  $$('.lane').forEach((lane) => {
    const b = lane.querySelector('.go'), wheels = $$('.wheel', b); let x = 0, from = null, id = 0, moved = 0;
    const put = (v) => { x = v; b.style.transform = `translateX(${v}px)`; const k = b.offsetWidth / 304; wheels.forEach((w) => { w.style.transform = `rotate(${v / (27 * k) * 57.3}deg)`; }); };
    const run = (pull) => {
      const n = ++id, w = lane.clientWidth, home = b.offsetLeft, out = w - home + 20, back = -(home + b.offsetWidth + 20); if (still) return put(0);
      let v = 500 + pull * 9, last = performance.now(), wrapped = false;
      const go = (ms) => { if (n !== id) return; const dt = Math.min(.04, (ms - last) / 1000); last = ms; if (!wrapped) { v += 900 * dt; if (x + v * dt > out) { put(back); wrapped = true; } else put(x + v * dt); } else { const left = -x; v = Math.max(26, Math.min(v, left * 3.2)); if (left < 1.5) return put(0); put(x + Math.min(left, v * dt)); } requestAnimationFrame(go); };
      requestAnimationFrame(go);
    };
    b.addEventListener('pointerdown', (e) => { id++; from = e.clientX - x; moved = 0; b.setPointerCapture(e.pointerId); });
    b.addEventListener('pointermove', (e) => { if (from === null) return; const d = e.clientX - from; moved = Math.max(moved, Math.abs(d)); put(Math.max(-b.offsetLeft * .9, Math.min(60, d))); });
    const up = () => { if (from === null) return; from = null; const pull = Math.max(0, -x); if (moved > 6) run(pull); };
    b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up);
    b.addEventListener('click', () => { if (moved > 6) { moved = 0; return; } let t = 0; const n = ++id, wind = () => { if (n !== id) return; t += .06; put(-46 * Math.sin(Math.min(1, t) * 1.57)); t < 1 ? requestAnimationFrame(wind) : run(80); }; still ? put(0) : wind(); });
  });

  // Snow over the cabbages. Brush it off; it comes back.
  const snow = document.querySelector('.cover-snow');
  if (snow) {
    const g = snow.getContext('2d'), k = .5, base = document.createElement('canvas'), hero = document.querySelector('.hero'); let W, H, at = null, wake = 0;
    const lay = () => {
      W = snow.clientWidth; H = snow.clientHeight; snow.width = base.width = W * k; snow.height = base.height = H * k; const c = base.getContext('2d'); let s = 114; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
      c.scale(k, k); const small = W < 800;
      [[.02, .16, '#EEF3F4'], [.24, .2, '#F3F7F8'], [.52, .24, '#F9FBFB']].forEach(([y, amp, col], n) => { c.fillStyle = col; c.beginPath(); c.moveTo(0, H); const f = (small ? 5 : 9) - n; for (let x = 0; x <= W + 6; x += 6) { const v = x / W; c.lineTo(x, H * (y + amp * (.62 + .16 * Math.sin(v * f + n * 2) + .1 * Math.sin(v * f * 2.7 + n) + .03 * Math.sin(v * 71)))); } c.lineTo(W, H); c.fill(); });
      c.fillStyle = '#DCE5E8'; for (let i = 0; i < W * H / 900; i++) { const y = H * (.3 + R() * .7); c.globalAlpha = .5 * R(); c.fillRect(R() * W, y, 2, 1.5); } c.globalAlpha = 1;
      // Here and there the tops show through.
      const o = snow.getBoundingClientRect(); c.globalCompositeOperation = 'destination-out';
      $$('.patch i', hero).forEach((el, n) => { const q = el.getBoundingClientRect(), row = el.parentNode.classList; if (row.contains('p1') ? n % 4 : row.contains('p2') ? n % 3 : n % 3 === 2) return; const x = q.left - o.left + q.width / 2, y = q.top - o.top + q.height * .2, R2 = q.width * .54, e = c.createRadialGradient(x, y, 0, x, y, R2); e.addColorStop(0, 'rgba(0,0,0,.95)'); e.addColorStop(.55, 'rgba(0,0,0,.8)'); e.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = e; c.fillRect(x - R2, y - R2, R2 * 2, R2 * 2); });
      c.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, snow.width, snow.height); g.drawImage(base, 0, 0);
    };
    lay(); let w = innerWidth; addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; lay(); } });
    const wipe = (x, y) => { const n = at ? Math.ceil(Math.hypot(x - at[0], y - at[1]) / 12) : 1, rad = Math.max(46, Math.min(90, W * .07)); g.globalCompositeOperation = 'destination-out'; for (let i = 1; i <= n; i++) { const px = (at ? at[0] + (x - at[0]) * i / n : x) * k, py = (at ? at[1] + (y - at[1]) * i / n : y) * k, b = g.createRadialGradient(px, py, 0, px, py, rad * k); b.addColorStop(0, 'rgba(0,0,0,.55)'); b.addColorStop(.6, 'rgba(0,0,0,.3)'); b.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = b; g.fillRect(px - rad * k, py - rad * k, rad * 2 * k, rad * 2 * k); } g.globalCompositeOperation = 'source-over'; at = [x, y]; if (!wake) { wake = 1; requestAnimationFrame(heal); } wake = performance.now(); };
    let tick2 = 0; const heal = (ms) => { if (performance.now() - wake > 26000) { wake = 0; g.clearRect(0, 0, snow.width, snow.height); g.drawImage(base, 0, 0); return; } if (ms - wake > 1600 && ++tick2 % 8 === 0) { g.globalAlpha = .035; g.drawImage(base, 0, 0); g.globalAlpha = 1; } requestAnimationFrame(heal); };
    hero.addEventListener('pointermove', (e) => { const o = snow.getBoundingClientRect(); wipe(e.clientX - o.left, e.clientY - o.top); }, { passive: true }); hero.addEventListener('pointerleave', () => { at = null; }); hero.addEventListener('pointerdown', () => { at = null; });
    // Round and round the rink.
    const ice = document.querySelector('.hero .rink');
    if (ice && !still) {
      const [cx, cy, rx, ry] = ice.dataset.o.split(' ').map(Number), folk = ice.querySelector('.folk'), P2 = $$('.sk', ice).map((el) => ({ el, a: +el.dataset.a, r: +el.dataset.r, v: +el.dataset.v })); let was = 0, order = '';
      const round = (ms) => { const dt = Math.min(.05, (ms - was) / 1000); was = ms; if (scrollY < innerHeight) { P2.forEach((o) => { o.a = (o.a + o.v * dt * .42) % 6.2832; const n = Math.sin(o.a), k = .86 + .2 * n * o.r, q = Math.max(.4, Math.min(1, Math.abs(n) * 1.8)) * (n > 0 ? 1 : -1); o.y = cy + n * ry * o.r; o.el.setAttribute('transform', `translate(${(cx + Math.cos(o.a) * rx * o.r).toFixed(1)} ${(o.y + Math.sin(ms / 260 + o.r * 9) * .8).toFixed(1)}) scale(${(k * q).toFixed(3)} ${k.toFixed(3)})`); }); const s = [...P2].sort((a, b) => a.y - b.y), key = s.map((o) => P2.indexOf(o)).join(); if (key !== order) { order = key; s.forEach((o) => folk.append(o.el)); } } requestAnimationFrame(round); };
      requestAnimationFrame(round);
    }
    const fl = document.querySelector('.flakes'), f = fl.getContext('2d'), r = Math.min(2, devicePixelRatio || 1); let FW, FH, P = [];
    const fit = () => { FW = innerWidth; FH = innerHeight; fl.width = FW * r; fl.height = FH * r; P = Array.from({ length: Math.min(190, FW * FH / 6000) }, () => ({ x: Math.random() * FW, y: Math.random() * FH, z: .4 + Math.random(), p: Math.random() * 6 })); }; fit(); addEventListener('resize', fit);
    let then = 0; const fall = (ms) => { const dt = Math.min(.05, (ms - then) / 1000); then = ms; f.setTransform(r, 0, 0, r, 0, 0); f.clearRect(0, 0, FW, FH); f.fillStyle = '#fff'; for (const o of P) { o.y += (26 + o.z * 46) * dt; o.x += Math.sin(ms / 1700 + o.p) * 14 * dt - 10 * dt; if (o.y > FH + 6) { o.y = -6; o.x = Math.random() * FW; } if (o.x < -6) o.x = FW + 5; f.globalAlpha = .55 + o.z * .3; f.beginPath(); f.arc(o.x, o.y, 1.1 + o.z * 1.9, 0, 7); f.fill(); } if (!still) requestAnimationFrame(fall); }; requestAnimationFrame(fall);
  }

  // the ward: pull the cord and the blind comes down on the day and goes up on the moon
const grow = document.querySelector('.arm');
if (grow) new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { grow.classList.add('bloom'); o.disconnect(); } }, { threshold: .35 }).observe(grow);
const cord = document.querySelector('.i-ward .cord');
if (cord) {
  const room = cord.parentElement, duck = room.querySelector('.duck');
  cord.addEventListener('click', () => {
    if (room.classList.contains('pull')) return;
    room.classList.add('pull'); room.classList.toggle('night');
    setTimeout(() => room.classList.remove('pull'), 2700);
  });
  duck.addEventListener('click', () => { duck.classList.add('nod'); setTimeout(() => duck.classList.remove('nod'), 950); });
}
// the coat: touch a butterfly and it goes for a turn, then comes back to where it was pinned
document.querySelectorAll('.i-dream .fly').forEach((x) => x.addEventListener('click', () => {
  if (x.classList.contains('off') || !x.animate) return;
  x.classList.add('off'); const R = (n) => (Math.random() * 2 - 1) * n, at = [[0, 0, 0]]; for (let i = 0; i < 5; i++) at.push([R(420), -80 - Math.random() * 380, R(70)]); at.push([0, 0, 0]);
  x.animate(at.map(([a, b, c]) => ({ transform: `translate(${a}px, ${b}px) rotate(${c}deg)`, easing: 'ease-in-out' })), { duration: 5600 }).onfinish = () => x.classList.remove('off');
}));
// the wind: loud at the top of the page, almost gone at the end; it never stops completely
const air = document.querySelector('.i-breeze .air');
if (air) {
  const g = air.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), root = document.documentElement, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W, H, w = 1, last = 0, gust = 0, vol = null, ac, bits = [];
  const size = () => { W = innerWidth; H = innerHeight; air.width = W * r; air.height = H * r; };
  const blow = () => { const m = Math.max(1, root.scrollHeight - innerHeight * 1.6), p = Math.min(1, Math.max(0, scrollY / m)); w = Math.max(.05, 1 - Math.pow(p, .85) * .97); root.style.setProperty('--w', w.toFixed(3)); if (vol) vol.gain.setTargetAtTime(.02 + w * w * .5, ac.currentTime, .4); };
  size(); blow(); addEventListener('resize', size); addEventListener('scroll', blow, { passive: true });
  for (let i = 0; i < 90; i++) bits.push({ x: Math.random() * W, y: Math.random() * H, s: .5 + Math.random(), q: Math.random() * 7 });
  const step = (t) => {
    const d = Math.min(50, t - last) / 16; last = t; g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.lineCap = 'round';
    gust = .75 + .35 * Math.sin(t / 1900) + .2 * Math.sin(t / 730);
    const v = w * w * 13 * gust;
    for (const b of bits) {
      const vx = (v + .18) * b.s, vy = Math.sin(t / 1100 + b.q) * (.22 + w * .9);
      b.x += vx * d; b.y += vy * d; if (b.x > W + 60) { b.x = -40; b.y = Math.random() * H; } if (b.y > H) b.y = 0; if (b.y < 0) b.y = H;
      g.strokeStyle = 'rgba(255,253,240,' + (.35 + .4 * b.s / 1.5) + ')'; g.lineWidth = 1 + b.s * (1.3 - w * .5); g.beginPath(); g.moveTo(b.x, b.y); g.lineTo(b.x - vx * 3.2 - .01, b.y - vy * 3.2); g.stroke();
    }
    if (!still) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
  const eye = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle('on', e.isIntersecting))); document.querySelectorAll('.post').forEach((x) => eye.observe(x));
  const btn = document.querySelector('.hear');
  btn.addEventListener('click', () => {
    if (!ac) {
      ac = new AudioContext(); const n = ac.sampleRate * 6, buf = ac.createBuffer(1, n, ac.sampleRate), x = buf.getChannelData(0); let y = 0;
      for (let i = 0; i < n; i++) { y = (y + .02 * (Math.random() * 2 - 1)) / 1.02; x[i] = y * 3.5; }
      for (let i = 0; i < 9000; i++) { const k = i / 9000; x[i] = x[i] * k + x[n - 9000 + i] * (1 - k); }
      const src = ac.createBufferSource(), low = ac.createBiquadFilter(), sway = ac.createOscillator(), deep = ac.createGain(); src.buffer = buf; src.loop = true; src.loopEnd = (n - 9000) / ac.sampleRate;
      low.type = 'bandpass'; low.frequency.value = 420; low.Q.value = .8; sway.frequency.value = .13; deep.gain.value = 210; sway.connect(deep).connect(low.frequency);
      vol = ac.createGain(); vol.gain.value = 0; src.connect(low).connect(vol).connect(ac.destination); src.start(); sway.start(); blow();
      btn.setAttribute('aria-pressed', 'true'); btn.textContent = 'Mute the wind'; return;
    }
    const on = ac.state === 'running'; on ? ac.suspend() : ac.resume(); btn.setAttribute('aria-pressed', String(!on)); btn.textContent = on ? 'Hear the wind' : 'Mute the wind';
  });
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
