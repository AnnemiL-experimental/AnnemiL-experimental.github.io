// 还是农村好: the hour, the season and the moon follow the page.
(() => {
  const root = document.documentElement, posts = [...document.querySelectorAll('.up9')], first = posts[0], tree = document.getElementById('t1009-1931'), lit = document.querySelector('#lit9 path'), moon = document.querySelector('.moon9'), straw = document.querySelector('.land .straw9');
  const hands = ['lush9', 'rust9'].map((c) => [...document.querySelectorAll(`.${c} > g`)]), clamp = (x) => Math.max(0, Math.min(1, x)), soft = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
  const old = {}, set = (k, v) => { v = Math.round(v * 40) / 40; if (old[k] !== v) { old[k] = v; root.style.setProperty(k, v); } };
  let at = [], due = 0, H = 0, end = 1, was = -1;
  const measure = () => { H = innerHeight; at = posts.map((p) => { const r = p.querySelector('.say9').getBoundingClientRect(); return [r.top + r.height / 2 + scrollY, +p.dataset.moon]; }); end = at[at.length - 1][0]; go(); };
  const shape = (f) => { const w = 50 * Math.cos(2 * Math.PI * f), up = f < .5; // the northern sky: it fills from the right
    lit.setAttribute('d', `M0 -50A50 50 0 0 ${up ? 1 : 0} 0 50A${Math.abs(w).toFixed(1)} 50 0 0 ${up === w > 0 ? 0 : 1} 0 -50Z`); };
  const go = () => {
    due = 0; const y = scrollY + H * .42, a = at[0][0], t = at[posts.indexOf(tree)][0], p = clamp((y - a) / (end - a));
    set('--night', soft((scrollY + H * .5 - H * .45) / Math.max(1, a - H * .55))); set('--dawn', soft((y - end + H * .55) / (H * .95)));
    straw.style.opacity = (Math.round(20 *  soft((y - a) / (t - a) * 1.15 - .1)) / 20).toString(); const f = (y - a) / (t - a);
    hands[0].forEach((g, i) => { const o = 1 - clamp((f - .06 - i * .05) / .08); if (g.o !== o) { g.o = o; g.style.opacity = o; g.style.display = o ? '' : 'none'; } });
    hands[1].forEach((g, i) => { const o = 1 - clamp((f - .5 - i * .055) / .06); if (g.o !== o) { g.o = o; g.style.opacity = o; g.style.display = o ? '' : 'none'; } });
    root.classList.toggle('falling', f > .35 && f < 1); root.classList.toggle('stag', p > .3);
    let i = 0; while (i < at.length - 1 && at[i + 1][0] < y) i++; const n = at[Math.min(i + 1, at.length - 1)], c = at[i], u = n === c ? 0 : clamp((y - c[0]) / (n[0] - c[0]));
    let d = n[1] - c[1]; if (d < 0) d += 1; const m = Math.round(((c[1] + d * u) % 1) * 200) / 200; if (m !== was) { was = m; shape(m); }
    moon.style.transform = `translate3d(0, ${((1 - clamp((scrollY + H * .2) / (a * .9))) * H * (innerWidth < 800 ? .04 : .34)).toFixed(1)}px, 0)`;
  };
  const ask = () => { due = due || requestAnimationFrame(go); };
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', measure); addEventListener('load', measure); document.fonts && document.fonts.ready.then(measure); measure();
  const seen = new IntersectionObserver((all) => all.forEach((e) => e.isIntersecting && e.target.classList.add('in')), { rootMargin: '0px 0px -34% 0px' }); posts.forEach((p) => seen.observe(p));
})();
