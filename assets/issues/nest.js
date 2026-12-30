// 開始築巢: as you read, the magpie comes down for the small thing beside each post and works it into the nest.
(() => {
  const tree = document.querySelector('.tree10'); if (!tree) return;
  const box = tree.parentElement, fly = document.querySelector('.fly10'), beak = fly.querySelector('.beak10'), land = tree.querySelector('.land10'), sit = tree.querySelector('.sit10'), field = document.querySelector('.field10');
  const lay = [...tree.querySelectorAll('.lay10')], tok = [...document.querySelectorAll('.tok10')], calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const small = matchMedia('(max-width: 1100px), (max-aspect-ratio: 1/1)');
  let have = 0, trip = null, raf = 0;
  const show = () => { lay.forEach((g) => g.classList.toggle('on', +g.dataset.k < have)); tok.forEach((t, i) => t.classList.toggle('gone', i < have || (trip && trip.k === i && trip.got))); box.classList.toggle('deep', have > 8); box.style.setProperty('--g', Math.max(0, (have - 7) / (tok.length - 7))); const v = have / tok.length; sit.setAttribute('transform', `translate(${(60 + 104 * v).toFixed(0)} ${(98 - 162 * v).toFixed(0)})`); };
  const want = () => { const line = innerHeight * (small.matches ? .8 : .62); let n = 0; for (const t of tok) if (t.getBoundingClientRect().top < line) n++; return n; };
  const at = (e) => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
  const ease = (t) => t < .5 ? 2 * t * t : 1 - 2 * (1 - t) * (1 - t);
  const pose = (x, y, dir) => { const s = tree.getScreenCTM().a * .86; fly.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${(s * dir).toFixed(3)},${s.toFixed(3)}) translate(-150px,-230px)`; };
  const step = (now) => {
    raf = 0; if (!trip) return; const t = (now - trip.t0) / 1000, home = at(land), s = tree.getScreenCTM().a * .86, th = at(tok[trip.k]), out = trip.out, back = 1.05;
    // the beak, not the feet, has to reach the thing
    const there = [th[0] + 132 * s, th[1] + 70 * s], from = [th[0] - 132 * s, th[1] + 70 * s];
    if (t < out) { const k = ease(t / out); pose(home[0] + (there[0] - home[0]) * k, home[1] + (there[1] - home[1]) * k - Math.sin(Math.PI * k) * 90 * s, 1); }
    else if (t < out + back) { if (!trip.got) { trip.got = true; beak.innerHTML = tok[trip.k].innerHTML; show(); trip.from = from; } const k = ease((t - out) / back), a = trip.from; pose(a[0] + (home[0] - a[0]) * k, a[1] + (home[1] - a[1]) * k - Math.sin(Math.PI * k) * 130 * s, -1); }
    else { have = Math.max(have, trip.k + 1); trip = null; beak.innerHTML = ''; box.classList.remove('away'); fly.classList.remove('on'); show(); look(); return; }
    raf = requestAnimationFrame(step);
  };
  const look = () => {
    const n = want();
    field.classList.toggle('done10', document.querySelector('.last10').getBoundingClientRect().top < innerHeight * (small.matches ? .85 : .55));
    if (n < have) { have = n; show(); return; }
    if (trip || n === have) return;
    if (calm) { have = n; show(); return; }
    if (n - have > 1) have = n - 1;
    trip = { k: n - 1, t0: performance.now(), out: .8, got: false }; pose(...at(land), 1); show(); box.classList.add('away'); fly.classList.add('on'); if (!raf) raf = requestAnimationFrame(step);
  };
  let tick = 0; addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(() => { tick = 0; look(); }); }, { passive: true });
  new IntersectionObserver((e) => box.classList.toggle('still10', !e[0].isIntersecting)).observe(box);
  have = Math.max(0, want()); show(); addEventListener('resize', look);
})();
