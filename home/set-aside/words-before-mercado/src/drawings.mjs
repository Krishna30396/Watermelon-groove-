// Drawings for the treatment pages. Filled shapes in the site colors; parts move with --v (how far the section has scrolled).
const ROOTS = 'C176 146 165 150 164 172C161 224 150 272 134 272C116 272 116 206 100 206C84 206 84 272 66 272C50 272 39 224 36 172C35 150 24 146';
const TOP = 'M60 14C80 12 90 25 100 25C110 25 120 12 140 14C170 17 185 45 180 80';
const TOOTH = `${TOP}C176 112 167 130 164 172C161 224 150 272 134 272C116 272 116 206 100 206C84 206 84 272 66 272C50 272 39 224 36 172C33 130 24 112 20 80C15 45 30 17 60 14Z`;
const STUMP = `M60 64Q100 50 140 64C149 82 151 104 153 120L170 128C166 146 165 156 164 172C161 224 150 272 134 272C116 272 116 206 100 206C84 206 84 272 66 272C50 272 39 224 36 172C35 156 34 146 30 128L47 120C49 104 51 82 60 64Z`;
const CROWN = `${TOP}C179 98 175 114 171 127Q100 141 29 127C25 114 21 98 20 80C15 45 30 17 60 14Z`;
const shine = '<path class="shine" d="M46 42C36 52 34 74 38 92"/>', svg = (box, cls, body) => `<svg class="${cls}" viewBox="${box}" aria-hidden="true" focusable="false">${body}</svg>`;
const gum = '<path class="gum" d="M-40 152Q4 126 34 150Q100 176 166 150Q196 126 240 152V256Q240 300 196 300H4Q-40 300 -40 256Z"/>';
export const crack = svg('-20 0 240 290', 'd-tooth', `<path class="body" d="${TOOTH}"/>${shine}<path class="line" pathLength="1" d="M101 25L88 56L106 80L90 112L99 134"/>`);
export const filling = svg('-20 0 240 290', 'd-tooth', `<path class="body" d="${TOOTH}"/>${shine}<path class="fill" d="M54 32Q100 44 146 32C156 62 146 104 100 106C54 104 44 62 54 32Z"/>`);
export const root = svg('-20 0 240 290', 'd-tooth', `<path class="body" d="${TOOTH}"/>${shine}<path class="canal" d="M100 78C92 78 80 88 78 108C76 150 70 200 66 244C76 204 88 160 100 140C112 160 124 204 134 244C130 200 124 150 122 108C120 88 108 78 100 78Z"/>`);
export const deeper = svg('-40 -10 280 300', 'd-deep', `${gum}<path class="body" d="${TOOTH}"/>${shine}<path class="line grow" pathLength="1" d="M101 25L85 50L108 74L89 100L99 128"/>`);
export const cap = svg('-40 -120 280 410', 'd-cap', `${gum}<path class="body" d="${STUMP}"/><g class="lid"><path class="body" d="${CROWN}"/>${shine}</g>`);

// Teeth of one jaw, seen from above. how: 1 is crowded, 0 is in line.
const W = [54, 50, 36, 36, 38, 33, 40, 40, 33, 38, 36, 36, 50, 54], off = [[0,0,0],[0,0,0],[2,3,4],[-3,4,-8],[9,-8,20],[15,17,-32],[-9,-7,13],[8,9,-17],[-13,15,27],[3,-10,-15],[3,4,8],[0,2,-4],[0,0,0],[0,0,0]];
const curve = t => { const a = Math.PI * (1 - t); return [250 + 190 * Math.cos(a), 330 - 290 * Math.sin(a) ** .92]; }, N = 2000, pts = [...Array(N + 1)].map((_, i) => curve(.012 + i / N * .976)), len = [0];
for (let i = 1; i <= N; i++) len[i] = len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
const total = W.reduce((a, b) => a + b), at = d => { const i = Math.max(1, len.findIndex(l => l >= d)), [x, y] = pts[i], [u, v] = pts[i - 1]; return [x, y, Math.atan2(y - v, x - u) * 180 / Math.PI]; };
let run = 0; const jaw = W.map((w, i) => { const s = w / total * len[N], [x, y, r] = at(run + s / 2); run += s; return { x, y, r, s, d: i < 2 || i > 11 ? 56 : i > 4 && i < 9 ? 34 : 44, o: off[i] }; });
const mid = `M${pts.filter((_, i) => i % 40 === 0).map(p => p.map(n => n.toFixed(1)).join(' ')).join('L')}`;
const tooth = (j, cls = '') => `<g transform="translate(${j.x.toFixed(1)} ${j.y.toFixed(1)}) rotate(${j.r.toFixed(1)})"><rect class="${cls}" style="--x:${j.o[0]};--y:${j.o[1]};--r:${j.o[2]}" x="${(-j.s / 2 + 1).toFixed(1)}" y="${-j.d / 2}" width="${(j.s - 2).toFixed(1)}" height="${j.d}" rx="${Math.min(17, j.s * .4).toFixed(1)}"/></g>`;
export const arch = (cls, before = '', after = '') => svg('10 -5 480 400', `d-arch ${cls}`, before + jaw.map(j => tooth(j, 'body')).join('') + after);
const ghost = `<g class="ghost">${jaw.map(j => tooth(j)).join('')}</g>`, tray = `<path class="tray-band" d="${mid}"/>`;
const wire = `<path class="wire" d="M${jaw.slice(4, 10).map(j => `${(j.x + (250 - j.x) * .13).toFixed(0)} ${(j.y + 24).toFixed(0)}`).join('L')}"/>`;
export const arches = [arch('a1', '', '<path class="scan" d="M30 190H470"/>'), arch('a1', '', ghost), arch('a3', tray), arch('a4', '', wire)];
export const straighten = arch('move', tray);

// Upper teeth hanging from the top of the section: worn on the left, under a guard on the right.
const up = (x, w, h, id) => `<g transform="translate(${x} 0)"><g class="${id}"><path class="body" d="M6 0V${h - 40}Q8 ${h} ${w / 2} ${h}Q${w - 8} ${h} ${w - 6} ${h - 40}V0Z"/><path class="shine" d="M30 90V${h - 90}"/></g></g>`;
const bite = (cls, sizes) => { let x = 0; const row = sizes.map(([w, h]) => { const r = [x, w, h]; x += w; return r; }), n = row.length / 2, m = row[n][0], a = m + 12, b = x - 12, edge = row.map(([x, w], i) => `Q${x + w / 2} 104 ${x + w} 60`).join('');
  return svg(`0 0 ${x} 310`, cls, `${row.slice(0, n).map(([x, w, h]) => `<path class="was" transform="translate(${x} 0)" d="M6 0V${h - 40}Q8 ${h} ${w / 2} ${h}Q${w - 8} ${h} ${w - 6} ${h - 40}V0"/>`).join('')}<g class="lost">${row.slice(0, n).map(r => up(...r, 'plain')).join('')}</g>${row.slice(n).map(r => up(...r, 'kept')).join('')}<path class="guard-band" d="M${a} 130H${b}V226Q${b} 292 ${b - 74} 292H${a + 74}Q${a} 292 ${a} 226Z"/><path class="gum" d="M0 -2V60${edge}V-2Z"/>`); };
export const worn = bite('d-worn w8', [[150, 225], [135, 235], [165, 268], [150, 238], [150, 238], [165, 268], [135, 235], [150, 225]]) + bite('d-worn w4', [[165, 268], [150, 238], [150, 238], [165, 268]]);

// Two big teeth and the place between them that a toothbrush misses
export const between = svg('0 0 800 560', 'd-between', '<path class="body" d="M66 560C52 430 34 330 40 220C52 70 130 18 252 34C380 52 412 130 398 260C390 360 372 440 366 560Z"/><path class="body" d="M434 560C428 440 410 360 402 260C388 130 420 52 548 34C670 18 748 70 760 220C766 330 748 430 734 560Z"/><path class="shine" d="M150 88C104 108 82 160 80 226"/><path class="shine" d="M520 88C474 108 452 160 450 226"/><g class="tartar"><path d="M396 270Q388 350 366 432Q398 412 400 340Z"/><path d="M404 270Q412 350 434 432Q402 412 400 340Z"/></g><path class="gum" d="M0 400Q40 392 66 440Q210 516 362 420Q400 384 438 420Q590 516 734 440Q760 392 800 400H4000V560H0Z"/>');
