/* Research posters: a reading glass. Ruguo Youth: prints on twine that can be pulled. */
(() => {
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  const glass = document.createElement('div');
  glass.className = 'glass';
  glass.setAttribute('aria-hidden', 'true');
  document.body.appendChild(glass);
  const off = () => glass.classList.remove('is-on');
  document.querySelectorAll('.pinned a').forEach((a) => {
    const img = a.querySelector('img');
    a.addEventListener('pointermove', (e) => {
      const r = img.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      if (x < 0 || y < 0 || x > 1 || y > 1) return off();
      const w = Math.max(r.width * 2.4, 1700), h = w * r.height / r.width, half = glass.clientWidth / 2;
      glass.style.backgroundImage = `url("${img.currentSrc || img.src}")`;
      glass.style.backgroundSize = `${w}px ${h}px`;
      glass.style.backgroundPosition = `${half - x * w}px ${half - y * h}px`;
      glass.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
      glass.classList.add('is-on');
    });
    a.addEventListener('pointerleave', off);
  });
  addEventListener('scroll', off, { passive: true });
})();

/* Two lengths of twine. Pull one down and it springs back; push it sideways and the prints
   slide along and swing. A short press on a print still opens it. */
(() => {
  const lines = document.querySelector('.lines');
  if (!lines) return;
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const all = [];
  let held = null, raf = 0, last = 0;

  lines.querySelectorAll('.line').forEach((el, n) => {
    const L = {
      el, n, paths: [...el.querySelectorAll('.twine path')], W: 0, w: 0,
      x: 0, vx: 0, goal: null,            // how far the prints have slid
      d: 0, vd: 0, at: 0,                 // how far the twine is pulled down, and where
      ends: n ? [8, 5] : [5, 9],
      prints: [...el.querySelectorAll('.ra-panel')].map((f) => ({ f, card: f.querySelector('.print'), s: +f.style.getPropertyValue('--x'), a: 0, va: 0 })),
    };
    [0, 1].forEach((k) => {
      const nail = document.createElement('span');
      nail.className = 'nail'; nail.style.cssText = `${k ? 'right' : 'left'}:0;top:${L.ends[k]}px`;
      el.append(nail);
    });
    L.span = () => (L.prints[L.prints.length - 1].s + 1) * L.w;
    L.range = () => { const a = 8, b = L.W - L.span() - 8; return [Math.min(a, b), Math.max(a, b)]; };
    all.push(L);

    el.addEventListener('dragstart', (e) => e.preventDefault());
    el.addEventListener('pointerdown', (e) => {
      if (e.button || held) return;
      const box = el.getBoundingClientRect();
      held = { L, id: e.pointerId, x0: e.clientX, y0: e.clientY, from: L.x, d0: L.d, px: clamp(e.clientX - box.left, L.W * 0.06, L.W * 0.94), moved: false, lx: e.clientX, lt: e.timeStamp };
    });
    el.addEventListener('click', (e) => { if (L.dragged) { e.preventDefault(); e.stopPropagation(); L.dragged = false; } }, true);
    L.prints.forEach((p) => {
      p.f.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse' && !held && !still.matches) { p.va += (e.offsetX < L.w / 2 ? -1 : 1) * 42; wake(); } });
      p.f.addEventListener('focusin', () => {
        if (!p.f.querySelector(':focus-visible')) return;
        const left = p.s * L.w;
        L.goal = clamp(L.x, 8 - left, L.W - L.w - 8 - left); wake();
      });
    });
  });

  addEventListener('pointermove', (e) => {
    if (!held || e.pointerId !== held.id) return;
    const { L } = held, dx = e.clientX - held.x0, dy = e.clientY - held.y0;
    if (!held.moved) {
      if (Math.hypot(dx, dy) < 6) return;
      held.moved = L.dragged = true; L.goal = null; L.vx = L.vd = 0; L.at = held.px;
      lines.classList.add('is-held');
      try { L.el.setPointerCapture(e.pointerId); } catch {}
    }
    const [lo, hi] = L.range(), want = held.from + dx;
    const x = want < lo ? lo - (lo - want) * 0.35 : want > hi ? hi + (want - hi) * 0.35 : want;
    const dt = Math.max(8, e.timeStamp - held.lt) / 1000;
    const v = (x - L.x) / dt;
    shake(L, v - L.vx); L.vx = v; L.x = x; held.lt = e.timeStamp;
    // the further the twine is pulled, the harder it pulls back
    const pull = held.d0 + dy;
    L.d = Math.sign(pull) * 130 * (1 - Math.exp(-Math.abs(pull) / 130));
    L.at = clamp(held.px + dx, L.W * 0.06, L.W * 0.94);
    wake();
  });
  const drop = (e) => {
    if (!held || e.pointerId !== held.id) return;
    const { L } = held;
    if (e.timeStamp - held.lt > 90) L.vx = 0;
    L.vx = clamp(L.vx, -1600, 1600);
    held = null; lines.classList.remove('is-held');
    setTimeout(() => { L.dragged = false; }, 0);  // the click, if any, has come by then
    if (still.matches) { L.d = L.vx = 0; }
    wake();
  };
  addEventListener('pointerup', drop);
  addEventListener('pointercancel', drop);

  const shake = (L, dv) => { if (!still.matches) L.prints.forEach((p) => { p.va = clamp(p.va + dv * 0.09, -190, 190); }); };

  function step(L, dt) {
    let busy = false;
    const mine = held && held.L === L && held.moved;
    if (!mine) {
      const [lo, hi] = L.range(), before = L.vx;
      const to = L.goal !== null ? L.goal : L.x < lo ? lo : L.x > hi ? hi : null;
      if (to !== null) {
        L.vx += ((to - L.x) * 90 - L.vx * 17) * dt;
        if (Math.abs(to - L.x) < 0.4 && Math.abs(L.vx) < 6) { L.x = to; L.vx = 0; L.goal = null; }
      } else L.vx *= Math.exp(-3.2 * dt);
      if (Math.abs(L.vx) < 3 && to === null) L.vx = 0;
      L.x += L.vx * dt;
      shake(L, (L.vx - before) * 0.6);
      L.vd += (-L.d * 210 - L.vd * 5.5) * dt;
      L.d += L.vd * dt;
      if (Math.abs(L.d) < 0.15 && Math.abs(L.vd) < 3) L.d = L.vd = 0;
      busy = !!(L.vx || L.d || L.goal !== null);
    } else L.vx *= Math.exp(-6 * dt);
    L.prints.forEach((p) => {
      p.va += (-p.a * 62 - p.va * 3.4) * dt;
      p.a += p.va * dt;
      if (Math.abs(p.a) < 0.05 && Math.abs(p.va) < 0.6) p.a = p.va = 0; else busy = true;
    });
    return busy;
  }

  // Height of the twine at x: it hangs under its own weight and under each print,
  // so it is steepest at the nails and bends a little at every peg.
  function low(L, x) {
    const W = L.W, u = clamp(x / W, 0, 1), sag = clamp(W * 0.045, 24, 46);
    let load = 0;
    L.prints.forEach((p) => {
      const at = L.x + (p.s + 0.5) * L.w;
      if (at > 0 && at < W) load += x < at ? u * (1 - at / W) : (at / W) * (1 - u);
    });
    const k = clamp(L.at / W, 0.05, 0.95), t = u < k ? u / k : (1 - u) / (1 - k);
    return L.ends[0] * (1 - u) + L.ends[1] * u + sag * (1.2 * u * (1 - u) + 0.95 * load) + L.d * Math.pow(t, 0.92);
  }
  function draw(L) {
    let d = '';
    const over = matchMedia('(max-width: 760px)').matches ? 40 : 0;
    const pts = [];
    for (let i = 0; i <= 90; i++) pts.push([L.W * i / 90, low(L, L.W * i / 90)]);
    if (over) {                                // carry on in the same direction, off the screen
      const m = pts.length - 1, run = L.W / 90;
      pts.push([L.W + over, pts[m][1] + (pts[m][1] - pts[m - 1][1]) / run * over]);
      pts.unshift([-over, pts[0][1] - (pts[1][1] - pts[0][1]) / run * over]);
    }
    d = 'M' + pts.map((q) => q[0].toFixed(1) + ',' + q[1].toFixed(1)).join('L');
    L.paths.forEach((p) => p.setAttribute('d', d));
    L.prints.forEach((p) => {
      const x = L.x + p.s * L.w, mid = x + L.w / 2;
      const lean = Math.atan2(low(L, mid + 8) - low(L, mid - 8), 16) * 9;
      p.f.style.transform = `translate(${x.toFixed(1)}px, ${(low(L, mid) + 8).toFixed(1)}px)`;
      p.card.style.setProperty('--a', (p.a + lean).toFixed(2) + 'deg');
    });
  }
  function frame(now) {
    const dt = Math.min(0.05, (now - last) / 1000 || 0.016); last = now;
    let busy = !!(held && held.moved);
    all.forEach((L) => { for (let i = 0; i < 4; i++) busy = step(L, dt / 4) || busy; draw(L); });
    raf = busy ? requestAnimationFrame(frame) : 0;
  }
  const wake = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } };

  new ResizeObserver(() => {
    all.forEach((L) => {
      const w = parseFloat(getComputedStyle(lines).getPropertyValue('--w')), W = L.el.clientWidth;
      if (W === L.W && w === L.w) return;
      L.W = W; L.w = w; L.vx = 0; L.goal = null;
      const [lo, hi] = L.range(), fits = L.span() + 16 <= W;
      L.x = fits ? (L.n ? hi : lo) : L.n ? Math.max(lo, -w * 0.42) : hi;
      draw(L);
    });
  }).observe(lines);
  lines.classList.add('is-live');

  // once, on arriving: a small tug, to show that the twine gives
  new IntersectionObserver((es, o) => {
    if (!es[0].isIntersecting) return;
    o.disconnect();
    if (!still.matches) all.forEach((L) => setTimeout(() => { L.at = L.W * (L.n ? 0.66 : 0.36); L.vd = 330; shake(L, L.n ? 300 : -300); wake(); }, 700 + L.n * 260));
  }, { threshold: 0.5 }).observe(lines);
})();
