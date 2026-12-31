# Who stands where, the soft tools, light and camera. Read by scene.py
import time; T0 = time.time()
H = .97; W = {}
def stand(x, y, dz=0): return Vector((x, y, top(x, y) + dz))
ground = lambda M, p: M @ Vector(p)
# Middle: stands and holds a long mop with a round plush head
at = stand(CX - .03, .10, .012); hd = V(.012, -.235, 0); shaft = lambda t: V(-.02 + .17 * t, -.245 + .06 * t, .02 + t)
h1, h2 = shaft(.70), shaft(.50); G1 = shaft(1) - shaft(0)
M, wr, f = person('mid', at, .10, H, (0, .02, .505), (.0, -.015, .735), (.005, -.055, .905), (.12, -.93, -.42), (shaft(.50), shaft(.66)), (G1, G1), ((-.085, .02, .048), (.090, -.01, .048)), SKIN[0], elbows=((-.7, .4, -.6), (.8, .5, -.7)))
tip = M @ Vector(shaft(0).tolist()); tz = top(tip.x, tip.y); a, b = Vector((tip.x, tip.y, tz + .05)), M @ Vector(shaft(.86).tolist()); tube([a, b], .0125, WOOD, 'mop'); tube([a, a + (b - a) * .10], .022, GOLDP, 'mopc'); fluffy((tip.x, tip.y, tz + .035), (b - a), .125, .05)
# Left: kneels and wipes with a folded cloth
at = stand(-.56, -.20, .012); yaw = math.radians(78)
M0 = Matrix.Translation(at) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Scale(H * 1.02, 4)
def palm(x, y): w = M0 @ Vector((x, y, 0)); w.z = top(w.x, w.y) + .040; return tuple(M0.inverted() @ w)
M, wr, f = person('left', at, yaw, H * 1.02, (0, .06, .270), (.0, -.135, .325), (.0, -.255, .430), (.10, -.80, -.62), (palm(-.100, -.265), palm(.090, -.225)), (None, None), ((-.075, .33, .055), (.085, -.10, .048)), SKIN[1], knees=((0, -.5, -1), (0, -1, .5)), elbows=((-1, .2, .3), (1, .2, .3)), kneel={0: (0, .25, -1)})
c = (M @ wr[0] + M @ wr[1]) / 2 + (M.to_3x3() @ Vector((0, -.055, 0)))
def towel(c, w, d, rot):
    n = 90; v = []; ca, sa = math.cos(rot), math.sin(rot)
    for i in range(n):
        for j in range(n):
            u, t = (i / (n - 1) - .5) * w, (j / (n - 1) - .5) * d; x, y = c.x + ca * u - sa * t, c.y + sa * u + ca * t; wv = .010 * math.sin(26 * u + 4 * math.sin(16 * t)) + .008 * math.sin(31 * t + 9 * u); v.append((x, y, top(x, y) + .022 + wv + .012 * math.exp(-((u / .1) ** 2 + (t / .1) ** 2))))
    me = bpy.data.meshes.new('towel'); me.from_pydata(v, [], [(i * n + j, i * n + n + j, i * n + n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.update(); o = put('towel', me, TOWEL); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .016; m.offset = 0; m = o.modifiers.new('b', 'SUBSURF'); m.levels = m.render_levels = 1
towel(c, .30, .24, .5)
# Right: leans in with a long soft brush
at = stand(.86, -.06, .012); yaw = math.radians(-72)
MR = Matrix.Translation(at) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Scale(H, 4); e0 = MR @ Vector((.02, -.62, 0)); e0.z = top(e0.x, e0.y) + .13; s0, s1 = V(*(MR.inverted() @ e0)), V(.02, .10, .72); sh_ = lambda t: s0 + (s1 - s0) * t; G2 = s1 - s0
M, wr, f = person('right', at, yaw, H, (0, .07, .475), (.0, -.075, .665), (.0, -.180, .800), (-.12, -.86, -.50), (sh_(.55), sh_(.74)), (G2, G2), ((-.08, .13, .048), (.085, -.07, .048)), SKIN[2], elbows=((-.6, .5, -.5), (.8, .8, -.3)))
e0, e1 = M @ Vector(s0.tolist()), M @ Vector(s1.tolist()); tube([e0, e1], .0125, WOOD, 'pole')
ax = (e1 - e0).normalized(); ac = Vector((0, 1, 0)); ac = (ac - ax * ac.dot(ax)).normalized(); nn = ax.cross(ac)
bpy.ops.mesh.primitive_cube_add(size=1); hd_ = bpy.context.object; hd_.data.materials.append(WOOD); hd_.matrix_world = Matrix.Translation(e0) @ Matrix((ac, nn, ax)).transposed().to_4x4() @ Matrix.Diagonal((.26, .062, .042, 1)); bv = hd_.modifiers.new('b', 'BEVEL'); bv.width = .012; bv.segments = 5
cu = bpy.data.curves.new('bris', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0021; cu.bevel_resolution = 1
for i in range(2600):
    u, w = rng.uniform(-.122, .122), rng.uniform(-.026, .026); b = e0 + ac * u + nn * w; e = b - ax * rng.uniform(.105, .13) + ac * u * .35 + nn * w * 1.2 + Vector(rng.normal(0, .004, 3)); e.z = max(e.z, top(e.x, e.y) + .004) if i % 4 == 0 else e.z; s = cu.splines.new('POLY'); s.points.add(1); s.points[0].co = (*b, 1); s.points[1].co = (*e, 1); s.points[1].radius = .6
cu.materials.append(BRIS); S.collection.objects.link(bpy.data.objects.new('bris', cu)); brush = e0 - ax * .12
# Side: on the scaffold, rubbing the enamel with a round pad
PZ = 1.33; zP = 2.02; px = side(-.42, zP); at = Vector((-1.37, -.42, PZ + .012)); yaw = math.radians(90)
rel = lambda x, z: V(0, -(x - at.x) / (H * 1.05), (z - PZ) / (H * 1.05))
q0, q1 = rel(px - .10, zP), rel(px - .34, zP - .10)
M, wr, f = person('side', at, yaw, H * 1.05, (0, .035, .505), (.0, -.02, .735), (.0, -.060, .905), (-.18, -.96, -.12), (q1 + (q0 - q1) * .16, q1 + (q0 - q1) * .80), (q0 - q1, q0 - q1), ((-.07, .12, .048), (.075, -.08, .048)), SKIN[3], elbows=((-1, .2, -.8), (1, .1, -.8)))
a, b = Vector((px - .06, -.42, zP)), M @ Vector(q1.tolist()); tube([a, b], .017, WOOD, 'grip'); tube([a, a + (b - a) * .22], .03, GOLDP, 'gripc'); fluffy((px - .025, -.42, zP), (1, 0, .12), .145, .05)
# ---------- scaffold ----------
x0, x1, y0, y1 = -1.62, -.93, -.66, -.10; r = .021
for x in (x0, x1):
    for y in (y0, y1): tube([(x, y, -.4), (x, y, PZ + (.50 if x == x0 or y == y1 else .0))], r, GOLD, 'post')
for z in (PZ + .49, PZ + .26): tube([(x0, y0, z), (x0, y1, z), (x1, y1, z)], r * .85, GOLD, 'rail')
for y in (y0, y1): tube([(x0 - .05, y, PZ - .05), (x1 + .05, y, PZ - .05)], r, GOLD, 'beam'); tube([(x0, y, .42), (x1, y, .42)], r * .85, GOLD, 'beam')
for x in (x0, x1): tube([(x, y0 - .03, PZ - .05), (x, y1 + .03, PZ - .05)], r, GOLD, 'beam')
for x in (x0 + .17, x0 + .40): tube([(x, y0 - .03, -.4), (x, y0 - .03, PZ - .05)], r * .75, GOLD, 'lad')
for k in range(8): z = -.12 + k * .185; tube([(x0 + .17, y0 - .03, z), (x0 + .40, y0 - .03, z)], r * .65, GOLD, 'rung')
for x in (x0, x1):
    for y in (y0, y1):
        for z in (PZ - .05, .42, PZ + .49 if x == x0 or y == y1 else PZ - .05): bpy.ops.mesh.primitive_uv_sphere_add(radius=.037, segments=32, ring_count=20, location=(x, y, z)); o = bpy.context.object; o.data.materials.append(GOLDP); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, PZ - .018)); o = bpy.context.object; o.scale = (x1 - x0 + .12, y1 - y0 + .10, .036); bpy.ops.object.transform_apply(location=False, rotation=False); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .012; bv.segments = 5; o.data.materials.append(mat('deck', (.90, .87, .86), .45))
# ---------- foam, bubbles, drops ----------
for i, (x, y, R) in enumerate([(tip.x + .15, tip.y - .03, .075), (tip.x - .14, tip.y - .02, .06), (brush.x - .02, brush.y - .06, .095), (brush.x - .13, brush.y - .02, .06), (brush.x + .10, brush.y - .08, .05), (c.x + .17, c.y - .05, .055), (.32, -.45, .04)]): foam((x, y, top(x, y) + .012), R, 60, seed=i)
for i, (y, z, R) in enumerate([(-.50, zP - .13, .06), (-.55, zP + .10, .045), (-.52, zP - .27, .038)]): foam((side(y, z) - .004, y, z), R, 46, 1, seed=20 + i)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=40, ring_count=24); ball = bpy.context.object; bpy.ops.object.shade_smooth(); ball.data.materials.append(WATER); ball.location = (0, 30, 0)
def drop(p, r, m=None):
    if m is None and p[2] > 1 and float(tooth(np.array([[p]], np.float32))[0, 0]) < .05: return
    o = bpy.data.objects.new('d', ball.data if m is None else m); o.location = p; o.scale = (r, r, r); S.collection.objects.link(o)
bub = ball.data.copy(); bub.materials.clear(); bm = bpy.data.materials.new('bubble'); bm.use_nodes = True; t = bm.node_tree; t.nodes.clear(); o_ = t.nodes.new('ShaderNodeOutputMaterial'); mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); gl = t.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .02; lw = t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22; em = t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .93, .95, 1); em.inputs[1].default_value = .95; pw = t.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 3.; lw.inputs[0].default_value = .5; t.links.new(lw.outputs['Facing'], pw.inputs[0]); t.links.new(pw.outputs[0], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(em.outputs[0], mx.inputs[2]); ad = t.nodes.new('ShaderNodeMixShader'); ad.inputs[0].default_value = .07; t.links.new(mx.outputs[0], ad.inputs[1]); t.links.new(gl.outputs[0], ad.inputs[2]); t.links.new(ad.outputs[0], o_.inputs[0]); bub.materials.append(bm)
for cx_, cz_, sp, n in [(-.55, 2.75, .30, 26), (tip.x, 2.75, .30, 30), (brush.x, 2.72, .30, 40), (-1.10, 2.25, .22, 34)]:
    for _ in range(n): drop((cx_ + rng.normal(0, sp), -.45 + rng.normal(0, .3), cz_ + rng.normal(0, sp * .7)), abs(rng.normal(0, .0055)) + .0022)
for p, r_ in [((-.98, -.6, 2.72), .038), ((-.86, -.6, 3.08), .026), ((.42, -.7, 2.98), .042), ((1.24, -.5, 2.70), .032), ((.28, -.6, 3.22), .020), ((-1.18, -.7, 2.52), .022), ((1.33, -.4, 2.95), .018)]: drop(p, r_, bub)
r2 = np.random.default_rng(3)
for _ in range(150):  # beads of water on the metal and the enamel's lower edge
    a_, z_ = r2.uniform(-math.pi * .97, -.03), r2.uniform(.42, .84); rr = .705; drop((CX + rr * math.cos(a_), rr * math.sin(a_), z_), r2.uniform(.003, .011))
# ---------- light: a pink studio with large soft boxes ----------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.98, .60, .68, 1); bg.inputs[1].default_value = .30
nt = w.node_tree; lp = nt.nodes.new('ShaderNodeLightPath'); b2 = nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value = (1, .74, .79, 1); b2.inputs[1].default_value = .46; mxw = nt.nodes.new('ShaderNodeMixShader'); ow = next(n for n in nt.nodes if n.type == 'OUTPUT_WORLD'); nt.links.new(lp.outputs['Is Glossy Ray'], mxw.inputs[0]); nt.links.new(bg.outputs[0], mxw.inputs[1]); nt.links.new(b2.outputs[0], mxw.inputs[2]); nt.links.new(mxw.outputs[0], ow.inputs[0])
def area(loc, to, sx, sy, e, col=(1, 1, 1)):
    l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = sx, sy, e, col; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
area((-4.2, -4.6, 5.2), (0, 0, 1.8), 2.6, 3.6, 330); area((4.6, -2.8, 3.0), (.2, 0, 1.7), .8, 5, 190); area((0, 1.5, 6.5), (0, 0, 2), 4, 2.4, 180); area((3.6, 3.4, 3.2), (0, 0, 1.8), 1.6, 3.5, 210, (1, .82, .86)); area((-4.2, 2.6, 2.6), (0, 0, 1.6), 1.2, 3.5, 130, (1, .85, .88)); area((-3.4, -5.6, 1.6), (0, 0, 1.5), .5, 4.5, 70)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co; D = 13.; FW = 3.497; cz = 2.35; co.location = (0, -D, cz); co.rotation_euler = (math.pi / 2, 0, 0); cam.sensor_width = 36; cam.lens = 36 * D / FW; cam.shift_y = (FW / 2 - cz) / FW
S.render.engine = 'CYCLES'; C = S.cycles; C.samples = SPP; C.use_adaptive_sampling = True; C.adaptive_threshold = .012; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 10; C.transparent_max_bounces = 16; C.sample_clamp_indirect = 6; C.caustics_reflective = C.caustics_refractive = False
S.render.film_transparent = True; C.film_transparent_glass = True; S.render.resolution_x = S.render.resolution_y = SIZE; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = float(__import__('os').environ.get('EXPO', '.02'))
if len(A) > 4: S.render.threads_mode = 'FIXED'; S.render.threads = int(A[4])
if CROP: S.render.use_border = S.render.use_crop_to_border = True; S.render.border_min_x, S.render.border_min_y, S.render.border_max_x, S.render.border_max_y = CROP
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.image_settings.color_depth = '16'; S.render.filepath = OUT; print('BUILT', round(time.time() - T0)); bpy.ops.render.render(write_still=True); print('DONE', round(time.time() - T0))
