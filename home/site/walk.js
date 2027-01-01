// A walk through the visit: the scroll picks the step, and the picture, words and colour change by themselves. The bars show the way and can be pressed
const pin = document.querySelector('.tour .pin'), stage = pin.querySelector('.stage'), items = [...stage.querySelectorAll('li')], bars = [...stage.querySelectorAll('.bars button')], N = items.length;
if (document.documentElement.classList.contains('motion')) { let queued = false;
  const paint = () => { queued = false; const r = pin.getBoundingClientRect(), vh = innerHeight; if (r.top > vh || r.bottom < 0) return;
    const at = Math.min(N - .001, Math.max(0, -r.top / (r.height - pin.firstElementChild.offsetHeight) * N)), n = Math.floor(at);
    bars.forEach((b, i) => b.style.setProperty('--f', Math.min(1, Math.max(0, at - i)).toFixed(3)));
    if (stage.dataset.step !== String(n + 1)) stage.dataset.step = n + 1;
    items.forEach((x, i) => { x.classList.toggle('on', i === n); x.classList.toggle('past', i < n); }); bars.forEach((b, i) => b.toggleAttribute('aria-current', i === n)); };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
  bars.forEach((b, i) => b.addEventListener('click', () => { const r = pin.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + (r.height - pin.firstElementChild.offsetHeight) * (i + .35) / N, behavior: 'smooth' }); }));
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); items[0].classList.add('on'); paint(); }
