// Films on the second home page. The crown scan plays by itself (a pack of pictures drawn on a canvas); the others play once when their screen arrives.
// Everything loads only when it is near. Without motion the still pictures stay.
const moving = document.documentElement.classList.contains('motion');
const near = (e, f, margin = '120% 0px') => new IntersectionObserver((x, o) => { if (x.some(i => i.isIntersecting)) { o.disconnect(); f(); } }, { rootMargin: margin }).observe(e);
const tall = matchMedia('(max-width:800px),(max-aspect-ratio:1/1)').matches;

class Roll { // one pack of frames; draws between two frames, so a slow scroll stays smooth
  constructor(c) { this.c = c; this.x = c.getContext('2d'); this.pics = []; this.at = 0; this.z = tall ? 1 : +c.dataset.zoom || 1; this.px = tall ? .5 : +(c.dataset.x ?? .5); near(c.closest('section'), () => this.load()); }
  async load() { try { const b = await (await fetch(`slides/${this.c.dataset.pack}-${tall ? 'phone' : 'wide'}.bin`)).arrayBuffer(), v = new DataView(b), n = v.getUint32(0, true); let o = 4 + n * 4;
      const blobs = Array.from({ length: n }, (_, i) => { const s = v.getUint32(4 + i * 4, true), z = new Blob([new Uint8Array(b, o, s)], { type: 'image/webp' }); o += s; return z; });
      const size = Math.min(1280, Math.max(900, innerWidth)); this.n = n;
      for (let i = 0; i < n; i += 6) { await Promise.all(blobs.slice(i, i + 6).map(async (z, k) => { this.pics[i + k] = await createImageBitmap(z, tall ? {} : { resizeWidth: size, resizeQuality: 'high' }); })); this.draw(this.at); }
    } catch { /* the still or plain colour stays */ } }
  draw(f) { this.at = f; if (!this.n) return; const c = this.c, W = c.clientWidth, H = c.clientHeight, D = Math.min(devicePixelRatio || 1, 1.5); if (!W) return;
    const w = Math.round(W * D), h = Math.round(H * D); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    const i = Math.min(this.n - 1, Math.floor(f)), pick = k => { while (k >= 0 && !this.pics[k]) k--; return this.pics[k]; }, put = (p, a) => { const s = Math.max(w * this.z / p.width, h / p.height); this.x.globalAlpha = a; this.x.drawImage(p, (w - p.width * s) * this.px, (h - p.height * s) * .55, p.width * s, p.height * s); };
    const a = pick(i), b = this.pics[i + 1]; if (!a) return; put(a, 1); if (b && f > i && !('sharp' in c.dataset)) put(b, f - i); c.classList.add('ok'); }
}

if (moving) {
  // What brings you in: plays by itself once each time the screen arrives. A name under the pointer or in focus holds the film at its part
  { const box = document.querySelector('.sl-in'), C = new Roll(box.querySelector('canvas')), names = [...box.querySelectorAll('li')], knob = box.querySelector('.sl-pause'), LONG = 13000;
    let p = 0, here = false, paused = false, hold = -1, then = 0, live = false;
    const show = () => { C.draw(p * 60); const i = hold >= 0 ? hold : Math.min(3, Math.floor(p * 4)); names.forEach((x, k) => x.classList.toggle('on', k === i)); };
    const say = () => { const rest = paused || p >= 1; knob.classList.toggle('off', rest); knob.setAttribute('aria-label', rest ? 'Play the film' : 'Pause the film'); };
    const tick = t => { const dt = Math.min(60, t - then); then = t; if (hold >= 0) { const goal = (hold + .7) / 4; p += (goal - p) * (1 - Math.exp(-dt / 260)); } else if (!paused) p = Math.min(1, p + dt / LONG); show();
      live = here && (hold >= 0 || (!paused && p < 1)); if (live) requestAnimationFrame(tick); else say(); };
    const wake = () => { say(); if (!live && here) { live = true; then = performance.now(); requestAnimationFrame(tick); } };
    knob.hidden = false; knob.addEventListener('click', () => { if (p >= 1) { p = 0; paused = false; } else paused = !paused; wake(); });
    names.forEach((x, i) => { x.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { hold = i; wake(); } }); x.addEventListener('focusin', () => { hold = i; wake(); }); });
    const list = names[0].parentElement, free = () => { hold = -1; wake(); }; list.addEventListener('pointerleave', free); list.addEventListener('focusout', e => { if (!list.contains(e.relatedTarget)) free(); });
    new IntersectionObserver(([x]) => { if (x.intersectionRatio > .5 && !here) { here = true; if (p >= 1 && !paused) p = 0; wake(); } else if (!x.isIntersecting) here = false; }, { threshold: [0, .55] }).observe(box); show(); }

  const ready = v => { if (!v.src) { v.src = v.dataset.src; v.muted = true; v.preload = 'auto'; v.addEventListener('loadeddata', () => v.classList.add('play'), { once: true }); } }; // its first picture replaces the still while the screen is still on its way
  const start = v => { ready(v); v.currentTime = 0; return v.play().catch(() => {}); };
  // Plays once each time its screen arrives, then rests on its last picture
  for (const v of document.querySelectorAll('video[data-once]')) { near(v, () => ready(v)); let on = false; new IntersectionObserver(([x]) => { if (x.intersectionRatio > .5 && !on) { on = true; start(v); } else if (!x.isIntersecting) { on = false; v.pause(); } }, { threshold: [0, .55] }).observe(v.closest('.sl')); }

  // The treatments: one round through the five films, then it rests on the last. A name under the pointer or in focus shows its own film
  const care = document.querySelector('.sl-care'), rows = [...care.querySelectorAll('li')], pics = [...care.querySelectorAll('figure')], vids = pics.map(p => p.querySelector('video')), button = care.querySelector('.sl-pause');
  let n = 0, seen = false, held = false, off = false, round = 0, wait;
  const go = (i, play = true) => { clearTimeout(wait); vids[n].pause(); n = i; [rows, pics].forEach(l => l.forEach((x, k) => x.classList.toggle('on', k === i))); if (play && seen) start(vids[i]); ready(vids[(i + 1) % 5]); };
  const label = () => { button.classList.toggle('off', off); button.setAttribute('aria-label', off ? 'Play the films' : 'Pause the films'); };
  vids.forEach((v, i) => v.addEventListener('ended', () => { if (held || off || i !== n) return; wait = setTimeout(() => { if (held || off || !seen) return; if (n === 4) { round = 1; off = true; label(); } else go(n + 1); }, 1400); }));
  button.hidden = false; button.addEventListener('click', () => { off = !off; label(); if (off) { clearTimeout(wait); vids[n].pause(); } else if (round) { round = 0; go(0); } else vids[n].ended ? go((n + 1) % 5) : vids[n].play(); });
  rows.forEach((r, i) => { const show = () => { held = true; if (i !== n) go(i); }; r.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') show(); }); r.addEventListener('focusin', show); });
  const free = () => { if (!held) return; held = false; if (!off && seen && vids[n].ended) wait = setTimeout(() => n < 4 ? go(n + 1) : (round = 1, off = true, label()), 1400); };
  const list = rows[0].parentElement; list.addEventListener('pointerleave', free); list.addEventListener('focusout', e => { if (!list.contains(e.relatedTarget)) free(); });
  near(care, () => ready(vids[0]));
  new IntersectionObserver(([x]) => { const yes = x.intersectionRatio > .45; if (yes === seen) return; seen = yes; if (!yes) { clearTimeout(wait); vids[n].pause(); } else if (!off) start(vids[n]); }, { threshold: [0, .5] }).observe(care);
} else { // Stills only: pointing at a name still shows its picture
  const care = document.querySelector('.sl-care'), rows = [...care.querySelectorAll('li')], pics = [...care.querySelectorAll('figure')];
  rows.forEach((r, i) => ['pointerenter', 'focusin'].forEach(k => r.addEventListener(k, () => [rows, pics].forEach(l => l.forEach((x, j) => x.classList.toggle('on', i === j)))))); }
