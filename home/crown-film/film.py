# The crown film. Builds the molar from formulas and renders it with Cycles.
# blender -b --factory-startup -P home/crown-film/film.py -- <out folder> <width> <samples> <frames: 0-239 or 0,40,80> [threads] [model]
import bpy, sys, math, os, time, numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]
OUT, W, SPP = A[0], int(A[1]), int(A[2])
FR = [f for p in A[3].split(',') for f in (range(int(p.split('-')[0]), int(p.split('-')[-1]) + 1))]
THREADS = int(A[4]) if len(A) > 4 else 0
os.makedirs(OUT, exist_ok=True)
ss = lambda a, b, x: (lambda t: t * t * t * (t * (6 * t - 15) + 10))(np.clip((x - a) / (b - a), 0, 1))
smax = lambda a, b, k: np.maximum(a, b) + np.maximum(k - np.abs(a - b), 0) ** 2 / (4 * k)

# ---- shape of the tooth ----
ZM = -.70                                    # edge of the crown
CUSPS = [(-.50, -.44, .66), (.09, -.50, .62), (.60, -.24, .53), (-.44, .44, .72), (.32, .47, .67)]
def height(x, y, soft=.045, slope=.66, drop=0.):
    h = None
    for cx, cy, ch in CUSPS:
        dx, dy = x - cx, y - cy; L = math.hypot(cx - .02, cy); ax, ay = (cx - .02) / L, cy / L
        along, across = dx * ax + dy * ay, -dx * ay + dy * ax          # each cusp has a ridge that runs to the middle
        d = np.sqrt((along * .80) ** 2 + (across * 1.18) ** 2 + .026) - .161
        c = ch - drop - slope * d
        h = c if h is None else smax(h, c, soft)
    for rx, rh in ((-.80, .40), (.86, .34)):                           # rims at the two ends
        d = np.sqrt((x - rx) ** 2 + (np.maximum(np.abs(y) - .22, 0) * .9) ** 2 + .006) - .077
        h = smax(h, rh - drop - 1.0 * d, soft * 1.5)
    return h
def side(x, y, z, inset=0.):
    n = 2.55; rho = (np.abs(x / 1.03) ** n + np.abs(y / .93) ** n + 1e-9) ** (1 / n)
    t = z + .08; prof = np.where(t < 0, 1 - .17 * (t / .62) ** 2, 1 - .135 * (t / .75) ** 2)
    g = lambda gx, s, w, dp: dp * np.exp(-((x - gx) / w) ** 2) * ss(.0, .5, y * s) * ss(-.62, .45, z)
    return (rho - prof) * .95 + g(-.21, -1, .14, .055) + g(.37, -1, .13, .04) + g(-.05, 1, .14, .05) + inset
def f_out(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    return smax(side(x, y, z), (z - height(x, y)) * .8, .20)
def f_core(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    return smax(side(x, y, z, .135 + .10 * ss(ZM, .6, z)), (z - height(x, y, .22, .52, .20)) * .85, .20)
def solve(f, d):
    lo = np.zeros(d.shape[:-1]); hi = np.full(d.shape[:-1], np.nan)
    for r in np.linspace(.1, 1.7, 70):
        v = f(d * r) > 0; hi = np.where(np.isnan(hi) & v, r, hi); lo = np.where(np.isnan(hi), r, lo)
    hi = np.where(np.isnan(hi), 1.7, hi)
    for _ in range(22):
        m = (lo + hi) / 2; v = f(d * m[..., None]) > 0; hi = np.where(v, m, hi); lo = np.where(v, lo, m)
    return d * ((lo + hi) / 2)[..., None]
def grad(f, p, e=2e-3):
    g = np.stack([f(p + np.eye(3)[i] * e) - f(p - np.eye(3)[i] * e) for i in range(3)], -1)
    return g / np.linalg.norm(g, axis=-1, keepdims=True)

N, S = 7, 22                                # squares along each side, and steps inside a square
def dirs(face, a, b):
    ta, tb = np.tan(a * math.pi / 4 * .96) / math.tan(math.pi / 4 * .96), np.tan(b * math.pi / 4 * .96) / math.tan(math.pi / 4 * .96)
    top = .78
    if face == 0: d = np.stack([ta, tb, np.full_like(ta, top)], -1)
    else:                                    # the four walls run from the top edge to the edge of the crown
        q = [(1, 0), (0, 1), (-1, 0), (0, -1)][face - 1]
        x, y = q[0] - q[1] * ta, q[1] + q[0] * ta; l = np.hypot(x, y); ux, uy = x / l, y / l
        n = 2.55; k = 1 - .17 * ((ZM + .08) / .62) ** 2; R = k / (np.abs(ux / 1.03) ** n + np.abs(uy / .93) ** n) ** (1 / n)
        e0, e1 = np.arctan2(top, l), np.arctan2(ZM, R); e = e0 + (e1 - e0) * (1 - b) / 2
        d = np.stack([ux * np.cos(e), uy * np.cos(e), np.sin(e)], -1)
    return d / np.linalg.norm(d, axis=-1, keepdims=True)
i = np.arange(N); s = np.arange(S + 1) / S
D = []
for face in range(5):
    I, J, U, V = np.meshgrid(i, i, s, s, indexing='ij')
    D.append(dirs(face, (I + U) / N * 2 - 1, (J + V) / N * 2 - 1).reshape(N * N, S + 1, S + 1, 3))
D = np.concatenate(D); C = len(D)            # C squares, each (S+1) x (S+1) points
UV = np.broadcast_to(np.stack(np.meshgrid(s, s, indexing='ij'), -1), (C, S + 1, S + 1, 2))
P = solve(f_out, D); NR = grad(f_out, P)
flat = lambda a: a.reshape(-1, a.shape[-1])
core = solve(f_core, D); coreN = grad(f_core, core)
mid = P[:, S // 2, S // 2]; midN = NR[:, S // 2, S // 2]

q = np.arange((S + 1) ** 2).reshape(S + 1, S + 1)
Q = np.stack([q[:-1, :-1], q[1:, :-1], q[1:, 1:], q[:-1, 1:]], -1).reshape(-1, 4)
if np.dot(np.cross(P[0].reshape(-1, 3)[Q[0][1]] - P[0].reshape(-1, 3)[Q[0][0]], P[0].reshape(-1, 3)[Q[0][3]] - P[0].reshape(-1, 3)[Q[0][0]]), NR[0, 0, 0]) < 0: Q = Q[:, ::-1]
rim = np.concatenate([q[:-1, 0], q[-1, :-1], q[1:, -1][::-1], q[0, 1:][::-1]]); M = (S + 1) ** 2

def mesh(name, v, f, n, attrs, mat):
    m = bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co', v.astype('f').ravel())
    k = f.shape[1]; m.loops.add(f.size); m.loops.foreach_set('vertex_index', f.astype('i').ravel())
    m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype='i'))
    for a, x in attrs.items(): m.attributes.new(a, 'FLOAT', 'POINT').data.foreach_set('value', x.astype('f').ravel())
    m.update(calc_edges=True); m.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); m.materials.append(mat)
    if n is not None: m.normals_split_custom_set_from_vertices(n.astype('f'))
    return m

# ---- materials ----
def nodes(m): m.use_nodes = True; t = m.node_tree; t.nodes.clear(); return t
def add(t, kind, **kw):
    n = t.nodes.new(kind)
    for k, v in kw.items():
        if k.startswith('_'): setattr(n, k[1:], v)
        else:
            key = k.replace('__', ' ')
            n.inputs[int(k[1:]) if k[0] == 'i' and k[1:].isdigit() else key].default_value = v
    return n
def mth(t, op, a, b=None, c=None, clamp=False):
    n = t.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for k, x in enumerate((a, b, c)):
        if x is None: continue
        if isinstance(x, (int, float)): n.inputs[k].default_value = x
        else: t.links.new(x, n.inputs[k])
    return n.outputs[0]
def ceramic(t, col, rough, sss, coat):
    p = add(t, 'ShaderNodeBsdfPrincipled', Base__Color=(*col, 1), Roughness=rough, IOR=1.55, Subsurface__Weight=sss, Subsurface__Radius=(1, .62, .38), Subsurface__Scale=.11, Coat__Weight=coat, Coat__Roughness=.035, Coat__IOR=1.55)
    p.subsurface_method = 'BURLEY'
    no = add(t, 'ShaderNodeTexNoise', Scale=5.5, Detail=3.); tc = add(t, 'ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], no.inputs['Vector'])
    bp = add(t, 'ShaderNodeBump', Strength=.10, Distance=.02); t.links.new(no.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], p.inputs['Normal'])
    return p, tc
shell = bpy.data.materials.new('layer'); t = nodes(shell); L = t.links.new
cer, tc = ceramic(t, (.86, .765, .63), .20, .55, 1.)
sep = add(t, 'ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sep.inputs[0])       # a little warmer near the edge, clearer at the tips
rmp = add(t, 'ShaderNodeValToRGB'); rmp.color_ramp.elements[0].color = (.86, .69, .48, 1); rmp.color_ramp.elements[1].color = (.92, .835, .70, 1)
L(mth(t, 'MULTIPLY_ADD', sep.outputs[2], .75, .55, True), rmp.inputs[0]); L(rmp.outputs[0], cer.inputs['Base Color'])
at = lambda n: add(t, 'ShaderNodeAttribute', _attribute_name=n).outputs['Fac']
g, e, cu, cv = at('g'), at('e'), at('cu'), at('cv')
edge = mth(t, 'MINIMUM', mth(t, 'MINIMUM', cu, mth(t, 'SUBTRACT', 1., cu)), mth(t, 'MINIMUM', cv, mth(t, 'SUBTRACT', 1., cv)))
line = mth(t, 'SUBTRACT', 1., mth(t, 'DIVIDE', edge, .014), None, True)
lit = add(t, 'ShaderNodeEmission', Color=(1, .70, .42, 1)); L(mth(t, 'ADD', mth(t, 'MULTIPLY', mth(t, 'MULTIPLY', line, e), 2.6), mth(t, 'MULTIPLY', at('s'), 1.2)), lit.inputs['Strength'])
clear = add(t, 'ShaderNodeBsdfTransparent', Color=(.985, .985, .975, 1)); glo = add(t, 'ShaderNodeBsdfGlossy', Roughness=.06, Color=(1, .95, .9, 1))
fr = add(t, 'ShaderNodeLayerWeight', Blend=.22); gl = t.nodes.new('ShaderNodeMixShader'); L(mth(t, 'MULTIPLY', fr.outputs['Fresnel'], .55), gl.inputs[0]); L(clear.outputs[0], gl.inputs[1]); L(glo.outputs[0], gl.inputs[2])
mx = t.nodes.new('ShaderNodeMixShader'); L(g, mx.inputs[0]); L(cer.outputs[0], mx.inputs[1]); L(gl.outputs[0], mx.inputs[2])
ad = t.nodes.new('ShaderNodeAddShader'); 
back = add(t, 'ShaderNodeEmission', Color=(.86, .765, .63, 1)); L(mth(t, 'MULTIPLY', mth(t, 'MULTIPLY', add(t, 'ShaderNodeNewGeometry').outputs['Backfacing'], mth(t, 'SUBTRACT', 1., g)), .25), back.inputs['Strength'])
ab = t.nodes.new('ShaderNodeAddShader'); L(mx.outputs[0], ab.inputs[0]); L(back.outputs[0], ab.inputs[1]); L(ab.outputs[0], ad.inputs[0]); L(lit.outputs[0], ad.inputs[1]); L(ad.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0])
inner = bpy.data.materials.new('shaped tooth'); t = nodes(inner); p, _ = ceramic(t, (.80, .67, .50), .42, .5, .12); t.links.new(p.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0])
water = bpy.data.materials.new('water'); t = nodes(water); L = t.links.new
p = add(t, 'ShaderNodeBsdfPrincipled', Base__Color=(.004, .010, .007, 1), Roughness=.045, IOR=1.5)
tc = add(t, 'ShaderNodeTexCoord'); ln = add(t, 'ShaderNodeVectorMath', _operation='LENGTH'); L(tc.outputs['Object'], ln.inputs[0]); r = ln.outputs['Value']
phase = add(t, 'ShaderNodeValue'); wav = mth(t, 'SINE', mth(t, 'SUBTRACT', mth(t, 'MULTIPLY', r, 17.), phase.outputs[0]))
amp = mth(t, 'POWER', 2.718, mth(t, 'MULTIPLY', r, -.62)); bp = add(t, 'ShaderNodeBump', Strength=.35, Distance=.03); L(mth(t, 'MULTIPLY', wav, amp), bp.inputs['Height']); L(bp.outputs[0], p.inputs['Normal'])
L(p.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0])

# ---- scene ----
sc = bpy.context.scene
for o in list(sc.objects): bpy.data.objects.remove(o)
def obj(name, data): o = bpy.data.objects.new(name, data); sc.collection.objects.link(o); return o
def fixed(c): return flat(c.reshape(C, M, 3))
allQ = (Q[None] + (np.arange(C) * M)[:, None, None]).reshape(-1, 4)
obj('shaped tooth', mesh('shaped tooth', fixed(core), allQ, fixed(coreN), {}, inner))
th = np.linspace(0, 2 * math.pi, 257); prof = []
def ring(z, k): R = k / (np.abs(np.cos(th) / 1.03) ** 2.55 + np.abs(np.sin(th) / .93) ** 2.55) ** (1 / 2.55); return np.stack([R * np.cos(th), R * np.sin(th), np.full_like(R, z)], -1)
k0 = 1 - .17 * ((ZM + .08) / .62) ** 2
for z, k in [(ZM + .06, k0 - .17), (ZM + .015, k0 - .155), (ZM - .004, k0 - .12), (ZM - .012, k0 - .05), (ZM - .016, k0 - .015), (ZM - .03, k0 - .003), (ZM - .08, k0 - .012), (ZM - .2, k0 - .045), (ZM - .4, k0 - .085), (ZM - .8, k0 - .15)]: prof.append(ring(z, k))
prof = np.stack(prof); a, b = prof.shape[:2]; k = np.arange(a * b).reshape(a, b)
obj('neck', mesh('neck', prof.reshape(-1, 3), np.stack([k[:-1, :-1], k[1:, :-1], k[1:, 1:], k[:-1, 1:]], -1).reshape(-1, 4), None, {}, inner))
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.692)); bpy.context.object.data.materials.append(water)

def glow(name, loc, size, col, power, aim=(0, 0, 0), stretch=1.):     # a round soft light, seen in the background and in the reflections
    bpy.ops.mesh.primitive_plane_add(size=2, location=loc); o = bpy.context.object; o.name = name; o.scale = (size * stretch, size, 1)
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('Z', 'Y').to_euler()
    m = bpy.data.materials.new(name); t = nodes(m); L = t.links.new; tc = add(t, 'ShaderNodeTexCoord'); ln = add(t, 'ShaderNodeVectorMath', _operation='LENGTH'); L(tc.outputs['Object'], ln.inputs[0])
    f = mth(t, 'SUBTRACT', 1., ln.outputs['Value'], None, True); f = mth(t, 'SMOOTH_MIN', mth(t, 'MULTIPLY', f, 1.9), 1., .5); f = mth(t, 'MULTIPLY', f, f)
    em = add(t, 'ShaderNodeEmission', Color=(*col, 1)); L(mth(t, 'MULTIPLY', f, power), em.inputs[1]); ad = t.nodes.new('ShaderNodeAddShader'); L(em.outputs[0], ad.inputs[0]); L(add(t, 'ShaderNodeBsdfTransparent').outputs[0], ad.inputs[1]); L(ad.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0]); o.data.materials.append(m); return o
def soft(name, loc, size, sy, col, power):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size = size; l.size_y = sy; l.color = col; l.energy = power
    o = obj(name, l); o.location = loc; o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
key = soft('key', (-3.6, -3.2, 3.4), 2.0, 2.6, (1, .86, .70), 210)
soft('pink', (4.2, -.6, 1.5), 1.0, 3.2, (1, .60, .60), 80)
soft('back', (.8, 4.2, 2.9), 3.4, .9, (1, .90, .80), 120)
soft('top', (.2, -.8, 4.6), 1.6, 1.6, (1, .97, .92), 60)
lit_only = bpy.data.collections.new('lit')                                                              # these lights shine on the tooth, not on the water
for n in ('shaped tooth', 'neck'): lit_only.objects.link(bpy.data.objects[n])
for o in sc.objects:
    if o.type == 'LIGHT': o.light_linking.receiver_collection = lit_only
w = bpy.data.worlds.new('w'); sc.world = w; t = nodes(w); bg = add(t, 'ShaderNodeBackground', Color=(.010, .026, .017, 1), Strength=1.); t.links.new(bg.outputs[0], add(t, 'ShaderNodeOutputWorld').inputs[0])

# ---- the camera: one move, through these points (angle round, angle up, distance, look at x y z, opening) ----
KEYS = [(-20, (-60, 18, 9.2, -.55, 0, -.12, 6.)), (0, (-68, 18.5, 8.9, -.55, 0, -.12, 6.)), (50, (-82, 22, 8.4, -.42, 0, -.09, 6.)), (84, (-93, 27, 7.6, -.30, 0, -.04, 5.6)), (112, (-102, 33, 6.1, -.26, -.02, .05, 5.)),
        (136, (-108, 37, 5.0, -.24, -.03, .14, 4.4)), (152, (-110, 38, 4.75, -.24, -.03, .17, 4.2)), (174, (-108, 37, 4.95, -.26, -.02, .14, 4.4)),
        (198, (-100, 30, 6.7, -.43, 0, .01, 5.3)), (216, (-94, 24.5, 8.1, -.57, 0, -.07, 6.)), (227, (-92, 22.7, 8.6, -.62, 0, -.10, 6.)), (262, (-91.5, 22.4, 8.65, -.62, 0, -.10, 6.))]
kt = np.array([k[0] for k in KEYS], float); kv = np.array([k[1] for k in KEYS], float); kv[:, 2] = np.log(kv[:, 2])
fine = np.arange(-20, 262.01, .25); path = np.stack([np.interp(fine, kt, kv[:, c]) for c in range(7)], -1)
gk = np.exp(-.5 * (np.arange(-60, 61) / 26) ** 2); gk /= gk.sum()                                     # rounds every change of speed
path = np.stack([np.convolve(np.pad(path[:, c], 120, 'edge'), gk, 'same')[120:-120] for c in range(7)], -1)
path = np.stack([np.convolve(np.pad(path[:, c], 120, 'edge'), gk, 'same')[120:-120] for c in range(7)], -1)
cam = bpy.data.cameras.new('cam'); co = obj('cam', cam); sc.camera = co; cam.lens = 60; cam.dof.use_dof = True
def camera(f):
    az, el, di, x, y, z, fs = [np.interp(f, fine, path[:, c]) for c in range(7)]; di = math.exp(di); az, el = math.radians(az), math.radians(el)
    v = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el))); at = Vector((x, y, z)); co.location = at + v * di
    co.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); cam.dof.focus_distance = di - .55; cam.dof.aperture_fstop = fs * .11
    return v, at
# lights in the background stay in the same part of the picture while the camera turns
gl1 = glow('peach', (0, 0, 0), 1, (1, .60, .36), .95); gl2 = glow('rose', (0, 0, 0), 1, (1, .42, .46), .55); gl3 = glow('leaf', (0, 0, 0), 1, (.10, .27, .17), .55)
def lights(v):
    fw = -v; rt = fw.cross(Vector((0, 0, 1))).normalized(); up = Vector((0, 0, 1)); hz = Vector((fw.x, fw.y, 0)).normalized()
    x = v.z / math.hypot(v.x, v.y) - .42; rise = 6.5 * (x + math.sqrt(x * x + .01))                       # the lights climb with the camera
    for o, a, h, sx, sy in ((gl1, -6.6, 2.9, 3.3, 3.0), (gl2, 7.4, 1.6, 2.2, 3.6), (gl3, 1., 2.6, 9., 4.4)):
        o.location = hz * (13 if o is not gl3 else 15) + rt * a + up * (h + rise); o.scale = (sx, sy, 1); o.rotation_euler = hz.to_track_quat('Z', 'Y').to_euler()

# ---- what every square does ----
rng = np.random.default_rng(7); jit = rng.random(C); tilt = rng.normal(size=(C, 3)); tilt /= np.linalg.norm(tilt, axis=1, keepdims=True)
start = np.array([-.42, -.40, .62]); far = np.linalg.norm(mid - start, axis=1); far /= far.max()
lift0 = 74 + (1 - (mid[:, 2] - ZM) / 1.4) * 20 + jit * 4; land = 150 + far ** .85 * 42 + jit * 3     # when it lifts, when it lands
reach = .20 + .06 * jit
shellobj = obj('layer', bpy.data.meshes.new('empty')); lit_only.objects.link(shellobj)
def layer(f, name='layer'):
    up = ss(0, 40, f - lift0); down = ss(-34, 0, f - land); off = reach * up * (1 - down)
    line = .82 - 1.62 * ss(38, 90, f)                                                                  # the line of light moving down
    z = P[..., 2]; g = ss(-.03, .14, z - line) if f < 100 else np.ones_like(z)
    if f <= 38: g = np.zeros_like(z)
    g = g * (1 - ss(-24, -6, f - land))[:, None, None]
    glow_ = g * .5 + 1.6 * np.exp(-((z - line) / .05) ** 2) * (38 < f < 100) * ss(38, 46, f) + 1.1 * (ss(-26, -4, f - land) * (1 - ss(0, 20, f - land)))[:, None, None]
    a = (off * 1.1 * (jit - .5) * .5)[:, None]; rel = P - mid[:, None, None]; ax = tilt[:, None, None]; an = a[:, None, None]
    rot = lambda v: v * np.cos(an) + np.cross(np.broadcast_to(ax, v.shape), v) * np.sin(an) + ax * (v * ax).sum(-1, keepdims=True) * (1 - np.cos(an))
    out = midN * .25 + mid / np.linalg.norm(mid, axis=1, keepdims=True) * .75
    out[:, 2] = np.where(mid[:, 2] < -.4, np.maximum(out[:, 2], 0), out[:, 2])                          # low squares stay above the water
    shrink = (1 - .10 * np.clip(off / .1, 0, 1))[:, None, None, None]
    v = mid[:, None, None] + rot(rel) * shrink + (out * off[:, None])[:, None, None]; n = rot(NR)
    V, Nn = flat(v), flat(n); F = [allQ]; at = dict(g=g.ravel(), e=glow_.ravel(), s=(np.exp(-((z - line) / .022) ** 2) * ss(38, 48, f) * (1 - ss(82, 92, f))).ravel(), cu=UV[..., 0].ravel(), cv=UV[..., 1].ravel())
    op = np.where(off > 1e-4)[0]
    if len(op):                                                                                         # open squares are solid pieces with an inner face and walls
        grow = ss(0, .08, off)[:, None, None, None]; vi = (v - n * (.002 + .032 * grow))[op]; B = len(V); m = len(op); r2 = np.roll(rim, -1)
        F.append((Q[:, ::-1][None] + (np.arange(m) * M)[:, None, None]).reshape(-1, 4) + B)
        wo, wi = v[op].reshape(m, M, 3)[:, rim], vi.reshape(m, M, 3)[:, rim]; R = len(rim); B2 = B + m * M
        w4 = np.stack([np.arange(R), np.roll(np.arange(R), -1), np.roll(np.arange(R), -1) + R, np.arange(R) + R], -1)
        F.append((w4[None] + (np.arange(m) * 2 * R)[:, None, None]).reshape(-1, 4) + B2)
        wn = wo - mid[op][:, None] - (out * off[:, None])[op][:, None]; wn /= np.linalg.norm(wn, axis=-1, keepdims=True)
        V = np.concatenate([V, flat(vi), np.concatenate([wo, wi], 1).reshape(-1, 3)]); Nn = np.concatenate([Nn, -flat(n[op]), np.concatenate([wn, wn], 1).reshape(-1, 3)])
        for key_, x in (('g', g), ('e', glow_)):
            y = x[op].reshape(m, M)[:, rim] * (1 if key_ == 'g' else .06 * grow[op].reshape(m, 1)); at[key_] = np.concatenate([at[key_], (x[op] * (1 if key_ == 'g' else 0)).ravel(), np.concatenate([y, y], 1).ravel()])
        z0 = np.zeros(m * M); z1 = np.zeros(m * 2 * R); at['cu'] = np.concatenate([at['cu'], z0 + .5, z1]); at['cv'] = np.concatenate([at['cv'], z0 + .5, z1]); at['s'] = np.concatenate([at['s'], z0, z1])
    return mesh(name, V, np.concatenate(F), Nn, at, shell)

r = sc.render; r.engine = 'CYCLES'; r.resolution_x = W; r.resolution_y = W * 9 // 16; r.resolution_percentage = 100
c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
c.max_bounces = 7; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.transparent_max_bounces = 24; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.seed = 3
r.use_persistent_data = False
if THREADS: r.threads_mode = 'FIXED'; r.threads = THREADS
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .55
r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'

if 'model' in A:                                                                                        # the finished tooth on its own, for use on the web or in other 3D tools
    for f, n in ((0, 'crown'),): shellobj.data = layer(f)
    camera(0); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'tooth.blend'), compress=True)
    for o in sc.objects: o.select_set(o.name in ('layer', 'shaped tooth', 'neck'))
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'tooth.glb'), use_selection=True)
    sys.exit()
for f in FR:
    fn = os.path.join(OUT, f'{f:04d}.png')
    if os.path.exists(fn): continue
    t0 = time.time(); old = shellobj.data; shellobj.data = layer(f); bpy.data.meshes.remove(old)
    v, _ = camera(f); lights(v); phase.outputs[0].default_value = f * .16
    key.location = Vector((-3.8 + 1.4 * float(ss(0, 60, f)) - 1.2 * float(ss(190, 240, f)), -3.2, 3.4)); key.rotation_euler = (-key.location).to_track_quat('-Z', 'Y').to_euler()
    b = time.time(); r.filepath = fn; bpy.ops.render.render(write_still=True); print(f'FRAME {f} build {b - t0:.1f} render {time.time() - b:.1f}', flush=True)
