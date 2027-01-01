// The map on the home page. Scrolling only moves the map: it arrives, fills the screen, then glides into the slot on the right.
// Once it is there, the story plays by itself: offices pop in, those with no weekend hours leave, ours stays. About 4.7 seconds, so no pause button is needed (WCAG 2.2.2).
const near = document.querySelector('.near'), stage = near.querySelector('.stick'), slot = near.querySelector('.slot'), ground = near.querySelector('.ground2'), marks = [...near.querySelectorAll('.mk')];
const FROM = .1, TO = .6, clamp = v => Math.min(1, Math.max(0, v)), ease = v => { const t = clamp(v); return t * t * t * (t * (6 * t - 15) + 10); };
const STORY = [
  [0, () => step(1)], [150, () => show(() => true)],                // "Dentists near you." All 45 are in place by 1.3 s
  [2300, () => step(2)], [2900, () => show(m => m.dataset.sat === '1')],  // "But on the weekend?" Saturday
  [3400, () => show(m => m.dataset.sun === '1')],                   // Sunday
  [3900, () => step(3)],                                            // ours, the address, the hours and the booking button
  [4700, () => hold(false)]];
// Until the story is over, the page simply ends at the map: the footer is put away, so nobody can scroll past it. No scroll is blocked, so
// the wheel, touch, keys and scrolling back up all work as usual. Links that lead to the footer skip the hold.
const html = document.documentElement; let done = false, skip = location.hash === '#when';
const hold = yes => { if (!yes) done = true; html.classList.toggle('hold', yes && !skip); };
let timers = [], on = false;
const step = n => { near.dataset.step = n; }, show = f => marks.forEach(m => m.classList.toggle('gone', !f(m)));
const stop = () => { timers.forEach(clearTimeout); timers = []; };
const play = () => { on = true; stop(); timers = STORY.map(([ms, f]) => setTimeout(f, ms)); };
const reset = () => { on = false; done = false; stop(); step(0); show(() => false); };
const finish = () => { on = true; stop(); hold(false); show(m => m.dataset.sun === '1'); step(3); };

// Runs inside the scroll event, so before anything is drawn: even the End key or a hard flick stops at the map
const guard = () => { if (done || skip) return; const r = near.getBoundingClientRect(); html.classList.toggle('hold', r.top < innerHeight * 2);
  if (r.bottom < innerHeight - 1) scrollTo({ top: scrollY + r.bottom - innerHeight, behavior: 'instant' }); };
let now = null, last = 0, queued = false;
const ask = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
const paint = time => { queued = false; const r = near.getBoundingClientRect(), vh = innerHeight;
  if (r.top > vh) { now = null; if (on || near.dataset.step !== '0') reset(); return; }
  if (r.bottom < vh * .5 && !(done || skip)) { guard(); ask(); return; }
  if (r.bottom < vh * .5) { now = null; if (near.dataset.step !== '3') finish(); return; }
  const W = stage.clientWidth, H = stage.clientHeight, goal = clamp((-r.top / (r.height - H) - FROM) / (TO - FROM));
  // The map follows the scroll a touch behind it, so a mouse wheel's steps become one glide
  const gap = Math.min(250, time - last); last = time; now = now === null ? goal : now + (goal - now) * (1 - Math.exp(-gap / 110)); if (Math.abs(goal - now) < .0006) now = goal; else ask();
  const t = ease(now), e = clamp(r.top / vh), side = W * .05 * e, L = slot.offsetLeft, T = slot.offsetTop, w = slot.offsetWidth, h = slot.offsetHeight, R = ground.offsetWidth / ground.offsetHeight;
  const small = Math.max(w, h * R) / ground.offsetWidth, v = (k, x) => near.style.setProperty(k, x);
  v('--l', L * t + side + 'px'); v('--t', T * t + 'px'); v('--r2', (W - L - w) * t + side + 'px'); v('--b', (H - T - h) * t + 'px'); v('--rad', 28 * t + 46 * Math.min(1, e * 3) + 'px'); v('--gx', (L + w / 2 - W / 2) * t + 'px'); v('--gy', (T + h / 2 - H / 2) * t + 'px'); v('--gs', 1 + (small - 1) * t);
  v('--plate', e > 0 ? 0 : 1); near.classList.toggle('side', t > .9); if (t > .97 && !on) play(); else if (t < .5 && on) reset(); };
if (html.classList.contains('motion')) { reset();
  addEventListener('click', e => { if (e.target.closest?.('a[href="#when"],a[href="#book"]')) { skip = true; html.classList.remove('hold'); } }, true); addEventListener('scroll', () => { guard(); ask(); }, { passive: true }); guard(); addEventListener('resize', ask); ask(); }
