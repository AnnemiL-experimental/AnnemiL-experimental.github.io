// 在那个世界里: the stage stays, the places change behind it, and the microphone waits.
(() => {
  const cv = document.querySelector('.gig'); if (!cv) return;
  const g = cv.getContext('2d'), F = document.createElement('canvas'), f = F.getContext('2d'), still = matchMedia('(prefers-reduced-motion: reduce)').matches, A = {};
  const SEATS = cv.dataset.seats.split(',').map((p) => p.split(' ').map(Number)), $ = (id) => document.getElementById(id);
  const SIZE = { school: [1600, 720], ground: [1600, 720], basement: [1600, 720], field: [1600, 720], house: [1600, 720], studio: [1600, 720], 'crowd-ground': [1600, 220], 'crowd-basement': [1600, 220], 'crowd-field': [1600, 220], 'crowd-studio': [1600, 220], floor: [1600, 210], truss: [1600, 110], gtr: [420, 380, 220, 366], bass: [440, 380, 260, 366], keys: [420, 380, 210, 366], drums: [580, 330, 290, 236], 'drum-l': [130, 110, 120, 122], 'drum-r': [130, 110, 10, 122], stick: [76, 96, 66, 86], me: [180, 380, 90, 366], arm: [50, 140, 20, 16], mic: [90, 340, 45, 326], manager: [260, 380, 110, 366], lamp: [100, 290, 50, 278] };
  // where each place begins, the light it throws on the stage, and how much of the spot is on
  const SHOW = [['studio', null, [10, 12, 44, .52], .85], ['school', 't0502-0621', [255, 206, 130, .1], 0], ['ground', 't0507-1932', [22, 30, 78, .4], .12], ['basement', 't0508-1613', [92, 8, 26, .38], .2], ['field', 't0521-1644', [150, 58, 62, .28], 0], ['house', 't0524-0122', [5, 6, 16, .8], 0], ['studio', 't0528-1128', [16, 14, 62, .3], 1]];
  let W, H, k, dpr, V, ox, oy, at = [], end = 1, called = 0, ready = false, on = true, last = -1;
  const clamp = (x) => Math.max(0, Math.min(1, x)), ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); }, mix = (a, b, t) => a + (b - a) * t;

  const measure = () => {
    W = innerWidth; H = innerHeight; dpr = Math.min(devicePixelRatio || 1, 1.5);
    const tall = W / H < 1.2, wide = W < 600 ? 720 : 900; k = tall ? W / wide : Math.max(W / 1600, H / 900); V = W / k; ox = tall ? wide / 2 - 1040 : V - 1600; oy = H / k - 900;
    for (const c of [cv, F]) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); }
    const y = (id) => $(id).getBoundingClientRect().top + scrollY;
    at = SHOW.map(([, id]) => id ? y(id) - H * 1.3 : -1e9); called = y('t0528-1128') + $('t0528-1128').offsetHeight - H * .55;
    end = document.querySelector('.turn').getBoundingClientRect().top + scrollY - H; last = -1;
  };
  const load = () => Promise.all(Object.entries(SIZE).map(([n, [w, h]]) => new Promise((done) => { const im = new Image(); im.onload = () => { const q = Math.min(1.7, k * dpr) * (w === 180 ? 1.6 : 1), c = document.createElement('canvas'); c.width = Math.ceil(w * q); c.height = Math.ceil(h * q); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); A[n] = c; done(); }; im.onerror = done; im.src = `${cv.dataset.src}${n}.svg`; })));
  const put = (c, n, x, y, s = 1, turn = 0, a = 1, flip = 1) => { if (a <= 0 || !A[n]) return; const [w, h, px = 0, py = 0] = SIZE[n]; c.save(); c.globalAlpha *= a; c.translate(x, y); if (turn) c.rotate(turn); c.scale(s * flip, s); c.drawImage(A[n], -px, -py, w, h); c.restore(); };

  const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg' }, BAR = { a: [2, 0, 20, 0], b: [23, 3, 23, 25], c: [23, 31, 23, 53], d: [2, 56, 20, 56], e: [-1, 31, -1, 53], f: [-1, 3, -1, 25], g: [2, 28, 20, 28] };
  const clock = (left) => {
    const s = (86400 - Math.ceil(left)) % 86400, t = [s / 3600 | 0, (s / 60 | 0) % 60, s % 60].map((x) => String(x).padStart(2, '0')).join(':'); let x = 908;
    g.lineCap = 'round'; g.lineWidth = 6;
    for (const ch of t) { if (ch === ':') { g.fillStyle = '#FF6A4A'; g.fillRect(x + 1, 136, 7, 7); g.fillRect(x + 1, 158, 7, 7); x += 24; continue; }
      for (const lit of [0, 1]) { g.strokeStyle = lit ? '#FF6A4A' : '#2A1C34'; g.beginPath(); for (const b in BAR) if (SEG[ch].includes(b) === !!lit) { const [a, c, d, e] = BAR[b]; g.moveTo(x + a, 121 + c); g.lineTo(x + d, 121 + e); } g.stroke(); } x += 41; }
  };
  const sticks = (t, share, dy) => { ['#FFE9A8', '#FFBFD3', '#AEE0FF'].forEach((c, j) => { g.strokeStyle = c; g.lineWidth = 2.6; g.lineCap = 'round'; g.beginPath(); for (let i = j; i < SEATS.length; i += 3) { if (((i * 7919) % 1000) / 1000 > share) continue; const [x, y] = SEATS[i], a = Math.sin(t * 2.1 + x * .006 + y * .004) * .5; g.moveTo(x, y + dy); g.lineTo(x + Math.sin(a) * 13, y + dy - Math.cos(a) * 13); } g.stroke(); }); };
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const drops = Array.from({ length: 170 }, () => [rnd() * 1700, rnd(), .7 + rnd() * .6]), bits = Array.from({ length: 170 }, (_, i) => [rnd() * 1600, rnd(), .5 + rnd(), rnd() * 6, ['#F2C24B', '#D9576A', '#F2F1EA', '#4FB3C8', '#8E6AD8'][i % 5]]);

  const place = (i, y, t, u) => {
    const n = SHOW[i][0]; g.save(); if (y) { g.beginPath(); g.rect(0, -oy - 60, 1600, y + oy + 780); g.clip(); } put(g, n, 0, y);
    if (n === 'studio') { sticks(t, i ? .3 + .7 * ease(u * 1.25) : .42, y); g.save(); g.translate(0, y); if (i || W < 600 || W / H >= 1.2) clock(i ? 300 * (1 - ease(u / .97)) : 300); g.restore(); }
    const c = 'crowd-' + n; if (A[c]) put(g, c, 0, 550 + y + Math.sin(t * (n === 'basement' ? 6 : n === 'studio' ? 3 : 1.6)) * (n === 'basement' ? 5 : 2.4));
    if (n === 'ground') { g.strokeStyle = 'rgba(205,220,255,.5)'; g.lineWidth = 1.5; g.beginPath(); for (const [x, p, v] of drops) { const q = (p + t * v * 1.5) % 1, X = x - q * 60, Y = y + q * 720; g.moveTo(X, Y); g.lineTo(X - 3, Y + 26 * v); } g.stroke(); }
    g.restore();
  };

  function draw(ms) {
    if (!ready) return;
    const t = still ? 0 : ms / 1000, d = scrollY; let i = 0; while (i + 1 < at.length && d > at[i + 1]) i++;
    const p = i ? ease((d - at[i]) / (H * .62)) : 1, u = clamp((d - at[6]) / (end - at[6] || 1)), before = SHOW[Math.max(0, i - 1)], now = SHOW[i];
    const over = now[2].map((x, j) => mix(before[2][j], x, p)), spot = mix(before[3], now[3], p), lone = i === 5 ? p : i === 6 ? 1 - p : 0, here = 1 - (i === 5 ? ease(p * 1.6) : i === 6 ? 1 - ease(p * 1.6 - .6) : 0);
    g.setTransform(dpr * k, 0, 0, dpr * k, 0, 0); g.clearRect(0, 0, V, H / k); g.translate(ox, oy);
    if (p < 1) place(i - 1, 0, t, u);
    const y = -(1 - p) * (oy + 790); place(i, y, t, u);
    if (p < 1) { const l = g.createLinearGradient(0, y + 720, 0, y + 752); l.addColorStop(0, 'rgba(0,0,0,.5)'); l.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = l; g.fillRect(0, y + 720, 1600, 32); g.fillStyle = '#8A5A34'; g.fillRect(0, y + 714, 1600, 9); }
    if (!i) { g.fillStyle = 'rgba(8,9,30,.34)'; g.fillRect(-ox, 0, V, 700); }

    // the stage, and whoever is on it, in the light of the place
    f.setTransform(1, 0, 0, 1, 0, 0); f.globalCompositeOperation = 'source-over'; f.clearRect(0, 0, F.width, F.height); f.setTransform(dpr * k, 0, 0, dpr * k, 0, 0); f.translate(ox, oy);
    put(f, 'floor', 0, 690);
    const sway = (w, a, o = 0) => still || !i ? 0 : Math.sin(t * w + o) * a, walk = ease((d - called) / (H * .75)), up = ease((u - .86) / .1), gone = ease((d - called - H * .1) / (H * .5));
    put(f, 'mic', 1028, 742);
    put(f, 'bass', 1304, 790, 1.02, sway(2.2, .018, 1), here);
    if (i === 6 && walk > 0) { const s = mix(2.7, 1, walk), step = walk < 1 ? Math.sin(d / 34) * 5 * s : 0, X = mix(1190, 1040, walk), Y = mix(1700, 764, walk) + step, r = walk < 1 ? 0 : sway(2.1, .012); const a = -mix(.12, 2.72 + Math.sin(t * 2.1) * .12 * up, up);
      f.save(); f.translate(X, Y); f.rotate(r); put(f, 'me', 0, 0, s); put(f, 'arm', 37 * s, -253 * s, s, a); f.restore(); }
    put(f, 'gtr', 800, 790, 1.02, sway(2.6, .022), here);
    if (i === 6 || (i === 5 && p > 1)) put(f, 'manager', 1172 + gone * 620, 806 + (gone > 0 && gone < 1 ? Math.sin(gone * 40) * 3 : 0), 1.02, 0, here, -1);
    put(f, 'keys', 566, 822, 1.06, 0, here);
    // the drummer sits nearest to us
    f.save(); f.globalAlpha = here; f.translate(1470, 858); f.scale(1.08, 1.08); { const beat = i && !still, a = beat ? Math.max(0, Math.sin(t * 8.4)) : .2, b = beat ? Math.max(0, Math.sin(t * 8.4 + 3.14)) : .2; put(f, 'drums', 0, 0); f.globalAlpha = here; put(f, 'stick', -92, -104, 1, -.2 - a * .5); put(f, 'drum-l', 0, 0); put(f, 'stick', 92, -104, 1, .9 + b * .5); put(f, 'drum-r', 0, 0); } f.restore();
    f.globalCompositeOperation = 'source-atop'; f.fillStyle = `rgba(${over.slice(0, 3).map(Math.round)},${over[3].toFixed(3)})`; f.fillRect(-ox, -oy, V, H / k); f.globalCompositeOperation = 'source-over';
    put(f, 'lamp', 1118, 768, 1, 0, lone);
    g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(F, 0, 0); g.setTransform(dpr * k, 0, 0, dpr * k, 0, 0); g.translate(ox, oy);

    // light
    g.globalCompositeOperation = 'lighter';
    if (spot > .02) { const l = g.createLinearGradient(0, 50, 0, 770); l.addColorStop(0, `rgba(255,240,200,${.3 * spot})`); l.addColorStop(1, `rgba(255,240,200,${.03 * spot})`); g.fillStyle = l; g.beginPath(); g.moveTo(1026, 60); g.lineTo(1054, 60); g.lineTo(1158, 752); g.lineTo(922, 752); g.fill(); g.fillStyle = `rgba(255,236,190,${.3 * spot * (i === 6 ? Math.abs(2 * walk - 1) : 1)})`; g.beginPath(); g.ellipse(1040, 752, 122, 19, 0, 0, 7); g.fill(); }
    if (i === 6 || i === 3) [[330, '120,90,255'], [560, '255,90,150'], [800, '90,190,255'], [1280, '255,90,150'], [1500, '120,90,255']].forEach(([x, c], j) => { const a = Math.sin(t * .7 + j * 1.7) * .34, e = (i === 6 ? .1 + .16 * u : .12) * p, X = x + Math.sin(a) * 760, l = g.createLinearGradient(x, 60, X, 780); l.addColorStop(0, `rgba(${i === 3 ? '255,70,60' : c},${e * 1.7})`); l.addColorStop(1, `rgba(${i === 3 ? '255,70,60' : c},0)`); g.fillStyle = l; g.beginPath(); g.moveTo(x - 9, 62); g.lineTo(x + 9, 62); g.lineTo(X + 74, 780); g.lineTo(X - 74, 780); g.fill(); });
    if (lone > 0) { const l = g.createRadialGradient(1118, 532, 4, 1118, 532, 430); l.addColorStop(0, `rgba(255,232,170,${.75 * lone})`); l.addColorStop(.12, `rgba(255,214,140,${.27 * lone})`); l.addColorStop(1, 'rgba(255,190,110,0)'); g.fillStyle = l; g.fillRect(600, 60, 1000, 900); }
    g.globalCompositeOperation = 'source-over';
    if (i === 6 && u > .88) { const a = ease((u - .88) / .08); for (const [x, q, v, r, c] of bits) { const Y = ((q + t * v * .09) % 1) * 960 - 40; g.save(); g.globalAlpha = a; g.translate(x + Math.sin(t * v + r) * 26, Y); g.rotate(t * v + r); g.scale(1, Math.cos(t * 2 * v + r)); g.fillStyle = c; g.fillRect(-6, -4, 12, 8); g.restore(); } }

    // on a tall screen the house curtain hangs above the stage
    if (oy > 40) {
      const dim = 1 - .62 * lone; g.fillStyle = '#12060B'; g.fillRect(-ox, -oy, V, oy - 20);
      for (let x = 0; x < 1600; x += 64) { if (x + 64 < -ox || x > V - ox) continue; const l = g.createLinearGradient(x, 0, x + 64, 0); [[0, '#2A0A12'], [.3, '#6E1B2A'], [.46, '#8A2636'], [.62, '#5E1624'], [1, '#2A0A12']].forEach(([o, c]) => l.addColorStop(o, c)); g.fillStyle = l; const m = -46 + Math.sin(t * .6 + x * .01) * 3; g.beginPath(); g.moveTo(x, -oy); g.lineTo(x + 64.6, -oy); g.lineTo(x + 64.6, m - 16); g.quadraticCurveTo(x + 32, m + 14, x, m - 16); g.fill(); g.strokeStyle = '#C9973E'; g.lineWidth = 7; g.beginPath(); g.moveTo(x, m - 18); g.quadraticCurveTo(x + 32, m + 12, x + 64, m - 18); g.stroke(); }
      const l = g.createLinearGradient(0, -oy, 0, -20); l.addColorStop(0, `rgba(8,4,10,${1 - .45 * dim})`); l.addColorStop(1, `rgba(8,4,10,${.72 - .6 * dim})`); g.fillStyle = l; g.fillRect(-ox, -oy, V, oy - 36);
    } else if (oy > 0) { g.fillStyle = '#0B0B12'; g.fillRect(-ox, -oy, V, oy); }
    put(g, 'truss', 0, -36);
  }
  const tick = (ms) => { if (!on) return; if (!still || scrollY !== last) { last = scrollY; draw(ms); } requestAnimationFrame(tick); };
  document.addEventListener('visibilitychange', () => { const was = on; on = !document.hidden; if (on && !was) requestAnimationFrame(tick); });
  measure(); load().then(() => { ready = true; cv.classList.add('on'); requestAnimationFrame(tick); });
  let w0 = W, h0 = H, w; const again = () => { clearTimeout(w); w = setTimeout(() => { const big = innerWidth !== w0 || Math.abs(innerHeight - h0) > 160; w0 = innerWidth; h0 = innerHeight; measure(); if (big) load(); }, 160); };
  addEventListener('resize', again); new ResizeObserver(again).observe(document.querySelector('main'));

  // the tune is the sentence itself: how each syllable is said, on five notes
  let ac, out, timer; const N = [0, 330, 392, 440, 523, 587], TONE = { 1: [5, 5], 2: [3, 5], 3: [2, 1], 4: [5, 1], 5: [3, 3] };
  document.querySelectorAll('.tn').forEach((b) => b.addEventListener('click', () => {
    clearInterval(timer); document.querySelectorAll('.tune .hot').forEach((n) => n.classList.remove('hot'));
    const mine = b.classList.contains('playing'); document.querySelectorAll('.tn.playing').forEach((x) => x.classList.remove('playing')); if (out) { out.gain.cancelScheduledValues(0); out.gain.setTargetAtTime(0, ac.currentTime, .03); } if (mine) return;
    ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); out = ac.createGain(); out.gain.value = .22; out.connect(ac.destination);
    const ts = [...b.dataset.t].map(Number), step = .34, t0 = ac.currentTime + .08, notes = b.querySelectorAll('.tune > g:not(.ln)'); b.classList.add('playing');
    ts.forEach((n, i) => { const [a, z] = TONE[n], s = t0 + i * step, l = n === 5 ? .2 : .32; for (const [type, m, v] of [['triangle', 1, 1], ['sine', 2, .22]]) { const o = ac.createOscillator(), e = ac.createGain(); o.type = type; o.frequency.setValueAtTime(N[a] * m, s); o.frequency.setValueAtTime(N[a] * m, s + l * .35); o.frequency.exponentialRampToValueAtTime(N[z] * m, s + l * .7); e.gain.setValueAtTime(0, s); e.gain.linearRampToValueAtTime(v, s + .02); e.gain.exponentialRampToValueAtTime(.001, s + l + .16); o.connect(e).connect(out); o.start(s); o.stop(s + l + .2); } });
    timer = setInterval(() => { const i = Math.floor((ac.currentTime - t0) / step); notes.forEach((n, j) => n.classList.toggle('hot', j === i)); if (i >= ts.length) { clearInterval(timer); b.classList.remove('playing'); } }, 40);
  }));
})();
