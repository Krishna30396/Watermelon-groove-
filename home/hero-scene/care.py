# The five rose glass pictures for the treatment cards. Modelled from scratch, see-through background.
# blender -b --factory-startup -P home/hero-scene/care.py -- <out.png> <size> <samples> <crowns|aligners|guards|cleanings|emergencies> [threads]
import os; HERE = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(HERE, 'scene.py')
import sys; A0 = sys.argv[sys.argv.index('--') + 1:]; NAME = A0[3]; TH = int(A0[4]) if len(A0) > 4 else 0; sys.argv = sys.argv[:sys.argv.index('--') + 1] + A0[:3]
exec(open(__file__, encoding='utf8').read().split('# ---------- the tooth ----------')[0])
def nodes(m): t = m.node_tree; return t, next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL')
def gem(name, dark, mid, glow, clear=0.):  # polished rose glass with soft light drifting inside
    m = mat(name, mid, .06, coat=1, sss=.25); t, p, o = nodes(m); L = t.links.new; N = t.nodes.new
    co = N('ShaderNodeTexCoord'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .95; n.inputs['Detail'].default_value = 1.2; n.inputs['Distortion'].default_value = .7; L(co.outputs['Object'], n.inputs['Vector'])
    r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .30, (*dark, 1); e[1].position, e[1].color = .76, (*glow, 1); x = e.new(.52); x.color = (*mid, 1); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color'])
    w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; q = N('ShaderNodeMath'); q.operation = 'POWER'; q.inputs[1].default_value = 2.6; L(w.outputs['Facing'], q.inputs[0])
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; s = [i for i in mx.inputs if i.type == 'RGBA']; L(q.outputs[0], mx.inputs[0]); L(r.outputs[0], s[0]); s[1].default_value = (1, .80, .84, 1); L([i for i in mx.outputs if i.type == 'RGBA'][0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .34
    if clear:
        tr = N('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (1, .80, .85, 1); ms = N('ShaderNodeMixShader'); a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.use_clamp = True; a.inputs[1].default_value = 1 - clear * .4; a.inputs[2].default_value = 1 - clear; L(q.outputs[0], a.inputs[0]); L(a.outputs[0], ms.inputs[0]); L(tr.outputs[0], ms.inputs[1]); L(p.outputs[0], ms.inputs[2]); L(ms.outputs[0], o.inputs[0])
    return m
def aura(name, col=(1, .88, .91), k=1., pw=5.):  # a thin line of light around a shape
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new; o = N('ShaderNodeOutputMaterial'); w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; q = N('ShaderNodeMath'); q.operation = 'POWER'; q.inputs[1].default_value = pw; L(w.outputs['Facing'], q.inputs[0])
    e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = k; tr = N('ShaderNodeBsdfTransparent'); x = N('ShaderNodeMixShader'); L(q.outputs[0], x.inputs[0]); L(tr.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
def lamp(name, col, k): m = mat(name, col, .4); I = nodes(m)[1].inputs; I['Emission Color'].default_value = (*col, 1); I['Emission Strength'].default_value = k; return m
ROSE = gem('rose', lin('B0204F'), lin('DB4A75'), lin('FF9FB6')); CLEAR = gem('clear', lin('B8234F'), lin('E4698A'), lin('FFC0CC'), .62); WHITE = mat('white', (.90, .885, .88), .16, coat=.8, sss=.2)
# ---------- a molar ----------
def top_(P):
    d = None
    for x, y, z, r in [(-.36, -.30, .62, .36), (.36, -.30, .60, .37), (-.36, .30, .60, .36), (.36, .30, .57, .36)]: c = cap(P, V(x * .8, y * .8, .05), V(x, y, z - .12), .40, r); d = c if d is None else smin(d, c, .13)
    for a, b in [((-.62, 0, .92), (.62, 0, .92)), ((-.02, -.72, .90), (.04, .70, .90))]: g = cap(P, V(*a), V(*b), .07); d = -smin(-d, g, .22)
    return d
def molar(P):
    d = smin(top_(P), ell(P, V(0, 0, -.10), (.60, .50, .40)), .28); q = P.copy(); rts = None
    for s in (1, -1):
        for y in (-.16, .22):
            u_ = np.linspace(0, 1, 9); pts = [V(s * (.30 + .52 * u * (1 - u) + .05 * u), y * (1 + .8 * u * (1 - u)), -.25 - 1.28 * u) for u in u_]; rr = [.31 - .235 * u ** 1.15 for u in u_]
            for a, b, ra, rb in zip(pts, pts[1:], rr, rr[1:]): c = cap(q, a, b, ra, rb); rts = c if rts is None else smin(rts, c, .07)
    return smin(d, rts, .20)
BOX = ((-1.15, -1.05, -1.85), (1.15, 1.05, 1.2)); VX = .017; O = []
def add(o): O.append(o); return o
def ball_(p, r, m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=28, location=p); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return add(o)
# ---------- a row of teeth ----------
KIND = [(.205, .60, .17), (.185, .54, .17), (.20, .60, .20), (.215, .52, .24), (.215, .50, .26), (.29, .47, .29), (.29, .45, .29)]  # width, height, depth from the middle out
def spots():
    f = lambda t: V(1.10 * math.sin(t) * (1 + .05 * t * t), -1.25 * math.cos(t) + .16 * max(0, abs(t) - 1.2), 0); T = np.linspace(-2.05, 2.05, 4000); pt = np.stack([f(t) for t in T]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pt, axis=0), axis=1))]); s -= s[len(s) // 2]; out = []; tot = sum(k[0] for k in KIND); sc = min(1.35, s[-1] / tot * .98)
    for sg in (1, -1):
        at = 0
        for w, h, d in KIND: c = (at + w / 2) * sc * sg; i = int(np.argmin(np.abs(s - c))); tn = unit(pt[min(i + 5, 3999)] - pt[max(i - 5, 0)]); out.append((pt[i], tn, w * sc, h, d)); at += w
    return out
SP = spots()
def row(P, g=0., k=.045, up=1):
    d = None
    for c, tn, w, h, dp in SP:
        nr = V(tn[1], -tn[0], 0); q = P - c; x, y, z = q @ tn, q @ nr, q[..., 2] * up; mol = w > .30
        hx, hy, hz, r = w * .5 - .085 + g, dp * .5 - .06 + g * .6, h * .5 - .10 + g, .105; nar = 1 - .16 * np.clip(-z / h + .1, 0, 1); a = np.abs(x) / nar - hx; b = np.abs(y - .05 * np.clip(-z, 0, 1)) - hy * (1 if mol else np.clip(1.05 - .7 * np.clip(z / h, 0, .6), .5, 1.1)); e = np.abs(z) - hz
        s = np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2 + np.maximum(e, 0) ** 2) + np.minimum(np.maximum(np.maximum(a, b), e), 0) - r
        if mol: s = s + .035 * np.exp(-(y / .06) ** 2) * (z > 0)
        d = s if d is None else smin(d, s, k)
    return d
def band(P, r0, r1, z0, z1):  # one smooth horseshoe
    d = None
    pts = sorted(((c, w) for c, _, w, _, _ in SP), key=lambda q: math.atan2(q[0][0], -q[0][1])); p = [q[0] for q in pts]; p[0] = p[0] + unit(p[0] - p[1]) * .10; p[-1] = p[-1] + unit(p[-1] - p[-2]) * .10; best = None
    for a, b in zip(p, p[1:]): ab = (b - a)[:2]; q = P[..., :2] - a[:2]; t = np.clip((q @ ab) / (ab @ ab), 0, 1); e = np.linalg.norm(q - t[..., None] * ab, axis=-1); best = e if best is None else smin(best, e, .05)
    x = best - r0; z = np.abs(P[..., 2] - (z0 + z1) / 2) - (z1 - z0) / 2; r = r1; x, z = x + r, z + r; return np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(x, z), 0) - r
AB = ((-1.65, -1.65, -.62), (1.65, 1.1, .62)); tilt, FW, mid = (0, 0, 0), 3.0, (0, 0, -.33); r3 = np.random.default_rng(5)
if NAME == 'crowns':
    cut = lambda P: .02 + .045 * np.sin(3 * P[..., 0] + 1.2) + .05 * np.abs(P[..., 0])
    add(mesh('stump', lambda P: np.maximum(molar(P) + .012, P[..., 2] - cut(P) - .02), *BOX, VX, ROSE, 6)); shell = lambda P: -smin(-(molar(P) - .045), P[..., 2] - cut(P), .06); add(mesh('cap', lambda P: shell(P - V(0, 0, .10)), *BOX, VX, WHITE, 6)); tilt = (.24, 0, .38)
if NAME == 'cleanings':
    add(mesh('tooth', molar, *BOX, VX, ROSE, 6)); add(mesh('aura', lambda P: molar(P) - .15, (-1.4, -1.3, -2.1), (1.4, 1.3, 1.45), .026, aura('au', k=1.05, pw=6), 8)); tilt = (.20, 0, .30); B_ = aura('bub', (1, .93, .95), .95, 2.6)
    for p, r in [((-1.12, -.5, .95), .13), ((-1.28, -.4, .55), .065), ((1.18, -.5, .30), .10), ((1.02, -.6, 1.12), .075), ((1.28, -.4, -.15), .05), ((-1.2, -.5, -.55), .085), ((-.92, -.6, 1.27), .05), ((1.08, -.5, -.85), .065)]: ball_(p, r, B_)
if NAME == 'emergencies':
    add(mesh('shell', molar, *BOX, VX, CLEAR, 6)); core = lamp('core', (1., .62, .60), .55)
    def pulp(P):
        d = ell(P, V(0, 0, .08), (.30, .22, .20))
        for s in (1, -1): d = smin(d, cap(P, V(s * .16, 0, .15), V(s * .24, 0, .40), .09, .035), .09); d = smin(d, cap(P, V(s * .20, 0, 0), V(s * .42, 0, -.80), .10, .05), .16); d = smin(d, cap(P, V(s * .42, 0, -.80), V(s * .36, 0, -1.40), .05, .02), .12)
        return d
    add(mesh('pulp', pulp, *BOX, VX, core, 3)); tilt = (.16, 0, .22)
if NAME == 'aligners':
    a = add(mesh('low', lambda P: np.maximum(row(P, .015, .05), -(row(P, -.045, .05))), *AB, .0125, CLEAR, 2)); b = add(mesh('up', lambda P: np.maximum(row(P, .015, .05, -1), -(row(P, -.045, .05, -1))), *AB, .0125, CLEAR, 2)); a.location.z = -.40; b.location.z = .46; b.rotation_euler = (-.16, 0, 0); tilt = (.36, 0, .42); FW = 3.35; mid = (0, 0, 0)
if NAME == 'guards':
    a = add(mesh('teeth', lambda P: row(P, 0, .03), *AB, .0125, WHITE, 2)); g = add(mesh('guard', lambda P: band(P, .225, .10, .0, .43), (-1.8, -1.8, -.2), (1.8, 1.3, .6), .0125, CLEAR, 4)); tilt = (.62, 0, .34); FW = 3.35; mid = (0, 0, 0); g.location.z = .02
piv = bpy.data.objects.new('p', None); S.collection.objects.link(piv); piv.rotation_euler = tilt
for o in O: o.parent = piv
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.95, .50, .62, 1); bg.inputs[1].default_value = .42
def area(loc, sx, sy, e, col=(1, 1, 1)): l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = sx, sy, e, col; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
area((-3.4, -3.6, 3.6), 1.4, 2.6, 190); area((3.8, -2.2, 1.6), .5, 3.6, 110); area((0, 1.2, 5), 3, 1.6, 130); area((2.6, 3.2, 1.4), 1.2, 3, 170, (1, .72, .80)); area((-3.2, 2.8, .4), 1, 3, 130, (1, .72, .80)); area((0, -3, -4), 3, 1, 40, (1, .7, .78))
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co; co.location = (mid[0], -11, mid[2]); co.rotation_euler = (math.pi / 2, 0, 0); cam.sensor_width = 36; cam.lens = 36 * 11 / FW
S.render.engine = 'CYCLES'; C = S.cycles; C.samples = SPP; C.use_adaptive_sampling = True; C.adaptive_threshold = .015; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 10; C.transparent_max_bounces = 24; C.sample_clamp_indirect = 5; C.caustics_reflective = C.caustics_refractive = False
S.render.film_transparent = True; S.render.resolution_x = S.render.resolution_y = SIZE; S.view_settings.view_transform = 'Khronos PBR Neutral'
if TH: S.render.threads_mode = 'FIXED'; S.render.threads = TH
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.image_settings.color_depth = '16'; S.render.filepath = OUT; bpy.ops.render.render(write_still=True); print('DONE')
