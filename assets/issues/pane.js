// Windows come on as you reach them. An empty one can be switched off. The pillar will not stay straight. Don't pull the alarm.
(() => {
  const all = (q) => [...document.querySelectorAll(q)], bays = all('.bay16');
  if ('IntersectionObserver' in window) {
    document.documentElement.classList.add('js16');
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('on16'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -6% 0px' });
    bays.forEach((b) => io.observe(b));
  }
  all('.wall0 s, .none').forEach((w) => w.addEventListener('click', () => w.classList.toggle('off16')));
  const post = document.querySelector('.lean16 button'); let t = 0;
  post.addEventListener('click', () => { post.classList.toggle('up'); clearTimeout(t); if (post.classList.contains('up')) t = setTimeout(() => post.classList.remove('up'), 3200); });
  const alarm = document.querySelector('.alarm16');
  alarm.addEventListener('click', () => {
    if (alarm.classList.contains('down')) return;
    alarm.classList.add('down'); const s = document.createElement('div'); s.className = 'siren16'; document.body.append(s);
    setTimeout(() => { s.remove(); alarm.classList.remove('down'); }, 6700);
  });
})();
