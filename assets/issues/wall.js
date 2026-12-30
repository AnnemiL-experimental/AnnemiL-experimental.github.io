(() => {
  const $$ = (s, r = document) => [...r.querySelectorAll(s)], $ = (s) => document.querySelector(s);

  // The shelf: point at a spine and that issue comes out. By touch, the first tap pulls it out and the second opens it.
  const books = $$('.bk');
  if (books.length) {
    const small = matchMedia('(max-width: 1000px)'); let wait, touch = false; const row = (b) => $$('.' + (b.closest('.up') ? 'up' : 'down') + ' .bk');
    const out = (b) => { (small.matches ? $$('.bk', b.closest('.yr')) : row(b)).forEach((x) => x.classList.toggle('on', x === b)); };
    const lay = () => { const ends = ['up', 'down'].map((k) => $$(`.${k} .bk`).pop()); books.forEach((x) => x.classList.toggle('on', ends.includes(x))); if (small.matches) $$('.yr').forEach((y) => { const bs = $$('.bk', y); if (bs.length) out(bs.reduce((a, c) => +getComputedStyle(c).getPropertyValue('--n') > +getComputedStyle(a).getPropertyValue('--n') ? c : a)); }); };
    lay(); small.addEventListener('change', lay);
    addEventListener('pointerdown', (e) => { touch = e.pointerType !== 'mouse'; }, true);
    books.forEach((b) => {
      b.addEventListener('pointerenter', (e) => { if (e.pointerType !== 'mouse') return; clearTimeout(wait); wait = setTimeout(() => out(b), 90); });
      b.addEventListener('pointerleave', () => clearTimeout(wait));
      b.addEventListener('focusin', () => { if (!touch) out(b); });
      b.addEventListener('click', (e) => { if (touch && !b.classList.contains('on')) { e.preventDefault(); out(b); } });
    });
  }

  // Everything.
  const chart = $('.chart'); if (!chart) return;
  const sky = $('.chart .sky'), dots = $('.dots'), pin = $('.pin'), peek = $('.peek'), sift = $('.sift'), box = $('.sift input'), tally = $('.sift p');
  if (sky.classList.contains('adrift')) {
    $$('a:not(.peek)', sky).forEach((d) => {
      const f = document.querySelector(d.getAttribute('href'));
      const tell = () => { const r = sky.getBoundingClientRect(), a = d.getBoundingClientRect(), x = a.left - r.left + 22, y = a.top - r.top + 22, s = f.textContent.trim().replace(/\s+/g, ' '); peek.textContent = s.length > 60 ? s.slice(0, 60) + '…' : s; peek.hidden = false; peek.style.left = Math.max(8, Math.min(r.width - peek.offsetWidth - 8, x - peek.offsetWidth / 2)) + 'px'; peek.style.top = (y > r.height / 2 ? y - peek.offsetHeight - 18 : y + 18) + 'px'; };
      d.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') tell(); }); d.addEventListener('focus', () => { if (d.matches(':focus-visible')) tell(); });
      ['pointerleave', 'blur'].forEach((n) => d.addEventListener(n, () => { peek.hidden = true; }));
    });
    return;
  }
  const from = Date.parse(chart.dataset.from), span = +chart.dataset.span;
  const place = (t) => ({ x: (Date.parse(t.slice(0, 10)) - from) / 864e5, y: t.length > 10 ? ((+t.slice(11, 13) + 18) % 24) * 60 + +t.slice(14, 16) : null });
  let near = null;
  const hide = () => { near = null; peek.hidden = true; pin.classList.remove('on'); };
  // A page read in full: its dots lead to the pieces further down.
  const all = !sift ? $$('.piece').map((el) => { const t = el.querySelector('time'), w = el.querySelector('.words'); return { ...place(t.getAttribute('datetime')), on: true, year: t.getAttribute('datetime').slice(0, 4), t, a: { href: '#' + el.id }, get s() { const s = (w ? w.textContent.trim().replace(/\s+/g, ' ') : el.querySelector('video') ? 'Video' : 'Picture'); return { textContent: s.length > 60 ? s.slice(0, 60) + '…' : s, lang: w ? w.lang : 'en' }; } }; }) : $$('.list li').map((li, i) => {
    const t = li.querySelector('time').getAttribute('datetime'), s = li.querySelector('span');
    return { li, i, s, plain: s.innerHTML, kind: li.dataset.k, year: t.slice(0, 4), t: li.querySelector('time'), a: li.querySelector('a'), ...place(t), on: true };
  });
  const find = (e) => {
    const r = sky.getBoundingClientRect(), mx = e.clientX - r.left, my = e.clientY - r.top; let best = 900, got = null;
    all.forEach((p) => { if (!p.on || p.y === null) return; const dx = p.x / span * r.width - mx, dy = p.y / 1440 * r.height - my, d = dx * dx + dy * dy; if (d < best) { best = d; got = p; } });
    if (got === near) return; if (!got) return hide();
    near = got; const x = got.x / span * r.width, y = got.y / 1440 * r.height;
    pin.classList.add('on'); pin.firstElementChild.setAttribute('transform', `translate(${x} ${y})`);
    const t = document.createElement('time'); t.textContent = `${got.t.textContent.replace(/ (?=\d\d:)/, ` ${got.year}, `)}`;
    const s = document.createElement('span'); s.textContent = got.s.textContent; s.lang = got.s.lang; peek.replaceChildren(t, s); peek.href = got.a.href; peek.hidden = false;
    peek.style.left = Math.max(8, Math.min(r.width - peek.offsetWidth - 8, x - peek.offsetWidth / 2)) + 'px';
    peek.style.top = (y > r.height / 2 ? y - peek.offsetHeight - 16 : y + 16) + 'px';
  };
  sky.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { peek.classList.remove('tap'); find(e); } });
  sky.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') hide(); });
  sky.addEventListener('click', (e) => { if (e.target.closest('.peek')) return; if (e.pointerType === 'mouse') { if (near) location.href = near.a.href; } else { peek.classList.add('tap'); find(e); } });

  if (!sift) return;

  const full = $('.full');
  const hits = ['day', 'night'].map((k) => { const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('class', k + ' hit'); dots.append(p); return p; });
  let texts = null, asked = null, kind = '', year = '';
  const load = () => asked || (asked = fetch(sift.dataset.text).then((r) => r.json()).then((t) => { texts = t; }).catch(() => { asked = null; }));
  const esc = (s) => s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  const show = () => {
    const q = box.value.trim().toLowerCase(), d = ['', '']; let n = 0;
    all.forEach((p) => {
      const t = q ? (texts ? p.s.textContent + '\n' + texts[p.i] : p.s.textContent) : '';
      p.on = (!kind || p.kind === kind) && (!year || p.year === year) && (!q || (texts ? texts[p.i] + '\n' + p.a.textContent : t).toLowerCase().includes(q));
      p.li.hidden = !p.on;
      let html = p.plain;
      if (p.on && q && texts) { const w = texts[p.i], at = w.toLowerCase().indexOf(q); if (at >= 0) { const a = Math.max(0, at - 14); html = (a ? '…' : '') + esc(w.slice(a, at)) + '<mark>' + esc(w.slice(at, at + q.length)) + '</mark>' + esc(w.slice(at + q.length, at + q.length + 60)); } }
      if (p.s.innerHTML !== html) p.s.innerHTML = html;
      if (p.on) { n++; if (p.y !== null) d[+(p.y >= 690)] += `M${p.x} ${p.y}h0`; }
    });
    const some = !!(q || kind || year); chart.classList.toggle('sifted', some); hits.forEach((p, i) => p.setAttribute('d', some ? d[i] : ''));
    $$('.y').forEach((y) => { y.hidden = !y.querySelector('li:not([hidden])'); });
    tally.textContent = n ? `${n.toLocaleString('en')} ${n === 1 ? 'piece' : 'pieces'}` : 'Nothing found'; $('.any').disabled = !n;
    $$('[data-kind]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.kind === kind)); $$('[data-year]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.year === year));
    const u = new URLSearchParams(); if (kind) u.set('kind', kind); if (year) u.set('year', year); if (q) u.set('q', box.value.trim());
    history.replaceState(null, '', location.pathname + (u.size ? '?' + u : '')); hide();
    const whole = !q && (kind ? !year && kind !== 'thought' && kind : year); full.hidden = !whole; if (whole) full.href = `/marginalia/${whole}/`;
  };
  sift.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.classList.contains('any')) { const l = all.filter((p) => p.on); if (l.length) location.href = l[Math.floor(Math.random() * l.length)].a.href; return; }
    if (b.dataset.kind) kind = kind === b.dataset.kind ? '' : b.dataset.kind; else year = year === b.dataset.year ? '' : b.dataset.year;
    show();
  });
  let typing; box.addEventListener('focus', load);
  box.addEventListener('input', () => { clearTimeout(typing); typing = setTimeout(() => { show(); if (!texts) load().then(show); }, 140); });

  const u = new URLSearchParams(location.search); kind = u.get('kind') || ''; year = u.get('year') || ''; box.value = u.get('q') || '';
  if (kind || year || box.value) { show(); if (box.value) load().then(show); }
})();
