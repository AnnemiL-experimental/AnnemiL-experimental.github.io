// 濕潤的彩虹: the lorry washes the street. At the top it drives across; further down it drives down the page beside you, and red shoes follow in the wet.
(() => {
  const top = document.querySelector('.top11'), lane = document.querySelector('.lane11'); if (!top || !lane) return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, TAU = Math.PI * 2;
  const far = top.querySelector('.far11'), van = top.querySelector('.van11'), bow = top.querySelector('.bow11'), mist = top.querySelector('.mist11'), mg = mist.getContext('2d');
  let drops = [], vx = 620, last = 0, topOn = true, raf = 0, m = { a: 1, e: 0, f: 0 };
  const fit = (c) => { const r = c.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1), w = Math.round(r.width * d), h = Math.round(r.height * d); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } return d; };
  const measure = () => { const r = far.getBoundingClientRect(), o = mist.getBoundingClientRect(), s = Math.max(r.width / 1600, r.height / 900); m = { a: s, e: r.left - o.left + (r.width - 1600 * s) / 2, f: r.top - o.top + r.height - 900 * s }; };
  const place = () => { van.setAttribute('transform', `translate(${vx.toFixed(1)} 668)`); const k = (vx + 300) / 2400; bow.style.opacity = (.35 + .65 * Math.sin(Math.PI * Math.min(1, Math.max(0, k)))).toFixed(3); };
  const hero = (dt) => {
    vx += dt * 92; if (vx > 2150) vx = -420; place();
    for (let i = 0; i < 7; i++) { const back = Math.random() < .8; drops.push(back ? { x: vx - 354, y: 636, u: -60 - Math.random() * 330, v: -40 - Math.random() * 330, t: 0, l: .9 + Math.random() * .6 } : { x: vx + 268, y: 638, u: 40 + Math.random() * 190, v: -Math.random() * 130, t: 0, l: .5 + Math.random() * .3 }); }
    const d = fit(mist); mg.setTransform(1, 0, 0, 1, 0, 0); mg.clearRect(0, 0, mist.width, mist.height); mg.setTransform(m.a * d, 0, 0, m.a * d, m.e * d, m.f * d); mg.lineCap = 'round'; mg.strokeStyle = '#fff';
    for (const p of drops) { p.t += dt; p.v += 430 * dt; p.x += p.u * dt; p.y += p.v * dt; const k = 1 - p.t / p.l; if (k <= 0 || p.y > 684) { p.dead = 1; continue; } mg.globalAlpha = .62 * k; mg.lineWidth = 2.4; mg.beginPath(); mg.moveTo(p.x, p.y); mg.lineTo(p.x - p.u * .03, p.y - p.v * .03); mg.stroke(); }
    mg.globalAlpha = 1; drops = drops.filter((p) => !p.dead);
  };
  // the lane beside the words
  const cv = lane.querySelector('canvas'), g = cv.getContext('2d'), truck = new Image(), shoes = new Image(); truck.src = lane.dataset.truck; shoes.src = lane.dataset.shoes; truck.onload = shoes.onload = () => { dirty = 1; go(); };
  let dirty = 1, laneOn = false, grain = null, fan = [], prev = -1;
  const rnd = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
  const makeGrain = () => { grain = document.createElement('canvas'); grain.width = grain.height = 256; const x = grain.getContext('2d'); for (let i = 0; i < 2600; i++) { x.fillStyle = rnd(i) < .5 ? 'rgba(40,46,52,.16)' : 'rgba(255,255,255,.2)'; x.fillRect(rnd(i + .3) * 256, rnd(i + .6) * 256, 1.6, 1.6); } };
  // where the shoes have been: a curve that keeps looping back over itself
  const step = (s, W) => { const A = W * .3; return [W * .5 + A * .74 * Math.cos(s / 46) + A * .5 * Math.sin(s / 173), s + 96 * Math.sin(s / 46)]; };
  const road = (dt) => {
    const box = lane.getBoundingClientRect(), d = fit(cv), W = cv.width / d, H = cv.height / d; if (!grain) makeGrain();
    const y0 = Math.max(0, -box.top), len = box.height, tw = Math.min(170, W * .5), th = tw * 2.15, ty = Math.min(len + 300, y0 + H * .76 + Math.max(0, y0 - (len - H - 4)) * 2), sc = Math.min(1, W / 420);
    const moved = prev < 0 ? 0 : Math.abs(ty - prev); prev = ty;
    g.setTransform(d, 0, 0, d, 0, 0); g.fillStyle = '#A9ABA8'; g.fillRect(0, 0, W, H);
    g.save(); g.translate(0, -y0);
    // wet behind the lorry
    const edge = ty - th * .42; g.beginPath(); g.moveTo(0, y0 - 5); for (let x = 0; x <= W + 6; x += 6) g.lineTo(x, edge + 7 * Math.sin(x / 37) + 4 * Math.sin(x / 13 + 2) - Math.pow(Math.abs(x / W - .5) * 2, 2) * 46); g.lineTo(W + 12, y0 - 5); g.closePath(); g.save(); g.clip();
    const lg = g.createLinearGradient(0, y0, 0, y0 + H); lg.addColorStop(0, '#5E7C92'); lg.addColorStop(1, '#3F525F'); g.fillStyle = lg; g.fillRect(0, y0, W, H);
    for (let i = Math.floor(y0 / 190) - 1; i <= (y0 + H) / 190 + 1; i++) { if (i < 0) continue; const x = W * (.12 + .76 * rnd(i)), y = i * 190 + 80 * rnd(i + .5), a = W * (.2 + .2 * rnd(i + .2)), h = 22 + 34 * rnd(i + .7), q = g.createLinearGradient(x - a, y, x + a, y + h); q.addColorStop(0, 'rgba(190,226,246,.62)'); q.addColorStop(1, 'rgba(120,184,226,.28)'); g.fillStyle = q; g.beginPath(); g.ellipse(x, y, a, h, (rnd(i + .9) - .5) * .5, 0, TAU); g.ellipse(x + a * .5, y + h * .6, a * .6, h * .7, 0, 0, TAU); g.fill(); }
    const cy = edge + 8, R = W * .43; g.save(); g.beginPath(); g.rect(0, cy - R * 1.1, W, R * 1.1); g.clip(); const rb = g.createRadialGradient(W / 2, cy + R * .3, R * .8, W / 2, cy + R * .3, R * 1.12); [[0, '142,111,208', 0], [.2, '142,111,208', .5], [.36, '91,143,230', .6], [.5, '83,195,201', .6], [.62, '138,211,122', .6], [.75, '247,227,107', .7], [.86, '247,166,80', .65], [.95, '238,94,88', .5], [1, '238,94,88', 0]].forEach(([o, c, a]) => rb.addColorStop(o, `rgba(${c},${a * .8})`)); g.fillStyle = rb; g.fillRect(0, cy - R * 1.1, W, R * 1.1); g.restore();
    g.restore();
    g.fillStyle = '#F4F4EC'; g.globalAlpha = .85; for (let i = Math.floor(y0 / 200) - 1; i * 200 < y0 + H; i++) g.fillRect(W / 2 - 4 * sc, i * 200, 8 * sc, 92); g.fillRect(10 * sc, y0, 4, H); g.globalAlpha = 1;
    g.fillStyle = g.createPattern(grain, 'repeat'); g.fillRect(0, y0, W, H);
    // the arcs
    const at = edge - 200 * sc - 20, from = Math.max(20, y0 - 320); if (at > 40) { for (const [c, w, o] of [['rgba(28,44,56,.5)', 5, 2.5], ['rgba(238,249,255,.92)', 3, 0]]) { g.strokeStyle = c; g.lineWidth = w * Math.max(.7, sc); g.lineCap = g.lineJoin = 'round'; g.beginPath(); for (let s = from; s <= at; s += 3) { const [x, y] = step(s, W); s === from ? g.moveTo(x, y + o) : g.lineTo(x, y + o); } g.stroke(); }
      if (shoes.complete && shoes.naturalWidth) { const [x, y] = step(at, W), [x2, y2] = step(at + 4, W); g.save(); g.translate(x, y); g.rotate(Math.atan2(y2 - y, x2 - x) - Math.PI / 2); const k = Math.max(.55, sc) * 74; g.drawImage(shoes, -k / 2, -k * .55, k, k * 1.11); g.restore(); } }
    // spray
    const n = calm ? 0 : Math.min(14, 3 + moved * .7); for (let i = 0; i < n; i++) { const a = Math.PI + Math.random() * Math.PI; fan.push({ x: W / 2 + (Math.random() - .5) * tw * .7, y: ty - th * .5, u: Math.cos(a) * W * (.3 + Math.random() * .6), v: Math.sin(a) * 90 * (.3 + Math.random()), t: 0 }); }
    g.fillStyle = '#fff'; for (const p of fan) { p.t += dt * 1.7; p.x += p.u * dt; p.y += p.v * dt; g.globalAlpha = Math.max(0, .75 * (1 - p.t)); g.beginPath(); g.arc(p.x, p.y, (1 + 1.6 * p.t) * Math.max(.7, sc), 0, TAU); g.fill(); } g.globalAlpha = 1; fan = fan.filter((p) => p.t < 1);
    if (truck.complete && truck.naturalWidth) g.drawImage(truck, W / 2 - tw / 2, ty - th / 2, tw, th);
    g.restore();
  };
  const frame = (t) => { raf = 0; const dt = Math.min(.05, last ? (t - last) / 1000 : .016); last = t; if (topOn && !calm) hero(dt); if (laneOn) road(dt); if ((topOn || laneOn) && !calm) go(); else last = 0; };
  const go = () => { if (!raf) raf = requestAnimationFrame(frame); };
  new IntersectionObserver((e) => { topOn = e[0].isIntersecting; top.classList.toggle('still11', !topOn); if (topOn) { measure(); go(); } }).observe(top);
  new IntersectionObserver((e) => { laneOn = e[0].isIntersecting; if (laneOn) go(); }).observe(lane);
  const end = document.querySelector('.end11'), pour = end.querySelector('.pour11'), pg = pour.getContext('2d'); let wetOn = false, falls = [], rings = [], spray = [], pl = 0, pr = 0;
  const rain = (now) => {
    pr = 0; const dt = Math.min(.05, pl ? (now - pl) / 1000 : .016); pl = now; const d = fit(pour), W = pour.width / d, H = pour.height / d, want = Math.min(900, W * H / 1e6 * 760);
    while (falls.length < want) falls.push({ z: Math.random(), x: Math.random() * W * 1.15, y: calm ? Math.random() * H : -Math.random() * H, e: H * (.3 + Math.random() * .7) });
    pg.setTransform(d, 0, 0, d, 0, 0); pg.clearRect(0, 0, W, H); pg.lineCap = 'round'; pg.strokeStyle = '#C9D9E6';
    for (const p of falls) { const v = (900 + p.z * 1300) * dt; p.y += v; p.x -= v * .13; if (p.y > p.e) { if (Math.random() < .24) rings.push({ x: p.x, y: p.e, m: 7 + p.z * 26, t: 0 }); if (p.z > .4) for (let i = 0; i < 3; i++) spray.push({ x: p.x, y: p.e, u: (Math.random() - .5) * 130, v: -60 - Math.random() * 130, t: 0 }); p.y = -40 - Math.random() * H * .35; p.x = Math.random() * W * 1.15; p.e = H * (.3 + Math.random() * .7); } }
    for (const [lo, hi, a, w] of [[0, .4, .2, .8], [.4, .75, .32, 1.2], [.75, 1.01, .6, 1.8]]) { pg.globalAlpha = a; pg.lineWidth = w; pg.beginPath(); for (const p of falls) if (p.z >= lo && p.z < hi) { const l = 16 + p.z * 44; pg.moveTo(p.x, p.y); pg.lineTo(p.x + l * .13, p.y - l); } pg.stroke(); }
    pg.lineWidth = 1.3; rings = rings.filter((o) => (o.t += dt * 1.3) < 1); for (const o of rings) { pg.globalAlpha = (1 - o.t) * .5; pg.beginPath(); pg.ellipse(o.x, o.y, o.m * o.t, o.m * o.t * .4, 0, 0, TAU); pg.stroke(); }
    pg.fillStyle = '#DCE7EE'; spray = spray.filter((p) => (p.t += dt * 3.2) < 1); for (const p of spray) { p.v += 620 * dt; p.x += p.u * dt; p.y += p.v * dt; pg.globalAlpha = (1 - p.t) * .7; pg.fillRect(p.x, p.y, 1.7, 1.7); }
    pg.globalAlpha = 1; if (wetOn && !calm) pr = requestAnimationFrame(rain); else pl = 0;
  };
  new IntersectionObserver((e) => { wetOn = e[0].isIntersecting; end.classList.toggle('still11', !wetOn); if (wetOn && !pr) pr = requestAnimationFrame(rain); }).observe(end);
  addEventListener('resize', () => { measure(); go(); }); if (calm) addEventListener('scroll', go, { passive: true });
  makeGrain(); fit(cv); [truck, shoes].forEach((i) => i.decode && i.decode().catch(() => {})); measure(); place(); go();
})();
