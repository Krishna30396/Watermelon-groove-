// The map starts full screen with every marker. The scroll shrinks it into the slot on the right, then the markers leave: Saturday first, then Sunday.
const near = document.querySelector('.near'), stage = near.querySelector('.stick'), slot = near.querySelector('.slot'), ground = near.querySelector('.ground2'), marks = [...near.querySelectorAll('.mk')], moves = document.documentElement.classList.contains('motion');
const FROM = .12, TO = .44, SAT = .60, SUN = .74, ease = v => { const t = Math.min(1, Math.max(0, v)); return t * t * t * (t * (6 * t - 15) + 10); };
const set = d => { if (near.dataset.day === String(d)) return; near.dataset.day = d; marks.forEach(m => m.classList.toggle('gone', d < 0 || d === 1 && m.dataset.sat !== '1' || d === 2 && m.dataset.sun !== '1')); };
let queued = false; const ask = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
const paint = () => { queued = false; const r = near.getBoundingClientRect(), vh = innerHeight; if (r.top > vh || r.bottom < 0) return;
  const W = stage.clientWidth, H = stage.clientHeight, p = -r.top / (r.height - H), t = ease((p - FROM) / (TO - FROM)), L = slot.offsetLeft, T = slot.offsetTop, w = slot.offsetWidth, h = slot.offsetHeight, R = ground.offsetWidth / ground.offsetHeight;
  const small = Math.max(w, h * R) / ground.offsetWidth, v = (k, x) => near.style.setProperty(k, x);
  v('--l', L * t + 'px'); v('--t', T * t + 'px'); v('--r2', (W - L - w) * t + 'px'); v('--b', (H - T - h) * t + 'px'); v('--rad', 28 * t + 'px'); v('--gx', (L + w / 2 - W / 2) * t + 'px'); v('--gy', (T + h / 2 - H / 2) * t + 'px'); v('--gs', 1 + (small - 1) * t);
  near.classList.toggle('side', t > .9); set(r.top > vh * .55 ? -1 : p < SAT ? 0 : p < SUN ? 1 : 2); };
if (moves) { set(-1); addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); ask(); } else set(2);
