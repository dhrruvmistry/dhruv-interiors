"""Shared tools for homes built from pictures (floors 8, 9, 10). Positions are centimetres on the plan; the small-y side faces the lake.
There is no drawing for these homes: walls follow what the design pictures show (which side the windows, beds, doors and TVs are on)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vienta import *
import vienta, home, rooms
def plan(w, d, fit): vienta.K = .01; vienta.CX, vienta.CY = w / 2, d / 2; vienta.FIT = fit
def veined(name, base_, cloud, vein, scale=1.0, width=.012, rough=.12):
    """Stone: soft clouds between two close colours, with thin broken veins."""
    m, n, l, b = __import__('lib')._new(name); tc = n.new('ShaderNodeTexCoord'); c = n.new('ShaderNodeTexNoise'); c.inputs['Scale'].default_value = .8 * scale; c.inputs['Detail'].default_value = 6; c.inputs['Distortion'].default_value = 1.2; l.new(tc.outputs['Object'], c.inputs['Vector']); r0 = home._ramp(n, l, c.outputs[0], [(.35, base_), (.65, cloud)])
    w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 1.1 * scale; w.inputs['Detail'].default_value = 12; w.inputs['Distortion'].default_value = 1.9; l.new(tc.outputs['Object'], w.inputs['Vector']); s = n.new('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = .5; l.new(w.outputs[0], s.inputs[0]); a = n.new('ShaderNodeMath'); a.operation = 'ABSOLUTE'; l.new(s.outputs[0], a.inputs[0]); k = home._ramp(n, l, a.outputs[0], [(0, '#ffffff'), (width, '#606060'), (width * 3, '#000000')])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; l.new(k.outputs[0], x.inputs[0]); l.new(r0.outputs[0], x.inputs[6]); x.inputs[7].default_value = hexc(vein); l.new(x.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; return m
def cloth(n, c): return scan(n, 'rough_linen', .45, c, keep_color=False, sheen=.4)
def extra(M):
    M['onyx'] = veined('onyx', '#6b6653', '#8b8470', '#cfc3a4', 1.6, .02); M['greym'] = veined('greym', '#cfccc8', '#bdbab6', '#9b9895', .8, .008, .14); M['wild'] = veined('wild', '#d9d2c5', '#a3a999', '#55474a', 1.8, .03); M['redv'] = veined('redv', '#eadcd4', '#e2cfc6', '#96605a', 1.5, .012); M['goldv'] = veined('goldv', '#efece6', '#e6e1d8', '#b99258', 1.0, .01); M['nero'] = veined('nero', '#242120', '#2e2a28', '#8b8178', .8, .006, .1)
    M['oakl'] = scan('oakl', 'oak_veneer_01', 1.5, '#d8bd98', .5, rough=1, bright=.92, sat=.6, nor=.4); M['ashg'] = scan('ashg', 'oak_veneer_01', 1.5, '#a8998a', .6, rough=1, bright=.8, sat=.3, nor=.4); M['ivory'] = plain('ivory', '#d9cfc0', .5); M['sage'] = plain('sage', '#7d8a63', .5); M['terra'] = cloth('terra', '#b2694a'); M['rosec'] = cloth('rosec', '#94666a'); M['brownv'] = cloth('brownv', '#4a3a38'); M['burnt'] = plain('burnt', '#b4592f', .5); M['sagest'] = plain('sagest', '#959b8c', .4); M['smoke'] = glass('smoke', '#8f6f58', .12); M['redc'] = cloth('redc', '#a03a2b'); M['fridge'] = plain('fridge', '#2b322f', .3, .6); M['darkw'] = plain('darkwall', '#383330', .5); M['silver'] = plain('silver', '#b9b6b0', .2, 1); M['rugb'] = cloth('rugb', '#b3a08f'); M['water'] = plain('bathw', '#a9d5d3', .05, coat=1); M['weave'] = cloth('weave', '#b9ada0'); M['floorc'] = plain('floorc', '#dcd4c6', .16, coat=.25, var=.05); return M
def walls(M, ws, mat='vwall', t=14, faces=None):
    """(x1, y1, x2, y2, [gaps]) along the middle of a wall."""
    for x1, y1, x2, y2, *g in ws:
        ax = y1 == y2; a, b = (x1, x2) if ax else (y1, y2); cuts = [a - t / 2] + [v for p in (g[0] if g else []) for v in p] + [b + t / 2]
        for s, e in zip(cuts[::2], cuts[1::2]):
            if e - s < 1: continue
            r = (s, y1 - t / 2, e, y1 + t / 2) if ax else (x1 - t / 2, s, x1 + t / 2, e); blk(*r, TOP, M[mat], r=0); blk(*r, .012, M['cap'], TOP, r=0)
def windows(M, gs):
    for x1, y1, x2, y2 in gs:
        L = math.hypot(x2 - x1, y2 - y1) * .01; n = max(1, round(L / 1.15)); ax = y1 == y2; cx, cz = X((x1 + x2) / 2), Z((y1 + y2) / 2)
        for i in range(n + 1): o = -L / 2 + i * L / n; box(.05 if ax else .08, TOP, .08 if ax else .05, M['bronze'], cx + (o if ax else 0), TOP / 2, cz + (0 if ax else o), r=0)
        for y in (.03, TOP - .02): box(L if ax else .09, .05, .09 if ax else L, M['bronze'], cx, y, cz, r=0)
        box(L if ax else .01, TOP, .01 if ax else L, M['glass'], cx, TOP / 2, cz, r=0)
def base(M, out, floor):
    c = lambda a, b, k: (a + (k if a < vienta.CX else -k), b + (k if b < vienta.CY else -k)); poly(out, -.32, -.03, M['bronze'], 'base'); poly([c(a, b, 3) for a, b in out], -.03, 0, M[floor], 'floor')
def door(M, x, y, rot, w=.85, mat='ashg', h=2.1): g = group(X(x), Z(y), 0, rot); box(w, h, .045, M[mat], w / 2, h / 2, 0, r=.004, parent=g); tube([(w - .08, -.05, .95), (w - .08, -.05, 1.15)], .009, M['copper'], g, False)
def pic(mat, x1, y1, x2, y2, h0=.02, h1=TOP - .02, tile=None):
    """A picture on a wall; (x1, y1) is the left end as you look at it."""
    L = math.hypot(x2 - x1, y2 - y1) * .01; return quad(mat, [(X(x1), Z(y1), h0), (X(x2), Z(y2), h0), (X(x2), Z(y2), h1), (X(x1), Z(y1), h1)], *((L / tile, (h1 - h0) / tile) if tile else (1, 1)))
def framed(M, x, y, rot, w, h, mat, up=1.45): g = group(X(x), Z(y), 0, rot); box(w + .06, h + .06, .03, M['black'], 0, up, .02, parent=g); box(w, h, .034, mat, 0, up, .021, r=0, parent=g)
def roundm(M, x, y, rot, r=.4, up=1.5, lit=True):
    g = group(X(x), Z(y), up, rot)
    for r_, t, m in ((r + .03, .02, glow('mirrorglow', 2900, 6) if lit else M['copper']), (r, .035, M['mirror'])): lathe([(0, 0), (r_, 0), (r_, t), (0, t)], m, parent=g).rotation_euler = (rad(90), 0, 0)
def slats(M, x1, y1, x2, y2, mat, step=8, w=4, d=3, h=TOP - .04):
    ax = y1 == y2; n = int(abs(x2 - x1 if ax else y2 - y1) / step)
    for i in range(n): (blk(x1 + i * step, y1, x1 + i * step + w, y1 + d, h, M[mat], r=0) if ax else blk(x1, y1 + i * step, x1 + d, y1 + i * step + w, h, M[mat], r=0))
def settee(M, x, y, rot, w, f='cream', d=.92, cush=('taupe', 'greyl', 'rose')):
    g = group(X(x), Z(y), 0, rot); f = M[f]; box(w - .1, .07, d - .1, M['bronze'], 0, .04, 0, parent=g); box(w, .3, d, f, 0, .22, 0, r=.08, seg=6, parent=g); box(w, .5, .22, f, 0, .48, -d / 2 + .11, r=.1, seg=6, parent=g); [box(.2, .42, d, f, s * (w / 2 - .1), .4, 0, r=.09, seg=6, parent=g) for s in (-1, 1)]; n = max(2, round((w - .4) / .8)); s = (w - .42) / n
    for i in range(n): box(s - .015, .15, d - .26, f, -w / 2 + .21 + s * (i + .5), .42, .08, r=.06, seg=5, parent=g)
    for i, c in enumerate(cush): place(cushion(.44, .44, .13, M[c], 1.4, 44 + i), (-.36 + .72 * i / max(1, len(cush) - 1)) * w, -.12, .66, 64, (-1) ** i * 9, 4, g)
def armch(M, x, y, rot, mat='cream', s=1.0): tub(M, x, y, rot, mat, s)
def bench(M, x, y, rot, w, mat, d=.45, leg='oakl'): g = group(X(x), Z(y), 0, rot); box(w, .13, d, M[mat], 0, .4, 0, r=.055, seg=6, parent=g); [box(.05, .34, .05, M[leg], sx * (w / 2 - .12), .17, sz * (d / 2 - .07), parent=g) for sx in (-1, 1) for sz in (-1, 1)]
def slab(M, x, y, w, d, h, mat, base_=None): box(w, .05, d, M[mat], X(x), h - .025, Z(y), r=.02, seg=4); base_ and box(w * .7, h - .05, d * .6, M[base_], X(x), (h - .05) / 2, Z(y), r=.02)
def tableset(M, x, y, w, d, top, leg, chair, seats, skip=()):
    """A long table with chairs on both long sides; seats per side."""
    slab(M, x, y, w, d, .75, top); [box(.34, .7, d * .55, M[leg], X(x) + s * w * .3, .35, Z(y), r=.04) for s in (-1, 1)]; model('ceramic_vase_04', X(x), Z(y), .752, 0, .7); branches(M, X(x), Z(y), .95, 6, 12, .5)
    for s in (-1, 1):
        for i in range(seats):
            px = X(x) + (i - (seats - 1) / 2) * w / seats * .92; setting(M, px, Z(y) + s * (d / 2 - .2), 0 if s < 0 else 180)
            if s not in skip: dchair(M, px, Z(y) + s * (d / 2 + .22), 0 if s < 0 else 180, chair)
def vanity(M, x1, y1, x2, y2, side_, front, top, mirror='round', n=2, basins=1):
    """side_: the wall it stands against, n s e w."""
    wardrobe(M, x1, y1, x2, y2, front, {'n': 's', 's': 'n', 'e': 'w', 'w': 'e'}[side_], .5, n); blk(x1 - 1, y1 - 1, x2 + 1, y2 + 1, .05, M[top], .78, r=.01); blk(x1 + 2, y1 + 2, x2 - 2, y2 - 2, .3, M[front], .5, r=.004); cx, cy = (x1 + x2) / 2, (y1 + y2) / 2; ew = side_ in 'ns'; L = x2 - x1 if ew else y2 - y1
    rot = {'n': 0, 's': 180, 'e': -90, 'w': 90}[side_]; ex, ey = {'n': (cx, y1), 's': (cx, y2), 'e': (x2, cy), 'w': (x1, cy)}[side_]; dx, dz = {'n': (0, 1), 's': (0, -1), 'e': (-1, 0), 'w': (1, 0)}[side_]
    for i in range(basins):
        o = (i - (basins - 1) / 2) * L / basins; bx, by = (cx + o, cy) if ew else (cx, cy + o); basin(M, bx, by, .83, .19); spout(M, bx - dx * 17, by - dz * 17, .83, dx, dz)
    roundm(M, ex + dx, ey + dz, rot, min(.42, L * .0046)) if mirror == 'round' else framed(M, ex, ey, rot, min(.9, L * .008), 1.0, M['mirror'], 1.5)
def tubb(M, x1, y1, x2, y2): blk(x1, y1, x2, y2, .55, M['ceram'], r=.05, seg=5); blk(x1 + 9, y1 + 9, x2 - 9, y2 - 9, .012, M['water'], .545, r=.004)
def tv(M, x, y, rot, w=1.5, ledge='ivory', lw=1.9): tvset(M, x, y, rot, w); g = group(X(x), Z(y), 0, rot); box(lw, .2, .36, M[ledge], 0, .28, .19, r=.012, parent=g); [model('ceramic_vase_03', lw * .38, .18, .39, 0, .7, g)]
def full(name, mats_fn, shell_fn, parts, src):
    """The furnished home as one collection, kept on disk so cloth settles only once."""
    cache = os.path.join(WORK, name + '.blend'); newest = max(os.path.getmtime(os.path.join(HERE, f)) for f in ('kit.py', src))
    if os.path.exists(cache) and os.path.getmtime(cache) > newest:
        with bpy.data.libraries.load(cache, link=False) as (a, b): b.collections = [name]
        return bpy.data.collections[name]
    root = bpy.context.scene.collection; keep = list(root.objects); M = extra(mats(home.mats())); mats_fn(M); shell_fn(M); [f(M) for f in parts]; c = bpy.data.collections.new(name)
    for o in list(root.objects):
        if o not in keep: root.objects.unlink(o); c.objects.link(o)
    bpy.data.libraries.write(cache, {c}, fake_user=True); return c
def preview(get, out, w, d):
    a = sys.argv[sys.argv.index('--') + 1:]; W, HH, N = map(int, a[:3]); t = time.time(); reset(); c = get(); bpy.context.scene.collection.children.link(c); print(f'BUILT {time.time() - t:.1f}s objects {len(c.all_objects)}', flush=True)
    sky(sorted(f for f in os.listdir(os.path.join(ASSETS, 'hdris')) if 'kloppenheim_06' in f or True)[0].split('_4k')[0].split('.')[0], .7); e = rad(68); dist = float(a[3]) if len(a) > 3 else w * .0145 * 1.1; cam = camera((0, -dist * math.cos(e), dist * math.sin(e)), (0, 0, 0), 38, level=False)   # from the lake, as on the site
    render(os.path.join(WORK, out), W, HH, N, -.2, bounces=6, noise=.08)
