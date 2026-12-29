// ANNEMI — Marginalia on the home page: every photo cut up, and the pieces put together into something else.
// The pieces and where they came from are made by _writing/build.py (assets/issues/shards.jpg, shards.json).
(function () {
  'use strict';
  const box = document.getElementById('shards');
  if (!box) return;
  const canvas = box.querySelector('canvas'), ctx = canvas.getContext('2d'), card = box.querySelector('.shard-card'), again = document.getElementById('shards-again');
  const root = document.documentElement, still = () => root.dataset.motion === 'reduce';
  const rand = (a, z) => a + Math.random() * (z - a), lerp = (a, z, t) => a + (z - a) * t;

  // What the pieces make. Flat shapes on a 1160 × 600 field; the middle 420 is all a phone sees.
  const svg = (inside) => 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 600" width="1160" height="600">${inside}</svg>`);
  const PICTURES = [
    // their little fox
    svg(`<rect width="1160" height="600" fill="#1E5A70"/><path d="M0 480Q300 430 580 480T1160 460V600H0Z" fill="#0F2F3C"/>
      <path d="M372 300C345 150 365 40 405 22C480 45 545 125 565 200Z" fill="#C8501A"/><path d="M412 215C396 140 402 88 416 72C455 95 492 140 505 180Z" fill="#3A1710"/>
      <path d="M788 300C815 150 795 40 755 22C680 45 615 125 595 200Z" fill="#C8501A"/><path d="M748 215C764 140 758 88 744 72C705 95 668 140 655 180Z" fill="#3A1710"/>
      <path d="M580 150C710 150 800 235 812 335C815 420 700 565 580 575C460 565 345 420 348 335C360 235 450 150 580 150Z" fill="#DB5C1E"/>
      <path d="M348 345C410 345 500 370 545 425C560 445 600 445 615 425C660 370 750 345 812 345C812 430 700 565 580 575C460 565 348 430 348 345Z" fill="#FFF8EC"/>
      <ellipse cx="478" cy="302" rx="33" ry="37" fill="#0B0706"/><ellipse cx="682" cy="302" rx="33" ry="37" fill="#0B0706"/><path d="M530 432H630L580 492Z" fill="#0B0706"/><ellipse cx="580" cy="440" rx="48" ry="28" fill="#0B0706"/>`),
    // the same moon, over the sea
    svg(`<rect width="1160" height="600" fill="#101C46"/><rect width="1160" height="150" fill="#0A1230"/><circle cx="580" cy="215" r="225" fill="#1F3468"/><circle cx="580" cy="205" r="158" fill="#FFF0BE"/><path d="M505 130q50-35 80 10t-30 65t-70-20zM620 235q40-15 55 20t-35 40t-50-20z" fill="#E2C885"/>
      <path d="M0 420H1160V600H0Z" fill="#0B5668"/><path d="M0 505Q145 470 290 505T580 505T870 505T1160 505V600H0Z" fill="#073A4B"/><path d="M465 436H695M430 474H640M520 512H735M470 550H670M540 584H640" stroke="#FFE9A6" stroke-width="21"/>`),
    // water lily
    svg(`<rect width="1160" height="600" fill="#1F4E57"/><path d="M0 90Q290 40 580 95T1160 80V0H0Z" fill="#5A86A8"/><ellipse cx="190" cy="430" rx="190" ry="78" fill="#6E9A3C"/><ellipse cx="980" cy="390" rx="200" ry="80" fill="#5F8F3E"/><ellipse cx="960" cy="180" rx="130" ry="46" fill="#4B7B45"/><ellipse cx="220" cy="210" rx="140" ry="48" fill="#4B7B45"/>
      <ellipse cx="580" cy="470" rx="285" ry="100" fill="#86AE3F"/><path d="M580 470L770 600H640Z" fill="#1F4E57"/>
      <path d="M580 465C440 480 370 400 345 300C450 310 540 370 580 465ZM580 465C720 480 790 400 815 300C710 310 620 370 580 465Z" fill="#BE2F6C"/><path d="M580 470C470 420 430 290 455 170C550 240 590 350 580 470ZM580 470C690 420 730 290 705 170C610 240 570 350 580 470Z" fill="#EE7BA8"/><path d="M580 475C500 380 500 210 580 100C660 210 660 380 580 475Z" fill="#FFE1EA"/><ellipse cx="580" cy="425" rx="58" ry="34" fill="#FFC52E"/>`),
    // the penguin that got to the sea
    svg(`<rect width="1160" height="600" fill="#A9CDE3"/><path d="M0 330L170 150 300 290 420 190 560 330 740 170 860 290 1010 120 1160 300V420H0Z" fill="#EAF3F6"/><path d="M170 150L215 330H110ZM740 170L790 330H680ZM1010 120L1070 330H950Z" fill="#7FA6C4"/><path d="M0 400H1160V600H0Z" fill="#12627F"/><path d="M0 480Q145 450 290 480T580 480T870 480T1160 480V600H0Z" fill="#0C4660"/><path d="M400 565Q580 500 760 565L790 600H370Z" fill="#F6FBFC"/>
      <path d="M580 35C660 35 700 95 700 165C745 235 755 330 740 430C730 520 670 565 580 565C490 565 430 520 420 430C405 330 415 235 460 165C460 95 500 35 580 35Z" fill="#11131A"/><path d="M580 240C660 240 690 310 685 400C680 495 640 540 580 540C520 540 480 495 475 400C470 310 500 240 580 240Z" fill="#FFFDF6"/>
      <circle cx="520" cy="128" r="43" fill="#FFFFFF"/><circle cx="640" cy="128" r="43" fill="#FFFFFF"/><circle cx="524" cy="128" r="19" fill="#000000"/><circle cx="636" cy="128" r="19" fill="#000000"/><path d="M540 172H620L580 226Z" fill="#E2572B"/><path d="M430 235C350 300 330 370 345 430C395 400 425 350 435 300ZM730 235C810 300 830 370 815 430C765 400 735 350 725 300Z" fill="#11131A"/><path d="M485 560h80v28h-95zM595 560h80l15 28h-95z" fill="#E2702B"/>`),
    null, // no picture: wherever they fall
  ];

  let data, sheet, cols, N, tint, W = 0, H = 0, pad = 0, dpr = 1, cells = [], bits = [], turn = 0, raf = 0, t0 = 0, end = 0, lit = -1, begun = false;

  // ── the field, broken into as many pieces as there are ──
  function smash() {
    W = box.clientWidth; dpr = Math.min(2, window.devicePixelRatio || 1); pad = W < 700 ? 14 : 40;
    const w = W - pad * 2, h = W < 700 ? w * 1.3 : Math.min(640, w * 0.54); H = Math.round(h + pad * 2);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr); canvas.style.height = H + 'px';
    const across = Math.max(4, Math.round(Math.sqrt(N * 0.62 * w / h))), down = Math.max(4, Math.round(N * 0.62 / across)), split = N - across * down;
    const sx = w / across, sy = h / down, p = [];
    for (let j = 0; j <= down; j++) for (let i = 0; i <= across; i++) {
      const ex = i === 0 || i === across, ey = j === 0 || j === down;
      p.push([pad + i * sx + rand(-0.3, 0.3) * sx * (ex ? 0.7 : 1), pad + j * sy + rand(-0.3, 0.3) * sy * (ey ? 0.7 : 1)]);
    }
    const order = [...Array(across * down).keys()]; for (let i = order.length - 1; i > 0; i--) { const k = Math.random() * (i + 1) | 0; [order[i], order[k]] = [order[k], order[i]]; }
    const cut = new Set(order.slice(0, split)); cells = [];
    const add = (pts, rim) => {
      const x = pts.reduce((a, q) => a + q[0], 0) / pts.length, y = pts.reduce((a, q) => a + q[1], 0) / pts.length;
      const v = pts.map((q) => [q[0] - x, q[1] - y]); if (v.length === 3) v.push(v[2]);
      let ox = 0, oy = 0, a = 0;
      if (rim && Math.random() < 0.45) { const d = rand(4, pad * 0.62), k = Math.atan2((y - H / 2) / h, (x - W / 2) / w); ox = Math.cos(k) * d; oy = Math.sin(k) * d; a = rand(-0.6, 0.6); } // the edge is coming apart
      cells.push({ x: x + ox, y: y + oy, a, v: v.flat(), r: Math.max(...v.map((q) => Math.hypot(...q))), u: (x - pad) / w, w: (y - pad) / h });
    };
    for (let j = 0; j < down; j++) for (let i = 0; i < across; i++) {
      const k = j * (across + 1) + i, q = [p[k], p[k + 1], p[k + across + 2], p[k + across + 1]], rim = i === 0 || j === 0 || i === across - 1 || j === down - 1;
      if (!cut.has(j * across + i)) add(q, rim);
      else if ((i + j) % 2) { add([q[0], q[1], q[2]], rim); add([q[0], q[2], q[3]], rim); } else { add([q[0], q[1], q[3]], rim); add([q[1], q[2], q[3]], rim); }
    }
  }

  // ── which piece goes where: the one whose own colour is nearest ──
  async function plan(src) {
    const n = cells.length, idx = [...Array(n).keys()];
    if (!src) { for (let i = n - 1; i > 0; i--) { const k = Math.random() * (i + 1) | 0; [idx[i], idx[k]] = [idx[k], idx[i]]; } return { idx, want: null }; }
    const im = new Image(); im.src = src; await im.decode();
    const w = 290, h = Math.round(w * (H - pad * 2) / (W - pad * 2)), c = document.createElement('canvas'); c.width = w; c.height = h;
    const g = c.getContext('2d', { willReadFrequently: true }), k = Math.max(w / 1160, h / 600); g.drawImage(im, (w - 1160 * k) / 2, (h - 600 * k) / 2, 1160 * k, 600 * k);
    const px = g.getImageData(0, 0, w, h).data;
    const want = cells.map((q) => { const m = [0, 0, 0]; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const x = Math.max(0, Math.min(w - 1, Math.round(q.u * w + i * 2))), y = Math.max(0, Math.min(h - 1, Math.round(q.w * h + j * 2))), o = (y * w + x) * 4; for (let z = 0; z < 3; z++) m[z] += px[o + z] / 9; } return m; });
    const far = (a, z) => { const r = a[0] - z[0], e = a[1] - z[1], u = a[2] - z[2], l = r * 0.3 + e * 0.59 + u * 0.11; return l * l * 3 + r * r + e * e + u * u; };
    const byLight = (list) => [...Array(n).keys()].sort((a, z) => (list[a][0] * 3 + list[a][1] * 6 + list[a][2]) - (list[z][0] * 3 + list[z][1] * 6 + list[z][2]));
    const A = byLight(want), Z = byLight(tint); A.forEach((cell, i) => { idx[Z[i]] = cell; });   // start: dark on dark, light on light
    for (let t = 0; t < 700000; t++) {                                                            // then swap whenever both together sit better
      const a = Math.random() * n | 0, z = Math.random() * n | 0;
      if (far(tint[a], want[idx[z]]) + far(tint[z], want[idx[a]]) < far(tint[a], want[idx[a]]) + far(tint[z], want[idx[z]])) [idx[a], idx[z]] = [idx[z], idx[a]];
    }
    return { idx, want };
  }

  const now = (b, t) => {   // where a piece is at time t
    const k = Math.max(0, Math.min(1, (t - b.t0) / b.d)), e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2, up = Math.sin(Math.PI * e), f = b.from, c = b.to;
    return { x: lerp(f.x, c.x, e) + b.sx * up, y: lerp(f.y, c.y, e) + b.sy * up, a: lerp(f.a, c.a + b.spin, e), v: f.v.map((q, i) => lerp(q, c.v[i], e)), r: lerp(f.r, c.r, e), c: f.c.map((q, i) => lerp(q, b.c[i], e)), m: lerp(f.m, b.m, e) };
  };

  async function arrange() {
    const { idx, want } = await plan(PICTURES[turn]);
    const t = performance.now(), quick = still();
    bits.forEach((b, i) => {
      const at = now(b, t), c = cells[idx[i]];
      b.from = { ...at, a: at.a % (Math.PI * 2) }; b.to = c; b.c = want ? want[idx[i]] : tint[i]; b.m = want ? Math.max(0.12, Math.min(0.66, Math.hypot(...b.c.map((q, z) => q - tint[i][z])) / 190)) : 0;
      b.spin = quick ? 0 : Math.PI * 2 * (Math.random() < 0.5 ? -1 : 1); b.sx = rand(-0.12, 0.12) * W; b.sy = rand(-0.3, 0.18) * H;
      b.t0 = t + (quick ? 0 : Math.hypot(c.x - W / 2, c.y - H / 2) / W * 900 + rand(0, 350)); b.d = quick ? 1 : rand(900, 1500);
      b.at = { x: c.x, y: c.y };
    });
    t0 = t; end = Math.max(...bits.map((b) => b.t0 + b.d)); hide(); go();
  }

  // ── drawing ──
  function shape(g, v, grow) { g.beginPath(); for (let i = 0; i < 8; i += 2) g.lineTo(v[i] * grow, v[i + 1] * grow); g.closePath(); }
  function piece(b, i, t, big) {
    const p = now(b, t), cell = data.cell, k = p.r * 2.06 / cell, cx = (i % cols + 0.5) * cell, cy = ((i / cols | 0) + 0.5) * cell;
    const cos = Math.cos(p.a) * dpr * big, sin = Math.sin(p.a) * dpr * big, off = 1 - 0.7 / p.r;
    ctx.setTransform(cos, sin, -sin, cos, p.x * dpr, p.y * dpr);
    shape(ctx, p.v, off); ctx.save(); ctx.clip(); ctx.drawImage(sheet, cx - cell / 2, cy - cell / 2, cell, cell, -cell * k / 2, -cell * k / 2, cell * k, cell * k);
    if (p.m > 0.01 && big === 1) { ctx.fillStyle = `rgba(${p.c.map(Math.round)},${p.m.toFixed(3)})`; ctx.fillRect(-p.r, -p.r, p.r * 2, p.r * 2); }
    ctx.restore();
    if (big > 1) { shape(ctx, p.v, off); ctx.lineWidth = 2.5 / big; ctx.lineJoin = 'round'; ctx.strokeStyle = getComputedStyle(root).getPropertyValue('--hot'); ctx.stroke(); }
  }
  function paint(t) {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (let i = 0; i < bits.length; i++) if ((i / 3 | 0) !== lit) piece(bits[i], i, t, 1);
    if (lit >= 0) for (const i of [lit * 3, lit * 3 + 1, lit * 3 + 2]) piece(bits[i], i, t, 2);
  }
  function go() { cancelAnimationFrame(raf); const f = (t) => { paint(t); if (t < end) raf = requestAnimationFrame(f); else raf = 0; }; raf = requestAnimationFrame(f); }

  // ── a piece remembers the photo it was cut from ──
  let wait = 0;
  function hide() { if (lit < 0 && card.hidden) return; lit = -1; clearTimeout(wait); card.hidden = true; canvas.style.cursor = ''; if (!raf) go(); }
  function show(i, x, y) {
    const n = i / 3 | 0; if (n === lit) return; lit = n; if (!raf) go(); canvas.style.cursor = 'pointer';
    clearTimeout(wait);
    wait = setTimeout(() => {
      const [name, post, cut, alt] = data.photos[n], [href, day, text, lang] = data.posts[post];
      card.href = href; card.querySelector('img').src = '/gallery/marginalia/' + name; card.querySelector('img').alt = alt;
      card.querySelectorAll('i').forEach((f, j) => { const c = cut.slice(j * 4, j * 4 + 4); f.style.cssText = `left:${c[0] / 10}%;top:${c[1] / 10}%;width:${c[2] / 10}%;height:${c[3] / 10}%`; });
      card.querySelector('time').textContent = day; const p = card.querySelector('p'); p.textContent = text; p.lang = lang; p.hidden = !text;
      card.hidden = false;
      const place = () => { const w = card.offsetWidth, h = card.offsetHeight; card.style.left = Math.max(4, Math.min(W - w - 4, x > W / 2 ? x - w - 34 : x + 34)) + 'px'; card.style.top = Math.max(4, Math.min(H - h - 4, y - h / 2)) + 'px'; };
      place(); card.querySelector('img').onload = place;
    }, 90);
  }
  const under = (e) => {
    const r = canvas.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; let hit = -1, d = 26 * 26;
    bits.forEach((b, i) => { if (!b.at) return; const q = (b.at.x - x) ** 2 + (b.at.y - y) ** 2; if (q < d) { d = q; hit = i; } });
    return [hit, x, y];
  };
  const settled = () => begun && performance.now() > end;
  canvas.addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse' || !settled()) return; const [i, x, y] = under(e); if (i < 0) hide(); else show(i, x, y); });
  box.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') hide(); });
  canvas.addEventListener('click', (e) => {
    if (!settled()) return; const [i, x, y] = under(e); if (i < 0) return hide();
    if (e.pointerType === 'mouse') { const to = data.posts[data.photos[i / 3 | 0][1]][0]; if (e.metaKey || e.ctrlKey) window.open(to, '_blank', 'noopener'); else location.href = to; } else show(i, x, y);
  });
  again.addEventListener('click', () => { if (!begun) return; turn = (turn + 1) % PICTURES.length; arrange(); });

  function strew() {   // before anything is made of them: a heap at the bottom
    bits = Array.from({ length: N }, (_, i) => { const c = cells[i], at = { x: rand(0, W), y: H - Math.abs(rand(-1, 1) * rand(0, 1)) * H * 0.3, a: rand(0, 6.28), v: c.v, r: c.r, c: tint[i], m: 0 }; return { from: at, to: at, c: tint[i], m: 0, spin: 0, sx: 0, sy: 0, t0: 0, d: 1 }; });
  }

  async function start() {
    const base = new URL('/assets/issues/', location.href);
    data = await (await fetch(new URL('shards.json', base), { cache: 'no-cache' })).json();
    sheet = new Image(); sheet.src = new URL(data.sheet, base); await sheet.decode();
    N = data.photos.length * 3; cols = Math.round(sheet.naturalWidth / data.cell);
    const rows = Math.round(sheet.naturalHeight / data.cell), s = 4, c = document.createElement('canvas'); c.width = cols * s; c.height = rows * s;
    const g = c.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high'; g.drawImage(sheet, 0, 0, c.width, c.height);
    const px = g.getImageData(0, 0, c.width, c.height).data;
    tint = Array.from({ length: N }, (_, i) => { const m = [0, 0, 0]; for (let y = 0; y < s; y++) for (let x = 0; x < s; x++) { const o = (((i / cols | 0) * s + y) * c.width + (i % cols) * s + x) * 4; for (let z = 0; z < 3; z++) m[z] += px[o + z] / 16; } return m; });
    smash(); strew(); paint(0); box.classList.add('is-ready');
    let last = W;
    new ResizeObserver(() => { if (Math.abs(box.clientWidth - last) < 2) return; last = box.clientWidth; clearTimeout(start.t); start.t = setTimeout(() => { smash(); if (!begun) { strew(); paint(0); } else arrange(); }, 200); }).observe(box);
    new IntersectionObserver((es, o) => { if (es.some((e) => e.isIntersecting)) { o.disconnect(); begun = true; arrange(); } }, { threshold: 0.35 }).observe(canvas);
  }
  new IntersectionObserver((es, o) => { if (es.some((e) => e.isIntersecting)) { o.disconnect(); start().catch((e) => { box.hidden = true; again.hidden = true; console.warn(e); }); } }, { rootMargin: '900px 0px' }).observe(box);
})();
