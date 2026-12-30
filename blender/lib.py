"""Shared Blender helpers: scanned materials, soft furnishings, light and camera. Units are metres.
Plan coordinates match the website: x left-right, z back(-) to front(+). at(x, z, y) converts to Blender."""
import bpy, bmesh, math, os, random, time
import numpy as np
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); ASSETS = os.path.join(HERE, 'assets'); WORK = os.path.join(HERE, 'work'); os.makedirs(WORK, exist_ok=True)
at = lambda x, z, y=0: Vector((x, -z, y))
rad = math.radians

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = d.type == 'METAL'
    s.cycles.device = 'GPU'; s.unit_settings.system = 'METRIC'
    s.view_settings.view_transform = 'AgX'
    return s

# ---------- materials ----------
_m = {}
def hexc(h): h = h.lstrip('#'); return tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1,)
def _new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; return m, n, m.node_tree.links, next(x for x in n if x.type == 'BSDF_PRINCIPLED') if any(x.type == 'BSDF_PRINCIPLED' for x in n) else None
def plain(name, color, rough=.5, metal=0, coat=0, sheen=0, bump=0, bscale=40, var=.08, sss=0, trans=0, alpha=1):
    if name in _m: return _m[name]
    m, n, l, b = _new(name); b.inputs['Base Color'].default_value = hexc(color); b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Transmission Weight'].default_value = trans; b.inputs['Alpha'].default_value = alpha
    tc = n.new('ShaderNodeTexCoord'); ns = n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 3.5; ns.inputs['Detail'].default_value = 8; l.new(tc.outputs['Object'], ns.inputs['Vector'])
    r = n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = max(.02, rough - var); r.inputs['To Max'].default_value = min(1, rough + var); l.new(ns.outputs[0], r.inputs['Value']); l.new(r.outputs[0], b.inputs['Roughness'])
    if bump: n2 = n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = bscale; n2.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], n2.inputs['Vector']); bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .01; l.new(n2.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    _m[name] = m; return m
def scan(name, tex, scale=1, tint=None, mix=.0, rough=1, bright=1, sat=1, nor=1, rot=0, sheen=0, coat=0, keep_color=True, axis=None):
    """A scanned texture set, projected at real-world scale. tint recolours it; keep_color=False uses only its relief."""
    if name in _m: return _m[name]
    m, n, l, b = _new(name); d = os.path.join(ASSETS, 'textures', tex); f = {os.path.splitext(x)[0]: os.path.join(d, x) for x in os.listdir(d) if not x.endswith('.part')}
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / scale,) * 3; mp.inputs['Rotation'].default_value = axis or (0, 0, rad(rot)); l.new(tc.outputs['Object'], mp.inputs['Vector'])
    def img(k, cs):
        i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f[k], check_existing=True); i.image.colorspace_settings.name = cs; i.projection = 'BOX'; i.projection_blend = .15; l.new(mp.outputs[0], i.inputs['Vector']); return i
    col = hexc(tint) if tint else None
    if keep_color:
        i = img('diffuse', 'sRGB'); h = n.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; h.inputs['Value'].default_value = bright; l.new(i.outputs[0], h.inputs['Color']); out = h.outputs[0]
        if col: x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = mix; l.new(out, x.inputs[6]); x.inputs[7].default_value = col; out = x.outputs[2]
        l.new(out, b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = col
    if 'rough' in f: r = img('rough', 'Non-Color'); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.use_clamp = True; q.inputs[1].default_value = rough; l.new(r.outputs[0], q.inputs[0]); l.new(q.outputs[0], b.inputs['Roughness'])
    if 'displacement' in f and nor: g = img('displacement', 'Non-Color'); bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = min(1, .5 * nor); bp.inputs['Distance'].default_value = .004 * max(1, nor); l.new(g.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .25
    _m[name] = m; return m
def glow(name, temp=2700, power=8):
    if name in _m: return _m[name]
    m, n, l, _ = _new(name); n.clear(); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*kelvin(temp), 1); e.inputs[1].default_value = power; o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); _m[name] = m; return m
def glass(name='glass', tint='#f4faf8', rough=0):
    """Architectural glass: reflects and tints but lets light and shadow rays straight through."""
    if name in _m: return _m[name]
    m, n, l, _ = _new(name); n.clear(); o = n.new('ShaderNodeOutputMaterial'); t = n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = hexc(tint); g = n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = rough; fr = n.new('ShaderNodeFresnel'); ge = n.new('ShaderNodeNewGeometry'); io = n.new('ShaderNodeMapRange'); io.inputs['To Min'].default_value = 1.45; io.inputs['To Max'].default_value = 1 / 1.45; l.new(ge.outputs['Backfacing'], io.inputs[0]); l.new(io.outputs[0], fr.inputs[0]); mx = n.new('ShaderNodeMixShader'); lp = n.new('ShaderNodeLightPath'); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; inv = n.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1
    l.new(lp.outputs['Is Shadow Ray'], inv.inputs[1]); l.new(fr.outputs[0], q.inputs[0]); l.new(inv.outputs[0], q.inputs[1]); l.new(q.outputs[0], mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(g.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0]); _m[name] = m; return m
def sheer(name='sheer', color='#f2ebdf', through=.45):
    if name in _m: return _m[name]
    m, n, l, _ = _new(name); n.clear(); o = n.new('ShaderNodeOutputMaterial'); a = n.new('ShaderNodeBsdfDiffuse'); a.inputs[0].default_value = hexc(color); b = n.new('ShaderNodeBsdfTranslucent'); b.inputs[0].default_value = hexc(color); t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = .5; y = n.new('ShaderNodeMixShader'); lw = n.new('ShaderNodeLayerWeight'); r = n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = through; r.inputs['To Max'].default_value = .05; l.new(lw.outputs['Facing'], r.inputs[0]); l.new(r.outputs[0], y.inputs[0]); l.new(a.outputs[0], x.inputs[1]); l.new(b.outputs[0], x.inputs[2]); l.new(x.outputs[0], y.inputs[1]); l.new(t.outputs[0], y.inputs[2]); l.new(y.outputs[0], o.inputs[0]); _m[name] = m; return m

# ---------- geometry ----------
def link(o, parent=None): bpy.context.scene.collection.objects.link(o); o.parent = parent; return o
def mesh(name, verts, faces, mat=None, smooth=True, parent=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update(); o = link(bpy.data.objects.new(name, me), parent)
    if mat: me.materials.append(mat)
    if smooth: me.shade_smooth()
    return o
def group(x=0, z=0, y=0, rot=0, parent=None): e = link(bpy.data.objects.new('g', None), parent); e.location = at(x, z, y); e.rotation_euler.z = rad(rot); return e
def box(w, h, d, mat, x=0, y=0, z=0, r=.004, seg=3, parent=None, rot=(0, 0, 0)):
    """w across, h up, d deep; centred on x, z and y. Every edge is rounded, as real edges are."""
    a, b, c = w / 2, d / 2, h / 2
    o = mesh('box', [(sx * a, sy * b, sz * c) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, bool(r), parent)   # flat-shaded unless its edges are rounded
    o.location = at(x, z, y); o.rotation_euler = rot
    if r: m = o.modifiers.new('b', 'BEVEL'); m.width = min(r, a * .98, b * .98, c * .98); m.segments = seg; m.harden_normals = True; m.limit_method = 'NONE'
    return o
def lathe(profile, mat, x=0, y=0, z=0, seg=96, parent=None, soft=0):
    v, f = [], []; n = len(profile)
    for i in range(seg): a = i / seg * 2 * math.pi; v += [(r * math.cos(a), r * math.sin(a), h) for r, h in profile]
    for i in range(seg):
        for j in range(n - 1): a, b = i * n + j, ((i + 1) % seg) * n + j; f.append((a, b, b + 1, a + 1))
    o = mesh('lathe', v, f, mat, True, parent); o.location = at(x, z, y); m = o.modifiers.new('e', 'WELD'); m.merge_threshold = .0002
    if soft: m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = soft
    return o
def disc(r, h, mat, x=0, y=0, z=0, bev=.006, parent=None): b = min(bev, h / 2.2); return lathe([(0, 0), (r - b, 0), (r - b * .3, b * .3), (r, b), (r, h - b), (r - b * .3, h - b * .3), (r - b, h), (0, h)], mat, x, y, z, 128, parent)
def tube(pts, r, mat, parent=None, smooth=True, cyc=False):
    c = bpy.data.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.resolution_u = 24; c.use_fill_caps = True; s = c.splines.new('BEZIER' if smooth else 'POLY')
    P = s.bezier_points if smooth else s.points; P.add(len(pts) - 1)
    for p, q in zip(P, pts):
        if smooth: p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
        else: p.co = (*q, 1)
    s.use_cyclic_u = cyc; o = link(bpy.data.objects.new('tube', c), parent); c.materials.append(mat); return o
def ring(R, r, mat, x=0, y=0, z=0, parent=None): o = tube([(R * math.cos(i * math.pi / 6), R * math.sin(i * math.pi / 6), 0) for i in range(12)], r, mat, parent, True, True); o.data.resolution_u = 12; o.location = at(x, z, y); return o
def flutes(w, h, mat, pitch=.05, depth=.022, x=0, y=0, z=0, parent=None, gap=.12):
    """Half-round vertical battens as one mesh."""
    n = max(1, round(w / pitch)); p = w / n; v, f = [], []; k = 9
    for i in range(n):
        cx = -w / 2 + p * (i + .5); R = p * (1 - gap) / 2; s = len(v)
        for t in (-h / 2, h / 2): v += [(cx + R * math.cos(a), -depth * math.sin(a), t) for a in [j / (k - 1) * math.pi for j in range(k)]]
        f += [(s + j, s + j + k, s + j + k + 1, s + j + 1) for j in range(k - 1)] + [tuple(s + k + j for j in range(k))]
    o = mesh('flutes', v, f, mat, True, parent); o.location = at(x, z, y); return o

# ---------- cloth ----------
def _settle(o, frames):
    s = bpy.context.scene; s.frame_start = 1; s.frame_end = frames
    for f in range(1, frames + 1): s.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me; s.frame_set(1); return o
def cushion(w, h, t, mat, puff=1, seed=0, seam=None, res=26):
    """An upholstered cushion inflated by cloth simulation. Lies flat; w across, h deep, t thick."""
    key = f'cush{w:.2f}{h:.2f}{t:.2f}{puff}{seed}'
    if key in bpy.data.meshes: o = link(bpy.data.objects.new('cushion', bpy.data.meshes[key].copy())); o.data.materials.clear(); o.data.materials.append(mat); return o
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); nx = max(6, round(res * w / max(w, h))); ny = max(6, round(res * h / max(w, h))); nz = max(1, round(res * t / max(w, h)))
    for ax, n in ((0, nx), (1, ny), (2, nz)):
        if n > 1: bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co).normalized()[ax]) > .9], cuts=n - 1, use_grid_fill=True)
    r = random.Random(seed)
    for v in bm.verts: v.co = Vector((v.co.x * w, v.co.y * h, v.co.z * t)) + Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * .0025
    me = bpy.data.meshes.new(key); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('cushion', me)); c = o.modifiers.new('c', 'CLOTH'); st = c.settings; st.quality = 6; st.mass = .25; st.tension_stiffness = st.compression_stiffness = 22; st.shear_stiffness = 9; st.bending_stiffness = .6; st.use_pressure = True; st.uniform_pressure_force = 3.2 * puff; st.effector_weights.gravity = 0; st.shrink_min = -.05 * puff; c.collision_settings.use_collision = False
    _settle(o, 26); o.data.name = key; o.data.shade_smooth(); o.data.materials.clear(); o.data.materials.append(mat); m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 2; return o
def place(o, x, z, y, pitch=0, turn=0, roll=0, parent=None): o.parent = parent; o.rotation_mode = 'XYZ'; o.location = at(x, z, y); o.rotation_euler = (rad(pitch), rad(roll), rad(turn)); return o
def drape(w, h, colliders, mat, x, z, y, turn=0, frames=60, res=64, seed=1, thick=.006):
    """Drop a throw onto things and keep the folds it lands in."""
    nx, ny = int(res * w / max(w, h)), int(res * h / max(w, h)); r = random.Random(seed); v = [(w * (i / nx - .5), h * (j / ny - .5), .03 * math.sin(i * .62 + seed + .5 * math.sin(j * .09)) + r.uniform(-.005, .005)) for j in range(ny + 1) for i in range(nx + 1)]
    o = mesh('throw', v, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], mat); o.location = at(x, z, y); o.rotation_euler.z = rad(turn)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()   # collide with a plain world-space copy
    for k in colliders: e = k.evaluated_get(dg); tmp = e.to_mesh(); tmp.transform(k.matrix_world); bm.from_mesh(tmp); e.to_mesh_clear()
    pm = bpy.data.meshes.new('proxy'); bm.to_mesh(pm); bm.free(); proxy = link(bpy.data.objects.new('proxy', pm)); proxy.modifiers.new('tri', 'TRIANGULATE'); proxy.modifiers.new('col', 'COLLISION'); proxy.collision.thickness_outer = .01; proxy.collision.cloth_friction = 25; proxy.hide_render = True
    c = o.modifiers.new('c', 'CLOTH'); st = c.settings; st.quality = 8; st.mass = .35; st.tension_stiffness = 12; st.compression_stiffness = 12; st.shear_stiffness = 5; st.bending_stiffness = .12; st.air_damping = 2; c.collision_settings.collision_quality = 4; c.collision_settings.distance_min = .006; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .006
    _settle(o, frames); bpy.data.objects.remove(proxy); z = [(o.matrix_world @ v.co) for v in o.data.vertices]; print('THROW', [round(min(p[i] for p in z), 2) for i in range(3)], [round(max(p[i] for p in z), 2) for i in range(3)], [k.name for k in colliders]); o.data.shade_smooth(); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = thick; m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 2; return o
def curtain(w, h, mat, x, z, y=0, folds=9, depth=.055, seed=0, parent=None, turn=0):
    r = random.Random(seed); nx, ny = folds * 22, 40; ph = [r.uniform(0, 6.3) for _ in range(6)]; v = []
    for j in range(ny + 1):
        t = j / ny
        for i in range(nx + 1):
            u = i / nx; q = u * folds * 2 * math.pi + .55 * math.sin(u * 7 + ph[0]) + .25 * math.sin(t * 2.1 + u * 11 + ph[1]) * (1 - t); d = depth * (.72 + .28 * math.sin(u * 9 + ph[2])) * (1.12 - .35 * t); v.append((w * (u - .5) + .012 * math.sin(q * 2 + ph[3]) + .02 * math.sin(t * 3 + ph[4]) * (1 - t), d * math.sin(q) + .012 * math.sin(t * 5 + u * 15), t * h))
    o = mesh('curtain', v, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], mat, True, parent); o.location = at(x, z, y); o.rotation_euler.z = rad(turn); o.visible_shadow = False; return o   # no shadow: it draws a jagged edge on the ceiling
NOPILE = False
def pile(w, d, mat, x, z, y=0, length=.018, density=26000, seed=0, parent=None, thick=.0009, shape=None):
    """Rug fibres as real strands."""
    if NOPILE: return box(w, .012, d, mat, x, y + .008, z, r=.002, parent=parent)
    r = np.random.default_rng(seed); n = int(w * d * density); p = np.stack([(r.random(n) - .5) * w, (r.random(n) - .5) * d], 1)
    if shape == 'round': p = p[(p[:, 0] / w * 2) ** 2 + (p[:, 1] / d * 2) ** 2 < 1]; n = len(p)
    k = 4; L = length * (.75 + .5 * r.random(n)); a = r.random(n) * 6.283; big = np.sin(p[:, 0] * 3.1) + np.cos(p[:, 1] * 2.7 + p[:, 0]); lean = .35 + .3 * r.random(n); dx = np.cos(a) * lean + big * .16; dy = np.sin(a) * lean; t = np.linspace(0, 1, k)
    P = np.zeros((n, k, 3), np.float32); P[:, :, 0] = p[:, 0, None] + dx[:, None] * L[:, None] * t ** 1.6; P[:, :, 1] = p[:, 1, None] + dy[:, None] * L[:, None] * t ** 1.6; P[:, :, 2] = L[:, None] * t * .9
    c = bpy.data.hair_curves.new('pile'); c.add_curves([k] * n); c.position_data.foreach_set('vector', P.ravel()); rr = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); rr.data.foreach_set('value', np.tile(np.linspace(thick, thick * .55, k), n).astype(np.float32)); c.materials.append(mat); o = link(bpy.data.objects.new('pile', c), parent); o.location = at(x, z, y); return o

# ---------- downloaded models ----------
_lib = {}
def model(name, x=0, z=0, y=0, rot=0, scale=1, parent=None, only=None):
    if name not in _lib:
        before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, 'models', name, name + '.gltf')); new = [o for o in bpy.data.objects if o not in before]; col = bpy.data.collections.new('lib_' + name)
        for o in new:
            for c in list(o.users_collection): c.objects.unlink(o)
            col.objects.link(o)
        _lib[name] = col
    col = _lib[name]
    if only is not None:
        key = f'{name}#{only}'
        if key not in _lib: k = bpy.data.collections.new('lib_' + key); src = sorted([o for o in col.objects if o.type == 'MESH'], key=lambda o: o.name)[only]; c = src.copy(); c.parent = None; c.matrix_world = src.matrix_world.copy(); bb = [c.matrix_world @ Vector(b) for b in c.bound_box]; c.matrix_world = Matrix.Translation(-Vector((sum(b.x for b in bb) / 8, sum(b.y for b in bb) / 8, min(b.z for b in bb)))) @ c.matrix_world; k.objects.link(c); _lib[key] = k
        col = _lib[key]
    e = link(bpy.data.objects.new(name, None), parent); e.instance_type = 'COLLECTION'; e.instance_collection = col; e.location = at(x, z, y); e.rotation_euler.z = rad(rot); e.scale = (scale,) * 3; return e

# ---------- light, camera, render ----------
def sky(name, strength=1, turn=0, camera_strength=None, tilt=0, sat=1, gamma=1):
    w = bpy.data.worlds.new('sky'); bpy.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; n.clear(); o = n.new('ShaderNodeOutputWorld'); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (rad(tilt), 0, rad(turn)); e = n.new('ShaderNodeTexEnvironment'); d = os.path.join(ASSETS, 'hdris'); e.image = bpy.data.images.load(os.path.join(d, next(f for f in os.listdir(d) if f.startswith(name) and not f.endswith('.part')))); l.new(tc.outputs['Generated'], mp.inputs[0]); l.new(mp.outputs[0], e.inputs[0])
    a = n.new('ShaderNodeBackground'); a.inputs[1].default_value = strength; l.new(e.outputs[0], a.inputs[0]); b = n.new('ShaderNodeBackground'); b.inputs[1].default_value = camera_strength or strength; hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = sat; gm = n.new('ShaderNodeGamma'); gm.inputs[1].default_value = gamma; l.new(e.outputs[0], gm.inputs[0]); l.new(gm.outputs[0], hs.inputs['Color']); l.new(hs.outputs[0], b.inputs[0]); l.new(hs.outputs[0], a.inputs[0]); lp = n.new('ShaderNodeLightPath'); mx = n.new('ShaderNodeMixShader'); l.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); l.new(a.outputs[0], mx.inputs[1]); l.new(b.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0]); return w
def kelvin(k):
    t = k / 100; r = 1 if t <= 66 else 1.29 * (t - 60) ** -.133; g = (.39 * math.log(t) - .632) if t <= 66 else 1.13 * (t - 60) ** -.0755; b = 1 if t >= 66 else 0 if t <= 19 else .543 * math.log(t - 10) - 1.196; c = [max(0, min(1, v)) ** 2.2 for v in (r, g, b)]; return tuple(v * .22 + .78 * w for v, w in zip(c, (1, .85, .68)))   # softened, as a camera balanced for warm rooms sees it
def light(kind, x, z, y, watts, k=2700, size=.1, to=None, angle=60, blend=.6, sizey=None, parent=None):
    d = bpy.data.lights.new('l', kind); d.energy = watts; d.color = kelvin(k); o = link(bpy.data.objects.new('l', d), parent); o.location = at(x, z, y)
    if kind == 'AREA': d.size = size; d.shape = 'RECTANGLE' if sizey else 'SQUARE'; d.size_y = sizey or size
    else: d.shadow_soft_size = size
    if kind == 'SPOT': d.spot_size = rad(angle); d.spot_blend = blend
    if to: o.rotation_euler = (at(*to) - o.location).to_track_quat('-Z', 'Y').to_euler()
    return o
def camera(pos, look, lens=28, focus=None, fstop=4, portrait=False, level=True):
    """Level by default with vertical shift, so walls stay straight as in architectural photography."""
    c = bpy.data.cameras.new('cam'); o = link(bpy.data.objects.new('cam', c)); bpy.context.scene.camera = o; o.location = at(*pos); t = at(*look); d = t - o.location; c.lens = lens; c.sensor_width = 36; c.sensor_fit = 'HORIZONTAL' if not portrait else 'VERTICAL'
    if portrait: c.sensor_height = 36
    if level: o.rotation_euler = Vector((d.x, d.y, 0)).to_track_quat('-Z', 'Y').to_euler(); c.shift_y = d.z / math.hypot(d.x, d.y) * lens / 36
    else: o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.clip_start = .05; c.clip_end = 5000
    if focus: c.dof.use_dof = True; c.dof.focus_distance = (at(*focus) - o.location).length; c.dof.aperture_fstop = fstop
    return o
def render(path, w, h, spp=128, exposure=0, wb=6500, look='AgX - Medium High Contrast', bounces=10, noise=.02):
    s = bpy.context.scene; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = noise; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'
    try: c.denoising_use_gpu = True
    except Exception: pass
    c.max_bounces = bounces; c.diffuse_bounces = 6; c.glossy_bounces = 5; c.transparent_max_bounces = 24; c.sample_clamp_indirect = 6; c.caustics_reflective = c.caustics_refractive = False; c.blur_glossy = .8
    try: s.view_settings.look = look
    except TypeError: s.view_settings.look = 'None'
    s.view_settings.use_white_balance = wb != 6500; s.view_settings.white_balance_temperature = wb; s.view_settings.exposure = exposure; s.render.image_settings.file_format = 'PNG'; s.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); print(f'RENDERED {path} {w}x{h} {spp}spp in {time.time() - t:.1f}s', flush=True)
