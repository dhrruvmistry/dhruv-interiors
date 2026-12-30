"""The building on its island. Every floor holds the real furnished home."""
import lib
from home import *
import home, rooms, setting, os
FH = 3.4; BASE = 5.6; FLOORS = 12; OPEN = int(os.environ.get('FLOOR', 7))   # the floor that slides out
HOMES = {7: ('vienta', 'VIENTA_FULL', 'kalpataru-vienta'), 8: ('kharghar', 'KHARGHAR_FULL', 'kharghar-residence'), 9: ('byculla', 'BYCULLA_FULL', 'bar-and-lobby'), 10: ('residence10', 'RESIDENCE10_FULL', 'godrej-planet-byculla')}
REAL = OPEN in HOMES
if REAL: import importlib; vienta = importlib.import_module(HOMES[OPEN][0]); HOMENAME, HOMEID = HOMES[OPEN][1:]
fy = lambda n: BASE + (n - 1) * FH
SHIFT = [0] * 12
TWIST = 0   # degrees each floor turns past the one below; 0 = a straight tower
SW, SD, RC = 21.0, 14.6, 3.2
def slabgeo(w, d, h, r, mat, y, x=0, z=0, bev=.03, parent=None):
    pts = [(sx * (w / 2 - r) + r * math.cos(a), sy * (d / 2 - r) + r * math.sin(a)) for sx, sy, q in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)) for a in [math.pi / 2 * (q + i / 14) for i in range(15)]]; n = len(pts)
    o = mesh('slab', [(px, py, t) for t in (0, h) for px, py in pts], [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat, True, parent); o.location = at(x, z, y); m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 4; m.limit_method = 'ANGLE'; m.angle_limit = rad(50); m.harden_normals = True; return o
def ringpts(w, d, r, y): return [(sx * (w / 2 - r) + r * math.cos(a), sy * (d / 2 - r) + r * math.sin(a), y) for sx, sy, q in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)) for a in [math.pi / 2 * (q + i / 20) for i in range(21)]]
def balustrade(w, d, r, parent, M):
    p = ringpts(w, d, r, 0); n = len(p); mesh('rail', [(x, y, z) for z in (.02, 1.02) for x, y, _ in p], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], M['glass'], True, parent); t = tube([(x, y, 1.03) for x, y, _ in p], .02, M['bronze'], parent, False, True); t = tube([(x, y, .03) for x, y, _ in p], .025, M['bronze'], parent, False, True)
def collect(name):
    c = bpy.data.collections.new(name); root = bpy.context.scene.collection
    for o in list(root.objects): root.objects.unlink(o); c.objects.link(o)
    return c
def inst(col, loc, sx=1, parent=None, name='floor'): e = link(bpy.data.objects.new(name, None), parent); e.instance_type = 'COLLECTION'; e.instance_collection = col; e.location = loc; e.scale = (sx, 1, 1); return e
def build(opened=False):
    M = home.mats(); homecol = rooms.full(False)
    for o in homecol.all_objects:   # rooms glow more strongly when seen from outside at dusk
        if o.type == 'LIGHT': o.data.energy *= 5
    conc = scan('conc', 'white_plaster_02', 3, '#efe8dc', 1, keep_color=False, nor=.5, rough=.9); soff = scan('soffit', 'oak_veneer_01', 1.8, '#c99f6d', .75, rough=1.3, bright=.9)
    # one storey's slab, soffit lights and balustrade, reused on every floor
    slabgeo(SW, SD, .4, RC, conc, -.43, bev=.07); slabgeo(SW - .5, SD - .5, .02, RC - .25, soff, -.505, bev=.004); slabgeo(SW - .16, SD - .16, .06, RC - .08, M['brass'], -.485, bev=.006); slabgeo(SW - .1, SD - .1, .022, RC - .05, glow('edgeline', 2700, .8 if not setting.NIGHT else 2.2), -.452, bev=.002); balustrade(SW - .3, SD - .3, RC - .15, None, M)
    for sx in (-1, 1):   # bronze fins wrap the two ends and wind up the tower as it turns
        for i in range(12):
            z = -4.1 + i * .74; b = box(.3, FH - .5, .06, plain('fin', '#7d5f42', .42, .55, var=.1), sx * (SW / 2 - .42), (FH - .5) / 2 - .02, z, r=.006); b.name = 'fin'
    gl = glow('soffitdl', 2700, 40)
    for i in range(9):
        for s in (-1, 1): disc(.05, .01, gl, -8.8 + i * 2.2, -.516, s * 6.35, .002); light('SPOT', -8.8 + i * 2.2, s * 6.35, -.52, 26, 2700, .04, (-8.8 + i * 2.2, s * 6.2, -6), 95, .8)
    storey = collect('STOREY'); homes = []; crown = bpy.data.collections.new('CROWN'); [crown.objects.link(o) for o in storey.objects if not o.name.startswith('fin')]
    rail8 = bpy.data.collections.new('RAIL8'); bare = bpy.data.collections.new('STOREY8')   # floor 8's railing is separate so it can fold away
    for o in storey.objects: (rail8 if o.name.startswith(('rail', 'tube')) else bare).objects.link(o)
    front8 = group(0, 0, fy(OPEN)); front8.name = 'front8'; inst(rail8, (0, 0, 0), parent=front8, name='rail8')
    if opened:   # the home that slides out: full detail and no ceiling
        openhome = vienta.full() if REAL else rooms.full(True)
        for o in list(openhome.objects):
            if o.name.startswith('CEIL'): openhome.objects.unlink(o)
    r = random.Random(5)
    for n in range(1, FLOORS + 1):
        inst(bare if n == OPEN else storey, at(SHIFT[n - 1], 0, fy(n))); homes.append(inst(openhome if opened and n == OPEN else homecol, at(SHIFT[n - 1], 0, fy(n)), 1 if n % 2 == 0 else -1, name=f'home{n}'))
        if opened and n == OPEN and REAL: homes[-1].scale = (vienta.FIT,) * 3; homes[-1].rotation_euler.z = math.pi   # its balcony leads
        for k in range(3):   # planted balcony edges
            if r.random() < .75:
                X = SHIFT[n - 1] + r.choice([-5.4, -2.2, 2.4, 5.4]) + r.uniform(-.4, .4); w = r.uniform(1.6, 2.6); par = front8 if n == OPEN else None; lift = 0 if par else fy(n); box(w, .5, .5, M['bronze'], X, lift + .24, 6.5, r=.02, parent=par)
                for j in range(int(w / .32)): model('fern_02', X - w / 2 + .2 + j * .32, 6.5 + r.uniform(-.08, .08), lift + .44, r.uniform(0, 360), r.uniform(.75, 1.25), only=j % 3, parent=par)
    inst(crown, at(0, 0, fy(FLOORS + 1)))
    ry = fy(FLOORS + 1); slabgeo(9, 6.4, .28, .8, conc, ry + 3.0, 3.4, -1.6); box(6.6, 3, 4.4, M['glass'], 3.4, ry + 1.5, -1.6, r=0); box(1.6, 3, 2.4, M['walnut_v'], 3.4, ry + 1.5, -2.2); light('AREA', 3.4, -.8, ry + 2.9, 160, 2700, 5)
    for i in range(6): model('pachira_aquatica_01', -8.5 + i * 1.5, 4.6 + (i % 2) * .8, ry, i * 77, 1.5, only=[1, 2, 3][i % 3] % 4)
    # lobby
    slabgeo(SW + .6, SD + .4, .5, RC, conc, BASE - .98); lw, ld = 16, 9.6
    box(lw, BASE - 1, .03, M['glass'], 0, (BASE - 1) / 2, ld / 2, r=0); box(.03, BASE - 1, ld, M['glass'], lw / 2, (BASE - 1) / 2, 0, r=0); box(.03, BASE - 1, ld, M['glass'], -lw / 2, (BASE - 1) / 2, 0, r=0); box(lw, BASE - 1, .3, M['stone'], 0, (BASE - 1) / 2, -ld / 2); box(5, BASE - 1.2, .4, M['walnut_v'], 2, (BASE - 1) / 2, -2.6); box(3.4, 1.1, .8, M['marble'], 1.6, .55, -.6); box(lw, .03, ld, M['marble'], 0, .016, 0, r=0)
    for i in range(11): box(.07, BASE - 1, .16, M['bronze'], -lw / 2 + i * lw / 10, (BASE - 1) / 2, ld / 2)
    for i in range(6): disc(.26, BASE - .9, conc, -9 + i * 3.6, 0, 6.4, .02); light('SPOT', -9 + i * 3.6, 6.95, .15, 60, 2700, .05, (-9 + i * 3.6, 6.5, 5), 60)
    for x in (-5, 0, 5): light('AREA', x, .8, BASE - 1.3, 190, 2800, 3)
    setting.island(slabgeo, conc); setting.lake(); setting.mountains()
    return M, homes
def outline(cam, pts, w, h):
    """Screen outline (0..1, top-left origin) of a set of world points."""
    from bpy_extras.object_utils import world_to_camera_view as wc
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = w, h; bpy.context.view_layer.update(); p = sorted({(round(c.x, 5), round(1 - c.y, 5)) for c in (wc(s, cam, Vector(q)) for q in pts)})
    def half(ps):
        o = []
        for q in ps:
            while len(o) > 1 and (o[-1][0] - o[-2][0]) * (q[1] - o[-2][1]) - (o[-1][1] - o[-2][1]) * (q[0] - o[-2][0]) <= 0: o.pop()
            o.append(q)
        return o[:-1]
    return half(p) + half(p[::-1])
ROOMS = {'living': (-4, -1.9, 4.6, 5.5), 'kitchen': (4.6, -5.5, 9, 5.5), 'bedroom': (-9, -1, -4, 5.5), 'bath': (-9, -5.5, -5.6, -1), 'bed2': (-4, -5.5, -.4, -1.9), 'bed3': (1.4, -5.5, 4.6, -1.9), 'dressing': (-5.6, -5.5, -4, -1), 'foyer': (-.4, -5.5, 1.4, -1.9)}
SLIDE = 34
def cam_building(tall):
    a = rad(24)
    if tall: return camera((math.sin(a) * 72, math.cos(a) * 72, 3.6), (0, 0, 14.5), 35, portrait=True)
    return camera((math.sin(a) * 103 - 9, math.cos(a) * 103, 3.6), (-9, 0, 23.5), 35)
def cam_top(tall):
    y = fy(OPEN); z = SLIDE; el = rad(60)
    if REAL:
        el = rad(71)
        if tall:   # upright: the home lies across the upper part, above the info card
            D = 52; c = camera((1.1, z + D * math.cos(el), y + D * math.sin(el)), (1.1, z, y), 35, portrait=True, level=False); c.data.shift_y = -.18; return c
        D = 30.5; return camera((3.6, z + D * math.cos(el), y + D * math.sin(el)), (3.6, z, y), 38, level=False)
    if tall: D = 45; return camera((-D * math.cos(el) - 5, z, y + D * math.sin(el)), (-5, z, y), 35, portrait=True, level=False)
    D = 37.5; return camera((4.7 + D * .1, z + D * math.cos(el), y + D * math.sin(el)), (4.7, z + .4, y), 38, level=False)
def look(): setting.sky_light(sky)
EV = {'day': (.35, .1), 'night': (1.45, .75)}[setting.MODE]   # exposure outside, and for the view from above
def main(W, HH, N, args):
    import json
    what = args[0]; tall = HH > W; t = time.time(); _, homes = build(what == 'top'); look(); ev = EV[0]
    cam = cam_top(tall) if what == 'top' else cam_building(tall); j = os.path.join(WORK, 'map.json'); data = json.load(open(j)) if os.path.exists(j) else {}
    if what == 'top':
        homes[OPEN - 1].location = at(0, SLIDE, fy(OPEN)); ev = EV[1]
        for o in bpy.data.collections['HOME_FULL'].all_objects:
            if o.type == 'LIGHT': o.data.energy *= 1.25
        light('AREA', -6, SLIDE + 3, fy(OPEN) + 15, 2600, 3600, 12, (0, SLIDE, fy(OPEN)))
        out = {k: outline(cam, [at(x, z + SLIDE, fy(OPEN) + h) for x in (r[0], r[2]) for z in (r[1], r[3]) for h in (0,)], W, HH) for k, r in ROOMS.items()}
    else: out = {str(n): outline(cam, [at(SHIFT[n - 1] + sx * SW / 2, sz * SD / 2, fy(n) + h) for sx in (-1, 1) for sz in (-1, 1) for h in (-.45, 2.95)], W, HH) for n in range(1, FLOORS + 1)}
    data[f"{what}{'-tall' if tall else ''}"] = {'w': W, 'h': HH, 'shapes': out}; json.dump(data, open(j, 'w')); print(f'BUILT in {time.time() - t:.1f}s', flush=True)
    render(os.path.join(WORK, f"{what}{'-tall' if tall else ''}.png"), W, HH, N, ev, wb=6100 if what == 'top' else 6500, bounces=8)
