# Pictures for the header panels: one clear object per card, each on sand of its own colour. Builds on menu.py and film.py.
# blender -b --factory-startup -P home/crown-film/cards.py -- <out folder> <width> <samples> <names or all> [threads]
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); _a = sys.argv[sys.argv.index('--') + 1:]
_s = open(os.path.join(_h, 'menu.py'), encoding='utf8').read().split("for name in B[3].split(','):")[0]
exec(_s)
from math import pi, sin, cos, radians as rad
G = -.72; made = []
def mat(name, col, rough=.32, metal=0., sub=.15, glow_=0.):
    m = bpy.data.materials.new(name); t = nodes(m); p = add(t, 'ShaderNodeBsdfPrincipled', Base__Color=(*col, 1), Roughness=rough, Metallic=metal, Subsurface__Weight=sub, Subsurface__Radius=(1, .6, .4), Subsurface__Scale=.06, Coat__Weight=0 if metal else .35, Coat__Roughness=.12)
    if glow_: p.inputs['Emission Color'].default_value = (*col, 1); p.inputs['Emission Strength'].default_value = glow_
    t.links.new(p.outputs[0], add(t, 'ShaderNodeOutputMaterial').inputs[0]); return m
def keep(o, m=None, loc=None, rot=None, smooth=True):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if loc is not None: o.location = loc
    if rot is not None: o.rotation_euler = [rad(q) for q in rot]
    if smooth and o.type == 'MESH':
        for f in o.data.polygons: f.use_smooth = True
    made.append(o); return o
def box(sx, sy, sz, r, m, loc=(0, 0, 0), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.data.transform(__import__('mathutils').Matrix.Diagonal((sx, sy, sz, 1))); b = o.modifiers.new('b', 'BEVEL'); b.width = r; b.segments = 8; b.limit_method = 'NONE'; w_ = o.modifiers.new('n', 'WEIGHTED_NORMAL'); return keep(o, m, loc, rot)
def ball(r_, m, loc, sc_=(1, 1, 1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r_, segments=96, ring_count=48); o = keep(bpy.context.object, m, loc); o.scale = sc_; return o
def tor(R, r_, m, loc, rot=(0, 0, 0)): bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r_, major_segments=128, minor_segments=32); return keep(bpy.context.object, m, loc, rot)
def cyl(r_, h_, m, loc, rot=(0, 0, 0), bev=.02):
    bpy.ops.mesh.primitive_cylinder_add(radius=r_, depth=h_, vertices=128); o = bpy.context.object; b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 5; b.limit_method = 'ANGLE'; o.modifiers.new('n', 'WEIGHTED_NORMAL'); return keep(o, m, loc, rot)
def turn(pts, m, loc=(0, 0, 0), rot=(0, 0, 0), wave=None):            # a turned shape from a list of (radius, height)
    pts = np.array(pts, float); a = np.linspace(0, 2 * pi, 193); RR = pts[:, 0][:, None] * np.ones_like(a); 
    if wave: RR = RR * (1 + wave * np.abs(np.cos(a * 4))[None] * (pts[:, 0] / pts[:, 0].max())[:, None])
    v = np.stack([RR * np.cos(a), RR * np.sin(a), pts[:, 1][:, None] * np.ones_like(a)], -1); k = np.arange(v.shape[0] * 193).reshape(-1, 193)
    o = obj('turned', mesh('turned', v.reshape(-1, 3), np.stack([k[:-1, :-1], k[:-1, 1:], k[1:, 1:], k[1:, :-1]], -1).reshape(-1, 4), None, {}, m)); w_ = o.modifiers.new('w', 'WELD'); w_.merge_threshold = 1e-4; s_ = o.modifiers.new('s', 'SUBSURF'); s_.levels = s_.render_levels = 1; return keep(o, None, loc, rot)
def line(pts, r_, m, loc=(0, 0, 0), rot=(0, 0, 0), cyc=False):
    c = bpy.data.curves.new('line', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r_; c.bevel_resolution = 8; c.use_fill_caps = True; s_ = c.splines.new('NURBS'); s_.points.add(len(pts) - 1)
    for p_, q in zip(s_.points, pts): p_.co = (*q, 1)
    s_.use_endpoint_u = True; s_.use_cyclic_u = cyc; s_.resolution_u = 16; o = obj('line', c); c.materials.append(m); o.location = loc; o.rotation_euler = [rad(q) for q in rot]; made.append(o); return o
def words(tx, size, m, loc, rot=(90, 0, 0), ex=.015):
    c = bpy.data.curves.new('t', 'FONT'); c.body = tx; c.size = size; c.extrude = ex; c.bevel_depth = .006; c.offset = .012 * size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(m); o = obj('t', c); o.location = loc; o.rotation_euler = [rad(q) for q in rot]; made.append(o); return o
def group(rot, loc=(0, 0, 0), n=None):                                  # turns everything made so far (or the last n things) together
    e = obj('e', None); e.location = loc; e.rotation_euler = [rad(q) for q in rot]
    for o in made[-n:] if n else list(made): 
        if o.parent is None: o.parent = e
    made.append(e); return e
def whole(show, dz=0, crown_up=0, tilt=(0, 0), f=0):
    for o in tooth: o.hide_render = not show; o.location = (0, 0, dz); o.rotation_euler = (0, 0, 0)
    if show: old = shellobj.data; shellobj.data = layer(f); bpy.data.meshes.remove(old); shellobj.location.z = dz + crown_up; shellobj.rotation_euler = (rad(tilt[0]), rad(tilt[1]), 0)
IV, CREAM, INK, GOLD = mat('ivory', (.90, .83, .72)), mat('cream', (.93, .88, .80), .4), mat('ink', (.10, .075, .06), .4), mat('gold', (.86, .58, .26), .18, 1., 0)
CORAL, TEAL, BLUE, HONEY, CLAY = mat('coral', (.80, .27, .20)), mat('teal', (.12, .33, .34)), mat('blue', (.26, .42, .55)), mat('honey', (.88, .56, .17)), mat('clay', (.56, .25, .15))
CLEAR = clearmat('glass', (.97, .99, .99), .02, .0)

def crowns(): whole(True, -.02, 1.42, (-8, 11)); inner.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .34, .20, 1)
def plain(): inner.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.80, .60, .40, 1)
def aligners():
    global tray
    teeth = tray('teeth', .001, .022, 1., 1.05, False, mat('teeth', (.90, .84, .74), .22, 0, .4), solid=True); teeth.location.z = G + .12; made.append(teeth)
    a = tray('a', .040, .030, 1., 1.05, False, clearmat('clear', (.90, .97, .985), .03, .0)); a.location = (0, -.05, G + 1.02); a.rotation_euler = (rad(-6), rad(7), 0); made.append(a)
def guards():
    g_ = tray('g', .075, .10, 1.18, .82, True, clearmat('soft', (.93, .95, 1.), .16, .22)); g_.location = (0, -.35, G + .12); g_.rotation_euler = (0, 0, rad(180)); made.append(g_)
    m = ball(.78, mat('moon', (1., .86, .60), .55, 0, .3, .85), (.12, 1.2, 1.22)); c = ball(.70, IV, (.50, 1.2, 1.37), (1, 3, 1)); c.hide_render = True; b = m.modifiers.new('b', 'BOOLEAN'); b.object = c; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
def cleanings():
    turn([(0, .06), (.40, .06), (.44, .10), (.50, 1.05), (.52, 1.08), (.545, 1.05), (.50, .06), (.46, 0), (0, 0)], CLEAR, (0, 0, G))
    n0 = len(made); box(.17, .11, 2.1, .054, TEAL, (0, 0, 0)); box(.21, .10, .52, .048, TEAL, (0, 0, 1.12))
    for i_ in range(4):
        for j in range(9): cyl(.021, .20, CREAM if (j // 3) % 2 else BLUE, (-.066 + i_ * .044, -.14, .92 + j * .05), (90, 0, 0), .006)
    group((3, 17, -14), (.10, 0, G + 1.16), len(made) - n0)
    for x, y, z, q in ((-.95, -.35, .16, .16), (-.68, -.75, .10, .10), (.86, -.55, .20, .20), (1.12, -.2, .11, .11), (-.72, .1, 1.75, .13), (-.98, .1, 1.3, .08), (.98, .1, 1.45, .10)): ball(q, clearmat('b', (1, 1, 1), .0, .0), (x, y, G + z))
def look():
    whole(True); tor(.62, .062, GOLD, (.30, -1.45, .42), (83, 0, 0)); ball(.60, CLEAR, (.30, -1.45, .42), (1, .12, 1)); 
    cyl(.075, .95, CLAY, (.30 + .81, -1.52, .42 - .81), (0, -45, 0), .03)
def show(): whole(True, f=84)
def decide():
    turn([(0, .02), (.62, .03), (.98, .13), (1.0, .155), (.97, .165), (.60, .075), (0, .07)], CREAM, (0, 0, G))
    turn([(0, .08), (.34, .08), (.36, .13), (.52, .30), (.64, .62), (.67, .90), (.655, .92), (.635, .90), (.60, .62), (.47, .32), (.30, .18), (0, .17)], CREAM, (0, 0, G))
    turn([(0, .79), (.60, .79), (.622, .79)], mat('tea', (.50, .20, .06), .06), (0, 0, G)); line([(.60, 0, .78), (.86, 0, .86), (1.02, 0, .66), (.92, 0, .42), (.50, 0, .34)], .052, CREAM, (0, 0, G), (0, 0, -28))
    for dx, h_ in ((-.16, 0), (.14, .12)): line([(dx, 0, 1.08 + h_), (dx + .13, 0, 1.28 + h_), (dx - .10, 0, 1.52 + h_), (dx + .07, 0, 1.80 + h_)], .022, mat('steam', (1, .97, .92), .8, 0, .3, .25), (0, 0, G))
def stop():
    for x in (-.40, .40): box(.46, .42, 1.65, .19, CORAL, (x, 0, G + .82))
def firstvisit():
    box(1.05, .13, 1.45, .10, CORAL, (0, 0, 0)); tor(.115, .035, GOLD, (0, -.05, .52), (90, 0, 0)); words('$', .85, CREAM, (0, -.075, -.14))
    line([(0, -.10, .50), (.10, -.18, .85), (.42, 0, 1.15), (.20, .10, 1.42), (-.22, .06, 1.20), (-.10, .12, .85), (0, .10, .52)], .022, CREAM); group((-9, 11, 12), (0, 0, G + .86))
def before():
    box(1.35, .05, 1.75, .024, CREAM, (0, 0, 0))
    for i_, w_ in enumerate((.62, .86, .74)): z = .48 - i_ * .34; box(w_, .03, .062, .014, BLUE, (-.46 + w_ / 2, -.035, z)); 
    line([(-.40, -.05, -.56), (-.28, -.05, -.70), (-.24, -.05, -.70), (.02, -.05, -.38)], .036, CORAL); box(.46, .03, .10, .014, INK, (.30, -.035, -.58)); group((-11, 0, 14), (0, 0, G + .90))
def insurance():
    th_ = np.linspace(0, pi / 2, 24); P_ = [(1.12 * sin(q), .80 * cos(q)) for q in th_]; turn(P_ + [(1.08 * sin(q), .80 * cos(q) - .035) for q in th_[::-1]], BLUE, (0, 0, .72), wave=.045); ball(.05, GOLD, (0, 0, 1.56))
    for k_ in range(8): a_ = k_ * pi / 4 + pi / 8; line([(1.125 * sin(q) * cos(a_), 1.125 * sin(q) * sin(a_), .805 * cos(q)) for q in th_[::3]], .010, CREAM, (0, 0, .72))
    line([(0, 0, 1.4), (0, 0, .6), (0, 0, 0), (0, 0, -.40), (0, 0, -.66), (.16, 0, -.76), (.32, 0, -.66), (.32, 0, -.50)], .042, GOLD); group((0, 13, 0))
def membership():
    box(1.75, .07, 1.10, .032, TEAL, (0, 0, 0)); box(1.75, .012, .17, .005, INK, (0, -.036, .28)); box(.30, .02, .22, .009, GOLD, (-.58, -.036, -.12)); box(.62, .012, .05, .005, CREAM, (.42, -.036, -.24)); box(.40, .012, .05, .005, CREAM, (.53, -.036, -.36))
    n_ = len(made); box(1.75, .07, 1.10, .032, HONEY, (0, 0, 0)); group((-14, -7, 16), (.13, .34, G + .88), 1); 
    for o in made[:n_]: pass
    e = obj('e', None); e.location = (-.05, 0, G + .66); e.rotation_euler = (rad(-12), rad(6), rad(14)); [setattr(o, 'parent', e) for o in made[:n_]]; made.append(e)
def bubble(w_, h_, m, loc, side, dots):
    n0 = len(made); box(w_, .30, h_, .145, m); c = turn([(0, -.30), (.05, -.20), (.14, .0), (.15, .05), (0, .06)], m, (side * w_ * .24, 0, -h_ / 2 + .02), (0, side * -18, 0)); c.scale = (1, .8, 1)
    for k_ in (-1, 0, 1): ball(.062, dots, (k_ * .22, -.16, 0), (1, .5, 1))
    group((0, 0, -side * 9), loc, len(made) - n0)
def languages(): bubble(1.18, .66, CORAL, (-.36, .1, G + .62), -1, CREAM); bubble(1.18, .66, CREAM, (.40, .30, G + 1.42), 1, TEAL); bubble(1.02, .60, BLUE, (-.34, .45, G + 2.16), -1, CREAM)
def married(): tor(.56, .078, GOLD, (-.33, 0, G + .64), (90, 0, 24)); tor(.56, .078, mat('silver', (.80, .80, .80), .16, 1., 0), (.33, .0, G + .64), (90, 0, -38))
def weekend():
    cyl(.86, .24, CORAL, (0, 0, 0), (90, 0, 0), .07); cyl(.74, .02, CREAM, (0, -.122, 0), (90, 0, 0), .006)
    for k_ in range(12): a_ = k_ * pi / 6; box(.035 if k_ % 3 else .055, .02, .10 if k_ % 3 else .15, .008, INK, (.62 * sin(a_), -.14, .62 * cos(a_)), (0, math.degrees(a_), 0))
    for a_, l_, w_ in ((240, .36, .062), (0, .52, .044)): q = rad(a_); box(w_, .022, l_, .010, INK, (sin(q) * l_ / 2, -.158, cos(q) * l_ / 2), (0, a_, 0))
    ball(.05, GOLD, (0, -.165, 0), (1, .5, 1)); group((-7, 0, 13), (0, 0, G + .88))
def weekdays():
    glass_ = [(.06, 0), (.10, .10), (.36, .34), (.46, .60), (.46, .78)]; p_ = [(q, -z - 0) for q, z in glass_[::-1]] + glass_[1:]; turn([(q, z) for q, z in p_], CLEAR, (0, 0, G + .92)); turn([(q - .022, z) for q, z in p_], CLEAR, (0, 0, G + .92))
    for z in (.09, 1.75): cyl(.60, .13, CLAY, (0, 0, G + z), bev=.04)
    for a_ in (30, 150, 270): cyl(.035, 1.6, GOLD, (.52 * cos(rad(a_)), .52 * sin(rad(a_)), G + .92))
    s_ = mat('grain', (.90, .50, .20), .8); turn([(0, .52), (.10, .42), (.34, .22), (.425, .16), (0, .155)], s_, (0, 0, G)); turn([(0, .40), (.33, .42), (.30, .31), (.09, .11), (0, .04)], s_, (0, 0, G + .92)); cyl(.012, .55, s_, (0, 0, G + .72), bev=.002)
def opening():
    box(1.42, .16, 1.46, .07, CREAM, (0, 0, 0)); box(1.42, .175, .38, .07, CORAL, (0, 0, .56)); words('14', .92, INK, (0, -.085, -.20)); words('FEB', .25, CREAM, (0, -.093, .55))
    for x in (-.36, .36): tor(.10, .026, GOLD, (x, 0, .76), (0, 90, 0))
    group((-9, 0, 14), (0, 0, G + .76))
def findus():
    q = np.linspace(rad(118), 0, 30); R_ = .62; pts = [(0, -1.12)] + [(R_ * sin(q[0]) * t_, -1.12 + (R_ * cos(q[0]) + 1.12) * t_) for t_ in (.08, .3, .55, .8)] + [(R_ * sin(a_), R_ * cos(a_)) for a_ in q]; turn(pts, CORAL, (0, 0, G + 1.14)); ball(.27, CREAM, (0, -.50, G + 1.18), (1, .5, 1)); tor(.44, .03, CREAM, (0, 0, G + .03))

SET = dict(  # name: (sand colour, light level, distance, angle up, angle round, height looked at)
    crowns=((.74, .50, .39), 1., 13.2, 15, -74, .74), aligners=((.42, .60, .69), 1., 13.6, 27, -78, .32), guards=((.095, .11, .22), .5, 13.4, 24, -90, .55), cleanings=((.88, .64, .25), 1., 10.8, 15, -90, .62),
    look=((.60, .67, .70), 1., 11.6, 14, -86, .25), show=((.055, .15, .17), .6, 11.8, 23, -80, .25), decide=((.76, .48, .33), 1., 10.7, 26, -84, .30), stop=((.90, .76, .55), 1., 10.5, 14, -66, .30),
    firstvisit=((.90, .72, .42), 1., 10.2, 11, -90, .40), before=((.46, .61, .67), 1., 10.7, 11, -90, .38), insurance=((.84, .66, .55), 1., 12.3, 11, -90, .55), membership=((.83, .56, .40), 1., 10.8, 14, -90, .25),
    languages=((.86, .68, .38), 1., 12.0, 11, -90, .70), married=((.50, .37, .46), .9, 9.4, 17, -90, .15), weekend=((.52, .67, .72), 1., 10.2, 11, -90, .32), weekdays=((.83, .72, .60), 1., 11.1, 13, -90, .45), opening=((.90, .68, .34), 1., 10.2, 11, -90, .30), findus=((.36, .54, .55), 1., 10.4, 15, -90, .40))
bright = {o.name: o.data.energy for o in sc.objects if o.type == 'LIGHT'}
for name in (SET if B[3] == 'all' else B[3].split(',')):
    fn = os.path.join(OUT, name + '.png')
    if os.path.exists(fn): continue
    col, lum, dist, el, az, cz = SET[name]; plain(); whole(False); globals()[name](); gd = ground(G - .02, 1.35); made.append(gd)
    sand.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*col, 1); bg.inputs[0].default_value = (*[q * .55 + .45 * k_ for q, k_ in zip(col, (1, .93, .84))], 1) if lum > .7 else (*[q * 1.4 for q in col], 1); bg.inputs[1].default_value = .72 * lum if lum > .7 else .8
    for o in sc.objects:
        if o.type == 'LIGHT': o.data.energy = bright[o.name] * lum
    az, el = rad(az), rad(el); v = Vector((cos(az) * cos(el), sin(az) * cos(el), sin(el))); co.location = Vector((0, 0, cz)) + v * dist; co.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = 78; cam.dof.focus_distance = dist - .5; cam.dof.aperture_fstop = 1.1; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.shift_y = .13
    s0 = time.time(); r.filepath = fn; bpy.ops.render.render(write_still=True); print('FRAME', name, round(time.time() - s0), flush=True)
    for o in made: bpy.data.objects.remove(o)
    made.clear()
