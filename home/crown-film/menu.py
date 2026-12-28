# Calm pictures for the menu cards: one object on raked cream sand. Uses the tooth from film.py.
# blender -b --factory-startup -P home/crown-film/menu.py -- <out folder> <width> <samples> <crown,aligner,guard,clean> [threads]
import sys, os
here = os.path.dirname(os.path.abspath(__file__)); B = sys.argv[sys.argv.index('--') + 1:]
sys.argv = ['x', '--', B[0], B[1], B[2], '0'] + B[4:5]
src = open(os.path.join(here, 'film.py'), encoding='utf8').read().split("if 'model' in A:")[0]
exec(src)
for o in list(sc.objects):
    if o.type in ('LIGHT',) or o.name.startswith(('peach', 'rose', 'leaf', 'Plane')): bpy.data.objects.remove(o)
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Base Contrast'; sc.view_settings.exposure = .5
t = w.node_tree; bg.inputs[0].default_value = (1, .90, .78, 1); bg.inputs[1].default_value = .62
r.resolution_y = int(W * 5 / 3)

def signed(v, q):                                                     # tells which way the faces point
    a, b_, c_ = v[q[:, 0]], v[q[:, 1]], v[q[:, 2]]; return np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum()
def tray(name, thick, blend, wide, tall, flat_top, mat, solid=False):              # a dental arch as a hollow shell, open underneath
    import openvdb as vdb
    h = .0125; X = np.arange(-1.5, 1.5, h); Y = np.arange(-1.35, 1.25, h); Z = np.arange(-.30, .52, h)
    x, y, z = np.meshgrid(X, Y, Z, indexing='ij', sparse=True); T = None
    u = np.linspace(-1, 1, 400); cx, cy = 1.02 * np.sin(u * 1.52) * (1 - .0 * u), -1.0 + 1.85 * np.abs(u) ** 1.9
    ln = np.concatenate([[0], np.cumsum(np.hypot(np.diff(cx), np.diff(cy)))]); ws = np.array([1.12, 1.18, .82, .80, .74, .66, .72]); ws = np.concatenate([ws, ws[::-1]]); c = np.cumsum(ws) - ws / 2; c = c / ws.sum() * ln[-1]
    for k in range(14):
        i = np.searchsorted(ln, c[k]); i = min(max(i, 1), 398); px, py = cx[i], cy[i]; tx, ty = cx[i + 1] - cx[i - 1], cy[i + 1] - cy[i - 1]; n_ = math.hypot(tx, ty); tx, ty = tx / n_, ty / n_
        back = min(abs(k - 6.5) / 6.5, 1); half = ws[k] / ws.sum() * ln[-1] / 2; dep = (.085 + .115 * back ** .7) * wide; hi = (.40 - .13 * back) * tall
        a = (x - px) * tx + (y - py) * ty; b = -(x - px) * ty + (y - py) * tx; rr = .055
        taper = 1 - .30 * np.clip(z / hi, 0, 1) * (1 - back * .75)
        qx, qy, qz = np.abs(a) - half * .97 + rr, np.abs(b) - dep * taper + rr, np.abs(z + .4) - (hi + .4) + rr
        d = np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2 + np.maximum(qz, 0) ** 2) + np.minimum(np.maximum(np.maximum(qx, qy), qz), 0) - rr
        if not flat_top and back > .45: d = d + .030 * np.exp(-(b / .055) ** 2) * ss(hi - .16, hi, z)
        T = d if T is None else -smax(-T, -d, blend)
    full = np.broadcast_to(T, (len(X), len(Y), len(Z)))
    if flat_top: full = smax(full, np.broadcast_to(z - .30, full.shape), .05)
    shell_ = np.maximum(full if solid else np.maximum(full - thick, -full), np.broadcast_to(-z - .10, full.shape)).astype('f')
    gr = vdb.FloatGrid(1.); gr.copyFromArray(np.clip(shell_, -.06, .06)); v, tr, qd = gr.convertToPolygons(0., 0.)
    v = v * h + np.array([X[0], Y[0], Z[0]]); m = mesh(name, v, (qd if signed(v, qd) > 0 else qd[:, ::-1]).astype(int), None, {}, mat); o = obj(name, m)
    s_ = o.modifiers.new('s', 'SMOOTH'); s_.iterations = 6; s_.factor = .5; return o
def clearmat(name, col, rough, dens):
    m = bpy.data.materials.new(name); t = nodes(m); L = t.links.new
    p = add(t, 'ShaderNodeBsdfPrincipled', Base__Color=(*col, 1), Roughness=rough, IOR=1.30, Transmission__Weight=1. - dens)
    tr = add(t, 'ShaderNodeBsdfTransparent', Color=(*[min(1, q * .97) for q in col], 1)); lp = add(t, 'ShaderNodeLightPath'); mx = t.nodes.new('ShaderNodeMixShader')
    L(mth(t, 'MULTIPLY', lp.outputs['Is Shadow Ray'], .8), mx.inputs[0]); L(p.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0]); return m

# raked sand: rings around the object, fading to smooth
sand = bpy.data.materials.new('sand'); t = nodes(sand); L = t.links.new
p = add(t, 'ShaderNodeBsdfPrincipled', Base__Color=(.83, .72, .585, 1), Roughness=.92, Specular__IOR__Level=.15)
tc = add(t, 'ShaderNodeTexCoord'); no = add(t, 'ShaderNodeTexNoise', Scale=230., Detail=2.); L(tc.outputs['Object'], no.inputs['Vector']); b1 = add(t, 'ShaderNodeBump', Strength=.16, Distance=.01); L(no.outputs[0], b1.inputs['Height']); L(b1.outputs[0], p.inputs['Normal']); L(p.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0])
def ground(z, r0):
    a = np.linspace(0, 2 * math.pi, 361); rad = np.concatenate([[0.001], np.linspace(r0 * .5, 9, 1300), np.linspace(9.1, 22, 60)]); RR, AA = np.meshgrid(rad, a, indexing='ij')
    wob = RR + .035 * np.sin(AA * 2 + .6) + .02 * np.sin(AA * 3 + RR * .6)
    hgt = z + .030 * np.sin((wob - r0) * 2 * math.pi / .235) * ss(r0, r0 + .35, RR) * (1 - ss(4.2, 8., RR))
    hgt = hgt + 30 * (np.clip((RR - 9) / 13, 0, 1) ** 2) * ss(-.25, .35, np.sin(AA))                       # rises behind the object, so there is no horizon
    k = np.arange(RR.size).reshape(RR.shape); q_ = np.stack([k[:-1, :-1], k[1:, :-1], k[1:, 1:], k[:-1, 1:]], -1).reshape(-1, 4)
    return obj('ground', mesh('ground', np.stack([RR * np.cos(AA), RR * np.sin(AA), hgt], -1).reshape(-1, 3), q_, None, {}, sand))
def lamp(loc, sx, sy, col, power):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.color = col; l.energy = power; o = obj('l', l); o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
lamp((-5.2, 2.2, 3.9), 2.2, 2.2, (1, .88, .74), 170); lamp((4.5, -3.5, 4.5), 4, 4, (1, .92, .84), 60)
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 2.6; sun.angle = .16; sun.color = (1, .87, .72); so = obj('sun', sun); so.rotation_euler = Vector((5.2, -2.4, -5.4)).to_track_quat('-Z', 'Y').to_euler(); lamp((0, 5, 4), 5, 1.2, (1, .95, .9), 140)
inner.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.80, .60, .40, 1)
tooth = [bpy.data.objects['shaped tooth'], bpy.data.objects['neck'], shellobj]; shellobj.data = layer(0)
for name in B[3].split(','):
    for o in tooth: o.hide_render = name not in ('crown', 'clean'); o.location.z = 0
    shellobj.rotation_euler = (0, 0, 0); new = []
    if name == 'crown': shellobj.location.z = .98; shellobj.rotation_euler = (math.radians(-7), math.radians(9), 0); new.append(ground(-.76, 1.25)); cz, dist, el, az = .42, 11.6, 21, -74
    if name == 'clean': new.append(ground(-.74, 1.25)); cz, dist, el, az = .22, 11.6, 25, -64
    if name == 'aligner': new += [tray('a', .030, .030, 1., 1., False, clearmat('clear', (.97, .99, .99), .03, .0)), ground(-.11, 1.55)]; cz, dist, el, az = .30, 12.9, 34, -72
    if name == 'guard': new += [tray('g', .075, .10, 1.18, .82, True, clearmat('soft', (.99, .96, .90), .22, .10)), ground(-.11, 1.6)]; cz, dist, el, az = .30, 12.9, 34, -108
    az, el = math.radians(az), math.radians(el); v = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    co.location = Vector((0, 0, cz)) + v * dist; co.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); cam.lens = 78; cam.dof.focus_distance = dist - .6; cam.dof.aperture_fstop = .9; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.shift_y = .15
    s0 = time.time(); r.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True); print('FRAME', name, round(time.time() - s0), flush=True)
    for o in new: bpy.data.objects.remove(o)
