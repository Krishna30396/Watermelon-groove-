// A small 3D tooth with no background. Its shape is a formula, turned into a mesh when the page loads; nothing is downloaded.
// <canvas data-tooth></canvas> inside a .pin or [data-view] follows the scroll: still tooth, blueprint, enamel, then a slow turn.
// new Tooth(canvas).draw(p, angle) draws any moment: p 0..1, angle in radians.
const mix = (a, b, t) => a + (b - a) * t, cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ss = (a, b, v) => { const t = cl((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k / 4; }, H = Math.hypot;
// ---- the shape ----
function root(x, y, z, s) { const ax = .25 * s, ay = -.04, bx = .335 * s, by = -.88, dx = bx - ax, dy = by - ay, t = cl(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)), bend = -.05 * s * Math.sin(t * Math.PI); return H(x - ax - dx * t + bend, y - ay - dy * t, z * .86) - mix(.285, .105, Math.pow(t, .85)); }
function tooth(x, y, z) {
  const qx = Math.abs(x) - .30, qy = Math.abs(y - .24) - .17, qz = Math.abs(z) - .22; let d = H(Math.max(qx, 0), Math.max(qy, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qy, qz), 0) - .315;
  d = smin(d, H(Math.abs(x) - .335, y - .60, Math.abs(z) - .245) - .245, .20);
  d = -smin(-d, H(x, (y - 1.10) * .92, z * .8) - .40, .26);
  return smin(d, smin(root(x, y, z, 1), root(x, y, z, -1), .10), .20); }
const pulp = (x, y, z) => { let d = H(x / 1.5, (y - .22) / .95, z) - .15; for (const s of [1, -1]) { const t = cl((.16 - y) / .80); d = smin(d, H(x - s * mix(.15, .325, t) , Math.max(y - .16, -.64 - y, 0), z) - mix(.068, .04, t), .10); } return d; };
const grad = (f, x, y, z, e = .004) => { const a = f(x + e, y, z) - f(x - e, y, z), b = f(x, y + e, z) - f(x, y - e, z), c = f(x, y, z + e) - f(x, y, z - e), l = H(a, b, c) || 1; return [a / l, b / l, c / l]; };
function net(f, h, lo = [-1.02, -1.12, -.78], hi = [1.02, 1.05, .78]) { // turns a formula into even squares ("surface nets")
  const n = lo.map((l, i) => Math.ceil((hi[i] - l) / h) + 1), [X, Y, Z] = n, V = new Float32Array(X * Y * Z), id = new Int32Array(X * Y * Z).fill(-1), at = (i, j, k) => i + X * (j + Y * k), P = [], Q = [];
  for (let k = 0; k < Z; k++) for (let j = 0; j < Y; j++) for (let i = 0; i < X; i++) V[at(i, j, k)] = f(lo[0] + i * h, lo[1] + j * h, lo[2] + k * h);
  for (let k = 0; k < Z - 1; k++) for (let j = 0; j < Y - 1; j++) for (let i = 0; i < X - 1; i++) { let c = 0, s = [0, 0, 0];
    const e = (a, b, p, q) => { if (a < 0 !== b < 0) { const t = a / (a - b); c++; for (let m = 0; m < 3; m++) s[m] += p[m] + (q[m] - p[m]) * t; } }, v = (a, b, d) => V[at(i + a, j + b, k + d)];
    for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) { e(v(0, a, b), v(1, a, b), [0, a, b], [1, a, b]); e(v(a, 0, b), v(a, 1, b), [a, 0, b], [a, 1, b]); e(v(a, b, 0), v(a, b, 1), [a, b, 0], [a, b, 1]); }
    if (c) { let p = [lo[0] + (i + s[0] / c) * h, lo[1] + (j + s[1] / c) * h, lo[2] + (k + s[2] / c) * h]; for (let r = 0; r < 3; r++) { const g = grad(f, ...p), d = f(...p) * .9; p = p.map((q, m) => q - g[m] * d); } id[at(i, j, k)] = P.length; P.push(p); } }
  for (let k = 1; k < Z - 1; k++) for (let j = 1; j < Y - 1; j++) for (let i = 1; i < X - 1; i++) { const a = V[at(i, j, k)] < 0, q = (w, b) => Q.push(a ? w : [w[0], w[3], w[2], w[1]]);
    if (a !== V[at(i + 1, j, k)] < 0) q([id[at(i, j, k)], id[at(i, j - 1, k)], id[at(i, j - 1, k - 1)], id[at(i, j, k - 1)]].reverse());
    if (a !== V[at(i, j + 1, k)] < 0) q([id[at(i, j, k)], id[at(i, j, k - 1)], id[at(i - 1, j, k - 1)], id[at(i - 1, j, k)]].reverse());
    if (a !== V[at(i, j, k + 1)] < 0) q([id[at(i, j, k)], id[at(i - 1, j, k)], id[at(i - 1, j - 1, k)], id[at(i, j - 1, k)]].reverse()); }
  return { P, Q, N: P.map(p => grad(f, ...p)) }; }
let shape; // built once, shared by every canvas on the page
function build() { if (shape) return shape;
  const m = net(tooth, .034), solid = new Float32Array(m.P.length * 7), idx = new Uint16Array(m.Q.length * 6);
  m.P.forEach((p, i) => { const n = m.N[i]; let ao = 0; for (const r of [.06, .13, .24, .38]) ao += Math.max(0, r - tooth(p[0] + n[0] * r, p[1] + n[1] * r, p[2] + n[2] * r)) / r; solid.set([...p, ...n, cl(1 - ao * .27, .25)], i * 7); });
  m.Q.forEach((q, i) => idx.set([q[0], q[1], q[2], q[0], q[2], q[3]], i * 6));
  const L = [], line = (a, b, n, kind, o) => { for (const [e, s] of [[0, -1], [0, 1], [1, -1], [1, -1], [0, 1], [1, 1]]) L.push(...a, ...b, ...n, e, s, kind, o); };
  const edges = (g, kind) => { const seen = new Set(); for (const q of g.Q) for (let i = 0; i < 4; i++) { let a = q[i], b = q[(i + 1) % 4], k = Math.min(a, b) * 1e5 + Math.max(a, b); if (seen.has(k)) continue; seen.add(k); if (g.P[a][1] < g.P[b][1]) [a, b] = [b, a]; const n = g.N[a].map((v, m) => v + g.N[b][m]); line(g.P[a], g.P[b], n, kind, (1 - g.P[a][1]) / 2.1); } };
  edges(net(tooth, .125), 0); edges(net(pulp, .05), 1);
  const body = L.length / 13, Z = [0, 0, 1], y0 = -1, y1 = .86, w = .69; // measuring marks round the drawing, without numbers
  line([.98, y1, 0], [.98, y0, 0], Z, 2, .1); for (let i = 0; i <= 10; i++) { const y = mix(y1, y0, i / 10), l = i % 5 ? .035 : .07; line([.98 - l, y, 0], [.98 + l, y, 0], Z, 2, .1 + i * .07); }
  line([-w, 1.06, 0], [w, 1.06, 0], Z, 2, .02); for (const x of [-w, w]) line([x, 1.02, 0], [x, 1.10, 0], Z, 2, .03); for (let i = 0; i < 16; i++) { const y = 1.0 - i * .135; line([0, y, 0], [0, y - .075, 0], Z, 3, .05 + i * .05); }
  return shape = { body, solid, idx, lines: new Float32Array(L) }; }
// ---- drawing ----
const VS = `precision highp float;attribute vec3 p,n;attribute float ao;uniform mat3 R;uniform vec4 V;uniform float coat,front;varying vec3 N,P,W;varying float A,T;varying vec3 RN;
float rim(vec3 q){float a=atan(q.z*1.2,q.x);return -.10+.055*cos(a*2.);}
void main(){float e=rim(p);T=coat*smoothstep(0.,.16,p.y-e)*smoothstep(0.,.13,p.y-front);T=min(p.y-e,p.y-front);float th=coat*.046*sqrt(clamp(T/.11,0.,1.));vec3 q=p+n*th;W=p;A=ao;float slope=T<.11&&T>0.?coat*.046*.5/sqrt(max(T/.11,.03))/.11:0.;N=R*normalize(n-vec3(0,1,0)*slope*(1.-n.y*n.y));P=R*q;RN=R*normalize(vec3(p.x,(p.y-.25)*.55,p.z*1.25)+vec3(0,1e-4,0));gl_Position=vec4((P.xy+V.zw)*V.xy*(3.9/(3.9-P.z*.55)),-P.z*.4,1);}`;
const FS = `precision highp float;varying vec3 N,P,W;varying float A,T;varying vec3 RN;uniform float coat,cut,cutUp,gloss,sweep;uniform vec3 base,shade;
float box(vec3 r,vec3 d,vec3 u,vec2 s,float b){float z=dot(r,d);if(z<.05)return 0.;vec3 v=normalize(cross(u,d));vec2 q=vec2(dot(r,v),dot(r,cross(d,v)))/z;vec2 e=smoothstep(s+b,s-b,abs(q));return e.x*e.y;}
void main(){float a=1.;if(coat>.5){a=smoothstep(-.004,.006,T);if(a<.02)discard;}else{a=min(smoothstep(cut+.012,cut-.012,W.y),1.);a=max(a,smoothstep(cutUp-.01,cutUp+.01,W.y));if(a<.02)discard;}
vec3 n=normalize(normalize(N)+RN*.42),v=vec3(0,0,1),r=reflect(-v,n);float key=dot(n,normalize(vec3(-.55,.75,.62)))*.5+.5,fill=dot(n,normalize(vec3(.8,.1,.5)))*.5+.5;
float d=clamp(key*key*.86+fill*.24,0.,1.);d*=mix(.62,1.,A);vec3 c=mix(shade,base,smoothstep(.10,.86,d));c+=vec3(.05,.022,.0)*(1.-A);
float f=pow(1.-max(n.z,0.),4.);c=mix(c,vec3(1.,.93,.90),f*.38*(.4+gloss*.6));
float b=mix(.34,.045,gloss);float hi=box(r,normalize(vec3(-.62,.62,.55)),vec3(0,1,0),vec2(.34,.46),b)*.95+box(r,normalize(vec3(.88,.22,.42)),vec3(0,1,0),vec2(.09,.62),b)*.62+box(r,normalize(vec3(.1,-.8,.55)),vec3(0,0,1),vec2(.6,.10),b*1.6)*.16+box(r,normalize(vec3(.05,.96,.25)),vec3(1,0,0),vec2(.5,.16),b)*.45;
hi*=mix(.20,1.,gloss)*mix(.55,1.,A);c=mix(c,vec3(1.),clamp(hi,0.,1.));
float g=exp(-pow((P.x*.8+P.y*.5-sweep)/.11,2.));c+=g*gloss*.16;
if(coat>.5)c=mix(c,vec3(1.,.985,.96),exp(-T/.018)*.5);
gl_FragColor=vec4(clamp(c,0.,1.)*a,a);}`;
const LV = `precision highp float;attribute vec3 a,b,n;attribute vec4 k;uniform mat3 R;uniform vec4 V;uniform vec2 px;uniform float draw,thick,front;varying float s,al,kd;
vec4 pr(vec3 q){vec3 P=R*q;return vec4((P.xy+V.zw)*V.xy*(3.9/(3.9-P.z*.55)),0,1);}
void main(){float t=clamp((draw-k.w)*9.,0.,1.);vec3 e=mix(a,b,t*k.x);vec4 A=pr(a),B=pr(b),E=pr(e);vec2 d=(B.xy-A.xy)*px;d=length(d)>.001?normalize(d):vec2(1,0);float w=(k.z<.5?thick:k.z<1.5?thick*1.15:thick*.9);
E.xy+=vec2(-d.y,d.x)*k.y*(w+1.)/px;float z=normalize(R*n).z;s=k.y*(w+1.);kd=k.z;al=(k.z<.5?mix(.16,.92,smoothstep(-.12,.25,z)):k.z<1.5?mix(.35,.9,smoothstep(-.2,.3,z)):.75)*step(.001,t);
float gone=k.z<1.5?smoothstep(front-.02,front+.10,e.y):1.-smoothstep(-1.1,-.4,front);al*=1.-gone;gl_Position=E;}`;
const LF = `precision highp float;varying float s,al,kd;uniform float thick,fade;uniform vec3 ink,ink2;void main(){float a=(1.-smoothstep(thick-.4,thick+.8,abs(s)))*al*fade;vec3 c=kd>.5&&kd<1.5?ink2:ink;gl_FragColor=vec4(c*a,a);}`;
export class Tooth {
  constructor(c, o = {}) { this.c = c; const g = this.g = c.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: true, preserveDrawingBuffer: !!o.keep }); if (!g) return; const s = build();
    const pr = (v, f) => { const p = g.createProgram(); for (const [t, x] of [[g.VERTEX_SHADER, v], [g.FRAGMENT_SHADER, f]]) { const h = g.createShader(t); g.shaderSource(h, x); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(h)); g.attachShader(p, h); } g.linkProgram(p); const u = {}; for (let i = 0; i < g.getProgramParameter(p, g.ACTIVE_UNIFORMS); i++) { const n = g.getActiveUniform(p, i).name; u[n] = g.getUniformLocation(p, n); } return { p, u }; };
    const bf = (d, t = g.ARRAY_BUFFER) => { const b = g.createBuffer(); g.bindBuffer(t, b); g.bufferData(t, d, g.STATIC_DRAW); return b; };
    this.S = pr(VS, FS); this.L = pr(LV, LF); this.vb = bf(s.solid); this.ib = bf(s.idx, g.ELEMENT_ARRAY_BUFFER); this.lb = bf(s.lines); this.ni = s.idx.length; this.nl = s.lines.length / 13; this.ok = true; }
  attrs(P, b, list, stride) { const g = this.g; g.bindBuffer(g.ARRAY_BUFFER, b); for (let i = 0; i < 8; i++) g.disableVertexAttribArray(i); let o = 0; for (const [n, k] of list) { const l = g.getAttribLocation(P.p, n); if (l >= 0) { g.enableVertexAttribArray(l); g.vertexAttribPointer(l, k, g.FLOAT, false, stride * 4, o * 4); } o += k; } }
  draw(p, turn = 0, size) { if (!this.ok) return; const g = this.g, c = this.c, D = Math.min(devicePixelRatio || 1, 2), w = size || Math.round(c.clientWidth * D), h = size || Math.round(c.clientHeight * D); if (!w || !h) return; if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    const blue = ss(.14, .38, p), coat = ss(.54, .80, p), gl = ss(.76, .92, p), tilt = this.tilt ?? .16, y = turn - .34, cy = Math.cos(y), sy = Math.sin(y), cx = Math.cos(tilt), sx = Math.sin(tilt);
    const R = [cy, sx * sy, -cx * sy, 0, cx, sx, sy, -sx * cy, cx * cy], k = (this.zoom || 1) / 1.24, V = [k * Math.min(1, h / w), k * Math.min(1, w / h), 0, .06];
    g.viewport(0, 0, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.enable(g.DEPTH_TEST); g.depthFunc(g.LEQUAL);
    const front = mix(1.12, -.24, coat), cut = mix(1.1, -1.2, blue), rootsUp = mix(1.2, -1.2, ss(.62, .86, p)), T = this.S, f = (n, ...v) => g['uniform' + v.length + 'f'](T.u[n], ...v);
    g.useProgram(T.p); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, this.ib); this.attrs(T, this.vb, [['p', 3], ['n', 3], ['ao', 1]], 7); g.uniformMatrix3fv(T.u.R, false, R); f('V', ...V); f('sweep', mix(-1.5, 1.6, ss(.82, 1, p)));
    const body = () => g.drawElements(g.TRIANGLES, this.ni, g.UNSIGNED_SHORT, 0), flat = ss(0, .1, blue);
    f('front', 2); f('coat', 0); f('gloss', mix(.38, .62, gl)); f('cut', cut); f('cutUp', rootsUp); f('base', .985, mix(.94, .925, coat), mix(.86, .82, coat)); f('shade', .80, .62, .52); body();
    if (coat > 0) { f('coat', 1); f('front', front); f('gloss', mix(.75, 1, gl)); f('base', 1, .985, .955); f('shade', .80, .70, .68); body(); }
    if (blue > 0 && p < .9) { const U = this.L; g.disable(g.DEPTH_TEST); g.useProgram(U.p); this.attrs(U, this.lb, [['a', 3], ['b', 3], ['n', 3], ['k', 4]], 13); g.uniformMatrix3fv(U.u.R, false, R); g.uniform4f(U.u.V, ...V); g.uniform2f(U.u.px, w / 2, h / 2); g.uniform1f(U.u.draw, blue * 1.12 + .0); g.uniform1f(U.u.thick, Math.max(.7, Math.min(w, h) / 900)); g.uniform1f(U.u.front, mix(1.2, -1.3, ss(.54, .86, p))); g.uniform1f(U.u.fade, flat); g.uniform3f(U.u.ink, ...(this.ink || [.16, .39, .58])); g.uniform3f(U.u.ink2, ...(this.ink2 || [.87, .36, .38])); g.drawArrays(g.TRIANGLES, 0, this.plain ? shape.body : this.nl); } }
}
globalThis.Tooth3D = Tooth; // also used inside the mirror and the scan (round.js)
// ---- on a page ----
for (const c of document.querySelectorAll('canvas[data-tooth]')) { let t, seen = false, turn = 0, last = 0, was = -1; const still = matchMedia('(prefers-reduced-motion:reduce)').matches, box = c.closest('.pin,[data-view]'), stop = document.querySelector(`[data-tooth-stop]`); let go = !still;
  const step = now => { if (!seen) return; requestAnimationFrame(step); const dt = Math.min(.05, (now - last) / 1000); last = now; const p = still ? 1 : box?.p ?? 1; stop?.classList.toggle('on', !still && p > .9); if (go) turn += dt * .42 * ss(.88, 1, p); if (p < .88) { turn = Math.atan2(Math.sin(turn), Math.cos(turn)); turn *= Math.exp(-dt * 5); if (Math.abs(turn) < .001) turn = 0; } if (p !== was || turn || still) { was = p; t.draw(p, turn); } };
  addEventListener('resize', () => { was = -1; }); stop?.addEventListener('click', () => { go = !go; stop.setAttribute('aria-pressed', !go); stop.textContent = go ? 'Pause' : 'Play'; });
  new IntersectionObserver(e => { const on = e.at(-1).isIntersecting; if (on && !t) t = new Tooth(c); if (on && !seen && t.ok) { seen = true; last = performance.now(); requestAnimationFrame(step); } else if (!on) seen = false; }, { rootMargin: '40% 0px' }).observe(c); }
