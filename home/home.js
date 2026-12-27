// The visitor's scroll drives everything. Nothing here plays by itself.
// Timing and framing follow Vignesh's prototype ("1 Home page prototype"); the loading is lighter.
const $ = id => document.getElementById(id);
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const sm = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const motion = document.documentElement.classList.contains('motion');
const phoneSet = Math.min(screen.width, screen.height) < 600;          // which files to load
const upright = () => innerWidth < innerHeight;    // which framing to use
const ASPECT = 1280 / 716;

class Film {
  constructor(id, o) {
    this.name = id; this.section = $(id); this.pin = this.section.querySelector('.pin'); this.canvas = this.section.querySelector('canvas'); this.veil = this.section.querySelector('.veil');
    this.x = this.canvas.getContext('2d'); this.data = []; this.pics = []; this.busy = new Set(); this.at = 0; this.v = null;
    Object.assign(this, { cx: () => .5, dy: () => 0, shift: () => 0, push: () => 0, wide: () => 0, drop: () => 0, tone: this.section.dataset.tone }, o);
  }
  async load() {
    if (this.started) return; this.started = true;
    const { packs, size, n, w, x } = (await index)[this.name], set = phoneSet ? 'phone' : 'full';
    this.n = n; this.w = phoneSet ? w : 1280; this.left = phoneSet ? x : null;
    let k = 0; // pack 0 is the whole movement, roughly. The rest fill it in.
    const one = async p => {
      for (let tries = 0; tries < 3; tries++) try {
        const r = await fetch(`films/${this.name}-${set}-${p}.bin`); if (!r.ok) throw r.status;
        const b = await r.arrayBuffer(); let o = 0;
        for (const i of packs[p]) { this.data[i] = new Blob([new Uint8Array(b, o, size[set][i])], { type: 'image/webp' }); o += size[set][i]; }
        this.fill(); return;
      } catch { await new Promise(r => setTimeout(r, 800 * (tries + 1))); }
    };
    const next = async () => { while (k < packs.length) await one(k++); };
    await one(k++); next(); next();
  }
  // Only pictures near the current moment stay decoded, plus a sparse set for fast jumps, so phones don't run out of memory.
  fill() {
    if (!this.n) return;
    const near = this.active ? (phoneSet ? 18 : 26) : 0, keep = i => Math.abs(i - this.at) <= near || (this.active && i % 24 === 0);
    this.pics.forEach((p, i) => { if (!keep(i) && i !== this.shown) { p.close(); delete this.pics[i]; } });
    if (!this.active) return;
    const want = []; for (let i = 0; i < this.n; i++) if (this.data[i] && !this.pics[i] && !this.busy.has(i) && keep(i)) want.push(i);
    want.sort((a, b) => Math.abs(a - this.at) - Math.abs(b - this.at));
    while (this.busy.size < 4 && want.length) {
      const i = want.shift(); this.busy.add(i);
      createImageBitmap(this.data[i]).then(p => { this.pics[i] = p; if (Math.abs(i - this.at) < 9) { this.key = ''; ask(); } }).catch(() => { delete this.data[i]; }).finally(() => { this.busy.delete(i); this.fill(); });
    }
  }
  progress() { const r = this.section.getBoundingClientRect(); return clamp(-r.top / (r.height - this.pin.offsetHeight)); }
  ease(dt) {
    const t = this.progress(); if (this.v === null || Math.abs(t - this.v) > .3) this.v = t;
    this.v += (t - this.v) * (1 - Math.pow(.87, dt / 16.7)); if (Math.abs(t - this.v) < .0003) this.v = t; else again = true;
    return this.v;
  }
  near() { const r = this.section.getBoundingClientRect(), a = r.top < innerHeight * 1.2 && r.bottom > -innerHeight * .2; if (a !== this.active) { this.active = a; this.fill(); } return a; }
  // How far down (in px) the picture must move on a short phone so that its top stays clear of the words
  below(cap, top, W, H, dy) { const e = $(cap); return Math.max(0, e.offsetTop + e.offsetHeight + 14 - (H / 2 - top * W + H * dy)); }
  draw(f, zoom = 1, oy = .5, dark = 0) {
    if (!this.n) return;
    const W = this.canvas.clientWidth, H = this.canvas.clientHeight, D = Math.min(devicePixelRatio || 1, 2), t = Math.round(clamp(f, 0, this.n - 1));
    if (t !== this.at) { this.at = t; this.fill(); }
    let i = -1; for (let d = 0; d < this.n && i < 0; d++) i = this.pics[t - d] ? t - d : this.pics[t + d] ? t + d : -1;
    if (i < 0 || !W) return;
    const key = [i, W, H, zoom.toFixed(4), dark.toFixed(2)].join(); if (key === this.key) return; this.key = key; this.shown = i; this.canvas.dataset.frame = i;
    if (this.canvas.width !== Math.round(W * D) || this.canvas.height !== Math.round(H * D)) { this.canvas.width = Math.round(W * D); this.canvas.height = Math.round(H * D); }
    const x = this.x, up = upright(); let w = Math.max(W, H * ASPECT); if (up) w = Math.min(w, W * this.fit(i)); else if (this.left) w += Math.max(0, W * 1280 / this.w - w) * this.wide(i); w *= zoom;
    const h = w / ASPECT, px = up ? W / 2 - w * this.cx(i) : W / 2 - w / 2 + W * this.shift(i, w / W), py = H / 2 - h / 2 - (oy - .5) * h * (1 - 1 / zoom) + (up ? H * this.dy(i) + this.push(i, W, H) : Math.max(0, h / zoom - H) / 2 * this.drop(i)); // drop: on wide, short screens show more of the top, under the words
    const bx = px + (this.left ? this.left[i] / 1280 * w : 0), bw = this.w / 1280 * w; // the part of the picture this file holds
    x.setTransform(D, 0, 0, D, 0, 0); x.imageSmoothingQuality = 'high'; const side = this.shift(i, 1) > 0 && !up ? '#000000' : this.bg; x.fillStyle = side; x.fillRect(0, 0, W, H);
    x.drawImage(this.pics[i], bx, py, bw, h);
    const fade = (x0, y0, x1, y1, c, rx, ry, rw, rh) => { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, c + '00'); g.addColorStop(1, c + 'ff'); x.fillStyle = g; x.fillRect(rx, ry, rw, rh); };
    if (dark > 0) { x.globalAlpha = dark; fade(0, py + h * .78, 0, py + h * .87, '#030504', bx, py + h * .78, bw, h * .22 + 1); x.globalAlpha = 1; }
    if (h < H - 1) {
      fade(0, py + h * .84, 0, py + h, this.floor, 0, py + h * .84, W, h * .16 + 1); x.fillStyle = this.floor; x.fillRect(0, py + h, W, H);
      fade(0, py + h * .14, 0, py, this.ceil, 0, py - 1, W, h * .14 + 1); x.fillStyle = this.ceil; x.fillRect(0, 0, W, Math.max(0, py));
    }
    if (bx > 1) fade(bx + bw * .1, 0, bx, 0, side, bx - 1, 0, bw * .1 + 1, H);                  // phone held sideways
    if (bx + bw < W - 1) fade(bx + bw * .9, 0, bx + bw, 0, side, bx + bw * .9, 0, bw * .1 + 1, H);
  }
}

const beat = (p, k) => { for (let i = 1; i < k.length; i++) if (p <= k[i][0]) { const [a, x] = k[i - 1], [b, y] = k[i]; return x + (y - x) * clamp((p - a) / (b - a)); } return k.at(-1)[1]; };
const inout = (p, a, b, c, d) => Math.min(sm(a, b, p), 1 - sm(c, d, p));
const show = (id, o, y = 0) => { const s = $(id).style; s.opacity = o; s.transform = `translateY(${y}px)`; };
let queued = false, again = false, last = 0, index, films = [];
const ask = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };

const header = $('top'), toned = [...document.querySelectorAll('main > [data-tone], footer')], moving = [...document.querySelectorAll('[data-scroll]')];
function frame(now) {
  queued = again = false; const dt = clamp(now - last, 8, 50); last = now;
  for (const f of films) if (f.near()) { const p = f.ease(dt); f.play(f, p); } else f.v = null;
  const under = toned.filter(e => e.getBoundingClientRect().top <= 40).pop() || toned[0];
  header.dataset.tone = under.dataset.tone; header.toggleAttribute('data-bare', motion && 'bare' in under.dataset);
  if (motion) for (const e of moving) {
    const r = e.getBoundingClientRect(), room = r.height - innerHeight;
    // Tall scenes run while they are pinned. Others finish as their bottom edge meets the bottom of the screen, before the next scene shows.
    const p = room > innerHeight * .5 ? -r.top / room : 1 - (r.bottom - innerHeight) / (innerHeight * .5);
    e.style.setProperty('--p', clamp(p).toFixed(3));
  }
  if (again) ask();
}
const veil = (f, o, toneAfter) => { f.veil.style.opacity = o; f.section.dataset.tone = o > .5 ? toneAfter : f.tone; };

if (motion) {
  const list = (tries = 3) => fetch('films/index.json').then(r => { if (!r.ok) throw r.status; return r.json(); }).catch(e => { if (!tries) throw e; return new Promise(r => setTimeout(r, 1000)).then(() => list(tries - 1)); });
  index = list();
  // Opening film, one move: 0-55 lamp, 55-150 water to crown, 151-235 light, drawing, block, 235-318 dust, crown, glove
  films = [new Film('crown', { bg: '#0a100c', floor: '#0a100c', ceil: '#0a100c',
    fit: i => 2.5 + sm(30, 56, i) * .3 - sm(168, 206, i) * .72 + sm(263, 293, i) * .35, cx: i => .325 + .175 * sm(24, 54, i),
    dy: i => -.09 * (1 - sm(10, 50, i)) + .03 * sm(150, 181, i), 
    // On squarer screens (tablets held sideways) the block would reach the words beside it, so the view drifts left a little.
    shift: (i, r) => .2 * sm(291, 314, i) + Math.min(0, .245 - .215 * r) * (sm(160, 200, i) - sm(262, 292, i)),
    drop: i => sm(60, 110, i) - sm(156, 190, i),
    push(i, W, H) { return this.below('c-block', .441, W, H, .03) * sm(156, 200, i); },
    play(f, q) {
      const p = clamp(q / .97); // the last 3% turns the dark to the clinic's morning sage
      const at = beat(p, [[0, 0], [.025, 0], [.19, 55], [.41, 150], [.47, 150], [.65, 235], [.69, 235], [.9, 318]]);
      // The supplied films don't quite match where the scan begins: the water's lower edge turns black at once. Darken it gently while the picture rests.
      const join = Math.min(sm(.415, .465, p), 1 - sm(162, 190, at));
      f.draw(at, 1 + sm(.4, .47, p) * .05 * (1 - sm(.47, .52, p)) + sm(.9, 1, p) * .05, .4, join);
      show('c-lamp', 1 - sm(.028, .07, p), -50 * sm(.02, .08, p)); f.section.querySelector('.hint').style.opacity = 1 - sm(0, .03, p);
      show('c-water', inout(p, .37, .41, .455, .48), 30 * (1 - sm(.37, .41, p)));
      show('c-scan', inout(p, .51, .54, .575, .595)); show('c-block', inout(p, .635, .655, .69, .71));
      const o = sm(.875, .92, p); show('c-glove', o, 24 * (1 - o)); veil(f, sm(.965, .998, q), 'light');
    } }),
  new Film('aligner', { bg: '#b4c3ae', floor: '#a2af9a', ceil: '#b0c0ab', fit: () => 2.45, play(f, p) {
    f.draw(beat(p, [[0, 2.5], [.66, 83]])); const o = inout(p, .6, .68, .84, .9); show('c-aligner', o, 24 * (1 - sm(.6, .68, p))); show('c-aligner2', o); veil(f, sm(.86, .98, p), 'dark'); } }),
  new Film('guard', { bg: '#02110d', floor: '#010b08', ceil: '#02110d', fit: () => 2.45, drop: i => sm(20, 50, i), push(i, W, H) { return this.below('c-guard', .345, W, H, 0) * sm(20, 50, i); }, play(f, p) {
    f.draw(beat(p, [[0, 0], [.22, 5.7], [.52, 49.4], [.8, 95]])); show('c-moon', inout(p, -.02, .03, .17, .24), -20 * sm(.17, .24, p));
    show('c-guard', inout(p, .6, .68, .86, .92), 24 * (1 - sm(.6, .68, p))); veil(f, sm(.9, .99, p), 'light'); } }),
  new Film('slice', { bg: '#a9b79c', floor: '#b3bea7', ceil: '#a7b49b', fit: i => 1.75 + sm(30, 41.5, i) * 3, wide: i => sm(26, 40, i), play(f, p) {
    f.draw(83 * clamp((p - .03) / .89)); show('c-slice', inout(p, .04, .13, .35, .45)); f.section.toggleAttribute('data-bare', p < .5 || p > .9); veil(f, sm(.82, .96, p), 'light'); } })];
  films[0].load();
  for (const f of films.slice(1)) new IntersectionObserver((e, o) => { if (e.some(x => x.isIntersecting)) { f.load(); o.disconnect(); } }, { rootMargin: '300% 0px' }).observe(f.section);
}
addEventListener('scroll', ask, { passive: true });
addEventListener('resize', () => { for (const f of films) f.key = ''; ask(); });
// Close the small menu when the keyboard moves past it, so it never covers what has focus.
const menu = document.querySelector('details.small');
addEventListener('keydown', e => { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.firstElementChild.focus(); } });
menu.addEventListener('focusout', e => { if (e.relatedTarget && !menu.contains(e.relatedTarget)) menu.open = false; });
ask();
