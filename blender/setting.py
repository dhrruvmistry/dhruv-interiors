"""Where the tower stands: a stone island on a still lake, ringed by mountains. MODE is 'day' or 'night'."""
import numpy as np
import lib, home
from home import *
MODE = os.environ.get('MODE', 'day'); NIGHT = MODE == 'night'
AIR = {'day': ('#b4cde6', .74), 'night': ('#2f4a7c', .15)}[MODE]   # colour and strength of the air between us and the mountains

def _noise(x, y, seed):
    """Smooth value noise, vectorised."""
    r = np.random.RandomState(seed); g = r.rand(256, 256); xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); fx, fy_ = x - xi, y - yi
    u, v = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy_ * fy_ * fy_ * (fy_ * (fy_ * 6 - 15) + 10); s = lambda i, j: g[(xi + i) & 255, (yi + j) & 255]
    return (s(0, 0) * (1 - u) + s(1, 0) * u) * (1 - v) + (s(0, 1) * (1 - u) + s(1, 1) * u) * v
def ridged(x, y, seed, octaves=9):
    """Ridged fractal: sharp crests, eroded gullies."""
    h, a, f, w = np.zeros_like(x), .5, 1., np.ones_like(x)
    for i in range(octaves):
        n = 1 - np.abs(_noise(x * f + i * 17.3, y * f + i * 9.1, seed + i) * 2 - 1); n = n * n * w; w = np.clip(n * 1.7, .3, 1); h += n * a; f *= 2.03; a *= .5
    return h
def air(m, near, far, top):
    """Distance turns everything to air; low ground sits in more mist than the peaks."""
    n, l = m.node_tree.nodes, m.node_tree.links; o = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); s = o.inputs[0].links[0].from_socket
    def rng(src, a, b, c, d): q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; [setattr(q.inputs[i + 1], 'default_value', v) for i, v in enumerate((a, b, c, d))]; l.new(src, q.inputs[0]); return q.outputs[0]
    cd = n.new('ShaderNodeCameraData'); ge = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Position'], sp.inputs[0])
    d = rng(cd.outputs['View Distance'], near, far, .03, top); mist = rng(sp.outputs[2], -8, 42, .5 if not NIGHT else .4, 0); mx = n.new('ShaderNodeMath'); mx.operation = 'ADD'; mx.use_clamp = True; l.new(d, mx.inputs[0]); l.new(mist, mx.inputs[1])
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = hexc(AIR[0]); e.inputs[1].default_value = AIR[1]; x = n.new('ShaderNodeMixShader'); l.new(mx.outputs[0], x.inputs[0]); l.new(s, x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0])
def rock(top):
    """Real aerial photographs of rock and snow, laid on by steepness and height; forest on the low slopes. top = height of the peaks."""
    m, n, l, b = lib._new('mountain'); ge = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Position'], sp.inputs[0]); nn = n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Normal'], nn.inputs[0])
    def math_(op, a, b_=0): q = n.new('ShaderNodeMath'); q.operation = op; [l.new(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, b_))]; return q.outputs[0]
    def rng(src, a, b_, c=0, d=1): q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; [setattr(q.inputs[i + 1], 'default_value', v) for i, v in enumerate((a, b_, c, d))]; l.new(src, q.inputs[0]); return q.outputs[0]
    def mix(f, a, c, mode='MIX'): q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.blend_type = mode; l.new(f, q.inputs[0]) if hasattr(f, 'links') else setattr(q.inputs[0], 'default_value', f); l.new(a, q.inputs[6]); l.new(c, q.inputs[7]) if hasattr(c, 'links') else setattr(q.inputs[7], 'default_value', hexc(c)); return q.outputs[2]
    def photo(tex, size, which='diffuse', turn=0):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; mp.inputs['Rotation'].default_value = (0, 0, turn); l.new(ge.outputs['Position'], mp.inputs[0]); t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(ASSETS, 'textures', tex, which + '.jpg'), check_existing=True); t.projection = 'BOX'; t.projection_blend = .35; l.new(mp.outputs[0], t.inputs[0])
        if which != 'diffuse': t.image.colorspace_settings.name = 'Non-Color'
        return t.outputs[0]
    def noise(sc, det=8, rough=.6): t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = rough; l.new(ge.outputs['Position'], t.inputs['Vector']); return t.outputs[0]
    big, mid = noise(.004, 6), noise(.03, 9); near = photo('aerial_rocks_02', 150); far = photo('aerial_rocks_04', 410, turn=.7); stone = mix(.5, near, far); hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .5; hs.inputs['Value'].default_value = .95; l.new(stone, hs.inputs['Color']); stone = mix(rng(big, .4, .62, 0, .45), hs.outputs[0], '#6f6a66')
    # layers of rock, tilted a little, seen on the steep faces
    band = n.new('ShaderNodeTexNoise'); band.inputs['Detail'].default_value = 7; mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.002, .003, .05); mp.inputs['Rotation'].default_value = (.16, .1, 0); l.new(ge.outputs['Position'], mp.inputs[0]); l.new(mp.outputs[0], band.inputs['Vector']); stone = mix(rng(nn.outputs[2], .75, .5, 0, .28), stone, mix(rng(band.outputs[0], .4, .6), stone, '#2f2e30'))
    # deep snow everywhere; only sheer faces shed it, and even they hold it in every crack
    crack = photo('aerial_rocks_04', 120, 'disp', .3); lie = math_('ADD', nn.outputs[2], math_('ADD', math_('MULTIPLY', math_('SUBTRACT', mid, .5), .55), math_('MULTIPLY', math_('SUBTRACT', crack, .5), .32))); snow = rng(lie, .36, .5); dark = n.new('ShaderNodeHueSaturation'); dark.inputs['Saturation'].default_value = .55; dark.inputs['Value'].default_value = .62; l.new(stone, dark.inputs['Color'])
    white = mix(rng(noise(.09, 10, .7), .35, .7), '#f3f7fc', '#e3ebf5') if False else mix(.14, photo('snow_field_aerial', 90), '#f5f8fc'); fl = n.new('ShaderNodeMix'); fl.data_type = 'RGBA'; fl.inputs[0].default_value = .82; l.new(white, fl.inputs[6]); fl.inputs[7].default_value = hexc('#e6ecf3'); l.new(mix(snow, dark.outputs[0], fl.outputs[2]), b.inputs['Base Color'])
    ro = n.new('ShaderNodeMapRange'); ro.inputs[3].default_value = .95; ro.inputs[4].default_value = .62; l.new(snow, ro.inputs[0]); l.new(ro.outputs[0], b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value = .25
    def bump(src, dist, prev=None, st=1): bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st; bp.inputs['Distance'].default_value = dist; l.new(src, bp.inputs['Height']); prev and l.new(prev, bp.inputs['Normal']); return bp.outputs[0]
    bare = math_('SUBTRACT', 1, math_('MULTIPLY', snow, .9)); wind = noise(.16, 8, .62); l.new(bump(math_('MULTIPLY', crack, bare), 12, bump(math_('MULTIPLY', photo('aerial_rocks_02', 60, 'disp'), bare), 5, bump(wind, 2.2, bump(mid, 7)))), b.inputs['Normal']); air(m, 1200, 9000, .5); return m
VIEW = os.environ.get('VIEW', 'teton,1182,1329,261,1.6').split(',')   # range, viewpoint, compass heading, how much taller than life
def mountains():
    """Real mountains from elevation data, set round our lake at a smaller scale. Finest where the main picture looks."""
    import dem
    H, mpp = dem.load(VIEW[0]); S_ = H.shape[0]; cx, cy, head, tall_ = (float(v) for v in VIEW[1:]); K = .42; hot = np.linspace(rad(-24 - 42), rad(-24 + 42), 3000, endpoint=False); a = np.concatenate([hot, np.linspace(rad(-24 + 42), rad(-24 - 42 + 360), 1100, endpoint=False)]); na, nr = len(a), 1100
    r = 660 * (min(6200, (S_ / 2 - 40) * mpp * K) / 660) ** np.linspace(0, 1, nr); A, R = np.meshgrid(a, r, indexing='ij'); X, Y = R * np.sin(A), R * np.cos(A); B_ = A + rad(head + 24); px, py = np.clip(cx + R / K / mpp * np.sin(B_), 2, S_ - 4), np.clip(cy - R / K / mpp * np.cos(B_), 2, S_ - 4)
    xi, yi = px.astype(int), py.astype(int); fx, fy_ = px - xi, py - yi; w = lambda t, k: (((-.5 * t + 1) * t - .5) * t, (1.5 * t - 2.5) * t * t + 1, ((-1.5 * t + 2) * t + .5) * t, (.5 * t - .5) * t * t)[k]; Z = sum(w(fx, i) * w(fy_, j) * H[yi + j - 1, xi + i - 1] for i in range(4) for j in range(4))
    base = np.percentile(H[int(cy) - 20:int(cy) + 21, int(cx) - 20:int(cx) + 21], 25); Z = (Z - base) * K * tall_; shore = np.clip((R - 700 - 160 * _noise(np.cos(A) * 2.6 + 9, np.sin(A) * 2.6 + 9, 4) - 50 * _noise(np.cos(A) * 14 + 9, np.sin(A) * 14 + 9, 5)) / 420, 0, 1); shore = shore * shore * (3 - 2 * shore)
    steep = np.clip((np.abs(np.gradient(Z, axis=1) / np.gradient(R, axis=1)) + np.abs(np.gradient(Z, axis=0) / (R * np.gradient(a)[:, None]))) * .9, 0, 1.3)
    wx, wy = X + 40 * _noise(X / 130, Y / 130, 12), Y + 40 * _noise(X / 130 + 50, Y / 130, 13); fine = (ridged(wx / 210 + 60, wy / 210 + 60, 5, 8) - .55) * 46 + (ridged(wx / 34 + 90, wy / 34 + 90, 6, 5) - .55) * 7   # gullies and snow flutes the data is too coarse to hold
    Z = Z * shore + 14 * shore ** .5 + fine * steep * shore + 1.6 * _noise(X / 26, Y / 26, 15) * shore - 6; Z = np.maximum(Z, -14); gz = steep
    v = np.stack([X, Y, Z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(na), np.arange(nr - 1), indexing='ij'); q = lambda i, j: (i % na) * nr + j; f = np.stack([q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i + 1, j)], -1).reshape(-1, 4)
    me = bpy.data.meshes.new('mountains'); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 4, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); me.update()
    if me.polygons[len(f) // 2].normal.z < 0: me.flip_normals()
    me.materials.append(rock(float(np.percentile(Z, 99.6)))); forest(X, Y, Z, gz, R); return link(bpy.data.objects.new('mountains', me))
def conifer(seed):
    """A light fir tree, one metre tall, for planting in thousands."""
    r = random.Random(seed); v, f = [], []
    for k in range(13):
        h = .1 + .88 * k / 13; R0 = .2 * (1 - h) ** .8 + .012; nb = 9
        for i in range(nb):
            a = i / nb * 6.283 + r.uniform(-.3, .3) + k; L = R0 * r.uniform(.7, 1.15); w = .33; b = len(v); v += [(0, 0, h + .05), (math.cos(a - w) * L * .62, math.sin(a - w) * L * .62, h - .012), (math.cos(a) * L, math.sin(a) * L, h - .045), (math.cos(a + w) * L * .62, math.sin(a + w) * L * .62, h - .012)]; f.append((b, b + 1, b + 2, b + 3))
    m = plain('fir', '#1f2f26', .9, var=.3)
    if 'aired' not in m:   # snow lies on the upper side of the branches
        n_, l_ = m.node_tree.nodes, m.node_tree.links; b_ = n_['Principled BSDF']; ge = n_.new('ShaderNodeNewGeometry'); t = n_.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .6; l_.new(ge.outputs['Position'], t.inputs['Vector']); k = n_.new('ShaderNodeMapRange'); k.inputs[1].default_value = .42; k.inputs[2].default_value = .56; k.inputs[4].default_value = .85; l_.new(t.outputs[0], k.inputs[0]); x = n_.new('ShaderNodeMix'); x.data_type = 'RGBA'; src = b_.inputs['Base Color'].links; l_.new(k.outputs[0], x.inputs[0]); src and l_.new(src[0].from_socket, x.inputs[6]); x.inputs[7].default_value = hexc('#e9f0f7')
        if not src: x.inputs[6].default_value = hexc('#1f2f26')
        l_.new(x.outputs[2], b_.inputs['Base Color']); air(m, 1200, 9000, .5); m['aired'] = 1
    o = mesh('fir', v, f, m, False); o.location = (0, 0, -500); return o
def forest(X, Y, Z, gz, R):
    """Firs on the lower slopes, thinning out as the ground gets steep or high."""
    rs = np.random.RandomState(3); c = np.argwhere((Z > 1) & (Z < 135) & (gz < .95) & (R < 2300)); w = R[c[:, 0], c[:, 1]] ** 2 * np.clip(1.15 - Z[c[:, 0], c[:, 1]] / 135, 0, 1) * np.clip(_noise(X[c[:, 0], c[:, 1]] / 90 + 70, Y[c[:, 0], c[:, 1]] / 90 + 70, 8) * 2.6 - .75, 0, 1); pick = c[rs.choice(len(c), 60000, p=w / w.sum())]; tot = 4
    for t in range(tot):
        p = pick[t::tot]; x = X[p[:, 0], p[:, 1]] + rs.uniform(-4, 4, len(p)); y = Y[p[:, 0], p[:, 1]] + rs.uniform(-4, 4, len(p)); z = Z[p[:, 0], p[:, 1]] - .6; s = rs.uniform(9, 21, len(p)) * .5; a = rs.uniform(0, 6.28, len(p)); vs = np.concatenate([np.stack([x + s * np.cos(a + k * np.pi / 2), y + s * np.sin(a + k * np.pi / 2), z], -1)[:, None] for k in range(4)], 1).reshape(-1, 3); me = bpy.data.meshes.new('plots'); me.from_pydata(vs.tolist(), [], [(i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 3) for i in range(len(p))]); o = link(bpy.data.objects.new('mountains_firs', me)); o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False; fir = conifer(t); fir.name = 'mountains_fir'; fir.parent = o; fir.location = (0, 0, 0)
def lake():
    m, n, l, b = lib._new('lake'); b.inputs['Base Color'].default_value = hexc('#0b2a33' if not NIGHT else '#0a2036'); b.inputs['Roughness'].default_value = .015; b.inputs['IOR'].default_value = 1.33; tc = n.new('ShaderNodeTexCoord'); prev = None
    for sc, st, di in ((.05, .25, .35), (.35, .22, .07), (1.7, .16, .016)):   # nearly still
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = 3; mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 2.2, 1); l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], t.inputs['Vector']); bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st; bp.inputs['Distance'].default_value = di; l.new(t.outputs[0], bp.inputs['Height'])
        if prev: l.new(prev.outputs[0], bp.inputs['Normal'])
        prev = bp
    l.new(prev.outputs[0], b.inputs['Normal']); w = mesh('lake', [(-9000, -9000, 0), (9000, -9000, 0), (9000, 9000, 0), (-9000, 9000, 0)], [(0, 1, 2, 3)], m, False); w.location.z = -.9; return w
def boulder(mat, x, z, s, seed):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1); r = random.Random(seed); o = Vector((r.uniform(0, 90), r.uniform(0, 90), r.uniform(0, 90)))
    from mathutils import noise
    for v in bm.verts: k = 1 + .34 * noise.noise(v.co * 1.1 + o) + .12 * noise.noise(v.co * 3 + o) + .03 * noise.noise(v.co * 9 + o); v.co = Vector((v.co.x * k * r.uniform(1, 1.001) * 1.25, v.co.y * k, v.co.z * k * .62))
    me = bpy.data.meshes.new('boulder'); bm.to_mesh(me); bm.free(); [setattr(p, 'use_smooth', True) for p in me.polygons]; me.materials.append(mat); ob = link(bpy.data.objects.new('boulder', me)); ob.location = at(x, z, -.95); ob.scale = (s, s, s); ob.rotation_euler.z = r.uniform(0, 6.28)
def island(slabgeo, stone):
    """Wide stone terraces stepping into the water, lit from under each step, with boulders at the edge."""
    st = plain('terrace', '#b9b0a2', .55, bump=.25, bscale=5, var=.12); rk = plain('boulder', '#5d5a56', .8, bump=.9, bscale=3, var=.3)
    for w, d, y, r in ((58, 40, -1.25, 5), (50, 33, -.82, 4.4), (42, 27, -.4, 3.8)):
        slabgeo(w, d, .4, r, st, y, 0, 2)
        if NIGHT: slabgeo(w - .5, d - .5, .03, r - .25, glow('stepglow', 2700, 9), y - .035, 0, 2, bev=.004)
    for i in range(9): box(3.4, .22, 2.3, st, 9.5 + i * .55, -.72, 23.6 + i * 3.1, r=.03)   # stepping stones out to the lake
    r = random.Random(8)
    for i, (x, z, s) in enumerate(((-31, 9, 2.2), (-34, 12.5, 1.2), (-29.5, 15.5, .9), (31, 14, 1.9), (34.5, 10, 2.7), (33, 18, 1.0), (-32, -10, 3), (32, -9, 2.6), (-24, 25, .8), (-21.5, 26.5, .5), (26.5, 26, .6))): boulder(rk, x, z, s, i)
def stars():
    """A clear night: deep blue overhead, a last trace of light on the horizon, sharp stars and a faint Milky Way."""
    w = bpy.data.worlds.new('night'); bpy.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; n.clear(); o = n.new('ShaderNodeOutputWorld'); tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sp.inputs[0]); src = tc.outputs['Generated']
    def m(op, a, b=0): q = n.new('ShaderNodeMath'); q.operation = op; [l.new(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]; return q.outputs[0]
    def rng(v, a, b, c=0, d=1): q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; [setattr(q.inputs[i + 1], 'default_value', k) for i, k in enumerate((a, b, c, d))]; l.new(v, q.inputs[0]); return q.outputs[0]
    grad = home._ramp(n, l, sp.outputs[2], [(0, '#3d5478'), (.12, '#263a60'), (.35, '#121f3f'), (1, '#070d20')])
    dot = n.new('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'; l.new(src, dot.inputs[0]); dot.inputs[1].default_value = Vector((.62, -.22, .75)).normalized(); band = rng(m('ABSOLUTE', dot.outputs['Value']), .34, 0)
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = .62; l.new(src, nz.inputs['Vector']); milk = m('MULTIPLY', band, rng(nz.outputs[0], .38, .75)); total = None
    for sc, size, dens, pw in ((210, .085, .72, 1.6), (90, .05, .86, 6), (36, .03, .8, 16)):
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = sc; l.new(src, v.inputs['Vector']); c = n.new('ShaderNodeSeparateColor'); l.new(v.outputs['Color'], c.inputs[0]); lim = m('SUBTRACT', dens, m('MULTIPLY', milk, .45)); st = m('MULTIPLY', m('MULTIPLY', rng(v.outputs['Distance'], size, 0), m('GREATER_THAN', c.outputs[0], lim)), m('MULTIPLY', c.outputs[1], pw)); total = m('ADD', total, st) if total else st
    total = m('MULTIPLY', total, rng(sp.outputs[2], .02, .3)); a = n.new('ShaderNodeBackground'); l.new(grad.outputs[0], a.inputs[0]); a.inputs[1].default_value = float(os.environ.get('NIGHTSKY', .42)); b = n.new('ShaderNodeBackground'); b.inputs[0].default_value = hexc('#dfe8ff'); l.new(total, b.inputs[1]); k = n.new('ShaderNodeBackground'); k.inputs[0].default_value = hexc('#a9b4e0'); l.new(m('MULTIPLY', milk, .055), k.inputs[1])
    p = n.new('ShaderNodeAddShader'); l.new(a.outputs[0], p.inputs[0]); l.new(b.outputs[0], p.inputs[1]); r = n.new('ShaderNodeAddShader'); l.new(p.outputs[0], r.inputs[0]); l.new(k.outputs[0], r.inputs[1]); l.new(r.outputs[0], o.inputs[0]); return w
SUN = {'day': dict(e=6.2, c=(1, .82, .62), a=.5, at=(-90, 14, 36)), 'night': dict(e=1.1, c=(.5, .67, 1), a=1.5, at=(-80, 34, 40))}[MODE]
def sky_light(sky):
    """The sky, and the sun or moon that goes with it."""
    if NIGHT: stars()
    else: sky(os.environ.get('SKY_DAY', 'kloppenheim_06_puresky_4k'), .5, float(os.environ.get('TURN', 120)), .56, sat=1.3)
    d = bpy.data.lights.new('sun', 'SUN'); d.angle = rad(SUN['a']); d.energy = SUN['e']; d.color = SUN['c']; o = link(bpy.data.objects.new('sun', d)); x, z, y = SUN['at']; o.rotation_euler = (at(0, 0, 0) - at(x, z, y)).to_track_quat('-Z', 'Y').to_euler(); return o
