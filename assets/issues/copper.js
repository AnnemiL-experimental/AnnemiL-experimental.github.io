/* February 2026: the copper orchid with a vertebra in it, worked out pixel by pixel (after gallery 2026-02-24_1555_1) and the brass vertebra (2026-02-17_1720). */
(function (out) {
  const cl = (x) => x < 0 ? 0 : x > 1 ? 1 : x, ss = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); }, mix = (a, b, t) => a + (b - a) * t;
  const h = (x, y, s) => { const v = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return v - Math.floor(v); };
  const noise = (x, y, s) => { const i = Math.floor(x), j = Math.floor(y), u = ss(0, 1, x - i), v = ss(0, 1, y - j); return mix(mix(h(i, j, s), h(i + 1, j, s), u), mix(h(i, j + 1, s), h(i + 1, j + 1, s), u), v); };
  const fbm = (x, y, s) => noise(x, y, s) * .5 + noise(x * 2.1, y * 2.1, s + 1) * .28 + noise(x * 4.3, y * 4.3, s + 2) * .15 + noise(x * 9, y * 9, s + 3) * .07;
  const curve = (P, shut) => { const R = [], n = P.length, at = (i) => shut ? P[(i + n) % n] : P[Math.max(0, Math.min(n - 1, i))]; for (let i = 0; i < (shut ? n : n - 1); i++) { const [a, b, c, d] = [at(i - 1), at(i), at(i + 1), at(i + 2)]; for (let k = 0; k < 8; k++) { const t = k / 8, t2 = t * t, t3 = t2 * t; R.push([0, 1].map((q) => .5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t2 + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t3))); } } return R; };
  const unit = (P) => P.map(([x, y]) => [(x - 63) / 477, (y - 131) / 477]);
  // four petals; where two meet the saw turns a sharp corner
  const PETALS = [[[218, 276], [214, 200], [240, 144], [290, 131], [338, 148], [362, 200], [354, 270]], [[354, 270], [385, 244], [420, 233], [480, 256], [526, 308], [540, 362], [512, 424], [446, 484], [418, 518], [398, 545], [366, 546], [331, 516]], [[331, 516], [328, 556], [304, 600], [262, 608], [218, 590], [203, 552], [203, 514]], [[203, 514], [176, 522], [160, 504], [157, 474], [112, 446], [76, 396], [63, 330], [88, 278], [134, 242], [176, 228], [195, 250], [218, 276]]];
  const OUT = unit([].concat(...PETALS.map((p) => curve(p)))), RIDGE = unit(curve([[247, 357], [241, 384], [226, 404], [215, 424], [226, 436], [246, 433], [252, 456], [260, 482], [268, 500], [277, 480], [284, 452], [300, 436], [330, 441], [334, 430], [318, 416], [330, 402], [320, 381], [296, 364], [292, 384], [281, 379], [270, 391], [259, 380]], true));
  const BONE = curve([[392, 533], [430, 526], [472, 538], [486, 572], [470, 614], [494, 636], [518, 648], [508, 658], [462, 640], [456, 658], [445, 646], [430, 664], [421, 694], [406, 697], [406, 642], [394, 630], [378, 640], [386, 619], [338, 614], [334, 603], [385, 606], [378, 570]], true).map(([x, y]) => [(x - 331) / 190, (y - 524) / 190]), HOLE = curve([[405, 601], [427, 592], [450, 601], [447, 618], [428, 632], [409, 619]], true).map(([x, y]) => [(x - 331) / 190, (y - 524) / 190]);
  // the oxide as it thickens: orange, red, purple, blue, green, black
  const RAMP = [[0, 206, 122, 80], [.16, 236, 146, 66], [.28, 218, 88, 58], [.4, 172, 54, 84], [.52, 112, 52, 100], [.63, 46, 62, 98], [.74, 40, 98, 100], [.84, 74, 120, 104], [.95, 62, 60, 66], [1.12, 30, 29, 33]];
  const tone = (u) => { if (u >= 1.12) return [30, 29, 33]; let i = 1; while (RAMP[i][0] < u) i++; const A = RAMP[i - 1], B = RAMP[i], t = (u - A[0]) / (B[0] - A[0]); return [mix(A[1], B[1], t), mix(A[2], B[2], t), mix(A[3], B[3], t)]; };
  // where the real one was heated, and how much
  const HOT = [[.14, .48, .2, .72], [.8, .48, .24, 1.35], [.47, .1, .16, .5], [.47, .24, .1, .95], [.42, .84, .13, .62], [.42, .98, .07, 1.25], [.43, .62, .14, 1.12], [.05, .3, .1, 1.3], [.3, .7, .12, .55], [.68, .8, .1, .5], [.38, .38, .08, .42], [.64, .5, .07, .2], [.92, .68, .1, .4]];
  const goal = (u, v) => { let a = .0001, b = .0001 * .8; for (const [x, y, r, t] of HOT) { const w = Math.exp(-((u - x) ** 2 + (v - y) ** 2) / (r * r)); a += w; b += w * t; } return b / a; };
  // a sheet n × n, showing -.1 … 1.1 each way
  const make = (n, brass, ridge) => {
    const T = { n, brass, sh: new Float32Array(n * n), a: new Float32Array(n * n), b: new Float32Array(n * n), rg: new Float32Array(n * n), H: new Float32Array(n * n) }, F = brass ? 11 : 8;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const u = i / n * 1.2 - .1, v = j / n * 1.2 - .1, o = j * n + i, X = u * F, Y = v * F, ci = Math.floor(X), cj = Math.floor(Y); let best = 9, dx = 0, dy = 0;
      for (let p = -1; p < 2; p++) for (let q = -1; q < 2; q++) { const a = ci + p + h(ci + p, cj + q, 3), b = cj + q + h(ci + p, cj + q, 8), d = (X - a) ** 2 + (Y - b) ** 2; if (d < best) { best = d; dx = X - a; dy = Y - b; } }
      const k = brass ? .17 : .055; T.sh[o] = .9 + k * (dx * .7 + dy * .8) + (brass ? .3 : .14) * (noise(u * 5 + v * 2, v * 3, 5) - .5) * 2 + .07 * (noise(u * 26, v * 190, 6) - .5) * 2;
      T.a[o] = fbm(u * 6 + 1.4 * noise(u * 3, v * 3, 21), v * 6 + 1.4 * noise(u * 3 + 5, v * 3, 22), 11); T.b[o] = fbm(u * 9, v * 12, 31);
    }
    if (ridge) { const x0 = Math.floor((.29 + .1) / 1.2 * n), x1 = Math.ceil((.6 + .1) / 1.2 * n), y0 = Math.floor((.44 + .1) / 1.2 * n), y1 = Math.ceil((.81 + .1) / 1.2 * n);
      for (let j = y0; j < y1; j++) for (let i = x0; i < x1; i++) { const u = i / n * 1.2 - .1, v = j / n * 1.2 - .1; let best = 9, s = 0; for (let q = 0; q < RIDGE.length; q++) { const [ax, ay] = RIDGE[q], [bx, by] = RIDGE[(q + 1) % RIDGE.length], ex = bx - ax, ey = by - ay, t = cl(((u - ax) * ex + (v - ay) * ey) / (ex * ex + ey * ey || 1)), gx = u - ax - ex * t, gy = v - ay - ey * t, d = Math.hypot(gx, gy); if (d < best) { best = d; s = -(gx * .6 + gy * .8) / (d || 1); } } if (best < .024) { const w = 1 - best / .024; T.rg[o_(n, i, j)] = w * (s >= 0 ? 1 : -1) * (.35 + .65 * Math.abs(s)); } } }
    return T;
  };
  const o_ = (n, i, j) => j * n + i;
  const shade = (T, o) => {
    const S = T.sh[o], A = T.a[o], B = T.b[o]; let c;
    if (T.brass) c = [214, 176, 98]; else { const u = T.H[o] * (.42 + 1.16 * A); c = tone(u); if (u > .86) { const f = ss(.56, .62, B); c = [mix(c[0], 226, f), mix(c[1], 122, f), mix(c[2], 62, f)]; } if (T.H[o] > .3 && T.H[o] < .62) { const f = ss(.69, .73, B); c = [mix(c[0], 226, f), mix(c[1], 176, f), mix(c[2], 40, f)]; } }
    const lit = Math.max(.35, S), hi = ss(1.0, 1.32, S) * (T.brass ? 150 : 95) * (T.brass ? 1 : 1 - .5 * cl(T.H[o])); c = c.map((q) => q * lit + hi);
    const r = T.rg[o]; if (r) { const w = Math.abs(r), g = r > 0 ? [226, 222, 160] : [30, 28, 26]; c = c.map((q, k) => mix(q, g[k], Math.min(.92, w * (r > 0 ? 1 : .7)))); }
    return c;
  };
  const paint = (T, d, w, x0, y0, x1, y1) => { for (let j = y0; j < y1; j++) for (let i = x0; i < x1; i++) { const c = shade(T, o_(T.n, i, j)), k = ((j - y0) * w + i - x0) * 4; d[k] = c[0]; d[k + 1] = c[1]; d[k + 2] = c[2]; d[k + 3] = 255; } };
  const finish = (T) => { for (let j = 0; j < T.n; j++) for (let i = 0; i < T.n; i++) T.H[o_(T.n, i, j)] = goal(i / T.n * 1.2 - .1, j / T.n * 1.2 - .1); return T; };
  out.COPPER = { OUT, RIDGE, BONE, HOLE, make, paint, shade, goal, finish, fbm, noise, ss };
})(typeof window === 'undefined' ? this : window);
