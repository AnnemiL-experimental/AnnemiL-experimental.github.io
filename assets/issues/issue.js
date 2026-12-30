(() => {
  const $$ = (s, r = document) => [...r.querySelectorAll(s)], body = document.body;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Watches: the one in 2025 runs more than an hour slow.
  const slow = body.classList.contains('i-moon') ? 64 : 0;
  const tick = () => $$('.watch').forEach((w) => {
    const d = new Date(Date.now() - slow * 60000), s = d.getSeconds(), m = d.getMinutes() + s / 60, h = d.getHours() % 12 + m / 60;
    const fixed = w.classList.contains('still');
    [['h', fixed ? 305 : h * 30], ['m', fixed ? 55 : m * 6], ['s', fixed ? 210 : s * 6]].forEach(([k, a]) => w.querySelector('.' + k).setAttribute('transform', `rotate(${a})`));
  });
  if ($$('.watch').length) { tick(); setInterval(tick, 1000); }

  const top = (el) => el.getBoundingClientRect().top;
  const marks = {
    'i-watch': () => { body.classList.toggle('scrolled', scrollY > innerHeight * .8); body.classList.toggle('after', top(document.getElementById('t0404-0616')) < innerHeight * .75); },
    'i-moon': () => body.classList.toggle('darkpage', top(document.querySelector('.post.dark')) < 0),
    'i-bed': () => body.classList.toggle('covered', top(document.getElementById('t1121-0138')) < innerHeight * .5),
  };
  marks['i-maze'] = () => { const s = document.querySelector('.stack'), e = document.querySelector('.posts').getBoundingClientRect(); s.style.setProperty('--t', Math.max(0, Math.min(1, (innerHeight * .6 - e.top) / e.height)).toFixed(4)); };
  const frac = () => Math.max(0, Math.min(1, scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight)));

  // The noodle: it swings to the empty side of every post and is pulled longer as you scroll.
  if (body.classList.contains('i-dough')) {
    const run = document.querySelector('.run'), svg = document.querySelector('.noodle'), ps = $$('path', svg); let L = 0, Y = [];
    const lay = () => {
      const o = run.getBoundingClientRect(), W = o.width, small = W < 800, B = document.querySelector('.bowl').getBoundingClientRect();
      svg.setAttribute('viewBox', `0 0 ${W} ${o.height}`); svg.style.height = o.height + 'px';
      const p = [[W / 2, -4]], e = document.querySelector('.epi p').getBoundingClientRect();
      if (small) p.push([26, e.top - o.top - 12], [26, e.bottom - o.top]); else p.push([W * .7, e.top - o.top], [W * .7, e.bottom - o.top]);
      $$('.post').forEach((a, i) => {
        const r = a.getBoundingClientRect(), t = r.top - o.top, h = r.height;
        const wob = Math.sin(i * 2.4) * (small ? 4 : W * .035);
        const x = small ? (i % 2 ? 17 : 34) : (a.classList.contains('l') ? (r.right - o.left + W) / 2 : (r.left - o.left) / 2) + wob;
        p.push([x, t + 6]); const n = Math.max(1, Math.floor(h / 330));
        if (h > 90) for (let k = 1; k <= n; k++) p.push([x + (k % 2 ? 1 : -1) * (small ? 5 : W * .03), t + h * k / (n + 1)]);
        p.push([x, t + h - 6]);
      });
      p.push([W / 2, B.top - o.top + B.height * .3]);
      let d = `M${p[0]}`; for (let i = 1; i < p.length; i++) { const [a, b] = p[i - 1], [c, e2] = p[i], k = Math.max(20, (e2 - b) * (Math.abs(c - a) > 110 ? .95 : .5)); d += `C${a} ${b + k} ${c} ${e2 - k} ${c} ${e2}`; }
      ps.forEach((x) => x.setAttribute('d', d)); L = ps[0].getTotalLength();
      Y = Array.from({ length: 601 }, (_, i) => ps[0].getPointAtLength(L * i / 600).y);
      ps.forEach((x) => x.style.strokeDasharray = `${L} ${L}`); pull();
    };
    const pull = () => {
      const y = innerHeight * .72 - run.getBoundingClientRect().top; let i = Y.findIndex((v) => v > y); if (i < 0) i = 600; if (frac() > .995) i = 600;
      const a = Y[i - 1] ?? 0, f = i && i < 600 ? (i - 1 + (y - a) / Math.max(1, Y[i] - a)) / 600 : i / 600;
      ps.forEach((x) => x.style.strokeDashoffset = still ? 0 : L * (1 - Math.max(0, f)));
    };
    marks['i-dough'] = pull; new ResizeObserver(lay).observe(run); document.fonts.ready.then(lay);
  }

  // Lilies: painted here stroke by stroke, the same painting every time.
  const paint = (cv, w, h, from = 0, whole = w) => {
    const r = Math.min(devicePixelRatio || 1, 1.5), g = cv.getContext('2d'); cv.width = w * r; cv.height = h * r; g.scale(r, r); g.translate(-from * whole, 0);
    let s = 1914; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, u = h / 560, x0 = from * whole - 40, x1 = from * whole + w + 40;
    const hash = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
    const noise = (x, y) => { const a = Math.floor(x), b = Math.floor(y), f = x - a, k = y - b, p = f * f * (3 - 2 * f), q = k * k * (3 - 2 * k); return (hash(a, b) * (1 - p) + hash(a + 1, b) * p) * (1 - q) + (hash(a, b + 1) * (1 - p) + hash(a + 1, b + 1) * p) * q; };
    const fbm = (x, y) => noise(x, y) * .55 + noise(x * 2.1 + 7, y * 2.1) * .3 + noise(x * 4.3, y * 4.3 + 3) * .15;
    const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * Math.max(0, Math.min(1, t)));
    const ink = (c, a, j = 16) => { const k = (R() - .5) * 2 * j; return `rgba(${c.map((v) => Math.round(v + k + (R() - .5) * 10)).join()},${a})`; };
    g.fillStyle = '#35527F'; g.fillRect(x0, 0, x1 - x0, h); g.lineCap = 'round';
    const cloud = (X, y) => { const t = X / whole; return fbm(X / (250 * u), y / (170 * u)) + .24 * Math.exp(-(((t - .52) / .2) ** 2)) - .16 * (y / h) - .1; };
    // First broad soft washes, then the water, then the light lying on it.
    const water = (x, y, n, e, d) => { const t = x / whole; let c = mix([32, 74, 84], [52, 86, 156], t * 3 + n * 1.3 - .6); c = mix(c, [98, 128, 120], (t - .66) * 4.4); c = mix(c, [118, 106, 176], (n - .52) * 5); if (e > .8) c = mix(c, [72, 164, 172], .7); if (e < .14) c = mix(c, [18, 42, 62], .7); return c; };
    const light = (n, d, e) => { const c = mix(mix([214, 150, 180], [240, 186, 154], n * 1.8 - .3), [248, 224, 172], d * d); return e > .82 ? [170, 164, 212] : c; };
    const pass = (gap, long, thick, a0, a1, kind) => {
      for (let i = 0, N = Math.round(whole * h / (gap * u * u)); i < N; i++) {
        const x = R() * whole, y = R() * h, a = R(), b = R(), c = R(), d = R(), e = R(), v = R();
        if (x < x0 || x > x1) { R(); R(); R(); R(); continue; }
        const n = fbm(x / (150 * u) + 40, y / (90 * u)), edge = cloud(x, y) + (v - .5) * (kind ? .1 : .16), lit = edge > .55;
        if (kind === 2 && !lit) { R(); R(); R(); R(); continue; }
        const flat = v * .7 + .12 > y / h, len = (.5 + a) * long * u, col = lit ? light(n, d, e) : water(x, y, n, e, d);
        const ang = lit ? (kind === 2 ? d * 6.3 : (d - .5) * 1.6) : flat ? (d - .5) * .45 : Math.PI / 2 + (d - .5) * .8 + (n - .5) * 2;
        const dx = Math.cos(ang) * len / 2, dy = Math.sin(ang) * len / 2, k = (e - .5) * (lit && kind === 2 ? 2.4 : .6);
        g.strokeStyle = ink(col, a0 + c * (a1 - a0), lit ? 12 : 18); g.lineWidth = (.5 + b) * thick * u;
        g.beginPath(); g.moveTo(x - dx, y - dy); g.quadraticCurveTo(x - dy * k, y + dx * k, x + dx, y + dy); g.stroke();
      }
    };
    pass(260, 46, 22, .25, .5, 0); pass(120, 24, 8, .25, .6, 1); pass(70, 15, 3, .3, .75, 1); pass(190, 26, 2.6, .5, .85, 2);
    s = 77;
    for (let k = 0; k < 24; k++) {
      const t0 = (k + R()) / 24, y0 = (.14 + R() * .76) * h, m = 7 + Math.floor(R() * 12);
      for (let i = 0; i < m; i++) {
        const x = t0 * whole + (R() - .5) * 330 * u, y = Math.max(16 * u, Math.min(h - 14 * u, y0 + (R() - .5) * 96 * u)), rx = (11 + 27 * y / h) * u * (.75 + R() * .5), ry = rx * (.24 + .16 * y / h), warm = R(), fl = R();
        g.fillStyle = ink([46, 104, 98], .5); g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill();
        for (let q2 = 0; q2 < 5; q2++) { const a = R() * 6.3; g.strokeStyle = ink(warm > .82 ? [196, 170, 190] : [142, 204, 182], .5 + R() * .4, 24); g.lineWidth = (1.4 + R() * 2.8) * u; g.beginPath(); g.ellipse(x + (R() - .5) * 4 * u, y + (R() - .5) * 3 * u, rx * (.7 + R() * .35), ry * (.6 + R() * .5), (R() - .5) * .12, a, a + 1.4 + R() * 2.6); g.stroke(); }
        if (fl > .84) {
          const z = (5 + 11 * y / h) * u, red = R() > .45;
          for (let q3 = -4; q3 <= 4; q3++) { const a = -Math.PI / 2 + q3 * .34 + (R() - .5) * .16; g.strokeStyle = ink(red ? [232, 112, 144] : [252, 236, 236], .92, 14); g.lineWidth = z * .42; g.beginPath(); g.moveTo(x, y - ry * .3); g.lineTo(x + Math.cos(a) * z * 1.25, y - ry * .3 + Math.sin(a) * z); g.stroke(); }
          g.fillStyle = '#F7D46A'; g.beginPath(); g.arc(x, y - ry * .3 - z * .3, z * .26, 0, 7); g.fill();
        }
      }
    }
  };
  const big = document.querySelector('.lilies');
  if (big) {
    const walk = document.querySelector('.walk'), strip = document.querySelector('.strip'), room = document.querySelector('.room'); let far = 0, sw = 0;
    const lay = () => { if (sw === innerWidth) return; sw = innerWidth; const h = big.clientHeight, w = Math.round(h * 4.5); big.style.width = w + 'px'; paint(big, w, h); far = strip.scrollWidth - innerWidth; walk.style.height = far + room.clientHeight + 'px'; step(); };
    const step = () => strip.style.transform = `translateX(${-Math.max(0, Math.min(far, -top(walk)))}px)`;
    marks['i-lily'] = step; lay(); addEventListener('resize', lay);
    // A touch on the water makes a ring.
    big.addEventListener('pointerdown', (e) => { const o = big.getBoundingClientRect(), i = document.createElement('i'); i.className = 'ring'; i.style.left = big.offsetLeft + e.clientX - o.left + 'px'; i.style.top = big.offsetTop + e.clientY - o.top + 'px'; strip.append(i); setTimeout(() => i.remove(), 4000); });
  }
  const others = $$('[data-lilies]:not(.lilies)');
  if (others.length) { const eye = new IntersectionObserver((es) => es.forEach((e) => { if (!e.isIntersecting) return; eye.unobserve(e.target); const c = e.target, w = c.clientWidth, h = c.clientHeight; paint(c, w, h, +c.dataset.from, Math.max(h * 4.5, w * 2.6)); }), { rootMargin: '400px' }); others.forEach((c) => eye.observe(c)); }

  // Li 42: paw prints come down the page behind her; touch her and the tail becomes a propeller.
  if (body.classList.contains('i-dog')) {
    const box = document.querySelector('.prints'); let paws = [];
    const PAW = '<svg viewBox="-30 -34 60 62"><path d="M0-2C12-2 21 9 18 18C15 27 6 22 0 22S-15 27-18 18C-21 9-12-2 0-2Z"/><ellipse cx="-20" cy="-6" rx="6.4" ry="9" transform="rotate(-24 -20 -6)"/><ellipse cx="-8" cy="-20" rx="6.8" ry="10" transform="rotate(-7 -8 -20)"/><ellipse cx="8" cy="-20" rx="6.8" ry="10" transform="rotate(7 8 -20)"/><ellipse cx="20" cy="-6" rx="6.4" ry="9" transform="rotate(24 20 -6)"/></svg>';
    const lay = () => {
      const w = box.clientWidth, h = box.clientHeight, small = innerWidth < 800, step = small ? 74 : 92; let html = ''; paws = [];
      const at = (y) => w * (.5 + (small ? .12 : .3) * Math.sin(y / (small ? 330 : 520)) + .14 * Math.sin(y / 210 + 1));
      for (let y = 40, k = 0; y < h - 60; y += step, k++) {
        const a = Math.atan2(at(y + 12) - at(y - 12), 24), s = k % 2 ? 1 : -1, off = small ? 8 : 25;
        paws.push(y); html += `<i style="left:${(at(y) + Math.cos(a) * s * off).toFixed(0)}px;top:${y}px;rotate:${(180 - a * 57.3 + s * 6).toFixed(0)}deg">${PAW}</i>`;
      }
      box.innerHTML = html; step2();
    };
    const step2 = () => { const y = innerHeight * .74 - top(box), k = box.children; for (let i = 0; i < k.length; i++) k[i].classList.toggle('on', paws[i] < y); };
    marks['i-dog'] = step2; lay(); let H = 0; new ResizeObserver(() => { if (Math.abs(box.clientHeight - H) > 4) { H = box.clientHeight; lay(); } }).observe(box.parentElement);
    $$('.dog').forEach((d) => d.addEventListener('click', () => d.classList.toggle('spin')));
  }

  // A cup of your own.
  const blank = document.querySelector('.blank canvas');
  if (blank) {
    const g = blank.getContext('2d'), pens = $$('.pens button:not(.new)'); let ink = '#17130F', on = null; blank.width = 800; blank.height = 640; g.lineCap = g.lineJoin = 'round';
    const at = (e) => { const o = blank.getBoundingClientRect(); return [(e.clientX - o.left) / o.width * 800, (e.clientY - o.top) / o.height * 640]; };
    const go = (p) => { g.strokeStyle = ink; g.lineWidth = 15; g.beginPath(); g.moveTo(...on); g.lineTo(...p); g.stroke(); on = p; };
    blank.addEventListener('pointerdown', (e) => { blank.setPointerCapture(e.pointerId); on = at(e); go([on[0] + .1, on[1]]); });
    blank.addEventListener('pointermove', (e) => { if (on) go(at(e)); });
    ['pointerup', 'pointercancel'].forEach((t) => blank.addEventListener(t, () => { on = null; }));
    pens.forEach((b) => b.addEventListener('click', () => { ink = b.style.getPropertyValue('--c'); pens.forEach((x) => x.setAttribute('aria-pressed', x === b)); }));
    document.querySelector('.new').addEventListener('click', () => g.clearRect(0, 0, 800, 640));
  }

  // The opal: dried out to amber. Rub it and the colour comes back where you rubbed.
  const opal = document.querySelector('.opal');
  if (opal) {
    const hero = document.querySelector('.hero'), cv = opal.querySelector('canvas'), gl = cv.getContext('webgl', { premultipliedAlpha: true }), rub = document.createElement('canvas'), m = rub.getContext('2d'); rub.width = rub.height = 128; m.fillRect(0, 0, 128, 128);
    if (!gl) opal.classList.add('plain');
    else {
      const sh = (k, src) => { const s = gl.createShader(k); gl.shaderSource(s, src); gl.compileShader(s); return s; }, pr = gl.createProgram();
      gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 a;varying vec2 u;void main(){u=a;gl_Position=vec4(a,0.,1.);}'));
      gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, `precision highp float;varying vec2 u;uniform vec2 l;uniform float t;uniform sampler2D m;
        float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
        float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
        float fb(vec2 p){return n(p)*.5+n(p*2.1+3.)*.28+n(p*4.3+7.)*.15+n(p*9.1)*.07;}
        vec3 fire(vec2 p,float s){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;vec2 w=vec2(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),o=vec2(h(i+g+s),h(i+g+s+17.));float d=length(g+o-f);if(d<a){b=a;a=d;w=i+g;}else b=min(b,d);}
          float k=h(w+s+5.),z=pow(.5+.5*cos(k*6.28+dot(l,vec2(cos(k*20.),sin(k*20.)))*5.+t*.35),3.);
          vec3 c=k<.7?vec3(.1,.98,.38):k<.82?vec3(.12,.9,.62):k<.91?vec3(.62,.98,.22):vec3(1.,.58,.2);
          return c*z*smoothstep(0.,.34,b-a);}
        void main(){float r=length(u);float e=1.-smoothstep(.985,1.,r);if(e<=0.){gl_FragColor=vec4(0.);return;}
          float z=sqrt(max(0.,1.-r*r));vec2 q=u/(1.+.45*z);float c=fb(q*3.+2.);
          vec3 dry=mix(vec3(.46,.28,.06),vec3(.83,.64,.31),smoothstep(.2,.75,c)*.7+.3*z);
          dry=mix(dry,vec3(.9,.78,.55),.22*smoothstep(.55,.8,fb(q*7.+11.)));
          vec3 wet=mix(vec3(.98,.72,.53),vec3(.95,.92,.86),smoothstep(-.7,.1,u.x*.6+u.y*.7));wet=mix(wet,vec3(.64,.9,.76),smoothstep(0.,1.,u.x*.7+u.y*.5));wet*=.7+.3*c;
          vec2 y=q+.13*vec2(fb(q*6.),fb(q*6.+9.));float big=smoothstep(.34,.62,fb(q*2.6+l*.35+21.));vec3 f=(fire(y*vec2(3.4,5.6),1.)*1.15+fire(y*vec2(8.,12.),4.)*.6)*(.3+big);
          wet=mix(wet,min(wet*.25+f,vec3(1.)),smoothstep(.05,1.1,max(f.r,max(f.g,f.b))));
          float k=smoothstep(.12,.8,texture2D(m,u*.5+.5).r+(c-.5)*.25);
          vec3 o=mix(dry,wet,k);o*=.52+.48*smoothstep(0.,.75,z)+.12*dot(vec3(u,z),normalize(vec3(-.4,.6,.6)));
          vec2 s=u-vec2(-.34,.5)-l*.05;float g=smoothstep(.02,0.,max(abs(s.x+s.y*.2)-.13,abs(s.y-s.x*.25)-.055));g+=.4*smoothstep(.02,0.,max(abs(s.x-.24)-.05,abs(s.y-.03)-.05));
          o+=g*mix(.45,.9,k);o+=.16*pow(max(0.,dot(vec3(u,z),normalize(vec3(-.35,.55,.75)))),24.);gl_FragColor=vec4(o*e,e);}`));
      gl.linkProgram(pr); gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'a'); const a = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
      gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR]].forEach(([k, x]) => gl.texParameteri(gl.TEXTURE_2D, k, x)); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
      const L = gl.getUniformLocation(pr, 'l'), T = gl.getUniformLocation(pr, 't'); let lx = 0, ly = 0, tx = 0, ty = 0, seen = true, dirty = true;
      const wipe = (x, y, r = 15, s = .16) => { const g = m.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,255,255,${s})`); g.addColorStop(1, 'rgba(255,255,255,0)'); m.fillStyle = g; m.fillRect(x - r, y - r, r * 2, r * 2); dirty = true; };
      for (let i = 0; i < 8; i++) wipe(84 + i, 50 + i * 2, 20, .22);
      const draw = (ms) => { lx += (tx - lx) * .08; ly += (ty - ly) * .08; if (dirty) { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, rub); dirty = false; } gl.uniform2f(L, still ? 0 : lx, still ? 0 : ly); gl.uniform1f(T, still ? 0 : ms / 1000); gl.drawArrays(gl.TRIANGLES, 0, 3); };
      const loop = (ms) => { if (seen) { draw(ms); requestAnimationFrame(loop); } };
      let last = null;
      hero.addEventListener('pointermove', (e) => { const o = cv.getBoundingClientRect(), x = (e.clientX - o.left) / o.width, y = (e.clientY - o.top) / o.height; tx = Math.max(-1.5, Math.min(1.5, x * 2 - 1)); ty = -Math.max(-1.5, Math.min(1.5, y * 2 - 1));
        if (Math.hypot(x - .5, y - .5) < .5) { const p = last || [x, y], k = Math.max(1, Math.ceil(Math.hypot(x - p[0], y - p[1]) * 24)); for (let i = 1; i <= k; i++) wipe((p[0] + (x - p[0]) * i / k) * 128, (p[1] + (y - p[1]) * i / k) * 128); last = [x, y]; } else last = null; if (still) draw(0); });
      opal.addEventListener('click', (e) => { const a = Math.random() * 6.28, d = Math.random() * 44; if (e.detail) return; for (let i = 0; i < 9; i++) wipe(64 + Math.cos(a) * d, 64 + Math.sin(a) * d, 24, .2); if (still) draw(0); });
      if (still) draw(0); else new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) requestAnimationFrame(loop); }).observe(hero), requestAnimationFrame(loop);
    }
  }

  if (document.querySelector('.way')) {
    const r = Math.min(2, devicePixelRatio || 1);
    // The way: thirteen mountains for January's thirty-one days, each as high as what was written there. The penguin is where you are reading. It gets there.
    const box = document.querySelector('.run'), way = document.querySelector('.way'), c = way.getContext('2d'), mouth = document.querySelector('.mouth'), ps = $$('.post', box), DAY = 88, WEEKS = 13, END = 90;
    const dayOf = (p) => { const m = /^t(\d\d)(\d\d)-(\d\d)(\d\d)/.exec(p.id); return m && (+m[2] - 1 + (+m[3] + m[4] / 60) / 24) * 90 / 31; };
    let last = 0; const days = ps.map((p) => last = dayOf(p) ?? last), week = Array(WEEKS).fill(0); ps.forEach((p, i) => { week[Math.min(WEEKS - 1, Math.floor(days[i] / 7))] += +p.dataset.n; });
    const most = Math.max(...week), high = week.map((n) => 62 + 112 * Math.sqrt(n / most));
    const noise = (x) => Math.sin(x / 17) * 1.6 + Math.sin(x / 41 + 2) * 3 + Math.sin(x / 7.3) * .7, smooth = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }, mix = (a, b, t) => a + (b - a) * t;
    const SHORE = (END + 7.5) * DAY, SEA = 58;
    const land = (x) => { let h = 0; for (let i = 0; i < WEEKS; i++) { const d = Math.abs(x / DAY - 3.5 - 7 * i) / 4.4; if (d < 1) h = Math.max(h, high[i] * Math.pow(1 - d, 1.12)); } return 72 + h + noise(x) - 130 * smooth((x - (END + 2) * DAY) / (9 * DAY)) - 600 * smooth((x - (END + 6.5) * DAY) / (5 * DAY)); };
    const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), tone = (keys, t) => { let i = 1; while (i < keys.length - 1 && keys[i][0] < t) i++; const [a, A] = keys[i - 1], [b, B] = keys[i], k = Math.max(0, Math.min(1, (t - a) / (b - a))), P = hex(A), Q = hex(B); return P.map((v, n) => Math.round(mix(v, Q[n], k))).join(','); };
    const SKY = [[0, '#C9DDE4'], [.26, '#F0C9B4'], [.44, '#2C4A66'], [.62, '#1D3350'], [.8, '#9DB4CC'], [1, '#FBE3BE']], SNOW = [[0, '#FBFDFD'], [.26, '#FFF1E9'], [.44, '#B9CBDA'], [.62, '#A3B9CD'], [.8, '#EEF4F8'], [1, '#FFFBF2']], DARK = [[0, '#9DB9C4'], [.26, '#A79AAE'], [.44, '#4F6D88'], [.62, '#3C5876'], [.8, '#8AA5BD'], [1, '#A9BDC4']], FAR = [[0, '#B5CDD6'], [.26, '#D9ADA6'], [.44, '#3E5F7C'], [.62, '#2D4866'], [.8, '#8CA6C0'], [1, '#D9CDB9']];
    const P2 = (d) => new Path2D(d), PEN = [['#14181C', P2('M20 80L9 95L27 88Z')], ['#14181C', P2('M36 5C47 4 52 12 51 21C51 28 55 33 57 45C60 64 56 84 45 92Q34 96 25 91C14 82 13 60 18 44C21 33 24 29 24 20C24 11 28 6 36 5Z')], ['#fff', P2('M50 28C54 34 56 40 56.5 50C58 68 54 83 45 89Q38 92 34 88C28 78 29 58 34 45C37 36 41 30 50 28Z')], ['#7A3B2C', P2('M49 14L61 19Q57 22 50 21.5Z')], ['#fff', P2('M40.3 14.5a3.7 3.7 0 1 0 7.4 0a3.7 3.7 0 1 0 -7.4 0')], ['#14181C', P2('M42.4 14.5a2 2 0 1 0 4 0a2 2 0 1 0 -4 0')]], WING = P2('M24 38C14 44 7 54 4 65C12 63 21 57 27 50Z'), FEET = [P2('M27 90Q25 97 21 98H35L36 90Z'), P2('M39 90Q38 97 36 98H50L48 89Z')];
    const pen = (x, y, h, turn, step, flap, back) => { c.save(); c.translate(x, y); if (back) c.scale(-1, 1); c.rotate(turn); c.scale(h / 100, h / 100); c.translate(-36, -97); FEET.forEach((f, i) => { c.save(); c.translate(0, -Math.max(0, i ? step : -step) * 6); c.fillStyle = '#E39A8B'; c.fill(f); c.restore(); }); PEN.forEach(([k, d]) => { c.fillStyle = k; c.fill(d); }); c.save(); c.translate(26, 40); c.rotate(flap); c.translate(-26, -40); c.fillStyle = '#14181C'; c.fill(WING); c.restore(); c.restore(); };
    const flakes = Array.from({ length: 70 }, () => [Math.random(), Math.random(), .4 + Math.random()]);
    let w = 0, h = 0, marks2 = [], pos = null, dir = 1, lay = '';
    const fit = () => { const o = box.getBoundingClientRect(), key = [way.clientWidth, way.clientHeight, Math.round(o.height)].join(); if (key === lay) return; lay = key; w = way.clientWidth; h = way.clientHeight; way.width = w * r; way.height = h * r; const m = mouth.getBoundingClientRect().top - o.top; marks2 = [[0, -1.5], ...ps.map((p, i) => [p.getBoundingClientRect().top - o.top, days[i]]), [m, END], [o.height - innerHeight * .55, END + 19]]; };
    const reading = () => { const y = innerHeight * .45 - box.getBoundingClientRect().top; let a = 0, b = marks2.length - 1; while (b - a > 1) { const m = (a + b) >> 1; marks2[m][0] <= y ? a = m : b = m; } const A = marks2[a], B = marks2[b]; return mix(A[1], B[1], Math.max(0, Math.min(1, (y - A[0]) / Math.max(1, B[0] - A[0])))); };
    const scene = (ms) => {
      const goal = reading(); if (pos === null || still) pos = goal; const gap = goal - pos; if (Math.abs(gap) > 5) pos = goal - Math.sign(gap) * 5; const go = still ? 0 : (goal - pos) * .1; pos += go; if (Math.abs(go) > .002) dir = go > 0 ? 1 : -1;
      const open = smooth((pos - END + .5) / 6), strip = Math.min(h * (w < 800 ? .25 : .34), 330), tall = mix(strip, h, open), S = mix(strip / 300, Math.min(h / 300, Math.max(w / 480, strip / 300)), open), lift = Math.max(0, tall / S - 300) * .3, X = pos * DAY, W = w / S, t = Math.max(0, Math.min(1, pos / (END + 6))), cam = X - W * mix(.36, .42, open), time = ms / 1000;
      const Y = (l) => h - (l + lift) * S, xs = (x) => (x - cam) * S, top = h - tall;
      c.setTransform(r, 0, 0, r, 0, 0); c.clearRect(0, 0, w, h);
      const sky = tone(SKY, t), g1 = c.createLinearGradient(0, top, 0, Y(120)); g1.addColorStop(0, `rgba(${sky},${Math.pow(open, 8)})`); g1.addColorStop(Math.max(.02, .42 * (1 - open * open)), `rgb(${sky})`); g1.addColorStop(1, `rgb(${tone([[0, '#EAF2F3'], [.26, '#FBE4D2'], [.44, '#6F87A0'], [.62, '#4E6C8C'], [.8, '#DDE6EE'], [1, '#FFF6E2']], t)})`); c.fillStyle = g1; c.fillRect(0, top, w, tall);
      const night = smooth((t - .3) / .14) * smooth((.82 - t) / .12);
      if (night > .01) { c.fillStyle = '#fff'; for (let i = 0; i < 60; i++) { c.globalAlpha = night * (.3 + .5 * Math.abs(Math.sin(i * 7 + time * .7))); c.fillRect((i * 137.5) % w, top + tall * (.24 + ((i * 61) % 100) / 100 * .34), 1.6, 1.6); } c.globalAlpha = 1; }
      const sun = smooth((pos - END + 2) / 8); if (sun) { const sx = w * .68, sy = Y(mix(110, 176, sun)); c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.arc(sx, sy, 34 * S, 0, 7); c.fill(); c.fillStyle = '#FFF9EA'; c.beginPath(); c.arc(sx, sy, 22 * S, 0, 7); c.fill(); }
      // the ocean lies behind everything the whole way
      const g2 = c.createLinearGradient(0, Y(128), 0, h); g2.addColorStop(0, '#8CCBCB'); g2.addColorStop(.12, '#3C97A3'); g2.addColorStop(.45, '#1F7488'); g2.addColorStop(1, '#0C3F59'); c.fillStyle = g2; c.fillRect(0, Y(128), w, h - Y(128));
      if (open) { c.strokeStyle = '#fff'; c.lineCap = 'round'; for (let i = 0; i < 90; i++) { const d = ((i * 37) % 90) / 90, l = 126 - d * d * (126 + lift), a = .12 + .4 * Math.abs(Math.sin(i * 3 + time * .8)), len = (5 + d * 34) * S; c.globalAlpha = a * open; c.lineWidth = (.5 + d * 1.6) * S; const x = (((i * 211 - cam * S * (.1 + d)) % (w + 200)) + w + 200) % (w + 200) - 100; c.beginPath(); c.moveTo(x, Y(l)); c.quadraticCurveTo(x + len / 2, Y(l + 1.5), x + len, Y(l)); c.stroke(); } c.globalAlpha = 1; }
      // two far ranges, thinning out toward the coast
      [[.22, 196, 1.9, 0], [.45, 150, 1.25, 4]].forEach(([par, amp, wide, seed], n) => { const off = cam * par, thin = 1 - smooth((pos - END + 7) / 9); if (thin <= 0) return; c.fillStyle = `rgba(${tone(n ? DARK : FAR, t)},${n ? .55 : 1})`; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w + 6; x += 5) { const u = (x / S + off) / (90 * wide) + seed, k = Math.floor(u), f = u - k, rnd = (q) => { const v = Math.sin(q * 91.7 + seed * 13) * 43758.5; return v - Math.floor(v); }, a = .45 + .55 * rnd(k), b = .45 + .55 * rnd(k + 1), v = Math.max(a * (1 - f * 1.5), b * (1 - (1 - f) * 1.5)); c.lineTo(x, Y(133 + (amp - 62) * v * thin + 2 * Math.sin(u * 23) - (1 - thin) * 150)); } c.lineTo(w, h); c.fill(); });
      // the mountains it walks on
      const edge = []; for (let x = -4; x <= w + 8; x += 4) edge.push([x, Y(land(x / S + cam))]);
      c.fillStyle = `rgb(${tone(SNOW, t)})`; c.beginPath(); c.moveTo(-4, h); edge.forEach((q) => c.lineTo(...q)); c.lineTo(w + 8, h); c.fill();
      for (let i = 0; i < WEEKS; i++) {
        const px = (3.5 + 7 * i) * DAY, a = xs(px), R = 4.1 * DAY; if (a < -R * S || a > w + R * S) continue; const H = high[i], rnd = (q) => { const v = Math.sin(q * 12.9 + i * 78.2) * 43758.5; return v - Math.floor(v) - .5; };
        c.fillStyle = `rgb(${tone(DARK, t)})`; c.beginPath(); c.moveTo(a, Y(land(px))); for (let x = px; x < px + R * .8; x += 8) c.lineTo(xs(x), Y(land(x))); const n = 7; for (let k = n - 1; k > 0; k--) c.lineTo(xs(px + (k * 11 + 34 * rnd(k)) * H / 120 + (k > 3 ? (k - 3) * 16 : 0)), Y(72 + H * (1 - k / n))); c.fill();
      }
      // footprints, then the penguin
      const from = Math.max(-DAY, cam - 10); c.fillStyle = `rgb(${tone(DARK, t)})`; for (let x = Math.ceil(from / 7) * 7; x < Math.min(X, SHORE - 80); x += 7) { c.beginPath(); c.ellipse(xs(x), Y(land(x) - (x / 7 % 2 ? 2.6 : 4.6)), 1.5 * S, .8 * S, 0, 0, 7); c.fill(); }
      const size = 46 * S, slope = (land(X + 14) - land(X - 14)) / 28, wet = X > SHORE - 60 ? smooth((X - SHORE + 60) / 130) : 0, down = dir > 0 && (slope < -.22 || X > (END + 3) * DAY), beat = X / 7 * Math.PI / 2, moving = Math.abs(go) > .002;
      belly += ((down ? 1 : 0) - belly) * (still ? 1 : .16);
      const river = mix(6, 40, Math.pow(t, 1.3)), waves = (x) => river + Math.sin(x / 31 + time * 1.4) * 1.6 + Math.sin(x / 13 - time) * .8;
      const swim = () => { c.save(); c.beginPath(); c.rect(0, 0, w, Y(SEA - 6)); c.clip(); const hop = Math.sin(X / 58), l = SEA + 14 * Math.max(0, hop) - 5 + Math.sin(time * 1.6) * 1.6; pen(xs(X), Y(l), size, 1.45 - (moving ? Math.cos(X / 58) * .4 * dir : 0), 0, -.6 + .12 * Math.sin(time * 5), dir < 0); c.restore(); c.strokeStyle = '#fff'; c.lineWidth = 1.1 * S; for (let k = 0; k < 3; k++) { const q = (time * .35 + k / 3) % 1; c.globalAlpha = (1 - q) * .7; c.beginPath(); c.ellipse(xs(X), Y(SEA - 8), (14 + q * 60) * S, (3 + q * 13) * S, 0, 0, 7); c.stroke(); } c.globalAlpha = 1; };
      if (wet < 1) pen(xs(X), Y(mix(Math.max(land(X), 14) + belly * 9, SEA + 26 * Math.sin(wet * Math.PI), wet)), size, belly * (1.5 - slope * .7) - (1 - belly) * slope * .25 + (moving ? Math.sin(beat) * .1 * (1 - belly) : 0), moving ? Math.sin(beat) : 0, belly * -.6 + (moving ? .12 * Math.sin(beat) : 0), dir < 0); else swim();
      // the river in front grows with every week and runs out into the sea
      const out = smooth((pos - END - 1) / 5); if (out < 1) { c.globalAlpha = 1 - out; c.fillStyle = t > .5 ? '#1F7488' : '#3C97A3'; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w + 8; x += 8) c.lineTo(x, Y(waves(x / S + cam) - lift)); c.lineTo(w, h); c.fill(); c.strokeStyle = '#CDE9E8'; c.lineWidth = 1.2 * S; c.beginPath(); for (let x = 0; x <= w + 8; x += 8) c.lineTo(x, Y(waves(x / S + cam) - lift)); c.stroke(); c.globalAlpha = 1; }
      if (!still) { const snow = 1 - smooth((pos - END + 4) / 6); c.fillStyle = '#fff'; flakes.forEach((f) => { const y = (f[1] + time * .035 * f[2]) % 1, x = (((f[0] + Math.sin(time * .3 + f[1] * 9) * .02) * w - cam * .3 * S * f[2]) % w + w) % w; c.globalAlpha = snow * .85 * smooth((y - .3) * 4); c.beginPath(); c.arc(x, top + y * tall, 1.3 * f[2] + .3, 0, 7); c.fill(); }); c.globalAlpha = 1; }
    };
    let belly = 0; fit(); new ResizeObserver(fit).observe(box);
    const roll = (ms) => { const o = box.getBoundingClientRect(); if (o.top < innerHeight && o.bottom > 0) scene(ms); requestAnimationFrame(roll); };
    if (still) { const once = () => { fit(); scene(0); }; once(); addEventListener('scroll', once, { passive: true }); addEventListener('resize', once); } else requestAnimationFrame(roll);
  }

  // The persimmon branch comes down when the posts begin and is ripe by the poem.

  // The robot vacuum: the gears strain, then the ring jumps out and they can turn again. The roller stays broken.
  const bot = document.querySelector('.bot');
  if (bot) bot.addEventListener('click', () => {
    if (bot.classList.contains('free')) { bot.classList.toggle('off'); return; }
    if (bot.classList.contains('strain')) return;
    bot.classList.add('strain'); setTimeout(() => { bot.classList.remove('strain'); bot.classList.add('free'); }, still ? 0 : 900);
  });

  // The cat: rings of sound go out from its throat. Pet it and it purrs out loud.
  const pet = document.querySelector('.pet');
  if (pet) {
    const cv = document.querySelector('.rings'), g = cv.getContext('2d'), r = Math.min(2, devicePixelRatio || 1); let W, H, loud = 0, on = false, ac, vol;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * r; cv.height = H * r; };
    const draw = (t) => {
      const c = pet.getBoundingClientRect(), o = cv.getBoundingClientRect(), x0 = c.left - o.left + c.width * .55, y0 = c.top - o.top + c.height * .5, gap = 30, breath = .5 + .5 * Math.sin(t * 2.6);
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.strokeStyle = '#17171A'; g.lineWidth = 3;
      const far = Math.hypot(W, H);
      for (let i = 0, R = c.width * .34 + (t * 26) % gap; R < far; R += gap, i++) {
        const amp = (1.6 + loud * 5) * (.4 + .6 * breath) * Math.max(.25, 1 - R / far); g.globalAlpha = Math.max(0, .9 - R / far); g.beginPath();
        for (let a = Math.PI; a <= Math.PI * 2.5; a += .012) { const q = R + Math.sin(a * 90 + t * 60) * amp; g.lineTo(x0 + Math.cos(a) * q, y0 + Math.sin(a) * q); }
        g.stroke();
      }
      g.globalAlpha = 1;
    };
    const sound = () => {
      if (!ac) {
        ac = new AudioContext(); const n = ac.sampleRate * 2, buf = ac.createBuffer(1, n, ac.sampleRate), d = buf.getChannelData(0); let l = 0;
        for (let i = 0; i < n; i++) { l = l * .96 + (Math.random() * 2 - 1) * .04; d[i] = l * 6; }
        const src = ac.createBufferSource(); src.buffer = buf; src.loop = true;
        const low = ac.createBiquadFilter(); low.type = 'lowpass'; low.frequency.value = 420;
        const beat = ac.createGain(); beat.gain.value = .5; const lfo = ac.createOscillator(); lfo.type = 'sawtooth'; lfo.frequency.value = 25; const deep = ac.createGain(); deep.gain.value = .5; lfo.connect(deep).connect(beat.gain);
        const air = ac.createGain(); air.gain.value = .6; const br = ac.createOscillator(); br.frequency.value = .42; const bd = ac.createGain(); bd.gain.value = .35; br.connect(bd).connect(air.gain);
        vol = ac.createGain(); vol.gain.value = 0; src.connect(low).connect(beat).connect(air).connect(vol).connect(ac.destination); src.start(); lfo.start(); br.start();
      }
      ac.resume(); vol.gain.setTargetAtTime(on ? .55 : 0, ac.currentTime, .25);
    };
    pet.addEventListener('click', () => { on = !on; pet.setAttribute('aria-pressed', on); body.classList.toggle('loud', on); sound(); if (still) { loud = +on; draw(1); } });
    document.addEventListener('visibilitychange', () => { if (vol && document.hidden) { on = false; pet.setAttribute('aria-pressed', false); body.classList.remove('loud'); vol.gain.setTargetAtTime(0, ac.currentTime, .1); } });
    size(); addEventListener('resize', () => { size(); if (still) draw(1); });
    const run = (ms) => { loud += ((on ? 1 : 0) - loud) * .05; if (cv.getBoundingClientRect().bottom > 0) draw(ms / 1000); requestAnimationFrame(run); };
    still ? draw(1) : requestAnimationFrame(run);
  }

  // The seagull is idling. Touch the page and a chip falls on the rail; it goes and eats it.
  const stand = document.querySelector('.stand');
  if (stand) {
    const pier = document.querySelector('.pier'), chips = []; let x = innerWidth * .72, busy = false;
    const put = () => { x = Math.max(0, Math.min(innerWidth - stand.offsetWidth, x)); stand.style.transform = `translateX(${x}px)`; };
    marks['i-gull'] = () => { body.classList.toggle('down', scrollY > innerHeight * .75); body.style.setProperty('--t', frac().toFixed(4)); };
    put(); addEventListener('resize', put);
    const go = () => {
      const c = chips[0]; if (!c || busy) return; busy = true;
      const w = stand.offsetWidth, right = c.x > x + w / 2, to = right ? c.x - w * .93 : c.x - w * .07, d = Math.abs(to - x), ms = still ? 0 : Math.max(250, d * 4.2);
      stand.classList.toggle('left', !right); stand.classList.add('walk'); stand.style.transitionDuration = ms + 'ms'; x = to; stand.style.transform = `translateX(${x}px)`;
      setTimeout(() => { stand.classList.remove('walk'); stand.classList.add('eat'); setTimeout(() => { c.el.remove(); chips.shift(); }, 330); setTimeout(() => { stand.classList.remove('eat'); busy = false; go(); }, 800); }, ms);
    };
    addEventListener('click', (e) => {
      if (!body.classList.contains('down') || e.target.closest('a, button, dialog, video, .turn') || String(getSelection())) return;
      const el = document.createElement('i'); el.className = 'chip'; el.style.left = e.clientX + 'px'; el.style.setProperty('--from', (e.clientY - pier.getBoundingClientRect().top) + 'px'); el.style.setProperty('--r', (Math.random() * 50 - 25) + 'deg'); pier.append(el);
      const c = { x: e.clientX, el }; setTimeout(() => { chips.push(c); go(); }, still ? 0 : 520);
    });
  }

  // Hakodate from the mountain: the harbour on the left, the strait curving in on the right.
  // Points are [across, down from the horizon], both 0 to 1.
  const round = (P, n) => { for (; n; n--) P = P.flatMap((a, i) => i === P.length - 1 ? [a] : [...(i ? [] : [a]), [a[0] * .75 + P[i + 1][0] * .25, a[1] * .75 + P[i + 1][1] * .25], [a[0] * .25 + P[i + 1][0] * .75, a[1] * .25 + P[i + 1][1] * .75]]); return P; };
  const HARBOUR = round([[-1, .13], [0, .145], [.09, .16], [.135, .163], [.15, .198], [.2, .222], [.205, .205], [.25, .218], [.3, .21], [.316, .188], [.37, .19], [.395, .225], [.402, .3], [.398, .345], [.415, .35], [.415, .37], [.398, .372], [.402, .42], [.44, .425], [.436, .455], [.4, .485], [.34, .495], [.292, .485], [.272, .43], [.252, .36], [.245, .35], [.165, .352], [.155, .362], [.1, .45], [.05, .462], [0, .47], [-1, .5]], 1);
  const STRAIT = round([[2, .02], [1, .035], [.9, .04], [.84, .047], [.785, .066], [.747, .095], [.73, .13], [.734, .17], [.755, .21], [.8, .25], [.89, .3], [1, .37], [2, .8]], 3);
  const SLOPE = round([[-1, .66], [0, .73], [.1, .715], [.2, .735], [.3, .78], [.42, .845], [.53, .875], [.62, .87], [.71, .82], [.8, .785], [.9, .78], [1, .8], [2, .76]], 3);
  const ROADS = [[[-.1, .6], [.1, .565], [.25, .55], [.38, .53], [.455, .47], [.455, .36], [.425, .25], [.405, .15], [.4, .06], [.405, .01]], [[.5, .9], [.53, .7], [.56, .5], [.55, .36], [.52, .24], [.5, .13], [.49, .03]], [[1.1, .62], [.94, .47], [.83, .345], [.75, .25], [.708, .18], [.705, .125], [.735, .075], [.8, .045], [.9, .03]], [[.25, .78], [.36, .63], [.455, .47], [.53, .36], [.6, .24], [.65, .13], [.67, .05]], [[.95, .8], [.8, .6], [.68, .45], [.55, .36]]].map((P) => round(P, 3));
  const within = (P, x, y) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
  const slope = (x) => { let i = 1; while (i < SLOPE.length - 1 && SLOPE[i][0] < x) i++; const [p, q] = [SLOPE[i - 1], SLOPE[i]]; return p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]); };
  const land = (x, y) => y > 0 && y < slope(x) && !within(HARBOUR, x, y) && !within(STRAIT, x, y);
  $$('canvas.city').forEach((cv) => {
    const g = cv.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), night = cv.hasAttribute('data-night'); let W, H, hz, X, Y, u, L = [], trees = [], haze = [], dot;
    const lay = () => {
      W = cv.clientWidth; H = cv.clientHeight; if (!W) return; cv.width = W * r; cv.height = H * r; hz = H * .4;
      let s = 822; const R = () => (s = (s * 16807) % 2147483647) / 2147483647, pick = (c) => c[Math.floor(R() * c.length)];
      const wide = Math.max(W, H * .74), off = (W - wide) * .57; X = (x) => off + x * wide; Y = (y) => hz + y * (H - hz); u = Math.max(.5, Math.min(1.25, H / 800)); L = []; haze = [];
      const warm = ['#FFB054', '#FFC46B', '#FFA040', '#FFD98A'], mixed = ['#FFD98A', '#FFE9B8', '#FFF1CE', '#FFC46B', '#FFB054', '#DCEBFF'];
      const put = (x, y, c, k, b = 1) => { const px = X(x); if (px > -4 && px < W + 4) L.push([px, Y(y), (.55 + y * 1.35) * (.45 + R() * R() * 1.3) * u * b, c, k]); };
      // Streets run on a grid laid flat on the ground, so they close up toward the horizon.
      const N = Math.min(13000, W * H / 75 + 900), T = .52, co = Math.cos(T), si = Math.sin(T);
      for (let i = 0, n = 0; n < N && i < N * 6; i++) {
        let y = Math.pow(R(), 1.75) * .84 + .004, x = (R() * W - off) / wide; const m = R();
        if (m < .6) {
          const z = .5 / (y + .06), gx = (x - .5) * z * 2; let p = gx * co + z * si, q = z * co - gx * si; const st = .055;
          if (m < .36) p = (Math.round(p / st) + (R() - .5) * .16) * st; else q = (Math.round(q / st) + (R() - .5) * .16) * st;
          const gz = p * si + q * co, g2 = p * co - q * si; if (gz <= .3) continue; y = .5 / gz - .06; x = .5 + g2 / gz / 2;
        }
        if (!land(x, y) || y > slope(x) - .01) continue; n++; if (R() < .4 * Math.min(1, Math.hypot(x - .52, (y - .4) * .6) * 2.6)) continue; put(x, y, pick(R() < .4 ? warm : mixed), .1 + R() * .9); if (n % 40 === 0) haze.push([X(x), Y(y), (60 + y * 190) * u, .045]);
      }
      const along = (P, step, fn) => { for (let i = 1; i < P.length; i++) { const [ax, ay] = P[i - 1], [bx, by] = P[i], len = Math.hypot((bx - ax) * wide, (by - ay) * (H - hz)); for (let t = 0; t < len; t += step * (.35 + (ay + by) * .9)) fn(ax + (bx - ax) * t / len, ay + (by - ay) * t / len); } };
      ROADS.forEach((P) => along(P, 3.4 * u, (x, y) => { if (y > slope(x) || !land(x, y)) return; put(x + (R() - .5) * .007 * (y + .12), y + (R() - .5) * .005, pick(warm), R() * .35, 1.15); if (R() < .6) put(x + (R() - .5) * .04 * (y + .1), y + (R() - .5) * .03 * (y + .1), pick(warm), R() * .5); if (R() < .3) haze.push([X(x), Y(y), (5 + y * 26) * u, .16]); }));
      [HARBOUR, STRAIT].forEach((P) => along(P, 6 * u, (x, y) => { if (y < slope(x) && R() < .75) put(x, y, pick(R() < .6 ? warm : mixed), R() * .5, 1.05); }));
      trees = []; for (let px = 0; px <= W + 6; px += 5 * u) trees.push([px, Y(slope((px - off) / wide)) - R() * 7 * u]);
      draw(1);
    };
    dot = document.createElement('canvas'); dot.width = dot.height = 64; { const d = dot.getContext('2d'), b = d.createRadialGradient(32, 32, 0, 32, 32, 32); b.addColorStop(0, 'rgba(255,150,60,1)'); b.addColorStop(.4, 'rgba(255,140,60,.35)'); b.addColorStop(1, 'rgba(255,130,60,0)'); d.fillStyle = b; d.fillRect(0, 0, 64, 64); }
    const shape = (P) => { g.beginPath(); P.forEach(([x, y]) => g.lineTo(X(x), Y(y))); g.closePath(); };
    const draw = (q) => {
      if (!L.length) return; g.setTransform(r, 0, 0, r, 0, 0); g.lineJoin = g.lineCap = 'round';
      const fill = (y0, y1, st) => { const b = g.createLinearGradient(0, y0, 0, y1); st.forEach((c) => b.addColorStop(...c)); return b; };
      g.fillStyle = fill(0, hz, night ? [[0, '#060D22'], [.7, '#14264E'], [1, '#33406A']] : [[0, '#152C5E'], [.5, '#4A5C93'], [.8, '#C98A90'], [1, '#F6B27A']]); g.fillRect(0, 0, W, hz + 2);
      const hill = (h, c, p) => { g.fillStyle = c; g.beginPath(); g.moveTo(0, hz + 2); for (let x = 0; x <= W + 8; x += 8) { const v = (x - W / 2) / Math.max(W, H * .74) + .5; g.lineTo(x, hz + 2 - h * H * (.55 - .25 * v + .16 * Math.sin(v * 6 + p) + .1 * Math.sin(v * 15 + p * 2) + .04 * Math.sin(v * 43))); } g.lineTo(W + 8, hz + 2); g.fill(); };
      hill(.09, night ? '#18244A' : '#4B4F7E', 1); hill(.045, night ? '#0E1836' : '#2C3563', 4);
      g.fillStyle = night ? '#0A1128' : '#1A2448'; g.fillRect(0, hz, W, H - hz);
      g.fillStyle = fill(hz, Y(.55), night ? [[0, '#1C2A50'], [1, '#0B1634']] : [[0, '#7A7299'], [.3, '#4A5990'], [1, '#2B4077']]); shape(HARBOUR); g.fill(); shape(STRAIT); g.fill();
      g.globalCompositeOperation = 'lighter'; g.save(); g.beginPath(); g.rect(0, hz, W, H); g.clip();
      for (const [x, y, w, al] of haze) { g.globalAlpha = al * q; g.drawImage(dot, x - w, y - w * .5, w * 2, w); }
      g.globalAlpha = 1;
      g.restore();
      for (const [x, y, s, c, k] of L) if (k < q) { g.fillStyle = c; g.globalAlpha = .6 + k * .4; g.fillRect(x - s / 2, y - s / 2, s, s); if (k < .03) { g.globalAlpha = .5; g.drawImage(dot, x - s * 4, y - s * 4, s * 8, s * 8); } }
      g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
      g.fillStyle = night ? '#040814' : '#0A1129'; g.beginPath(); g.moveTo(0, H); trees.forEach(([x, y]) => g.lineTo(x, y)); g.lineTo(W, H); g.fill();
    };
    lay(); let w = innerWidth; addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; lay(); } });
    if (night || cv.closest('.cover') || still) return;
    let q = 0, at = 0; const run = (ms) => { at = at || ms; q = Math.min(1, .12 + (ms - at) / 5200); draw(q); if (q < 1) requestAnimationFrame(run); }; requestAnimationFrame(run);
  });

  // The island. There are no fireworks; touch the sky and one goes up.
  const sky = document.querySelector('canvas.sky');
  if (sky) {
    const g = sky.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), inks = [['#FFE3A6', '#FFC96B'], ['#FFF4DC', '#F2B8A0'], ['#FFB45C', '#E8663C'], ['#FFF1C2', '#8FC7E8']]; let W, H, sea, up = [], bits = [], on = false, then = 0;
    const size = () => { W = sky.clientWidth; H = sky.clientHeight; sky.width = W * r; sky.height = H * r; const s = Math.max(W / 1600, H / 1000); sea = H - 440 * s; }; size(); addEventListener('resize', size);
    const burst = (x, y) => { const c = inks[Math.floor(Math.random() * inks.length)], n = 110, R = 150 + Math.random() * 130; for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, v = R * (i % 3 ? .82 + Math.random() * .2 : Math.random() * .6); bits.push({ x, y, u: Math.cos(a) * v, v: Math.sin(a) * v, t: 0, l: 1.5 + Math.random() * .9, c: c[i % 3 ? 0 : 1], p: [] }); } };
    const draw = (ms) => {
      const dt = Math.min(.04, (ms - then) / 1000 || .016); then = ms; g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.lineCap = 'round';
      up = up.filter((o) => { o.t += dt / .9; const q = 1 - (1 - Math.min(1, o.t)) ** 2, y = sea + (o.y - sea) * q; g.strokeStyle = '#FFE3A6'; g.lineWidth = 2.4; g.globalAlpha = .9; g.beginPath(); g.moveTo(o.x, y); g.lineTo(o.x, Math.min(sea, y + 34 * (1 - o.t) + 4)); g.stroke(); if (o.t >= 1) burst(o.x, o.y); return o.t < 1; });
      bits = bits.filter((o) => (o.t += dt) < o.l);
      for (const o of bits) { const k = Math.exp(-2.1 * dt); o.u *= k; o.v = o.v * k + 46 * dt; o.p.push([o.x, o.y]); if (o.p.length > 9) o.p.shift(); o.x += o.u * dt; o.y += o.v * dt; const a = 1 - (o.t / o.l) ** 2, [x, y] = o.p[0]; g.strokeStyle = o.c; g.lineWidth = 2.2; if (o.y < sea) { g.globalAlpha = a; g.beginPath(); g.moveTo(x, y); g.lineTo(o.x, o.y); g.stroke(); } const m = sea + (sea - o.y) * .55; if (m < H && o.y < sea) { g.globalAlpha = a * .22; g.beginPath(); g.moveTo(o.x - 7, m); g.lineTo(o.x + 7, m); g.stroke(); } }
      g.globalAlpha = 1; if (up.length || bits.length) requestAnimationFrame(draw); else { on = false; g.clearRect(0, 0, W, H); }
    };
    document.querySelector('.hero').addEventListener('click', (e) => { if (e.target.closest('a')) return; const o = sky.getBoundingClientRect(), y = Math.min(e.clientY - o.top, sea - 60); up.push({ x: e.clientX - o.left, y, t: still ? .99 : 0 }); if (!on) { on = true; then = performance.now(); requestAnimationFrame(draw); } });
    marks['i-isle'] = () => { const e = document.querySelector('.posts').getBoundingClientRect(); body.style.setProperty('--t', Math.max(0, Math.min(1, (innerHeight * .5 - e.top) / e.height)).toFixed(4)); };
  }

  // Pull-back cars.
  $$('.lane').forEach((lane) => {
    const b = lane.querySelector('.go'), wheels = $$('.wheel', b); let x = 0, from = null, id = 0, moved = 0;
    const put = (v) => { x = v; b.style.transform = `translateX(${v}px)`; const k = b.offsetWidth / 304; wheels.forEach((w) => { w.style.transform = `rotate(${v / (27 * k) * 57.3}deg)`; }); };
    const run = (pull) => {
      const n = ++id, w = lane.clientWidth, home = b.offsetLeft, out = w - home + 20, back = -(home + b.offsetWidth + 20); if (still) return put(0);
      let v = 500 + pull * 9, last = performance.now(), wrapped = false;
      const go = (ms) => { if (n !== id) return; const dt = Math.min(.04, (ms - last) / 1000); last = ms; if (!wrapped) { v += 900 * dt; if (x + v * dt > out) { put(back); wrapped = true; } else put(x + v * dt); } else { const left = -x; v = Math.max(26, Math.min(v, left * 3.2)); if (left < 1.5) return put(0); put(x + Math.min(left, v * dt)); } requestAnimationFrame(go); };
      requestAnimationFrame(go);
    };
    b.addEventListener('pointerdown', (e) => { id++; from = e.clientX - x; moved = 0; b.setPointerCapture(e.pointerId); });
    b.addEventListener('pointermove', (e) => { if (from === null) return; const d = e.clientX - from; moved = Math.max(moved, Math.abs(d)); put(Math.max(-b.offsetLeft * .9, Math.min(60, d))); });
    const up = () => { if (from === null) return; from = null; const pull = Math.max(0, -x); if (moved > 6) run(pull); };
    b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up);
    b.addEventListener('click', () => { if (moved > 6) { moved = 0; return; } let t = 0; const n = ++id, wind = () => { if (n !== id) return; t += .06; put(-46 * Math.sin(Math.min(1, t) * 1.57)); t < 1 ? requestAnimationFrame(wind) : run(80); }; still ? put(0) : wind(); });
  });

  // Snow over the cabbages. Brush it off; it comes back.
  const snow = document.querySelector('.cover-snow');
  if (snow) {
    const g = snow.getContext('2d'), k = .5, base = document.createElement('canvas'), hero = document.querySelector('.hero'); let W, H, at = null, wake = 0;
    const lay = () => {
      W = snow.clientWidth; H = snow.clientHeight; snow.width = base.width = W * k; snow.height = base.height = H * k; const c = base.getContext('2d'); let s = 114; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
      c.scale(k, k); const small = W < 800;
      [[.02, .16, '#EEF3F4'], [.24, .2, '#F3F7F8'], [.52, .24, '#F9FBFB']].forEach(([y, amp, col], n) => { c.fillStyle = col; c.beginPath(); c.moveTo(0, H); const f = (small ? 5 : 9) - n; for (let x = 0; x <= W + 6; x += 6) { const v = x / W; c.lineTo(x, H * (y + amp * (.62 + .16 * Math.sin(v * f + n * 2) + .1 * Math.sin(v * f * 2.7 + n) + .03 * Math.sin(v * 71)))); } c.lineTo(W, H); c.fill(); });
      c.fillStyle = '#DCE5E8'; for (let i = 0; i < W * H / 900; i++) { const y = H * (.3 + R() * .7); c.globalAlpha = .5 * R(); c.fillRect(R() * W, y, 2, 1.5); } c.globalAlpha = 1;
      // Here and there the tops show through.
      const o = snow.getBoundingClientRect(); c.globalCompositeOperation = 'destination-out';
      $$('.patch i', hero).forEach((el, n) => { const q = el.getBoundingClientRect(), row = el.parentNode.classList; if (row.contains('p1') ? n % 4 : row.contains('p2') ? n % 3 : n % 3 === 2) return; const x = q.left - o.left + q.width / 2, y = q.top - o.top + q.height * .2, R2 = q.width * .54, e = c.createRadialGradient(x, y, 0, x, y, R2); e.addColorStop(0, 'rgba(0,0,0,.95)'); e.addColorStop(.55, 'rgba(0,0,0,.8)'); e.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = e; c.fillRect(x - R2, y - R2, R2 * 2, R2 * 2); });
      c.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, snow.width, snow.height); g.drawImage(base, 0, 0);
    };
    lay(); let w = innerWidth; addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; lay(); } });
    const wipe = (x, y) => { const n = at ? Math.ceil(Math.hypot(x - at[0], y - at[1]) / 12) : 1, rad = Math.max(46, Math.min(90, W * .07)); g.globalCompositeOperation = 'destination-out'; for (let i = 1; i <= n; i++) { const px = (at ? at[0] + (x - at[0]) * i / n : x) * k, py = (at ? at[1] + (y - at[1]) * i / n : y) * k, b = g.createRadialGradient(px, py, 0, px, py, rad * k); b.addColorStop(0, 'rgba(0,0,0,.55)'); b.addColorStop(.6, 'rgba(0,0,0,.3)'); b.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = b; g.fillRect(px - rad * k, py - rad * k, rad * 2 * k, rad * 2 * k); } g.globalCompositeOperation = 'source-over'; at = [x, y]; if (!wake) { wake = 1; requestAnimationFrame(heal); } wake = performance.now(); };
    let tick2 = 0; const heal = (ms) => { if (performance.now() - wake > 26000) { wake = 0; g.clearRect(0, 0, snow.width, snow.height); g.drawImage(base, 0, 0); return; } if (ms - wake > 1600 && ++tick2 % 8 === 0) { g.globalAlpha = .035; g.drawImage(base, 0, 0); g.globalAlpha = 1; } requestAnimationFrame(heal); };
    hero.addEventListener('pointermove', (e) => { const o = snow.getBoundingClientRect(); wipe(e.clientX - o.left, e.clientY - o.top); }, { passive: true }); hero.addEventListener('pointerleave', () => { at = null; }); hero.addEventListener('pointerdown', () => { at = null; });
    // Round and round the rink.
    const ice = document.querySelector('.hero .rink');
    if (ice && !still) {
      const [cx, cy, rx, ry] = ice.dataset.o.split(' ').map(Number), folk = ice.querySelector('.folk'), P2 = $$('.sk', ice).map((el) => ({ el, a: +el.dataset.a, r: +el.dataset.r, v: +el.dataset.v })); let was = 0, order = '';
      const round = (ms) => { const dt = Math.min(.05, (ms - was) / 1000); was = ms; if (scrollY < innerHeight) { P2.forEach((o) => { o.a = (o.a + o.v * dt * .42) % 6.2832; const n = Math.sin(o.a), k = .86 + .2 * n * o.r, q = Math.max(.4, Math.min(1, Math.abs(n) * 1.8)) * (n > 0 ? 1 : -1); o.y = cy + n * ry * o.r; o.el.setAttribute('transform', `translate(${(cx + Math.cos(o.a) * rx * o.r).toFixed(1)} ${(o.y + Math.sin(ms / 260 + o.r * 9) * .8).toFixed(1)}) scale(${(k * q).toFixed(3)} ${k.toFixed(3)})`); }); const s = [...P2].sort((a, b) => a.y - b.y), key = s.map((o) => P2.indexOf(o)).join(); if (key !== order) { order = key; s.forEach((o) => folk.append(o.el)); } } requestAnimationFrame(round); };
      requestAnimationFrame(round);
    }
    const fl = document.querySelector('.flakes'), f = fl.getContext('2d'), r = Math.min(2, devicePixelRatio || 1); let FW, FH, P = [];
    const fit = () => { FW = innerWidth; FH = innerHeight; fl.width = FW * r; fl.height = FH * r; P = Array.from({ length: Math.min(190, FW * FH / 6000) }, () => ({ x: Math.random() * FW, y: Math.random() * FH, z: .4 + Math.random(), p: Math.random() * 6 })); }; fit(); addEventListener('resize', fit);
    let then = 0; const fall = (ms) => { const dt = Math.min(.05, (ms - then) / 1000); then = ms; f.setTransform(r, 0, 0, r, 0, 0); f.clearRect(0, 0, FW, FH); f.fillStyle = '#fff'; for (const o of P) { o.y += (26 + o.z * 46) * dt; o.x += Math.sin(ms / 1700 + o.p) * 14 * dt - 10 * dt; if (o.y > FH + 6) { o.y = -6; o.x = Math.random() * FW; } if (o.x < -6) o.x = FW + 5; f.globalAlpha = .55 + o.z * .3; f.beginPath(); f.arc(o.x, o.y, 1.1 + o.z * 1.9, 0, 7); f.fill(); } if (!still) requestAnimationFrame(fall); }; requestAnimationFrame(fall);
  }

  // the ward: pull the cord and the blind comes down on the day and goes up on the moon
const grow = document.querySelector('.arm');
if (grow) new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { grow.classList.add('bloom'); o.disconnect(); } }, { threshold: .35 }).observe(grow);
const cord = document.querySelector('.i-ward .cord');
if (cord) {
  const room = cord.parentElement, duck = room.querySelector('.duck');
  cord.addEventListener('click', () => {
    if (room.classList.contains('pull')) return;
    room.classList.add('pull'); room.classList.toggle('night');
    setTimeout(() => room.classList.remove('pull'), 2700);
  });
  duck.addEventListener('click', () => { duck.classList.add('nod'); setTimeout(() => duck.classList.remove('nod'), 950); });
}
// the coat: touch a butterfly and it goes for a turn, then comes back to where it was pinned
document.querySelectorAll('.i-dream .fly').forEach((x) => x.addEventListener('click', () => {
  if (x.classList.contains('off') || !x.animate) return;
  x.classList.add('off'); const R = (n) => (Math.random() * 2 - 1) * n, at = [[0, 0, 0]]; for (let i = 0; i < 5; i++) at.push([R(420), -80 - Math.random() * 380, R(70)]); at.push([0, 0, 0]);
  x.animate(at.map(([a, b, c]) => ({ transform: `translate(${a}px, ${b}px) rotate(${c}deg)`, easing: 'ease-in-out' })), { duration: 5600 }).onfinish = () => x.classList.remove('off');
}));
// the wind: loud at the top of the page, almost gone at the end; it never stops completely
const air = document.querySelector('.i-breeze .air');
if (air) {
  const g = air.getContext('2d'), r = Math.min(2, devicePixelRatio || 1), root = document.documentElement, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W, H, w = 1, last = 0, gust = 0, vol = null, ac, bits = [];
  const size = () => { W = innerWidth; H = innerHeight; air.width = W * r; air.height = H * r; };
  const blow = () => { const m = Math.max(1, root.scrollHeight - innerHeight * 1.6), p = Math.min(1, Math.max(0, scrollY / m)); w = Math.max(.05, 1 - Math.pow(p, .85) * .97); root.style.setProperty('--w', w.toFixed(3)); if (vol) vol.gain.setTargetAtTime(.02 + w * w * .5, ac.currentTime, .4); };
  size(); blow(); addEventListener('resize', size); addEventListener('scroll', blow, { passive: true });
  for (let i = 0; i < 90; i++) bits.push({ x: Math.random() * W, y: Math.random() * H, s: .5 + Math.random(), q: Math.random() * 7 });
  const step = (t) => {
    const d = Math.min(50, t - last) / 16; last = t; g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.lineCap = 'round';
    gust = .75 + .35 * Math.sin(t / 1900) + .2 * Math.sin(t / 730);
    const v = w * w * 13 * gust;
    for (const b of bits) {
      const vx = (v + .18) * b.s, vy = Math.sin(t / 1100 + b.q) * (.22 + w * .9);
      b.x += vx * d; b.y += vy * d; if (b.x > W + 60) { b.x = -40; b.y = Math.random() * H; } if (b.y > H) b.y = 0; if (b.y < 0) b.y = H;
      g.strokeStyle = 'rgba(255,253,240,' + (.35 + .4 * b.s / 1.5) + ')'; g.lineWidth = 1 + b.s * (1.3 - w * .5); g.beginPath(); g.moveTo(b.x, b.y); g.lineTo(b.x - vx * 3.2 - .01, b.y - vy * 3.2); g.stroke();
    }
    if (!still) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
  const eye = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle('on', e.isIntersecting))); document.querySelectorAll('.post').forEach((x) => eye.observe(x));
  const btn = document.querySelector('.hear');
  btn.addEventListener('click', () => {
    if (!ac) {
      ac = new AudioContext(); const n = ac.sampleRate * 6, buf = ac.createBuffer(1, n, ac.sampleRate), x = buf.getChannelData(0); let y = 0;
      for (let i = 0; i < n; i++) { y = (y + .02 * (Math.random() * 2 - 1)) / 1.02; x[i] = y * 3.5; }
      for (let i = 0; i < 9000; i++) { const k = i / 9000; x[i] = x[i] * k + x[n - 9000 + i] * (1 - k); }
      const src = ac.createBufferSource(), low = ac.createBiquadFilter(), sway = ac.createOscillator(), deep = ac.createGain(); src.buffer = buf; src.loop = true; src.loopEnd = (n - 9000) / ac.sampleRate;
      low.type = 'bandpass'; low.frequency.value = 420; low.Q.value = .8; sway.frequency.value = .13; deep.gain.value = 210; sway.connect(deep).connect(low.frequency);
      vol = ac.createGain(); vol.gain.value = 0; src.connect(low).connect(vol).connect(ac.destination); src.start(); sway.start(); blow();
      btn.setAttribute('aria-pressed', 'true'); btn.textContent = 'Mute the wind'; return;
    }
    const on = ac.state === 'running'; on ? ac.suspend() : ac.resume(); btn.setAttribute('aria-pressed', String(!on)); btn.textContent = on ? 'Hear the wind' : 'Mute the wind';
  });
}
const mark = marks[body.className.split(' ')[0]];
  if (mark) { mark(); addEventListener('scroll', mark, { passive: true }); }

  // October 2025: on the 6th it rains and the clouds go over the moon.
  const rainy = document.getElementById('t1006-2202');
  if (rainy && body.classList.contains('i-moon')) new IntersectionObserver(([e]) => document.querySelector('.sky').classList.toggle('raining', e.isIntersecting), { rootMargin: '-38% 0px -38% 0px' }).observe(rainy);

  // From the 26th, 「万事求缺」, a part of it is missing.
  const lack = document.querySelector('.lack10 path'), from10 = document.getElementById('t1026-2010');
  if (lack && from10) {
    let k = 0, want = 0, on = false; const cut = () => { const x = 50 * (1 - 2 * k); lack.setAttribute('d', k < .002 ? '' : `M50 -4A54 54 0 0 0 50 104A${x.toFixed(2)} 50 0 0 1 50 -4Z`); };
    const go = () => { k += (want - k) * (still ? 1 : .025); if (Math.abs(want - k) < .001) { k = want; on = false; } cut(); if (on) requestAnimationFrame(go); };
    const see = () => { want = top(from10) < innerHeight * .62 ? .31 : 0; if (want !== k && !on) { on = true; requestAnimationFrame(go); } }; addEventListener('scroll', see, { passive: true }); see();
  }

  // Leaves going past the moon.
  const c = document.querySelector('.fall');
  if (c) {
    const g = c.getContext('2d');
    const shape = new Path2D('M0-104 L10-80 24-86 19-58 17-40 Q18-34 24-39 L38-54 43-74 54-66 88-70 78-50 92-38 66-24 46-14 Q41-9 48-8 L64-4 82 6 62 14 48 28 26 20 Q8 18 3 26 L5 60 Q8 82 18 100 L12 103 Q1 84 -1 60 L-3 26 Q-8 18 -26 20 L-48 28 -62 14 -82 6 -64-4 -48-8 Q-41-9 -46-14 L-66-24 -92-38 -78-50 -88-70 -54-66 -43-74 -38-54 -24-39 Q-18-34 -17-40 L-19-58 -24-86 -10-80Z');
    const vein = new Path2D('M0 24V-84M0 22L62-52M0 22L-62-52M0 23L56 6M0 23L-56 6');
    const inks = [['#B4301F', '#741A12'], ['#D56A27', '#8E3D12'], ['#E2A03A', '#A4641A'], ['#EBCB92', '#B58A4E'], ['#6A1F2B', '#3D0F18']];
    let W, H, r = devicePixelRatio || 1;
    const size = () => { W = innerWidth; H = innerHeight; c.width = W * r; c.height = H * r; };
    size();
    const R = Math.random, n = W < 800 ? 3 : 6;
    const leaves = Array.from({ length: n }, (_, i) => ({ x: .42 + R() * .6, y: (i + R()) / n * 1.2 - .1, s: .16 + R() * .26, a: R() * 6.3, va: (R() - .5) * .5, v: .022 + R() * .03, p: R() * 6.3, f: R() * 6.3, k: i % 5 }));
    const draw = (t) => {
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H);
      for (const l of leaves) {
        g.save(); g.translate((l.x + Math.sin(t * .45 + l.p) * .035) * W, l.y * H); g.rotate(l.a + Math.sin(t * .7 + l.p) * .5);
        g.scale(l.s, l.s * (.62 + .38 * Math.cos(t * .8 + l.f)));
        g.fillStyle = inks[l.k][0]; g.fill(shape); g.strokeStyle = inks[l.k][1]; g.lineWidth = 2.4; g.stroke(vein); g.restore();
      }
    };
    let then = 0;
    const run = (ms) => {
      const t = ms / 1000, dt = Math.min(.05, t - then); then = t;
      for (const l of leaves) { l.y += l.v * dt; l.x -= .006 * dt; l.a += l.va * dt; if (l.y > 1.1) { l.y = -.1; l.x = .42 + R() * .6; } }
      draw(t); requestAnimationFrame(run);
    };
    still ? draw(0) : requestAnimationFrame(run);
    addEventListener('resize', () => { size(); if (still) draw(0); });
  }

  // The mouse: it always goes on, and the pencil line behind it is rubbed out.
  const z = document.querySelector('.maze');
  if (z) {
    const g = z.getContext('2d'), hero = z.parentElement, U = 28, C = U * 2, r = devicePixelRatio || 1;
    let W, H, open, inside, m, walls;
    const key = (a, b, c, d) => a < c || b < d ? `${a},${b},${c},${d}` : `${c},${d},${a},${b}`;
    const D = [[1, 0], [0, 1], [-1, 0], [0, -1]];
    const lay = () => {
      const w = hero.clientWidth, h = hero.clientHeight; z.width = w * r; z.height = h * r; z.style.width = w + 'px'; z.style.height = h + 'px';
      W = Math.floor((w - document.querySelector('.ruler').offsetWidth) / C); H = Math.floor(h / C); open = new Set();
      const b = hero.querySelector('.hole').getBoundingClientRect(), o = hero.getBoundingClientRect();
      const x0 = Math.floor((b.left - o.left) / C), x1 = Math.ceil((b.right - o.left) / C), y0 = Math.floor((b.top - o.top) / C), y1 = Math.ceil((b.bottom - o.top) / C);
      inside = (x, y) => x >= 0 && y >= 1 && x < W && y < H && !(x >= x0 && x < x1 && y >= y0 && y < y1);
      let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
      const seen = new Set(['0,1']), st = [[0, 1]];
      while (st.length) {
        const [x, y] = st[st.length - 1], near = D.map(([a, c]) => [x + a, y + c]).filter(([a, c]) => inside(a, c) && !seen.has(a + ',' + c));
        if (!near.length) { st.pop(); continue; }
        const n = near[Math.floor(rnd() * near.length)]; seen.add(n + ''); st.push(n); open.add(key(x, y, ...n));
      }
      walls = new Path2D();
      const line = (a, b2, c, d) => { const q = () => (rnd() - .5) * 2.2; walls.moveTo(a + q(), b2 + q()); walls.quadraticCurveTo((a + c) / 2 + q(), (b2 + d) / 2 + q(), c + q(), d + q()); };
      for (let x = 0; x <= W; x++) for (let y = 1; y <= H; y++) {
        if ((inside(x, y) || inside(x - 1, y)) && !open.has(key(x - 1, y, x, y))) line(x * C, y * C, x * C, (y + 1) * C);
        if ((inside(x, y) || inside(x, y - 1)) && !open.has(key(x, y - 1, x, y))) line(x * C, y * C, (x + 1) * C, y * C);
      }
      m = { x: 0, y: 1, d: 0, t: 0, a: 0, trail: [] }; m.n = next();
    };
    const next = () => {
      const can = D.map((v, i) => i).filter((i) => open.has(key(m.x, m.y, m.x + D[i][0], m.y + D[i][1])));
      const on = can.filter((i) => i !== (m.d + 2) % 4), pick = on.length ? on : can;
      return pick[Math.floor(Math.random() * pick.length)];
    };
    const draw = (px, py) => {
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, z.width, z.height);
      g.lineCap = g.lineJoin = 'round';
      for (let i = 1; i < m.trail.length; i++) { const a = m.trail[i - 1], c = m.trail[i]; g.globalAlpha = (i / m.trail.length) ** 1.4 * .75; g.strokeStyle = '#5B646D'; g.lineWidth = 2.4; g.beginPath(); g.moveTo(...a); g.lineTo(...c); g.stroke(); }
      g.globalAlpha = 1; g.strokeStyle = '#3A4148'; g.lineWidth = 2.2; g.stroke(walls);
      g.save(); g.translate(px, py); g.rotate(m.a + Math.PI / 2);
      const w = Math.sin(performance.now() / 130) * 5;
      g.strokeStyle = '#E88A9A'; g.lineWidth = 2.6; g.beginPath(); g.moveTo(0, 13); g.bezierCurveTo(-w, 22, w * 1.6, 28, w, 38); g.stroke();
      g.strokeStyle = '#3A4148'; g.lineWidth = 1.7; g.fillStyle = '#fff'; g.beginPath(); g.moveTo(0, -21); g.bezierCurveTo(9, -14, 13, 4, 8, 12); g.quadraticCurveTo(0, 18, -8, 12); g.bezierCurveTo(-13, 4, -9, -14, 0, -21); g.fill(); g.stroke();
      g.fillStyle = '#F3B3BE'; for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 7, -9, 4.6, 0, 7); g.fill(); g.stroke(); }
      g.fillStyle = '#3A4148'; for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 2.8, -14.5, 1.2, 0, 7); g.fill(); }
      g.fillStyle = '#E88A9A'; g.beginPath(); g.arc(0, -21, 1.9, 0, 7); g.fill(); g.restore();
    };
    const at = () => [(m.x + .5 + D[m.n][0] * m.t) * C, (m.y + .5 + D[m.n][1] * m.t) * C];
    let then = 0;
    const run = (ms) => {
      const dt = Math.min(.05, (ms - then) / 1000); then = ms;
      if (hero.getBoundingClientRect().bottom > 0) {
        m.t += dt * 2.1;
        if (m.t >= 1) { m.x += D[m.n][0]; m.y += D[m.n][1]; m.d = m.n; m.t = 0; m.n = next(); }
        let da = m.n * Math.PI / 2 - m.a; da = Math.atan2(Math.sin(da), Math.cos(da)); m.a += da * Math.min(1, dt * 11);
        const p = at(); m.trail.push(p); if (m.trail.length > 420) m.trail.shift(); draw(...p);
      }
      requestAnimationFrame(run);
    };
    lay(); document.fonts.ready.then(() => { lay(); draw(...at()); });
    if (!still) requestAnimationFrame(run);
    let ww = innerWidth; addEventListener('resize', () => { if (innerWidth !== ww) { ww = innerWidth; lay(); draw(...at()); } });
  }

  // The box: touch a thing and it does what it does, and the words it had in the list appear on the flap. With a mouse it can be moved about.
  const crate = document.querySelector('.inside');
  if (crate) {
    const whose = document.querySelector('.whose'); let z = 1, off;
    const show = (b) => {
      $$('.it.on', crate).forEach((x) => x !== b && x.classList.remove('on')); clearTimeout(off);
      b.classList.remove('on'); void b.offsetWidth; b.classList.add('on'); b.style.zIndex = ++z; whose.textContent = b.dataset.words;
      off = setTimeout(() => b.classList.remove('on'), 4200);
    };
    $$('.it', crate).forEach((b) => {
      let from, moved = 0, dx = 0, dy = 0;
      b.addEventListener('pointerdown', (e) => { moved = 0; if (e.pointerType !== 'mouse' || e.button) return; from = [e.clientX - dx, e.clientY - dy, e.clientX, e.clientY]; b.setPointerCapture(e.pointerId); b.style.zIndex = ++z; });
      b.addEventListener('pointermove', (e) => { if (!from) return; moved = Math.max(moved, Math.hypot(e.clientX - from[2], e.clientY - from[3])); if (moved < 6) return; dx = e.clientX - from[0]; dy = e.clientY - from[1]; b.classList.add('held'); b.style.translate = `calc(-50% + ${dx}px) calc(-50% + ${dy}px)`; });
      const drop = () => { from = null; b.classList.remove('held'); };
      b.addEventListener('pointerup', drop); b.addEventListener('pointercancel', drop);
      b.addEventListener('click', () => { if (moved < 6) show(b); moved = 0; });
    });
    let ww = innerWidth; addEventListener('resize', () => { if (ww !== innerWidth) { ww = innerWidth; $$('.it', crate).forEach((b) => b.style.translate = ''); } });

    // The night road of 31 July: an orange moon, lamps, and the red lights of the roadworks coming nearer.
    const cv = document.querySelector('.night canvas'), g = cv.getContext('2d'), r = Math.min(2, devicePixelRatio || 1); let W, H, seen = false, d = 0, then = 0;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * r; cv.height = H * r; };
    const road = () => {
      const hz = H * .56, cx = W * (W < 700 ? .46 : .44), F = H * .5, at = (x, y, q) => [cx + x * F / q, hz + y * F / q];
      const glow = (x, y, s, c) => { const k = g.createRadialGradient(x, y, 0, x, y, s); k.addColorStop(0, c); k.addColorStop(1, 'transparent'); g.fillStyle = k; g.fillRect(x - s, y - s, s * 2, s * 2); };
      g.setTransform(r, 0, 0, r, 0, 0); g.fillStyle = '#07080B'; g.fillRect(0, 0, W, H);
      const mx = W * .62, my = H * .25, m = Math.max(17, H * .042); glow(mx, my, m * 6, 'rgba(240,140,50,.28)'); glow(mx, my, m * 2.2, 'rgba(255,170,70,.55)');
      g.fillStyle = '#FFB44E'; g.beginPath(); g.arc(mx, my, m, 0, 7); g.fill(); g.fillStyle = '#FFE0A0'; g.beginPath(); g.arc(mx - m * .1, my + m * .06, m * .72, 0, 7); g.fill();
      g.fillStyle = '#101014'; g.fillRect(0, hz, W, H - hz);
      g.fillStyle = '#26262A'; g.beginPath(); g.moveTo(...at(-1.6, .02, .02 + 1)); [[-3.4, 60], [3.4, 60], [3.4, .7], [-3.4, .7]].forEach(([x, q], i) => g[i ? 'lineTo' : 'moveTo'](...at(x, 1, q))); g.fill();
      const strip = (x, w, a, b2, c) => { g.fillStyle = c; g.beginPath(); [[x - w, b2], [x + w, b2], [x + w, a], [x - w, a]].forEach(([u, q], i) => g[i ? 'lineTo' : 'moveTo'](...at(u, 1, q))); g.fill(); };
      strip(-3.1, .05, .7, 60, '#B98E2C');
      for (let q = 40 - d % 4; q > .7; q -= 4) strip(-.75, .05, Math.max(.7, q - 1.5), q, `rgba(235,235,230,${Math.min(1, 5 / q + .15)})`);
      for (let i = 9; i >= 0; i--) { const q = i * 9 + 9 - d % 9; if (q < 1.2) continue; for (const [x, h] of [[-7, 3.4], [6.4, 3.4]]) { const a = at(x, 1, q), b2 = at(x, -h, q), n = at(x + (x < 0 ? 1 : -1), -h, q); g.strokeStyle = '#3A342E'; g.lineWidth = Math.max(1, F * .09 / q); g.beginPath(); g.moveTo(...a); g.lineTo(...b2); g.lineTo(...n); g.stroke(); glow(...n, F * 1.5 / q + 5, 'rgba(255,226,170,.8)'); g.fillStyle = '#FFF6DD'; g.beginPath(); g.arc(...n, F * .13 / q + 1, 0, 7); g.fill(); } }
      for (let i = 23; i >= 0; i--) { const q = i * 2.2 + 2.2 - d % 2.2; if (q < .9) continue; for (const x of [-3.7, 3.8]) { const [a, b2] = at(x, .3, q), w = F * .2 / q; glow(a, b2 + w, w * 4, 'rgba(255,50,30,.42)'); g.fillStyle = '#E8351F'; g.fillRect(a - w, b2, w * 2, w * 2.6); g.fillStyle = '#FFC9B0'; g.fillRect(a - w, b2 + w * .5, w * 2, w * .5); g.fillRect(a - w, b2 + w * 1.5, w * 2, w * .5); } }
    };
    const run = (ms) => { if (!seen) return; d += Math.min(.05, (ms - then) / 1000) * 9; then = ms; road(); requestAnimationFrame(run); };
    size(); road(); addEventListener('resize', () => { size(); road(); });
    if (!still) new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) { then = performance.now(); requestAnimationFrame(run); } }).observe(cv);

    // The room: the things go up on the shelf one by one, and two pairs of eyes follow you.
    const home = document.querySelector('.home'); if (!still) home.classList.add('wait');
    new IntersectionObserver(([e], o) => { if (e.isIntersecting) { home.classList.remove('wait'); home.classList.add('in'); o.disconnect(); } }, { threshold: .3 }).observe(home);
    addEventListener('pointermove', (e) => { const o = home.getBoundingClientRect(); if (o.top > innerHeight || o.bottom < 0) return; $$('.eye', home).forEach((y) => { const q = y.getBoundingClientRect(), a = e.clientX - q.left - q.width / 2, c = e.clientY - q.top - q.height / 2, l = Math.hypot(a, c) || 1, k = Math.min(1, l / 160); y.querySelector('.pup').style.transform = `translate(${a / l * k * 5}px, ${c / l * k * 2}px)`; }); }, { passive: true });
  }

  // September 2025: the acorn goes a long way down. It always hits.
  const drop9 = document.querySelector('.drop9');
  if (drop9) {
    const svg = drop9.querySelector('.down'), me = svg.querySelector('.me9'), held = svg.querySelector('.held'), drops = svg.querySelector('.drops'), way = document.createElementNS('http://www.w3.org/2000/svg', 'path'); way.setAttribute('d', 'M-300 760Q300 560 800 540T1900 210'); const LEN = way.getTotalLength();
    let up9 = false; const fit = () => { const q = drop9.clientWidth / drop9.clientHeight; up9 = q < 1.6; drop9.classList.toggle('upright', up9); svg.setAttribute('viewBox', up9 ? `${860 - 470 * q} 60 ${940 * q} 940` : '0 0 1600 900'); }; fit(); addEventListener('resize', fit);
    let l = LEN * (up9 ? .44 : .3), busy = false, stop = 0, last = 0, seen = true, next = 2600; const put = (d) => { const a = way.getPointAtLength(d), b = way.getPointAtLength(d + 4); me.style.transform = `translate(${a.x}px, ${a.y}px)`; me.querySelector('.turn9').setAttribute('transform', `rotate(${Math.atan2(b.y - a.y, b.x - a.x) * 57.3 + 90})`); return a; };
    const fall = () => { if (busy) return; busy = true; held.classList.add('gone'); const a = document.createElementNS('http://www.w3.org/2000/svg', 'use'); a.setAttribute('href', '#acn'); ['x', 'y', 'width', 'height'].forEach((k, i) => a.setAttribute(k, [-20, -26, 40, 54][i])); const o = document.createElementNS('http://www.w3.org/2000/svg', 'g'); o.append(a); drops.append(o); const t0 = performance.now(), T = 1700, x0 = up9 ? 877 : 1092, y0 = up9 ? 697 : 312, end = way.getPointAtLength(l + 44 * T / 1000);
      const step = (ms) => { const k = Math.min(1, (ms - t0) / T), z = 1.7 / (1 + 11 * k * k), q = 1 - (z - 1.7 / 12) / (1.7 - 1.7 / 12); o.setAttribute('transform', `translate(${x0 + (end.x - x0) * q} ${y0 + (end.y - y0) * q}) rotate(${k * 560}) scale(${z})`); if (k < 1) return requestAnimationFrame(step); o.remove(); stop = performance.now() + 1700; me.classList.add('bonk'); setTimeout(() => { me.classList.remove('bonk'); held.classList.remove('gone'); busy = false; }, 1700); }; requestAnimationFrame(step); };
    const go = (ms) => { if (!seen) return; const dt = Math.min(.06, (ms - last) / 1000); last = ms; if (ms > stop) { l += 44 * dt; if (l > LEN * (up9 ? .64 : .74)) l = LEN * (up9 ? .42 : .22); } put(l); if (ms > next && l > LEN * (up9 ? .45 : .3) && l < LEN * (up9 ? .57 : .62)) { next = ms + 7500; fall(); } requestAnimationFrame(go); };
    if (still) put(LEN * .42); else { drop9.addEventListener('pointerdown', fall); new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) requestAnimationFrame(go); }).observe(drop9); requestAnimationFrame(go); }
    const c9 = document.querySelector('.climb9'); let y0 = scrollY; addEventListener('scroll', () => { const d = scrollY - y0; if (Math.abs(d) < 3) return; c9.classList.toggle('upward', d < 0); const k = Math.floor(scrollY / 46) % 2; c9.classList.toggle('stepa', !k); c9.classList.toggle('stepb', !!k); y0 = scrollY; }, { passive: true });
    new IntersectionObserver(([e]) => { if (e.isIntersecting) e.target.classList.add('seen9'); }, { threshold: .4 }).observe(document.querySelector('.foot9'));
  }

  // November 2025: write on the glass; it fogs over again. Beside the posts the same window shows the day they were written.
  const glass = document.querySelector('.pane canvas');
  if (glass && window.WINDOW) {
    const Wn = window.WINDOW, dpr = Math.min(1.6, devicePixelRatio || 1), fog = document.createElement('canvas'), f = fog.getContext('2d'), mist = document.createElement('canvas'), n = mist.getContext('2d'), g = glass.getContext('2d'), pane = document.createElement('canvas'), p = pane.getContext('2d'); let W, H, seen = true, at = null, lastFog = 0, ready = false, runs = [];
    const INK = Object.fromEntries(Object.entries(window.INK).map(([k, v]) => [k, v.map(([d, l]) => [new Path2D(d), l])])); let wrote = still ? 1e9 : 0;
    // one finger: up to `wrote` units of stroke so far, a short lift between strokes
    const word = () => { const tall = W < H * .8, w = Math.max(12, Math.min(W, H) * .034), hw = W / 2 - w, S = Math.min(hw / 2.3, H * .33), S3 = Math.min(hw / 3.55, H * .33), Sv = Math.min(hw * .8, H * .185), Sw = Math.min(hw * .74, H * .13); let left = wrote; p.setTransform(dpr, 0, 0, dpr, 0, 0); p.clearRect(0, 0, W, H); p.drawImage(fog, 0, 0, W, H); p.save(); p.globalCompositeOperation = 'destination-out'; p.lineJoin = 'round'; p.lineCap = 'round';
      const row = (t, x, y, z) => [...t].map((c, i) => [c, x * W + (i - t.length / 2) * z * 1.04, y * H - z / 2, z]), col = (t, x, y, z) => [...t].map((c, i) => [c, x * W - z / 2, y * H + (i - t.length / 2) * z * 1.12, z]);
      for (const [c, x, y, z] of tall ? [...col('拖了', .25, .245, Sv), ...col('大半年', .752, .255, Sw), ...col('没修', .25, .72, Sv), ...col('窗户', .752, .72, Sv)] : [...row('拖了', .26, .265, S), ...row('大半年', .75, .265, S3), ...row('没修', .26, .715, S), ...row('窗户', .75, .715, S)]) { p.save(); p.translate(x, y); p.scale(z / 100, z / 100); p.lineWidth = 7.8; for (const [d, l] of INK[c]) { if (left <= 0) break; p.setLineDash(left < l ? [Math.max(.1, left), 999] : []); p.stroke(d); left -= l + 26; } p.restore(); if (left <= 0) break; }
      if (left <= 0) { p.restore(); return; } p.lineWidth = 3; runs.forEach(([x, y, l]) => { p.beginPath(); p.moveTo(x * W, y * H); p.lineTo(x * W + 1, (y + l) * H); p.stroke(); p.beginPath(); p.arc(x * W, (y + l) * H, 3.4, 0, 7); p.fill(); }); p.restore(); };
    const size = () => { W = glass.clientWidth; H = glass.clientHeight; glass.width = W * dpr; glass.height = H * dpr; pane.width = glass.width; pane.height = glass.height; [fog, mist].forEach((c) => { c.width = W; c.height = H; }); const q = n.createRadialGradient(W / 2, H * .5, H * .1, W / 2, H * .55, Math.max(W, H) * .7); q.addColorStop(0, 'rgba(196,209,217,.84)'); q.addColorStop(1, 'rgba(210,221,227,.95)'); n.fillStyle = q; n.fillRect(0, 0, W, H); for (let i = 0; i < W * H / 420; i++) { n.fillStyle = `rgba(${Math.random() < .5 ? '255,255,255' : '120,140,155'},${Math.random() * .2})`; n.beginPath(); n.arc(Math.random() * W, Math.random() * H, Math.random() * 2.2, 0, 7); n.fill(); } f.clearRect(0, 0, W, H); f.drawImage(mist, 0, 0); };
    const wipe = (x, y) => { f.save(); f.globalCompositeOperation = 'destination-out'; f.lineCap = 'round'; f.lineWidth = Math.min(W, H) * .1; f.beginPath(); f.moveTo(...(at || [x, y])); f.lineTo(x, y + .1); f.stroke(); f.restore(); at = [x, y]; };
    const frame = (ms, t) => { g.setTransform(dpr, 0, 0, dpr, 0, 0); const V = Wn.view(g, W, H, t, ms); g.fillStyle = `rgba(14,26,40,${.34 * V.day})`; g.fillRect(0, 0, W, H); word(); g.drawImage(pane, 0, 0, W, H); if (V.day < .5) { g.fillStyle = `rgba(14,20,30,${.26 * (1 - V.day * 2)})`; g.fillRect(0, 0, W, H); } const w = Math.max(12, Math.min(W, H) * .034); Wn.sash(g, W, H, t, ms, V, { edge: w, bar: w * .9 }); Wn.draught(g, W, H, t, ms); };
    // the month in forty seconds, the storm held a little
    const clock = (ms) => { const k = (ms / 1000 % 44) / 44; return k < .82 ? 4.6 + k / .82 * 25 : 29.6 + (k - .82) / .18 * 1.3; };
    const go = (ms) => { if (!seen) return; const dt = Math.min(60, ms - (go.t || ms)); go.t = ms; if (wrote < 1e4) { wrote += dt * .95; } if (ms - lastFog > 120) { lastFog = ms; f.globalAlpha = .012; f.drawImage(mist, 0, 0); f.globalAlpha = 1; if (wrote > 8e3 && runs.length < 9 && Math.random() < .02) runs.push([[.17, .33, .66, .8, .2, .7, .84][Math.floor(Math.random() * 7)], Math.random() < .5 ? .36 : .8, 0]); runs.forEach((r) => { if (r[2] < .09) r[2] += .0012; }); } frame(ms, clock(ms)); requestAnimationFrame(go); };
    const start = () => { size(); if (still) frame(0, 29.9); else requestAnimationFrame(go); }; start(); addEventListener('resize', () => { size(); if (still) frame(0, 29.9); });
    glass.addEventListener('pointermove', (e) => { const b = glass.getBoundingClientRect(); wipe(e.clientX - b.left, e.clientY - b.top); }); glass.addEventListener('pointerleave', () => at = null); new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was && W) requestAnimationFrame(go); }).observe(glass);
    const sc = document.querySelector('.side11 canvas'), s = sc.getContext('2d'), list = $$('.post[data-t]'); let near = false, now = 1, want = 1; const day = () => { const y = innerHeight * .45; let p = list[0]; for (const q of list) { if (q.getBoundingClientRect().top < y) p = q; else break; } const m = p.id.match(/-(\d\d)(\d\d)/); want = +p.dataset.t + (+m[1] + m[2] / 60) / 24; };
    const small = (ms) => { if (!near) return; const w = sc.clientWidth, h = sc.clientHeight; if (sc.width !== Math.round(w * dpr) || sc.height !== Math.round(h * dpr)) { sc.width = Math.round(w * dpr); sc.height = Math.round(h * dpr); } now += (want - now) * .06; s.setTransform(dpr, 0, 0, dpr, 0, 0); const V = Wn.view(s, w, h, now, ms), e = Math.max(9, Math.min(w, h) * .045); Wn.sash(s, w, h, now, ms, V, { edge: e, bar: e * .8 }); if (still) { now = want; return; } Wn.draught(s, w, h, now, ms); requestAnimationFrame(small); };
    addEventListener('scroll', () => { day(); if (still && near) { now = want; small(0); } }, { passive: true }); new IntersectionObserver(([e]) => { const was = near; near = e.isIntersecting; if (near && !was) { day(); requestAnimationFrame(small); } }).observe(sc);
  }

  // December 2025: the water stands as high as you have read; when it reaches the arks they float.
  const gauge = document.querySelector('.gauge');
  if (gauge) {
    const sea = gauge.querySelector('.sea'), boats = $$('.bw', gauge), voy = document.querySelector('.voy'); let lvl = null, now = false;
    const rise = () => { now = false; const o = voy.getBoundingClientRect(), p = Math.max(0, Math.min(1, (innerHeight * .5 - o.top) / (o.height - innerHeight * .5))), y = 1010 - p * 650, want = still || lvl === null ? y : lvl + (y - lvl) * .09; lvl = want; sea.setAttribute('transform', `translate(0 ${lvl.toFixed(1)})`); boats.forEach((b, i) => { b.style.transform = `translate(${b.classList.contains('b1') ? 352 : 150}px, ${Math.min(b.classList.contains('b1') ? 912 : 930, lvl + 22).toFixed(1)}px)`; }); gauge.classList.toggle('aground', lvl > 890); gauge.firstElementChild.setAttribute('viewBox', innerWidth < 800 ? `-120 ${(Math.min(930, lvl) - 262).toFixed(1)} 740 356` : '0 0 500 1000'); if (Math.abs(y - lvl) > .4) ask(); };
    const ask = () => { if (!now) { now = true; requestAnimationFrame(rise); } }; addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); rise();
    // on a phone the two arks sail one above the other
    const two = document.querySelector('.aboard svg'), fit = () => { const t = innerWidth < 800; two.setAttribute('viewBox', t ? '-40 -300 860 1250' : '0 0 1600 900'); two.querySelector('.fl1').setAttribute('transform', t ? 'translate(-14 -90)' : 'translate(792 388) scale(.9)'); two.querySelector('.fl0').setAttribute('transform', t ? 'translate(-14 380)' : 'translate(64 412) scale(.9)'); two.querySelector('.far').setAttribute('transform', t ? 'translate(0 -440)' : ''); two.querySelector('.mid').setAttribute('display', t ? 'inline' : 'none'); }; fit(); addEventListener('resize', fit);
  }

  // February 2026: pull the saw along the pencil line, then the fire. Moving up and down saws; afterwards the pointer is the torch, and a press pickles the copper clean.
  const smith = document.querySelector('.smith');
  if (smith && window.COPPER) {
    const K = window.COPPER, cv = smith.querySelector('.metal'), g = cv.getContext('2d'), sawEl = smith.querySelector('.saw'), N = 620, T = K.make(N, false, true), tex = document.createElement('canvas'), tx = tex.getContext('2d'), wood = document.createElement('canvas'), img = tx.createImageData(N, N);
    tex.width = tex.height = N; const redo = (x0, y0, x1, y1) => { x0 = Math.max(0, x0 | 0); y0 = Math.max(0, y0 | 0); x1 = Math.min(N, Math.ceil(x1)); y1 = Math.min(N, Math.ceil(y1)); if (x1 <= x0 || y1 <= y0) return; const d = tx.createImageData(x1 - x0, y1 - y0); K.paint(T, d.data, x1 - x0, x0, y0, x1, y1); tx.putImageData(d, x0, y0); };
    { const w = 860, h2 = 540, c = wood.getContext('2d'), d = c.createImageData(w, h2); wood.width = w; wood.height = h2; for (let j = 0; j < h2; j++) for (let i = 0; i < w; i++) { const u = i / 86, v = j / 86, n = K.fbm(u, v * 1.6, 41), gr = K.noise(u * .8, v * 30 + 3 * K.noise(u * .5, v * .7, 47), 42) + .6 * K.noise(u * 1.6, v * 62, 48), st = K.ss(.6, .95, K.fbm(u * .7 + 4, v * 1.1, 43)), sp = K.ss(.93, .97, K.noise(u * 9, v * 14, 44)), pale = K.ss(.6, .8, K.fbm(u * .8, v * .8 + 9, 45)), L = .62 + .3 * n + .2 * gr - .34 * st - .3 * sp + .2 * pale, o = (j * w + i) * 4; d.data[o] = 142 * L; d.data[o + 1] = 114 * L; d.data[o + 2] = 92 * L; d.data[o + 3] = 255; } c.putImageData(d, 0, 0); }
    // the letters are cut from the same brass
    { const n = 420, B = K.make(n, true), c = document.createElement('canvas'); c.width = c.height = n; const q = c.getContext('2d'), d = q.createImageData(n, n); K.paint(B, d.data, n, 0, 0, n, n); q.putImageData(d, 0, 0); smith.querySelector('h1').style.backgroundImage = `url(${c.toDataURL('image/jpeg', .86)})`; }
    const O = K.OUT, sum = [0]; O.forEach((p, i) => { if (i) sum.push(sum[i - 1] + Math.hypot(p[0] - O[i - 1][0], p[1] - O[i - 1][1])); }); const LEN = sum[sum.length - 1];
    const line = new Path2D(); O.forEach((p, i) => i ? line.lineTo(...p) : line.moveTo(...p)); line.closePath(); const rest = new Path2D(); rest.rect(-.095, -.095, 1.19, 1.19); rest.addPath(line);
    let W, H, s, cx, cy, r = Math.min(2, devicePixelRatio || 1), k = 0, off = 0, stroke = 0, at = null, hand = -1e4, seen = true, last = 0, fire = false, sweep = 0; const dust = [], TOUR = [[.05, .3], [.2, .5], [.12, .62], [.38, .72], [.42, .95], [.44, .6], [.36, .36], [.42, .08], [.56, .2], [.74, .32], [.92, .44], [.8, .6], [.66, .78], [.86, .5], [.6, .5], [.2, .4], [.4, .8], [.5, .1]];
    const size = () => { W = smith.clientWidth; H = smith.clientHeight; cv.width = W * r; cv.height = H * r; const tall = W < 800 || W < H * 1.25; smith.classList.toggle('tall', tall); s = tall ? Math.min(W * .92, H * .5) : Math.min(H * .84, W * .5); cx = tall ? W * .5 : W * .725; cy = tall ? H * .68 : H * .51; smith.style.setProperty('--s', s + 'px'); };
    const px = (p) => [cx + (p[0] - .5) / 1.2 * s, cy + (p[1] - .5) / 1.2 * s], tip = (l) => { let i = 1; while (i < sum.length - 1 && sum[i] < l) i++; const t = (l - sum[i - 1]) / (sum[i] - sum[i - 1] || 1), a = O[i - 1], b = O[i]; return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; };
    const into = () => { g.translate(cx, cy); g.scale(s / 1.2, s / 1.2); g.translate(-.5, -.5); }, sheet = () => g.drawImage(tex, -.1, -.1, 1.2, 1.2);
    const heat = (u, v, amt, free) => { const R = .15 * N / 1.2, X = (u + .1) / 1.2 * N, Y = (v + .1) / 1.2 * N, x0 = Math.max(0, X - R * 2 | 0), x1 = Math.min(N, X + R * 2 | 0), y0 = Math.max(0, Y - R * 2 | 0), y1 = Math.min(N, Y + R * 2 | 0); for (let j = y0; j < y1; j++) for (let i = x0; i < x1; i++) { const w = Math.exp(-((i - X) ** 2 + (j - Y) ** 2) / (R * R)); if (w < .03) continue; const o = j * N + i; if (free) T.H[o] = Math.min(1.5, T.H[o] + amt * w * .5); else T.H[o] += (K.goal(i / N * 1.2 - .1, j / N * 1.2 - .1) - T.H[o]) * Math.min(1, amt * w * 1.7); } redo(x0, y0, x1, y1); };
    const flame = (x, y, ms) => { const f = 1 + .1 * Math.sin(ms / 31) + .07 * Math.sin(ms / 13), z = s / 700; g.save(); g.translate(x, y); g.globalCompositeOperation = 'lighter'; const q = g.createRadialGradient(0, 0, 0, 0, 0, 120 * z); q.addColorStop(0, 'rgba(255,190,90,.75)'); q.addColorStop(.35, 'rgba(255,110,30,.28)'); q.addColorStop(1, 'rgba(255,80,0,0)'); g.fillStyle = q; g.fillRect(-130 * z, -130 * z, 260 * z, 260 * z); g.rotate(-.72); g.scale(z, z); [[200 * f, 26, 'rgba(70,120,255,.55)'], [150 * f, 17, 'rgba(120,180,255,.7)'], [84 * f, 8, 'rgba(235,250,255,.95)']].forEach(([l, w, c], i) => { const e = 236, a = e - l; g.fillStyle = c; g.beginPath(); g.moveTo(e, -w * .55); g.quadraticCurveTo(e - l * .45, -w * 1.25, a + (i ? 40 : 0), 0); g.quadraticCurveTo(e - l * .45, w * 1.25, e, w * .55); g.fill(); }); g.globalCompositeOperation = 'source-over'; const m = g.createLinearGradient(0, -16, 0, 16); m.addColorStop(0, '#F2D79A'); m.addColorStop(.5, '#B98B3E'); m.addColorStop(1, '#5E431A'); g.fillStyle = m; g.fillRect(232, -15, 46, 30); g.fillRect(276, -9, 520, 18); g.fillStyle = '#2A1D0C'; g.fillRect(232, -10, 4, 20); g.restore(); };
    const draw = (ms) => {
      g.setTransform(r, 0, 0, r, 0, 0); const q = Math.max(W / 860, H / 540); g.drawImage(wood, (W - 860 * q) / 2, (H - 540 * q) / 2, 860 * q, 540 * q);
      const u1 = s / 700, e = off * off * (3 - 2 * off);
      if (off < 1) { g.save(); g.translate(e * s * .5, e * s * .9); g.translate(cx, cy); g.rotate(e * .5); g.translate(-cx, -cy); g.save(); into(); g.shadowColor = 'rgba(18,10,4,.6)'; g.shadowBlur = 22 * u1 * r; g.shadowOffsetX = 10 * u1 * r; g.shadowOffsetY = 14 * u1 * r; g.fillStyle = '#A8633C'; g.fill(k < 1 ? (() => { const a = new Path2D(); a.rect(-.095, -.095, 1.19, 1.19); return a; })() : rest, 'evenodd'); g.restore(); g.save(); into(); g.beginPath(); if (k < 1) { g.rect(-.095, -.095, 1.19, 1.19); g.clip(); } else g.clip(rest, 'evenodd'); sheet(); g.strokeStyle = 'rgba(255,214,170,.7)'; g.lineWidth = .006; g.strokeRect(-.095, -.095, 1.19, 1.19); g.restore(); g.restore(); }
      if (k < 1) { g.save(); into(); g.lineWidth = .0035; g.strokeStyle = 'rgba(40,26,20,.75)'; g.stroke(line); g.lineJoin = 'round'; g.beginPath(); const l = k * LEN; O.forEach((p, i) => { if (sum[i] <= l) i ? g.lineTo(...p) : g.moveTo(...p); }); g.lineTo(...tip(l)); g.save(); g.translate(.0025, .003); g.lineWidth = .008; g.strokeStyle = 'rgba(255,220,180,.8)'; g.stroke(); g.restore(); g.lineWidth = .007; g.strokeStyle = '#21140C'; g.stroke(); g.restore(); }
      else { g.save(); into(); g.save(); g.shadowColor = 'rgba(18,10,4,.65)'; g.shadowBlur = 26 * u1 * r; g.shadowOffsetX = 12 * u1 * r; g.shadowOffsetY = 18 * u1 * r; g.fillStyle = '#5A3420'; g.fill(line); g.restore(); g.save(); g.clip(line); sheet(); g.lineWidth = .012; g.strokeStyle = 'rgba(20,10,6,.55)'; g.save(); g.translate(-.004, -.005); g.stroke(line); g.restore(); g.lineWidth = .007; g.strokeStyle = 'rgba(255,206,160,.75)'; g.save(); g.translate(.002, .003); g.stroke(line); g.restore(); g.restore(); g.restore(); }
      g.fillStyle = '#E9A062'; dust.forEach((d) => { g.globalAlpha = Math.min(1, d[4]); g.fillRect(d[0], d[1], d[5], d[5]); }); g.globalAlpha = 1;
    };
    const go = (ms) => {
      if (!seen) return; const dt = Math.min(.05, (ms - last) / 1000 || .016), idle = ms - hand > 2600; last = ms;
      if (k < 1) { const v = idle ? .055 : 0; k = Math.min(1, k + v * dt + stroke * .00016); const y = idle ? Math.sin(ms / 170) * s * .1 : Math.max(-1, Math.min(1, ((at ? at[1] : cy) - cy) / (s * .5))) * s * .12, p = px(tip(k * LEN)), z = s * .5 / 360; if (idle || stroke > .5) for (let i = 0; i < 2; i++) dust.push([p[0], p[1], (Math.random() - .5) * 1.6, .4 + Math.random() * 1.2, 1.6 + Math.random() * 3, 1 + Math.random() * 1.8]); stroke *= .5; sawEl.style.transform = `translate(${p[0]}px,${p[1]}px) rotate(18deg) translate(${-60 * z}px,${-190 * z + y}px)`; sawEl.style.transformOrigin = '0 0'; }
      else { if (off < 1) off = Math.min(1, off + dt / 1.5); if (!fire) { fire = true; smith.classList.add('fire'); } }
      dust.forEach((d) => { if (d[3] > 0) { d[0] += d[2]; d[1] += d[3]; d[3] += .05; if (d[3] > 2.6) d[3] = 0; } d[4] -= dt; }); while (dust.length && dust[0][4] <= 0) dust.shift();
      let hot = null; if (off >= 1) { if (!idle && at) { hot = [((at[0] - cx) * 1.2 / s) + .5, ((at[1] - cy) * 1.2 / s) + .5]; heat(hot[0], hot[1], dt * 1.1, true); } else if (sweep < TOUR.length - 1) { sweep += dt * .85; const i = Math.min(TOUR.length - 2, Math.floor(sweep)), t = Math.min(1, sweep - i); hot = [0, 1].map((j) => TOUR[i][j] + (TOUR[i + 1][j] - TOUR[i][j]) * t); heat(hot[0], hot[1], dt * 3.2, false); } }
      draw(ms); if (hot) flame(...px(hot), ms); requestAnimationFrame(go);
    };
    redo(0, 0, N, N); size(); addEventListener('resize', () => { size(); if (still) draw(0); });
    smith.addEventListener('pointermove', (e) => { const b = smith.getBoundingClientRect(), y = e.clientY - b.top; if (at) stroke += Math.abs(y - at[1]); at = [e.clientX - b.left, y]; hand = performance.now(); });
    smith.addEventListener('pointerdown', () => { if (off >= 1) { T.H.fill(0); redo(0, 0, N, N); sweep = 0; } });
    if (still) { K.finish(T); redo(0, 0, N, N); k = off = 1; smith.classList.add('fire'); draw(0); } else { new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) requestAnimationFrame(go); }).observe(smith); requestAnimationFrame(go); }
    $$('.dy').forEach((d) => { const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { d.classList.add('met'); o.disconnect(); } }, { rootMargin: '0px 0px -45% 0px' }); o.observe(d); });
    // worn at last: the whole stem of white orchids on its vertebra, on a chain; on its other side, the copper one that went through the fire. It turns by itself, or when pressed
    const worn = document.querySelector('.worn'), wc = worn.querySelector('canvas'), w2 = wc.getContext('2d'); let A = still ? 0 : .32, vA = 0, on = false, lx = null, made = null, side = 0, turn = 0, held = 0, was_ = 0; const phal = new Image(), pv = worn.querySelector('.phal'); phal.onload = () => { if (still && on) hang(); }; phal.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1500" viewBox="${pv.getAttribute('viewBox')}">${pv.innerHTML}</svg>`);
    const cut = (P, holes, mat, n) => { const c = document.createElement('canvas'), q = c.getContext('2d'); c.width = c.height = n; const d = q.createImageData(n, n); K.paint(mat, d.data, n, 0, 0, n, n); const t = document.createElement('canvas'); t.width = t.height = n; t.getContext('2d').putImageData(d, 0, 0); const p = new Path2D(), M = (a) => a.forEach((v, i) => { const x = (v[0] + .1) / 1.2 * n, y = (v[1] + .1) / 1.2 * n; i ? p.lineTo(x, y) : p.moveTo(x, y); }); M(P); p.closePath(); if (holes) { M(holes); p.closePath(); } q.save(); q.clip(p, 'evenodd'); q.drawImage(t, 0, 0); q.lineWidth = n * .012; q.strokeStyle = 'rgba(20,10,6,.5)'; q.save(); q.translate(-n * .003, -n * .004); q.stroke(p); q.restore(); q.lineWidth = n * .006; q.strokeStyle = 'rgba(255,226,180,.8)'; q.save(); q.translate(n * .002, n * .003); q.stroke(p); q.restore(); q.restore(); return c; };
    const hang = () => {
      if (!on) return; if (!made) made = [cut(K.BONE, K.HOLE, K.make(420, true), 420), cut(K.OUT, null, K.finish(K.make(700, false, true)), 700)];
      const W2 = worn.clientWidth, H2 = worn.clientHeight, tall = W2 < 800; if (wc.width !== Math.round(W2 * r) || wc.height !== Math.round(H2 * r)) { wc.width = W2 * r; wc.height = H2 * r; }
      vA += -Math.sin(A) * .0022 - vA * .006; A += vA; const X = W2 * (tall ? .5 : .66), len = H2 * (tall ? .15 : .16), S = Math.min(H2 * .37, W2 * (tall ? .74 : .34)); w2.setTransform(r, 0, 0, r, 0, 0); w2.clearRect(0, 0, W2, H2);
      const ex = X + Math.sin(A) * len, ey = Math.cos(A) * len; [-1, 1].forEach((d) => { const bx = X + d * W2 * (tall ? .2 : .1), n = Math.round(Math.hypot(bx - ex, ey + 30) / 9); for (let i = 0; i < n; i++) { const t = i / n, x = bx + (ex - bx) * t, y = -30 + (ey + 30) * t + Math.sin(t * Math.PI) * 9, an = Math.atan2(ey + 30, ex - bx); w2.save(); w2.translate(x, y); w2.rotate(an); w2.lineWidth = 1.8; w2.strokeStyle = i % 2 ? '#8A672C' : '#D9B45E'; w2.beginPath(); w2.ellipse(0, 0, 5.6, i % 2 ? 1.2 : 3.2, 0, 0, 7); w2.stroke(); w2.restore(); } });
      w2.save(); w2.translate(ex, ey); w2.rotate(-A * 1.15); w2.shadowColor = 'rgba(60,34,14,.4)'; w2.shadowBlur = 24 * r; w2.shadowOffsetX = 18 * r; w2.shadowOffsetY = 26 * r; const now_ = performance.now(), dt = Math.min(.05, (now_ - was_) / 1000); was_ = now_; if (still) turn = side; else if (turn < side) { turn = Math.min(side, turn + dt / 1.7); held = 0; } else if ((held += dt) > 5) side++;
      const f2 = turn - Math.floor(turn), th = (Math.floor(turn) + f2 * f2 * (3 - 2 * f2)) * Math.PI, face = Math.cos(th), thin = Math.max(.03, Math.abs(face)), u2 = S * .88 / 192, S2 = S * 1.4; w2.save(); w2.scale(face < 0 ? -thin : thin, 1); w2.drawImage(made[0], -112 * u2 - S * .106, 231 * u2 - S * .1, S * 1.1, S * 1.1); w2.restore();
      w2.shadowOffsetX = 5 * r; w2.shadowOffsetY = 8 * r; w2.shadowBlur = 9 * r; w2.save(); w2.scale(thin, 1); if (face < 0) w2.drawImage(made[1], -S2 * .48, -S2 * .115, S2, S2); else if (phal.complete) w2.drawImage(phal, -136 * u2, -29 * u2, 240 * u2, 300 * u2); w2.restore(); w2.shadowColor = 'transparent'; w2.lineWidth = 3.4; w2.strokeStyle = '#D9B45E'; w2.beginPath(); w2.arc(0, 1, 8, 0, 7); w2.stroke(); w2.restore(); if (!still) requestAnimationFrame(hang);
    };
    new IntersectionObserver(([e]) => { const was = on; on = e.isIntersecting; if (on && !was) requestAnimationFrame(hang); }).observe(worn);
    wc.addEventListener('click', () => { side = Math.floor(turn) + 1; if (still) hang(); });
    worn.addEventListener('pointermove', (e) => { if (lx !== null) vA += Math.max(-.02, Math.min(.02, (e.clientX - lx) * .00035)); lx = e.clientX; }); worn.addEventListener('pointerleave', () => lx = null);
  }

  // April 2026: point the laser. Into the ball it makes a measurement; ten of them, none to be believed, then a line.
  const bench = document.querySelector('.bench');
  if (bench) {
    const svg = bench.querySelector('.lab'), q = (s) => svg.querySelector(s), M = [792, 474], PORT = [566, 468], run = q('.run'), rr = q('.rr'), dots = q('.dots'), fit = q('.fit');
    const frame = () => { const w = bench.clientWidth, h = bench.clientHeight; svg.setAttribute('viewBox', w / h < .95 ? '40 -480 800 1600' : '0 0 1600 900'); bench.classList.toggle('tall', w / h < .95); }; frame(); addEventListener('resize', frame);
    const X = [.04, .14, .25, .35, .46, .56, .67, .77, .88, .97], px = (x) => 1042 + x * 182, py = (y) => 274 - y * 96;
    const line = (P) => { const n = P.length, a = P.reduce((s, p) => s + p[0], 0) / n, b = P.reduce((s, p) => s + p[1], 0) / n, xy = P.reduce((s, p) => s + (p[0] - a) * (p[1] - b), 0), xx = P.reduce((s, p) => s + (p[0] - a) ** 2, 0), yy = P.reduce((s, p) => s + (p[1] - b) ** 2, 0), k = xy / xx; return { k, c: b - k * a, r: xy * xy / (xx * yy) }; };
    // the good set: the residue is shrunk until R² is what it was
    const good = (() => { const e = [.3, -.5, .2, .6, -.7, .1, .5, -.6, -.1, .4], P = X.map((x, i) => [x, e[i]]), f = line(P), z = P.map(([x, y]) => y - f.k * x - f.c), ss = z.reduce((s, v) => s + v * v, 0), a = X.reduce((s, x) => s + x, 0) / 10, xx = X.reduce((s, x) => s + (x - a) ** 2, 0) * .85 * .85, g = Math.sqrt(xx * (1 / .9888 - 1) / ss); return X.map((x, i) => [x, .07 + .85 * x + z[i] * g]); })();
    let pts = [], done = false, inn = 0, at = [640, 560], hand = 0, seen = true, last = 0, wait = 0, hot = false;
    // five at 660 nm, five at 800 nm; the second is there all the same, only nobody can see it
    const wave = (n) => { bench.classList.toggle('nir', n === 800); $$('.nm', svg).forEach((t) => t.textContent = n + ' nm'); };
    const show = () => {
      const P = done ? good : pts; dots.innerHTML = P.map(([x, y], i) => `<circle cx="${px(x).toFixed(1)}" cy="${py(y).toFixed(1)}" r="5" fill="${i < 5 ? '#D9351F' : '#4A2138'}"/>`).join('');
      if (P.length > 2) { const f = line(P); rr.textContent = `R² = ${f.r.toFixed(done ? 4 : 2)}`; fit.setAttribute('d', `M${px(0)} ${py(f.c).toFixed(1)}L${px(1)} ${py(f.c + f.k).toFixed(1)}`); } else { rr.textContent = ''; fit.setAttribute('d', ''); }
    };
    const shot = () => {
      if (done) return; pts.push([X[pts.length], .08 + Math.random() * .84]); show(); if (pts.length === 5) setTimeout(() => wave(800), 300);
      if (!still) run.animate([{ strokeDashoffset: 7, opacity: 1 }, { strokeDashoffset: -100, opacity: 1 }], { duration: 700, easing: 'ease-in' });
      if (pts.length === 10) { wait = 1; setTimeout(() => { done = true; wait = 0; show(); bench.classList.add('done'); wave(660); }, 1300); }
    };
    const aim = () => {
      let [x, y] = at; x = Math.min(x, 740); let end = [x, y]; const d = Math.hypot(x - PORT[0], y - PORT[1]), now = d < 46; if (now) end = PORT;
      else if (x < 440 || Math.hypot(x - 440, y - 446) < 116) { const a = [M[0] - x, M[1] - y], l = Math.hypot(...a), from = Math.max(0, (440 - x) / a[0] * l); let t = from; while (Math.hypot(x + a[0] / l * t - 440, y + a[1] / l * t - 446) < 116) t += 4; end = [x + a[0] / l * t, y + a[1] / l * t]; }
      const D = `M${M}L${end.map((v) => v.toFixed(1))}`; q('.b2').setAttribute('d', D); q('.bg2').setAttribute('d', D); q('.spot').setAttribute('cx', end[0]); q('.spot').setAttribute('cy', end[1]);
      q('.mirror').setAttribute('transform', `rotate(${(Math.atan2(end[1] - M[1], end[0] - M[0]) * 90 / Math.PI + (end[1] < M[1] ? 180 : 0) - 90 + 14).toFixed(1)})`);
      if (now !== hot) { hot = now; bench.classList.toggle('hot', hot); } return now;
    };
    const go = (ms) => {
      if (!seen) return; const dt = Math.min(60, ms - last); last = ms;
      if (ms - hand > 4000) { const t = ms / 1000, k = (t % 9) / 9, S = [[640, 330], [640, 640], PORT, PORT, PORT, [610, 700], [680, 300], [640, 330]], i = Math.min(6, Math.floor(k * 7)), f = Math.max(0, Math.min(1, (k * 7 - i) * 2 - .6)), w = f * f * (3 - 2 * f); g_ = 1 - Math.pow(.9, dt / 16.7); at = at.map((v, j) => v + (S[i][j] + (S[i + 1][j] - S[i][j]) * w - v) * g_); }
      if (aim() && !wait) { inn += dt; if (inn > 460) { inn = 0; shot(); } } else if (!hot) inn = 200;
      requestAnimationFrame(go);
    };
    const move = (e) => { const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse()); at = [p.x, p.y]; hand = performance.now(); if (still) aim(); };
    bench.addEventListener('pointermove', move); bench.addEventListener('pointerdown', (e) => { move(e); if (at[0] > 1300 && at[1] > 490 && at[1] < 630) { wave(bench.classList.contains('nir') ? 660 : 800); return; } if (done) { done = false; pts = []; wave(660); bench.classList.remove('done'); show(); } });
    if (still) { at = PORT; aim(); done = true; bench.classList.add('done'); show(); } else { new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) requestAnimationFrame(go); }).observe(bench); requestAnimationFrame(go); }

    const leave = document.querySelector('.leave'); let mine = false; leave.addEventListener('click', () => { mine = true; leave.classList.toggle('go'); });
    new IntersectionObserver(([e], o) => { if (!e.isIntersecting) return; o.disconnect(); setTimeout(() => { if (!mine) leave.classList.add('go'); }, still ? 0 : 1500); }, { threshold: .6 }).observe(leave);
  }

  // May 2026: the beads hang in the liquid, are pushed aside by the writing, and go on the wire at the end.
  const pool = document.querySelector('.beads');
  if (pool) {
    const { LIST, HEART, render } = window.BEADS, g = pool.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1), hero = document.querySelector('.phase'), h1 = hero.querySelector('h1'), strand = document.querySelector('.strand'), verse = document.querySelector('.poem');
    let aside = 0, W, H, U, title, at = null, lastY = scrollY, push = 0, then = 0, todo = [], wet = []; const rnd = (a, b) => a + Math.random() * (b - a);
    let seed = 7; const sr = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    const all = LIST.map((s, i) => ({ s, i, a: sr() * 6.28, w: 0, vx: 0, vy: 0, u: sr(), v: sr(), m: sr(), k: 1 })), heart = [-1, 1].map((half) => ({ s: HEART, half, i: 90 + half, a: 0, w: 0, vx: 0, vy: 0, u: 0, v: 0, m: .5, k: 1.75 }));
    // spread evenly: each place is the emptiest of many tries
    const put = []; all.forEach((b) => { let best = -1; for (let n = 0; n < 40; n++) { const u = sr(), v = sr(), d = Math.min(1, ...put.map((p) => Math.hypot((p[0] - u) * 1.5, p[1] - v)), Math.hypot((u - .66) * 1.5, v - .4) - .06); if (d > best) { best = d; b.u = u; b.v = v; } } put.push([b.u, b.v]); });
    const make = (b) => { const r = U * b.k * dpr, o = render(b.s, r, b.i + 3, b.half), c = document.createElement('canvas'); c.width = c.height = o.n; c.getContext('2d').putImageData(new ImageData(o.d, o.n, o.n), 0, 0); b.pic = c; b.ext = o.ext * U * b.k; b.r = Math.max(b.s[1], b.s[2]) * U * b.k; const z = document.createElement('canvas'), y = z.getContext('2d'), q = y.createRadialGradient(48, 48, 4, 48, 48, 48); z.width = z.height = 96; q.addColorStop(0, b.s[4] + '66'); q.addColorStop(.6, b.s[4] + '2A'); q.addColorStop(1, b.s[4] + '00'); y.fillStyle = q; y.fillRect(0, 0, 96, 96); b.cast = z; };
    const words = () => {
      title = document.createElement('canvas'); title.width = W * dpr; title.height = hero.offsetHeight * dpr; const t = title.getContext('2d'), c = getComputedStyle(h1), b = h1.getBoundingClientRect(), o = hero.getBoundingClientRect(); t.scale(dpr, dpr);
      const f = t.createLinearGradient(0, 0, 0, hero.offsetHeight); f.addColorStop(0, '#F9A48F'); f.addColorStop(.5, '#FBCDB9'); f.addColorStop(1, '#E3EBC9'); t.fillStyle = f; t.fillRect(0, 0, W, hero.offsetHeight);
      t.font = `${c.fontWeight} ${c.fontSize} ${c.fontFamily}`; t.fillStyle = c.color; t.textBaseline = 'middle'; try { t.letterSpacing = c.letterSpacing; } catch (e) {} t.fillText(h1.textContent, b.left - o.left, b.top - o.top + b.height * .5);
    };
    const size = () => {
      W = innerWidth; H = pool.clientHeight; pool.width = W * dpr; pool.height = H * dpr; U = Math.max(23, Math.min(50, Math.sqrt(W * H) / 25)); words(); todo = [...heart, ...all]; wet = Array.from({ length: Math.round(W / 26) }, () => ({ x: rnd(0, W), y: rnd(0, H), r: rnd(1, 3.4), v: rnd(.1, .45) }));
      [...all, ...heart].forEach((b) => { if (b.x === undefined) { const p = home(b, 0); b.x = p[0]; b.y = p[1]; } });
    };
    const small = () => W < 900;
    const home = (b, stage) => {
      if (b.half) { if (stage < 1) return [W * (small() ? .56 : .67) + b.half * U * .62, H * (small() ? .33 : .4) + b.half * U * .3, b.half * .2]; const r = strand.getBoundingClientRect(); return stage === 1 ? [small() || aside ? W + U * 4 : W * .86 + b.half * U * .5, H * .5 + b.half * U * .3, b.half * .24] : [W / 2 + b.half * U * .5, r.top + r.height * .77 + b.half * U * .22, b.half * .3]; }
      if (stage < 1) return [W * (.03 + .94 * b.u), H * (.06 + .9 * b.v), null]; if (aside) return [W + U * 3 + b.u * 80, H * (.02 + .96 * b.v), null];
      return [small() ? W + U * 3 + b.u * 60 : W * (.72 + .26 * b.u), H * (.02 + .96 * b.v), null];
    };
    let arc = null; const curve = () => { // the wire, hung from two points
      const r = strand.getBoundingClientRect(), w = Math.min(W * (small() ? .9 : .62), H * 1.15), x0 = W / 2 - w / 2, y0 = r.top + r.height * .06, D = r.height * .5, P = []; let L = 0;
      for (let i = 0; i <= 240; i++) { const t = i / 120 - 1, x = x0 + w * (t * .5 + .5) , y = y0 + D * (1 - Math.pow(Math.abs(t), 2.6)); if (i) L += Math.hypot(x - P[i - 1][0], y - P[i - 1][1]); P.push([x, y, L]); }
      return { P, L };
    };
    const spot = (l) => { const P = arc.P; let i = 1; while (i < 240 && P[i][2] < l) i++; const a = P[i - 1], b = P[i], t = Math.max(0, Math.min(1, (l - a[2]) / (b[2] - a[2]))); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, Math.atan2(b[1] - a[1], b[0] - a[0])]; };
    const sprite = (b, k) => { g.save(); g.translate(b.x, b.y); g.rotate(b.a); g.scale(k, k); g.drawImage(b.pic, -b.ext, -b.ext, b.ext * 2, b.ext * 2); g.restore(); };
    const shade = (b, k) => { const R = b.r * k; g.drawImage(b.cast, b.x - R * .95, b.y - R * .63, R * 2.5, R * 2.5); };
    const draw = (ms) => {
      const f = Math.min(2.5, (ms - then) / 16.7 || 1), t = ms / 1000; then = ms; for (let n = 0; n < 2 && todo.length; n++) make(todo.shift());
      let dy = scrollY - lastY; lastY = scrollY; if (Math.abs(dy) > H) dy = 0; push += (dy - push) * .12;
      const hr = hero.getBoundingClientRect(), sr_ = strand.getBoundingClientRect(), stage = hr.bottom > H * .45 ? 0 : sr_.top > H * .75 ? 1 : 2, q = Math.max(0, Math.min(1, (H * .75 - sr_.top) / (H * .7)));
      const vr = verse.getBoundingClientRect(); aside = vr.top < H * .8 && vr.bottom > H * .15;
      const need = LIST.reduce((s, b) => s + b[1] * 2, 0) * U; let kk = 1; if (stage === 2) { arc = curve(); kk = Math.min(1.15, arc.L * .97 / need); }
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
      g.lineWidth = 1; wet.forEach((o) => { o.y -= (o.v + push * .03) * f; o.x += Math.sin(t * .7 + o.y * .02) * .15 * f; if (o.y < -8) { o.y = H + 8; o.x = rnd(0, W); } if (o.y > H + 10) o.y = -6; g.fillStyle = 'rgba(255,255,255,.35)'; g.strokeStyle = 'rgba(255,255,255,.75)'; g.beginPath(); g.arc(o.x, o.y, o.r, 0, 7); g.fill(); g.stroke(); });
      if (stage === 2) { g.strokeStyle = 'rgba(70,72,78,.8)'; g.lineWidth = 1.4; g.beginPath(); arc.P.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke(); }
      let run = arc ? (arc.L - need * kk) / 2 : 0;
      all.forEach((b) => {
        const len = b.s[1] * 2 * U * kk, mine = run + len / 2; run += len; let p = home(b, stage), on = false;
        if (stage === 2) { const z = Math.max(0, Math.min(1, q * 1.7 - (b.i / LIST.length) * .7)); on = z > .02; if (on) p = spot(Math.max(0, mine * Math.min(1, z * 1.15))); }
        const pull = on ? .035 : aside ? .005 : .0016, damp = on ? .78 : .955;
        b.vx += ((p[0] - b.x) * pull + (on ? 0 : Math.sin(t * .31 + b.m * 20 + b.y * .006) * .035)) * f; b.vy += ((p[1] - b.y) * pull + (on ? 0 : Math.cos(t * .27 + b.m * 31 + b.x * .006) * .035 - push * .012 * (.5 + b.m))) * f;
        if (on) { b.x -= 0; b.y -= dy * .92; const d = ((p[2] - b.a + Math.PI) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2) - Math.PI; b.w = b.w * .75 + d * .06; } else b.w = b.w * .985 + (b.vx * .0007 + Math.sin(t * .2 + b.m * 9) * .00004) * f;
        b.on = on; b.vx *= Math.pow(damp, f); b.vy *= Math.pow(damp, f); b.kk = (b.kk || 1) + ((on ? kk : small() && stage === 2 ? kk : 1) - (b.kk || 1)) * .1;
      });
      heart.forEach((b) => { const p = home(b, stage), c = [(heart[0].x + heart[1].x) / 2, (heart[0].y + heart[1].y) / 2], near = at && Math.hypot(at[0] - c[0], at[1] - c[1]) < U * 3.2, m = home(heart[b.half > 0 ? 0 : 1], stage), T = near ? [(p[0] + m[0]) / 2, (p[1] + m[1]) / 2, 0] : p; b.vx += ((T[0] - b.x) * .006 + Math.sin(t * .5 + b.half) * .02) * f; b.vy += ((T[1] - b.y) * .006 + Math.cos(t * .43 + b.half) * .025) * f; if (stage === 2) b.y -= dy * .92; b.vx *= Math.pow(.9, f); b.vy *= Math.pow(.9, f); b.a += (T[2] - b.a) * .05 * f; });
      if (at) all.forEach((b) => { const dx = b.x - at[0], dz = b.y - at[1], d = Math.hypot(dx, dz) || 1; if (d < U * 4.4) { const k = (1 - d / (U * 4.4)); b.vx += (at[2] * .05 + dx / d * .22) * k * f; b.vy += (at[3] * .05 + dz / d * .22) * k * f; b.w += (dx * at[3] - dz * at[2]) / d * .0006 * k; } }); if (at) { at[2] *= .8; at[3] *= .8; }
      for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const a = all[i], b = all[j]; if (a.on || b.on) continue; const dx = b.x - a.x, dz = b.y - a.y, d = Math.hypot(dx, dz) || 1, m = (a.r + b.r || 0) * .98; if (d < m) { const k = (m - d) / d * .03; a.vx -= dx * k; a.vy -= dz * k; b.vx += dx * k; b.vy += dz * k; } }
      if (stage === 0) all.forEach((b) => { const c = [(heart[0].x + heart[1].x) / 2, (heart[0].y + heart[1].y) / 2], dx = b.x - c[0], dz = b.y - c[1], d = Math.hypot(dx, dz) || 1, m = U * 2.5 + (b.r || 0); if (d < m) { b.vx += dx / d * (m - d) * .004; b.vy += dz / d * (m - d) * .004; } });
      const every = [...all, ...heart]; every.forEach((b) => { b.x += b.vx * f; b.y += b.vy * f; if (!b.half) b.a += b.w * f; });
      every.forEach((b) => { if (b.pic && b.x < W + b.ext) shade(b, b.kk || 1); });
      every.forEach((b) => {
        if (!b.pic || b.x > W + b.ext * 2 || b.y < -b.ext * 2 || b.y > H + b.ext * 2) return; const k = b.kk || 1;
        if (b.s[3] === 'clear' && hr.bottom > 0 && title) { g.save(); g.beginPath(); g.ellipse(b.x, b.y, b.s[1] * U * k * .93, b.s[2] * U * k * .93, b.a, 0, 7); g.clip(); g.translate(b.x, b.y); g.scale(-.42, -.42); g.drawImage(title, -b.x, -(b.y - hr.top), W, hero.offsetHeight); g.restore(); }
        sprite(b, k);
      });
    };
    const loop = (ms) => { draw(ms); requestAnimationFrame(loop); };
    size(); document.fonts.load(`300 100px 'Noto Serif SC'`, '连续相').then(() => { words(); if (still) paintAll(); });
    const paintAll = () => { while (todo.length) make(todo.shift()); [...all, ...heart].forEach((b) => { const s = hero.getBoundingClientRect().bottom > H * .45 ? 0 : strand.getBoundingClientRect().top > H * .75 ? 1 : 2; b.vx = b.vy = b.w = 0; if (s < 2 || b.half) { const p = home(b, s); b.x = p[0]; b.y = p[1]; } }); for (let i = 0; i < 90; i++) draw(i * 17); then = 0; };
    let ww = W; addEventListener('resize', () => { if (innerWidth === ww && Math.abs(pool.clientHeight - H) < 120) return; ww = innerWidth; size(); if (still) paintAll(); });
    addEventListener('pointermove', (e) => { at = [e.clientX, e.clientY, at ? at[2] + e.movementX : 0, at ? at[3] + e.movementY : 0]; }, { passive: true }); addEventListener('pointerdown', (e) => { at = [e.clientX, e.clientY, 0, 0]; }, { passive: true }); ['pointerup', 'pointercancel'].forEach((k) => addEventListener(k, (e) => { if (e.pointerType !== 'mouse') at = null; })); document.documentElement.addEventListener('pointerleave', () => { at = null; });
    if (still) { let w; addEventListener('scroll', () => { clearTimeout(w); w = setTimeout(paintAll, 60); }, { passive: true }); } else requestAnimationFrame(loop);
  }

  // June 2026: seven stars on springs, low enough to take hold of; dust comes off them and lights the grass.
  const low = document.querySelector('.low');
  if (low) {
    const cv = low.querySelector('canvas'), g = cv.getContext('2d'), r = Math.min(2, devicePixelRatio || 1);
    const SHAPE = [[0, .30], [.2, .06], [.385, .17], [.56, .33], [.60, .66], [.925, .70], [1, .33]], JOIN = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 3]];
    let W, H, back, few = [], big = [], dust = [], held = null, at = null, seen = true, last = 0, touched = false; const rnd = (a, b) => a + Math.random() * (b - a);
    const size = () => {
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W * r; cv.height = H * r;
      const w = Math.min(W * .74, H * 1.25), h = w * .62, x = W < 700 ? W * .11 : W * .2, y = W < 700 ? H * .2 : H * .07;
      big = SHAPE.map(([a, b], i) => { const hx = x + a * w * (W < 700 ? 1.04 : 1), hy = y + b * h * (W < 700 ? 1.25 : 1); return { hx, hy, x: hx, y: hy, vx: 0, vy: 0, s: [1, 1.05, 1.1, .8, .95, .95, 1.15][i] }; });
      back = document.createElement('canvas'); back.width = W * r; back.height = H * r; const b = back.getContext('2d'); b.scale(r, r);
      for (let i = 0; i < W * H / 260; i++) { const t = Math.random(), k = (Math.random() + Math.random() + Math.random()) / 3 - .5, px = t * W * 1.2 - W * .1, py = H * .58 - t * H * .66 + k * H * .5; if (py > H * .62) continue; b.fillStyle = `rgba(${200 + Math.random() * 55 | 0},215,255,${rnd(.05, .4)})`; b.fillRect(px, py, rnd(.4, 1.2), rnd(.4, 1.2)); }
      for (let i = 0; i < W * H / 2600; i++) { b.fillStyle = `rgba(255,250,235,${rnd(.2, .9)})`; b.beginPath(); b.arc(Math.random() * W, Math.random() * H * .62, rnd(.4, 1.1), 0, 7); b.fill(); }
      few = Array.from({ length: Math.round(W * H / 9000) }, () => { const a = Math.random() * W, c = Math.random() * H * .6; return { hx: a, hy: c, x: a, y: c, s: rnd(.8, 1.9), p: rnd(0, 6) }; });
    };
    const glow = (x, y, s, a) => { const k = g.createRadialGradient(x, y, 0, x, y, s); k.addColorStop(0, `rgba(200,218,255,${a})`); k.addColorStop(1, 'rgba(160,190,255,0)'); g.fillStyle = k; g.fillRect(x - s, y - s, s * 2, s * 2); };
    const draw = (ms) => {
      const u = Math.min(W, H) / 800 + .35, t = ms / 1000, f = Math.min(2.5, (ms - last) / 16.7 || 1); last = ms;
      g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, W, H); g.drawImage(back, 0, 0, W, H);
      few.forEach((s) => { let tx = s.hx, ty = s.hy; if (at) { const dx = at[0] - s.hx, dy = at[1] - s.hy, d = Math.hypot(dx, dy); if (d < 190) { const k = (1 - d / 190) * .55; tx += dx * k; ty += dy * k; } } s.x += (tx - s.x) * .09 * f; s.y += (ty - s.y) * .09 * f; g.fillStyle = `rgba(255,248,225,${.55 + .4 * Math.sin(t * 1.6 + s.p)})`; g.beginPath(); g.arc(s.x, s.y, s.s, 0, 7); g.fill(); });
      big.forEach((s, i) => {
        if (s === held) return;
        let ax = (s.hx + Math.sin(t * .5 + i) * 3 - s.x) * .02, ay = (s.hy + Math.cos(t * .6 + i * 2) * 4 - s.y) * .02;
        JOIN.forEach(([a, b]) => { const o = big[a] === s ? big[b] : big[b] === s ? big[a] : null; if (o) { ax += (o.x - o.hx - (s.x - s.hx)) * .02; ay += (o.y - o.hy - (s.y - s.hy)) * .02; } });
        s.vx = (s.vx + ax * f) * Math.pow(.94, f); s.vy = (s.vy + ay * f) * Math.pow(.94, f); s.x += s.vx * f; s.y += s.vy * f;
      });
      g.strokeStyle = 'rgba(150,182,240,.75)'; g.lineWidth = 1.3; g.beginPath(); JOIN.forEach(([a, b]) => { g.moveTo(big[a].x, big[a].y); g.lineTo(big[b].x, big[b].y); }); g.stroke();
      big.forEach((s, i) => {
        const v = Math.hypot(s.vx, s.vy); if ((s === held ? Math.random() < .5 : v > 5 && Math.random() < .25)) dust.push({ x: s.x, y: s.y, vx: rnd(-1, 1) - s.vx * .1, vy: rnd(-.5, .8), l: 1, g: H * rnd(.72, .97) });
        const q = u * s.s * (s === held ? 1.35 : 1) * (1 + .06 * Math.sin(t * 2.3 + i * 1.7)); glow(s.x, s.y, 64 * q, .5); glow(s.x, s.y, 22 * q, .8);
        g.strokeStyle = 'rgba(255,246,214,.5)'; g.lineWidth = 1; g.beginPath(); g.moveTo(s.x - 26 * q, s.y); g.lineTo(s.x + 26 * q, s.y); g.moveTo(s.x, s.y - 26 * q); g.lineTo(s.x, s.y + 26 * q); g.stroke();
        g.fillStyle = '#FFF8DC'; g.beginPath(); g.arc(s.x, s.y, 7 * q, 0, 7); g.fill();
      });
      if (dust.length > 260) dust.splice(0, dust.length - 260);
      dust = dust.filter((d) => { if (d.y < d.g) { d.vy += .05 * f; d.x += d.vx * f; d.y += d.vy * f; } else d.l -= .004 * f; g.fillStyle = `rgba(255,236,170,${Math.max(0, d.l) * .9})`; g.beginPath(); g.arc(d.x, d.y, 1.7, 0, 7); g.fill(); return d.l > 0; });
      if (!touched && !still && t % 7 < .02 * f) { const s = big[4]; s.vy += 9; s.vx += 3; }
    };
    const run = (ms) => { if (!seen) return; draw(ms); requestAnimationFrame(run); };
    size(); draw(0); let ww = W; addEventListener('resize', () => { if (cv.clientWidth === ww && cv.clientHeight === H) return; ww = cv.clientWidth; size(); draw(last); });
    new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was && !still) requestAnimationFrame(run); }).observe(cv); if (!still) requestAnimationFrame(run);
    const spot = (e) => { const b = cv.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; }, nearest = (p, m) => big.map((s) => [Math.hypot(s.x - p[0], s.y - p[1]), s]).filter(([d]) => d < m).sort((a, b) => a[0] - b[0]).map((x) => x[1])[0];
    cv.addEventListener('touchstart', (e) => { if (nearest(spot(e.touches[0]), 46)) e.preventDefault(); }, { passive: false });
    cv.addEventListener('pointerdown', (e) => { const p = spot(e); held = nearest(p, e.pointerType === 'mouse' ? 38 : 46) || null; if (!held) return; touched = true; low.classList.add('held'); cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', (e) => { const p = spot(e); if (e.pointerType === 'mouse' || held) at = p; if (held) { held.vx = p[0] - held.x; held.vy = p[1] - held.y; held.x = p[0]; held.y = p[1]; if (still) draw(last); } });
    const drop = () => { if (held) { const v = Math.hypot(held.vx, held.vy), k = v > 9 ? 9 / v : 1; held.vx *= k; held.vy *= k; } held = null; low.classList.remove('held'); if (still) { big.forEach((s) => { s.x = s.hx; s.y = s.hy; s.vx = s.vy = 0; }); draw(last); } };
    ['pointerup', 'pointercancel'].forEach((k) => cv.addEventListener(k, (e) => { drop(); if (e.pointerType !== 'mouse') at = null; })); cv.addEventListener('pointerleave', () => { if (!held) at = null; });

    // Every post is a star, and the month is joined up behind them.
    const posts = document.querySelector('.posts'), chain = posts.querySelector('.chain');
    const string = () => { const o = posts.getBoundingClientRect(); let d = '', dots = ''; $$('.post', posts).forEach((p, i) => { const m = p.querySelector('.meta').getBoundingClientRect(), x = m.left - o.left - (innerWidth < 800 ? 13 : 22), y = m.top - o.top + 10, s = 2.6 + 4.4 * parseFloat(p.style.getPropertyValue('--s')); d += `${i ? 'L' : 'M'}${x.toFixed(1)} ${y.toFixed(1)}`; dots += `<circle class="halo" cx="${x}" cy="${y}" r="${s * 3.4}"/><circle cx="${x}" cy="${y}" r="${s}"/>`; }); chain.innerHTML = `<path d="${d}"/>${dots}`; };
    let soon; new ResizeObserver(() => { clearTimeout(soon); soon = setTimeout(string, 80); }).observe(posts); string();

    // The lane: the light goes where you point; the cat was there all along.
    const lane = document.querySelector('.alley'), torch = lane.querySelector('.torch'), ls = lane.querySelector('svg');
    const shine = (e) => { const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(ls.getScreenCTM().inverse()); torch.setAttribute('cx', p.x); torch.setAttribute('cy', p.y); lane.classList.toggle('lit', Math.hypot(p.x - 800, p.y - 550) < 270); };
    lane.addEventListener('pointermove', shine); lane.addEventListener('pointerdown', shine);
    lane.classList.add('lit');
  }

  // August 2026: scrolling is walking, from eight in the morning until the moon looks in.
  const day = document.querySelector('.day .me')?.closest('.day');
  if (day) {
    const view = day.querySelector('.view'), world = $$('.st, .lt', day), far = day.querySelector('.far'), sun = day.querySelector('.sun'), me = day.querySelector('.me'), clock = day.querySelector('.clock'), h1 = day.querySelector('h1'), legs = [me.querySelector('.lg1'), me.querySelector('.lg2')];
    const mix = (list, t) => { let i = 0; while (i < list.length - 2 && t > list[i + 1][0]) i++; const [a, x] = list[i], [b, y] = list[i + 1], k = Math.max(0, Math.min(1, (t - a) / (b - a))); return Array.isArray(x) ? x.map((v, j) => v + (y[j] - v) * k) : x + (y - x) * k; };
    const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), rgb = (c) => `rgb(${c.map(Math.round).join()})`, row = (l) => l.map(([t, h]) => [t, hex(h)]);
    const WHEN = [[330, 480], [1500, 570], [2500, 690], [3700, 754], [4500, 850], [5300, 930], [6000, 1040], [6700, 1120], [7000, 1140], [7420, 1222]];
    const TOP = row([[480, '#A9D8EE'], [754, '#6FBDE6'], [930, '#7DBFE0'], [1060, '#6A88B8'], [1130, '#2C3560'], [1222, '#0A1430']]), LOW = row([[480, '#F9E7C8'], [754, '#DFF1EE'], [930, '#F6E3BC'], [1060, '#F39A5E'], [1130, '#A8566A'], [1222, '#1C2446']]);
    const B1 = row([[480, '#C6DBDD'], [754, '#B4D7E2'], [1040, '#C48E88'], [1130, '#4A3F66'], [1222, '#161D38']]), B2 = row([[480, '#ABC5C8'], [754, '#98C3D0'], [1040, '#9A6C7C'], [1130, '#332F54'], [1222, '#10162C']]), DK = row([[480, '#FFF3E0'], [754, '#FFFFFF'], [960, '#FFF1DA'], [1060, '#F2B492'], [1130, '#6B6796'], [1222, '#3A4270']]);
    let busy = false;
    const go = () => {
      busy = false; const o = day.getBoundingClientRect(), H = view.clientHeight, W = view.clientWidth; if (o.bottom < -50 || o.top > innerHeight) return;
      const p = Math.max(0, Math.min(1, -o.top / (o.height - H))), u = H / 900, half = W / u / 2, from = 0, to = Math.min(8600 - half * 2, half < 600 ? 8270 - half : 8600), x = from + (to - from) * p, mid = x + half - 700;
      const t = mix(WHEN, half < 600 && p < 1 ? mid : 330 + p * 7090), css = (k, v) => view.style.setProperty(k, v);
      world.forEach((w) => w.style.transform = `translate3d(${-x * u}px,0,0)`); far.style.transform = `translate3d(${-p * Math.max(0, 3300 * u - W)}px,0,0)`;
      const dk = mix(DK, t), un = (l) => rgb(mix(l, t).map((v, i) => Math.min(255, v * 255 / dk[i]))); css('--top', un(TOP)); css('--low', un(LOW)); css('--b1', un(B1)); css('--b2', un(B2)); css('--dk', rgb(dk)); const eve = mix([[1030, 0], [1110, 1]], t); css('--eve', eve.toFixed(2)); css('--ink', eve > .4 ? '#FFF3D6' : '#1D3A1B');
      const a = (t - 400) / (1130 - 400); sun.style.transform = `translate(${W * (.04 + a * .9)}px, ${H * (.72 - Math.sin(Math.PI * Math.min(1.04, a)) * .62)}px)`; sun.style.background = t > 960 ? '#FFB65C' : '#FFF1B0';
      // the shadow: long to the west, short at noon, long to the east; on the rug it lies down
      const px = x + half * (W < 700 ? .9 : .72), rug = 700 + 3180 + 800 + 40, lie = Math.max(0, Math.min(1, 1.9 - Math.abs(px - rug) / 150)), k = (t - 760) / 330, s = me.clientHeight, step = px / 34;
      me.style.transform = `translate(${(px - x) * u - me.clientWidth / 2 - lie * 165 * u}px, ${H * .93 - s * .963 - lie * H * .03}px) rotate(${lie * 84}deg) skewX(${(1 - lie) * Math.max(-68, Math.min(68, k * 70))}deg) scaleY(${.34 + Math.min(1, Math.abs(k)) * .2 + lie * .42})`;
      me.style.opacity = .42 * (1 - eve); const sw = (1 - lie) * 24 * Math.sin(step); legs[0].style.transform = `rotate(${sw}deg)`; legs[1].style.transform = `rotate(${-sw}deg)`;
      h1.style.transform = `translate3d(${-x * u * 1.05}px,0,0)`; const m = Math.round(t); clock.textContent = `${String(m / 60 | 0).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`; clock.dateTime = clock.textContent;
    };
    const ask = () => { if (!busy) { busy = true; requestAnimationFrame(go); } };
    addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); go();
    const moon = day.querySelector('.moon'); addEventListener('pointermove', (e) => { const q = moon.getBoundingClientRect(), dx = e.clientX - q.left - q.width / 2, dy = e.clientY - q.top - q.height / 2, l = Math.hypot(dx, dy) || 1; const k = Math.min(1, l / 300) * 14; moon.style.transform = `translate(${dx / l * k}px, ${dy / l * k}px)`; }, { passive: true });
  }

  // March 2025: the corridor. You start at the last window and walk backwards, away from it.
  if (body.classList.contains('i-hall')) {
    const cv = document.querySelector('.hall3'), g = cv.getContext('2d'), calm3 = matchMedia('(prefers-reduced-motion: reduce)').matches; let W, H, F, c0, wait3 = false;
    const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), shade = (h, k) => `rgb(${hex(h).map((v) => Math.min(255, v * k) | 0)})`;
    // from, to (metres from the window); half width, height, floor
    const HALLS = [
      { a: 0, b: 42, w: 1.35, h: 2.8, y: 0, up: '#E6ABA6', low: '#D08D8B', cut: .95, floor: '#B7BFB8', top: '#F6E9E3', kind: 3 },
      { a: 42, b: 47, w: 1.2, h: 3.1, y: 0, y2: -1.28, up: '#E8DBBD', low: '#80502F', cut: 1, floor: '#9A6539', top: '#D9C8A3', kind: 2 },
      { a: 47, b: 62, w: 1.2, h: 3.1, y: -1.28, up: '#E8DBBD', low: '#80502F', cut: 1, floor: '#9A6539', top: '#D9C8A3', kind: 2 },
      { a: 62, b: 65, w: 1.2, h: 3.3, y: -1.28, y2: -2.08, up: '#E8DBBD', low: '#80502F', cut: 1, floor: '#9A6539', top: '#D9C8A3', kind: 2 },
      { a: 65, b: 72, w: 1.2, h: 3.3, y: -2.08, up: '#E8DBBD', low: '#80502F', cut: 1, floor: '#9A6539', top: '#D9C8A3', kind: 2 },
      { a: 72, b: 106, w: 1.75, h: 3.3, y: -2.08, up: '#EFF0E8', low: '#8FB59C', cut: 1.3, floor: '#C7C6B6', top: '#F7F6EF', kind: 1 }];
    const ground = (d) => { const s = HALLS.find((k) => d <= k.b) || HALLS[5]; return s.y2 === undefined ? s.y : s.y + (s.y2 - s.y) * (d - s.a) / (s.b - s.a); };
    let c = 2, ey = 1.55;
    const pt = (x, y, d) => { const s = F / Math.max(.12, c - d); return [W / 2 + x * s, H / 2 - (y - ey) * s]; };
    const quad = (col, ...p) => { g.fillStyle = col; g.beginPath(); p.forEach((q, i) => { const [x, y] = pt(...q); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fill(); };
    const seal = (col, ...p) => { quad(col, ...p); g.strokeStyle = col; g.lineWidth = .8; g.stroke(); };
    const flat = (col, x0, x1, y0, y1, d) => quad(col, [x0, y0, d], [x1, y0, d], [x1, y1, d], [x0, y1, d]);
    const side = (col, x, y0, y1, a, b) => { b = Math.min(b, c - .15); if (b > a) quad(col, [x, y0, a], [x, y0, b], [x, y1, b], [x, y1, a]); };
    const lie = (col, x0, x1, y, a, b) => { b = Math.min(b, c - .15); if (b > a) quad(col, [x0, y, a], [x1, y, a], [x1, y, b], [x0, y, b]); };
    const box = (x0, x1, y0, y1, a, b, col) => { if (a > c - .3) return; const s = x0 < 0 ? x1 : x0; if (ey > y1) lie(shade(col, 1.12), x0, x1, y1, a, b); side(shade(col, .82), s, y0, y1, a, b); if (b < c - .15) flat(col, x0, x1, y0, y1, b); };
    // a leaf of the plane tree
    const LF = [[0, 1.05], [.16, .62], [.3, .6], [.74, .8], [.66, .42], [.72, .3], [1.05, .06], [.66, -.06], [.56, -.3], [.5, -.56], [.16, -.46], [.05, -.6], [.04, -1.15], [-.04, -1.15], [-.05, -.6], [-.16, -.46], [-.5, -.56], [-.56, -.3], [-.66, -.06], [-1.05, .06], [-.72, .3], [-.66, .42], [-.74, .8], [-.3, .6], [-.16, .62]];
    const soft = (col, ...p) => { const q = p.map((a) => pt(...a)), n = q.length, mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; g.fillStyle = col; g.beginPath(); g.moveTo(...mid(q[n - 1], q[0])); q.forEach((a, i) => g.quadraticCurveTo(...a, ...mid(a, q[(i + 1) % n]))); g.fill(); };
    const rn = (n) => { const x = Math.sin(n * 91.7) * 43758.5; return x - Math.floor(x); };
    const words = [['难怪', '天空'], ['要叫', '天空']];
    const pane = () => {
      const [x0, y0] = pt(-1.1, 2.55, 0), [x1, y1] = pt(1.1, .55, 0), w = x1 - x0, h = y1 - y0, sky = g.createLinearGradient(0, y0, 0, y1); sky.addColorStop(0, '#5796CF'); sky.addColorStop(1, '#DDECF2');
      g.fillStyle = '#A6ADAF'; g.fillRect(x0 - w * .035, y0 - w * .035, w * 1.07, h + w * .07); g.fillStyle = sky; g.fillRect(x0, y0, w, h);
      if (w > 60) { g.fillStyle = '#FFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `900 ${w * .19}px "Noto Serif SC", "Songti SC", serif`; words.forEach((col, i) => col.forEach((t, k) => g.fillText(t, x0 + w * (.25 + i * .5), y0 + h * (.36 + k * .27)))); }
      if (w > 130) { g.save(); g.beginPath(); g.rect(x0, y0, w, h); g.clip(); g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = Math.max(.6, w * .0016); g.beginPath(); const s = w / 17; for (let x = -h; x < w + h; x += s) { g.moveTo(x0 + x, y0); g.lineTo(x0 + x + h, y1); g.moveTo(x0 + x, y0); g.lineTo(x0 + x - h, y1); } g.stroke(); g.strokeStyle = 'rgba(74,92,104,.28)'; g.beginPath(); for (let x = -h; x < w + h; x += s) { g.moveTo(x0 + x + 1.5, y0); g.lineTo(x0 + x + h + 1.5, y1); } g.stroke(); g.restore(); }
      const f = w * .03; g.strokeStyle = '#F5F2ED'; g.lineWidth = f; g.strokeRect(x0 - f / 2, y0 - f / 2, w + f, h + f); g.fillStyle = '#F5F2ED'; g.fillRect(x0 + w / 2 - f * .7, y0, f * 1.4, h);
      if (w > 200) { g.strokeStyle = '#9AA3A6'; g.lineWidth = 1; g.strokeRect(x0 + 3, y0 + 3, w / 2 - f * .7 - 6, h - 6); g.strokeRect(x0 + w / 2 + f * .7 + 3, y0 + 3, w / 2 - f * .7 - 6, h - 6); g.fillStyle = '#C5CACB'; g.fillRect(x0 + w / 2 - f * .22, y0 + h * .46, f * .44, h * .1); }
      flat('#F5F2ED', -1.25, 1.25, .43, .5, .06); lie('#FFFFFF', -1.25, 1.25, .5, 0, .06);
    };
    const door = (x, a, y, col, dark, glass) => { const m = x < 0 ? .012 : -.012; side(dark, x + m, y, y + 2.2, a - .08, a + 1.03); side(col, x + m * 2, y, y + 2.1, a, a + .95); if (glass) { side(dark, x + m * 3, y + 1.35, y + 1.85, a + .32, a + .63); side('#C9DDE2', x + m * 4, y + 1.39, y + 1.81, a + .35, a + .6); } else { side(dark, x + m * 3, y + 1.15, y + 1.9, a + .14, a + .81); side(col, x + m * 4, y + 1.2, y + 1.85, a + .18, a + .77); side(dark, x + m * 3, y + .2, y + .95, a + .14, a + .81); side(col, x + m * 4, y + .25, y + .9, a + .18, a + .77); } side('#8D9496', x + m * 5, y + .98, y + 1.1, a + .8, a + .88); };
    const draw3 = (ms) => {
      wait3 = false; const end = document.documentElement.scrollHeight - innerHeight, p = Math.max(0, Math.min(1, scrollY / end)), t = ms / 1000; c = c0 + (104.5 - c0) * p ** 1.2; ey = ground(c - .6) + 1.55 + Math.sin(c * 3.9) * .012;
      g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); g.fillStyle = HALLS[0].up; g.fillRect(0, 0, W, H); pane();
      let was = HALLS[0];
      HALLS.forEach((s, n) => { if (s.a > c - .15) return;
        const top = s.y + s.h;
        if (n && s.kind !== was.kind) { // the wall round the opening you have just backed through
          const lo = s.y, [x0, y0] = pt(-s.w, top, s.a), [x1, y1] = pt(s.w, lo, s.a), [u0, v0] = pt(-Math.min(s.w, was.w) + .16, Math.min(top, lo + (was.kind === 3 ? 2.25 : 2.5)), s.a), [u1, v1] = pt(Math.min(s.w, was.w) - .16, lo, s.a);
          g.fillStyle = s.up; g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.rect(u0, v0, u1 - u0, v1 - v0); g.fill('evenodd'); const [, m] = pt(0, lo + s.cut, s.a); g.fillStyle = s.low; g.fillRect(x0, m, u0 - x0, y1 - m); g.fillRect(u1, m, x1 - u1, y1 - m);
          g.strokeStyle = s.kind === 2 ? '#5E3A20' : '#F5F2ED'; const fr = .09 * F / (c - s.a); g.lineWidth = fr; g.beginPath(); g.moveTo(u0, v1); g.lineTo(u0, v0); g.lineTo(u1, v0); g.lineTo(u1, v1); g.stroke();
          if (was.kind === 3) { const k = Math.max(0, Math.min(1, (c - s.a - 1.2) / 2.6)), ww = (u1 - u0) / 2 * k; if (k) for (const q of [-1, 1]) { const a = q < 0 ? u0 : u1 - ww, hh = v1 - v0; g.fillStyle = '#F0D5CC'; g.beginPath(); g.rect(a, v0, ww, hh); g.rect(a + ww * .2, v0 + hh * .1, ww * .6, hh * .5); g.fill('evenodd'); g.strokeStyle = '#B98783'; g.lineWidth = Math.max(.5, fr * .14); g.strokeRect(a, v0, ww, hh); g.strokeRect(a + ww * .2, v0 + hh * .1, ww * .6, hh * .5); if (k === 1) { g.fillStyle = '#7F8688'; g.fillRect(q < 0 ? a + ww * .84 : a + ww * .06, v0 + hh * .6, ww * .1, hh * .1); } } }
        }
        was = s; const step = s.y2 === undefined ? 1 : (s.b - s.a) / Math.round((s.y - s.y2) / .16);
        for (let d = s.a, i = 0; d < Math.min(s.b, c) - .01; d += step, i++) { const e = Math.min(d + step, c - .15); if (e <= d) break; const y = s.y2 === undefined ? s.y : s.y - i * .16, fl = s.y2 === undefined ? y : s.y2, k = 1 - .13 * Math.min(1, (c - d) / 46), ya = s.y2 === undefined ? y : s.y + (s.y2 - s.y) * (d - s.a) / (s.b - s.a), yb = s.y2 === undefined ? y : s.y + (s.y2 - s.y) * (e - s.a) / (s.b - s.a);
          seal(shade(s.top, k), [-s.w, top, d], [s.w, top, d], [s.w, top, e], [-s.w, top, e]);
          for (const q of [-1, 1]) { const x = q * s.w, dim = q < 0 ? 1 : .95; seal(shade(s.up, k * dim), [x, ya + s.cut, d], [x, yb + s.cut, e], [x, top, e], [x, top, d]); seal(shade(s.low, k * dim), [x, fl, d], [x, fl, e], [x, yb + s.cut, e], [x, ya + s.cut, d]); seal(s.kind === 2 ? '#5E3A20' : s.kind === 3 ? '#F6E9E3' : '#6E9A7E', [x * .998, ya + s.cut - .02, d], [x * .998, yb + s.cut - .02, e], [x * .998, yb + s.cut + .06, e], [x * .998, ya + s.cut + .06, d]); }
          seal(shade(s.floor, k), [-s.w, y, d], [s.w, y, d], [s.w, y, e], [-s.w, y, e]);
          if (s.y2 !== undefined) { flat('#7C4D2A', -s.w, s.w, y - .16, y, e); flat('#C08A55', -s.w, s.w, y - .03, y, e); }
          else if (s.kind === 2) { g.strokeStyle = 'rgba(70,38,16,.5)'; g.lineWidth = 1; for (let x = -s.w; x < s.w; x += .2) { g.beginPath(); g.moveTo(...pt(x, y, d)); g.lineTo(...pt(x, y, e)); g.stroke(); } const x = -s.w + .2 * Math.floor(rn(d) * 12); lie(shade(s.floor, .84), x, x + .2, y + .001, d, e); }
          else if (s.kind === 1) { g.fillStyle = '#A7A796'; const near = c - d < 16; if (near) for (let j = 0; j < 14; j++) { const [x, z] = pt((rn(d * 3 + j) * 2 - 1) * s.w, y, d + rn(d + j * 7) * (e - d)), r = .012 * F / (c - d); g.fillRect(x, z, r * 1.8, r * .8); } }
        }
        if (s.kind === 3) { for (let d = 3; d < 42; d += 4) if (d < c - .4) lie('#FFFDF6', -.32, .32, top - .01, d, d + 1.2); for (const q of [-1, 1]) side('#F3E3DB', q * (s.w - .06), .86, .93, .4, 41.8); for (let d = 38.4; d > 2; d -= 4.6) { door(-s.w, d, 0, '#F1D6CD', '#C07F7C', true); door(s.w, d - 2.1, 0, '#F1D6CD', '#C07F7C', true); } }
        if (s.kind === 2) { for (let d = Math.ceil(s.a / 2.4) * 2.4; d < s.b; d += 2.4) if (d < c - .4) { box(-s.w, s.w, top - .16, top, d, d + .16, '#A9845A'); } if (s.y2 === undefined && s.b - s.a > 8) for (let d = 59; d > 48; d -= 3.7) { door(-s.w, d, s.y, '#7B4A2A', '#4E2E18'); door(s.w, d - 1.4, s.y, '#7B4A2A', '#4E2E18'); } }
        if (s.kind === 1) { // fifteen metres of windows, filmed green and blue; leaves behind them; the desks and the grey benches
          for (let d = 104; d > 73; d -= 5.4) door(s.w, d - 1, s.y, '#E9E3CE', '#6E8F7B', true);
          for (let i = 0; i < 9; i++) { const a = 74 + i * 3.4, b = a + 2.6, x = -s.w + .01, y = s.y, film = i % 2 ? '#A9D3E6' : '#B4DDB2'; if (a > c - .3) continue; side('#F5F2ED', x, y + 1.32, y + 2.86, a - .08, b + .08); side(film, x + .01, y + 1.4, y + 2.78, a, b);
            for (let j = 0; j < 19; j++) { const sw = calm3 ? 0 : Math.sin(t * .9 + j * 1.7 + i) * .05, r = .11 + rn(i * 13 + j) * .13, z = a + r + rn(i * 7 + j * 3) * (b - a - 2 * r) + sw, h = y + 2.78 - r - rn(i * 5 + j * 11) ** 1.7 * (1.38 - 2 * r), tilt = rn(j + i) * 6.3; if (z + r > c - .25) continue; soft(i % 2 ? 'rgba(58,116,122,.42)' : 'rgba(56,118,62,.42)', ...LF.map(([u, w]) => [x + .015, h + (u * Math.sin(tilt) + w * Math.cos(tilt)) * r, z + (u * Math.cos(tilt) - w * Math.sin(tilt)) * r])); }
            side('#F5F2ED', x + .02, y + 1.4, y + 2.78, (a + b) / 2 - .03, (a + b) / 2 + .03);
            lie(i % 2 ? 'rgba(196,231,246,.75)' : 'rgba(207,240,196,.75)', -.72, 1.25, y + .003, a + .3, b + .3);
            for (let j = 0; j < 15; j++) { const sw = calm3 ? 0 : Math.sin(t * .9 + j * 1.7 + i) * .09, r = .14 + rn(i * 3 + j) * .12, z = a + .3 + r + rn(i * 17 + j) * (b - a - 2 * r), xx = -.55 + rn(i + j * 9) * 1.6 + sw, tilt = rn(j * 2 + i) * 6.3; if (z + r > c - .25) continue; soft('rgba(120,140,112,.38)', ...LF.map(([u, w]) => [xx + (u * Math.cos(tilt) - w * Math.sin(tilt)) * r * 1.3, y + .004, z + (u * Math.sin(tilt) + w * Math.cos(tilt)) * r])); } }
          for (let d = 74.4; d < 88; d += 2.7) { const y = s.y; for (const [q, v] of [[0, 0], [0, 1.46], [.44, 0], [.44, 1.46]]) box(-s.w + .06 + q, -s.w + .12 + q, y, y + .7, d + .02 + v, d + .08 + v, '#7A4B2B'); box(-s.w + .04, -s.w + .58, y + .56, y + .74, d, d + 1.6, '#95602F'); box(-s.w + .06, -s.w + .56, y + .74, y + .765, d + .05, d + 1.55, '#4F8A63'); if (c - d < 30) lie('rgba(214,240,226,.5)', -s.w + .14, -s.w + .4, y + .768, d + .2, d + .9); }
          for (const [q, d] of [[1, 78], [1, 88.5], [-1, 91], [1, 96.6]]) { const y = s.y, x0 = q > 0 ? s.w - .56 : -s.w + .08, x1 = x0 + .48; for (const z of [d + .1, d + 1.66]) box(x0 + .05, x1 - .05, y, y + .4, z, z + .05, '#7E878A'); for (let i = 0; i < 3; i++) { const a = d + i * .6; box(x0, x1, y + .4, y + .44, a, a + .54, '#B4BCBE'); const bx = q > 0 ? x1 - .05 : x0; box(bx, bx + .05, y + .46, y + .86, a, a + .54, '#A3ACAF'); } }
          for (let d = 75; d < 105; d += 5) if (d < c - .4) lie('#FFFFF4', -.12, .12, top - .06, d, d + 1.3);
        }
      });
      if (!calm3 && c > 76) ask3();
    };
    const ask3 = () => { if (!wait3) { wait3 = true; requestAnimationFrame(draw3); } };
    const fit3 = () => { W = innerWidth; H = innerHeight; const r = Math.min(2, devicePixelRatio || 1); cv.width = W * r; cv.height = H * r; F = Math.max(W * .62, H * .75); c0 = Math.max(2.45 * F / W, 2.28 * F / H); ask3(); };
    addEventListener('scroll', ask3, { passive: true }); addEventListener('resize', fit3); fit3(); document.fonts.load('900 40px "Noto Serif SC"', '难怪天空要叫').then(ask3);
  }

  // May 2025: the hook goes where you read; the fish come over, look at it and think better of it. At the bottom it catches something.
  if (body.classList.contains('i-pond')) {
    const deep = document.querySelector('.deep'), line = deep.querySelector('.ln5'), hk = deep.querySelector('.hk5'), bed5 = deep.querySelector('.bed5'), trk = deep.querySelector('.trk5'), kinds = [...document.getElementById('fish5').content.children], calm5 = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const r5 = (n) => { const x = Math.sin(n * 57.3) * 43758.5; return x - Math.floor(x); }; let fish = [], hy = 0, on5 = false, up5 = 0, t0 = 0, last5 = 0, high = 0, W5 = 0;
    const stock = () => { deep.querySelectorAll('.fish5').forEach((f) => f.remove()); fish = []; high = deep.offsetHeight; W5 = deep.offsetWidth; { // keep the angler in the picture: shrink towards the rod's tip, and on a phone turn round so that the line drops on the left
        const HH = deep.previousElementSibling.offsetHeight, s5 = Math.max(W5 / 1600, HH / 900), fore = document.querySelector('.fore5'), small5 = W5 < 800, edge = 800 - W5 / 2 / s5, k5 = small5 ? .6 : Math.min(1, (800 - edge) / 570), tip = small5 ? 800 + (30 - W5 / 2) / s5 : 800;
        fore.setAttribute('transform', `translate(${tip} 900) scale(${small5 ? -k5 : k5} ${k5}) translate(-800 -900)`); line.style.top = `${-430 * k5 * s5}px`; } const small = W5 < 800, cx = small ? 30 : W5 / 2, posts5 = [...deep.querySelectorAll('.epi, .post')], put = (y, sgn, i, who) => { const kind = who ? kinds.find((q) => q.dataset.k === who) : kinds[i % (kinds.length - 1)], w = kind.dataset.w * (.86 + r5(i + 4) * .28) * (small ? .6 : 1), el = document.createElement('div'); el.className = 'fish5'; el.style.width = w + 'px'; el.append(kind.cloneNode(true)); el.querySelectorAll('linearGradient,clipPath').forEach((d) => { const id = d.id, to = id + 'n' + i; d.id = to; el.querySelectorAll(`[fill="url(#${id})"]`).forEach((q) => q.setAttribute('fill', `url(#${to})`)); el.querySelectorAll(`[clip-path="url(#${id})"]`).forEach((q) => q.setAttribute('clip-path', `url(#${to})`)); }); deep.append(el);
        const span = small ? W5 - 80 : W5 / 2; fish.push({ el, w, sgn, y, cx, home: Math.min(span - w * .4, span * (.42 + r5(i + 8) * .5)), near: (small ? 40 : who ? (sgn > 0 ? 215 : 325) : 62) + w * .5, /* those at the bottom keep clear of the lorry */ k: 0, ph: r5(i) * 6.3 }); };
      let n = 0; const seen6 = {}; posts5.forEach((p, i) => { const top = p.getBoundingClientRect().top - deep.getBoundingClientRect().top + (parseFloat(getComputedStyle(p).paddingTop) || 0), h = p.offsetHeight, sgn = small ? 1 : (p.getBoundingClientRect().left > W5 / 2 ? -1 : 1); for (let y = top + 90; y < top + Math.max(120, h); y += 430 + r5(n) * 260) if (y - (seen6[sgn] ?? -999) > 330) { seen6[sgn] = y; put(y, sgn, n++); } });
      const b5 = bed5.offsetTop; [[.12, -1, 'paddle'], [.26, 1, 'doctor'], [.32, -1, 'gar'], [.66, 1, 'catfish'], [.76, -1, 'darter']].forEach(([f, s, who]) => put(b5 + bed5.offsetHeight * f, small ? 1 : s, n++, who)); wake(); };
    const swim = (ms) => { on5 = false; const box = deep.getBoundingClientRect(); if (box.bottom < -200 || box.top > innerHeight + 100) return; const dt = Math.min(.05, (ms - last5) / 1000 || .016); last5 = ms;
      const bite = bed5.offsetTop + trk.offsetTop - hk.offsetHeight * .82, seen5 = box.top + bed5.offsetTop + trk.offsetTop < innerHeight * .93; if (!seen5) { t0 = 0; up5 = 0; } else if (!t0 && Math.abs(hy - bite) < 6) t0 = ms;
      if (t0) { const q = Math.max(0, Math.min(1, (ms - t0 - 900) / 5200)); up5 = q * q * (3 - 2 * q) * innerHeight * .4; }
      const want = t0 ? bite - up5 : seen5 ? bite : Math.max(20, Math.min(bite, innerHeight * .5 - box.top)); hy = t0 ? want : hy + (want - hy) * (calm5 ? 1 : 1 - Math.exp(-dt * 6));
      const sway = calm5 ? 0 : Math.sin(ms / 1300) * 2; hk.style.transform = `translate(0,${hy}px) rotate(${t0 ? 0 : sway}deg)`; line.style.height = `${hy + 6 - line.offsetTop}px`; const tug = t0 && !calm5 ? (up5 > 0 ? Math.sin(ms / 900) * 2.6 : Math.sin(ms / 70) * 1.2) : 0; trk.style.transform = `translateY(${-up5}px) rotate(${tug}deg)`;
      fish.forEach((f) => { const dy = f.y - hy; if (f.turn !== undefined && (f.y + box.top < -300 || f.y + box.top > innerHeight + 300)) return; const go = Math.exp(-((dy / 210) ** 2)), old = f.k; f.k += (go - f.k) * (1 - Math.exp(-dt * 1.5)); const x = f.home + (f.near - f.home) * f.k, bobx = calm5 ? 0 : Math.sin(ms / 2600 + f.ph) * 26 * (1 - f.k), face = f.k - old > -.0008 && f.k > .06 ? 1 : Math.cos(ms / 2600 + f.ph) * f.sgn > 0 ? -f.sgn * f.sgn : 1, left = f.sgn > 0 ? face > 0 : face < 0; f.turn = (f.turn ?? (left ? -1 : 1)); f.turn += ((left ? -1 : 1) - f.turn) * (1 - Math.exp(-dt * 7)); f.el.style.transform = `translate(${f.cx + f.sgn * x + bobx - f.w / 2}px,${f.y - dy * .5 * f.k + Math.sin(ms / 1900 + f.ph) * 7 - f.w * .3}px) scaleX(${Math.abs(f.turn) < .12 ? .12 * Math.sign(f.turn || 1) : f.turn})`; });
      if (!calm5) wake(); };
    const wake = () => { if (!on5) { on5 = true; requestAnimationFrame(swim); } }; addEventListener('scroll', wake, { passive: true }); new ResizeObserver(() => { if (Math.abs(deep.offsetHeight - high) > 6 || deep.offsetWidth !== W5) stock(); }).observe(deep); stock();
  }

  // December 2024: a dryer somebody forgot to switch on. Scrolling (or the button) starts it and takes you inside; at the end the clothes come out folded.
  if (body.classList.contains('i-dryer')) {
    const cv = document.querySelector('.cv24'), g = cv.getContext('2d'), go = document.querySelector('.go24'), endd = document.querySelector('.end24'), folds = [...endd.querySelectorAll('.fd24')], calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const things = JSON.parse(document.getElementById('wash24').textContent).map(([z, t]) => ({ z, t: t.map(([d, f, s, w]) => [new Path2D(d), f, s, w]) })), n = things.length, TAU = Math.PI * 2;
    const plate = document.createElement('canvas'), pc = plate.getContext('2d'); plate.width = plate.height = 1600; { // the drum: rings of holes, three ribs that carry the clothes up
      pc.translate(800, 800); const steel = pc.createRadialGradient(0, 0, 40, 0, 0, 800); steel.addColorStop(0, '#B3BCBF'); steel.addColorStop(.55, '#98A4A8'); steel.addColorStop(.8, '#7A878C'); steel.addColorStop(1, '#4A565B'); pc.fillStyle = steel; pc.beginPath(); pc.arc(0, 0, 800, 0, TAU); pc.fill();
      for (let r = 70; r < 640; r += 47) { const m = Math.round(r * TAU / 52); for (let i = 0; i < m; i++) { const a = (i + (r % 2 ? .5 : 0)) / m * TAU, x = r * Math.cos(a), y = r * Math.sin(a); pc.fillStyle = 'rgba(255,255,255,.45)'; pc.beginPath(); pc.arc(x + 1.6, y + 1.8, 8.5, 0, TAU); pc.fill(); pc.fillStyle = '#2F393E'; pc.beginPath(); pc.arc(x, y, 8, 0, TAU); pc.fill(); } }
      pc.strokeStyle = 'rgba(30,38,42,.5)'; pc.lineWidth = 5; pc.beginPath(); pc.arc(0, 0, 650, 0, TAU); pc.stroke(); pc.strokeStyle = 'rgba(255,255,255,.35)'; pc.lineWidth = 3; pc.beginPath(); pc.arc(0, 0, 656, 0, TAU); pc.stroke();
      for (let i = 0; i < 3; i++) { pc.save(); pc.rotate(i * TAU / 3); const rib = pc.createLinearGradient(0, -64, 0, 64); rib.addColorStop(0, '#5E6B70'); rib.addColorStop(.4, '#D3DADC'); rib.addColorStop(.6, '#AEB8BB'); rib.addColorStop(1, '#4C585D'); pc.fillStyle = rib; pc.beginPath(); pc.moveTo(800, -74); pc.lineTo(560, -34); pc.quadraticCurveTo(536, 0, 560, 34); pc.lineTo(800, 74); pc.fill(); pc.restore(); } }
    let W, H, small, X0, Y0, R0, RB, run = 0, on = false, th = .4, tt = 0, last = 0, busy = false; const ease = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k;
    const disc = (x, y, r, f) => { g.fillStyle = f; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); };
    const face = (open) => { // the white front, in the size it has at the top of the page, round the middle of the door
      const top = -Y0 + H * .1, lo = -4 * W, wide = 8 * W; g.fillStyle = '#ECE9E1'; g.fillRect(lo, -4 * H, wide, 9 * H); const glow = g.createLinearGradient(0, -Y0, 0, H - Y0); glow.addColorStop(0, '#F6F4EE'); glow.addColorStop(1, '#DEDACF'); g.fillStyle = glow; g.fillRect(lo, top, wide, H * 1.4);
      g.fillStyle = '#DAD6CB'; g.fillRect(lo, -4 * H, wide, 4 * H + top); g.fillStyle = '#C3BEB1'; g.fillRect(lo, top, wide, 2); g.fillStyle = '#FFF'; g.fillRect(lo, top + 2, wide, 2);
      const kx = -R0 * .5, ky = top - H * .043, r = Math.min(24, H * .031); if (!small) { disc(kx, ky + 2, r, '#A7A395'); disc(kx, ky, r, '#F8F6F0'); g.save(); g.translate(kx, ky); g.rotate(-.7); g.fillStyle = '#B5423A'; g.fillRect(-2, -r + 3, 4, r * .6); g.restore(); }
      disc(R0 * .75, ky + 2, r, '#A7A395'); disc(R0 * .75, ky, r, run > .02 || on ? '#7FC98A' : '#F8F6F0'); g.fillStyle = '#26282B'; g.beginPath(); g.moveTo(R0 * .75 - r * .3, ky - r * .42); g.lineTo(R0 * .75 + r * .5, ky); g.lineTo(R0 * .75 - r * .3, ky + r * .42); g.fill();
      const sh = g.createRadialGradient(0, R0 * .06, R0, 0, R0 * .06, R0 * 1.42); sh.addColorStop(0, 'rgba(70,66,56,.5)'); sh.addColorStop(1, 'rgba(70,66,56,0)'); disc(0, R0 * .06, R0 * 1.42, sh); if (!open) { disc(0, 0, R0 * 1.2, '#FAF8F3'); } else disc(0, 0, R0 * 1.12, '#E3DFD4');
      const ring = g.createLinearGradient(-R0, -R0, R0, R0); ring.addColorStop(0, '#F4F7F7'); ring.addColorStop(.35, '#98A3A7'); ring.addColorStop(.6, '#DDE3E4'); ring.addColorStop(1, '#6F7B80'); disc(0, 0, R0 * 1.085, ring); disc(0, 0, R0 * 1.01, '#30393D'); };
    const draw = (ms) => { busy = false; const dt = Math.min(.05, (ms - last) / 1000 || .016); last = ms; const y = scrollY, k = Math.max(0, Math.min(1, (H - endd.getBoundingClientRect().top) / (H * 1.1))), a = ease(y / (H * 1.05)), z = a * (1 - ease(k / .62));
      if (y > H * .12) on = true; else if (!go.used) on = false; const want = on && k < .3 ? 1 : 0; run += (want - run) * (1 - Math.exp(-dt * (want ? 1.3 : 1.8))); if (Math.abs(run - want) < .002) run = want; const mv = calm ? 0 : run; th += mv * dt * 1.25; tt += mv * dt / 5.4;
      const past = y > H * 1.4, x1 = past ? W / 2 : X0, y1 = past ? H * (small ? .34 : .36) : Y0, r1 = past ? Math.min(R0, H * .25) : R0, R = r1 * Math.exp(Math.log(RB / r1) * z), cx = mix(x1, W / 2, z), cy = mix(y1, H / 2, z), open = past && k > 0;
      g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); if (z < .999) { g.save(); g.translate(cx, cy); g.scale(R / R0, R / R0); face(open); g.restore(); }
      g.save(); g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.clip(); g.translate(cx, cy); g.save(); g.rotate(th); g.drawImage(plate, -R, -R, 2 * R, 2 * R); g.restore();
      const lamp = g.createLinearGradient(0, -R, 0, R); lamp.addColorStop(0, `rgba(255,214,140,${.1 + .3 * run})`); lamp.addColorStop(.5, 'rgba(60,64,66,.05)'); lamp.addColorStop(1, 'rgba(16,22,26,.62)'); g.fillStyle = lamp; g.fillRect(-R, -R, 2 * R, 2 * R); if (run < 1) { g.fillStyle = `rgba(20,26,32,${.42 * (1 - run) * (1 - k)})`; g.fillRect(-R, -R, 2 * R, 2 * R); } g.restore();
      const gone = ease((k - .42) / .4), q = calm ? 0 : ease(run);
      if (gone < 1) { g.save(); if (!gone) { g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.clip(); }
        things.forEach((o, i) => { const f = i / (n - 1), rx = (f - .5) * 1.16 * (i % 2 ? .8 : 1), rest = [rx, .68 - (i % 3) * .13 - (1 - Math.abs(f - .5) * 2) * .06], u = (tt + i * .381966) % 1; let px, py, rot;
          if (u < .58) { const w = (78 + u / .58 * 148) * Math.PI / 180; px = .7 * Math.cos(w); py = .7 * Math.sin(w); rot = u / .58 * 2.6; } else { const v = (u - .58) / .42, A = 226 * Math.PI / 180, B = 78 * Math.PI / 180; px = mix(.7 * Math.cos(A), .7 * Math.cos(B), v); py = mix(.7 * Math.sin(A), .7 * Math.sin(B), v * v) - .16 * Math.sin(Math.PI * v); rot = 2.6 + v * 3.683; }
          px = mix(rest[0], px, q); py = mix(rest[1], py, q); rot = mix(Math.sin(i * 2.3) * .9, rot, q) + i * 1.7 * q; const go2 = ease(gone * 1.6 - i * .05), sc = o.z * R * .0037 * (1 - .4 * go2);
          g.save(); g.globalAlpha = 1 - ease((go2 - .6) / .4); g.translate(cx + px * R * (1 - go2), mix(cy + py * R, H * .74, go2)); g.rotate(rot * (1 - go2)); g.scale(sc, sc); o.t.forEach(([p, fl, st, w]) => { if (fl) { g.fillStyle = fl; g.fill(p); } else { g.strokeStyle = st; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.stroke(p); } }); g.restore(); }); g.restore(); }
      g.save(); g.translate(cx, cy); const rim = g.createRadialGradient(0, 0, R * .72, 0, 0, R); rim.addColorStop(0, 'rgba(14,20,24,0)'); rim.addColorStop(1, 'rgba(14,20,24,.5)'); if (!gone) disc(0, 0, R, rim);
      if (!past && z < .8) { g.globalAlpha = 1 - z / .8; g.fillStyle = 'rgba(255,255,255,.2)'; g.beginPath(); g.arc(0, 0, R * .93, 3.5, 4.5); g.arc(0, 0, R * .72, 4.4, 3.62, true); g.fill(); g.fillStyle = 'rgba(255,255,255,.12)'; g.beginPath(); g.arc(0, 0, R * .93, .5, 1.1); g.arc(0, 0, R * .84, 1.05, .55, true); g.fill(); }
      if (open && z < .5) { g.globalAlpha = ease(1 - z * 2.2); const dx = -R * 1.42; g.lineWidth = R * .1; g.strokeStyle = '#8E999D'; g.fillStyle = 'rgba(190,214,222,.35)'; g.beginPath(); g.ellipse(dx, 0, R * .3, R * 1.06, 0, 0, TAU); g.fill(); g.stroke(); g.lineWidth = R * .045; g.strokeStyle = '#EDF1F1'; g.beginPath(); g.ellipse(dx - R * .015, 0, R * .3, R * 1.06, 0, 0, TAU); g.stroke(); g.fillStyle = '#8E999D'; g.fillRect(-R * 1.17, -R * .5, R * .1, R * .14); g.fillRect(-R * 1.17, R * .36, R * .1, R * .14); }
      g.restore(); folds.forEach((f, i) => f.style.setProperty('--o', ease((k - .56 - i * .055) / .16))); go.hidden = y > H * .2; if (!calm && (run > 0 || want)) wake(); };
    const wake = () => { if (!busy) { busy = true; requestAnimationFrame(draw); } };
    const fit = () => { W = document.documentElement.clientWidth; H = innerHeight; small = W < 800; const r = Math.min(2, devicePixelRatio || 1); cv.width = W * r; cv.height = H * r; X0 = small ? W / 2 : W * .72; Y0 = small ? H * .68 : H * .56; R0 = small ? Math.min(W * .37, H * .24) : Math.min(W * .2, H * .33); RB = Math.hypot(W, H) * .54; go.style.left = `${X0 + R0 * .75}px`; go.style.top = `${H * .057}px`; wake(); };
    go.addEventListener('click', () => { go.used = true; on = !on; wake(); }); addEventListener('scroll', wake, { passive: true }); addEventListener('resize', fit); fit();
  }

  // September 2024: tap on the glass and everybody looks up; tap three times and they let the blind down.
  if (body.classList.contains('i-zoo')) {
    const seen = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle('is-off', !e.isIntersecting))); $$('.hb-case, .hb-win, .hb-end').forEach((x) => seen.observe(x));
    $$('.hb-case, .hb-win').forEach((box) => { let n = 0, off = 0, up = 0;
      const tap = (x, y) => { if (box.classList.contains('is-shut')) return; const r = box.getBoundingClientRect(), t = document.createElement('span'); t.className = 'hb-tap'; t.style.left = (x - r.left - box.clientLeft) + 'px'; t.style.top = (y - r.top - box.clientTop) + 'px'; box.append(t); setTimeout(() => t.remove(), 900);
        box.classList.remove('is-hey'); void box.offsetWidth; box.classList.add('is-hey'); clearTimeout(off); off = setTimeout(() => { box.classList.remove('is-hey'); n = 0; }, 2600);
        if (++n >= 3 && box.matches('.hb-case')) { n = 0; box.classList.add('is-shut'); clearTimeout(up); up = setTimeout(() => box.classList.remove('is-shut', 'is-hey'), 3200); } };
      box.addEventListener('click', (e) => { const r = box.getBoundingClientRect(); e.detail ? tap(e.clientX, e.clientY) : tap(r.left + r.width / 2, r.top + r.height / 2); });
      if (box.matches('.hb-case')) box.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); box.click(); } }); });
  }

  // July 2024: the pool. She goes from side to side between the kickboards, under water, and only comes up for air when you stop. The dog just swims.
  if (body.classList.contains('i-pool')) {
    const cw = document.querySelector('.p-water'), cs = document.querySelector('.p-swim'), g = cs.getContext('2d'), h1 = document.querySelector('.hero h1'), end = document.querySelector('.p-end'), posts = $$('.post'), TAU = Math.PI * 2;
    const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t;
    const gl = cw.getContext('webgl', { antialias: false, alpha: false }); let U = null, tex = null; const NL = 24, NR = 10;
    if (gl) {
      const vs = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}', fs = `precision highp float;
uniform vec2 R;uniform float S,T,D,M,Z;uniform vec4 B;uniform vec3 O[${NR}];uniform float Y[${NL}];uniform sampler2D X;
float h(vec2 p){p=fract(p*vec2(.1031,.1137));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
vec2 wave(vec2 p){vec2 g=vec2(0.);vec2 d=vec2(.8,.6);float k=.012,a=1.;for(int i=0;i<5;i++){g+=d*cos(dot(p,d)*k+T*(.7+float(i)*.23))*a;d=mat2(.36,.933,-.933,.36)*d;k*=1.62;a*=.72;}
for(int i=0;i<${NR};i++){vec2 q=p-O[i].xy;float l=length(q)+.01,e=O[i].z,x=(l-e*150.)/20.;g+=q/l*sin(x*2.)*exp(-x*x*.5)*2.6*exp(-e*1.5)*step(0.,e);}return g;}
float net(vec2 p){float t=T*.45;p*=.0125;float v=0.;for(int i=0;i<3;i++){p=mat2(.8,.6,-.6,.8)*p*1.18;p+=.85*sin(p.yx*1.35+vec2(t,-t*1.2)+float(i)*1.7);v+=pow(1.-abs(sin(p.x*.9+sin(p.y*1.1+t))),5.);}return v;}
void main(){vec2 p=vec2(gl_FragCoord.x,R.y*Z-gl_FragCoord.y)/Z+vec2(0.,S);vec2 w=wave(p);vec2 q=p+w*4.6;
vec2 c=floor(q/46.),f=abs(fract(q/46.)-.5);float gr=smoothstep(.455,.485,max(f.x,f.y));vec3 col=mix(vec3(.47,.81,.87),vec3(.55,.87,.90),h(c));
float ln=0.;for(int i=0;i<${NL};i++){float d=abs(q.y-Y[i]);float a=step(d,23.)*step(M,q.x)*step(q.x,R.x-M);float b=step(d,69.)*(step(M,q.x)*step(q.x,M+46.)+step(R.x-M-46.,q.x)*step(q.x,R.x-M));ln=max(ln,max(a,b));}
col=mix(col,vec3(.13,.37,.62)+h(c+7.)*.05,ln*.82);
vec2 u=(q-B.xy)/B.zw;if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){vec2 c2=floor(q/23.),f2=abs(fract(q/23.)-.5);float a=texture2D(X,u).a;col=mix(col,vec3(.08,.27,.52)+h(c2)*.09,a);gr=mix(gr,smoothstep(.43,.48,max(f2.x,f2.y)),a);}
col=mix(col,col*.72+vec3(.18),gr*.55);
float dp=D*smoothstep(0.,1.,sin(3.14159*clamp((p.y-R.y)/max(1.,B.y+D*0.+Y[${NL - 1}]-R.y),0.,1.)));col=mix(col,vec3(.05,.33,.50),dp*.5);
float n=net(q+w*3.);col+=vec3(.30,.34,.30)*n*(.62-dp*.3);col+=vec3(1.)*pow(max(0.,dot(normalize(vec3(w*.16,1.)),normalize(vec3(.42,.5,1.)))),60.)*.22;
gl_FragColor=vec4(col,1.);}`;
      const mk = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o)); return o; }, pr = gl.createProgram();
      gl.attachShader(pr, mk(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, mk(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr);
      if (gl.getProgramParameter(pr, gl.LINK_STATUS)) { gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const a = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0); U = {}; 'RSTDMZBOYX'.split('').forEach((k) => { U[k] = gl.getUniformLocation(pr, k); }); tex = gl.createTexture(); }
    }
    if (!U) body.classList.add('no-gl');
    const bits = {}; [['p-body', 'body'], ['p-head', 'head'], ['p-hair', 'hair']].forEach(([c, n]) => { const im = new Image(); im.onload = () => { const k = document.createElement('canvas'); k.width = 480; k.height = 240; k.getContext('2d').drawImage(im, 0, 0, 480, 240); bits[n] = k; if (still) requestAnimationFrame(run); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="-120 -60 240 120">${document.querySelector('.' + c).innerHTML}</svg>`); });
    const rope = document.createElement('canvas'); rope.width = 512; rope.height = 32; { const q = rope.getContext('2d'); for (let i = 0; i < 32; i++) { const c = (i >> 2) % 2 ? ['#E8593A', '#B93C22', '#F98C6E'] : ['#F7F3E8', '#C9C4B4', '#FFFFFF'], x = i * 16; q.fillStyle = c[1]; q.beginPath(); q.roundRect(x + 1, 5, 14, 22, 4); q.fill(); q.fillStyle = c[0]; q.beginPath(); q.roundRect(x + 1, 5, 14, 17, 4); q.fill(); q.fillStyle = c[2]; q.fillRect(x + 4, 8, 8, 3); } }
    let W, H, DP, small, lanes = [], nodes = [], sum = 0, m = 60, total = 1, learnt = 1e9, S = null, last = 0, box = [0, 0, 1, 1];
    const fit = () => {
      W = document.documentElement.clientWidth; H = innerHeight; small = W < 800; DP = Math.min(1.5, devicePixelRatio || 1); cs.width = W * DP; cs.height = H * DP; cw.width = W; cw.height = H; m = small ? 14 : Math.max(40, W * .045); const y0 = scrollY, off = (e) => { let y = 0; while (e) { y += e.offsetTop; e = e.offsetParent; } return y; };
      const at = posts.map((p) => { const y = off(p); return [y, y + p.offsetHeight]; }), e0 = off(end); lanes = []; const ep = document.querySelector('.epi'), epb = off(ep) + ep.offsetHeight;
      lanes.push((epb + at[0][0]) / 2 + 20); at.forEach((a, i) => lanes.push((a[1] + (at[i + 1] ? at[i + 1][0] : e0)) / 2)); learnt = lanes[posts.findIndex((p) => p.id === 't0717-0551') + 1] - 20; total = e0;
      nodes = []; sum = 0; const xl = small ? 46 : m + 70, xr = W - xl; let px = null, py = null; const add = (x, y, t) => { if (px !== null) sum += Math.hypot(x - px, y - py); nodes.push({ x, y, t, s: sum }); px = x; py = y; };
      add(-60, off(h1) + h1.offsetHeight - 20, -H); add(W * (small ? .56 : .3), off(h1) + h1.offsetHeight + (small ? 90 : 50), H * .6); add(xl, lanes[0] - 90, lanes[0] - H * .3);
      lanes.forEach((y, i) => { const a = i % 2 ? xr : xl, b = i % 2 ? xl : xr, up = i ? (y - lanes[i - 1]) * .3 : H * .22, dn = lanes[i + 1] ? (lanes[i + 1] - y) * .3 : 140; add(a, y, y - up); add(b, y, y + dn); });
      const r = Math.max(W / 1600, end.offsetHeight / 900); add(W / 2 - (matchMedia('(max-aspect-ratio: 11/10)').matches ? 0 : 200) * r, e0 + end.offsetHeight - 700 * r, e0 + H * .42);
      const b = h1.getBoundingClientRect(), top0 = b.top + y0; box = [0, top0, W, b.height];
      if (U) { const k = document.createElement('canvas'); k.width = 1024; k.height = Math.max(16, Math.round(1024 * b.height / W)); const q = k.getContext('2d'), fz = parseFloat(getComputedStyle(h1).fontSize) * 1024 / W; q.font = `900 ${fz}px "Noto Sans SC", sans-serif`; q.textAlign = 'center'; q.textBaseline = 'middle'; if ('letterSpacing' in q) q.letterSpacing = fz * .03 + 'px'; q.fillText(h1.textContent, 512, k.height * .53);
        gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, k); for (const [a, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, a, v); gl.viewport(0, 0, W, H); }
    };
    const goal = (y) => { let i = 1; while (i < nodes.length - 1 && nodes[i].t < y) i++; const a = nodes[i - 1], b = nodes[i]; return mix(a.s, b.s, cl((y - a.t) / Math.max(1, b.t - a.t))); };
    const spot = (s) => { s = cl(s, 0, sum); let i = 1; while (i < nodes.length - 1 && nodes[i].s < s) i++; const a = nodes[i - 1], b = nodes[i], k = cl((s - a.s) / Math.max(1, b.s - a.s)); return [mix(a.x, b.x, k), mix(a.y, b.y, k)]; };
    const soft = (s) => { let x = 0, y = 0; for (const d of [-50, -25, 0, 25, 50]) { const p = spot(s + d); x += p[0] / 5; y += p[1] / 5; } return [x, y]; };
    const rings = [], bubbles = [], drops = []; const ring = (x, y) => { rings.unshift({ x, y, a: 0 }); rings.length = Math.min(rings.length, NR); };
    const me = { x: 0, y: 0, a: 0, d: 1, ph: 0, v: 0, rest: 0, up: 0 }, dog = { x: 0, y: 0, a: 0, ph: 0, ring: 0 };
    const turnTo = (o, a, k) => { let d = (a - o.a + Math.PI * 3) % TAU - Math.PI; o.a += d * k; };
    const limb = (pts, w, c) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](p[0], p[1])); g.stroke(); };
    const tint = (r, G, b, d) => `rgb(${mix(r, 60, d) | 0},${mix(G, 150, d) | 0},${mix(b, 172, d) | 0})`;
    const drawMe = (z, crawl) => { const d = me.d * .42, sk = tint(235, 195, 162, d), gr = tint(169, 191, 148, d), dk = tint(59, 68, 82, d), ph = me.ph;
      g.save(); g.translate(me.x + 16 + me.d * 16, me.y - scrollY + 22 + me.d * 26); g.rotate(me.a); g.scale(z, z); g.fillStyle = `rgba(8,66,92,${.3 - me.d * .1})`; g.beginPath(); g.ellipse(-8, 0, 70, 19, 0, 0, TAU); g.fill(); g.restore();
      g.save(); g.translate(me.x, me.y - scrollY); g.rotate(me.a + (crawl ? Math.sin(ph) * .07 : 0)); g.scale(z, z);
      const kick = Math.sin(ph * (crawl ? 1 : .5)), st = (Math.sin(ph * .5) + 1) / 2;
      if (crawl) { for (const s of [-1, 1]) { const q = Math.sin(ph + (s > 0 ? Math.PI : 0)); limb([[-40, s * 9], [-62 + q * 7, s * 22], [-78 + q * 13, s * 14]], 10, sk); limb([[16, s * 13], [32 + q * 6, s * 28], [50 + q * 15, s * (17 - q * 5)]], 9, sk); } }
      else { for (const s of [-1, 1]) { limb([[-40, s * 7], [-64, s * (10 + st * 15)], [-92 + st * 13, s * (6 + kick * 3 + st * 8)]], 10, sk); limb([[14, s * 13], [mix(46, 8, st), s * mix(10, 36, st)], [mix(80, -8, st), s * mix(5, 47, st)]], 9, sk); } }
      g.fillStyle = gr; g.beginPath(); g.moveTo(-46, -12); g.quadraticCurveTo(-10, -20, 18, -15); g.quadraticCurveTo(26, 0, 18, 15); g.quadraticCurveTo(-10, 20, -46, 12); g.fill(); g.fillStyle = dk; g.beginPath(); g.moveTo(-48, -12); g.lineTo(-22, -16); g.lineTo(-22, 16); g.lineTo(-48, 12); g.fill();
      if (bits.hair) { g.globalAlpha = 1 - me.d * .2; g.translate(22, 0); g.rotate(crawl ? Math.sin(ph) * -.12 : 0); g.drawImage(bits.hair, -120, -60, 240, 120); g.globalAlpha = 1; } g.restore(); };
    const drawDog = (z, sp) => { const ph = dog.ph; g.save(); g.translate(dog.x + 20, dog.y - scrollY + 30); g.rotate(dog.a); g.scale(z, z); g.fillStyle = 'rgba(8,66,92,.3)'; g.beginPath(); g.ellipse(4, 0, 88, 30, 0, 0, TAU); g.fill(); g.restore();
      g.save(); g.translate(dog.x, dog.y - scrollY); g.rotate(dog.a); g.scale(z, z); g.strokeStyle = `rgba(242,255,254,${.35 + cl(sp / 300) * .4})`; g.lineCap = 'round'; for (const s of [-1, 1]) for (const [o, w] of [[0, 4], [17, 2.4]]) { g.lineWidth = w; g.beginPath(); g.moveTo(74 - o, s * (24 + o * .5)); g.quadraticCurveTo(0, s * (42 + o + Math.sin(ph * .5) * 3), -120 - cl(sp / 400) * 60, s * (62 + o * 1.8)); g.stroke(); }
      for (const [x, s, o] of [[40, -1, 0], [40, 1, Math.PI], [-48, -1, Math.PI], [-48, 1, 0]]) { const q = Math.sin(ph + o); limb([[x, s * 18], [x + 6 + q * 15, s * (33 - Math.max(0, q) * 4)]], 13, q > 0 ? '#D79A4C' : '#9DB08B'); }
      const wag = Math.sin(ph * 1.2) * .5; limb([[-68, 0], [-88, wag * 14], [-108, wag * 34]], 14, '#E0A95C'); limb([[-70, -2], [-88, wag * 14 - 3], [-104, wag * 32 - 3]], 4, '#F3CE92');
      if (bits.body) { g.drawImage(bits.body, -120, -60, 240, 120); g.strokeStyle = 'rgba(214,246,247,.55)'; g.lineWidth = 3; g.beginPath(); g.ellipse(-12, 0, 68, 33, 0, 0, TAU); g.stroke(); } if (bits.head) { g.translate(34, 0); g.rotate(Math.sin(ph * .5) * .09); g.translate(-34, 0); g.drawImage(bits.head, -120, -60, 240, 120); } g.restore(); };
    addEventListener('pointerdown', (e) => ring(e.clientX, e.clientY + scrollY));
    const run = (ms) => {
      const dt = Math.min(.05, (ms - last) / 1000 || .016), t = ms / 1000; last = ms; if (document.hidden && !still) { requestAnimationFrame(run); return; }
      const want = goal(scrollY + H * .6); if (S === null || Math.abs(want - S) > H * 5 || still) { S = want; const p = soft(S), q = soft(S - 130); me.x = p[0]; me.y = p[1]; dog.x = q[0]; dog.y = q[1]; me.a = Math.atan2(p[1] - q[1], p[0] - q[0]); dog.a = me.a; }
      const was = S; S += (want - S) * (1 - Math.exp(-dt * 2.6)); const sp = Math.abs(S - was) / dt, moving = sp > 26, crawl = me.y > learnt, p = soft(S), z = small ? .62 : 1, dir = Math.sign(want - S) || 1;
      const ox = p[0] - me.x, oy = p[1] - me.y; me.x = p[0]; me.y = p[1]; if (Math.hypot(ox, oy) > .3) turnTo(me, Math.atan2(oy, ox), 1 - Math.exp(-dt * 7)); me.v = mix(me.v, sp, 1 - Math.exp(-dt * 5)); me.ph += dt * (crawl ? 7 + Math.min(9, me.v * .02) : moving ? 3 + Math.min(9, me.v * .02) : 1.6);
      const rest = moving ? 0 : me.rest + dt; if (!moving && me.rest < .35 && rest >= .35 && !crawl) { ring(me.x, me.y); me.up = 1; } me.rest = rest; me.d = mix(me.d, crawl || rest > .35 ? 0 : 1, 1 - Math.exp(-dt * 5));
      const lag = soft(S - dir * (small ? 112 : 196)), bobx = Math.sin(t * .7) * 5, boby = Math.cos(t * .9) * 5, side = small ? 34 : 54, tx = lag[0] + Math.cos(me.a + 1.57) * side + bobx, ty = lag[1] + Math.sin(me.a + 1.57) * side * .8 + boby, dx = tx - dog.x, dy = ty - dog.y, k = 1 - Math.exp(-dt * 4); dog.x += dx * k; dog.y += dy * k; if (sp > 40) turnTo(dog, Math.atan2(dy, dx), k * .8); else turnTo(dog, Math.atan2(me.y - dog.y, me.x - dog.x), k * .3); dog.ph += dt * (6 + Math.min(8, sp * .014));
      if (!still && (dog.ring += dt * (moving ? 2.2 : .5)) > 1) { dog.ring = 0; ring(dog.x + Math.cos(dog.a) * 40 * z, dog.y + Math.sin(dog.a) * 40 * z); }
      if (!still && !crawl && me.d > .5 && moving && Math.random() < dt * 16) bubbles.push({ x: me.x + Math.cos(me.a) * 40 * z, y: me.y + Math.sin(me.a) * 40 * z, r: (1.5 + Math.random() * 5) * z, a: 0, vx: (Math.random() - .5) * 26, vy: (Math.random() - .5) * 26 });
      if (!still && crawl) for (let i = 0; i < 2; i++) if (Math.random() < dt * (moving ? 34 : 12)) { const a = me.a + (Math.random() - .5) * 2.6, f = Math.random() < .5 ? 46 : -72; drops.push({ x: me.x + Math.cos(me.a) * f * z, y: me.y + Math.sin(me.a) * f * z, vx: Math.cos(a) * (40 + Math.random() * 130), vy: Math.sin(a) * (40 + Math.random() * 130), r: 1.5 + Math.random() * 3.6, a: 0 }); if (Math.random() < .12) ring(me.x, me.y); }
      rings.forEach((r) => { r.a += dt; }); while (rings.length && rings[rings.length - 1].a > 3) rings.pop();
      const out = end.getBoundingClientRect().top < H * .3; end.classList.toggle('is-out', out && sum - S < 60);
      if (U) { gl.uniform2f(U.R, W, H); gl.uniform1f(U.S, scrollY); gl.uniform1f(U.T, still ? 3 : t % 1000); gl.uniform1f(U.D, 1); gl.uniform1f(U.M, small ? 14 : m); gl.uniform1f(U.Z, 1); gl.uniform4f(U.B, ...box); const o = new Float32Array(NR * 3).fill(-9); rings.forEach((r, i) => { o[i * 3] = r.x; o[i * 3 + 1] = r.y; o[i * 3 + 2] = r.a; }); gl.uniform3fv(U.O, o); const y = new Float32Array(NL).fill(-9999); lanes.forEach((v, i) => { y[i] = v; }); y[NL - 1] = total; gl.uniform1fv(U.Y, y); gl.drawArrays(gl.TRIANGLES, 0, 3); }
      g.setTransform(DP, 0, 0, DP, 0, 0); g.clearRect(0, 0, W, H);
      const half = small ? 66 : 98, under = !crawl && me.d > .5; const gone = end.classList.contains('is-out'); if (!gone && under) drawMe(z, crawl);
      for (const b of bubbles) { b.a += dt; b.x += b.vx * dt; b.y += b.vy * dt; const s = b.r * (1 + b.a); g.strokeStyle = `rgba(255,255,255,${.85 * (1 - b.a / 1.5)})`; g.lineWidth = 1.4; g.beginPath(); g.arc(b.x, b.y - scrollY, s, 0, TAU); g.stroke(); } while (bubbles.length && bubbles[0].a > 1.45) bubbles.shift();
      lanes.forEach((y, n) => { for (const s of [-1, 1]) { const Y = y + s * half - scrollY; if (Y < -40 || Y > H + 40) continue; g.fillStyle = 'rgba(8,66,92,.16)'; g.fillRect(0, Y + 24, W, 8); for (let x = -((n * 60) % 128); x < W; x += 32) { const i = ((x / 32 | 0) + 64) % 16; g.drawImage(rope, i * 32, 0, 32, 32, x, Y - 10 + Math.sin(x * .008 + t * 1.1 + n) * 5, 32.6, 20); } } });
      if (!gone) { drawDog(z, sp); if (!under) drawMe(z, crawl); }
      if (me.up > 0) { me.up -= dt * .7; g.strokeStyle = `rgba(255,255,255,${cl(me.up) * .8})`; g.lineWidth = 3; g.beginPath(); g.arc(me.x + Math.cos(me.a) * 28 * z, me.y + Math.sin(me.a) * 28 * z - scrollY, (1 - me.up) * 50 + 22, 0, TAU); g.stroke(); }
      for (const d of drops) { d.a += dt; d.x += d.vx * dt; d.y += d.vy * dt; g.fillStyle = `rgba(250,255,255,${.95 * (1 - d.a / .6)})`; g.beginPath(); g.arc(d.x, d.y - scrollY, Math.max(.1, d.r * (1 - d.a)), 0, TAU); g.fill(); } while (drops.length && drops[0].a > .58) drops.shift();
      if (!still) requestAnimationFrame(run);
    };
    fit(); addEventListener('resize', () => { fit(); S = null; if (still) requestAnimationFrame(run); }); new ResizeObserver(() => fit()).observe(document.querySelector('.posts')); document.fonts.load('900 100px "Noto Sans SC"', '学狗刨').then(fit); if (still) addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); requestAnimationFrame(run);
  }

  // August 2024: the top row. The ground is a long way off, and now and then it gets further. Afternoon goes to night while you read.
  if (body.classList.contains('i-top')) {
    const cv = document.querySelector('.cv-k'), g = cv.getContext('2d'), epi = document.querySelector('.epi'), end = document.querySelector('.k-end'), slips = $$('.k-slip'), grips = document.querySelector('.k-lap'), cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t;
    const bits = {}, bake = (name, el, box, w, h, then) => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = w; c.height = h; c.getContext('2d').drawImage(im, 0, 0, w, h); bits[name] = c; if (then) then(); if (still) requestAnimationFrame(run); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${box}">${el.innerHTML}</svg>`); };
    bake('day', document.querySelector('.k-park-d'), '-200 -200 2000 1200', 2000, 1200); bake('night', document.querySelector('.k-park-n'), '-200 -200 2000 1200', 2000, 1200); bake('slip', document.querySelector('.k-one'), '-60 -70 120 150', 120, 150);
    const raw = []; let dark = -1; $$('.k-tile').forEach((el, i) => bake('t' + i, el, '0 0 1200 400', 1200, 400, () => { raw[i] = bits['t' + i]; dark = -1; }));
    const rows = []; const tint = (lv) => { dark = lv; raw.forEach((c, i) => { rows[i] = [1, .42, .16].map((s) => { const k = document.createElement('canvas'), q = k.getContext('2d'); k.width = 1200 * s; k.height = 400 * s; q.imageSmoothingQuality = 'high'; q.drawImage(c, 0, 0, k.width, k.height); if (lv) { q.globalCompositeOperation = 'source-atop'; q.fillStyle = `rgba(14,10,36,${lv / 8 * .66})`; q.fillRect(0, 0, k.width, k.height); } return k; }); }); };
    let W, H, small, last = 0, look = 0, aim = 0, hold = 0, passed = false, fall = null; const rnd = (() => { let s = 9; return () => (s = s * 16807 % 2147483647) / 2147483647; })(), lights = Array.from({ length: 190 }, () => { const y = 520 + rnd() ** 1.3 * 400; return [900 - (y - 500) * .62 + rnd() * (560 + (y - 500) * .62), y, rnd() * 6.3, .6 + rnd() * 1.6]; });
    const fit = () => { W = document.documentElement.clientWidth; H = innerHeight; small = W < 800; const r = Math.min(1.5, devicePixelRatio || 1); cv.width = W * r; cv.height = H * r; g.setTransform(r, 0, 0, r, 0, 0); };
    const gulp = () => { aim = 1; hold = 1.5; if (!fall && scrollY < H * .5) { const s = slips.find((x) => !x.classList.contains('is-gone')); if (s) { const b = s.getBoundingClientRect(); s.classList.add('is-gone'); fall = { x: b.left + b.width / 2, y: b.top + b.height / 2, t: 0, w: b.width }; } } };
    cv.addEventListener('click', gulp);
    const run = (ms) => {
      const dt = Math.min(.05, (ms - last) / 1000 || .016), t = ms / 1000; last = ms; if (document.hidden && !still) { requestAnimationFrame(run); return; } if (end.getBoundingClientRect().top < -20) { if (!still) requestAnimationFrame(run); return; }
      grips.style.transform = `translateY(${Math.min(H, scrollY * .8)}px)`; const er = epi.getBoundingClientRect(), mid = er.top + er.height / 2; if (!still && !passed && mid < H * .56) { passed = true; aim = 1; hold = 1.9; } if (mid > H * .95) passed = false; if (aim && (hold -= dt) < 0) aim = 0; look += (aim - look) * (1 - Math.exp(-dt * (aim ? 2.6 : 1.5)));
      const total = end.offsetTop - H, n = cl((scrollY / Math.max(1, total) - .3) / .34), lv = Math.round(n * 8); if (lv !== dark && raw.length === 4 && raw.every(Boolean)) tint(lv);
      const L = still ? 0 : look, sway = still ? 0 : Math.sin(t * .55) * .007 + L * Math.sin(t * 2.1) * .016; g.save(); g.translate(W / 2, H / 2); g.rotate(sway); g.scale(1.035, 1.035); g.translate(-W / 2 + (still ? 0 : Math.sin(t * .4) * 4), -H / 2);
      const sc0 = Math.max(W / 1500, H * .56 / 670) * 1.08, sc = sc0 * (1 - L * .2), hy = H * .33 - L * H * .3, fx = small ? 1180 : 800, X = W * (small ? .56 : .5) - fx * sc, Y = hy - 330 * sc;
      g.fillStyle = n < 1 ? '#5FA3DC' : '#0B0E24'; g.fillRect(-60, -60, W + 120, H + 120); if (bits.day && n < 1) g.drawImage(bits.day, X - 200 * sc, Y - 200 * sc, 2000 * sc, 1200 * sc); if (bits.night && n > 0) { g.globalAlpha = n; g.drawImage(bits.night, X - 200 * sc, Y - 200 * sc, 2000 * sc, 1200 * sc); g.globalAlpha = 1; }
      if (n > .3) { const k = (n - .3) / .7; g.globalCompositeOperation = 'lighter'; const cols = ['255,190,110', '150,235,140', '255,240,210', '255,120,90', '130,190,255', '255,240,210', '150,235,140']; for (let i = 0; i < 7; i++) { const bx = X + (1080 + i * 52) * sc, by = Y + 400 * sc, a = -Math.PI / 2 + (i - 3) * .2 + Math.sin(t * .8 + i * 1.3) * .34, len = 620 * sc, w = .055, gr = g.createRadialGradient(bx, by, 0, bx, by, len); gr.addColorStop(0, `rgba(${cols[i]},${.5 * k})`); gr.addColorStop(1, `rgba(${cols[i]},0)`); g.fillStyle = gr; g.beginPath(); g.moveTo(bx, by); g.lineTo(bx + Math.cos(a - w) * len, by + Math.sin(a - w) * len); g.lineTo(bx + Math.cos(a + w) * len, by + Math.sin(a + w) * len); g.fill(); }
        for (const [x, y, p, s] of lights) { const a = k * (.35 + .65 * Math.abs(Math.sin(t * 1.3 + p))); g.fillStyle = `rgba(255,248,224,${a})`; const q = s * sc * 2.2; g.fillRect(X + (x + Math.sin(t * 1.9 + p) * 3) * sc, Y + y * sc, q, q); } g.globalCompositeOperation = 'source-over'; }
      if (rows.length === 4) { const ph = .384 + L * .3, c = Math.cos(ph), s = Math.sin(ph), f = H * .85 * (1 + L * .3), U = small ? .44 : .52, ink = `rgb(${mix(96, 30, n)},${mix(92, 24, n)},${mix(96, 52, n)})`; { const dy = -(1.25 + .62 * 16), dz = .55 + .85 * 16; g.fillStyle = ink; g.fillRect(-60, H * .5 - f * (dy * c + dz * s) / (dz * c - dy * s), W + 120, H * 2); } for (let k = 30; k >= (L > .05 ? -.5 : 0); k--) { const dy = -(1.25 + .62 * k), dz = .55 + .85 * k, dep = dz * c - dy * s, up = dy * c + dz * s, px = f / dep, y = H * .5 - f * up / dep, seat = U * px, tw = seat * 6, th = tw / 3; if (y - th * .6 > H + 60) break; const v = [0, 2, 1, 0, 3, 0, 1, 2, 0, 3, 1][(k * 7 + 4) % 11 | 0], img = seat > 90 ? 0 : seat > 34 ? 1 : 2, near = k < 3 ? 0 : v; for (let x = W / 2 - tw * (.5 + (k * .37) % 1); x > -80 - tw; x -= tw) { if (x < W + 80) g.drawImage(rows[near][img], x, y - th * .425, tw + .6, th); } for (let x = W / 2 - tw * (.5 + (k * .37) % 1) + tw; x < W + 80; x += tw) g.drawImage(rows[(near + (x > W * .7 ? 1 : 0)) % 4 * (k < 3 ? 0 : 1)][img], x, y - th * .425, tw + .6, th); } }
      g.restore();
      if (fall && bits.slip) { fall.t += dt; const k = cl(fall.t / 2.4), z = 1 / (1 + k * k * 34), tx = small ? W * .5 : W * .56, ty = H * .3; const x = mix(fall.x, tx, k * k * .6 + k * .4), y = mix(fall.y, ty, k) - Math.sin(k * Math.PI) * H * .1; g.save(); g.translate(x, y); g.rotate(fall.t * 5.2); g.scale(z, z); g.drawImage(bits.slip, -fall.w / 2, -fall.w * .62, fall.w, fall.w * 1.25); g.restore(); if (k >= 1) fall = null; }
      if (!still) requestAnimationFrame(run);
    };
    fit(); addEventListener('resize', () => { fit(); if (still) requestAnimationFrame(run); }); if (still) addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); requestAnimationFrame(run);
  }

  // April 2024: a Moebius strip of road. One lap puts the bus on the other face, two bring it home; it is the last one, and she slept through both.
  if (body.classList.contains('i-belt')) {
    const cv = document.querySelector('.cv-a'), gl = cv.getContext('webgl', { antialias: true, alpha: false }), hero = document.querySelector('.hero'), end = document.querySelector('.a-end'), posts = $$('.post'), PI = Math.PI, LAP = PI * 4, RR = 46, HOME = PI * 3.5, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, ss = (a, b, v) => { v = cl((v - a) / (b - a)); return v * v * (3 - 2 * v); };
    if (gl) {
      const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = (a) => { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, mix3 = (a, b, t) => a.map((v, i) => mix(v, b[i], t));
      const base = (th) => { const c = Math.cos(th), s = Math.sin(th), k = Math.cos(th / 2), m = Math.sin(th / 2), T = [-s, c, 0], b = [c * k, s * k, m]; return { c: [c * RR, s * RR, 0], T, b, n: cross(b, T) }; };
      const at = (th, x, h) => { const f = base(th); return add(add(f.c, f.b, x), f.n, h + .28); };
      const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255), prog = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); } gl.bindAttribLocation(p, 0, 'p'); gl.linkProgram(p); const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name; u[n] = gl.getUniformLocation(p, n); } return { p, u, a: (n) => gl.getAttribLocation(p, n) }; };
      const LIT = 'uniform vec3 eye,fog,bp,bt,bb;uniform float N,fd;vec3 lit(vec3 c,float e,vec3 w){vec3 d=w-bp;float f=dot(d,bt)-3.5,l=dot(d,bb);float I=step(0.,f)*exp(-l*l/(2.+f*f*.09))*exp(-f*.07)*N;c*=mix(vec3(1.),vec3(.36,.39,.62),N*(1.-e));c+=vec3(1.,.82,.5)*I*.42;float r=length(w-eye);return mix(c,fog,min(.74,1.-exp(-max(0.,r-22.)*fd)));}';
      const world = prog('attribute vec3 p;attribute vec3 c;attribute vec2 k;uniform mat4 M;varying vec3 vc,vw;varying vec2 vk;void main(){vc=c;vk=k;vw=p;gl_Position=M*vec4(p,1.);}', `precision mediump float;varying vec3 vc,vw;varying vec2 vk;uniform vec2 sn;${LIT}void main(){float d=abs(mod(vk.y-sn.x+18.8496,12.56637)-6.283185);float s=1.-smoothstep(sn.y*.72,sn.y,d);vec3 c=mix(vc,vec3(.93,.95,.97),s*max(0.,-vk.x));float e=max(0.,vk.x);c=mix(c,vec3(1.,.82,.45),e*N);gl_FragColor=vec4(lit(c,e,vw),1.);}`);
      const board = prog('attribute vec3 p;attribute vec2 k;uniform mat4 M;varying vec2 uv;varying vec3 vw;void main(){uv=k;vw=p;gl_Position=M*vec4(p,1.);}', `precision mediump float;varying vec2 uv;varying vec3 vw;uniform sampler2D A,B;uniform float cut,dim;${LIT}void main(){vec4 a=mix(texture2D(A,uv),texture2D(B,uv),N);if(a.a<cut)discard;vec3 c=lit(a.rgb/max(a.a,.01),dim,vw);gl_FragColor=vec4(c*a.a,a.a);}`);
      const sky = prog('attribute vec3 p;varying vec2 q;void main(){q=p.xy;gl_Position=vec4(p.xy,.9999,1.);}', `precision highp float;varying vec2 q;uniform vec3 rx,uy,fz,zen,hor;uniform float N;float h(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float v(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 e=vec2(0.,1.);return mix(mix(mix(h(i),h(i+e.yxx),f.x),mix(h(i+e.xyx),h(i+e.yyx),f.x),f.y),mix(mix(h(i+e.xxy),h(i+e.yxy),f.x),mix(h(i+e.xyy),h(i+e.yyy),f.x),f.y),f.z);}void main(){vec3 d=normalize(fz+rx*q.x+uy*q.y);float a=abs(d.z);vec3 c=mix(hor,zen,smoothstep(0.,.75,a));vec3 p=d*vec3(3.,3.,9.);float n=v(p)*.6+v(p*2.3+4.)*.4;c=mix(c,mix(vec3(1.,.97,.9),hor*1.3,N),smoothstep(.56,.66,n)*.5*(1.-N*.6));vec3 s=d*70.;vec3 i=floor(s);float r=h(i+9.);c+=vec3(1.,.96,.86)*smoothstep(.34,.0,length(fract(s)-.5))*step(.985,r)*N;gl_FragColor=vec4(c,1.);}`);
      const flakes = prog('attribute vec3 p;uniform mat4 M;uniform float t,z;void main(){vec3 q=p;q.y=mod(p.y-t*2.4,26.)-13.;q.x+=sin(t*.9+p.z*3.)*.8;gl_Position=M*vec4(q,1.);gl_PointSize=z/max(1.,-q.z);}', 'precision mediump float;uniform float al;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(1.)*smoothstep(.5,.3,d)*al;}');
      const vbo = (d) => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW); return b; }, ptr = (l, n, s, o) => { if (l < 0) return; gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, n, gl.FLOAT, false, s * 4, o * 4); };
      const tri = vbo(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0])), fl = vbo(new Float32Array(Array.from({ length: 520 }, () => [(Math.random() - .5) * 34, Math.random() * 26, -2 - Math.random() * 34]).flat())), dyn = gl.createBuffer();
      const tex = {}; $$('.a-bit').forEach((el) => { const n = el.dataset.n, w = +el.dataset.w, h = +el.dataset.h, im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = n.startsWith('side') ? 1024 : 512; c.height = 512; c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); tex[n] = t; if (still) requestAnimationFrame(run); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w * 2}" height="${h * 2}" viewBox="0 0 ${w} ${h}">${el.innerHTML}</svg>`); });
      // what stands beside which ticket: name, size
      const WHERE = { 't0402-1508': ['lab', 9], 't0408-1622': ['grill', 7.5], 't0412-1306': ['trip', 7.5], 't0416-0423': ['rock', 10], 't0423-1247': ['diner', 10], 't0425-0422': ['bags', 6.4], 't0427-0231': ['cake', 8], 't0427-1116': ['tank', 9], 't0430-0703': ['omelet', 7], 't0430-1456': ['outlined', 12], 't0430-1919': ['noodles', 7.5] };
      let W, H, small, bits = [], count = 0, mesh = null, snow = [0, .5], a0 = 0, a1 = 1, cur = null, last = 0;
      const build = () => {
        let sd = 7; const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647, v = [], push = (p, c, e, th) => v.push(p[0], p[1], p[2], c[0], c[1], c[2], e, th), quad = (a, b, c, d, col, e, th) => { for (const q of [a, b, c, a, c, d]) push(q, col, e, th); }, sh = (c, k) => c.map((x) => Math.min(1, x * k));
        const G1 = hex('#8DB56A'), G2 = hex('#A3C27A'), PAVE = hex('#D9CFBA'), ROAD = hex('#565A64'), n = 420, bands = [[-13.5, -5.3, 0], [-5.3, -4.3, 1], [-4.3, 4.3, 2], [4.3, 5.3, 1], [5.3, 13.5, 0]];
        for (let i = 0; i < n; i++) { const a = LAP * i / n, b = LAP * (i + 1) / n; for (const [x, y, k] of bands) quad(at(a, x, 0), at(b, x, 0), at(b, y, 0), at(a, y, 0), k === 0 ? (i % 6 < 3 ? G1 : G2) : k === 1 ? PAVE : ROAD, k === 2 ? -.55 : -1, a); const f = base(a), g = base(b), e1 = add(f.c, f.b, 13.5), e2 = add(g.c, g.b, 13.5); quad(add(e1, f.n, .28), add(e2, g.n, .28), add(e2, g.n, -.28), add(e1, f.n, -.28), hex('#7A5A40'), 0, a); if (i % 3 === 0) quad(at(a, -.14, .03), at(b, -.14, .03), at(b, .14, .03), at(a, .14, .03), hex('#F6E3A6'), 0, a); for (const x of [-4, 4]) quad(at(a, x - .07, .03), at(b, x - .07, .03), at(b, x + .07, .03), at(a, x + .07, .03), hex('#E9E6DC'), 0, a); }
        const box = (th, x, w, h, l, col, h0 = 0, win) => { const d = l / 2 / RR, k = w / 2, q = (s, y, z) => at(th + s * d, x + y * k, h0 + z * h); quad(q(-1, -1, 1), q(1, -1, 1), q(1, 1, 1), q(-1, 1, 1), sh(col, 1.08), -1, th); quad(q(-1, -1, 0), q(-1, 1, 0), q(-1, 1, 1), q(-1, -1, 1), sh(col, .94), 0, th); quad(q(1, -1, 0), q(1, 1, 0), q(1, 1, 1), q(1, -1, 1), sh(col, .7), 0, th); for (const s of [-1, 1]) quad(q(-1, s, 0), q(1, s, 0), q(1, s, 1), q(-1, s, 1), sh(col, .8), 0, th);
          if (win) { const [cols, rows] = win, G = hex('#6F8794'); for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const lit = rnd() < .55 ? 1 : 0, u = -1 + (c + .28) * 2 / cols, u2 = -1 + (c + .72) * 2 / cols, z = (r + .3) / rows, z2 = (r + .74) / rows, o = 1 + .05 / d / RR; quad(q(-o, u, z), q(-o, u2, z), q(-o, u2, z2), q(-o, u, z2), G, lit, th); for (const s of [-1, 1]) { const m = 1 + .05 / k; quad(q(u, s * m, z), q(u2, s * m, z), q(u2, s * m, z2), q(u, s * m, z2), G, lit, th); } } } };
        const ball = (th, x, h, r, col) => { const A = 8, B = 5, L = unit([-.5, -.45, .75]), P = (i, j) => { const u = i / A * PI * 2, w = j / B * PI; return [Math.sin(w) * Math.cos(u), Math.sin(w) * Math.sin(u), Math.cos(w)]; }, Q = (d) => at(th + d[1] * r / RR, x + d[0] * r, h + d[2] * r); for (let j = 0; j < B; j++) for (let i = 0; i < A; i++) { const a = P(i, j), b = P(i + 1, j), c = P(i + 1, j + 1), d = P(i, j + 1), m = unit(add(add(a, b), add(c, d))); quad(Q(a), Q(b), Q(c), Q(d), sh(col, .8 + .3 * dot(m, L)), m[2] > .35 ? -1 : 0, th); } };
        const tree = (th, x, s) => { const c = hex(['#5E9A4A', '#79AD55', '#4B8748', '#9BBB5C', '#E3A9B4'][rnd() * 5 | 0]); box(th, x, .4 * s, 2.2 * s, .4 * s, hex('#6B4A34')); ball(th, x, 3.2 * s, 1.5 * s, c); ball(th + .6 * s / RR, x + .8 * s, 2.7 * s, 1 * s, sh(c, .93)); ball(th - .5 * s / RR, x - .7 * s, 2.8 * s, 1.05 * s, sh(c, 1.05)); };
        const roof = (th, x, w, h, l, h0, col) => { const d = l / 2 / RR, k = w / 2, q = (s, y, z) => at(th + s * d, x + y * k, h0 + z); quad(q(-1, -1.1, 0), q(1, -1.1, 0), q(1, 0, h), q(-1, 0, h), sh(col, 1.02), -1, th); quad(q(-1, 1.1, 0), q(1, 1.1, 0), q(1, 0, h), q(-1, 0, h), sh(col, .82), -1, th); for (const s of [-1, 1]) quad(q(s, -1, 0), q(s, 1, 0), q(s, 0, h), q(s, 0, h), sh(col, s < 0 ? .95 : .72), 0, th); };
        const house = (th, x) => { const c = hex(['#F1E3C6', '#E8B59A', '#C9D8D2', '#F0CF7C', '#D9A79C'][rnd() * 5 | 0]), h = 2.4 + rnd() * 1.6; box(th, x, 3.4, h, 3.6, c, 0, [2, h > 3 ? 2 : 1]); roof(th, x, 3.6, 1.6, 4, h, hex(['#B5503A', '#5E7486', '#8A5A3C'][rnd() * 3 | 0])); };
        const lamp = (th, x) => { box(th, x, .14, 4.4, .14, hex('#4A5560')); box(th, x - Math.sign(x) * .7, 1.5, .12, .14, hex('#4A5560'), 4.3); box(th, x - Math.sign(x) * 1.3, .6, .16, .34, hex('#FFF3C4'), 4.12); const q = v.length; for (let i = q - 36 * 8; i < q; i += 8) v[i + 6] = 1; };
        const ahead = (th, o) => (((o - th + LAP * 1.5) % LAP) - LAP / 2) * RR, far = (th, o) => Math.abs(((th - o + LAP * 1.5) % LAP) - LAP / 2) * RR, step = 7.4, m = Math.floor(LAP * RR / step), city = bits.filter((b) => b.n === 'tank'), white = bits.filter((b) => b.n === 'bags');
        for (let i = 0; i < m; i++) { const th = (i + .5) * step / RR; for (const s of [-1, 1]) { const j = th + (rnd() - .5) * 2.4 / RR, x = s < 0 ? -10.6 - rnd() : 9 + rnd() * 1.6, busy = bits.some((b) => Math.sign(b.x) === s && far(j, b.th) < b.w * .5 + 3.4); if (busy) continue; const c = city.some((b) => far(j, b.th) < 30), blind = bits.some((b) => !b.n.startsWith('tow') && Math.sign(b.x) === s && ahead(j, b.th) > 0 && ahead(j, b.th) < 24), w = white.some((b) => far(j, b.th) < 26); if (blind) { tree(j, s * 11.6, .5); continue; } if (c) { const h = 7 + rnd() * 9; box(j, x, 4.2, h, 5, hex(['#B98A72', '#C9B79A', '#8E9AA3', '#A56E5B', '#D9CDB5'][rnd() * 5 | 0]), 0, [3, Math.round(h / 1.6)]); } else if (w) { if (rnd() < .55) box(j, x, 4, 3 + rnd() * 2, 4, hex('#A9B2BA'), 0, [3, 2]); else tree(j, x, .7); } else if (rnd() < .3) house(j, x); else { tree(j, x + (rnd() - .5) * 1.6, .7 + rnd() * .5); if (rnd() < .5) tree(j + 3 / RR, s * (9 + rnd() * 3.4), .55 + rnd() * .4); } } if (i % 2 && !bits.some((b) => b.w < 11 && far(th + .5 * step / RR, b.th) < 7 && i % 4 === 1)) lamp(th + .5 * step / RR, i % 4 === 1 ? 4.8 : -4.8); }
        count = v.length / 8; if (mesh) gl.deleteBuffer(mesh); mesh = vbo(new Float32Array(v));
      };
      const place = (y) => HOME + LAP * cl((y - a0) / (a1 - a0));
      const fit = () => {
        W = document.documentElement.clientWidth; H = innerHeight; small = W < 800; const d = Math.min(1.5, devicePixelRatio || 1); cv.width = W * d; cv.height = H * d; const top = (e) => e.getBoundingClientRect().top + scrollY; a0 = H * .55; a1 = top(end) - H * .05; bits = [{ n: 'stop', x: 6.4, w: 5, th: HOME + 5 / RR }];
        posts.forEach((p) => { const w = WHERE[p.id], th = place(top(p) + p.offsetHeight / 2 - H / 2) + (small ? 11 : 13) / RR; if (!w) return; bits.push({ n: w[0], x: small ? 6 : 7.2, w: w[1] * (small ? .8 : 1), th }); if (w[0] === 'bags') { snow = [th, 30 / RR]; for (let k = -1; k < 4; k++) for (const s of [-1, 1]) if (s < 0 || k > 0) bits.push({ n: 'tow' + (k & 1), x: s * 9.6, w: 12, th: th + (k * 9 + 5) / RR }); } }); { const own = bits.filter((b) => !b.n.startsWith('tow')), gapTo = (a, b) => (((b - a + LAP * 1.5) % LAP) - LAP / 2) * RR; bits = bits.filter((b) => !b.n.startsWith('tow') || !own.some((o) => Math.sign(o.x) === Math.sign(b.x) && gapTo(b.th, o.th) > -9 && gapTo(b.th, o.th) < 24)); } build(); if (still) requestAnimationFrame(run);
      };
      const persp = (f, asp, sx, sy) => { const n = .5, z = 420; return [f / asp, 0, 0, 0, 0, f, 0, 0, -sx, -sy, (z + n) / (n - z), -1, 0, 0, 2 * z * n / (n - z), 0]; }, mul = (a, b) => { const o = new Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; };
      const SK = [['#6FAECB', '#F6E2BE'], ['#5A5A94', '#F2A077'], ['#0E1332', '#363A6C']].map((r) => r.map(hex));
      const run = (ms) => {
        if (document.hidden && !still) { requestAnimationFrame(run); return; } const dt = Math.min(.05, (ms - last) / 1000 || .016), t = still ? 2 : ms / 1000; last = ms; const want = place(scrollY); if (cur === null || still || Math.abs(want - cur) > 1.6) cur = want; cur += (want - cur) * (1 - Math.exp(-dt * 7)); const p = (cur - HOME) / LAP, th = cur;
        const near = ss(H * .05, H * 1.05, scrollY) * (1 - ss(a1 - H * .1, a1 + H * .75, scrollY)), f = base(th), N = ss(.33, .5, p) * (1 - ss(.84, .97, p)), dusk = ss(.2, .36, p) * (1 - ss(.42, .54, p)) + ss(.8, .88, p) * (1 - ss(.92, 1, p));
        const e1 = at(th - (small ? 17 : 16) / RR, -2.6, small ? 9.5 : 7.4), t1 = at(th + 9 / RR, .8, 1), sw = Math.sin(t * .12) * .1, far = Math.max(130, 100 / (W / H) + 38), e0 = [Math.sin(.62 + sw) * far, -Math.cos(.62 + sw) * far, far * .34], t0 = [0, 0, 0], eye = mix3(e0, e1, near), tar = mix3(t0, t1, near), up = unit(mix3([0, 0, 1], f.n, near)), F = unit(add(tar, eye, -1)), X = unit(cross(F, up)), Y = cross(X, F), asp = W / H, fo = small ? 1.7 : 1.9, sx = small ? 0 : mix(.12, .42, near), sy = small ? mix(-.02, -.2, near) : mix(-.3, -.06, near);
        const V = [X[0], Y[0], -F[0], 0, X[1], Y[1], -F[1], 0, X[2], Y[2], -F[2], 0, -dot(X, eye), -dot(Y, eye), dot(F, eye), 1], PR = persp(fo, asp, sx, sy), M = new Float32Array(mul(PR, V)), zen = mix3(mix3(SK[0][0], SK[1][0], dusk), SK[2][0], N), hor = mix3(mix3(SK[0][1], SK[1][1], dusk), SK[2][1], N), fog = mix3(hor, zen, .35), bp = at(th, 1.9, 1);
        gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.BLEND); gl.disable(gl.DEPTH_TEST); gl.useProgram(sky.p); gl.bindBuffer(gl.ARRAY_BUFFER, tri); ptr(0, 3, 3, 0); const su = sky.u; gl.uniform3fv(su.rx, X.map((v) => v * asp / fo)); gl.uniform3fv(su.uy, Y.map((v) => v / fo)); gl.uniform3fv(su.fz, F.map((v, i) => v - X[i] * sx * asp / fo - Y[i] * sy / fo)); gl.uniform3fv(su.zen, zen); gl.uniform3fv(su.hor, hor); gl.uniform1f(su.N, N); gl.drawArrays(gl.TRIANGLES, 0, 3);
        gl.enable(gl.DEPTH_TEST); gl.clear(gl.DEPTH_BUFFER_BIT); const common = (u) => { gl.uniformMatrix4fv(u.M, false, M); gl.uniform3fv(u.eye, eye); gl.uniform3fv(u.fog, fog); gl.uniform3fv(u.bp, bp); gl.uniform3fv(u.bt, f.T); gl.uniform3fv(u.bb, f.b); gl.uniform1f(u.N, N); gl.uniform1f(u.fd, mix(.0012, .0125, near)); };
        gl.useProgram(world.p); common(world.u); gl.uniform2f(world.u.sn, ...snow); gl.bindBuffer(gl.ARRAY_BUFFER, mesh); const wc = world.a('c'), wk = world.a('k'); ptr(0, 3, 8, 0); ptr(wc, 3, 8, 3); ptr(wk, 2, 8, 6); gl.drawArrays(gl.TRIANGLES, 0, count); gl.disableVertexAttribArray(wc); gl.disableVertexAttribArray(wk);
        gl.useProgram(board.p); common(board.u); gl.uniform1i(board.u.A, 0); gl.uniform1i(board.u.B, 1); const bk = board.a('k'), face = (a, b, c, d, u0, u1, A, B, cut, dim) => { if (!tex[A] || !tex[B]) return; gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tex[B]); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex[A]); gl.uniform1f(board.u.cut, cut); gl.uniform1f(board.u.dim, dim); gl.bindBuffer(gl.ARRAY_BUFFER, dyn); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([...a, u0, 1, ...b, u1, 1, ...c, u1, 0, ...a, u0, 1, ...c, u1, 0, ...d, u0, 0]), gl.DYNAMIC_DRAW); ptr(0, 3, 5, 0); ptr(bk, 2, 5, 3); gl.drawArrays(gl.TRIANGLES, 0, 6); };
        const joy = near > .5 ? Math.abs(Math.sin(t * 9)) * .05 : 0, big = mix(small ? 2.1 : 1.7, 1, near), O = add(add(f.c, f.b, 1.9), f.n, .28 + joy), q = (l, w, h) => add(add(add(O, f.T, l * 4 * big), f.b, w * 1.45 * big), f.n, h * 3.5 * big);
        face(q(-1, -1, 0), q(1, -1, 0), q(1, -1, 1), q(-1, -1, 1), 0, 1, 'side', 'sideN', .5, .82); face(q(-1, 1, 0), q(1, 1, 0), q(1, 1, 1), q(-1, 1, 1), 0, 1, 'side', 'sideN', .5, .82); face(q(1, -1, 0), q(1, 1, 0), q(1, 1, 1), q(1, -1, 1), 0, 1, 'rear', 'rearN', .5, .82); face(q(-1, -1, 0), q(-1, 1, 0), q(-1, 1, 1), q(-1, -1, 1), 0, 1, 'rear', 'rearN', .5, .82); face(q(-1, -1, .955), q(1, -1, .955), q(1, 1, .955), q(-1, 1, .955), .3, .31, 'stopTop', 'stopTop', .5, .4);
        gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); bits.map((b) => { const g = base(b.th), o = add(add(g.c, g.b, b.x), g.n, .28), d = Math.hypot(...add(o, eye, -1)); return [d, g, o, b]; }).sort((a, b) => b[0] - a[0]).forEach(([d, g, o, b]) => { const a = -Math.sign(b.x) * .3, k = b.w / 2, ux = add(g.b.map((v) => v * Math.cos(a) * k), g.T, Math.sin(a) * k), l = add(o, ux, -1), r = add(o, ux); face(l, r, add(r, g.n, b.w), add(l, g.n, b.w), 0, 1, b.n, b.n, .02, .62); }); gl.depthMask(true); gl.disableVertexAttribArray(bk);
        const sd = Math.abs(((th - snow[0] + LAP * 1.5) % LAP) - LAP / 2), sa = near * (1 - ss(snow[1] * .7, snow[1] * 1.15, sd)); if (sa > .01) { gl.disable(gl.DEPTH_TEST); gl.useProgram(flakes.p); gl.uniformMatrix4fv(flakes.u.M, false, new Float32Array(PR)); gl.uniform1f(flakes.u.t, t); gl.uniform1f(flakes.u.z, cv.height * .09); gl.uniform1f(flakes.u.al, sa * .9); gl.bindBuffer(gl.ARRAY_BUFFER, fl); ptr(0, 3, 3, 0); gl.drawArrays(gl.POINTS, 0, 520); }
        if (!still) requestAnimationFrame(run);
      };
      { const c = document.createElement('canvas'); c.width = c.height = 4; const g = c.getContext('2d'); g.fillStyle = '#E9E3D2'; g.fillRect(0, 0, 4, 4); const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); tex.stopTop = t; }
      fit(); let tall = body.offsetHeight; new ResizeObserver(() => { if (Math.abs(body.offsetHeight - tall) > 40) { tall = body.offsetHeight; fit(); } }).observe(body); let wide = W; addEventListener('resize', () => { if (innerWidth !== wide || !small) { wide = innerWidth; fit(); } }); if (still) addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); requestAnimationFrame(run);
    }
  }

  // May 2024: three days off, with full machinery. The numeral loses a stroke every night. Small red mites on the gilding; they are meant literally.
  if (body.classList.contains('i-play')) {
    const cv = document.querySelector('.cv-v'), g = cv.getContext('2d'), end = document.querySelector('.v-end'), gap = document.querySelector('.v-gap'), S = {}, PI = Math.PI, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, ss = (a, b, v) => { v = cl((v - a) / (b - a)); return v * v * (3 - 2 * v); };
    $$('.v-bit').forEach((el) => { const n = el.dataset.n, w = +el.dataset.w, h = +el.dataset.h, k = n === 'column' || n === 'curtain' ? 1.3 : 1.6, im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = w * k; c.height = h * k; c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); S[n] = c; c.r = h / w; if (still) requestAnimationFrame(run); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w * k}" height="${h * k}" viewBox="0 0 ${w} ${h}">${el.innerHTML}</svg>`); });
    $$('.post').forEach((p, i) => { p.style.zIndex = 60 - i; }); const let_ = new IntersectionObserver((es) => es.forEach((e) => e.target.classList.toggle('is-let', e.isIntersecting)), { rootMargin: '40% 0px 12%' }); $$('.post').forEach((p) => let_.observe(p)); let W, H, small, col, top, skies, last = 0, cur = null, dive = 0; const cut = [0, 1, 2].map(() => ({ y: 0, v: 0, a: 0 })), mites = Array.from({ length: 26 }, (_, i) => ({ s: i % 2, x: (i * .37) % 1, y: (i * .61) % 1, a: i * 1.7 }));
    const fit = () => { W = document.documentElement.clientWidth; H = innerHeight; small = W < 800; const d = Math.min(1.5, devicePixelRatio || 1); cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); col = small ? W * .085 : Math.min(150, W * .09); top = small ? H * .1 : H * .16; skies = [['#4F98BE', '#A9D0D3', '#F6E6C2'], ['#7A5B8E', '#E58A6A', '#F9CF8A'], ['#121736', '#25305E', '#4B4F86']].map((c) => { const k = document.createElement('canvas'); k.width = W; k.height = H; const q = k.getContext('2d'), gr = q.createLinearGradient(0, 0, 0, H * .72); c.forEach((f, i) => gr.addColorStop(i / 2, f)); q.fillStyle = gr; q.fillRect(0, 0, W, H); q.globalAlpha = .07; for (let x = 0; x < W; x += W / (small ? 4 : 9)) { q.fillStyle = '#000'; q.fillRect(x, 0, 2, H); q.fillStyle = '#FFF'; q.fillRect(x + 2, 0, 3, H); } q.globalAlpha = .05; for (let i = 0; i < 260; i++) { q.fillStyle = i % 2 ? '#FFF' : '#000'; q.fillRect((i * 97.3) % W, (i * 61.7) % H, 60 + i % 90, 1.5); } return k; }); };
    const rope = (x, y, w = 2.5) => { g.fillStyle = '#8A6A44'; g.fillRect(x - w / 2, 0, w, y); g.fillStyle = '#D9B982'; g.fillRect(x - w / 2, 0, w * .4, y); }, put = (n, x, y, w, a = 0, al = 1) => { const s = S[n]; if (!s) return; g.globalAlpha = al; if (a) { g.save(); g.translate(x, y); g.rotate(a); g.drawImage(s, -w / 2, -w * s.r / 2, w, w * s.r); g.restore(); } else g.drawImage(s, x - w / 2, y - w * s.r / 2, w, w * s.r); g.globalAlpha = 1; };
    const row = (r, t, k, y) => { const s = S['wave' + r]; if (!s) return; const w = 480 * k, dir = r % 2 ? 1 : -1, a = t * (.8 + r * .1) + r * 1.3, ox = Math.cos(a) * 26 * k * dir, oy = Math.sin(a) * 13 * k; for (let x = -w + ((r * 97) % w) + ox - w * .5; x < W; x += w - .5) if (x + w > 0) g.drawImage(s, x, y + oy, w, 240 * k); return [ox, oy, a]; };
    const run = (ms) => {
      if (document.hidden && !still) { requestAnimationFrame(run); return; } const er = end.getBoundingClientRect().top; if (er < -10) { if (!still) requestAnimationFrame(run); return; }
      const dt = Math.min(.05, (ms - last) / 1000 || .016), t = still ? 1.5 : ms / 1000; last = ms; const total = gap.offsetTop - H * .5, want = .16 + cl(scrollY / Math.max(1, total)) * 2.8; if (cur === null || still || Math.abs(want - cur) > 1.2) cur = want; cur += (want - cur) * (1 - Math.exp(-dt * 5)); const day = Math.min(2, Math.floor(cur)), f = cur - day, n = ss(.55, .68, f) * (1 - ss(.94, 1, f)), warm = ss(.4, .56, f) * (1 - ss(.6, .72, f)) + ss(.92, .97, f) + (1 - ss(0, .07, f)) * (day ? 1 : 0), hz = H * (small ? .66 : .62), u = H / 900;
      g.drawImage(skies[0], 0, 0); if (warm > .01) { g.globalAlpha = Math.min(1, warm); g.drawImage(skies[1], 0, 0); } if (n > .01) { g.globalAlpha = n; g.drawImage(skies[2], 0, 0); } g.globalAlpha = 1;
      if (n > .02) for (let i = 0; i < (small ? 9 : 17); i++) { const x = W * ((i * .381 + .07) % 1), y = H * (.2 + ((i * .271) % 1) * .3) - (1 - n) * H * .5; g.fillStyle = '#6E6A86'; g.fillRect(x - .7, 0, 1.4, y); put('star', x, y + 10, (18 + i % 3 * 9) * u, Math.sin(t * .9 + i) * .16); }
      const sz = Math.min(H * .34, W * .52), arc = (q) => [mix(col + sz * .3, W - col - sz * .3, q), hz + sz * .25 - Math.sin(q * PI) * H * (small ? .3 : .34)]; if (f < .64) { const [x, y] = arc(f / .62), sw = Math.sin(t * .8) * .03; rope(x, y - sz * .3, 4); put('sun' + day, x, y, sz, sw + (still ? 0 : t * .03 % (PI / 12))); } if (f > .58) { const [x, y] = arc((f - .6) / .4); rope(x, y - sz * .24, 3); put('moon', x, y, sz * .52, Math.sin(t * .7) * .05); }
      [[.2, .3, 230, 0], [.72, .25, 290, 1.4], [.47, .37, 180, 2.9]].forEach(([x, y, w, a], i) => { if (small && i === 2) return; const X = W * x + Math.sin(t * .13 + a) * W * .07, Y = H * y + Math.sin(t * .6 + a) * 4, ww = w * u * (small ? .7 : 1); rope(X - ww * .28, Y - ww * .1, 2); rope(X + ww * .28, Y - ww * .06, 2); put(warm > .5 ? 'cloud1' : 'cloud0', X, Y, ww, 0, 1 - n * .3); });
      const k = (small ? .62 : .95) * u, step = H * (small ? .052 : .058), Y = (r) => hz + r * step - 40 * k; put('isle', W * (small ? .76 : .8), hz - 78 * u, 210 * u * (small ? .8 : 1)); row(0, t, k * .8, Y(0));
      { const a = t * .9 + 1.3, X = W * (small ? .42 : .6) + Math.cos(a) * 26 * k + Math.sin(t * .1) * W * .04; put('ship', X, Y(1) - 84 * k + Math.sin(a) * 15 * k, (small ? 300 : 430) * u, Math.sin(a - .7) * .045); } row(1, t, k * .9, Y(1) + 22 * k);
      if (n > .02 && day < 2) { const X = W * (small ? .66 : .37); put('pair', X + Math.cos(t * .7) * 12, Y(2) - 44 * k + (1 - n) * H * .4 + Math.sin(t * 1.1) * 7, (small ? 190 : 270) * u, Math.sin(t * 1.1 + 1) * .03); } row(2, t, k, Y(2) + 16 * k);
      { const c = (t % 5.2) / 5.2, X = W * (small ? .34 : .4), w = (small ? 170 : 230) * u; if (c < .4 || still) { const q = still ? .45 : c / .4, x = X + (q - .3) * W * (small ? .5 : .26), y = Y(3) + 60 * k - Math.sin(q * PI) * H * .25; put('cat', x, y, w, mix(-.95, .95, q)); } dive = c; } row(3, t, k * 1.08, Y(3) + 14 * k);
      put('shell', W * (small ? .76 : .74) + Math.cos(t * .8) * 10, Y(4) - 4 * k + Math.sin(t * .8) * 7, 128 * u * (small ? .9 : 1), Math.sin(t * .8 + .8) * .05); row(4, t, k * 1.16, Y(4) + 22 * k); if (dive > .4 && dive < .56 && !still) { const q = (dive - .4) / .16, X = W * (small ? .34 : .4) + .7 * W * (small ? .5 : .26); g.fillStyle = '#F6F1E0'; for (let i = 0; i < 9; i++) { const a = -PI * (.15 + i * .0875); g.beginPath(); g.arc(X + Math.cos(a) * 90 * q * u, Y(3) + 40 * k + Math.sin(a) * 120 * Math.sin(q * PI) * u, (1 - q) * 8 * u + 1, 0, 7); g.fill(); } }
      const fl = H * (small ? .945 : .93); g.fillStyle = '#5B3520'; g.fillRect(0, fl, W, H - fl); g.fillStyle = '#8A5632'; g.fillRect(0, fl, W, 5); if (n > .02) { g.globalAlpha = n * .3; g.fillStyle = '#0B0D26'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; }
      { const w = (small ? 46 : 78) * u, glow = g.createLinearGradient(0, H, 0, fl - 90 * u); glow.addColorStop(0, `rgba(255,214,130,${.34 + n * .22})`); glow.addColorStop(1, 'rgba(255,214,130,0)'); g.fillStyle = glow; g.fillRect(0, fl - 90 * u, W, H); if (S.foot) for (let x = col * .8; x < W - col * .8; x += w * 1.18) g.drawImage(S.foot, x, H - w * .75, w, w * .75); }
      const shut = ss(H * .95, H * .12, er), cw = mix(col * (small ? 1.5 : 1.9), W * .53, shut); if (S.curtain) for (const s of [0, 1]) { const m = small ? 3 : 4, w = cw / m; g.save(); if (s) { g.translate(W, 0); g.scale(-1, 1); } for (let i = 0; i < m; i++) g.drawImage(S.curtain, i * w - 1 + Math.sin(t * .7 + i * .8) * 2, 0, w + 3, H * .99); g.restore(); }
      { const y0 = top * 1.02 - (1 - ss(H * .55, H * 1.15, scrollY)) * H * .5, sw = Math.min(210 * u, W * .3); for (let j = 2; j >= 0; j--) { const c = cut[j], gone = j === 2 ? cur > 1 : j === 1 ? cur > 2 : cur > 2.93; if (gone) { if (c.y < H * 1.3) { c.v += 1500 * dt; c.y += c.v * dt; c.a += dt * (j - .7) * 1.9; } } else { c.v = 0; c.a *= .9; c.y *= still ? 0 : .88; } const y = y0 + j * sw * .23 + c.y; if (c.y < H) { if (c.y < 3 && y > 0) { rope(W / 2 - sw * .2, y - 2, 2); rope(W / 2 + sw * .2, y - 2, 2); } put('cut' + j, W / 2, y, sw, c.a + (c.y < 3 ? Math.sin(t * 1.1 + j) * .02 : 0)); } } }
      if (S.valance) { const m = Math.max(3, Math.round(W / (small ? 150 : 270))), w = W / m; for (let i = 0; i < m; i++) g.drawImage(S.valance, i * w, 0, w + .6, top * 1.32); } if (S.column) { g.drawImage(S.column, 0, 0, col, H); g.save(); g.translate(W, 0); g.scale(-1, 1); g.drawImage(S.column, 0, 0, col, H); g.restore(); }
      if (S.bag && !small) for (const s of [0, 1]) { const y = H * (.2 + .5 * ((scrollY / H * .31 + s * .5) % 1 > .5 ? 2 - 2 * ((scrollY / H * .31 + s * .5) % 1) : 2 * ((scrollY / H * .31 + s * .5) % 1))), x = s ? W - col - 26 : col + 26; rope(x, y, 4); g.drawImage(S.bag, x - 24, y, 48, 70); }
      g.fillStyle = '#C8141E'; for (const m of mites) { m.a += (Math.sin(t * 1.7 + m.x * 40) * 2.2) * dt; m.x += Math.cos(m.a) * dt * .09; m.y += Math.sin(m.a) * dt * .012; if (m.x < .04 || m.x > .96) { m.x = cl(m.x, .04, .96); m.a = PI - m.a; } if (m.y < .1 || m.y > .97) { m.y = cl(m.y, .1, .97); m.a = -m.a; } const x = m.s ? W - m.x * col : m.x * col; g.beginPath(); g.arc(x, m.y * H, small ? 1.7 : 2.5, 0, 7); g.fill(); }
      if (!still) requestAnimationFrame(run);
    };
    fit(); addEventListener('resize', () => { fit(); if (still) requestAnimationFrame(run); }); if (still) addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); requestAnimationFrame(run);
  }

  document.querySelectorAll('[data-copy]').forEach((el) => el.addEventListener('click', async () => { try { await navigator.clipboard.writeText(el.dataset.copy); el.textContent = 'Copied'; } catch { getSelection().selectAllChildren(el.previousElementSibling); } }));

  // June 2023: a turntable. Each post brings its dish to the front; the cake in the middle gives way a little at a time, and is eaten anyway.
  if (body.classList.contains('i-mango')) {
    const round = document.querySelector('.round8'), spin8 = round.querySelector('.spin8'), cakeEl = round.querySelector('.cake8'), handEl = round.querySelector('.hand8'), lid = document.querySelector('.lid8'), leave = document.querySelector('.leave8'), calm8 = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const dish8 = [...round.querySelectorAll('.dish8')], bits = [...cakeEl.querySelectorAll('.pc8')].map((el) => { const [a, x, y, t, sx, sy, ox, oy] = el.dataset.p.split(' ').map(Number); return { el, a, x, y, t, sx, sy, ox, oy, sq: el.classList.contains('sq8'), was: -1 }; });
    const posts8 = [...document.querySelectorAll('.post')], c8 = (t) => Math.max(0, Math.min(1, t)), e8 = (t) => t * t * (3 - 2 * t); let marks = [], from8 = 0, to8 = 1, now = null, going = false, T = 0, W = 0, H = 0, small = false;
    const measure = () => { W = innerWidth; H = innerHeight; small = W < 801; T = small ? Math.min(W * 1.22, H * .6) : Math.min(W * .57, H * 1.04); round.style.width = T + 'px'; const line = H * (small ? .66 : .5);
      const mid = posts8.map((p) => p.offsetTop + p.offsetParent.offsetTop * (p.offsetParent !== document.body) + Math.min(p.offsetHeight / 2, H * .24) - line);
      const has = new Map(posts8.map((p, i) => [p.id, mid[i]])); const known = dish8.map((d, i) => [has.get(d.dataset.k), i]).filter((v) => v[0] !== undefined); marks = [[known[0][0] - H, -1.2], ...known, [mid[mid.length - 1] + H * .6, 12.2]]; from8 = has.get('t0608-1204') + H * .2; to8 = mid[mid.length - 1]; };
    const lerp = (a, b, t) => a + (b - a) * t;
    const draw = () => { going = false; const y = scrollY; let k = 0; while (k < marks.length - 2 && y > marks[k + 1][0]) k++; const [y0, i0] = marks[k], [y1, i1] = marks[k + 1];
      const goal = { a: lerp(i0, i1, e8(c8((y - y0) / Math.max(1, y1 - y0)))), f: c8((y - from8) / (to8 - from8)), h: c8(y / (H * .85)), e: c8((y - leave.offsetTop + H * .45) / (H * 1.05)) };
      if (!now || calm8) now = { ...goal }; let far = false; for (const q in goal) { const d = goal[q] - now[q]; if (Math.abs(d) > .0006) { now[q] += d * .13; far = true; } else now[q] = goal[q]; }
      const h = e8(now.h), e = e8(c8(now.e / .5)), z = small ? lerp(lerp(1.35, 1, h), 1.45, e) : lerp(lerp(1.5, 1, h), 1.45, e), cx = small ? .5 * W : lerp(lerp(.63, .705, h), .52, e) * W, cy = small ? lerp(lerp(.7, .27, h), .56, e) * H : lerp(lerp(.72, .56, h), .6, e) * H;
      round.style.transform = `translate3d(${(cx - T / 2).toFixed(1)}px,${(cy - T * .32).toFixed(1)}px,0) scale(${z.toFixed(4)})`; lid.style.opacity = small && now.h > .75 && now.e < .02 ? 1 : 0;
      spin8.setAttribute('transform', `rotate(${(-now.a * 30).toFixed(2)})`); const u = T / 1000, near = e8(c8((now.h - .15) / .7)) * (1 - e * .0);
      dish8.forEach((d, i) => { const a8 = Math.PI / 2 - (now.a - i) * Math.PI / 6, s8 = Math.sin(a8), top8 = Math.max(0, s8) ** 24, k8 = (.9 + .2 * (s8 + 1) / 2 + .22 * top8) * near; d.style.transform = `translate3d(${((500 + 318 * Math.cos(a8) - 85) * u).toFixed(1)}px,${((312 + 152 * s8 + 22 * top8 - 152) * u).toFixed(1)}px,0) scale(${Math.max(.001, k8).toFixed(3)})`; d.style.zIndex = s8 < -.12 ? 1 : 3 + Math.round((s8 + 1) * 10); });
      for (const b of bits) { const t = e8(c8((now.f - b.a) / .26)); if (t === b.was) continue; b.was = t; if (b.sq) { b.el.style.opacity = c8(t * 4); b.el.setAttribute('transform', `translate(${b.ox} ${b.oy}) scale(${.4 + .6 * t} ${t}) translate(${-b.ox} ${-b.oy})`); continue; } const drop = b.sx === 1 && b.sy === 1 ? t * t : t; b.el.setAttribute('transform', `translate(${(b.ox + b.x * t).toFixed(1)} ${(b.oy + b.y * drop).toFixed(1)}) rotate(${(b.t * t).toFixed(1)}) scale(${lerp(1, b.sx, t).toFixed(3)} ${lerp(1, b.sy, t).toFixed(3)}) translate(${-b.ox} ${-b.oy})`); }
      const inn = e8(c8((now.e - .42) / .26)), up = e8(c8((now.e - .74) / .26)); handEl.style.transform = `translate3d(${(lerp(lerp(1150, 548, inn), 590, up) * u).toFixed(1)}px,${(lerp(lerp(60, 66, inn), -52, up) * u).toFixed(1)}px,0) rotate(${(up * 5).toFixed(1)}deg)`; handEl.classList.toggle('full', now.e > .74);
      if (far) wake(); };
    const wake = () => { if (!going) { going = true; requestAnimationFrame(draw); } }; measure(); draw(); addEventListener('scroll', wake, { passive: true }); addEventListener('resize', () => { measure(); wake(); }); addEventListener('load', () => { measure(); wake(); }); if (window.ResizeObserver) new ResizeObserver(() => { measure(); wake(); }).observe(document.querySelector('.posts'));
  }

  // September 2023: the page is one long flat. Reading walks you through it, and things go back where they belong; then out of the door.
  if (body.classList.contains('i-flat')) {
    const stage = document.querySelector('.stage9'), print9 = document.querySelector('.print9'), flat = stage.querySelector('.flat9'), fluff = stage.querySelector('.blur9'), bits = [...flat.querySelectorAll('.ob9')].map((el) => ({ el, x: +el.dataset.x })), [lie, sink, door] = flat.querySelectorAll('.me9'), leave = document.querySelector('.leave9'), calm9 = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let u = 0, go9 = false, prev9 = 0, busy9 = false, out9 = 0;
    const dash = (last) => { if (calm9 || busy9 || !fluff.animate) return; busy9 = true; const w = fluff.clientWidth, W9 = innerWidth, at9 = (4034 * innerHeight / 900 - u * innerHeight / 900) - w / 2;
      const run = last ? fluff.animate([{ transform: `translateX(${-w}px) scaleX(-1)`, opacity: 1 }, { transform: `translate(${at9 - w * .2}px,0) scaleX(-1)`, opacity: 1, offset: .7 }, { transform: `translate(${at9}px,-${innerHeight * .1}px) scale(-.5,.5)`, opacity: 0 }], { duration: 1700, easing: 'ease-in' })
        : fluff.animate([0, 1, 2, 3, 4, 5, 6].map((i) => ({ transform: `translate(${W9 - (W9 + w) * i / 6}px,${i % 2 ? -26 : 0}px) rotate(${i % 2 ? 3 : -3}deg)`, opacity: 1 })), { duration: 900 + W9 * .55, easing: 'linear' });
      run.onfinish = () => { busy9 = false; }; };
    const step9 = () => { go9 = false; const H9 = innerHeight, k9 = H9 / 900, vw = innerWidth / k9, a9 = H9 * .25, b9 = leave.offsetTop + H9 * .12, f9 = Math.max(0, Math.min(1, (scrollY - a9) / (b9 - a9))), want = f9 * (4300 - vw);
      u += (want - u) * (calm9 ? 1 : .14); if (Math.abs(want - u) < .4) u = want; flat.style.transform = `translate3d(${(-u * k9).toFixed(1)}px,0,0)`;
      const last9 = Math.max(0, Math.min(1, (f9 - .84) / .12)), ease9 = (t) => t * t * (3 - 2 * t), clip9 = (t) => Math.max(0, Math.min(1, t)), in9 = ease9(clip9(scrollY / (H9 * .7))), back9 = ease9(clip9((scrollY - leave.offsetTop - H9 * 1.05) / (H9 * .55))), small9 = innerWidth < 801 ? .8 : .74, z9 = back9 ? 1 - (1 - small9) * back9 : small9 + (1 - small9) * in9;
      print9.style.transform = `scale(${z9.toFixed(4)}) rotate(${((back9 ? 1.6 * back9 : -2.2 * (1 - in9))).toFixed(3)}deg)`; stage.classList.toggle('snap', back9 > .97);
      const line9 = u < 24 ? -1 : Math.min(u * 3.2, u + vw * (.44 + .6 * last9)); bits.forEach((q) => q.el.classList.toggle('ok', q.x < line9));
      lie.classList.toggle('in', u < 230); sink.classList.toggle('in', f9 < .9); door.classList.toggle('in', f9 >= .93);
      const open9 = f9 >= .999 && want - u < 6; if (open9 !== stage.classList.contains('open')) { stage.classList.toggle('open', open9); clearTimeout(out9); if (open9) out9 = setTimeout(() => { if (stage.classList.contains('open')) dash(true); }, 2600); }
      for (const m9 of [.1, .42, .74]) if (prev9 < m9 && f9 >= m9) dash(false); prev9 = f9; if (u !== want) wake9(); };
    const wake9 = () => { if (!go9) { go9 = true; requestAnimationFrame(step9); } }; addEventListener('scroll', wake9, { passive: true }); addEventListener('resize', wake9); step9(); requestAnimationFrame(() => stage.classList.add('live'));
    const dev9 = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('dev9'); dev9.unobserve(e.target); } }), { rootMargin: '0px 0px -18% 0px' }); document.querySelectorAll('.i-flat .post, .i-flat .epi').forEach((el) => { el.classList.add('wet9'); dev9.observe(el); });
  }

  // December 2023: a pavement seen from straight above, at night. The lamps throw the shadow round as she passes them; every lamp makes it longer. From the 26th there are three.
  if (body.classList.contains('i-long')) {
    const cv = document.querySelector('.cv-y'), g = cv.getContext('2d'), dawn = document.querySelector('.y-dawn'), S = {}, PI = Math.PI, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, ss = (a, b, v) => { v = cl((v - a) / (b - a)); return v * v * (3 - 2 * v); }, rnd = (n) => { n = Math.sin(n * 91.7 + 13.1) * 43758.5; return n - Math.floor(n); };
    let W, H, small, px, py, sh, kerb, gap, tile, road, words, lm, lg, at = {}, full, queued = false; const Q = 4;
    const ask = () => { if (!queued) { queued = true; requestAnimationFrame(run); } };
    $$('.y-bit').forEach((el) => { const w = +el.dataset.w, h = +el.dataset.h, im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = w * 1.4; c.height = h * 1.4; c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); c.w = w; c.h = h; S[el.dataset.n] = c; if (still) ask(); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w * 1.4}" height="${h * 1.4}" viewBox="0 0 ${w} ${h}">${el.innerHTML}</svg>`); });
    const page = (id) => { const e = document.getElementById(id); return e ? e.getBoundingClientRect().top + scrollY : 0; };
    const pave = () => { // running bond, 8 rows to the tile
      const bw = small ? 66 : 104, bh = bw / 2, n = 8, c = document.createElement('canvas'); c.width = Math.ceil(W / bw + 1) * bw; c.height = bh * n; const q = c.getContext('2d'); q.fillStyle = '#5C5650'; q.fillRect(0, 0, c.width, c.height);
      for (let j = 0; j < n; j++) for (let i = -1; i * bw < c.width; i++) { const k = rnd(i * 7 + j * 31), v = 142 + k * 30, x = i * bw + (j % 2) * bw / 2; q.fillStyle = `rgb(${v + 4},${v - 2},${v - 10})`; q.fillRect(x + 1, j * bh + 1, bw - 2, bh - 2); q.fillStyle = '#FFFFFF20'; q.fillRect(x + 1, j * bh + 1, bw - 2, 1.5); if (k > .93) { q.strokeStyle = '#4A443F'; q.lineWidth = 1.2; q.beginPath(); q.moveTo(x + bw * .3, j * bh + 1); q.lineTo(x + bw * .42, j * bh + bh * .5); q.lineTo(x + bw * .36, j * bh + bh); q.stroke(); } }
      for (let i = 0; i < c.width * c.height / 60; i++) { q.fillStyle = i % 2 ? '#0000001C' : '#FFFFFF1C'; q.fillRect(rnd(i) * c.width, rnd(i + .5) * c.height, 1.6, 1.6); } return c; };
    const paint = () => { // the title, in road paint, each word longer than the last
      const cw = small ? W * .185 : Math.min(W * .135, H * .27), t = '以后还长', k = small ? [1.5, 1.5, 2.2, 3.9] : [1.25, 1.25, 1.8, 2.9], c = document.createElement('canvas'); c.width = cw * 4.1; c.height = cw * 4.2; const q = c.getContext('2d'); q.font = `900 ${cw}px "Noto Sans SC", "PingFang SC", sans-serif`; q.textBaseline = 'top'; q.fillStyle = '#F7F3E8';
      [...t].forEach((w, i) => { q.save(); q.translate(i * cw, 0); q.scale(1, k[i]); q.fillText(w, 0, 0); q.restore(); }); q.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 2600; i++) { q.globalAlpha = .25 + rnd(i) * .6; q.beginPath(); q.arc(rnd(i + .3) * c.width, rnd(i + .6) * c.height, rnd(i + .9) ** 4 * cw * .028 + .5, 0, 7); q.fill(); } c.x = small ? W * .06 : W * .075; c.y = H * (small ? .13 : .15); return c; };
    const fit = () => {
      W = document.documentElement.clientWidth; H = innerHeight; small = W < 800; const d = Math.min(1.5, devicePixelRatio || 1); cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); px = small ? W * .85 : W * .765; py = H * .5; sh = small ? 54 : Math.min(136, W * .092); kerb = small ? W * .985 : W * .935; gap = small ? 620 : 860; tile = pave(); words = paint(); road = document.createElement('canvas'); lm = document.createElement('canvas'); lm.width = Math.ceil(W / Q); lm.height = Math.ceil(H / Q); lg = lm.getContext('2d'); measure(); };
    const measure = () => { full = document.documentElement.scrollHeight; at = {}; ['t1209-2040', 't1213-1621', 't1213-1639', 't1224-2344', 't1225-1157', 't1225-1228', 't1226-0034', 't1226-0155', 't1226-1953', 't1230-2304'].forEach((k) => { at[k] = page(k); }); at.dawn = dawn.getBoundingClientRect().top + scrollY; };
    const put = (n, x, y, w, a = 0) => { const s = S[n]; if (!s) return; const h = w * s.h / s.w; if (y + w < 0 || y - w > H) return; if (a) { g.save(); g.translate(x, y); g.rotate(a); g.drawImage(s, -w / 2, -h / 2, w, h); g.restore(); } else g.drawImage(s, x - w / 2, y - h / 2, w, h); };
    // somebody walking: x across, y from the feet (0) to the crown (1); baked whole in nine steps, for the lamps and for the morning
    const pose = (st, rgb) => { const c = document.createElement('canvas'); c.width = 160; c.height = 340; const q = c.getContext('2d'); q.setTransform(300, 0, 0, 300, 80, 24); q.fillStyle = `rgb(${rgb})`; const part = (pts) => { q.beginPath(); pts.forEach(([x, y]) => q.lineTo(x, y)); q.closePath(); q.fill(); };
      for (const s of [-1, 1]) { const f = Math.max(0, st * s) * .06; part([[s * .008, .46], [s * .03, f], [s * .1, f], [s * .105, .46]]); q.beginPath(); q.lineCap = 'round'; q.lineWidth = .058; q.strokeStyle = q.fillStyle; q.moveTo(s * .13, .775); q.quadraticCurveTo(s * .19, .68, s * .185 + st * .02, .5); q.stroke(); }
      q.beginPath(); q.moveTo(-.165, .33); q.lineTo(-.15, .77); q.quadraticCurveTo(-.13, .84, 0, .85); q.quadraticCurveTo(.13, .84, .15, .77); q.lineTo(.165, .33); q.closePath(); q.fill(); q.beginPath(); q.moveTo(-.105, .64); q.quadraticCurveTo(-.12, 1.02, 0, 1.02); q.quadraticCurveTo(.12, 1.02, .105, .64); q.closePath(); q.fill();
      q.globalCompositeOperation = 'destination-in'; const gr = q.createLinearGradient(0, 0, 0, 1); gr.addColorStop(0, '#000F'); gr.addColorStop(1, '#0009'); q.fillStyle = gr; q.fillRect(-1, -1, 3, 3); return c; };
    const POSE = ['20,22,42', '78,88,136'].map((c) => Array.from({ length: 9 }, (_, i) => pose((i - 4) / 4, c)));
    const cast = (dx, dy, len, al, set, three, st, fan = .36) => { const a0 = Math.atan2(dy, dx), wide = sh / .27; for (let i = 0; i < 3; i++) { const s = i ? three : 1; if (s < .01) continue; const a = a0 + (i ? (i === 1 ? -1 : 1) * fan * s : 0), l = len * [1, .93, 1.08][i], c = Math.cos(a), n = Math.sin(a); lg.save(); lg.transform(n * wide / Q, -c * wide / Q, c * l / Q, n * l / Q, px / Q, py / Q); lg.globalAlpha = al * s; lg.drawImage(POSE[set][Math.round((st * (i === 1 ? -1 : 1) + 1) * 4)], -80 / 300, -24 / 300, 160 / 300, 340 / 300); lg.restore(); } };
    const run = (ms) => {
      queued = false; if (document.hidden && !still) { ask(); return; } const t = ms / 1000, y0 = scrollY, me = y0 + py, seen = (y) => y - y0;
      const day = ss(at.dawn - H * .3, at.dawn + H * .75, me), three = ss(at['t1226-0155'] - 40, at['t1226-0155'] + 380, me), far = cl(me / at.dawn), st = Math.sin(me / sh * 1.5);
      // the ground
      for (let y = -(y0 % tile.height); y < H; y += tile.height) g.drawImage(tile, 0, y);
      g.fillStyle = '#8E8B86'; g.fillRect(kerb, 0, 14, H); g.fillStyle = '#C9C4BA'; g.fillRect(kerb, 0, 3, H); g.fillStyle = '#4B4C50'; g.fillRect(kerb + 14, 0, W, H); g.fillStyle = '#5B544E'; for (let y = -(y0 % 120); y < H; y += 120) g.fillRect(kerb, y, 14, 2);
      if (words.y + words.height > y0) g.drawImage(words, words.x, words.y - y0);
      // a life, and its mean
      { const a = at['t1209-2040'] - 60, b = at['t1213-1621'] - 60; if (b > y0 && a < y0 + H) { g.lineCap = 'round'; g.strokeStyle = '#F7F3E8CC'; g.lineWidth = 3; g.setLineDash([16, 14]); g.beginPath(); g.moveTo(px, a - y0); g.lineTo(px, b - y0); g.stroke(); g.setLineDash([]); g.strokeStyle = '#9FD0E6'; g.lineWidth = small ? 3 : 5; g.beginPath(); let v = 0; for (let y = a, i = 0; y <= b; y += 14, i++) { v = v * .9 + (rnd(i * 3.7) - .5) * sh * .95; g.lineTo(px + v * cl((b - y) / 120), y - y0); } g.stroke(); } }
      // where one used to have to stand
      { const y = seen(at['t1213-1621']); for (let i = 0; i < 3; i++) put('spot', px + (small ? 0 : -sh * .1), y + i * sh * 1.75, sh * .95, .06 * (i - 1)); put('barrier', px - sh * (small ? .1 : 2.2), y + sh * (small ? 5.4 : 2.9), sh * 2.3, .25); }
      { const y = seen(at['t1213-1639']) + (small ? 60 : 0), k = sh * .82; if (y < H && y + k * 8 > 0) { g.strokeStyle = '#FFFFFFB8'; g.lineWidth = small ? 2 : 4; const box = (x, i, n) => { g.strokeRect(px + x * k, y + i * k, k, k); g.fillStyle = '#FFFFFFB8'; g.font = `700 ${k * .55}px "Noto Sans SC", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(n, px + (x + .5) * k, y + (i + .54) * k); }; box(-.5, 0, 1); box(-.5, 1, 2); box(-1, 2, 3); box(0, 2, 4); box(-.5, 3, 5); box(-1, 4, 6); box(0, 4, 7); g.beginPath(); g.arc(px, y + 5 * k, k, 0, PI); g.stroke(); } }
      { const y = seen(at['t1224-2344']); put('cat', px - sh * (small ? .35 : 1.25), y + sh * 1.5, sh * 1.5, -.12); put('apple', px + sh * (small ? .1 : .8), y + sh * 4, sh * .62); }
      const fy = seen(at['t1226-0034']) + sh * 1.6, fx = px - sh * (small ? .2 : 1.35), lit = fy > -400 && fy < H + 400; if (lit) { put('chair', fx - sh * 1.5, fy + sh * .2, sh * 1.25, -1.2); put('chair', fx + sh * .1, fy + sh * 1.65, sh * 1.25, 3.05); put('basin', fx, fy, sh * 1.35); }
      put('board', px + sh * (small ? -.1 : .1), seen(at['t1230-2304']) + sh * 1.2, sh * 2.1);
      for (let i = 0; i < 70; i++) { const y = rnd(i + 5) * full - y0, x = kerb - rnd(i + 9) ** 2 * W * .8 - 8; if (y < -20 || y > H + 20) continue; g.save(); g.translate(x + Math.sin(t * .6 + i) * 3, y); g.rotate(rnd(i) * 7 + Math.sin(t * .8 + i * 2) * .2); g.scale(small ? .55 : .85, small ? .55 : .85); g.fillStyle = i % 3 ? '#E3B347' : '#B98A35'; g.beginPath(); g.moveTo(-1, 16); g.quadraticCurveTo(1, 8, 0, 3); g.bezierCurveTo(-7, 3, -15, -2, -18, -8); g.bezierCurveTo(-13, -11, -8, -16, -2, -15); g.lineTo(0, -8); g.lineTo(2, -15); g.bezierCurveTo(8, -16, 13, -11, 18, -8); g.bezierCurveTo(15, -2, 7, 3, 1, 3); g.quadraticCurveTo(2, 9, 1, 16); g.closePath(); g.fill(); g.restore(); }
      // the light, worked out small and laid over
      lg.globalCompositeOperation = 'source-over'; const am = [mix(50, 255, day), mix(56, 238, day), mix(88, 218, day)]; lg.fillStyle = `rgb(${am.map(Math.round)})`; lg.fillRect(0, 0, lm.width, lm.height); lg.globalCompositeOperation = 'lighter'; const lx = kerb - (small ? 34 : 60), first = Math.floor((y0 - gap) / gap), pools = [];
      for (let i = first; i < first + Math.ceil(H / gap) + 3; i++) { const ly = i * gap + gap * .34; if (ly > full) continue; pools.push(ly); const y = (ly - y0) / Q, r = gap * .78 / Q, gr = lg.createRadialGradient(lx / Q, y, 0, lx / Q, y, r), p = (1 - day) * .8; gr.addColorStop(0, `rgba(255,196,124,${p})`); gr.addColorStop(.3, `rgba(255,170,96,${p * .62})`); gr.addColorStop(1, 'rgba(255,140,70,0)'); lg.fillStyle = gr; lg.fillRect(0, y - r, lm.width, r * 2); }
      if (lit) { const f = .62 + .1 * Math.sin(t * 9) + .07 * Math.sin(t * 23), r = sh * 4.4 / Q, gr = lg.createRadialGradient(fx / Q, fy / Q, 0, fx / Q, fy / Q, r); gr.addColorStop(0, `rgba(255,140,50,${f})`); gr.addColorStop(1, 'rgba(255,90,20,0)'); lg.fillStyle = gr; lg.fillRect(0, 0, lm.width, lm.height); }
      lg.globalCompositeOperation = 'source-over';
      if (day < .99) for (const ly of pools) { const dy = me - ly, w = (1 - ss(gap * .4, gap * .64, Math.abs(dy))) * (1 - day); if (w < .01) continue; const dx = px - (kerb + 30), n = Math.hypot(dx, dy); cast(dx / n, dy / n, (sh * 2.1 + n * .72) * mix(.72, 1.75, far), .9 * w, 0, three, st); }
      if (day > .01) { const l = Math.min(sh * 9, px * .9) * mix(.55, 1, ss(at.dawn, at.dawn + H * 1.1, me)); /* the sun comes up across the road, so they lie along the whole pavement */ lg.fillStyle = `rgba(96,106,150,${.55 * day})`; for (const ly of pools) { const y = (ly - y0) / Q; lg.save(); lg.translate((kerb - 6) / Q, y); lg.rotate(1.53); lg.fillRect(-1.6, 0, 3.2, 1700 / Q); lg.restore(); } cast(-1, .04, l, .72 * day, 1, three, st, .27); }
      g.save(); g.globalCompositeOperation = 'multiply'; g.imageSmoothingEnabled = true; g.drawImage(lm, 0, 0, lm.width * Q, lm.height * Q); g.restore();
      if (words.y + words.height > y0) { g.globalAlpha = .34; g.drawImage(words, words.x, words.y - y0); g.globalAlpha = 1; }
      if (lit) { g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 16; i++) { const a = (t * (.8 + rnd(i) * .7) + rnd(i + 3)) % 1, r = sh * .3 * (1 - a) + 3, x = fx + (rnd(i + 7) - .5) * sh * .6 + Math.sin(t * 5 + i) * 5, y = fy + (rnd(i + 11) - .5) * sh * .5 - a * sh * .5; g.fillStyle = `rgba(255,${Math.round(170 - a * 110)},${Math.round(60 - a * 50)},${.42 * (1 - a)})`; g.beginPath(); g.moveTo(x, y - r * 1.7); g.quadraticCurveTo(x + r, y - r * .2, x + r * .7, y + r * .5); g.quadraticCurveTo(x, y + r * 1.2, x - r * .7, y + r * .5); g.quadraticCurveTo(x - r, y - r * .2, x, y - r * 1.7); g.fill(); } g.restore(); }
      // she
      { const k = sh / 212, by = Math.sin(t * 1.4) * .6; g.fillStyle = '#6E4C35'; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(px + s * sh * .13, py + st * s * sh * .3 + sh * .08, sh * .085, sh * .17, 0, 0, 7); g.fill(); } g.lineCap = 'round'; for (const s of [-1, 1]) { const hy = py - st * s * sh * .3 + 4, hx = px + s * sh * .5; g.fillStyle = '#EBC3A2'; g.beginPath(); g.arc(hx, hy + Math.sign(-st * s) * sh * .07, sh * .055, 0, 7); g.fill(); g.strokeStyle = '#74767D'; g.lineWidth = sh * .17; g.beginPath(); g.moveTo(px + s * sh * .42, py - 2); g.lineTo(hx, hy); g.stroke(); } const tw = st * .05; put('coat', px, py, 240 * k, tw || .0001); g.save(); g.translate(px, py - sh * .02 + by); g.rotate(-tw * .5 + Math.sin(t * .9) * .015); const h = S.head; if (h) g.drawImage(h, -80 * k * 1.12, -96 * k * 1.12, 160 * k * 1.12, 170 * k * 1.12); g.restore(); }
      for (const ly of pools) { const s = S.lamp, w = small ? 150 : 300; if (!s) break; const x = kerb + 8 - w * 300 / 330, y = ly - y0; g.drawImage(s, x, y - w * 60 / 330, w, w * 120 / 330); if (day < .9) { const r = small ? 34 : 64, cx = x + w * 62 / 330, gr = g.createRadialGradient(cx, y, 0, cx, y, r); gr.addColorStop(0, `rgba(255,232,190,${.75 * (1 - day)})`); gr.addColorStop(1, 'rgba(255,190,110,0)'); g.fillStyle = gr; g.fillRect(cx - r, y - r, r * 2, r * 2); } }
      if (!still) ask();
    };
    fit(); addEventListener('resize', () => { fit(); ask(); }); new ResizeObserver(() => { measure(); if (still) ask(); }).observe(body); if (document.fonts) document.fonts.load('900 100px "Noto Sans SC"', '以后还长').then(() => { words = paint(); ask(); }); if (still) addEventListener('scroll', ask, { passive: true }); ask();
  }

  // February 2024: bitter melons. Green, then orange; then the skin splits in three and the red seeds, the only sweet part, drop out.
  if (body.classList.contains('i-goya')) {
    const cv = document.querySelector('.cv-b'), g = cv.getContext('2d'), kept = document.querySelector('.b-kept'), S = {}, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), ss = (v) => { v = cl(v); return v * v * (3 - 2 * v); }, rnd = (n) => { n = Math.sin(n * 91.7 + 13.1) * 43758.5; return n - Math.floor(n); };
    const M = $$('.b-hook').map((el, i) => ({ el, i, ripe: 0, open: 0, go: false, seeds: Array.from({ length: 6 }, (_, k) => ({ t: .36 + k * .085, x: (rnd(i * 9 + k) - .5) * .5, a: rnd(i * 5 + k) * 6, y: 0, v: 0, off: false })) })); let W, H, last = 0, queued = false;
    const ask = () => { if (!queued) { queued = true; requestAnimationFrame(run); } }, fit = () => { W = document.documentElement.clientWidth; H = innerHeight; const d = Math.min(2, devicePixelRatio || 1); cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); };
    $$('.b-bit').forEach((el) => { const w = +el.dataset.w, h = +el.dataset.h, im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = w * 2; c.height = h * 2; c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); S[el.dataset.n] = c; ask(); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w * 2}" height="${h * 2}" viewBox="0 0 ${w} ${h}">${el.innerHTML}</svg>`); });
    // half of the skin, cut into slices and bent outwards; its inside shows along the split
    const valve = (o, side, k, ripe) => { const n = 42, sl = 420 / n, from = .26; let x = 0, y = 0, a = 0; g.save(); for (let i = 0; i < n; i++) { const t = i / n, b = cl((t - from) / (1 - from)); a = -side * o * 1.75 * b ** 1.25; const narrow = 1 - .5 * o * Math.min(1, b * 2.4), inn = o * Math.min(1, b * 2.4) * .62; g.save(); g.translate(x, y); g.rotate(a); const sx = side < 0 ? 0 : 160, w = 80 * narrow; if (inn > .02) { g.drawImage(S.in, side < 0 ? 160 : 0, i * sl * 2, 160, sl * 2, side < 0 ? -1 : -80 * inn + 1, 0, 80 * inn, sl + 1.6); } g.drawImage(S.g1, sx, i * sl * 2, 160, sl * 2, side < 0 ? -w : 0, 0, w, sl + 1.6); if (ripe < 1) { g.globalAlpha = 1 - ripe; g.drawImage(S.g0, sx, i * sl * 2, 160, sl * 2, side < 0 ? -w : 0, 0, w, sl + 1.6); g.globalAlpha = 1; } g.restore(); x += -Math.sin(a) * sl; y += Math.cos(a) * sl; } g.restore(); };
    const run = (ms) => {
      queued = false; if (document.hidden && !still) { ask(); return; } const dt = Math.min(.05, (ms - last) / 1000 || .016), t = ms / 1000; last = ms; g.clearRect(0, 0, W, H); if (!S.g0 || !S.g1 || !S.in || !S.seed) return;
      for (const m of M) { const r = m.el.getBoundingClientRect(); if (r.top > H + 60 || r.bottom < -H) continue; const want = m.go ? 1 : cl((H * .62 - r.top) / (H * .4)); m.ripe = Math.max(m.ripe, still ? want : Math.min(want, m.ripe + dt * 1.6)); if (m.ripe >= 1) m.open = still ? 1 : Math.min(1, m.open + dt / 1.9);
        const k = Math.min(r.width / 190, r.height / 470) * (.9 + rnd(m.i) * .14), x = r.left + r.width / 2, y = r.top, o = ss(m.open), sw = still ? 0 : Math.sin(t * .9 + m.i * 1.7) * .035;
        g.save(); g.translate(x, y); g.rotate(sw); g.scale(k, k); g.strokeStyle = '#6B8A3A'; g.lineWidth = 6; g.beginPath(); g.moveTo(0, -10); g.quadraticCurveTo(5, 10, 0, 34); g.stroke(); g.translate(0, 10);
        if (o < .02) { g.drawImage(S.g1, -80, 0, 160, 420); if (m.ripe < 1) { g.globalAlpha = 1 - m.ripe; g.drawImage(S.g0, -80, 0, 160, 420); g.globalAlpha = 1; } } else {
          g.save(); g.scale(1 - .12 * o, 1 - .06 * o); g.drawImage(S.in, -80, 0, 160, 420); g.restore();
          m.seeds.forEach((s, j) => { if (!still && m.open >= 1 && !s.off && (m.wait = (m.wait || 0) + dt / 6) > .5 + (5 - j) * .32) s.off = true; if (s.off && s.y < H * 2) { s.v += 1500 * dt; s.y += s.v * dt; } if (s.y > H * 2) return; g.save(); g.translate(s.x * 60, 26 + 384 * s.t + s.y / k); g.rotate(s.a + s.y * .006); g.scale(.95, .95); g.drawImage(S.seed, -22, -17, 44, 34); g.restore(); });
          valve(o, -1, k, 1); valve(o, 1, k, 1); } g.restore(); }
      if (kept.getBoundingClientRect().top < H * .45) kept.classList.add('is-in'); if (!still) ask();
    };
    M.forEach((m) => m.el.addEventListener('click', () => { if (m.open >= 1) { m.open = 0; m.ripe = 0; m.wait = 0; m.go = false; m.seeds.forEach((s) => { s.off = false; s.y = s.v = 0; }); setTimeout(() => { m.go = true; }, 700); } else m.go = true; ask(); }));
    fit(); addEventListener('resize', () => { fit(); ask(); }); if (still) addEventListener('scroll', ask, { passive: true }); ask();
  }

  // October 2024: an empty road between lit windows, everybody online. The boar runs faster the faster you scroll, other animals come out, and by morning it is gone.
  if (body.classList.contains('i-boar')) {
    const cv = document.querySelector('.cv-b'), g = cv.getContext('2d'), pig = document.querySelector('.b-pig'), gate = document.querySelector('.gate-b'), posts = $$('.post');
    const bits = {}, defs = pig.querySelector('defs').outerHTML, bake = (name, box, inner, w, h) => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = w; c.height = h; c.getContext('2d').drawImage(im, 0, 0, w, h); bits[name] = c; if (/^w\d/.test(name)) { const d = document.createElement('canvas'), q = d.getContext('2d'); d.width = w; d.height = h; q.drawImage(c, 0, 0); q.globalCompositeOperation = 'source-atop'; q.fillStyle = 'rgba(12,18,36,.5)'; q.fillRect(0, 0, w, h); bits['n' + name] = d; } if (still) requestAnimationFrame(run); }; im.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${box}">${defs}${inner}</svg>`); }; // drawn once, then moved about as pictures
    const PB = '-200 -372 400 392', kids = [...pig.querySelector('.b-bd').children]; kids.forEach((k, i) => bake(['c', 'd', 'body', 'a', 'b', 'hd'][i], PB, k.outerHTML, 1000, 980)); $$('.b-wild').forEach((k, i) => bake('w' + i, '-10 -195 210 205', k.innerHTML, 420, 410)); bake('toll', '0 0 1600 640', document.querySelector('.b-toll').innerHTML, 1600, 640);
    let W, H, hz, ph = 0, dist = 0, v = 1, x = 0, lastY = scrollY, last = 0, dawn = 0; const TAU = Math.PI * 2, cl = (a) => Math.max(0, Math.min(1, a)), mix = (a, b, k) => a + (b - a) * k, hex = (a, b, k) => 'rgb(' + a.map((q, i) => Math.round(mix(q, b[i], k))).join() + ')';
    const stars = Array.from({ length: 130 }, (_, i) => [(i * .618034) % 1, ((i * .7548) % 1) ** 1.3, .5 + (i * .37) % 1.2]), hills = [0, 1].map((k) => Array.from({ length: 41 }, (_, i) => .5 + .28 * Math.sin(i * .7 + k * 2) + .22 * Math.sin(i * 1.7 + k)));
    const glow = document.createElement('canvas'); glow.width = glow.height = 200; { const q = glow.getContext('2d'), l = q.createRadialGradient(100, 100, 0, 100, 100, 100); l.addColorStop(0, 'rgba(255,214,140,.85)'); l.addColorStop(.14, 'rgba(255,184,90,.4)'); l.addColorStop(1, 'rgba(255,170,80,0)'); q.fillStyle = l; q.fillRect(0, 0, 200, 200); }
    const fit = () => { W = document.documentElement.clientWidth; H = innerHeight; const r = Math.min(1.5, devicePixelRatio || 1); cv.width = W * r; cv.height = H * r; g.setTransform(r, 0, 0, r, 0, 0); hz = H * .4; if (!x) x = W / 2; };
    const px = (X, z) => W / 2 + X / z * W * (W < 800 ? .5 : .32), py = (z, h = 0) => hz + (1 - h) / z * H * .62; // z: 1 is right in front of us; far away is large
    const quad = (x0, x1, z0, z1, f) => { g.fillStyle = f; g.beginPath(); g.moveTo(px(x0, z0), py(z0)); g.lineTo(px(x1, z0), py(z0)); g.lineTo(px(x1, z1), py(z1)); g.lineTo(px(x0, z1), py(z1)); g.fill(); };
    const wall = (X0, z0, X1, z1, h, f) => { g.fillStyle = f; g.beginPath(); g.moveTo(px(X0, z0), py(z0)); g.lineTo(px(X0, z0), py(z0, h)); g.lineTo(px(X1, z1), py(z1, h)); g.lineTo(px(X1, z1), py(z1)); g.fill(); }, lampc = ['255,217,138', '255,233,188', '246,184,100', '221,232,228', '150,190,238'];
    const flats = () => { const list = []; for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1; list.push([.8 + ((i * 2.8 + dist * .5) % 44.8), s, i]); } list.sort((a, b) => b[0] - a[0]);
      for (const [z0, s, i] of list) { const len = 4.3, z1 = z0 + len, X = s * 3.1, hh = 5.5 + (i * 2.7) % 4.6, fog = cl((z0 - 6) / 40); if (X / z1 * (W < 800 ? .5 : .32) * s > .56) continue;
        const tone = (c, d) => hex(c.map((q, n) => mix(q, [30, 38, 60][n], fog)), d.map((q, n) => mix(q, [222, 196, 160][n], fog)), dawn); wall(X, z0, s * 7.5, z0, hh, tone([13, 17, 27], [150, 134, 122])); wall(X, z0, X, z1, hh, tone([22, 28, 42], [186, 166, 146]));
        const cols = 5, rows = Math.round(hh * 1.7), P1 = W * (W < 800 ? .5 : .32) * X, big = H * .62; for (let c = 0; c < cols; c++) { const za = z0 + (c + .2) / cols * len, zb = z0 + (c + .74) / cols * len, xa = W / 2 + P1 / za, xb = W / 2 + P1 / zb; if (Math.min(xa, xb) > W || Math.max(xa, xb) < 0 || Math.abs(xa - xb) < .8) continue;
          for (let r = 0; r < rows; r++) { const n = (i * 131 + c * 37 + r * 71) % 97, on = n < 52, h0 = (r + .5) / rows * hh, h1 = (r + .98) / rows * hh; const al = on ? (1 - dawn * .85) * (1 - fog * .45) : .3; g.fillStyle = on ? `rgba(${lampc[n % 5]},${al})` : dawn > .5 ? 'rgba(96,110,122,.55)' : 'rgba(6,9,16,.5)'; g.beginPath(); g.moveTo(xa, hz + (1 - h0) / za * big); g.lineTo(xa, hz + (1 - h1) / za * big); g.lineTo(xb, hz + (1 - h1) / zb * big); g.lineTo(xb, hz + (1 - h0) / zb * big); g.fill(); } } } };
    const paint = () => {
      const sky = g.createLinearGradient(0, 0, 0, hz); sky.addColorStop(0, hex([6, 10, 22], [94, 142, 190], dawn)); sky.addColorStop(1, hex([38, 46, 74], [255, 205, 150], dawn)); g.fillStyle = sky; g.fillRect(0, 0, W, hz + 2);
      if (dawn < .9) { g.fillStyle = '#FFF'; stars.forEach(([a, b, r], i) => { g.globalAlpha = (.35 + .4 * Math.abs(Math.sin(last / 900 + i))) * (1 - dawn); g.fillRect(a * W, b * hz * .9, r * 1.6, r * 1.6); }); g.globalAlpha = 1; }
      if (dawn > 0) { const s = g.createRadialGradient(W / 2, hz, 0, W / 2, hz, H * .5); s.addColorStop(0, `rgba(255,240,200,${dawn})`); s.addColorStop(.12, `rgba(255,226,160,${dawn * .8})`); s.addColorStop(1, 'rgba(255,205,150,0)'); g.fillStyle = s; g.fillRect(0, 0, W, hz + 2); }
      hills.forEach((h, k) => { g.fillStyle = k ? hex([13, 18, 28], [92, 112, 92], dawn) : hex([22, 29, 46], [150, 150, 150], dawn); g.beginPath(); g.moveTo(0, hz + 2); h.forEach((a, i) => g.lineTo(i / 40 * W, hz - a * H * (k ? .055 : .11))); g.lineTo(W, hz + 2); g.fill(); });
      g.fillStyle = hex([12, 17, 22], [116, 132, 86], dawn); g.fillRect(0, hz, W, H - hz); quad(-1.75, 1.75, 60, .55, hex([30, 34, 40], [104, 106, 106], dawn)); const line = hex([206, 202, 184], [246, 242, 226], dawn); quad(-1.62, -1.585, 60, .55, line); quad(1.585, 1.62, 60, .55, line);
      for (let i = 0; i < 26; i++) { const z = .55 + ((i * 1.5 + dist) % 39), z1 = z + .62; for (const X of [-.55, .55]) quad(X - .018, X + .018, z1, z, line); }
      flats();
      for (const s of [-1, 1]) { g.fillStyle = hex([92, 100, 106], [190, 196, 194], dawn); g.beginPath(); g.moveTo(px(s * 1.95, 60), py(60, .36)); g.lineTo(px(s * 1.95, .6), py(.6, .36)); g.lineTo(px(s * 1.95, .6), py(.6, .2)); g.lineTo(px(s * 1.95, 60), py(60, .2)); g.fill();
        for (let i = 0; i < 22; i++) { const z = .6 + ((i * 1.2 + dist) % 26.4), a = px(s * 1.95, z), w = Math.max(1, 5 / z); g.fillStyle = hex([60, 66, 72], [150, 156, 154], dawn); g.fillRect(a - w, py(z, .3), w * 2, py(z) - py(z, .3)); g.fillStyle = '#FF9A3C'; g.fillRect(a - w, py(z, .33), w * 2, Math.max(1, 5 / z)); }
        for (let i = 0; i < 7; i++) { const z = .8 + ((i * 6 + (s > 0 ? 3 : 0) + dist) % 42), a = px(s * 2.3, z), b = px(s * 1.5, z), t = py(z, 2.35), w = Math.max(.7, 6 / z); g.strokeStyle = hex([54, 60, 68], [146, 152, 152], dawn); g.lineWidth = w; g.beginPath(); g.moveTo(a, py(z)); g.lineTo(a, t); g.lineTo(b, t - 10 / z); g.stroke();
          if (dawn < 1) { const R = 190 / z + 6; g.globalAlpha = 1 - dawn; g.drawImage(glow, b - R, t - R, 2 * R, 2 * R); g.globalAlpha = 1; } } }
      for (let i = 0; i < 8; i++) { const z = .9 + ((i * 5 + 2 + dist * .5) % 40), side = i % 2 ? 1 : -1, b = bits['w' + i * 3 % 4], h = .56 / z * H * .62, a = px(side * 1.79, z); if (!b || z < 1.2) continue; g.save(); g.translate(a, py(z)); g.scale(-side, 1); g.drawImage(dawn > .5 ? b : bits['nw' + i * 3 % 4], -h / 2, -h * .95, h * 1.02, h); g.restore(); } };
    const run = (ms) => { const dt = Math.min(.05, (ms - last) / 1000 || .016); last = ms; const y = scrollY, push = Math.min(5, Math.abs(y - lastY) / dt / 700); lastY = y; v += ((still ? push : 1 + push) - v) * (1 - Math.exp(-dt * 4)); const kk = cl((H - gate.getBoundingClientRect().top) / gate.offsetHeight); dist += dt * v * 5.2 * (1 - cl((kk - .48) / .2)); ph += dt * (still ? v * 8 : 9 + v * 3.4);
      const r = gate.getBoundingClientRect(), k = cl((H - r.top) / (r.height)), small = W < 800; dawn = cl((k - .05) / .35); let tx = W / 2;
      if (!small && k <= .12 && y > H * .55) { const near = posts.find((p) => { const b = p.getBoundingClientRect(); return b.bottom > H * .52 && b.top < H * 1.02; }); if (near) { const b = near.getBoundingClientRect(); tx = b.left + b.width / 2 < W / 2 ? W * .765 : W * .235; } }
      x += (tx - x) * (1 - Math.exp(-dt * 3.4)); const lean = Math.max(-9, Math.min(9, (tx - x) / W * 60)), out = cl((k - .62) / .34), base = small ? Math.min(W * .74, H * .4) : Math.min(H * .56, W * .36), z = base * (1 + out * out * 3.4), hop = Math.abs(Math.sin(ph / 2)) * 15;
      if (document.hidden) { if (!still) requestAnimationFrame(run); return; } paint();
      const show = cl((k - .2) / .08); if (show && bits.toll) { const zt = 1.5 + cl((k - .24) / .7) * 9, w = 5.2 / zt * W * (small ? .5 : .32), h = w * .4; g.globalAlpha = show; g.drawImage(bits.toll, W / 2 - w / 2, py(zt) - h * .955, w, h); g.globalAlpha = 1; }
      const come = cl((k - .5) / .3); if (come) [[1, -1.05, 4.6], [3, .95, 3.7], [0, -.62, 3], [2, .34, 2.5]].forEach(([n, X, zz], i) => { const b = bits['w' + n], c = cl(come * 1.7 - i * .2), h = .66 / zz * H * .62; if (!b || !c) return; g.save(); g.globalAlpha = cl(c * 6); g.translate(px(X + (X < 0 ? -1 : 1) * (1 - c) * 1.5, zz), py(zz)); if (X > 0) g.scale(-1, 1); g.drawImage(b, -h / 2, -h * .95 - (still ? 0 : Math.abs(Math.sin(ms / 260 + i)) * h * .03 * (1 - c)), h * 1.02, h); g.restore(); });
      if (out < 1 && bits.hd && bits.body) { const q = z / 400, u = (name, ty = 0, sy = 1) => { if (!bits[name]) return; g.save(); g.translate(0, ty); g.scale(1, sy); g.drawImage(bits[name], -200, -372, 400, 392); g.restore(); }, step = (n, p) => { const e = Math.max(0, Math.sin(ph + p)); u(n, -e * 44, 1 - e * .16); };
        g.save(); g.translate(x, H * (.945 + out * out * 2.3)); g.scale(q, q); g.fillStyle = 'rgba(0,0,0,.42)'; g.beginPath(); g.ellipse(0, 4, 138 * (1 - hop / 60), 13, 0, 0, TAU); g.fill();
        g.translate(0, -hop); g.rotate(lean * Math.PI / 180); step('c', 3.3); step('d', 4.1); u('body'); step('a', 0); step('b', .9);
        g.save(); g.translate(lean * 1.6, Math.sin(ph + .8) * 8); g.translate(0, -170); g.rotate((lean * .5 + Math.sin(ph / 2) * 2) * Math.PI / 180); g.translate(0, 170); u('hd'); const puff = (ms / 1500) % 1; if (!still) for (const s of [-1, 1]) for (const [a, r] of [[34, 15], [52, 10]]) { g.fillStyle = `rgba(255,255,255,${.34 * Math.sin(Math.PI * Math.sqrt(puff))})`; g.beginPath(); g.ellipse(s * (a + puff * 58), -110 - puff * 34, r * (.4 + puff * 1.4), r * (.25 + puff * .9), 0, 0, TAU); g.fill(); }
        g.restore(); g.restore(); }
      if (!still) requestAnimationFrame(run); };
    fit(); addEventListener('resize', () => { x = 0; fit(); if (still) run(performance.now()); }); if (still) addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); requestAnimationFrame(run);
  }

  // January 2025: press anybody in the windows and they say sorry. At the end the lock turns and the door opens.
  if (body.classList.contains('i-chapel')) {
    const god = document.querySelector('.god1'), exit = document.querySelector('.exit1'); let off = 0;
    document.querySelectorAll('.sup1').forEach((s) => s.addEventListener('click', () => { document.querySelectorAll('.cult1 .on').forEach((x) => x.classList.remove('on')); clearTimeout(off); s.classList.add('on'); off = setTimeout(() => { god.classList.add('on'); off = setTimeout(() => { s.classList.remove('on'); god.classList.remove('on'); }, 2600); }, 1100); }));
    const swing = () => { const r = exit.getBoundingClientRect(), k = Math.max(0, Math.min(1, -r.top / (r.height - innerHeight))); exit.style.setProperty('--turn', Math.min(1, k / .1)); const o = Math.max(0, Math.min(1, (k - .12) / .4)), u = Math.max(0, Math.min(1, (k - .46) / .54)); exit.style.setProperty('--up', u); exit.style.setProperty('--st', Math.sin(u * 34)); exit.style.setProperty('--open', o * o * (3 - 2 * o)); }; addEventListener('scroll', swing, { passive: true }); swing();
  }

  // June 2025: deer come up on both sides, more of them the further down; they lift their heads and turn to you.
  if (body.classList.contains('i-deer')) {
    const herd = document.querySelector('.herd6'), kinds = [...document.getElementById('deer6').content.children], walk = document.querySelector('.walk'), slab = document.querySelector('.posts'); let all = [], tall = 0, at = [innerWidth / 2, innerHeight / 2], busy6 = false;
    const seed = (n) => { const x = Math.sin(n * 127.1) * 43758.5; return x - Math.floor(x); };
    const graze = () => { tall = walk.offsetHeight; const side = (walk.offsetWidth - slab.offsetWidth) / 2; herd.replaceChildren(); all = []; if (side < 90) return;
      for (let y = 500, i = 0; y < tall - 160; i++) { const k = y / tall, s = Math.min(side * .86, 150 + 120 * seed(i + 3)) * (seed(i) > .85 ? .7 : 1), d = kinds[seed(i) > .85 ? 3 : Math.floor(seed(i + 9) * 2.99)].cloneNode(true), left = i % 2; d.setAttribute('class', left ? 'l' : 'r'); d.style.cssText = `--y:${y}px;--x:${seed(i + 5) * Math.max(0, side - s - 16) + 4}px;--w6:${s}px`; herd.append(d); all.push({ y: y + s * .4, neck: d.querySelector('.nk6'), left }); y += (620 - 470 * k) * (.6 + seed(i + 7) * .8); } look(); };
    const look = () => { busy6 = false; const top = walk.getBoundingClientRect().top; all.forEach((d) => { const y = d.y + top; if (y < -400 || y > innerHeight + 400) return; const near = Math.abs(y - at[1]) < innerHeight * .34; d.neck.style.setProperty('--n', near ? `${Math.max(-16, Math.min(14, (y - at[1]) * .05))}deg` : '-70deg'); }); };
    const ask6 = () => { if (!busy6) { busy6 = true; requestAnimationFrame(look); } };
    addEventListener('pointermove', (e) => { at = [e.clientX, e.clientY]; ask6(); const end = document.querySelector('.end6').getBoundingClientRect(); if (end.top < innerHeight) document.querySelectorAll('.eye6').forEach((o) => { const q = o.getBoundingClientRect(), dx = at[0] - q.left, dy = at[1] - q.top, l = Math.hypot(dx, dy) || 1; o.style.transform = `translate(${dx / l * 3 + 1.500}px,${dy / l * 3 + 1.500}px)`; }); }, { passive: true });
    addEventListener('scroll', ask6, { passive: true }); new ResizeObserver(() => { if (Math.abs(walk.offsetHeight - tall) > 4) graze(); }).observe(walk); graze();
  }

  // August 2025: the flaps turn until they find their character; the plane taxies round every post and only leaves at the end.
  if (body.classList.contains('i-boeing')) {
    const calm8 = matchMedia('(prefers-reduced-motion: reduce)').matches, pool8 = [...document.querySelectorAll('.rows8 b')].map((b) => b.textContent);
    const spin = (box) => { if (calm8) return; [...box.children].forEach((f, i) => { const b = f.firstChild, end = b.textContent; let n = 5 + i % 7 + Math.floor(i / 7) * 2; const step = () => { b.textContent = n-- > 0 ? pool8[Math.floor(Math.random() * pool8.length)] : end; f.classList.remove('go'); void f.offsetWidth; f.classList.add('go'); if (n >= 0) setTimeout(step, 85); }; step(); }); };
    document.querySelectorAll('.rows8 .flap8').forEach((f) => f.setAttribute('aria-hidden', 'true')); document.querySelector('.rows8').setAttribute('aria-label', pool8.join('')); document.querySelector('.rows8').setAttribute('role', 'text');
    spin(document.querySelector('.board8')); new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); spin(document.querySelector('.rows8')); } }, { threshold: .3 }).observe(document.querySelector('.rows8'));
    const apron = document.querySelector('.i-boeing .posts'), line = apron.querySelector('.taxi8'), ways = [...line.querySelectorAll('path')], strip = document.querySelector('.run8'), up = document.querySelector('.up8'); let table = [], long = 0, tall8 = 0;
    const lay = () => { const W = apron.offsetWidth, H = apron.offsetHeight; tall8 = H; line.setAttribute('width', W); line.setAttribute('height', H); const small = W < 800, cards = [...apron.querySelectorAll('.post')]; let d = `M${W / 2} -10`, px = W / 2, py = -10;
      const to = (x, y) => { const m = (y - py) / 2; d += `C${px} ${py + m} ${x} ${y - m} ${x} ${y}`; px = x; py = y; };
      if (small) { to(29, 120); d += `V${H - 160}`; py = H - 160; } else cards.forEach((c) => { const l = c.offsetLeft, r = W - l - c.offsetWidth, x = l > r ? l / 2 : W - r / 2, a = c.offsetTop + 10, b = c.offsetTop + c.offsetHeight - 10; to(x, Math.max(py + 30, a)); if (b > py) { d += `V${b}`; py = b; } });
      to(W / 2, H + 30); ways.forEach((w) => w.setAttribute('d', d)); long = ways[1].getTotalLength(); table = []; for (let i = 0; i <= 1400; i++) { const q = ways[1].getPointAtLength(long * i / 1400); table.push([q.x, q.y]); } fly(); };
    const fly = () => { busy8 = false; const top = apron.getBoundingClientRect().top, y = innerHeight * .52 - top, base = apron.offsetTop, W = apron.offsetWidth; if (y < tall8) { let a = 0, b = table.length - 1; while (b - a > 1) { const m = (a + b) >> 1; if (table[m][1] < y) a = m; else b = m; } const p = table[a], o = table[Math.max(0, a - 3)], q = table[Math.min(b + 3, table.length - 1)], turn8 = Math.atan2(q[0] - o[0], q[1] - o[1]) * -180 / Math.PI + 180; up.style.transform = `translate(${p[0]}px,${base + Math.max(0, p[1])}px) rotate(${turn8}deg)`; up.style.filter = ''; }
      else { const k = Math.min(1, (y - tall8) / (strip.offsetHeight * .62)), e = k * k; up.style.transform = `translate(${W / 2}px,${base + y + e * innerHeight * .75}px) rotate(180deg) scale(${1 + e * 2.200})`; up.style.filter = `drop-shadow(${-10 - e * 46}px ${-14 - e * 60}px ${e * 5}px rgba(20, 24, 27, ${.4 - e * .2}))`; } };
    let busy8 = false; const ask8 = () => { if (!busy8) { busy8 = true; requestAnimationFrame(fly); } }; addEventListener('scroll', ask8, { passive: true }); new ResizeObserver(() => lay()).observe(apron); lay();
  }

  // Pictures open large.
  const links = $$('a[data-lightbox]');
  if (links.length) {
    const v = document.createElement('dialog'); v.className = 'view'; v.setAttribute('aria-label', 'Picture');
    v.innerHTML = '<div class="stage"><img alt=""></div><button class="v-x">Close</button><button class="v-p" aria-label="Previous picture">←</button><button class="v-n" aria-label="Next picture">→</button>';
    body.append(v);
    const img = v.querySelector('img'); let set = [], i = 0;
    img.onload = () => img.classList.toggle('long', img.naturalHeight > img.naturalWidth * 2.4);
    const show = (k) => { i = (k + set.length) % set.length; img.src = set[i].href; img.alt = set[i].querySelector('img').alt; $$('.v-p,.v-n', v).forEach((b) => b.hidden = set.length < 2); };
    links.forEach((a) => a.addEventListener('click', (e) => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); set = links.filter((x) => x.dataset.lightbox === a.dataset.lightbox); show(set.indexOf(a)); v.showModal(); }));
    v.addEventListener('click', (e) => { if (e.target.matches('.v-p')) show(i - 1); else if (e.target.matches('.v-n')) show(i + 1); else if (e.target !== img) v.close(); });
    v.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') show(i - 1); if (e.key === 'ArrowRight') show(i + 1); });
  }

  // The small drawings only move while they can be seen.
  const seen = new IntersectionObserver((all) => all.forEach((x) => x.target.classList.toggle('off', !x.isIntersecting)), { rootMargin: '40px' });
  $$('.decor').forEach((d) => { d.classList.add('off'); seen.observe(d); });
  // September 2026: the loose panel, the pretty pliers, and every card and window set straight as it is reached.
  if (body.classList.contains('i-screw') && !still) {
    body.classList.add('can14');
    const hero = document.querySelector('.hero14'), hand = hero.querySelector('.hand14'), wait = (ms) => new Promise((r) => setTimeout(r, ms)), jobs = []; let busy = false;
    const go = (x, y, a) => { hand.style.transform = `translate(${(x - hand.clientWidth / 2).toFixed(1)}px,${y.toFixed(1)}px) rotate(${a}deg)`; };
    const rest = () => go(hero.clientWidth * (innerWidth > 800 ? .74 : .68), hero.clientHeight * (innerWidth > 800 ? .53 : .75), -6);
    const spot = (plate, k) => { let x = plate.offsetLeft, y = plate.offsetTop; for (let o = plate.offsetParent; o && o !== hero; o = o.offsetParent) { x += o.offsetLeft; y += o.offsetTop; } const w = plate.offsetWidth; return [x + w * (k % 2 ? .905 : .095), y + w * (k > 1 ? .905 : .095)]; };
    const work = async () => {
      if (busy) return; busy = true;
      while (jobs.length) {
        const [plate, k] = jobs.shift(), [x, y] = spot(plate, k), screw = plate.querySelector(`.s${k}`);
        hand.classList.add('open'); if (plate.classList.contains('hangs')) { const w = plate.offsetWidth; go(x - w * .24, y + w * .3, -3); await wait(950); }
        plate.style.animation = 'none'; plate.getBoundingClientRect(); plate.classList.remove('hangs', 'slip'); go(x, y, k % 2 ? 4 : -10); await wait(850); hand.classList.remove('open'); await wait(250);
        hand.classList.add('turning'); screw.style.transition = 'transform 1.8s linear'; screw.classList.remove('out'); await wait(1880); hand.classList.remove('turning'); screw.style.transition = ''; plate.style.animation = ''; hand.classList.add('open'); await wait(200);
      }
      hand.classList.remove('open'); rest(); busy = false;
    };
    rest(); addEventListener('resize', () => { if (!busy) rest(); });
    setTimeout(() => { jobs.push([hero.querySelector('.hangs'), 1]); work(); }, 1700);
    hero.addEventListener('click', (e) => {
      const s = e.target.closest('button'); if (!s || s.classList.contains('out')) return; const plate = s.parentElement, k = +s.className[1]; if (plate.classList.contains('hangs')) return;
      s.classList.add('out'); plate.style.setProperty('--ho', `${k % 2 ? 9.5 : 90.5}% ${k > 1 ? 9.5 : 90.5}%`); plate.style.setProperty('--q', `${k === 1 || k === 2 ? 5 : -5}deg`); plate.classList.add('slip'); jobs.push([plate, k]); setTimeout(work, 700);
    });
    const cards = $$('.post'); cards.forEach((c) => { if (c.getBoundingClientRect().top > innerHeight * .9) c.classList.add('loose'); });
    const fix = new IntersectionObserver((list) => list.forEach((x) => { if (x.isIntersecting || x.boundingClientRect.top < 0) { x.target.classList.remove('loose'); fix.unobserve(x.target); } }), { rootMargin: '0px 0px -22% 0px' }); cards.forEach((c) => fix.observe(c));
    body.addEventListener('click', (e) => { const i = e.target.closest('.cr14 i'); if (!i) return; const c = i.closest('.post'), k = +i.className[1]; c.querySelectorAll('.cr14 i').forEach((s) => s.classList.remove('out')); i.classList.add('out'); c.style.setProperty('--o', ['100% 100%', '0 100%', '100% 0', '0 0'][k]); c.style.setProperty('--t', `${(k === 0 || k === 3 ? -1 : 1) * Math.abs(parseFloat(c.style.getPropertyValue('--t')))}deg`); c.classList.add('loose'); c.getBoundingClientRect(); setTimeout(() => c.classList.remove('loose'), 700); });
    const shop = document.querySelector('.shop14'), gale = document.querySelector('.storm14'); shop.classList.add('messy'); gale.classList.add('blown', 'flap');
    const once = (el, f) => { const o = new IntersectionObserver(([x]) => { if (x.isIntersecting) { o.disconnect(); f(); } }, { threshold: .6 }); o.observe(el); };
    once(shop, () => setTimeout(() => shop.classList.remove('messy'), 1100)); once(gale, () => setTimeout(() => gale.classList.remove('blown', 'flap'), 2600));
    shop.addEventListener('click', () => { shop.classList.add('messy'); shop.getBoundingClientRect(); setTimeout(() => shop.classList.remove('messy'), 500); });
  }
  if (body.classList.contains('i-screw')) { const ride = new IntersectionObserver((list) => list.forEach((x) => x.target.classList.toggle('off', !x.isIntersecting)), { rootMargin: '80px' }); $$('.run14').forEach((r) => { r.classList.add('off'); ride.observe(r); }); }

  // The wall under the shelf: the question by day, the dark coming, a walk along the wall, and the answer under the light.
  const street = document.querySelector('.street');
  if (street) {
    const walk = street.parentElement, road = street.firstElementChild, noon = road.querySelector('.noon'), clamp = (x) => Math.max(0, Math.min(1, x)), soft = (x) => { x = clamp(x); return x * x * (3 - 2 * x); }; let due = 0;
    const go = () => {
      due = 0; const H = street.clientHeight, r = walk.getBoundingClientRect(), top = (innerHeight - H) / 2; if (r.top > innerHeight * 1.2 || r.bottom < 0) return;
      const p = clamp((top - r.top) / (r.height - H)), k = soft((p - .42) / .36), dusk = (p - .16) / .3;
      road.style.transform = `translate3d(${(street.clientWidth / 2 - (3.068 + (.9586 - 3.068) * k) * H).toFixed(1)}px,0,0)`;
      noon.style.setProperty('--sun', soft(dusk * 1.7).toFixed(3)); noon.style.setProperty('--dark', (soft(dusk * 1.25 - .25) * .94).toFixed(3)); noon.style.setProperty('--shade', `${(clamp(dusk) * 900).toFixed(0)}px`);
      if (r.top < innerHeight * .45) street.classList.add('ask'); if (p > .74) street.classList.add('lit');
    };
    const ask = () => { due = due || requestAnimationFrame(go); }; addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); go(); ask();
  }
})();
