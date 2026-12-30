// 重新拼湊: the plate breaks when the page opens; further down the pieces come round the right way, and at the end they go back.
(() => {
  const top = document.querySelector('.break9'), end = document.querySelector('.mend9'); if (!top) return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, bits = [...document.querySelectorAll('.with9 .bit9')], back = [...end.querySelectorAll('.bit9')], still = end.querySelector('.stick9');
  setTimeout(() => top.classList.add('broken'), calm ? 0 : 1100); let on = 0;
  const clamp = (t) => Math.max(0, Math.min(1, t)), ease = (t) => t * t * (3 - 2 * t);
  const step = () => { on = 0; const H = innerHeight;
    if (!calm) bits.forEach((b) => { const r = b.parentNode.getBoundingClientRect(); if (r.bottom < -80 || r.top > H + 80) return; b.style.setProperty('--k', (1 - ease(clamp((H - r.top) / (H * .62)))).toFixed(3)); });
    const r = end.getBoundingClientRect(); if (r.top < H && r.bottom > 0) { const t = calm ? 1 : clamp((H * .35 - r.top) / (r.height - H * .9)), n = back.length; back.forEach((b, i) => b.style.setProperty('--k', (1 - ease(clamp((t * 1.5 - i / n * .5) / 1))).toFixed(3))); } };
  const ask = () => { if (!on) { on = 1; requestAnimationFrame(step); } };
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); step();
})();
