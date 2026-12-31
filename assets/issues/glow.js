// 宇宙诞生时的余晖: a screen of snow, one white moment, and what is left of it. The brain is their data (glow/brain.jpg).
(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, hero = document.querySelector('.hero15'); if (!hero) return;
  const seen = (el, f, m = '0px') => new IntersectionObserver((e) => f(e[e.length - 1].isIntersecting), { rootMargin: m }).observe(el);
  const DPR = () => Math.min(devicePixelRatio || 1, 2);

  // ── the screen ──
  (() => {
    const cv = hero.querySelector('canvas'), h1 = hero.querySelector('h1'), gl = cv.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'low-power' }); if (!gl) return;
    const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}', FS = `precision highp float;
uniform vec2 S;uniform float D,T,B,F,C;uniform vec4 K;uniform vec2 O;uniform sampler2D A,W;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 pal(float t){vec3 c=mix(vec3(.10,.05,.10),vec3(.56,.14,.14),smoothstep(0.,.2,t));c=mix(c,vec3(.97,.42,.09),smoothstep(.15,.42,t));c=mix(c,vec3(1.,.8,.2),smoothstep(.4,.68,t));return mix(c,vec3(1.,.99,.93),smoothstep(.66,.95,t));}
vec3 cell(vec2 u,float k){vec2 g=vec2(mod(k,8.),floor(k/8.));return texture2D(A,(g+clamp(u,.01,.99))/vec2(8.,5.)).rgb;}
void main(){vec2 p=vec2(gl_FragCoord.x,S.y*D-gl_FragCoord.y)/D;
 float row=floor(p.y/(C*.87)),sh=mod(row,2.)*.5;vec2 id=vec2(floor(p.x/C-sh),row),m=vec2((id.x+.5+sh)*C,(row+.5)*C*.87);
 float d=length(p-m)/C,z=h(id+floor(T*14.)*vec2(17.,31.)),cm=n(m/170.+T*.02)*.65+n(m/60.)*.35;
 vec3 col=mix(vec3(.30,.33,.52),vec3(.86,.36,.16),smoothstep(.38,.66,cm));float r=.10+.34*pow(z,5.),lit=.25+.75*pow(z,3.);col*=lit;
 float sc=B<0.?1.:1.-pow(1.-min(B/1.3,1.),3.)*.97;vec2 u=(m-K.xy)/K.zw;u=.5+(u-.5)/max(sc,.03);
 if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){vec3 c=mix(cell(u,floor(F)),cell(u,min(floor(F)+1.,39.)),fract(F));float x=max(c.r,max(c.g,c.b)),q=min(c.r,min(c.g,c.b));
  if(x>.2){float hot=max(smoothstep(.12,.4,x-q),smoothstep(.88,.97,q));col=mix(c*vec3(.72,.68,.80)*(.8+.3*z),c*1.08,hot);r=mix(.16+.34*x,.56,hot);}}
 float w=texture2D(W,p/S).a,wc=texture2D(W,m/S).a;
 float far=length(m-O),age=B-far/1500.,t=age>0.?exp(-age*1.15):0.;
 if(t>.03){col=mix(col,pal(t),smoothstep(.03,.3,t));r=max(r,t*.95*(.75+.5*z));}
 float after=.46+.10*sin(T*.7+m.x*.006)+.22*(z-.5)+.5*exp(-max(B,0.)*.5);vec3 tc=pal(after);
 vec3 bg=vec3(.043,.036,.062);bg=mix(bg,pal(t),smoothstep(.45,1.,t));
 vec3 o=mix(bg,col,1.-smoothstep(r-.07,r+.05,d));
 vec3 g=mix(tc*.62,tc,1.-smoothstep(.44,.54,d));o=mix(o,mix(g,vec3(.1,.04,.05),smoothstep(.5,.8,t)),smoothstep(.35,.65,w));
 gl_FragColor=vec4(o,1.);}`;
    const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(x)); return x; };
    const pg = gl.createProgram(); gl.attachShader(pg, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pg, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pg); if (!gl.getProgramParameter(pg, gl.LINK_STATUS)) return; gl.useProgram(pg);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pg, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(pg, 'a'), 2, gl.FLOAT, false, 0, 0);
    const u = {}; 'S D T B F C K O A W'.split(' ').forEach((k) => u[k] = gl.getUniformLocation(pg, k));
    const tex = (i, src) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b)); if (src) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src); };
    let w = 0, h = 0, brain = [0, 0, 1, 1], o = [0, 0], on = false, raf = 0, at = 0, past = calm ? 6 : -1.1, ready = 0; const words = document.createElement('canvas');
    const size = () => {
      const r = hero.getBoundingClientRect(), d = DPR(); w = r.width; h = r.height; cv.width = w * d; cv.height = h * d; gl.viewport(0, 0, cv.width, cv.height);
      words.width = w * d; words.height = h * d; const g = words.getContext('2d'); g.scale(d, d); g.textAlign = 'left'; g.textBaseline = 'alphabetic'; g.font = getComputedStyle(h1).font; g.fillStyle = '#fff';
      const m = g.measureText('宇'); h1.querySelectorAll('i').forEach((s) => { const b = s.getBoundingClientRect(); g.fillText(s.textContent, b.left - r.left, b.top - r.top + b.height / 2 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2); });
      tex(1, words); const top = h1.getBoundingClientRect().top - r.top, bw = Math.min(w * (w < 800 ? 1.12 : .8), (top - 20) * 1.62), bh = bw * 116 / 164; brain = [(w - bw) / 2, Math.max(18, (top - bh) * .62 + (w < 800 ? 30 : 12)), bw, bh]; if (past < 0 || !o[0]) o = [w / 2, brain[1] + bh / 2];
      gl.uniform2f(u.S, w, h); gl.uniform1f(u.D, d); gl.uniform1f(u.C, Math.max(4.2, Math.min(7, bw / 150))); gl.uniform4f(u.K, ...brain); gl.uniform1i(u.A, 0); gl.uniform1i(u.W, 1);
    };
    const draw = (now) => {
      raf = 0; const dt = at ? Math.min(.05, (now - at) / 1000) : 0; at = now; if (!calm) past += dt;
      let f = 0; if (past >= 0) { f = 6 + past * 2.4; if (f > 39) { const k = (f - 39) / 2.2 % 30; f = k < 15 ? 39 - k : 24 + k - 15; } }
      gl.uniform1f(u.T, now / 1000 % 600); gl.uniform1f(u.B, past); gl.uniform1f(u.F, f); gl.uniform2f(u.O, ...o); gl.drawArrays(gl.TRIANGLES, 0, 3); if (on && !calm) raf = requestAnimationFrame(draw); else at = 0;
    };
    const go = () => { if (ready && !raf) raf = requestAnimationFrame(draw); };
    const im = new Image(); im.onload = () => document.fonts.load(getComputedStyle(h1).font, '宇宙诞生时的余晖').catch(() => 0).then(() => { tex(0, im); size(); hero.classList.add('on'); ready = 1; go(); }); im.src = hero.dataset.brain;
    seen(hero, (v) => { on = v; if (v) go(); }); new ResizeObserver(() => { if (ready) { size(); go(); } }).observe(hero);
    hero.addEventListener('click', (e) => { if (calm || past < 2.5) return; const r = hero.getBoundingClientRect(); o = [e.clientX - r.left, e.clientY - r.top]; past = -.05; });
  })();

  // ── the trace: one line down the page, a peak for every post ──
  const run = document.querySelector('.posts'), svg = run.querySelector('.trace15'), H = [.58, .59, .71, .65, .53, .42, .46, .19, .29, .3, .19, .16, .3, .33, .19, .3, .17, .07, .03, .12, .11, .21, .23, .05, .11, .04, .15, .26, .26, .18, .14, .06, .1, .11];
  const lay = () => {
    const o = run.getBoundingClientRect(), W = o.width, small = W < 800, x0 = small ? 20 : W / 2, tall = o.height; let s = 97; const R = () => (s = s * 16807 % 2147483647) / 2147483647 - .5;
    const gaps = [...run.querySelectorAll('.band15')].map((b) => b.getBoundingClientRect()).map((r) => [r.top - o.top, r.bottom - o.top]);
    const peaks = [...run.querySelectorAll('.post')].map((p) => { const r = p.getBoundingClientRect(), l = p.classList.contains('l'), y = r.top - o.top + Math.min(r.height / 2, 46); return [y, p.classList.contains('wide15') && !small ? 0 : small ? 16 : (l ? r.right - o.left - x0 + 10 : r.left - o.left - x0 - 10)]; });
    let d = '', pen = false, k = 0;
    for (let y = 0; y < tall; y += 5) {
      if (gaps.some(([a, b]) => y > a - 4 && y < b + 4)) { pen = false; continue; }
      while (k < peaks.length - 1 && peaks[k + 1][0] - 40 < y) k++; let x = R() * (small ? 5 : 11) * (.5 + 1.5 * H[Math.floor(y / 140) % H.length]);
      for (const j of [k - 1, k, k + 1]) if (peaks[j]) { const q = (y - peaks[j][0]) / 13; x += peaks[j][1] * (Math.exp(-q * q) - .34 * Math.exp(-((q - 2.5) ** 2) / 1.6) - .16 * Math.exp(-((q + 2) ** 2))); }
      d += `${pen ? 'L' : 'M'}${(x0 + x).toFixed(1)} ${y}`; pen = true;
    }
    svg.setAttribute('viewBox', `0 0 ${W} ${tall}`); svg.style.height = tall + 'px'; svg.querySelector('linearGradient').setAttribute('y2', tall); svg.querySelector('path').setAttribute('d', d);
  };
  new ResizeObserver(lay).observe(run); document.fonts.ready.then(lay);

  // ── the desk: the video itself runs on the laptop ──
  const desk = document.querySelector('.night15'), slot = desk.querySelector('.vid15'), v = document.createElement('video'); v.muted = v.loop = v.playsInline = true; v.preload = 'none'; v.src = desk.dataset.vid; v.setAttribute('aria-hidden', 'true'); slot.append(v);
  seen(desk, (y) => { desk.classList.toggle('off', !y); if (y) { calm ? (v.preload = 'auto') : v.play().catch(() => 0); } else v.pause(); }, '200px');

  // ── the phasmid ──
  const fen = document.querySelector('.fen15'), bug = fen.querySelector('.ph15'), wk = fen.querySelector('.wk15'); let where = 0, busy = false; seen(fen, (y) => fen.classList.toggle('off', !y));
  const wake = () => { if (busy) return; busy = true; bug.classList.add('up'); const to = where > 40 ? where - 130 : where < -120 ? where + 150 : where + (Math.random() < .5 ? -130 : 120); setTimeout(() => { bug.classList.add('go'); wk.style.transform = `translateX(${to}px)`; where = to; }, 1500); setTimeout(() => bug.classList.remove('go'), 5600); setTimeout(() => { bug.classList.remove('up'); busy = false; }, 7000); };
  bug.addEventListener('click', wake); bug.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); wake(); } });

  // ── the bangle: a thin round rod of silver, the whole Heart Sutra wound round it in one slanting line, a length of red cord wound on ──
  (() => {
    const box = document.querySelector('.ring15b'), cv = box.querySelector('canvas'), T = [...cv.dataset.text], g = cv.getContext('webgl2', { alpha: true, antialias: true }); if (!g) { box.hidden = true; return; }
    const r = .044, U = 1800, V = 40, common = `#version 300 es
precision highp float; uniform float turn; uniform mat4 M; const float TAU = 6.2831853, r = ${r};
float cord(float s) { return smoothstep(.012, .02, s) * smoothstep(.605, .597, s); }
float rho(float u, float v) { float s = mod(u + turn, TAU), k = cord(s); return r + k * (.004 + .0125 * sqrt(abs(cos((s / .029 * TAU + v) * .5)))); }
vec3 at(float u, float v) { float q = rho(u, v); return vec3((1. + q * cos(v)) * cos(u), q * sin(v), (1. + q * cos(v)) * sin(u)); }`;
    const make = (vs, fs) => { const p = g.createProgram(); for (const [t, q] of [[g.VERTEX_SHADER, vs], [g.FRAGMENT_SHADER, fs]]) { const o = g.createShader(t); g.shaderSource(o, q); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) console.error(g.getShaderInfoLog(o)); g.attachShader(p, o); } g.linkProgram(p); return p; };
    const rod = make(common + `in vec2 a; out vec2 q; void main() { q = a; gl_Position = M * vec4(at(a.x, a.y), 1.); }`, common + `in vec2 q; out vec4 o; uniform sampler2D ink; uniform vec3 eye;
vec3 room(vec3 d) { // the dark, a long pale window with a bar across it, a thin second light, the warm glow low on the right
  float a = atan(d.x, d.z), h = d.y; vec3 c = mix(vec3(.12, .1, .14), vec3(.5, .5, .57), smoothstep(-.6, .95, h));
  float win = smoothstep(-1.25, -1.05, a) * smoothstep(.12, -.08, a) * smoothstep(.16, .3, h) * smoothstep(.93, .8, h); win *= 1. - .75 * smoothstep(.035, .015, abs(a + .52));
  c += vec3(1.02, 1.04, 1.1) * win; c += vec3(.5, .5, .56) * smoothstep(.16, .04, abs(a - .95)) * smoothstep(-.1, .3, h);
  c += vec3(1.05, .46, .14) * exp(-pow((a - 1.5) / .55, 2.) - pow((h + .12) / .3, 2.)); c += vec3(.34, .15, .1) * exp(-pow((h + .55) / .2, 2.)); return c; }
void main() {
  float u = q.x, v = q.y, e = .0012; vec3 P = at(u, v), N = normalize(cross(at(u, v + e * 12.) - at(u, v - e * 12.), at(u + e, v) - at(u - e, v))), E = normalize(eye - P); if (dot(N, vec3(cos(v) * cos(u), sin(v), cos(v) * sin(u))) < 0.) N = -N;
  float s = mod(u + turn, TAU), k = cord(s); vec3 c;
  vec2 t = vec2(1. - s / TAU, .5 - v / TAU); vec2 gx = vec2(-dFdx(u), -dFdx(v)) / TAU, gy = vec2(-dFdy(u), -dFdy(v)) / TAU;
  float cut = textureGrad(ink, t, gx, gy).r, lip = textureGrad(ink, t - vec2(.00018, .0032), gx, gy).r;
  vec3 R = reflect(-E, N); float f = pow(1. - max(dot(N, E), 0.), 4.); c = room(R) * mix(vec3(.93, .93, .95), vec3(1.), f) + .05;
  c += .035 * (fract(sin(floor(s * 900.) * 12.9898) * 43758.5) - .5) * (.4 + c);                  // years of wear
  c = mix(c, c * .16 + vec3(.015, .01, .02), cut); c += vec3(.55, .54, .56) * clamp(lip - cut, 0., 1.) * (.25 + c);
  float under = .55 + .45 * smoothstep(-1., .35, N.y); c *= under;
  if (k > .5) { float w = s / .029 + v / TAU, fib = .5 + .5 * sin((w * 9. + v * 7.) * 2.2), l = .24 + .85 * max(dot(N, normalize(vec3(-.5, .75, .6))), 0.) + .35 * max(dot(N, normalize(vec3(.9, .1, .4))), 0.); float gap = pow(abs(cos(w * TAU * .5)), .7);
    c = vec3(.72, .055, .075) * l * (.72 + .4 * fib) * (.25 + .85 * gap) + vec3(.1, .03, .03) * pow(1. - max(dot(N, E), 0.), 3.); }
  else { float n = min(abs(s - .0), abs(s - .615)); c *= .55 + .45 * smoothstep(.0, .05, n); }
  o = vec4(pow(clamp(c, 0., 1.), vec3(.9)), 1.); }`);
    const floor = make(`#version 300 es
precision highp float; uniform mat4 M; in vec2 a; out vec2 p; void main() { p = a; gl_Position = M * vec4(a.x, -.055, a.y, 1.); }`, `#version 300 es
precision highp float; in vec2 p; out vec4 o; void main() { float d = length(p - vec2(-.02, .03)) - 1.; float k = .62 * exp(-d * d / .0045) + .22 * exp(-d * d / .05); vec2 q = p - vec2(1., .25); float w = .16 * exp(-dot(q, q) / .1); o = vec4(vec3(.85, .3, .1) * w, k * .9); }`);
    const buf = (data, idx) => { const vao = g.createVertexArray(); g.bindVertexArray(vao); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, data, g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); if (idx) { g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ELEMENT_ARRAY_BUFFER, idx, g.STATIC_DRAW); } return vao; };
    for (const p of [rod, floor]) { g.bindAttribLocation(p, 0, 'a'); g.linkProgram(p); }
    const pts = new Float32Array((U + 1) * (V + 1) * 2), ix = new Uint32Array(U * V * 6); let n = 0; for (let i = 0; i <= U; i++) for (let j = 0; j <= V; j++) { pts[n++] = i / U * Math.PI * 2; pts[n++] = j / V * Math.PI * 2 - Math.PI; } n = 0; for (let i = 0; i < U; i++) for (let j = 0; j < V; j++) { const a = i * (V + 1) + j; ix.set([a, a + 1, a + V + 1, a + 1, a + V + 2, a + V + 1], n); n += 6; }
    const ring = buf(pts, ix), ground = buf(new Float32Array([-2, -2, 2, -2, -2, 2, 2, 2])), loc = (p, k) => g.getUniformLocation(p, k), u = { M: loc(rod, 'M'), turn: loc(rod, 'turn'), eye: loc(rod, 'eye'), M2: loc(floor, 'M') };
    const engrave = () => { // the rod unrolled: the sutra is one line wound round and round it, outside, under, inside, over, so the two faces run into each other
      const W = Math.min(8192, g.getParameter(g.MAX_TEXTURE_SIZE)), H = W / 16, c = Object.assign(document.createElement('canvas'), { width: W, height: H }), x = c.getContext('2d'), one = W / (Math.PI * 2), z = one * .054, girth = W * r, step = z * 1.07, run = W * .872;
      let pitch = one * .12; for (let i = 0; i < 6; i++) pitch = run / (T.length * step / Math.hypot(girth, pitch)); const lean = Math.atan2(pitch, girth), along = step * Math.cos(lean); x.fillStyle = '#000'; x.fillRect(0, 0, W, H); x.fillStyle = '#fff'; x.font = `600 ${z}px "LXGW WenKai", "Kaiti SC", STKaiti, KaiTi, "Noto Serif SC", serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
      T.forEach((ch, i) => { const y = (girth * .3 + along * i) % girth; for (const lap of [-girth, 0, girth]) { x.save(); x.scale(1, H / W / r); x.translate(W * .889 - run * i / T.length, y + lap); x.rotate(lean); x.fillText(ch, 0, 0); x.restore(); } });
      g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.texImage2D(g.TEXTURE_2D, 0, g.R8, g.RED, g.UNSIGNED_BYTE, c); g.generateMipmap(g.TEXTURE_2D); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR_MIPMAP_LINEAR); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_T, g.REPEAT); const an = g.getExtension('EXT_texture_filter_anisotropic'); if (an) g.texParameterf(g.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
    };
    let w, h, on = false, raf = 0, turn = 4.1, at = 0, push = 0, ready = false, mat, eye;
    const size = () => { const b = box.getBoundingClientRect(), d = DPR(); w = b.width; h = b.height; cv.width = w * d; cv.height = h * d; const el = .38, D = 5, fx = Math.min(w * .455, h * .98) * 2 / w * (D * .985), fy = fx * w / h, C = Math.cos(el), S = Math.sin(el), nr = 1, fr = 9; eye = [0, S * D, C * D];
      // view: tilt by el, then stand back D; projection with fx, fy; the ring sits a little high to leave room for its shadow
      const v = [[1, 0, 0, 0], [0, C, -S, .035], [0, S, C, -D]], p = [[fx, 0, 0, 0], [0, fy, 0, 0], [0, 0, (fr + nr) / (nr - fr), 2 * fr * nr / (nr - fr)], [0, 0, -1, 0]]; const R = p.map((q) => [0, 1, 2, 3].map((j) => q[0] * v[0][j] + q[1] * v[1][j] + q[2] * v[2][j] + (j === 3 ? q[3] : 0))); mat = new Float32Array([0, 1, 2, 3].flatMap((j) => R.map((q) => q[j]))); };
    const draw = (now) => {
      raf = 0; if (!ready) return; const dt = at ? Math.min(.05, (now - at) / 1000) : 0; at = now; push *= Math.exp(-dt * 1.4); turn = (turn + dt * (.075 + push) + Math.PI * 2) % (Math.PI * 2);
      g.viewport(0, 0, cv.width, cv.height); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.disable(g.DEPTH_TEST); g.useProgram(floor); g.uniformMatrix4fv(u.M2, false, mat); g.bindVertexArray(ground); g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
      g.enable(g.DEPTH_TEST); g.useProgram(rod); g.uniformMatrix4fv(u.M, false, mat); g.uniform1f(u.turn, turn); g.uniform3fv(u.eye, eye); g.bindVertexArray(ring); g.drawElements(g.TRIANGLES, U * V * 6, g.UNSIGNED_INT, 0);
      if (on && !calm) raf = requestAnimationFrame(draw); else at = 0;
    };
    const go = () => { if (!raf) raf = requestAnimationFrame(draw); }; 
    document.fonts.load('600 40px "Noto Serif SC"', T.join('')).catch(() => 0).then(() => { engrave(); size(); ready = true; go(); });
    new ResizeObserver(() => { size(); go(); }).observe(box); seen(box, (y) => { on = y; if (y) go(); }); let px = null; box.addEventListener('pointermove', (e) => { if (px !== null) push = Math.max(-1.6, Math.min(1.6, push - (e.clientX - px) * .004)); px = e.clientX; }); box.addEventListener('pointerleave', () => px = null);
  })();

  // ── the mountain: what is left of the fire goes up and stays there ──
  (() => {
    const box = document.querySelector('.hill15'), cv = box.querySelector('canvas'), g = cv.getContext('2d'), E = cv.dataset.embers.split(' ').map((q) => q.split(',').map(Number)).map(([x, y, i]) => ({ x, y, i, p: Math.random() * 9, s: .6 + Math.random() * .9 })); let w, h, k, ox, oy, on = false, raf = 0, at = 0, m = null, fly = [], wait = 0;
    const dot = (a, b) => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), q = x.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, '#FFF6D0'); q.addColorStop(.14, a); q.addColorStop(.4, b); q.addColorStop(1, 'rgba(120,20,0,0)'); x.fillStyle = q; x.fillRect(0, 0, 64, 64); return c; }, hot = dot('#FFC04A', 'rgba(240,90,20,.38)');
    let S = 1003; const Q = () => (S = S * 16807 % 2147483647) / 2147483647, stars = Array.from({ length: 420 }, () => { const y = Math.pow(Q(), 1.35) * 400; return { x: Q() * 1600, y, r: .6 + Q() ** 4 * 2.2, p: Q() * 7, c: Q() < .3 ? '#F0A35A' : Q() < .5 ? '#A9B2D8' : '#F3E8DC', a: (1 - y / 430) * (.35 + Q() * .65) }; });
    const size = () => { const r = box.getBoundingClientRect(), d = DPR(); w = r.width; h = r.height; cv.width = w * d; cv.height = h * d; k = Math.max(w / 1600, h / 900); ox = (w - 1600 * k) * (w < h ? .72 : .5); oy = h - 900 * k; g.setTransform(d * k, 0, 0, d * k, d * ox, d * oy); };
    const draw = (now) => {
      raf = 0; const dt = at ? Math.min(.05, (now - at) / 1000) : 0, t = now / 1000; at = now; g.globalCompositeOperation = 'source-over'; g.clearRect(-ox / k - 5, -oy / k - 5, w / k + 10, h / k + 10); g.globalCompositeOperation = 'lighter';
      for (const s of stars) { g.globalAlpha = s.a * (.65 + .35 * Math.sin(t * 1.7 + s.p)); g.fillStyle = s.c; g.beginPath(); g.arc(s.x, s.y, s.r, 0, 7); g.fill(); }
      const gust = t * 190 % 3400 - 500;
      for (const e of E) { const wd = Math.exp(-(((e.x - gust) / 210) ** 2)), nr = m ? Math.exp(-((e.x - m[0]) ** 2 + (e.y - m[1]) ** 2 * 2) / 14000) : 0, b = .34 + .2 * Math.sin(t * (.8 + e.s) + e.p) + .55 * wd + .9 * nr, z = (9 + e.i * 2.6) * e.s * (.8 + b * .7); g.globalAlpha = Math.min(1, b); g.drawImage(hot, e.x - z, e.y - z * .8, z * 2, z * 1.6); if (dt && fly.length < 90 && Math.random() < dt * (.03 + wd * .22 + nr * 1.3)) fly.push({ x: e.x, y: e.y, a: 0, l: 7 + Math.random() * 7, v: 40 + Math.random() * 46, p: Math.random() * 9, s: 1.4 + Math.random() * 1.7 }); }
      for (const f of fly) { f.a += dt; f.y -= f.v * dt * (1 - f.a / f.l * .5); f.x += (Math.sin(f.a * 1.4 + f.p) * 24 + 14) * dt; const q = f.a / f.l; g.globalAlpha = Math.min(1, f.a * 3) * (1 - q) ** .8; const z = f.s * 5 * (1 - q * .6); g.drawImage(hot, f.x - z, f.y - z, z * 2, z * 2); } fly = fly.filter((f) => f.a < f.l); g.globalAlpha = 1;
      if (on && !calm) raf = requestAnimationFrame(draw); else at = 0;
    };
    const go = () => { if (!raf) raf = requestAnimationFrame(draw); }; new ResizeObserver(() => { size(); go(); }).observe(box); seen(box, (y) => { on = y; if (y) go(); });
    box.addEventListener('pointermove', (e) => { const r = box.getBoundingClientRect(); m = [(e.clientX - r.left - ox) / k, (e.clientY - r.top - oy) / k]; }); box.addEventListener('pointerleave', () => m = null);
  })();
})();
