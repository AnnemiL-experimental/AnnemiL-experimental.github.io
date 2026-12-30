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

  // ── the bangle: silver, the Heart Sutra going round ──
  (() => {
    const box = document.querySelector('.ring15b'), cv = box.querySelector('canvas'), T = [...cv.dataset.text], N = T.length; let g = cv.getContext('2d'), w, h, d, on = false, raf = 0, glyph = [], metalwork = null, turn = 0, at = 0, push = 0;
    const size = () => {
      d = DPR(); const r = box.getBoundingClientRect(); w = r.width; h = r.height; cv.width = w * d; cv.height = h * d; const s = Math.ceil(70 * d);
      glyph = T.map((c) => [['rgba(28,20,30,.92)', 0], ['rgba(255,255,255,.75)', 1]].reduceRight((a, [f, o]) => { const x = a.getContext('2d'); x.font = `600 ${s * .84}px "Noto Serif SC", serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = f; x.fillText(c, s / 2 + o * d, s / 2 + o * d); return a; }, Object.assign(document.createElement('canvas'), { width: s, height: s }))); metalwork = null;
    };
    // what the metal sees: the dark, one long pale window, and the warm light low on the right
    const metal = (a, inn) => { const b = (c, k) => Math.exp(-((a - c) ** 2) / k), l = .16 + .78 * b(.95, .035) + .5 * b(1.35, .01) + .62 * b(2.25, .05) + .25 * b(1.75, .05), q = .9 * b(.42, .06) + .22 * b(2.8, .04), k = inn ? .5 : 1; return [(40 + 205 * l + 200 * q) * k, (40 + 208 * l + 96 * q) * k, (52 + 206 * l + 26 * q) * k].map((x) => Math.min(255, x) | 0); };
    const draw = (now) => {
      raf = 0; const dt = at ? Math.min(.05, (now - at) / 1000) : 0; at = now; push *= Math.exp(-dt * 1.4); turn += dt * (.075 + push);
      const Rx = Math.min(w * .43, h * 1.35), Ry = Rx * .27, H = Rx * .17, cx = w / 2, cy = h * .5 - H * .35, n = 900, X = (a) => cx - Math.cos(a) * Rx, Y = (a) => cy + Math.sin(a) * Ry;
      if (!metalwork) { const c2 = Object.assign(document.createElement('canvas'), { width: cv.width, height: cv.height }), G = g; g = c2.getContext('2d'); g.scale(d, d); smith(); g = G; metalwork = c2; }
      g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, cv.width, cv.height); g.drawImage(metalwork, 0, 0);
      function smith() { g.fillStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.ellipse(cx, cy + H * 1.35 + Ry * .3, Rx * 1.03, Ry * 1.02, 0, 0, 7); g.fill();
      const face = (a0, a1, inn) => { for (let i = 0; i < n; i++) { const a = a0 + (a1 - a0) * i / n, b = a0 + (a1 - a0) * (i + 1.35) / n, u = inn ? a - Math.PI : a, [r, k, l] = metal(inn ? Math.PI - u : u, inn), ya = Y(a), yb = Y(b), gr = g.createLinearGradient(0, ya, 0, ya + H); const c = (m) => `rgb(${r * m | 0},${k * m | 0},${l * m | 0})`; if (inn) { gr.addColorStop(0, c(1.1)); gr.addColorStop(1, c(.5)); } else { gr.addColorStop(0, c(1.35)); gr.addColorStop(.12, c(.72)); gr.addColorStop(.2, c(1.02)); gr.addColorStop(.8, c(.9)); gr.addColorStop(.88, c(.5)); gr.addColorStop(1, c(.95)); } g.fillStyle = gr; g.beginPath(); g.moveTo(X(a), ya); g.lineTo(X(b), yb); g.lineTo(X(b), yb + H); g.lineTo(X(a), ya + H); g.fill(); } };
      face(Math.PI, Math.PI * 2, true); face(0, Math.PI, false);
      const e = Rx * .014; g.lineWidth = e; g.strokeStyle = '#F6F1EC'; g.beginPath(); g.ellipse(cx, cy, Rx, Ry, 0, 0, Math.PI * 2); g.stroke(); g.lineWidth = e * .4; g.strokeStyle = 'rgba(60,46,60,.8)'; g.beginPath(); g.ellipse(cx, cy + e * .6, Rx - e * .5, Ry - e * .4, 0, 0, Math.PI * 2); g.stroke(); }
      const z = H * .56; for (let i = 0; i < N; i++) { const a = ((i / N * Math.PI * 2 - turn) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2); if (a > .06 && a < Math.PI - .06) { const c = Math.sin(a), slope = Math.cos(a) * Ry / Rx; g.setTransform(d * c, d * slope, 0, d, d * X(a), d * (Y(a) + H * .5)); g.globalAlpha = Math.min(1, c * 2.4); g.drawImage(glyph[i], -z / 2, -z / 2, z, z); } } g.globalAlpha = 1;
      if (on && !calm) raf = requestAnimationFrame(draw); else at = 0;
    };
    const go = () => { if (!raf) raf = requestAnimationFrame(draw); }; document.fonts.load('600 40px "Noto Serif SC"', T.join('')).catch(() => 0).then(() => { size(); go(); });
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
