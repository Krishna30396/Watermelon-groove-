// Shared by the three directions: scroll values as CSS variables, captions, and one film player.
const motion = document.documentElement.classList.contains('motion');
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const sm = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const all = (s, r = document) => [...r.querySelectorAll(s)];
const pins = all('.pin'), views = all('[data-view]'), top = document.querySelector('.top');
const phone = Math.min(screen.width, screen.height) < 600;
let queued = false; const ask = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };

class Film { // draws one frame of the crown film, chosen by scroll
  constructor(c) { this.c = c; this.x = c.getContext('2d'); this.box = c.closest('.pin,[data-view]'); this.keys = c.dataset.keys.split(',').map(k => k.split(':').map(Number)); this.name = c.dataset.film; this.data = []; this.pics = []; this.busy = 0; this.mode = c.dataset.mode || 'full'; this.hand = document.getElementById(c.dataset.slider); this.hand?.addEventListener('input', ask);
    new IntersectionObserver((e, o) => { if (e.some(x => x.isIntersecting)) { o.disconnect(); this.load(); } }, { rootMargin: '150% 0px' }).observe(this.box); }
  async load() {
    try { const f = (await (await fetch('../films/index.json')).json())[this.name]; if (f.video) return this.video(f); const set = phone ? 'phone' : 'full', lo = Math.min(...this.keys.map(k => k[1])), hi = Math.max(...this.keys.map(k => k[1]));
      this.n = f.n; this.w = phone ? f.w : 1280; this.left = phone ? f.x : null;
      for (let p = 0; p < f.packs.length; p++) { if (!f.packs[p].some(i => i >= lo && i <= hi)) continue;
        const b = await (await fetch(`../films/${this.name}-${set}-${p}.bin`)).arrayBuffer(); let o = 0;
        for (const i of f.packs[p]) { if (i >= lo && i <= hi) this.data[i] = new Blob([new Uint8Array(b, o, f.size[set][i])], { type: 'image/webp' }); o += f.size[set][i]; } ask(); }
    } catch { /* the still picture stays in place */ } }
  async video(f) { // preview hosting takes video instead of picture bundles; every frame is a key frame, so it still follows the scroll
    const v = document.createElement('video'); v.muted = v.playsInline = true; v.preload = 'auto'; v.src = URL.createObjectURL(await (await fetch('../films/' + f.video)).blob());
    this.w = 1280; this.left = null; v.onloadeddata = () => { this.v = v; ask(); }; v.onseeked = () => { this.shown = this.want; ask(); clearTimeout(this.late); this.late = setTimeout(() => { ask(); setTimeout(ask, 400); }, 120); }; // drawn again shortly after: a busy browser can still hold the old frame here
    v.load(); }
  frame(t) { // the picture to draw now, or nothing while one is on its way
    if (this.v) { if (!this.v.seeking && this.want !== t) { this.want = t; this.v.currentTime = (t + .5) / 25; } return this.shown === undefined || this.v.seeking ? null : [this.v, this.shown]; }
    for (let d = 0; d < 330; d++) for (const i of [t - d, t + d]) if (this.pics[i]) return [this.pics[i], i]; return null; }
  draw(p) {
    const k = this.keys; let f = k.at(-1)[1]; for (let i = 1; i < k.length; i++) if (p <= k[i][0]) { f = k[i - 1][1] + (k[i][1] - k[i - 1][1]) * clamp((p - k[i - 1][0]) / (k[i][0] - k[i - 1][0])); break; }
    const t = Math.round(f), R = phone ? 14 : 20;
    this.pics.forEach((b, i) => { if (Math.abs(i - t) > R + 4 && i % 16) { b.close(); delete this.pics[i]; } });
    for (let d = 0; d <= R && this.busy < 4; d++) for (const i of [t + d, t - d]) if (this.data[i] && !this.pics[i] && this.busy < 4) { const bl = this.data[i]; this.data[i] = null; this.busy++; createImageBitmap(bl).then(b => { this.pics[i] = b; }).finally(() => { this.data[i] = bl; this.busy--; ask(); }); }
    const now = this.frame(t); if (!now) return; const [pic, i] = now;
    const W = this.c.clientWidth, H = this.c.clientHeight, D = Math.min(devicePixelRatio || 1, 2); if (!W) return;
    if (this.c.width !== Math.round(W * D) || this.c.height !== Math.round(H * D)) { this.c.width = Math.round(W * D); this.c.height = Math.round(H * D); }
    this.c.dataset.frame = i; const x = this.x, A = 1280 / 716, tall = W / H < 1.15, card = this.mode === 'card';
    const w = card ? Math.max(W * +(this.c.dataset.zoom || 1.7), H * A) : tall ? W * 2.12 : Math.max(W, H * A), h = w / A;
    const side = this.name === 'crown' && !tall && !card ? .2 * sm(291, 314, i) : 0, px = W / 2 - w / 2 + W * side, py = (tall && !card ? H * .56 : H / 2) - h / 2;
    const bg = { crown: '#060a08', guard: '#02110d', aligner: '#aebfa9' }[this.name], bx = px + (this.left ? this.left[i] / 1280 * w : 0), bw = this.w / 1280 * w;
    x.setTransform(D, 0, 0, D, 0, 0); x.fillStyle = bg; x.fillRect(0, 0, W, H); x.imageSmoothingQuality = 'high'; x.drawImage(pic, bx, py, bw, h);
    const fade = (x0, y0, x1, y1, a, b, c, d) => { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, bg + '00'); g.addColorStop(1, bg); x.fillStyle = g; x.fillRect(a, b, c, d); };
    if (h < H - 1) { fade(0, py + h * .16, 0, py, 0, py - 1, W, h * .16 + 1); fade(0, py + h * .84, 0, py + h, 0, py + h * .84, W, h * .16 + 1); }
    if (bx > 1) fade(bx + bw * .14, 0, bx, 0, bx - 1, 0, bw * .14 + 1, H); if (bx + bw < W - 1) fade(bx + bw * .86, 0, bx + bw, 0, bx + bw * .86, 0, bw * .14 + 2, H);
  }
}
const films = motion ? all('canvas[data-film]').map(c => new Film(c)) : [];

function frame() {
  queued = false; const vh = innerHeight;
  if (motion) {
    for (const e of pins) { const r = e.getBoundingClientRect(), s = e.querySelector('.stick').offsetHeight; if (!s) continue; e.p = clamp(-r.top / (r.height - s)); if (r.top < vh && r.bottom > 0) e.style.setProperty('--p', e.p.toFixed(4)); }
    for (const e of views) { const r = e.getBoundingClientRect(); e.p = Math.max('keep' in e.dataset ? e.p || 0 : 0, clamp((vh - r.top) / (vh + r.height))); if (r.top < vh * 1.1 && r.bottom > -vh * .1) e.style.setProperty('--v', e.p.toFixed(4)); }
    for (const c of all('.cap[data-in]')) { const [a, b, d, f] = c.dataset.in.split(',').map(Number), p = c.closest('.pin').p; if (p === undefined) continue; c.style.opacity = Math.min(a < 0 ? 1 : sm(a, b, p), d > 1 ? 1 : 1 - sm(d, f, p), 1 - sm(0, innerWidth < innerHeight ? .13 : .35, 1 - c.closest('.pin').getBoundingClientRect().bottom / vh)); for (const a of all('a', c)) a.style.visibility = c.style.opacity < .05 ? 'hidden' : 'visible'; c.style.pointerEvents = c.style.opacity < .05 ? 'none' : ''; } // words stay readable to screen readers; faded links can't take focus
    const clean = document.querySelector('.clean'); if (clean) clean.style.visibility = clean.closest('.pin').p < .12 ? 'hidden' : 'visible';
    for (const f of films) { const r = f.box.getBoundingClientRect(); if (r.height && r.top < vh * 1.3 && r.bottom > -vh * .3) f.draw(f.hand ? f.hand.value / 100 : f.box.p); }
  }
  window.onpaint?.();
}
// Words that light up as you scroll: <p data-words>
for (const e of all('[data-words]')) { const w = e.textContent.trim().split(/\s+/); e.innerHTML = w.map((t, i) => `<span style="--i:${i}">${t}</span>`).join(' '); e.style.setProperty('--n', w.length); }
addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); ask(); document.fonts?.ready.then(ask);
// Direction A: the picture beside the steps follows the step nearest the middle of the screen
const look = document.querySelector('.look'), steps = all('.steps li');
if (look) window.onpaint = () => { const mid = innerHeight * (innerWidth > 800 && innerWidth > innerHeight ? .55 : .75); let n = 1; steps.forEach((s, i) => { if (s.getBoundingClientRect().top < mid) n = i + 1; }); if (look.dataset.step !== String(n)) look.dataset.step = n; };
// The header sheet: every heading opens its own panel in the same sheet, by click or when a mouse rests on it. Escape, a click outside or leaving it closes it. Without this script the headings are ordinary links.
const sheet = document.querySelector('.sheet'), panels = all('.panel'), openers = all('[data-sheet]').map(a => { const b = document.createElement('button'); b.type = 'button'; b.className = a.className; b.textContent = a.textContent; b.dataset.sheet = a.dataset.sheet; b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', a.dataset.sheet ? 'p-' + a.dataset.sheet : 'sheet'); a.replaceWith(b); return b; });
const pictures = () => all('[data-src]', sheet).forEach(i => { i.src = i.dataset.src; i.removeAttribute('data-src'); }); addEventListener('load', () => setTimeout(pictures, 1200)); // after the page itself
let wait, hovered = 0, at = null; const size = () => { const h = at ? panels.find(p => p.id === 'p-' + at).offsetHeight : 0; sheet.style.height = h ? Math.min(innerHeight - 16, h) + 'px' : ''; sheet.style.overflowY = h && h <= innerHeight - 16 ? 'hidden' : ''; };
const show = id => { // id: a panel, '' for the phone menu with all of them, or null to close
  clearTimeout(wait); if (at === id) return; if (id !== null) { pictures(); sheet.scrollTop = 0; } const swap = at !== null && id !== null; at = id; top.classList.toggle('open', id !== null); top.classList.toggle('swap', swap);
  if (id !== null) { sheet.classList.toggle('list', !id); panels.forEach(p => p.classList.toggle('on', p.id === 'p-' + id)); size(); } openers.forEach(b => b.setAttribute('aria-expanded', id !== null && b.dataset.sheet === id)); };
const later = (id, ms) => { clearTimeout(wait); wait = setTimeout(() => { if (id !== null) hovered = Date.now(); show(id); }, ms); };
for (const b of openers) { b.addEventListener('click', () => { if (Date.now() - hovered > 600 || at !== b.dataset.sheet) show(at === b.dataset.sheet ? null : b.dataset.sheet); });
  if (b.dataset.sheet) { b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') later(b.dataset.sheet, at === null ? 120 : 90); }); b.addEventListener('pointerleave', () => clearTimeout(wait)); } }
const veil = document.querySelector('.veil'); let leaving = false; const stay = () => { if (leaving) clearTimeout(wait); leaving = false; };
// While the sheet is still unrolling, a quick mouse can be on the veil inside the sheet's final area: that is not leaving
const drift = e => { if (e.pointerType !== 'mouse') return; const r = sheet.getBoundingClientRect(); if (e.clientX >= r.left && e.clientX <= r.right && e.clientY <= r.bottom) stay(); else if (!leaving) { leaving = true; later(null, 260); } };
veil.addEventListener('pointerenter', e => { leaving = false; drift(e); }); veil.addEventListener('pointermove', drift); veil.addEventListener('pointerleave', stay); veil.addEventListener('click', () => show(null));
// On a phone the panels are a list: one opens at a time
const fold = all('.phone button'); for (const b of fold) b.addEventListener('click', () => { const on = b.getAttribute('aria-expanded') !== 'true'; fold.forEach(x => { x.setAttribute('aria-expanded', on && x === b); x.closest('.panel').classList.toggle('unfold', on && x === b); }); });
fold[0].click(); // the first one starts open
top.addEventListener('click', e => { if (e.target.closest('a')) show(null); }); top.addEventListener('focusout', e => { if (e.relatedTarget && !top.contains(e.relatedTarget)) show(null); });
addEventListener('keydown', e => { if (e.key === 'Escape' && at !== null) { const b = openers.find(b => b.dataset.sheet === at), inside = sheet.contains(document.activeElement); show(null); if (inside) b.focus(); } });
matchMedia('(max-width:1000px)').addEventListener('change', () => show(null)); addEventListener('resize', size);

// Emergencies: say whether anyone is there now, in Texas time. Without this script the page shows the hours instead.
const status = document.querySelector('[data-status]');
if (status) { const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', year: 'numeric', month: '2-digit', day: '2-digit', weekday: 'short', hour: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value]));
  const before = `${p.year}-${p.month}-${p.day}` < '2027-02-14', open = /Sat|Sun/.test(p.weekday) && +p.hour >= 8 && +p.hour < 15; status.textContent = before ? status.dataset.before : open ? status.dataset.open : status.dataset.closed; status.closest('.urgent').dataset.now = before ? 'before' : open ? 'open' : 'closed'; }

// Book: the button's arrow circle grows until the whole screen is white, then the white booking page opens. Ctrl-click, new tabs and reduced motion open it plainly
if (document.querySelector('.rosy') && !matchMedia('(prefers-reduced-motion:reduce)').matches) { let grow = null;
  const hint = document.createElement('link'); hint.rel = 'prefetch'; hint.href = 'book.html'; document.head.append(hint);
  addEventListener('click', e => { const a = e.target.closest?.('a[href="book.html"]'); if (!a || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return; e.preventDefault(); if (grow) return;
    const i = a.querySelector('i'), r = (i || a).getBoundingClientRect(), pill = a.matches('.top .btn'), size = pill ? 28 : i ? r.width : Math.min(r.width, r.height, 44), x = pill ? r.right - 8 - size / 2 : r.left + r.width / 2, y = r.top + r.height / 2;
    const full = 2 * Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) + 8, clear = pill && a.closest('.clear:not(.open)');
    grow = document.createElement('div'); grow.setAttribute('aria-hidden', 'true'); grow.style.cssText = 'position:fixed;inset:0;z-index:9999;overflow:hidden';
    grow.innerHTML = `<div style="position:absolute;left:${x - full / 2}px;top:${y - full / 2}px;width:${full}px;height:${full}px;border-radius:50%;background:#fff;will-change:transform"></div><svg viewBox="0 0 28 28" style="position:absolute;left:${x - size / 2}px;top:${y - size / 2}px;width:${size}px;height:${size}px;fill:none;stroke:${clear ? '#fff' : '#3B7A4A'};stroke-width:1.7"><path d="M10 18l8-8M11 10h7v7"/></svg>`;
    document.body.append(grow); const [disc, arrow] = grow.children, ease = 'cubic-bezier(.7,0,.2,1)';
    arrow.animate([{ transform: 'none', opacity: 1, stroke: clear ? '#fff' : '#3B7A4A' }, { transform: 'scale(5)', opacity: 0, stroke: '#3B7A4A' }], { duration: 480, easing: 'cubic-bezier(.5,0,.3,1)', fill: 'forwards' });
    if (clear) disc.animate([{ background: '#3B7A4A' }, { background: '#fff' }], { duration: 260, easing: 'ease-in', fill: 'forwards' });
    disc.animate([{ transform: `scale(${size / full})` }, { transform: 'scale(1)' }], { duration: 720, easing: ease, fill: 'forwards' });
    setTimeout(() => { location.href = a.href; }, 720); });
  addEventListener('pageshow', () => { grow?.remove(); grow = null; }); } // coming back with the Back button
