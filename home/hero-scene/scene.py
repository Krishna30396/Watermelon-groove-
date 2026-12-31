# The giant tooth with a tiny crew, for the pink opening. Modelled from scratch, no outside models.
# blender -b --factory-startup -P home/hero-scene/scene.py -- <out.png> <size> <samples> [x0,y0,x1,y1 crop] [threads]
import bpy, os, sys, math, numpy as np, random
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; OUT, SIZE, SPP = A[0], int(A[1]), int(A[2]); CROP = [float(q) for q in A[3].split(',')] if len(A) > 3 and A[3] != '-' else None
try: import openvdb as vdb
except ImportError: import pyopenvdb as vdb
SIM = os.environ.get('SIM'); CACHE = os.environ.get('CLOTHES', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloth')); rng = np.random.default_rng(7); random.seed(7); V = lambda *a: np.array(a, dtype=np.float32)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
# ---------- shapes as distance fields ----------
def unit(v): v = np.asarray(v, np.float32); return v / (np.linalg.norm(v) + 1e-9)
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def cap(P, a, b, ra, rb=None):
    rb = ra if rb is None else rb; ab = b - a; t = np.clip(((P - a) @ ab) / (ab @ ab + 1e-9), 0, 1)
    return np.linalg.norm(P - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
def ell(P, c, r, R=None):
    q = P - c
    if R is not None: q = q @ R
    r = np.asarray(r, np.float32); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1) + 1e-9; return k0 * (k0 - 1) / k1
def frame(f, up):  # columns: right, forward, up
    f = unit(f); r = unit(np.cross(f, up)); return np.stack([r, f, unit(np.cross(r, f))], 1).astype(np.float32)
def mesh(name, fn, lo, hi, vox, mat, smooth=0, force=False):
    if SIM and not force: return None
    lo, hi = np.array(lo, np.float32), np.array(hi, np.float32); n = np.ceil((hi - lo) / vox).astype(int) + 1
    out = np.empty(n, np.float32); xs = [lo[i] + np.arange(n[i], dtype=np.float32) * vox for i in range(3)]; Y, Z = np.meshgrid(xs[1], xs[2], indexing='ij')
    for i in range(0, n[0], 24):
        X = xs[0][i:i + 24]; P = np.empty((len(X), n[1], n[2], 3), np.float32); P[..., 0] = X[:, None, None]; P[..., 1] = Y; P[..., 2] = Z; out[i:i + 24] = fn(P)
    g = vdb.FloatGrid(4 * vox); g.copyFromArray(np.clip(out, -4 * vox, 4 * vox)); pts, tri, quad = g.convertToPolygons(0., 0.) if hasattr(g, 'convertToPolygons') else (*g.convertToQuads(0.)[:1], np.empty((0, 3), int), g.convertToQuads(0.)[1])
    pts = pts * vox + lo; me = bpy.data.meshes.new(name); me.from_pydata(pts.tolist(), [], [t[::-1] for t in tri.tolist()] + [q[::-1] for q in quad.tolist()]); me.update()
    vol = sum(p.center.dot(p.normal) * p.area for p in me.polygons)
    if vol < 0: me.flip_normals(); print('FLIP', name) if force else None
    return put(name, me, mat, smooth)
def put(name, me, mat, smooth=0):
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mat)
    if smooth: m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = smooth
    return o
# ---------- materials ----------
def mat(name, col, rough=.5, metal=0, coat=0, sss=0, sheen=0, bump=None, trans=0, ior=1.5, spec=.5):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; p = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); I = p.inputs
    for k, x in {'Base Color': (*col, 1), 'Roughness': rough, 'Metallic': metal, 'Coat Weight': coat, 'Coat Roughness': .03, 'Subsurface Weight': sss, 'Sheen Weight': sheen, 'Transmission Weight': trans, 'IOR': ior, 'Specular IOR Level': spec}.items(): I[k].default_value = x
    if sss: I['Subsurface Radius'].default_value = (.06, .03, .02); I['Subsurface Scale'].default_value = .5
    if bump:
        co = t.nodes.new('ShaderNodeTexCoord'); n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump[0]; n.inputs['Detail'].default_value = 5; b = t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump[1]; b.inputs['Distance'].default_value = bump[2]
        t.links.new(co.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs[0], b.inputs['Height']); t.links.new(b.outputs[0], I['Normal'])
    return m
lin = lambda h: tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 3294.6 for i in (0, 2, 4))
ENAMEL = mat('enamel', (.90, .893, .885), .10, coat=1, sss=.08); CLOTH = mat('cloth', lin('AC2650'), .86, sheen=.18, bump=(240, .35, .003)); CAPM = mat('capm', lin('9C1F45'), .85, sheen=.3, bump=(260, .25, .002))
GLOVE = mat('glove', (.86, .87, .88), .42, sss=.1); MASK = mat('mask', (.84, .88, .9), .8, bump=(300, .2, .001)); SHOE = mat('shoe', (.85, .84, .83), .38); SOLE = mat('sole', (.45, .1, .19), .6)
GOLD = mat('gold', (1., .70, .64), .11, metal=1); GOLDP = mat('goldp', (1., .68, .61), .07, metal=1); PLUSH = mat('plush', (.97, .96, .96), .9); WOOD = mat('wood', (.93, .78, .68), .35, coat=.4)
FOAM = mat('foam', (.95, .95, .96), .35, sss=.35); WATER = mat('water', (1, 1, 1), .0, trans=1, ior=1.33); EYE = mat('eye', (.03, .015, .01), .08, coat=1); BRIS = mat('bris', (.96, .93, .93), .5, sss=.2); TOWEL = mat('towel', (.93, .92, .92), .95, sheen=.5, bump=(140, .7, .006))
SKIN = [mat('skin%d' % i, c, .48, sss=.18, bump=(120, .06, .001)) for i, c in enumerate([(.60, .34, .23), (.30, .145, .085), (.72, .45, .33), (.44, .235, .145)])]; BROW = mat('brow', (.03, .017, .012), .7); HAIR = mat('hair', (.022, .012, .009), .45, bump=(90, .8, .006))
I_ = next(n for n in PLUSH.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs; I_['Emission Color'].default_value = (1, .95, .96, 1); I_['Emission Strength'].default_value = .16
# ---------- the tooth ----------
CX = .063; B0 = .93
cusps = [(-.53, -.30, 1.98, .55), (.53, -.30, 1.99, .55), (-.50, .40, 1.93, .53), (.50, .40, 1.91, .53)]
def tooth(P):
    q = P - V(CX, 0, 0); d = None
    for x, y, z, r in cusps:
        c = cap(q, V(x * .56, y * .56, 1.28), V(x, y, z), .40, r); d = c if d is None else smin(d, c, .42)
    d = smin(d, ell(q, V(0, 0, 1.50), (.86, .78, .56)), .40); return np.maximum(d, B0 - .06 - P[..., 2])
mesh('tooth', tooth, (-1.3, -1.2, .8), (1.45, 1.25, 2.75), .02, ENAMEL, 12)
def top(x, y):  # height of the enamel at a point
    z = np.linspace(2.75, 1.0, 900, dtype=np.float32); P = np.stack([np.full(900, x), np.full(900, y), z], -1).astype(np.float32); return float(z[np.argmax(tooth(P) < 0)])
def side(y, z):
    x = np.linspace(-1.6, 0, 900, dtype=np.float32); P = np.stack([x, np.full(900, y), np.full(900, z)], -1).astype(np.float32); return float(x[np.argmax(tooth(P) < 0)])
# ---------- pedestal, turned metal ----------
def lathe(name, prof, m, seg=256):
    n = len(prof); v = [(CX + r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for r, z in prof for i in range(seg)]
    f = [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(n - 1) for i in range(seg)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update(); return put(name, me, m)
def rounded(pts, r=.022, k=7):
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        a, b, c = map(np.array, (a, b, c)); p, q = b + unit(a - b) * r, b + unit(c - b) * r
        for t in np.linspace(0, 1, k): out.append(tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q))
    return out + [pts[-1]]
lathe('collar', rounded([(.3, .99), (.735, .99), (.735, .87), (.705, .85), (.705, .40), (.735, .38), (.735, .30), (.64, .27), (.64, .19), (.735, .16), (.735, .06), (.64, .03), (.64, -.3)]), GOLD)
# ---------- people ----------
def ik(a, c, l1, l2, hint):
    d = c - a; L = min(np.linalg.norm(d), (l1 + l2) * .995); u = unit(d); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(l1 * l1 - x * x, 0)); s = np.asarray(hint, np.float32); s = unit(s - u * (s @ u)); return a + u * x + s * h, a + u * L
def person(n, at, yaw, H, pelvis, chest, head, look, hands, grips, feet, skin, knees=((0, -1, 0), (0, -1, 0)), elbows=((-.6, .5, -.6), (.6, .5, -.6)), kneel=None):
    """Pose in a body of height 1 facing -y. hands are wrist targets; grips are handle directions or None for a flat palm."""
    pelvis, chest, head = (V(*q) for q in (pelvis, chest, head)); spine = unit(chest - pelvis); face = unit(V(*look)); side_ = unit(np.cross(V(0, -1, 0), V(0, 0, 1))) * 1.0; side_ = V(-1, 0, 0)
    sh = [chest + side_ * s * .098 + spine * .035 for s in (1, -1)]; hp = [pelvis + side_ * s * .048 for s in (1, -1)]; hands = [V(*h) for h in hands]; feet = [V(*f) for f in feet]
    el, wr = [], []
    for i in (0, 1):
        t = hands[i].copy()
        for _ in range(12):
            e, w_ = ik(sh[i], t, .172, .158, elbows[i])
            if grips[i] is None:
                if np.linalg.norm(w_ - hands[i]) > .012: print('REACH palm', n, i, np.linalg.norm(w_ - hands[i]))
                break
            t = hands[i] - unit(w_ - e) * .042
        if grips[i] is not None and np.linalg.norm(w_ + unit(w_ - e) * .042 - hands[i]) > .012: print('REACH', n, i, np.linalg.norm(w_ + unit(w_ - e) * .042 - hands[i]))
        el.append(e); wr.append(w_)
    kn = [ik(hp[i], feet[i], .245, .235, knees[i]) for i in (0, 1)]; an = [k[1] for k in kn]; kn = [k[0] for k in kn]
    ph = rng.uniform(0, 6, 8); R = frame(face, V(0, 0, 1)); HR = R
    def folds(P):
        w = .0042 * np.sin(38 * P[..., 2] + 9 * P[..., 0] + 2.2 * np.sin(15 * P[..., 0] + ph[0]) + ph[1]) * np.sin(13 * P[..., 1] + 11 * P[..., 0] + ph[2])
        for j, (c, ax, r, a, fr) in enumerate([(el[0], hands[0] - sh[0], .062, .0062, 105), (el[1], hands[1] - sh[1], .062, .0062, 105), (kn[0], an[0] - hp[0], .085, .0068, 82), (kn[1], an[1] - hp[1], .085, .0068, 82), (an[0], an[0] - kn[0], .062, .0075, 95), (an[1], an[1] - kn[1], .062, .0075, 95), ((pelvis + chest) / 2, chest - pelvis, .10, .0056, 62), (hp[0], kn[0] - hp[0], .07, .005, 85), (hp[1], kn[1] - hp[1], .07, .005, 85)]):
            q = P - c; s = q @ unit(ax); k_ = np.sin(.5 * fr * s + 1.5 * np.sin(21 * q[..., 0] + 15 * q[..., 1] + 9 * q[..., 2] + ph[j % 8]) + ph[(j + 3) % 8]); w = w + 1.55 * a * (1 - 2.1 * np.sqrt(np.abs(k_) + .02)) * (.55 + .45 * np.sin(31 * q[..., 1] - 23 * q[..., 0] + ph[(j + 5) % 8])) * np.exp(-(q * q).sum(-1) / (r * r * 1.25))
        return w
    TR = frame(np.cross(side_, spine) * 1.0, spine); TR = np.stack([side_, unit(np.cross(spine, side_)), spine], 1).astype(np.float32)
    def legs(P, g=0., flare=0.):
        d = ell(P, pelvis + spine * .01, (.088 + g, .068 + g, .075 + g), TR)
        for i in (0, 1): d = smin(d, smin(cap(P, hp[i], kn[i], .056 + g, .038 + g), cap(P, kn[i], an[i] - unit(kn[i] - an[i]) * .02, .038 + g, .026 + g + flare), .03), .03)
        return d
    def trunk(P, g=0., hem=False):
        m = (pelvis + chest) / 2; d = smin(ell(P, chest + spine * .005, (.100 + g, .066 + g, .090 + g), TR), ell(P, m, (.084 + g, .063 + g, .105 + g), TR), .06); d = smin(d, ell(P, pelvis + spine * .005, (.094 + g, .075 + g, .078 + g), TR), .05)
        if hem: d = smin(d, cap(P, pelvis, pelvis - spine * .06, .088 + g, .096 + g), .05)
        d = smin(d, cap(P, chest + spine * .055, chest + spine * .10, .046 + g * .6, .030 + g * .6), .04)
        for i in (0, 1): d = smin(d, smin(cap(P, sh[i], el[i], .036 + g, .026 + g), cap(P, el[i], wr[i], .026 + g, .019 + g), .018), .032)
        return d
    nb = chest + spine * .075
    def skinf(P):
        q = (P - head) @ HR; e = lambda c, r: ell(q, V(*c), r)
        d = smin(e((0, -.004, .012), (.049, .060, .058)), e((0, .022, -.030), (.037, .036, .041)), .03); d = smin(d, cap(P, nb, head + HR @ V(0, -.018, -.03), .031, .029), .02)
        d = smin(d, e((0, .056, .010), (.036, .010, .008)), .014)
        for s in (1, -1): d = np.maximum(d, -e((s * .0195, .064, -.002), (.0125, .0105, .0075))); d = smin(d, e((s * .024, .040, -.018), (.017, .017, .014)), .016); d = smin(d, e((s * .050, -.006, -.006), (.006, .013, .019)), .004)
        return smin(d, cap(q, V(0, .057, .002), V(0, .070, -.020), .0062, .0088), .010)
    def capf(P):
        q = (P - head) @ HR; d = ell(q, V(0, -.008, .022), (.058, .068, .064)); d = d + .0022 * np.sin(70 * q[..., 0] + 3 * np.sin(40 * q[..., 2])) * (q[..., 2] > 0); cut = .016 - q[..., 2] - .30 * np.maximum(-q[..., 1], 0) + .0
        return np.maximum(d, cut + .012)
    def hairf(P):
        q = (P - head) @ HR; d = ell(q, V(0, -.012, .008), (.0525, .061, .060)); d = d + .0012 * np.sin(260 * q[..., 0] + 5 * np.sin(60 * q[..., 2])); return np.maximum(np.maximum(d, q[..., 1] - .012 - .5 * np.maximum(q[..., 2], 0)), -.046 - q[..., 2])
    def maskf(P):
        q = (P - head) @ HR; d = smin(ell(q, V(0, .024, -.030), (.043, .047, .044)), ell(q, V(0, .058, -.020), (.018, .019, .026)), .022); d = d + .0011 * np.sin(330 * q[..., 2]); d = np.maximum(np.maximum(d, q[..., 2] + .009 - .25 * np.maximum(q[..., 1] - .05, 0)), .012 - q[..., 1]); 
        for s in (1, -1):
            for z in (-.014, -.046): d = np.minimum(d, cap(q, V(s * .040, .020, z), V(s * .054, -.010, -.010), .0014))
        return d
    def gloves(P):
        d = None
        for i in (0, 1):
            f = unit(wr[i] - el[i]); g = cap(P, wr[i] - f * .020, wr[i] + f * .010, .0245, .021); c = wr[i] + f * .042
            if grips[i] is not None:
                a = unit(V(*grips[i])); a = unit(a); n_ = unit(np.cross(a, f)); fw = unit(np.cross(n_, a)); g = smin(g, ell(P, wr[i] + f * .026, (.030, .017, .028), np.stack([a, n_, fw], 1)), .014)
                for j in range(4):
                    o = c + a * (j - 1.5) * .0158; pr = None
                    for t in (-2.2, -1.1, -.1, .9, 1.7):
                        p = o + (n_ * math.cos(t) + fw * -math.sin(t) * -1) * .0185
                        if pr is not None: g = smin(g, cap(P, pr, p, .0083), .0035)
                        pr = p
                g = smin(g, cap(P, wr[i] + f * .02 - n_ * .012 + a * .016, c - n_ * .018 + fw * .014 + a * .024, .0100, .0085), .006)
            else:
                n_ = V(0, 0, 1); f = unit(V(f[0], min(f[1], 0) - .8, -.34)); a = unit(np.cross(f, n_)); g = smin(g, ell(P, wr[i] + f * .036, (.028, .040, .014), np.stack([a, f, n_], 1)), .014)
                for j in range(4): b = wr[i] + f * .064 + a * (j - 1.5) * .0145; g = smin(g, cap(P, b, b + f * (.036 - .006 * abs(j - 1.4)) + a * (j - 1.5) * .003 - n_ * .010, .0082, .0070), .004)
                g = smin(g, cap(P, wr[i] + f * .02 + a * .02, wr[i] + f * .052 + a * .040 - n_ * .006, .0095, .008), .006)
            d = g if d is None else np.minimum(d, g)
        return d
    def shoes(P, sole=False):
        d = None
        for i in (0, 1):
            t = V(*((kneel or {}).get(i) or (side_[0] * (.018 if i == 0 else -.018), -1, 0))); t = unit(t); up = V(0, 0, 1) if not (kneel or {}).get(i) else unit(np.cross(np.cross(t, unit(kn[i] - an[i])), t)); r_ = unit(np.cross(t, up)); up = unit(np.cross(r_, t)); Q = np.stack([r_, t, up], 1); c = an[i] - up * .018
            b = smin(ell(P, c + t * .062 + up * -.002, (.036, .050, .026), Q), ell(P, c - t * .002 + up * .006, (.031, .040, .034), Q), .03); z = (P - c) @ up; b = np.maximum(b, -.020 - z)
            if sole: b = np.maximum(np.maximum(b - .004, -.030 - z), z + .014)
            d = b if d is None else np.minimum(d, b)
        return d
    J = np.stack([*sh, *el, *wr, *hands, *hp, *kn, *an, pelvis, chest, head]); lo, hi = J.min(0) - .14, J.max(0) + .14; vx = .0042
    hl, hh = head - .11, head + .11; g_ = np.stack(wr); s_ = np.stack(an)
    BL, BH = J.min(0) - .15, J.max(0) + .15; Mw = Matrix.Translation(at) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Scale(H, 4)
    if SIM and SIM != n: return Mw, [Vector(w.tolist()) for w in wr], None
    if SIM: dress(n, legs, trunk, dict(wr=wr, el=el, an=an, kn=kn, pelvis=pelvis, chest=chest, spine=spine, head=head), BL, BH); sys.stdout.flush(); os._exit(0)
    os_ = [garment(n, 'legs'), garment(n, 'top'), mesh(n + 'sk', skinf, np.minimum(hl, nb - .05), np.maximum(hh, nb + .05), .0024, skin, 2), mesh(n + 'cp', capf, hl, hh, .0026, CAPM, 2), mesh(n + 'hr', hairf, hl, hh, .0024, HAIR, 1), mesh(n + 'mk', maskf, hl, hh, .0022, MASK, 1), mesh(n + 'gl', gloves, g_.min(0) - .14, g_.max(0) + .14, .0034, GLOVE, 2),
        mesh(n + 'so', lambda P: shoes(P, True), s_.min(0) - .13, s_.max(0) + .13, .0036, SOLE, 1), mesh(n + 'st', shoes, s_.min(0) - .13, s_.max(0) + .13, .0036, SHOE, 2)]
    for s in (1, -1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0088, segments=24, ring_count=16, location=tuple(head + HR @ V(s * .0195, .0545, -.002))); e = bpy.context.object; e.data.materials.append(EYE); bpy.ops.object.shade_smooth(); os_.append(e)
        os_.append(mesh(n + 'br', lambda P, s=s: cap((P - head) @ HR, V(s * .010, .0655, .0105), V(s * .030, .0570, .0125), .0024, .0015), hl, hh, .0022, BROW, 1))
    M = Matrix.Translation(at) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Scale(H, 4)
    for o in os_: o.matrix_world = M @ o.matrix_world
    return M, [Vector(w.tolist()) for w in wr], [Vector(unit(wr[i] - el[i]).tolist()) for i in (0, 1)]
def garment(n, k):  # the finished cloth, from the simulation
    z = dict(np.load(os.path.join(CACHE, f'{n}-{k}.npz'))); E_ = {}
    for q in z['f'].tolist():
        for a, b in zip(q, q[1:] + q[:1]): E_[(min(a, b), max(a, b))] = E_.get((min(a, b), max(a, b)), 0) + 1
    nb_ = {}
    for (a, b), c in E_.items():
        if c == 1: nb_.setdefault(a, []).append(b); nb_.setdefault(b, []).append(a)
    ed = np.array([a for a in nb_ if len(nb_[a]) == 2]); L_ = np.array([nb_[a] for a in ed])
    for _ in range(30): z['v'][ed] = .5 * z['v'][ed] + .25 * (z['v'][L_[:, 0]] + z['v'][L_[:, 1]])  # clean hems and necklines
    me = bpy.data.meshes.new(n + k); me.from_pydata(z['v'].tolist(), [], z['f'].tolist()); me.update(); o = put(n + k, me, CLOTH)
    m = o.modifiers.new('sm', 'SMOOTH'); m.factor = .4; m.iterations = 1; m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .0055; m.offset = 1; m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 1; return o
def dress(n, legs, trunk, K, lo, hi):
    U = 1.75; os.makedirs(CACHE, exist_ok=True); S.frame_start, S.frame_end = 1, 45; S.gravity = (0, 0, -9.81); nb = K['chest'] + K['spine'] * .085
    def scaled(o): o.data.transform(Matrix.Scale(U, 4)); return o
    def solid(o): o.modifiers.new('c', 'COLLISION'); o.collision.thickness_outer = .006; o.collision.use_culling = True; o.collision.thickness_inner = .03; o.collision.cloth_friction = 12; o.collision.damping = .4
    body = scaled(mesh('body', lambda P: np.minimum(legs(P), trunk(P)), lo, hi, .009, CLOTH, 2, True)); solid(body)
    def cut_legs(c): return any((c - K['an'][i]) @ unit(K['kn'][i] - K['an'][i]) < -.004 and np.linalg.norm(c - K['an'][i]) < .10 for i in (0, 1)) or ((c - (K['pelvis'] + K['spine'] * .055)) @ K['spine'] > 0 and np.linalg.norm(c - K['pelvis'] - K['spine'] * .06) < .135)
    core = lambda c: float(cap(c[None], K['pelvis'], K['chest'], .088, .092)[0])  # never cut the front of the shirt when a hand is close to it
    def cut_top(c): return any((c - K['wr'][i]) @ unit(K['wr'][i] - K['el'][i]) > -.006 and np.linalg.norm(c - K['wr'][i]) < .07 and core(c) > .030 for i in (0, 1)) or (c - (K['pelvis'] - K['spine'] * .062)) @ K['spine'] < 0 and np.linalg.norm(c - K['pelvis']) < .20 or (np.linalg.norm(c - nb) < .075 and (c - nb) @ K['spine'] > -.004 - .55 * max(0, float((c - nb) @ unit(np.cross(K['spine'], V(-1, 0, 0)))) if False else 0))
    for k, fn, cut in (('legs', lambda P: legs(P, .013, .008), cut_legs), ('top', lambda P: trunk(P, .015, True), cut_top)):
        o = mesh(k, fn, lo, hi, .0082, CLOTH, 1, True); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.modifier_apply(modifier='s')
        v = np.array([x.co[:] for x in o.data.vertices], np.float32); f = [list(q.vertices) for q in o.data.polygons]; f = [q for q in f if not cut(v[q].mean(0))]; used = sorted({i for q in f for i in q}); ix = {a: b for b, a in enumerate(used)}
        me = bpy.data.meshes.new(k); me.from_pydata((v[used] * U).tolist(), [], [[ix[i] for i in q] for q in f]); me.update(); bpy.data.objects.remove(o); o = put(k, me, CLOTH); g = o.vertex_groups.new(name='pin')
        if k == 'legs': g.add([i for i, a in enumerate(used) if (v[a] - (K['pelvis'] + K['spine'] * .035)) @ K['spine'] > 0 and np.linalg.norm(v[a] - K['pelvis'] - K['spine'] * .05) < .125], 1, 'REPLACE')
        else: g.add([i for i, a in enumerate(used) if np.linalg.norm(v[a] - nb) < .068], 1, 'REPLACE')
        m = o.modifiers.new('cl', 'CLOTH'); q = m.settings; q.quality = 6; q.mass = .22; q.air_damping = 2; q.tension_stiffness = q.compression_stiffness = 14; q.shear_stiffness = 4; q.bending_stiffness = .12; q.shrink_min = -.040; q.vertex_group_mass = 'pin'
        c = m.collision_settings; c.collision_quality = 3; c.distance_min = .004; c.use_self_collision = False; m.point_cache.frame_start, m.point_cache.frame_end = 1, 45
        for fr in range(1, 31): S.frame_set(fr)
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); w = np.array([x.co[:] for x in e.data.vertices], np.float32); np.savez(os.path.join(CACHE, f'{n}-{k}.npz'), v=w / U, f=np.array([q + [q[-1]] * 0 for q in [list(p.vertices) for p in o.data.polygons]], dtype=object) if False else np.array([list(p.vertices) for p in o.data.polygons if len(p.vertices) == 4])); print('CLOTH', n, k, len(w), 'inside', round(float((fn(np.array(w / U, np.float32)) < -.012).mean()), 3), 'max move', float(np.abs(w - np.array([x.co[:] for x in o.data.vertices])).max()))
        me2 = bpy.data.meshes.new(k + 'fix'); me2.from_pydata(w.tolist(), [], [list(p.vertices) for p in o.data.polygons]); bpy.data.objects.remove(o); solid(put(k + 'fix', me2, CLOTH)) if k == 'legs' else None
def tube(pts, r, m, name='tube', res=10):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new(name, c); S.collection.objects.link(o); c.materials.append(m); return o
def fluffy(at, normal, R, depth, m=PLUSH, n=15000, L=.040, droop=.25):  # a soft plush pad made of short fibres
    if SIM: return
    nrm = Vector(normal).normalized(); q = nrm.to_track_quat('Z', 'Y').to_matrix(); c = bpy.data.curves.new('pad', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .0021; c.bevel_resolution = 0
    for i in range(n):
        a, u, h = rng.uniform(0, 2 * math.pi), rng.uniform(-1, 1), rng.uniform(.75, 1.15); rr = math.sqrt(1 - u * u); d = Vector((rr * math.cos(a), rr * math.sin(a), u)); b = Vector((d.x * R * .8, d.y * R * .8, d.z * depth * .6)); e = b + d * L * h + Vector(rng.normal(0, .006, 3)); mid = (b + e) / 2 + Vector(rng.normal(0, .008, 3))
        s = c.splines.new('POLY'); s.points.add(2)
        for p, v, rad in zip(s.points, (b, mid, e), (1, .9, .45)): p.co = (*(q @ v + Vector(at)), 1); p.radius = rad
    c.materials.append(m); o = bpy.data.objects.new('pad', c); S.collection.objects.link(o); return o
def foam(c, R, n, flat=.55, seed=0):
    n = int(n * 2.4)  # a clump of tiny bubbles melted together
    r = np.random.default_rng(seed); pts = [(V(*c) + V(*(r.normal(0, .45, 3) * V(R, R, R * flat))), R * r.uniform(.07, .24)) for _ in range(n)]
    def f(P):
        d = None
        for p, q in pts: e = np.linalg.norm(P - p, axis=-1) - q; d = e if d is None else smin(d, e, .007)
        return d
    c = V(*c); return mesh('foam', f, c - R * 1.7, c + R * 1.7, .0048, FOAM, 1)
exec(open(__file__.replace('scene.py', 'stage.py'), encoding='utf8').read())
