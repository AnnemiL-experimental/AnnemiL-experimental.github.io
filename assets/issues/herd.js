// The herd walks along the bottom of the page for as long as you read, and gets bigger as the month goes on.
(() => {
  const cv = document.querySelector('.herd17'); if (!cv) return;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches, all = (q) => [...document.querySelectorAll(q)];
  const posts = all('.night17 .post, .day17 .post'), yard = document.querySelector('.yard17'), bed = document.querySelector('.bed17');

  // ── the track between the posts ──
  const lanes = all('.lane17');
  function tracks() {
    lanes.forEach((lane) => {
      const svg = lane.querySelector('.track17'); svg.textContent = ''; if (innerWidth < 860) return;
      const box = lane.getBoundingClientRect(), W = box.width, H = box.height, P = [[W * .5, 0]];
      lane.querySelectorAll('.post').forEach((p) => { const r = p.getBoundingClientRect(), t = r.top - box.top, x = p.classList.contains('l') ? (r.right - box.left + W) / 2 : (r.left - box.left) / 2; P.push([x, t - 12], [x + (P.length % 4 ? 16 : -16), t + r.height + 12]); });
      P.push([W * .5, H]);
      const at = (y) => { let i = 0; while (i < P.length - 2 && P[i + 1][1] < y) i++; const [a, b] = [P[i], P[i + 1]], t = Math.min(1, Math.max(0, (y - a[1]) / (b[1] - a[1] || 1))); return a[0] + (b[0] - a[0]) * t * t * (3 - 2 * t); };
      svg.setAttribute('viewBox', `0 0 ${W} ${H}`); let s = '', n = 0;
      const step = (gap, side, fn) => { let y = 30, k = 0; while (y < H - 20) { const x = at(y), dx = at(y + 8) - at(y - 8), l = Math.hypot(dx, 16), nx = 16 / l, ny = -dx / l, g = k % 2 ? side : -side; s += fn(x + nx * g, y + ny * g, Math.atan2(16, dx) * 180 / Math.PI - 90, k); y += gap * 16 / l; k++; } };
      step(94, 25, (x, y, a) => `<g transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${a.toFixed(0)})"><ellipse class="rim17" rx="23" ry="26" cy="2.5"/><ellipse class="pit17" rx="21" ry="24"/><ellipse class="toe17" rx="15" ry="18" cy="-3"/></g>`);
      step(47, 7, (x, y, a) => `<g transform="translate(${(x + 62).toFixed(0)} ${y.toFixed(0)}) rotate(${a.toFixed(0)})"><path class="pit17" d="M-4-9Q0-12 4-9L4-2H-4ZM-5 1H5Q6 10 0 12Q-6 10 -5 1Z"/></g>`);
      svg.innerHTML = s;
    });
  }
  tracks(); let tw = innerWidth, tt = 0; const later = () => { clearTimeout(tt); tt = setTimeout(tracks, 160); };
  if ('ResizeObserver' in window) lanes.forEach((l) => new ResizeObserver(later).observe(l)); addEventListener('resize', () => { if (tw !== innerWidth) { tw = innerWidth; later(); } });

  // ── the herd ──
  const gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false }); if (!gl) return cv.remove();
  const prog = (v, f) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([t, s]) => { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); }); gl.bindAttribLocation(p, 0, 'q'); gl.linkProgram(p); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const a = gl.getActiveUniform(p, i).name; u[a] = gl.getUniformLocation(p, a); } return { p, u }; };
  const VS = 'attribute vec2 q; uniform vec4 r; uniform vec2 S; varying vec2 t; varying vec2 px; void main(){ t = q; px = r.xy + q * r.zw; gl_Position = vec4(px.x / S.x * 2. - 1., 1. - px.y / S.y * 2., 0, 1); }';
  const ground = prog(VS, `precision highp float; varying vec2 px; uniform vec2 S; uniform float hy, f, mx, day, top, rose, bloom, T; uniform vec3 fog;
    float h(vec2 p){ p = fract(p * vec2(.1031, .1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x); }
    float n(vec2 p){ vec2 i = floor(p), e = fract(p); e = e * e * (3. - 2. * e); return mix(mix(h(i), h(i + vec2(1, 0)), e.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), e.x), e.y); }
    float ring(float r, float a, float b){ return smoothstep(.02, 0., abs(r - a) - b); }
    void main(){
      float a = smoothstep(top, mix(top, hy, .82), px.y); a = a * a * (3. - 2. * a); vec3 c = fog;
      if (px.y > hy + 1.) {
        float z = f * 2.2 / (px.y - hy); vec2 g = vec2((px.x - S.x * .5) * z / f + mx, z); float far = exp(-pow(z / 34., 2.));
        float s = n(g * vec2(.5, .9)) * .6 + n(g * vec2(1.7, 3.1)) * .28 + n(g * vec2(7., 11.)) * .12 * far;
        vec3 sn = mix(mix(vec3(.13, .175, .30), vec3(.34, .42, .62), s), mix(vec3(.80, .835, .89), vec3(.985, .975, .965), s), day);
        if (rose > .01) { vec2 k = vec2(mod(g.x, 30.) - 15., (g.y - 13.6) * 1.25); float r = length(k) / 4.1, A = atan(k.y, k.x), pt = abs(sin(A * 6.)), in2 = abs(sin(A * 12.));
          float gl1 = smoothstep(.22, .2, r) + step(.27, r) * step(r, .60) * smoothstep(.10, .3, pt) + step(.65, r) * step(r, .93) * smoothstep(.16, .42, in2) + step(.95, r) * step(r, 1.) * .5;
          vec3 gc = mix(vec3(.10, .26, 1.), vec3(.42, .72, 1.), smoothstep(.1, .8, n(vec2(A * 9., r * 14.)))); gc = mix(gc, vec3(.95, .30, .55), step(.86, n(vec2(A * 7. + 3., r * 10.)))); sn += gc * clamp(gl1, 0., 1.) * rose * .75 * smoothstep(1.25, .9, r); sn += vec3(.05, .10, .30) * rose * exp(-r * r * .6); }
        if (bloom > .01) { vec2 cell = floor(g / vec2(.62, 1.05)), q = fract(g / vec2(.62, 1.05)) - .5; float id = h(cell + 3.); if (id > .42) { q -= (vec2(h(cell + 9.), h(cell + 17.)) - .5) * .5; q.x *= .62; q.y *= .80; float r = length(q), A = atan(q.y, q.x), pe = .19 + .06 * cos(A * 5. + id * 20.); vec3 fc = id > .85 ? vec3(1., .85, .5) : id > .7 ? vec3(1., .42, .55) : id > .56 ? vec3(.62, .55, 1.) : vec3(.95, .95, 1.); float on = bloom * (.65 + .35 * sin(T * 1.3 + id * 40.)); sn = mix(sn, fc, smoothstep(pe, pe - .03, r) * on * far); sn += fc * exp(-r * r * 30.) * .32 * on * far; } }
        c = mix(fog, sn, smoothstep(0., .5, far) * smoothstep(1., 14., px.y - hy));
      }
      gl_FragColor = vec4(c * a, a);
    }`);
  const beast = prog(VS, `precision highp float; varying vec2 t; uniform sampler2D m; uniform vec4 fr; uniform vec2 gr; uniform float bl, haze, foot, day; uniform vec3 tint, fog;
    void main(){ vec2 e = t / gr, half1 = vec2(1., .5); vec2 a = (fr.xy + e) * half1, b = (fr.zw + e) * half1;
      vec3 c = mix(texture2D(m, a).rgb, texture2D(m, b).rgb, bl); float k = mix(texture2D(m, a + vec2(0, .5)).r, texture2D(m, b + vec2(0, .5)).r, bl); k = smoothstep(.12, .9, k);
      c = c * tint + (1. - day) * vec3(.42, .50, .66) * pow(c, vec3(2.2)); c = mix(c, fog, haze); c = mix(c, fog, foot * smoothstep(.72, 1., t.y) * .55); gl_FragColor = vec4(c * k, k); }`);
  const shade = prog(VS, 'precision mediump float; varying vec2 t; uniform float k; void main(){ vec2 p = t * 2. - 1.; float a = k * smoothstep(1., .1, length(p)); gl_FragColor = vec4(vec3(.02, .035, .09) * a, a); }');
  const dots = prog('attribute vec2 q; attribute vec4 d; uniform vec2 S; uniform float T, W; varying vec4 c; void main(){ float l = d.z, t = fract(d.w + T * (.02 + .03 * l)); vec2 p; float s; if (W > 0.) { p = vec2(fract(d.x + .05 * sin(T * .7 + d.w * 9.) + t * .16) * S.x, S.y * (1.02 - t * (.35 + .5 * d.y))); s = 1.6 + 3.4 * l; c = vec4(1., .45 + .4 * l, .12, W * (1. - t) * (.6 + .4 * sin(T * 9. + d.w * 50.))); } else { p = vec2(fract(d.x - T * .012 * (1. + l) + .02 * sin(T * .5 + d.w * 9.)) * S.x, fract(d.y + T * (.02 + .035 * l)) * S.y); s = 1.4 + 2.6 * l; c = vec4(1., 1., 1., -W * (.25 + .55 * l)); } gl_Position = vec4(p.x / S.x * 2. - 1., 1. - p.y / S.y * 2., 0, 1); gl_PointSize = s * max(1., S.y / 900.); }',
    'precision mediump float; varying vec4 c; void main(){ float a = c.a * smoothstep(.5, .15, length(gl_PointCoord - .5)); gl_FragColor = vec4(c.rgb * a, a); }');
  const quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  const N = 170, pd = new Float32Array(N * 4); for (let i = 0; i < N * 4; i++) pd[i] = Math.random(); const pts = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, pts); gl.bufferData(gl.ARRAY_BUFFER, pd, gl.STATIC_DRAW); const dl = gl.getAttribLocation(dots.p, 'd');
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  const T = {}; let ready = 0; const src = JSON.parse(cv.dataset.src);
  Object.entries(src).forEach(([k, u]) => { const i = new Image(); i.onload = () => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, i); [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b)); T[k] = t; if (++ready === Object.keys(src).length) { document.documentElement.classList.add('on17'); kick(); } }; i.src = u; });
  // sheet: metres wide, metres high, where its middle is, frames, columns, rows
  const KIND = { walk: [5.2, 3.9, .55, 1.72, 20, 5, 4], calf: [5.2, 3.9, .55, 1.72, 20, 5, 4], me: [1.52, 1.9, 0, .86, 20, 10, 2], shelf: [2.3, 2.3, 0, 1.02, 1, 1, 1], pot: [.62, .62, .02, .25, 1, 1, 1], wire: [1.184, .74, 0, .1, 1, 1, 1] };
  // who, metres ahead of the middle, how far away, size, how far into the month they join, what they carry
  const HERD = [['walk', 1.7, 15.2, 1, 0, 'shelf'], ['walk', 7.6, 13.4, .94, 0, 'wire'], ['me', -3.1, 12.2, 1, 0], ['calf', -1.55, 12.9, .5, .10, 'pot'], ['walk', -6.6, 17.5, .97, .2], ['walk', 12.4, 18.5, 1.04, .32], ['calf', 4.7, 12.5, .42, .42], ['walk', -10.8, 14.6, .9, .52], ['walk', 5.6, 23, 1, .60], ['walk', -2.6, 25, .95, .70], ['walk', 16.4, 14.2, .98, .78], ['walk', -14.6, 21, 1, .86], ['calf', -8.6, 12.7, .55, .90]]
    .map((a, i) => ({ k: a[0], x: a[1], z: a[2], s: a[3], from: a[4], has: a[5], ph: (i * .37) % 1, in: a[4] ? -26 : 0 })).sort((a, b) => b.z - a.z);
  let W = 0, H = 0, dpr = 1, mx = 0, last = 0, lastY = scrollY, push = 0, raf = 0, time = 0, seen = 0, rose = 0, bloom = 0, burn = 0;
  const size = () => { dpr = Math.min(devicePixelRatio || 1, 1.6); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; }; size(); addEventListener('resize', () => { size(); kick(); });
  const near = (id) => { const e = document.getElementById(id); if (!e) return 9; const r = e.getBoundingClientRect(); return Math.max(0, r.top - H * .75, -r.bottom + H * .02) / H; };
  function draw(now) {
    raf = 0; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
    const y = scrollY, vy = Math.abs(y - lastY); lastY = y; push += (Math.min(1.9, vy * .035) - push) * Math.min(1, dt * 3.2);
    const yr = yard.getBoundingClientRect(), br = bed.getBoundingClientRect(), day = yr.top + yr.height * .5 < H * .5 ? 1 : 0, ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
    seen += ((ready === 6 ? 1 : 0) - seen) * Math.min(1, dt * 1.6); const show = seen * (day ? 1 - ss(.36, .62, yr.bottom / H) : ss(.98, 1.4, yr.top / H)) * ss(.98, 1.4, br.top / H); cv.style.opacity = show.toFixed(3);
    const covered = show < .004 && ready === 6 && seen > .5;
    if (!covered && ready === 6) {
      time += dt; const v = still ? 0 : .62 + push; mx += v * dt;
      const done = Math.min(1, y / Math.max(1, br.top + y - H)), open = Math.max(0, 1 - y / (H * .85)), o = open * open * (3 - 2 * open), small = W < 700;
      const B = H * ((small ? .33 : .40) + (small ? .13 : .54) * o), top = H - B, f = B * 2.04, hy = top + B * .546, px = (z) => f / z, fog = day ? [.894, .902, .918] : [.055, .078, .145];
      const ease = Math.min(1, dt * 1.4); rose += ((near('t1213-1255') < .3 ? 1 : 0) - rose) * ease; bloom += ((near('t1210-1503') < .1 || near('t1211-1721') < .02 ? 1 : 0) * (near('t1211-1918') < .02 ? 0 : 1) - bloom) * ease; burn += ((near('t1211-1918') < .02 ? 1 : 0) - burn) * ease;
      gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); if (dl > 0) gl.disableVertexAttribArray(dl);
      gl.useProgram(ground.p); let u = ground.u; gl.uniform2f(u.S, W, H); gl.uniform4f(u.r, 0, top, W, B); gl.uniform1f(u.hy, hy); gl.uniform1f(u.f, f); gl.uniform1f(u.mx, mx); gl.uniform1f(u.day, day); gl.uniform1f(u.top, top + B * .30 * o); gl.uniform1f(u.rose, rose * (1 - day)); gl.uniform1f(u.bloom, bloom); gl.uniform1f(u.T, time); gl.uniform3fv(u.fog, fog); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      const put = (k, x, base, s, z, fa, fb, bl, up) => { const q = KIND[k], m = px(z) * s; gl.useProgram(beast.p); u = beast.u; gl.uniform2f(u.S, W, H); gl.bindTexture(gl.TEXTURE_2D, T[k]); gl.uniform4f(u.r, x + (q[2] - q[0] / 2) * m, base - (up || 0) * m - (q[3] + q[1] / 2) * m, q[0] * m, q[1] * m); gl.uniform2f(u.gr, q[5], q[6]); gl.uniform4f(u.fr, (fa % q[5]) / q[5], Math.floor(fa / q[5]) / q[6], (fb % q[5]) / q[5], Math.floor(fb / q[5]) / q[6]); gl.uniform1f(u.bl, bl); gl.uniform1f(u.day, day); gl.uniform1f(u.foot, q[4] > 1 ? 1 : 0); gl.uniform1f(u.haze, Math.max(0, Math.min(.86, (z - 11) / (day ? 17 : 19)))); gl.uniform3fv(u.fog, day ? [.875, .885, .905] : [.115, .15, .25]); gl.uniform3fv(u.tint, day ? [.98, .97, .96] : k === 'walk' || k === 'calf' ? [.50, .575, .76] : [.74, .77, .94]); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); };
      for (const e of HERD) {
        if (done >= e.from || open > 0 && e.from < .55) e.in += (0 - e.in) * Math.min(1, dt * (open > .5 ? 9 : .42)); else e.in += (-26 - e.in) * Math.min(1, dt * .3);
        if (e.in < -25) continue; const shift = small ? .55 : 0, X = W / 2 + (e.x + shift + e.in + .35 * Math.sin(time * .13 + e.ph * 20)) * px(e.z), base = hy + f * 2.2 / e.z, m = px(e.z) * e.s; if (X < -4 * m || X > W + 4 * m) { e.ph = (e.ph + v * dt / (1.69 * e.s)) % 1; continue; }
        e.ph = (e.ph + v * dt / ((e.k === 'me' ? .968 : 1.69) * e.s)) % 1; const F = e.ph * 20, a = Math.floor(F) % 20, b = (a + 1) % 20, w2 = e.ph * 4 * Math.PI, bob = .025 * Math.sin(w2 + .6);
        gl.useProgram(shade.p); u = shade.u; gl.uniform2f(u.S, W, H); const sw = (e.k === 'me' ? .55 : 2.5) * m; gl.uniform4f(u.r, X - sw * .8, base - sw * .16, sw * 2, sw * .34); gl.uniform1f(u.k, (day ? .26 : .55) * Math.max(.1, 1 - (e.z - 12) / 16)); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
        if (e.has === 'shelf') put('shelf', X - .28 * m, base, e.s, e.z, 0, 0, 0, 2.60 + bob);
        put(e.k, X, base, e.s, e.z, a, b, F - Math.floor(F));
        if (e.has === 'wire') put('wire', X - .42 * m, base, e.s, e.z, 0, 0, 0, 2.02 + bob);
        if (e.has === 'pot') { const n = .05 * Math.sin(w2 + 1.2); gl.uniform1f(u.k, 0); put('pot', X + 1.84 * m, base, e.s * 1.75, e.z, 0, 0, 0, (3.34 + bob - n) / 1.75); }
      }
      gl.bindBuffer(gl.ARRAY_BUFFER, pts); gl.enableVertexAttribArray(dl); gl.vertexAttribPointer(dl, 4, gl.FLOAT, false, 0, 0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 16, 0); gl.useProgram(dots.p); u = dots.u; gl.uniform2f(u.S, W * dpr, H * dpr); gl.uniform1f(u.T, time);
      if (!day) { gl.uniform1f(u.W, -.55); gl.drawArrays(gl.POINTS, 0, small ? 60 : 110); } if (burn > .02 && !day) { gl.uniform1f(u.W, burn); gl.drawArrays(gl.POINTS, 0, N); }
    }
    if (!still && !document.hidden) raf = requestAnimationFrame(draw);
  }
  function kick() { if (!raf) raf = requestAnimationFrame(draw); }
  addEventListener('scroll', kick, { passive: true }); document.addEventListener('visibilitychange', kick); kick();
})();
