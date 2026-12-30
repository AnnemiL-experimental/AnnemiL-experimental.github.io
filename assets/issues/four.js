// 凌晨四点: only what is on the screen moves.
(() => { const seen = new IntersectionObserver((all) => all.forEach((e) => e.target.classList.toggle('on8', e.isIntersecting)), { rootMargin: '40px' }); document.querySelectorAll('.i-four .hero8, .i-four .booths8, .i-four .last8').forEach((r) => seen.observe(r)); })();
