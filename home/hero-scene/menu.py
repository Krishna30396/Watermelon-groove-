# Fourteen rose glass pictures for the header menus. Same glass, light and camera as care.py; every shape is modelled here.
# blender -b --factory-startup -P home/hero-scene/menu.py -- <out.png> <size> <samples> <name> [threads]
import os; SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'care.py'), encoding='utf8').read(); CARE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'care.py'); __file__ = CARE
exec(SRC.split("if NAME == 'crowns':")[0].replace("n.inputs['Scale'].default_value = .95", "n.inputs['Scale'].default_value = .55"))  # calmer glass on the flat shapes
def flat(d2, y, t, e=.05): x, z = d2 + e, np.abs(y) - t + e; return np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(x, z), 0) - e  # a flat outline given thickness and soft edges
def rr2(X, Z, w, h, r): x, z = np.abs(X) - w + r, np.abs(Z) - h + r; return np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(x, z), 0) - r
def slab(P, c, w, h, r, t, e=.05): q = P - V(*c); return flat(rr2(q[..., 0], q[..., 2], w, h, r), q[..., 1], t, e)
def ring(P, c, R, r): q = P - V(*c); return np.sqrt((np.sqrt(q[..., 0] ** 2 + q[..., 2] ** 2) - R) ** 2 + q[..., 1] ** 2) - r
def tooth_(c, s, m=None): c = V(*c); return add(mesh('tooth', lambda P: molar((P - c) / s) * s, tuple(c + V(-1.1, -1, -1.75) * s), tuple(c + V(1.1, 1, 1.15) * s), .017 * max(s, .45), m or WHITE, 4))
def go(n, f, w, h, m, y=.35, v=.016, s=4, c=(0, 0, 0)): return add(mesh(n, f, (c[0] - w, c[1] - y, c[2] - h), (c[0] + w, c[1] + y, c[2] + h), v, m, s))
def chain(P, pts, r, k=.03):
    d = None
    for a, b in zip(pts, pts[1:]): e = cap(P, V(*a), V(*b), r); d = e if d is None else smin(d, e, k)
    return d
tilt, FW, mid = (.10, 0, .42), 3.0, (0, 0, 0); PALE = mat('pale', lin('FFD3DC'), .2, coat=.6, sss=.2)
if NAME == 'look':
    go('rim', lambda P: ring(P, (-.22, 0, .34), .80, .115), 1.35, 1.35, ROSE); go('grip', lambda P: cap(P, V(.55, 0, -.43), V(1.10, 0, -.98), .14, .17), 1.4, 1.3, ROSE); go('neck', lambda P: cap(P, V(.40, 0, -.28), V(.52, 0, -.40), .15), .8, .8, WHITE)
    go('lens', lambda P: ell(P, V(-.22, 0, .34), (.76, .10, .76)), 1.1, 1.2, aura('ln', k=.9, pw=2.2)); tooth_((-.22, .30, .44), .44); tilt = (.06, 0, .30)
if NAME == 'show':
    go('body', lambda P: slab(P, (0, 0, 0), .74, 1.32, .20, .10), .9, 1.45, ROSE); go('screen', lambda P: slab(P, (0, -.095, 0), .64, 1.20, .13, .02, .015), .8, 1.35, PALE, v=.011); tooth_((0, -.30, .12), .46); go('scan', lambda P: ring(P, (0, 0, 0), .62, .014), .75, .75, WHITE, v=.008, s=1); O[-1].rotation_euler = (math.pi / 2, 0, 0); O[-1].location = (0, -.30, -.02)
if NAME == 'decide':
    arch = lambda X, Z, w, h: np.where(Z > h, np.sqrt(X ** 2 + (Z - h) ** 2) - w, np.maximum(np.abs(X) - w, -(Z + 1.15)))
    a2 = lambda P, w, h, y=0: arch(P[..., 0], P[..., 2], w, h)
    go('frame', lambda P: flat(np.maximum(a2(P, .80, .45), -a2(P + V(0, 0, 0), .60, .45)), P[..., 1], .13), .95, 1.45, ROSE); go('leaf', lambda P: flat(np.maximum(a2(P, .57, .45), -1.12 - P[..., 2]), P[..., 1], .055, .03), .7, 1.35, WHITE)
    l = O[-1]; T_ = .85; l.location = (-.57 + .57 * math.cos(T_), -.57 * math.sin(T_), 0); l.rotation_euler = (0, 0, -T_); k = ball_((.40, -.10, -.36), .075, ROSE); k.parent = l; O.remove(k)
    go('step', lambda P: slab(P, (0, -.1, -1.24), 1.05, .09, .06, .42), 1.2, 1.45, ROSE, .7); tilt = (.10, 0, .30)
if NAME == 'stop':
    def hand(P):
        d = slab(P, (0, 0, -.28), .47, .50, .24, .19, .17)
        for x, x2, z, r in [(-.35, -.47, .74, .150), (-.12, -.15, .98, .158), (.12, .17, .93, .154), (.35, .47, .66, .140)]: d = smin(d, cap(P, V(x, 0, .05), V(x2, -.02, z), r + .015, r - .01), .07)
        d = smin(d, chain(P, [(-.28, -.05, -.52), (-.66, -.10, -.20), (-.86, -.12, .10)], .165, .10), .12); return smin(d, cap(P, V(0, 0, -.7), V(0, 0, -1.10), .29), .14)
    go('hand', hand, 1.2, 1.40, ROSE, .45); go('cuff', lambda P: slab(P, (0, 0, -1.18), .42, .17, .10, .36, .10), .6, 1.45, WHITE, .5); tilt = (.06, 0, .30)
if NAME == 'firstvisit':
    go('board', lambda P: slab(P, (0, 0, -.05), .92, 1.24, .16, .09), 1.05, 1.4, ROSE); go('paper', lambda P: slab(P, (0, -.105, -.12), .77, 1.03, .06, .025, .02), .9, 1.25, WHITE, v=.012); go('clip', lambda P: smin(slab(P, (0, -.10, 1.10), .36, .13, .08, .12, .05), ring(P, (0, -.06, 1.24), .13, .05), .05), .6, 1.48, ROSE)
    for i in range(4):
        z = .56 - i * .42; go('tick', lambda P, z=z: chain(P, [(-.58, -.17, z), (-.49, -.17, z - .09), (-.33, -.17, z + .11)], .042, .01), .7, .2, ROSE, v=.01, s=1, c=(0, 0, z)); go('line', lambda P, z=z: cap(P, V(-.12, -.15, z), V((.56, .40, .52, .30)[i], -.15, z), .042), .7, .1, PALE if 0 else ROSE, v=.01, s=1, c=(0, 0, z))
if NAME in ('before', 'insurance'):
    def sign(t, size, loc):
        c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.size = size; c.extrude = .05; c.bevel_depth = .02; c.bevel_resolution = 4; c.align_x = 'CENTER'; c.align_y = 'CENTER'; o = bpy.data.objects.new('t', c); S.collection.objects.link(o); o.rotation_euler = (math.pi / 2, 0, 0); o.location = loc; c.materials.append(WHITE); return add(o)
if NAME == 'before':
    def tag(P): X, Z = P[..., 0], P[..., 2] + .28; b = rr2(X, Z, .78, 1.0, .16); d = -smin(-b, -((np.abs(X) + Z - 1.32) / 1.414), .06); return flat(np.maximum(d, -(np.sqrt(X ** 2 + (Z - .72) ** 2) - .13)), P[..., 1], .11)
    go('tag', tag, .95, 1.45, ROSE); sign('$', 1.35, (0, -.13, -.50)); go('eye', lambda P: ring(P, (0, 0, .44), .15, .05), .4, .4, WHITE, c=(0, 0, .44)); go('cord', lambda P: chain(P, [(.32 * math.sin(a) * (1 - math.cos(a)) * .5 , .02 + .10 * math.sin(a), .47 + .46 * (1 - math.cos(a))) for a in np.linspace(0, 2 * math.pi, 26)], .035, .02), .6, 1.5, WHITE, v=.013, s=1); tilt = (.08, .22, .36)
if NAME == 'insurance':
    def shield(P, g=0): X, Z = np.abs(P[..., 0]), P[..., 2]; q = np.maximum(np.sqrt((X + .55) ** 2 + (Z - .30) ** 2) - 1.55, np.where(Z > .30, X - 1.0, -9)); q = np.maximum(q, Z - 1.05 + .16 * (1 - np.cos(np.clip(X, 0, 1) * math.pi)) * .5); return flat(q + g, P[..., 1], .16 - (g > 0) * .02, .07)
    go('sh', shield, 1.15, 1.35, ROSE); go('in', lambda P: np.maximum(shield(P + V(0, .06, 0), .15), -9), 1.0, 1.25, CLEAR); go('check', lambda P: chain(P, [(-.40, -.25, -.02), (-.10, -.25, -.33), (.44, -.25, .36)], .105, .02), .7, .7, WHITE, .5)
if NAME == 'membership':
    go('back', lambda P: slab(P, (0, 0, 0), 1.18, .74, .14, .05, .035), 1.3, .9, CLEAR, v=.014); O[-1].location = (.14, .34, .42); O[-1].rotation_euler = (0, -.16, 0); go('front', lambda P: slab(P, (0, 0, 0), 1.18, .74, .14, .06, .04), 1.3, .9, ROSE, v=.014); O[-1].location = (-.06, 0, -.22)
    tooth_((-.66, -.16, .06), .27)
    for x, z in [(.42, -.58), (.10, -.76)]: go('l', lambda P, x=x, z=z: cap(P, V(-.82, -.07, z), V(x, -.07, z), .04), 1.1, .1, WHITE, v=.01, s=1, c=(0, 0, z))
    tilt = (.16, .10, .38); FW = 3.1
if NAME == 'languages':
    def bub(P, c, w, h, s): q = P - V(*c); d = flat(rr2(q[..., 0], q[..., 2], w, h, min(w, h) * .85), q[..., 1], .17, .13); return smin(d, cap(q, V(s * w * .45, 0, -h * .7), V(s * w * .78, 0, -h - .26), .13, .03), .08)
    for c, w, h, s, m, dm in [((-.38, 0, .72), .78, .44, -1, ROSE, WHITE), ((.42, -.30, -.12), .76, .42, 1, WHITE, ROSE), ((-.40, .10, -.92), .68, .38, -1, ROSE, WHITE)]:
        go('b', lambda P, c=c, w=w, h=h, s=s: bub(P, c, w, h, s), 1.4, h + .42, m, .8, c=(0, 0, c[2] - .06))
        for i in (-1, 0, 1): ball_((c[0] + i * .27, c[1] - .17, c[2]), .078, dm)
    tilt = (.06, 0, .26); FW = 3.35; mid = (0, 0, -.12)
if NAME == 'married':
    a = go('r1', lambda P: ring(P, (0, 0, 0), .74, .13), 1, 1, ROSE); b = go('r2', lambda P: ring(P, (0, 0, 0), .74, .13), 1, 1, WHITE); a.location = (-.44, 0, .16); a.rotation_euler = (.25, 0, .55); b.location = (.44, 0, -.16); b.rotation_euler = (-.20, 0, -.60); tilt = (.12, 0, .10)
if NAME == 'weekend':
    go('page', lambda P: slab(P, (0, 0, -.10), 1.12, 1.10, .20, .13), 1.25, 1.3, ROSE); go('head', lambda P: slab(P, (0, -.13, .66), .98, .19, .09, .03, .02), 1.1, .3, PALE, v=.012, c=(0, 0, .66))
    for x in (-.55, .55): go('ring', lambda P, x=x: cap(P, V(x, -.08, .84), V(x, -.08, 1.20), .075), .2, .4, WHITE, c=(x, 0, 1.02), v=.012)
    for j in range(3):
        for i in range(4): on = j == 1 and i > 1; c = (-.72 + i * .48, -.16 if on else -.12, .16 - j * .44); go('d', lambda P, c=c, on=on: slab(P, c, .18, .16, .06, .09 if on else .04, .03), .22, .2, WHITE if on else PALE if 0 else CLEAR, v=.012, s=1, c=(c[0], 0, c[2]))
if NAME == 'weekdays':
    pts = [(.84 * math.sin(a), 0, -.20 + .46 * math.cos(a)) for a in np.linspace(-1.5, 1.5, 25)]
    go('phone', lambda P: smin(smin(chain(P, pts, .19, .02), slab(P, (-.84, 0, -.32), .27, .26, .12, .26, .10), .12), slab(P, (.84, 0, -.32), .27, .26, .12, .26, .10), .12), 1.25, .95, ROSE, .45)
    for x in (-.84, .84): go('cap', lambda P, x=x: slab(P, (x, 0, -.62), .30, .085, .07, .29, .07), .4, .2, WHITE, .4, c=(x, 0, -.62))
    tilt = (.10, .62, .34)
if NAME == 'opening':
    go('bow', lambda P: ring(P, (0, 0, .66), .44, .15), .75, .75, ROSE, c=(0, 0, .66)); go('shaft', lambda P: smin(smin(cap(P, V(0, 0, .16), V(0, 0, -1.22), .125), slab(P, (.27, 0, -1.08), .25, .10, .05, .10, .05), .05), slab(P, (.22, 0, -.76), .20, .10, .05, .10, .05), .05), .7, 1.5, ROSE); go('col', lambda P: slab(P, (0, 0, .08), .22, .085, .07, .22, .07), .4, .3, WHITE, c=(0, 0, .08)); tilt = (.10, .50, .40)
if NAME == 'findus':
    go('pin', lambda P: smin(np.linalg.norm(P - V(0, 0, .42), axis=-1) - .82, cap(P, V(0, 0, -.10), V(0, 0, -1.12), .46, .05), .22), 1, 1.4, ROSE, .95); tooth_((0, -.86, .52), .36); go('ground', lambda P: ring(P, (0, 0, 0), .62, .03), .8, .8, WHITE, v=.013, s=1); O[-1].rotation_euler = (math.pi / 2, 0, 0); O[-1].location = (0, 0, -1.20); go('ground2', lambda P: ring(P, (0, 0, 0), .34, .025), .5, .5, ROSE, v=.013, s=1); O[-1].rotation_euler = (math.pi / 2, 0, 0); O[-1].location = (0, 0, -1.20); tilt = (.20, 0, .20)
exec('piv = bpy' + SRC.split('piv = bpy')[1])
