/* ANNEMI — Aperiodic
   The timeline in Chapter 04, drawn as a Möbius strip you can turn.
   Time runs once round the ring. The upper track is study, the lower one is
   medical, and volunteering runs between them; each is drawn as a signal.
   In the seam after the last year the band turns over, so the upper track
   comes back as the lower one. The band is drawn as a nebula of drifting gas
   and dust, tinted by whichever channel is live there; the
   three rings of bars inside it are a real FFT of the three channels,
   sampled month by month (frequency runs round each ring).

   Times are decimal years (2023.5 = mid-2023), rounded to the semester.
     LINE    the one line: where I was, stretch by stretch
               on     'study' | 'medical'
               thin   true = a quieter signal (homeschool)
               gappy  true = on and off, drawn as bursts
     SIDE    things that ran alongside the line
     NOTES   the captions: t = the moment they point at, on = which track.
             They place themselves, and only show on the part facing you.
*/
(function () {
  'use strict';

  const START = 2014, END = 2027;
  const BORN = 2002 + 8 / 12;                    // September 2002 — used for the ages

  const LINE = [
    { from: 2014.00, to: 2015.60, on: 'study' },
    { from: 2015.60, to: 2019.63, on: 'study', thin: true },
    { from: 2019.63, to: 2019.72, on: 'study' },
    { from: 2019.72, to: 2020.04, on: 'medical' },
    { from: 2020.04, to: 2020.40, on: 'study' },
    { from: 2020.40, to: 2023.04, on: 'medical', gappy: true },
    { from: 2023.04, to: 2023.38, on: 'study' },
    { from: 2023.38, to: 2024.04, on: 'medical' },
    { from: 2024.04, to: 2026.40, on: 'study' },
    { from: 2026.40, to: 2026.63, on: 'study', thin: true },
    { from: 2026.63, to: 2027.00, on: 'study' },
  ];

  const SIDE = [
    { from: 2015.60, to: 2019.60, on: 'medical', quiet: true },
    { from: 2020.85, to: 2023.75, on: 'volunteer', branch: 'medical' },
  ];

  const NOTES = [
    { t: 2014.80, on: 'study',     text: 'until 2015 · NWPU-affiliated schools, since primary' },
    { t: 2016.30, on: 'study',     text: '2015–2019 · homeschool' },
    { t: 2018.80, on: 'medical',   text: '2015–2019 · behavioural therapy, in hospital' },
    { t: 2019.67, on: 'study',     text: 'Aug 2019 · Miami University · Philosophy' },
    { t: 2019.88, on: 'medical',   text: 'Sept 2019 · medical withdrawal' },
    { t: 2020.22, on: 'study',     text: 'spring 2020 · online from March' },
    { t: 2021.70, on: 'medical',   text: '2020–2022 · in and out of hospital' },
    { t: 2021.50, on: 'volunteer', text: 'Nov 2020 – autumn 2023 · Ruguo Youth' },
    { t: 2022.75, on: 'volunteer', text: 'Chengdu, Chongqing, Xi’an' },
    { t: 2023.21, on: 'study',     text: 'spring 2023 · one semester' },
    { t: 2023.70, on: 'medical',   text: 'Apr 2023 → Jan 2024 · medical leave' },
    { t: 2025.85, on: 'study',     text: 'Jan 2024 – 2026 · B.S.E. Biomedical Engineering' },
    { t: 2026.82, on: 'study',     text: '2026 · Mount Sinai →' },
  ];

  const host = document.getElementById('path');
  if (!host) return;

  /* ---- geometry: a ring seen from a little above, with one half-twist ---- */
  const NS = 'http://www.w3.org/2000/svg';
  const W = 1280, H = 560, CX = 640, CY = 282;
  const R = 480;                                  // ring radius
  const TILT = 0.33, COS = Math.sqrt(1 - TILT * TILT);
  const HALF = 38;                                // half the width of the band
  const TRACK = { study: 19, volunteer: 0, medical: -19 };
  const COLOR = { study: 'var(--hot)', volunteer: 'var(--cyan)', medical: 'var(--path-med)' };
  const TH0 = 2, SEAM = 40;                       // degrees: where 2014 sits, and how long the turn-over is
  const K = (360 - SEAM - TH0) / (END - START);
  const TW0 = TH0 + K * (END - START) + 3, TW1 = 359;
  const TAU = 2 * Math.PI;
  const rad = (d) => d * Math.PI / 180;
  const th = (t) => TH0 + (t - START) * K;        // place on the band, in degrees
  const f1 = (n) => n.toFixed(1);
  const clamp = (n, a, b) => Math.min(b, Math.max(a, n));

  let rot = 0;                                    // how far the ring has been turned
  const scr = (a) => ((a + rot) % 360 + 360) % 360;   // where a place on the band is on screen (0 = far, 180 = near)
  const roll = (a) => {                           // how far the band has turned over at place a
    const s = clamp((a - TW0) / (TW1 - TW0), 0, 1);
    return 90 + 180 * (s * s * (3 - 2 * s));
  };
  const p3 = (a, v) => {
    const f = rad(roll(a)), r = R + v * Math.cos(f), s = rad(a + rot);
    return [-r * Math.sin(s), -r * Math.cos(s), v * Math.sin(f)];
  };
  const pt = (a, v) => { const p = p3(a, v); return [CX + p[0], CY + p[1] * TILT - p[2] * COS]; };
  const isFront = (a) => { const s = scr(a); return s > 90 && s < 270; };

  const el = (tag, attrs, text) => {
    const n = document.createElementNS(NS, tag);
    for (const k in attrs) n.setAttribute(k, attrs[k]);
    if (text != null) n.textContent = text;
    return n;
  };
  const svg = el('svg', { class: 'path-svg', 'aria-hidden': 'true', focusable: 'false' });
  const back = el('g', {}), front = el('g', {}), top = el('g', {}), fx = el('g', { class: 'path-fft' });
  svg.append(back, fx, front, top);

  // a polyline on the band, split between the far and near halves of the ring
  const trace = (pts, attrs) => {
    let d = '', cur = null, prev = null;
    const flush = () => { if (d) cur.append(el('path', Object.assign({ d }, attrs))); d = ''; };
    for (let i = 0; i < pts.length; i++) {
      const a = pts[i][0], p = pt(a, pts[i][1]);
      const g = isFront(i ? (a + pts[i - 1][0]) / 2 : a) ? front : back;
      if (g !== cur) { flush(); cur = g; if (prev) d = 'M' + f1(prev[0]) + ' ' + f1(prev[1]); }
      d += (d ? 'L' : 'M') + f1(p[0]) + ' ' + f1(p[1]);
      prev = p;
    }
    flush();
  };
  const arc = (a0, a1, v0, v1) => {
    const n = Math.max(1, Math.ceil(Math.abs(a1 - a0) / 0.6)), pts = [];
    for (let i = 0; i <= n; i++) pts.push([a0 + (a1 - a0) * i / n, v0 + (v1 - v0) * i / n]);
    return pts;
  };

  /* ---- the signals: worked out once, in band coordinates ---- */
  const DT = 0.005;                               // years between samples
  const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) - 0.5; };
  const WAVE = {
    study: (t) => Math.sin(TAU * 16 * t),
    volunteer: (t) => Math.sin(TAU * 7 * t),
    medical: (t, n) => 0.5 * Math.sin(TAU * 9 * t) + 0.38 * Math.sin(TAU * 23.7 * t + 1) + 0.95 * hash(n),
  };
  const signal = (from, to, on, amp, gappy, open) => {
    const pts = open ? [] : [[th(from), TRACK[on]]];
    for (let n = Math.ceil(from / DT - 1e-6); n * DT <= to + 1e-9; n++) {
      const t = n * DT;
      let env = open ? 1 : clamp(Math.min((t - from) / 0.04, (to - t) / 0.04), 0, 1);
      if (gappy) env *= Math.sin(TAU * 1.7 * t + 1) > 0.15 ? 1 : 0.1;
      pts.push([th(t), TRACK[on] + amp * env * WAVE[on](t, n)]);
    }
    if (!open) pts.push([th(to), TRACK[on]]);
    return pts;
  };

  const AMP = 9, JOG = 0.5;                       // JOG: degrees it takes to change track
  const waves = [], jumps = [], stops = [];
  SIDE.forEach((s) => {
    let from = s.from, to = s.to;
    if (s.branch) {
      const J = 1.1;
      jumps.push(arc(th(from), th(from) + J, TRACK[s.branch], TRACK[s.on]), arc(th(to) - J, th(to), TRACK[s.on], TRACK[s.branch]));
      from += J / K; to -= J / K;
    }
    waves.push({ on: s.on, w: s.quiet ? 1.3 : 2.1, al: s.quiet ? 0.75 : 1, pts: signal(from, to, s.on, s.quiet ? 4.5 : 7), attrs: { class: 'path-wave' + (s.quiet ? ' is-quiet' : ''), style: `stroke:${COLOR[s.on]}` } });
  });
  LINE.forEach((s, i) => {
    const prev = LINE[i - 1];
    let from = s.from;
    if (prev && prev.on !== s.on) {
      const a = th(from);
      jumps.push(arc(a, a + JOG, TRACK[prev.on], TRACK[s.on]));
      stops.push([a, TRACK[prev.on]], [a + JOG, TRACK[s.on]]);
      from += JOG / K;
    }
    waves.push({ on: s.on, w: s.thin ? 1.5 : 2.3, al: 1, pts: signal(from, s.to, s.on, s.thin ? 3.5 : AMP, s.gappy), attrs: { class: 'path-wave' + (s.thin ? ' is-thin' : ''), style: `stroke:${COLOR[s.on]}` } });
  });
  // …and on into the seam, where the band turns over
  const tSeam = START + (TW1 - 6 - TH0) / K;
  for (let i = 0; i < 6; i++) {
    const a = END + (tSeam - END) * i / 6, b = END + (tSeam - END) * (i + 1) / 6;
    waves.push({ on: 'study', w: 1.5, al: 0.8 - i * 0.13, pts: signal(a, b, 'study', AMP * (0.75 - i * 0.11), false, true),
      attrs: { class: 'path-wave is-thin', style: `stroke:${COLOR.study};opacity:${(0.8 - i * 0.13).toFixed(2)}` } });
  }

  /* ---- FFT of the three channels, month by month ---- */
  const narrowMq = window.matchMedia('(max-width: 720px)');
  const FFT = (function () {
    const N = (END - START) * 12, series = { study: [], volunteer: [], medical: [] };
    for (let i = 0; i < N; i++) {
      const t = START + (i + 0.5) / 12;
      const v = { study: 0, volunteer: 0, medical: 0 };
      LINE.concat(SIDE).forEach((s) => { if (t >= s.from && t < s.to) v[s.on] = Math.max(v[s.on], s.gappy ? 0.5 : 1); });
      for (const k in v) series[k].push(v[k]);
    }
    const lf = [], lp = {}; let hi = -Infinity;
    for (let k = 1; k <= N / 2; k++) lf.push(Math.log10(k / (END - START)));
    for (const key in series) {
      const x = series[key], mean = x.reduce((a, b) => a + b, 0) / N;
      lp[key] = lf.map((_, j) => {
        let re = 0, im = 0;
        for (let i = 0; i < N; i++) { const w = TAU * (j + 1) * i / N; re += (x[i] - mean) * Math.cos(w); im -= (x[i] - mean) * Math.sin(w); }
        return Math.log10(re * re + im * im + 1e-9);
      });
      hi = Math.max(hi, ...lp[key]);
    }
    const lo = hi - 5;
    // aperiodic exponent: the slope of the average spectrum in log–log
    const avg = lf.map((_, j) => (Math.max(lp.study[j], lo) + Math.max(lp.volunteer[j], lo) + Math.max(lp.medical[j], lo)) / 3);
    const mf = lf.reduce((a, b) => a + b, 0) / lf.length, mp = avg.reduce((a, b) => a + b, 0) / avg.length;
    let sxy = 0, sxx = 0;
    lf.forEach((f, j) => { sxy += (f - mf) * (avg[j] - mp); sxx += (f - mf) * (f - mf); });
    const level = {};                             // 0…1 per frequency bin, per channel
    for (const key in lp) level[key] = lp[key].map((v) => (clamp(v, lo, hi) - lo) / (hi - lo));
    return { level, bins: lf.length, exponent: -sxy / sxx };
  })();
  const HALO = { study: 150, volunteer: 110, medical: 70 };   // where each channel's spectrum sits, as a ring on the floor
  const HALO_LEN = 34;
  const label = el('text', { x: CX, y: CY + 3, class: 'path-fft-label', 'text-anchor': 'middle' }, 'FFT · 1/f');
  label.append(el('tspan', { dy: -4, 'font-size': 8 }, FFT.exponent.toFixed(1)));
  fx.append(label);

  /* ---- the band and the spectrum are particles, on a canvas under the lines ---- */
  const canvas = document.createElement('canvas');
  canvas.className = 'path-dust';
  canvas.setAttribute('aria-hidden', 'true');
  const ctx = canvas.getContext('2d');
  let seed = 20020904;
  const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
  const gauss = () => (rnd() + rnd() + rnd() - 1.5) * 1.15;   // roughly bell-shaped, about ±1.7
  // gas: big soft puffs · dust: small grains, a few of them bright · stars: the field behind
  const GAS = [], DUST = [], STARS = [];
  for (let i = 0; i < 680; i++) {
    GAS.push({ a: rnd() * 360, v: gauss() * HALF * 1.15, dr: gauss() * 26, dz: gauss() * 18, r: 24 + rnd() * 54, alpha: 0.06 + rnd() * 0.09, speed: 0.12 + rnd() * 0.35 });
  }
  for (let i = 0; i < 5200; i++) {
    DUST.push({ a: rnd() * 360, v: gauss() * HALF * 0.9, dr: gauss() * 11, dz: gauss() * 8, size: 0.9 + rnd() * rnd() * 2.4, alpha: 0.3 + rnd() * 0.7, speed: 0.25 + rnd() * 0.9, star: rnd() < 0.03 });
  }
  for (let i = 0; i < 170; i++) STARS.push({ x: rnd() * W, y: rnd() * H, size: 0.7 + rnd() * 1.5, alpha: 0.15 + rnd() * 0.5, ph: rnd() * TAU });
  const clump = (a) => 0.62 + 0.38 * Math.sin(rad(a) * 5 + 1.3) * Math.sin(rad(a) * 2 + 0.4);   // the cloud is denser in places
  // which channels are live at each half-degree of the band
  const LIVE = { study: [], volunteer: [], medical: [] };
  for (let i = 0; i < 720; i++) {
    const t = START + (i / 2 - TH0) / K;
    for (const k in LIVE) LIVE[k][i] = LINE.concat(SIDE).some((s) => s.on === k && t >= s.from && t < s.to);
  }
  const tintAt = (a, v, reach) => {
    const bin = Math.floor(a * 2) % 720;
    let tint = 'base', best = reach;
    for (const key in TRACK) { const d = Math.abs(v - TRACK[key]); if (LIVE[key][bin] && d < best) { best = d; tint = key; } }
    return tint;
  };
  const proj = (a, v, dr, dz) => {
    const f = rad(roll(a)), r = R + v * Math.cos(f) + dr, s = rad(a + rot);
    return [CX - r * Math.sin(s), CY - r * Math.cos(s) * TILT - (v * Math.sin(f) + dz) * COS];
  };

  let PAINT = {}, GLOW = {}, dark = false, clock = 0;
  const TONES = ['base', 'study', 'volunteer', 'medical'];
  let tone = null;                                // halftone buffers, one per colour
  const glow = (color) => {                       // a soft round sprite in one colour
    const c = document.createElement('canvas'); c.width = c.height = 64;
    const g = c.getContext('2d'), grad = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    grad.addColorStop(0, color); grad.addColorStop(1, 'transparent');
    g.globalAlpha = 1; g.fillStyle = grad; g.fillRect(0, 0, 64, 64);
    g.globalCompositeOperation = 'destination-in';   // ease the falloff so the edge is never visible
    const fade = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    fade.addColorStop(0, 'rgba(0,0,0,1)'); fade.addColorStop(0.5, 'rgba(0,0,0,0.45)'); fade.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = fade; g.fillRect(0, 0, 64, 64);
    return c;
  };
  const inks = () => {
    const cs = getComputedStyle(host);
    dark = document.documentElement.dataset.theme === 'ink';
    PAINT = { ink: cs.getPropertyValue('--ink').trim(), base: dark ? '#8E7BFF' : '#B9A2FF', study: cs.getPropertyValue('--hot').trim(), volunteer: cs.getPropertyValue('--cyan').trim(), medical: cs.getPropertyValue('--path-med').trim() };
    GLOW = {};
    for (const k in PAINT) GLOW[k] = glow(PAINT[k]);
  };
  new MutationObserver(() => { inks(); paint(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });

  function paint() {
    const box = host.getBoundingClientRect(), dpr = Math.min(1.5, window.devicePixelRatio || 1);
    const cw = Math.round(box.width * dpr), ch = Math.round(box.width * VB.h / VB.w * dpr);
    if (!cw) return;
    if (canvas.width !== cw || canvas.height !== ch) { canvas.width = cw; canvas.height = ch; }
    const k = cw / VB.w;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, cw, ch);
    ctx.setTransform(k, 0, 0, k, -VB.x * k, -VB.y * k);
    ctx.globalCompositeOperation = dark ? 'lighter' : 'source-over';

    // the field of stars behind everything
    const HUES = ['study', 'volunteer', 'medical'];   // on paper nothing is drawn in ink: black specks read as dirt
    for (let i = 0; i < STARS.length; i++) {
      const st = STARS[i];
      ctx.fillStyle = PAINT[dark ? 'ink' : HUES[i % 3]];
      ctx.globalAlpha = st.alpha * (0.6 + 0.4 * Math.sin(clock * 1.3 + st.ph)) * (dark ? 1 : 0);
      ctx.fillRect(st.x, st.y, st.size, st.size);
    }

    // gas — glowing puffs at night; on paper, where blur just looks like a stain, crisp halftone dots
    if (dark) {
      for (let i = 0; i < GAS.length; i++) {
        const g = GAS[i], a = ((g.a % 360) + 360) % 360;
        const p = proj(a, g.v, g.dr, g.dz), near = (1 - Math.cos(rad(a + rot))) / 2;
        const r = g.r * (0.8 + 0.5 * near);
        ctx.globalAlpha = g.alpha * clump(a) * (0.55 + 0.45 * near) * 2.3;
        ctx.drawImage(GLOW[tintAt(a, g.v, 24)], p[0] - r, p[1] - r, r * 2, r * 2);
      }
    } else {
      const PITCH = 7.5, cols = Math.ceil(VB.w / PITCH) + 1, rows = Math.ceil(VB.h / (PITCH * 0.866)) + 1;
      if (!tone || tone.n !== cols * rows) tone = { n: cols * rows, f: TONES.map(() => new Float32Array(cols * rows)) };
      tone.f.forEach((f) => f.fill(0));
      const RY = PITCH * 0.866;                    // rows are staggered, like a printed screen
      for (let i = 0; i < GAS.length; i++) {
        const g = GAS[i], a = ((g.a % 360) + 360) % 360;
        const p = proj(a, g.v, g.dr, g.dz), near = (1 - Math.cos(rad(a + rot))) / 2;
        const r = g.r * (0.8 + 0.5 * near), wgt = g.alpha * clump(a) * (0.55 + 0.45 * near);
        const f = tone.f[TONES.indexOf(tintAt(a, g.v, 24))];
        const r0 = Math.max(0, Math.floor((p[1] - r - VB.y) / RY)), r1 = Math.min(rows - 1, Math.ceil((p[1] + r - VB.y) / RY));
        for (let row = r0; row <= r1; row++) {
          const y = VB.y + row * RY, off = row % 2 ? PITCH / 2 : 0;
          const c0 = Math.max(0, Math.floor((p[0] - r - VB.x - off) / PITCH)), c1 = Math.min(cols - 1, Math.ceil((p[0] + r - VB.x - off) / PITCH));
          for (let c = c0; c <= c1; c++) {
            const dx = VB.x + off + c * PITCH - p[0], dy = y - p[1], q = 1 - (dx * dx + dy * dy) / (r * r);
            if (q > 0) f[row * cols + c] += wgt * q * q;
          }
        }
      }
      ctx.globalAlpha = 0.5;
      TONES.forEach((hue, h) => {
        ctx.fillStyle = PAINT[hue];
        ctx.beginPath();
        for (let row = 0; row < rows; row++) {
          const y = VB.y + row * RY, off = row % 2 ? PITCH / 2 : 0;
          for (let c = 0; c < cols; c++) {
            const i = row * cols + c;
            let total = 0, top = 0, best = 0;
            for (let t = 0; t < TONES.length; t++) { const v = tone.f[t][i]; total += v; if (v > best) { best = v; top = t; } }
            if (top !== h || total < 0.07) continue;
            const rr = PITCH * 0.44 * Math.min(1, Math.sqrt((total - 0.05) * 1.25));
            const x = VB.x + off + c * PITCH;
            ctx.moveTo(x + rr, y); ctx.arc(x, y, rr, 0, TAU);
          }
        }
        ctx.fill();
      });
    }

    // the spectrum: three rings of bars lying on the floor inside the band, round a faint core
    if (!narrow) {
      if (dark) { ctx.globalAlpha = 0.5; ctx.drawImage(GLOW.base, CX - 150, CY - 150 * TILT, 300, 300 * TILT); }
      for (const key in HALO) {
        ctx.fillStyle = PAINT[key];
        FFT.level[key].forEach((lv, j) => {
          const s = rad(j / FFT.bins * 360 + rot), near = (1 - Math.cos(s)) / 2;
          ctx.globalAlpha = 0.3 + 0.55 * near;
          for (let d = 0; d <= lv * HALO_LEN; d += 4.5) {
            const r = HALO[key] + d;
            ctx.fillRect(CX - r * Math.sin(s) - 1.1, CY - r * Math.cos(s) * TILT - 1.1, 2.2, 2.2);
          }
        });
      }
    }

    // dust, and the few bright grains
    for (let i = 0; i < DUST.length; i++) {
      const d = DUST[i], a = ((d.a % 360) + 360) % 360;
      const p = proj(a, d.v, d.dr, d.dz), near = (1 - Math.cos(rad(a + rot))) / 2;
      const near13 = tintAt(a, d.v, 13), tint = near13 !== 'base' ? near13 : dark ? 'ink' : HUES[i % 3];
      const size = d.size * (0.75 + 0.6 * near);
      const alpha = d.alpha * (0.35 + 0.65 * near) * (0.5 + 0.5 * clump(a));
      if (!dark) {
        if (!d.star) continue;
        const arm = size * 2.6, thick = Math.max(1, size * 0.55);
        ctx.fillStyle = PAINT[tint]; ctx.globalAlpha = 0.95;
        ctx.fillRect(p[0] - arm, p[1] - thick / 2, arm * 2, thick);
        ctx.fillRect(p[0] - thick / 2, p[1] - arm, thick, arm * 2);
        continue;
      }
      if (d.star) {
        const r = size * 4.5;
        ctx.globalAlpha = alpha * 0.9;
        ctx.drawImage(GLOW[tint], p[0] - r, p[1] - r, r * 2, r * 2);
      }
      ctx.fillStyle = PAINT[tint];
      ctx.globalAlpha = alpha * (near13 === 'base' ? 0.6 : 0.85);
      ctx.fillRect(p[0] - size / 2, p[1] - size / 2, size, size);
    }

    // the signals: strings of light, with pulses running along them in the direction of time
    for (let i = 0; i < waves.length; i++) {
      const w = waves[i], sprite = GLOW[w.on];
      for (let j = 0; j < w.pts.length; j++) {
        const a = w.pts[j][0], p = pt(a, w.pts[j][1]), near = (1 - Math.cos(rad(a + rot))) / 2;
        const pulse = 0.72 + 0.28 * Math.sin(rad(a) * 26 - clock * 2.4);
        const lit = dark ? w.al * pulse * (0.5 + 0.5 * near) : Math.min(1, w.al + 0.15);
        const size = w.w * (0.8 + 0.55 * near) * (dark ? 1 : 0.75 + 0.45 * pulse);
        if (dark && j % 3 === 0) {
          const r = size * (dark ? 4.2 : 3.2);
          ctx.globalAlpha = lit * (dark ? 0.2 : 0.13);
          ctx.drawImage(sprite, p[0] - r, p[1] - r, r * 2, r * 2);
        }
        ctx.fillStyle = PAINT[w.on];
        ctx.globalAlpha = lit;
        ctx.fillRect(p[0] - size / 2, p[1] - size / 2, size, size);
        if (dark) {                               // a white-hot core
          ctx.fillStyle = '#fff';
          ctx.globalAlpha = lit * 0.55;
          ctx.fillRect(p[0] - size * 0.22, p[1] - size * 0.22, size * 0.44, size * 0.44);
        }
      }
    }
    // changing track: a short trail of sparks between two bright points
    const hueOf = (v) => (v > 10 ? 'study' : v < -10 ? 'medical' : 'volunteer');
    for (let i = 0; i < jumps.length; i++) {
      const j = jumps[i], a0 = j[0], a1 = j[j.length - 1];
      for (let n = 1; n < 8; n++) {                // leaves in one channel's colour, arrives in the other's
        const p = pt(a0[0] + (a1[0] - a0[0]) * n / 8, a0[1] + (a1[1] - a0[1]) * n / 8);
        ctx.fillStyle = PAINT[hueOf(n < 4 ? a0[1] : a1[1])];
        ctx.globalAlpha = 0.85;
        ctx.fillRect(p[0] - 0.9, p[1] - 0.9, 1.8, 1.8);
      }
    }
    for (let i = 0; i < stops.length; i++) {
      const hue = hueOf(stops[i][1]);
      const p = pt(stops[i][0], stops[i][1]), near = (1 - Math.cos(rad(stops[i][0] + rot))) / 2, r = 6 + 4 * near;
      if (dark) { ctx.globalAlpha = 0.9; ctx.drawImage(GLOW[hue], p[0] - r, p[1] - r, r * 2, r * 2); }
      ctx.globalAlpha = 1;
      ctx.fillStyle = dark ? '#fff' : PAINT[hue];
      const dot = dark ? 1.4 : 2.4;
      ctx.fillRect(p[0] - dot, p[1] - dot, dot * 2, dot * 2);
    }
    ctx.globalAlpha = 1;
  }

  /* ---- drawing one frame ---- */
  let VB = { x: 0, y: 0, w: W, h: H }, narrow = false;
  const edge = (x, sign, side) => {               // y of the band's upper (-1) or lower (+1) edge at x, near (+1) or far (-1) side
    const e = Math.sqrt(Math.max(0, 1 - ((x - CX) / R) * ((x - CX) / R)));
    return CY + side * e * R * TILT + sign * HALF * COS;
  };
  const hits = (r, list) => list.some((o) => r.x0 < o.x1 && r.x1 > o.x0 && r.y0 < o.y1 && r.y1 > o.y0);

  function render() {
    back.replaceChildren(); front.replaceChildren(); top.replaceChildren();
    paint();

    // years round the outside, with my age on 1 January
    const cw = narrow ? 9.4 : 7.1, placed = [];
    for (let y = START; y <= END; y++) {
      const a = th(y), s = rad(scr(a));
      trace(arc(a, a, -HALF, HALF), { class: 'path-tick' });
      let nx = -Math.sin(s) * TILT, ny = -Math.cos(s);
      const len = Math.hypot(nx, ny); nx /= len; ny /= len;
      const c = pt(a, 0), out = HALF * COS * Math.abs(ny) + 16;   // clear of the band's outer edge
      const x = c[0] + nx * out, yy = c[1] + ny * out + 4 + 5 * ny;
      const anchor = nx < -0.5 ? 'end' : nx > 0.5 ? 'start' : 'middle';
      const label = el('text', { x: f1(x), y: f1(yy), class: 'path-year', 'text-anchor': anchor }, String(y));
      label.append(el('tspan', { class: 'path-age', dx: 6 }, String(Math.floor(y - BORN))));
      top.append(label);
      const lw = 8 * cw, x0 = anchor === 'end' ? x - lw : anchor === 'start' ? x : x - lw / 2;
      placed.push({ x0: x0 - 4, x1: x0 + lw + 4, y0: yy - 12, y1: yy + 5 });
    }


    // captions: only on the part facing you (or facing away), never on the squeezed sides
    if (!narrow) placed.push({ x0: CX - 190, x1: CX + 190, y0: CY - 58, y1: CY + 58 });   // the spectrum
    NOTES.map((n) => {
      const a = th(n.t), c = Math.cos(rad(scr(a)));
      return { n, a, c, vis: clamp((Math.abs(c) - 0.16) / 0.2, 0, 1) };
    }).filter((o) => o.vis > 0 && !(narrow && o.c > 0)).sort((p, q) => Math.abs(q.c) - Math.abs(p.c)).forEach((o) => {
      const n = o.n, p = pt(o.a, TRACK[n.on]);
      if (p[0] < VB.x + 12 || p[0] > VB.x + VB.w - 12) return;   // its moment is out of view
      const up = n.on !== 'medical', side = o.c < 0 ? 1 : -1;
      const tw = n.text.length * cw;
      const x = clamp(p[0], VB.x + 6 + tw / 2, VB.x + VB.w - 6 - tw / 2);
      const outside = (side === 1) !== up;         // outside the ring, where the years are
      const xs = [x - tw / 2, x, x + tw / 2];
      const base = up
        ? Math.min(...xs.map((v) => edge(v, -1, side))) - (outside ? 38 : 12)
        : Math.max(...xs.map((v) => edge(v, 1, side))) + (outside ? 44 : 20);
      for (let row = 0; row < 6; row++) {
        const y = base + (up ? -1 : 1) * row * 17;
        const box = { x0: x - tw / 2 - 7, x1: x + tw / 2 + 7, y0: y - 11, y1: y + 5 };
        const lx = clamp(p[0], x - tw / 2 + 6, x + tw / 2 - 6);
        const lead = { x0: Math.min(lx, p[0]) - 2, x1: Math.max(lx, p[0]) + 2, y0: up ? y + 5 : p[1], y1: up ? p[1] : y - 11 };
        if (box.y0 < VB.y + 2 || box.y1 > VB.y + VB.h - 2) break;
        // inside the ring: stop before running into the band on the other side
        if (!outside && (up ? box.y0 < Math.max(...xs.map((v) => edge(v, 1, -1))) + 4 : box.y1 > Math.min(...xs.map((v) => edge(v, -1, 1))) - 4)) break;
        if (hits(box, placed) || hits(lead, placed.filter((r) => r.text))) continue;
        top.append(el('line', { x1: f1(p[0]), y1: f1(p[1] + (up ? -4 : 4)), x2: f1(lx), y2: f1(up ? y + 5 : y - 12), class: 'path-lead', opacity: (0.45 * o.vis).toFixed(2) }));
        top.append(el('text', { x: f1(x), y: f1(y), class: 'path-note', 'text-anchor': 'middle', opacity: o.vis.toFixed(2) }, n.text));
        box.text = true;
        placed.push(box, lead);
        break;
      }
    });
  }

  /* ---- fitting: the whole ring on wide screens, the near arc on narrow ones ---- */
  function fit() {
    narrow = narrowMq.matches;
    VB = narrow ? { x: CX - 250, y: CY - 26, w: 500, h: 330 } : { x: 0, y: 0, w: W, h: H };
    svg.setAttribute('viewBox', `${VB.x} ${VB.y} ${VB.w} ${VB.h}`);
    svg.classList.toggle('is-narrow', narrow);
    render();
  }
  narrowMq.addEventListener('change', fit);

  /* ---- turning it ---- */
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  let drag = null, vel = 0, frame = 0;
  const draw = () => { if (!frame) frame = requestAnimationFrame(() => { frame = 0; render(); }); };
  const coast = () => {
    if (drag || Math.abs(vel) < 0.03) return;
    rot += vel; vel *= 0.93; render();
    requestAnimationFrame(coast);
  };
  svg.addEventListener('pointerdown', (e) => {
    if (e.button) return;
    drag = { x: e.clientX }; vel = 0;
    svg.setPointerCapture(e.pointerId);
    svg.classList.add('is-dragging');
  });
  svg.addEventListener('pointermove', (e) => {
    if (!drag) return;
    const d = (e.clientX - drag.x) / (svg.getBoundingClientRect().width / VB.w) / R * 180 / Math.PI;
    drag.x = e.clientX; rot += d; vel = d; draw();
  });
  const drop = () => {
    if (!drag) return;
    drag = null; svg.classList.remove('is-dragging');
    if (!still.matches) requestAnimationFrame(coast); else vel = 0;
  };
  svg.addEventListener('pointerup', drop);
  svg.addEventListener('pointercancel', drop);
  const group = host.closest('.path-scroll') || host;
  group.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    e.preventDefault();
    rot += e.key === 'ArrowRight' ? 8 : -8; draw();
  });

  /* ---- key ---- */
  const key = document.createElement('p');
  key.className = 'path-key';
  key.innerHTML = '<span style="--c:var(--hot)">Study</span><span style="--c:var(--cyan)">Volunteer</span>' +
    '<span style="--c:var(--path-med)">Medical</span><span class="path-key-age">Year <b>Age</b></span>' +
    '<span class="path-key-hint">drag to turn ↔</span>';

  host.append(canvas, svg);
  inks();
  new ResizeObserver(() => paint()).observe(host);

  // the dust drifts slowly round the band while the figure is on screen
  let seen = false, last = 0;
  const drift = (now) => {
    if (!seen) { last = 0; return; }
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 0; last = now;
    for (let i = 0; i < DUST.length; i++) DUST[i].a += DUST[i].speed * dt;
    for (let i = 0; i < GAS.length; i++) GAS[i].a += GAS[i].speed * dt;
    clock += dt;
    paint();
    requestAnimationFrame(drift);
  };
  new IntersectionObserver((entries) => {
    const on = entries[0].isIntersecting && !still.matches;
    if (on && !seen) { seen = true; requestAnimationFrame(drift); } else if (!on) seen = false;
  }).observe(host);
  host.after(key);
  window.__pathTurn = (deg) => { rot = deg; render(); };   // handy from the console: __pathTurn(90)
  fit();
})();
