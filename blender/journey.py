"""One camera, one scene, no cuts.
  open     the island surfaces and twelve floors come down and stack; ends on the building
  out      floor 8 slides out over the lake while the camera flies above it; ends on the plan
  living, kitchen, bedroom, bath   the camera drops from the plan into the room
MODE=day|night blender -b -P journey.py -- film|still|test SHOT[,SHOT] WIDTH HEIGHT SAMPLES [FRAMES for test: 0..1 list]
Finished frames are kept, so it can be stopped and started again."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tower, rooms
from tower import *
from setting import MODE, NIGHT
what, shots, W, HH, N = (a := sys.argv[sys.argv.index('--') + 1:])[0], a[1].split(','), *map(int, a[2:5]); tall = HH > W; T = '-tall' if tall else ''
LEN = dict(open=120, out=84, living=57, kitchen=57, bedroom=57, bath=57)
if REAL: LEN = dict(open=120, out=108, **{k: 38 for k in vienta.EYE}); t0 = time.time()
clamp = lambda t: max(0., min(1., t)); ease = lambda t: (lambda t: t * t * t * (t * (6 * t - 15) + 10))(clamp(t)); land = lambda t: 1 - (1 - clamp(t)) ** 4; mix = lambda a, b, k: a + (b - a) * k
reset(); _, homes = build(True); setting.sky_light(sky); H8 = homes[OPEN - 1]; front = bpy.data.objects['front8']
# the open home's roof is its own piece, so it can close over us as we drop in
full = next(c for c in bpy.data.collections if c.name.startswith(tower.HOMENAME if REAL else 'HOME_FULL')); lidcol = bpy.data.collections.new('LID')
for o in bpy.data.objects:
    if o.name.startswith('CEIL') and not o.users_collection: lidcol.objects.link(o)
if not lidcol.objects and not REAL: raise SystemExit('roof pieces not found')
lid = inst(lidcol, (0, 0, 0), name='lid')
fill = light('AREA', -6, SLIDE + 3, fy(OPEN) + 15, 0, 3600, 12, (0, SLIDE, fy(OPEN)))
if REAL:   # this lamp must not show up as a pale patch in the lake
    dry = bpy.data.collections.new('NO_FILL'); dry.objects.link(bpy.data.objects['lake']); fill.light_linking.receiver_collection = dry; dry.collection_objects[0].light_linking.link_state = 'EXCLUDE'
seen = {}; [seen.setdefault(o.data.name, (o.data, o.data.energy / 5)) for o in full.all_objects if o.type == 'LIGHT']; inner = list(seen.values())   # build() raises them five-fold
# rig: every storey and the island can move on their own
still = ('lake', 'mountains', 'sun', 'front8', 'lid', f'home{OPEN}'); loose = [o for o in bpy.context.scene.collection.objects if not o.parent and not o.name.startswith(still) and o is not fill]; bpy.context.view_layer.update()
rigs = [group(0, 0, 0) for _ in range(FLOORS + 2)]
for o in loose:
    z = o.location.z; k = 0 if z < BASE - .6 else min(FLOORS + 1, int((z - BASE + .6) / FH) + 1); o.parent = rigs[k]
turn = lambda n: rad(tower.TWIST * (n - OPEN)) if n else 0
SH = {'kitchen': ((5.35, 4.9, 1.3), (6.95, -5, 1.0), 23), 'bedroom': ((-8.65, -.45, 1.2), (-4.6, 4.6, .9), 21), 'bath': ((-6.35, -1.25, 1.3), (-7.75, -5.5, 1.0), 20), 'living': ((.25, -1.75, 1.25), (-.3, 5.5, 1.0), 23)}
TL = {'living': ((1.0, -1.7, 1.3), (-1.4, 5.5, 1.0), 20), 'kitchen': ((5.15, 5.0, 1.35), (7.0, -5, 1.0), 20), 'bedroom': ((-8.65, -.45, 1.3), (-5.0, 3.6, .8), 19), 'bath': ((-6.35, -1.25, 1.35), (-7.35, -5.5, 1.0), 18)}
def grab(c): bpy.context.view_layer.update(); return c.matrix_world.translation.copy(), c.matrix_world.to_quaternion(), c.data.lens, c.data.shift_y
off = lambda p: (p[0], p[1] + SLIDE, p[2] + fy(OPEN)); A, B = grab(cam_building(tall)), grab(cam_top(tall)); R = {k: grab(camera(off(p), off(l), f, portrait=tall)) for k, (p, l, f) in ({k: (vienta.world(*p, h), vienta.world(*l, h - .12), 20) for k, (p, l, h) in vienta.EYE.items()} if REAL else TL if tall else SH).items()}
for o in bpy.data.objects:   # the haze on the mountains glows a little; without this every triangle counts as a lamp, which takes 1.7 GB and most of the time
    if o.type == 'MESH' and len(o.data.polygons) > 50000:
        for m in o.data.materials:
            if m: m.cycles.emission_sampling = 'NONE'; print('NOT A LAMP', o.name, m.name, flush=True)
cam = cam_building(tall); cam.rotation_mode = 'QUATERNION'; bpy.context.scene.camera = cam
EVS = {'day': dict(out=.2, top=-.1, room=1.25), 'night': dict(out=1.45, top=.95, room=1.85)}[MODE]; WB = {'day': (6500, 6300, 5700), 'night': (6500, 6000, 5000)}[MODE]; LAMP = {'day': (5, 1.6, 2.2), 'night': (5, 1.25, 1.5)}[MODE]; FILL = {'day': 0, 'night': 2200}[MODE]
if REAL: EVS['top'] = {'day': -.1, 'night': .75}[MODE]; LAMP = {'day': (5, 1.1), 'night': (5, .62)}[MODE]; FILL = {'day': 0, 'night': 700}[MODE]
TURN = math.pi if REAL else 0
def yp(q): f = q @ Vector((0, 0, -1)); return math.atan2(f.x, f.y), math.asin(max(-1, min(1, f.z)))
def aim(q1, q2, ky, kp):
    """Turn and tilt separately, so the horizon never rolls."""
    (y1, p1), (y2, p2) = yp(q1), yp(q2); dy = (y2 - y1 + math.pi) % (2 * math.pi) - math.pi; y, p = y1 + dy * ky, mix(p1, p2, kp); return Vector((math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), math.sin(p))).to_track_quat('-Z', 'Y')
def setcam(p, q, lens, sh): cam.location = p; cam.rotation_quaternion = q; cam.data.lens = lens; cam.data.shift_y = sh
def place_(m, opened, lidk=0, lidseen=False):
    """m: how far floor 8 is out; opened: railing folded; lidk: roof closed."""
    H8.location = at(0, SLIDE * m, fy(OPEN)); front.location = at(0, 0, fy(OPEN)); front.scale = (1, 1, max(.001, 1 - opened)); front.rotation_euler.z = 0
    lid.location = at(0, SLIDE * m - 13 * (1 - lidk), fy(OPEN)); lid.scale = (1, 1, 1)
    for o in lidcol.objects: o.visible_camera = lidseen
def pose(shot, t):
    """Sets the whole scene for a moment and returns exposure and white balance."""
    lamp = LAMP[0]; fe = 0; ev, wb = EVS['out'], WB[0]
    for n, r in enumerate(rigs): r.location = (0, 0, 0); r.rotation_euler = (0, 0, turn(n))
    if shot == 'open':
        place_(0, 0); setcam(*A); k = ease(t / 1.0); p, q, lens, sh = A; lo = at(-6, 46, 1.1) if not tall else at(4, 50, 1.1); d = Vector((p.x, p.y, 0)); ang = -.95 * (1 - k); rad_ = mix(58, d.length, k); a0 = math.atan2(p.x, -p.y) + ang; tgt = at(-9 if not tall else 0, 0, 0) * k
        pos = Vector((tgt.x + rad_ * math.sin(a0 if tall else math.atan2(p.x + 9, -p.y) + ang), -rad_ * math.cos(a0 if tall else math.atan2(p.x + 9, -p.y) + ang), mix(1.0, p.z, k))) if t < 1 else p
        f = Vector((tgt.x - pos.x, tgt.y - pos.y, 0)); setcam(pos, f.to_track_quat('-Z', 'Y') if t < 1 else q, mix(26, lens, k), mix(.2, sh, k))
        rigs[0].location.z = -9.5 * (1 - land((t - .02) / .3))
        for n in range(1, FLOORS + 2):
            s = .1 + (n - 1) * .043; u = land((t - s) / .34); z = (62 + n * 3) * (1 - u); w = (1 - u) * (1.9 if n % 2 else -1.9); rigs[n].location.z = z; rigs[n].rotation_euler.z = turn(n) + w
            if n == OPEN: H8.location.z = fy(OPEN) + z; H8.rotation_euler.z = w; front.location.z = fy(OPEN) + z; front.rotation_euler.z = w; lid.location.z = fy(OPEN) + z; lid.rotation_euler.z = w
        return ev, wb, lamp, fe
    H8.rotation_euler.z = TURN; lid.rotation_euler.z = 0
    if REAL and shot == 'out':   # the camera follows the home all the way, rising over it as it comes out
        m, g = ease((t - .05) / .62), ease((t - .22) / .7); k = ease(t / .97); place_(m, ease(t / .14)); s_ = vienta.FIT; H8.scale = (s_, s_, mix(1.2, s_, ease(m / .7))); pa, pb = A[0], B[0]; md = Vector((pa.x * .95, pa.y * .92, pb.z * 1.12)); p = pa * (1 - k) ** 2 + md * 2 * k * (1 - k) + pb * k * k
        q = (at(0, SLIDE * m, fy(OPEN) + 1) - p).to_track_quat('-Z', 'Y'); q = aim(A[1], q, ease(t / .5), ease(t / .4)); q = aim(q, B[1], ease((t - .5) / .5), ease((t - .5) / .5)); setcam(p, q if 0 < t < 1 else (A if t <= 0 else B)[1], mix(A[2], B[2], k), mix(A[3], B[3], ease(t / .4)))
        return mix(EVS['out'], EVS['top'], g), mix(WB[0], WB[1], g), mix(LAMP[0], LAMP[1], g), FILL * g
    if REAL and shot != 'open':   # down into a room, ending on the view of its first picture
        e = R[shot]; place_(1, 1); H8.scale = (vienta.FIT,) * 3; fb = B[1] @ Vector((0, 0, -1)); fe_ = e[1] @ Vector((0, 0, -1)); Tb = B[0] + fb * ((fy(OPEN) - B[0].z) / fb.z); Te = e[0] + fe_ * 2.6
        kh, kp = ease(t / .78), ease(t); T_ = Tb.lerp(Te, ease(t / .7)); pos = B[0].lerp(e[0], kh); pos.z = mix(B[0].z, e[0].z, kp); back = Vector((-fe_.x, -fe_.y, 0)).normalized() * 3.2 * math.sin(math.pi * kp) ; pos += back
        q = (T_ - pos).to_track_quat('-Z', 'Y'); q = aim(B[1], q, ease(t / .3), ease(t / .3)); q = aim(q, e[1], ease((t - .7) / .3), ease((t - .7) / .3)); setcam(pos, q if 0 < t < 1 else (B if t <= 0 else e)[1], mix(B[2], e[2], kp), mix(B[3], e[3], ease((t - .7) / .3))); return EVS['top'] + (.25 if MODE == 'day' else 0) * kp, WB[1], LAMP[1], FILL
    if shot == 'out':
        k = ease(t); m = ease((t - .08) / .66); g = ease((t - .22) / .7); place_(m, ease(t / .16)); pa, pb = A[0], B[0]; md = Vector((pa.x * .5 + pb.x * .5, pa.y * .85 + pb.y * .15, pa.z * .3 + pb.z * .7)); setcam(pa * (1 - k) ** 2 + md * 2 * k * (1 - k) + pb * k * k, aim(A[1], B[1], k, ease((t - .06) / .94)) if t < 1 else B[1], mix(A[2], B[2], k), mix(A[3], B[3], k))
        return mix(EVS['out'], EVS['top'], g), mix(WB[0], WB[1], g), mix(LAMP[0], LAMP[1], g), FILL * g
    # drop into a room: circle in and down while always looking at it
    e = R[shot]; ey = fy(OPEN); fb = B[1] @ Vector((0, 0, -1)); Tb = B[0] + fb * ((ey - B[0].z) / fb.z); fe_ = e[1] @ Vector((0, 0, -1)); dist = 4.2; Te = e[0] + fe_ * dist
    kt, kr, kh = ease(t / .72), ease(t / .86), ease((t - .04) / .96); T_ = Tb.lerp(Vector((Te.x, Te.y, ey)), kt); T_.z = mix(ey, e[0].z, ease((t - .5) / .5)); va = B[0] - Tb; vb = e[0] - Te; a1, a2 = math.atan2(va.x, va.y), math.atan2(vb.x, vb.y); da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    az = a1 + da * ease(t / .9); r_ = mix(math.hypot(va.x, va.y), dist, kr); pos = Vector((T_.x + r_ * math.sin(az), T_.y + r_ * math.cos(az), mix(B[0].z, e[0].z, kh)))
    g = ease((t - .3) / .5); place_(1, 1, g, pos.z < ey + 2.75); setcam(pos, (T_ - pos).to_track_quat('-Z', 'Y') if 0 < t < 1 else (B[1] if t <= 0 else e[1]), mix(B[2], e[2], kr), mix(B[3], e[3], ease((t - .5) / .5))); return mix(EVS['top'], EVS['room'], g), mix(WB[1], WB[2], g), mix(LAMP[1], LAMP[2], g), FILL * (1 - g)
KEY = [(o, p) for o in (*rigs, H8, front, lid) for p in ('location', 'rotation_euler', 'scale')] + [(cam, 'location'), (cam, 'rotation_quaternion'), (cam.data, 'lens'), (cam.data, 'shift_y'), (fill.data, 'energy')]
sc = bpy.context.scene; sc.render.use_persistent_data = True; NAME = lambda s: f'f{OPEN}-{s}' if REAL and s != 'building' else s; dirn = lambda s: os.path.join(WORK, 'journey', f'{MODE}-{NAME(s)}{T}')
def go(shot, t, path, spp, noise):
    n = LEN[shot]; dt = 1 / (n - 1); f = 100
    for kf, tt in ((f - 1, t - dt), (f + 1, t + dt), (f, t)):
        ev, wb, lamp, fe = pose(shot, clamp(tt)); fill.data.energy = fe; [o.keyframe_insert(p, frame=kf) for o, p in KEY]
    for d, e in inner: d.energy = e * lamp
    q = cam.data; sc.frame_set(f); sc.render.use_motion_blur = 0 < t < 1; sc.render.motion_blur_shutter = .4; render(path, W, HH, spp, ev, wb=wb, bounces=8 if noise < .02 else 6, noise=noise)
def outlines(shot):
    import json
    J = os.path.join(WORK, 'map.json'); data = json.load(open(J)) if os.path.exists(J) else {}
    if shot == 'top' and REAL:
        from bpy_extras.object_utils import world_to_camera_view as wc
        sc.render.resolution_x, sc.render.resolution_y = W, HH; bpy.context.view_layer.update(); F = vienta.FIT; q = lambda px, py: (lambda c: [round(c.x, 4), round(1 - c.y, 4)])(wc(sc, cam, at(vienta.world(px, py)[0], vienta.world(px, py)[1] + SLIDE, fy(OPEN) + .5 * F)))
        out = {k: [q(*p) for p in pts] for k, pts in vienta.ROOMS.items()}; shot = tower.HOMEID
    elif shot == 'top': out = {k: tower.outline(cam, [at(x, z + SLIDE, fy(OPEN)) for x in (r[0], r[2]) for z in (r[1], r[3])], W, HH) for k, r in ROOMS.items()}
    else:
        out = {}
        for n in range(1, FLOORS + 1):
            c, s_ = math.cos(turn(n)), math.sin(turn(n)); pts = [(x, y) for x, y, _ in ringpts(SW, SD, tower.RC, 0)]; out[str(n)] = tower.outline(cam, [Vector((x * c - y * s_, x * s_ + y * c, fy(n) + h)) for x, y in pts for h in (-.45, 2.95)], W, HH)
    data[shot + T] = {'w': W, 'h': HH, 'shapes': out}; json.dump(data, open(J, 'w'))
def low():
    import subprocess, re
    s = subprocess.run(['pmset', '-g', 'batt'], capture_output=True, text=True).stdout; m = re.search(r'(\d+)%; discharging', s); return bool(m) and int(m[1]) < 20
def lines(path):
    """The same view as a drawing. Red: ink lines. Green: distance, near to far. Blue: the building, by height."""
    import numpy as np, OpenImageIO as oiio
    for m in bpy.data.materials:   # clear glass, or its reflections fill the windows with specks
        o = 'glass' in m.name.lower() and m.use_nodes and [n for n in m.node_tree.nodes if n.type == 'OUTPUT_MATERIAL']
        if o: print('CLEAR', m.name, flush=True); t = m.node_tree.nodes.new('ShaderNodeBsdfTransparent'); [m.node_tree.links.new(t.outputs[0], n.inputs['Surface']) for n in o]
    vl = bpy.context.view_layer; vl.use_pass_normal = vl.use_pass_z = vl.use_pass_position = True; vl.cycles.denoising_store_passes = True; pose('out', 0); c = sc.cycles; c.samples = 12; c.use_denoising = False; sc.render.use_motion_blur = False; sc.render.use_persistent_data = False; sc.render.resolution_x, sc.render.resolution_y = W, HH; f = sc.render.image_settings; f.media_type = 'MULTI_LAYER_IMAGE'; f.file_format = 'OPEN_EXR_MULTILAYER'; sc.render.filepath = path + '.exr'; bpy.ops.render.render(write_still=True)
    names, parts = [], []
    for k in range(oiio.ImageBuf(path + '.exr').nsubimages): b = oiio.ImageBuf(path + '.exr', k, 0); s_ = b.spec(); names += [f'{s_.getattribute("name")}.{n}' for n in s_.channelnames]; parts.append(b.get_pixels(oiio.FLOAT).reshape(HH, W, -1))
    px = np.concatenate(parts, -1); g = lambda k: px[..., [i for i, n in enumerate(names) if k in n]]; print('MATERIALS', [m.name for m in bpy.data.materials], flush=True)
    nrm, z, alb = g('.Normal.')[..., :3], g('Depth')[..., 0], g('Denoising Albedo')[..., :3]; z = np.minimum(z, 9000); lz = np.log(z + 1); posz = [i for i, n in enumerate(names) if 'Position' in n]; pos = px[..., posz]; pos = pos[..., np.argsort([names[i][-1] for i in posz])]
    def grad(a): a = a if a.ndim == 3 else a[..., None]; dx = np.abs(np.roll(a, -1, 1) - np.roll(a, 1, 1)); dy = np.abs(np.roll(a, -1, 0) - np.roll(a, 1, 0)); return np.sqrt((dx ** 2 + dy ** 2).sum(-1))
    near = z < 260; sm = lambda v, lo, hi: np.clip((v - lo) / (hi - lo), 0, 1); lap = np.abs(4 * lz - np.roll(lz, 1, 0) - np.roll(lz, -1, 0) - np.roll(lz, 1, 1) - np.roll(lz, -1, 1)); water = near & (np.abs(pos[..., 2] + .9) < .06)
    ink = np.where(near, np.maximum.reduce([sm(grad(nrm), .35, 1.1), sm(lap, .012, .05), .75 * sm(grad(alb), .1, .4)]), np.maximum(sm(lap, .035, .16), .0)); ink[water & (lap < .02)] = 0; ink = np.maximum(ink, .5 * sm(grad(near.astype(np.float32)), .3, .9)); ink[:3] = ink[-3:] = 0; ink[:, :3] = ink[:, -3:] = 0
    tower_ = near & (np.abs(pos[..., 0]) < 12) & (np.abs(pos[..., 1]) < 9) & (pos[..., 2] > -.3); hgt = np.where(tower_, .08 + .92 * np.clip(pos[..., 2] / (fy(FLOORS + 1) + 4), 0, 1), 0); far = np.clip((lz - np.log(60)) / (np.log(9000) - np.log(60)), 0, 1); out = np.stack([ink, far, hgt], -1).astype(np.float32)
    im = bpy.data.images.new('l', W, HH, alpha=False, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.concatenate([out[::-1], np.ones((HH, W, 1), np.float32)], -1).ravel()); im.filepath_raw = path + '.png'; im.file_format = 'PNG'; im.save(); os.remove(path + '.exr')
print(f'BUILT in {time.time() - t0:.1f}s', flush=True)
if REAL and what in ('film', 'test') and not {'out', 'open'} & set(shots):   # looking down into the home: the far mountains are never seen
    for o in bpy.data.objects:
        if o.name.startswith('mountain'): o.hide_render = True
for shot in shots:
    if what == 'lines': lines(os.path.join(WORK, 'drawing' + T)); continue
    if what == 'still': go('out' if shot in ('building', 'top') else shot, 0 if shot == 'building' else 1, os.path.join(WORK, f'{MODE}-{NAME(shot)}{T}.png'), N, .012); shot in ('building', 'top') and outlines(shot); continue
    for i in ([round(float(x) * (LEN[shot] - 1)) for x in a[5].split(',')] if what == 'test' else range(LEN[shot])):
        os.makedirs(dirn(shot), exist_ok=True); what == 'film' and open(os.path.join(dirn(shot), 'count.txt'), 'w').write(str(LEN[shot])); p = os.path.join(WORK, f'test-{MODE}-{NAME(shot)}{T}-{i:03d}.png') if what == 'test' else os.path.join(dirn(shot), f'{i:04d}.png')
        if what == 'film' and os.path.exists(p): continue
        if what == 'film' and low(): raise SystemExit('PAUSED: battery under 20%')
        go(shot, i / (LEN[shot] - 1), p + '.part.png', N, .08); os.replace(p + '.part.png', p)
    if what == 'film': import subprocess; subprocess.run([bpy.app.binary_path, '-b', '-P', os.path.join(HERE, 'encode.py'), '--', MODE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); print('FILM READY', shot, flush=True)
print('ALL FRAMES', flush=True)
