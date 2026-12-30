/* The glass beads of May 2026, worked out pixel by pixel (after gallery 2026-05-11_0111, in the order of 2026-05-13_2003_2). */
(function (out) {
  const hx = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16) / 255), mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t], cl = (x) => x < 0 ? 0 : x > 1 ? 1 : x, ss = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); };
  const h = (x, y, s) => { const v = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return v - Math.floor(v); };
  const noise = (x, y, s) => { const i = Math.floor(x), j = Math.floor(y), u = ss(0, 1, x - i), v = ss(0, 1, y - j); return (h(i, j, s) * (1 - u) + h(i + 1, j, s) * u) * (1 - v) + (h(i, j + 1, s) * (1 - u) + h(i + 1, j + 1, s) * u) * v; };
  // k: r round, b barrel, c tube, d drop, x lump. t: frit, swirl, bands, dots, paw, plain, clear.
  const LIST = [
    ['b', .8, .72, 'plain', '#1C5FB8', ['#4E9BE8']], ['x', .8, .8, 'clear', '#C9A6D6', ['#EBD8F2']], ['x', .95, .72, 'plain', '#1E8E55', ['#5BD08C']], ['r', .72, .66, 'plain', '#C8321C', ['#F0603C']], ['b', .8, .72, 'swirl', '#E9E6EE', ['#5A6FD0', '#23264A']], ['r', .72, .7, 'frit', '#1C6E86', ['#8AD0D8', '#23406E', '#DDEBE2']],
    ['d', 1, .62, 'swirl', '#6A5878', ['#A8B4DC', '#40304E']], ['r', .8, .7, 'dots', '#D5371C', ['#7A1410', '#F2A23A']], ['r', .7, .68, 'frit', '#14849A', ['#6FD0D0', '#1B3F78', '#BFE8DE']], ['x', .7, .6, 'plain', '#1F9A55', ['#79DB98']], ['b', .86, .66, 'swirl', '#1A1A24', ['#9A8FC0', '#E9E9F0']], ['b', 1.12, .64, 'frit', '#3E93A8', ['#A79ACB', '#7CC4C9', '#C9B7DD']],
    ['r', .8, .74, 'frit', '#12452F', ['#6E9BE0', '#C8D6F2']], ['b', .86, .74, 'frit', '#1A2552', ['#5B7BD0', '#0F142C', '#A6B7EC']], ['r', .82, .8, 'frit', '#2B45B0', ['#8FA8F0', '#1A2460', '#DDE6FF']], ['d', .8, .42, 'plain', '#1E9C86', ['#76E0C8']], ['b', .86, .62, 'swirl', '#EAD9AE', ['#7B648F', '#F6EFD8']], ['r', .8, .74, 'frit', '#2C6FB4', ['#A8DDEB', '#1C2F66', '#D8794A']],
    ['r', 1, .94, 'dots', '#D98B18', ['#8E1A12', '#F6C95A']], ['r', .78, .74, 'frit', '#1B2350', ['#6C83D6', '#0E1230', '#B9C4F0']], ['b', .8, .74, 'swirl', '#BFE6EC', ['#15161C', '#5BB4C8']], ['r', .64, .62, 'frit', '#8FBAD0', ['#B23B2C', '#D9EDF2', '#6E2A3A']], ['d', .84, .62, 'plain', '#5A3526', ['#A06E52']], ['r', 1.36, 1.16, 'clear', '#6E675C', ['#A79F92']],
    ['r', .76, .72, 'frit', '#5FA9C4', ['#23344C', '#D5EEF0', '#8A6B4A']], ['b', .92, .82, 'dots', '#F0CE1C', ['#B51F1C', '#5A3A56']], ['b', 1.12, .6, 'plain', '#1D4F9E', ['#63B0E8']], ['b', .84, .68, 'bands', '#15151A', ['#E8DDBE']], ['r', .8, .74, 'swirl', '#4FB6D2', ['#BDEBF0', '#1E86A8']], ['r', .94, .9, 'frit', '#164A2C', ['#B02A1C', '#0E2A1A', '#5E9A4A']],
    ['r', 1.02, .62, 'plain', '#4E1018', ['#8E2430']], ['r', .72, .7, 'paw', '#A9D8EA', ['#121418']], ['b', 1.2, .56, 'frit', '#F3F0E4', ['#2A3FC0', '#F0D21C', '#8FA6C4']], ['r', .72, .72, 'plain', '#1B86A4', ['#6FD8E4']],
  ];
  const HEART = [[-.1, .08, .74, .62, .5, 1], [.28, -.22, .5, .44, -.3, .9], [-.42, -.3, .42, .4, .4, .8], [-.12, -.74, .11, .24, .1, .5], [.14, -.76, .1, .2, -.2, .5], [.62, -.5, .26, .1, -.35, .5]];
  const LUMP = [[0, 0, .62, .66, 0, 1], [-.44, .3, .36, .3, .6, .7], [.44, .32, .36, .3, -.6, .7], [-.4, -.36, .32, .28, -.6, .7], [.42, -.34, .32, .28, .6, .7]];
  const lumps = (L, x, y, A, B) => { let f = -1, z = 0; x /= A; y /= B; for (const [cx, cy, a, b, r, c] of L) { const s = Math.sin(r), o = Math.cos(r), dx = x - cx, dy = y - cy, u = (dx * o + dy * s) / a, v = (dy * o - dx * s) / b, q = 1 - u * u - v * v; if (q > f) f = q; if (q > 0) { const w = c * Math.min(a, b) * 1.3 * Math.sqrt(q); if (w > z) z = w; } } return [f, z]; };
  const form = (k, a, b, x, y) => {
    if (k === 'x') return lumps(LUMP, x, y, a, b); if (k === 'h') return lumps(HEART, x, y, 1, 1);
    let q = b; if (k === 'd') q = b * (1 - .5 * Math.pow(cl((x / a + 1) / 2), 1.6));
    const f = 1 - Math.pow(Math.abs(x / a), k === 'b' ? 5 : 2) - (y / q) * (y / q); return [f, f > 0 ? q * Math.sqrt(f) : 0];
  };
  const crack = (x, y) => x * .8 + y * .35 + .05 + .16 * Math.abs(((y * 2.3 + 9) % 1) - .5) - .08 + .07 * Math.sin(y * 13);
  const paint = (t, c, C, x, y, z, s) => {
    const m = 1 / (z * .75 + .42), u = x * m, v = y * m; let col = c;
    if (t === 'frit') { const F = 2.5, X = u * F + s * 3.7, Y = v * F + s, i = Math.floor(X), j = Math.floor(Y); let best = 9, id = 0; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) { const p = i + a + h(i + a, j + b, s), q = j + b + h(i + a, j + b, s + 5), d = Math.hypot(X - p, Y - q); if (d < best) { best = d; id = h(i + a, j + b, s + 9); } } const e = .3 + id * .26 + .14 * (noise(X * 3, Y * 3, s) - .5); col = mix(c, C[Math.floor(id * 97) % C.length], 1 - ss(e - .11, e + .08, best)); }
    else if (t === 'swirl') { const w = Math.sin((u * 2.1 + v * .5 + 1.5 * noise(u * 1.5, v * 1.7, s)) * 3.4 + s), w2 = noise(u * 2.2 + 7, v * 5 + u * 2, s); col = mix(c, C[0], ss(.12, .3, w)); col = mix(col, C[1], ss(.62, .72, w2)); }
    else if (t === 'heart') { col = mix(c, C[0], .8 * ss(.35, .8, noise(u * 2.4 + v, v * 2.2, s))); col = mix(col, C[1], .75 * ss(.6, .82, noise(u * 1.8 + 4, v * 3 + u * 1.5, s))); col = mix(col, [.05, .27, .2], .6 * ss(.66, .85, noise(u * 3 + 9, v * 3, s))); }
    else if (t === 'bands') col = mix(c, C[0], ss(.3, .24, Math.abs(x + .1 * Math.sin(v * 5)) ) * (noise(u * 6, v * 6, s) > .3 ? 1 : .4));
    else if (t === 'dots') { for (const [p, q, r] of [[-.42, -.2, .3], [.42, .12, .32], [-.02, .62, .26], [.1, -.66, .26]]) { const d = Math.hypot(u - p, v - q); col = mix(col, C[1], .8 * ss(r + .13, r + .05, d)); col = mix(col, C[0], ss(r + .02, r - .03, d)); } }
    else if (t === 'paw') { for (const [p, q, r] of [[0, .16, .24], [-.34, -.1, .11], [-.13, -.34, .12], [.16, -.34, .12], [.36, -.08, .11]]) col = mix(col, C[0], ss(r + .03, r - .03, Math.hypot(u - p, v - q))); }
    else col = mix(c, C[0], .55 * noise(u * 2 + 3, v * 2, s) * ss(.2, .8, noise(u * 1.3, v * 3, s + 2)));
    return col;
  };
  // half: 0 whole, -1 or 1 the two sides of the break
  const render = (spec, R, s, half) => {
    const [k, a, b, t, base, more] = spec, c = hx(base), C = more.map(hx), ext = Math.max(a, b) * 1.06, n = Math.ceil(ext * R * 2), d = new Uint8ClampedArray(n * n * 4), E = .012;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const x = (i + .5) / R - ext, y = (j + .5) / R - ext, [f, z] = form(k, a, b, x, y); if (f <= 0) continue;
      let A = cl(f * R * .5 * Math.min(a, b)), chip = 0;
      if (half) { const q = crack(x, y) * half; if (q < 0) continue; A *= cl(q * R); chip = ss(.075, .0, q - .02 * noise(y * 22, 3, s)); }
      let nx = -(form(k, a, b, x + E, y)[1] - form(k, a, b, x - E, y)[1]) / (2 * E), ny = -(form(k, a, b, x, y + E)[1] - form(k, a, b, x, y - E)[1]) / (2 * E), l = Math.hypot(nx, ny, 1); nx /= l; ny /= l; const nz = 1 / l;
      let col = paint(t, c, C, x, y, z, s);
      const dif = cl(-nx * .45 - ny * .6 + nz * .66), thru = Math.pow(cl(nx * .55 + ny * .7 + nz * .32), 2), glassy = t === 'plain' || t === 'clear' || t === 'heart' ? 1 : .4, fr = Math.pow(1 - nz, 3);
      let v = .42 + .62 * dif + thru * .75 * glassy - .38 * ss(.75, .25, nz) * (1 - fr); col = col.map((q) => q * v + q * q * thru * .4);
      const lum = (col[0] + col[1] + col[2]) / 3; col = col.map((q) => q + (q - lum) * .18); col = mix(col, [1, .93, .88], fr * .62);
      const rx = 2 * nz * nx, ry = 2 * nz * ny, win = ss(1, .5, Math.hypot((rx + .5 + (ry + .6) * .5) / .27, (ry + .6) / .17)), back = ss(.05, 0, Math.hypot(rx - .5, ry - .66) - .07), sh = .9 * win + .4 * back; col = mix(col, [1, 1, 1], cl(sh));
      if (chip) col = mix(col, noise(x * 16, y * 16, s) > .45 ? [.93, 1, .95] : [.35, .75, .55], chip * .85);
      if (k !== 'h' && k !== 'x' && t !== 'clear') { const e = ss(a * .985, a * .9, Math.abs(x)); col = col.map((q) => q * (.55 + .45 * e)); }
      if (t === 'clear') A *= cl(.3 + fr * .75 + sh + .35 * ss(.6, .2, nz) + thru * .15);
      const o = (j * n + i) * 4; d[o] = col[0] * 255; d[o + 1] = col[1] * 255; d[o + 2] = col[2] * 255; d[o + 3] = A * 255;
    }
    return { n, d, ext };
  };
  out.BEADS = { LIST, render, HEART: ['h', 1, 1, 'heart', '#1B9A5E', ['#5FD69A', '#D9EFE2']], mix };
})(typeof window === 'undefined' ? this : window);
