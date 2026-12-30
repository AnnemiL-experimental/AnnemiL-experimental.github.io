// Say anything into the machine. It keeps nothing and sends nothing; it only knows one sentence.
(() => {
  const f = document.querySelector('.say6'); if (!f) return;
  const box = f.querySelector('input'), slot = f.querySelector('.slot6'), still = matchMedia('(prefers-reduced-motion: reduce)').matches; let n = 0;
  f.addEventListener('submit', (e) => {
    e.preventDefault(); const said = box.value.trim(); if (!said) { box.focus(); return; }
    box.value = '';
    if (!still) [...said].slice(0, 24).forEach((ch, i) => { const s = document.createElement('i'); s.className = 'fly6'; s.textContent = ch; s.style.cssText = `--l:${6 + (i * 4.1) % 78}%;--w:${i * 45}ms;--r:${(i * 67) % 90 - 45}deg`; f.append(s); s.addEventListener('animationend', () => s.remove()); });
    f.classList.remove('run6'); void f.offsetWidth; f.classList.add('run6');
    setTimeout(() => { const p = document.createElement('p'); p.lang = 'zh'; p.textContent = '我想你了'; p.style.setProperty('--r', `${(n++ * 37) % 9 - 4}deg`); slot.append(p); while (slot.children.length > 4) slot.firstChild.remove(); }, still ? 0 : 900);
  });
})();
