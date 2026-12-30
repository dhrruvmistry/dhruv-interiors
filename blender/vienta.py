"""Floor 7, Kalpataru Vienta: the real home, built from its drawing. px, py are positions on the 1675 x 805 plan
of the home; K turns them into metres. Furniture sits where the drawing puts it, in the colours of the design pictures."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rooms import *
import rooms, home
K = .015811; CX, CY = 835, 404; TOP = 2.35; FIT = .75      # FIT: how much the home is scaled to pass through the tower
X = lambda px: (px - CX) * K
Z = lambda py: (py - CY) * K
ROOMS = {
    'living': [(630, 178), (998, 178), (998, 375), (870, 375), (870, 494), (630, 494)], 'dining': [(872, 377), (1125, 377), (1125, 556), (872, 556)], 'entrance': [(756, 566), (905, 566), (905, 682), (756, 682)],
    'kitchen': [(546, 510), (742, 510), (742, 742), (518, 742), (518, 608), (546, 608)], 'seva': [(433, 118), (618, 118), (618, 348), (433, 348)], 'parents-bath': [(323, 118), (418, 118), (418, 354), (323, 354)],
    'parents': [(115, 100), (313, 100), (313, 425), (256, 425), (256, 556), (58, 556), (58, 362), (115, 362)], 'common-bath': [(399, 437), (522, 437), (522, 548), (399, 548)], 'daughter': [(1007, 118), (1248, 118), (1248, 348), (1007, 348)],
    'daughter-bath': [(1258, 120), (1348, 120), (1348, 314), (1258, 314)], 'main': [(1358, 100), (1556, 100), (1556, 362), (1610, 362), (1610, 556), (1380, 556), (1380, 434), (1250, 434), (1250, 362), (1358, 362)],
    'main-bath': [(1149, 437), (1370, 437), (1370, 598), (1149, 598)], 'guest': [(909, 568), (1144, 568), (1144, 742), (942, 742), (942, 690), (909, 690)], 'balcony': [(652, 70), (1018, 70), (1018, 172), (652, 172)],
}
# where each dive ends: camera, what it looks at and its height, the same view as the room's first picture
EYE = {'living': ((646, 322), (1000, 312), 1.5), 'dining': ((950, 384), (965, 560), 1.5), 'entrance': ((830, 545), (830, 690), 1.5), 'kitchen': ((686, 584), (512, 640), 1.5), 'seva': ((528, 128), (532, 340), 1.5), 'main': ((1540, 112), (1440, 420), 1.4), 'main-bath': ((1156, 518), (1370, 518), 1.5),
    'daughter': ((1204, 196), (1040, 330), 1.4), 'daughter-bath': ((1264, 236), (1350, 240), 1.5), 'parents': ((122, 232), (313, 216), 1.45), 'parents-bath': ((328, 284), (420, 286), 1.5), 'guest': ((1000, 574), (1036, 740), 1.45), 'common-bath': ((517, 452), (410, 506), 1.5)}
OUT = [(62, 36), (436, 36), (436, 60), (1234, 60), (1234, 36), (1608, 36), (1608, 340), (1662, 340), (1662, 578), (1410, 578), (1410, 616), (1254, 616), (1254, 766), (908, 766), (908, 700), (762, 700), (762, 766), (416, 766), (416, 616), (260, 616), (260, 578), (8, 578), (8, 340), (62, 340)]
WALLS = [(100, 140, 113, 257), (100, 294, 113, 347), (45, 347, 113, 360), (45, 360, 55, 391), (45, 528, 55, 571), (55, 559, 290, 571), (267, 571, 290, 609), (290, 599, 320, 609), (363, 599, 427, 609), (258, 426, 265, 559), (265, 426, 330, 433), (388, 426, 398, 599), (398, 426, 471, 436), (524, 426, 543, 609), (398, 551, 417, 560), (463, 551, 524, 560), (505, 609, 515, 618),
    (543, 499, 752, 507), (744, 507, 752, 550), (744, 614, 750, 683), (729, 683, 752, 758), (515, 745, 729, 758), (505, 728, 515, 758), (313, 38, 323, 51), (315, 51, 350, 127), (315, 127, 321, 305), (315, 353, 430, 360), (421, 60, 430, 353), (406, 108, 421, 118), (430, 108, 449, 118), (601, 108, 621, 118), (621, 67, 650, 174), (650, 126, 670, 136), (621, 174, 627, 360), (488, 350, 621, 360),
    (1021, 67, 1050, 174), (1000, 126, 1021, 136), (1000, 164, 1006, 350), (1000, 350, 1182, 360), (1240, 355, 1350, 360), (1350, 127, 1356, 360), (1320, 51, 1356, 127), (1240, 38, 1250, 118), (1220, 108, 1240, 118), (1250, 118, 1258, 258), (1050, 108, 1069, 118), (1250, 108, 1264, 118), (1308, 108, 1320, 118),
    (1557, 140, 1570, 257), (1557, 294, 1570, 347), (1557, 347, 1625, 360), (1615, 360, 1625, 391), (1615, 528, 1625, 571), (1380, 559, 1615, 571), (1380, 571, 1401, 609), (1351, 599, 1380, 609), (1244, 599, 1307, 609), (1127, 426, 1146, 609), (1146, 599, 1165, 618), (907, 559, 1127, 566), (1224, 426, 1377, 436), (1370, 436, 1377, 471), (1370, 520, 1377, 599), (1146, 551, 1228, 560), (1146, 478, 1224, 483),
    (907, 622, 912, 683), (893, 683, 940, 692), (918, 692, 940, 758), (940, 745, 1165, 758), (1155, 728, 1165, 745), (752, 683, 777, 692)]
GLASS = [(104, 97, 313, 97), (104, 97, 104, 140), (107, 257, 107, 294), (50, 391, 50, 528), (361, 113, 406, 113), (449, 113, 601, 113), (319, 604, 363, 604), (417, 555, 463, 555), (510, 618, 510, 728), (670, 161, 1000, 161), (1069, 113, 1220, 113), (1264, 113, 1308, 113), (1356, 97, 1567, 97), (1567, 97, 1567, 140), (1563, 257, 1563, 294), (1620, 391, 1620, 528), (1307, 604, 1351, 604), (1160, 618, 1160, 728)]

def world(px, py, h=0): return (-X(px) * FIT, -Z(py) * FIT, h * FIT)   # a place in the home once it is scaled and turned to face the lake
def mats(M):
    M['white'] = plain('vwhite', '#d9d5cd', .16, coat=.25, var=.04); M['cap'] = plain('vcap', '#9d8f7e', .8); M['vwall'] = plain('vwall', '#e6ddd0', .9, bump=.1, bscale=14, var=.04); M['bold'] = bold(); M['gran'] = plain('gran', '#d9d0c4', .22, coat=.4)
    lin = lambda n, c, s=.45: scan(n, 'rough_linen', s, c, keep_color=False, sheen=.4)
    M['blush'] = lin('blush', '#a98579'); M['blush2'] = lin('blush2', '#b48878'); M['pink'] = plain('pink', '#d3a89c', .75); M['grey'] = lin('grey', '#8c8a88'); M['greyl'] = lin('greyl', '#c9c5be'); M['taupe'] = lin('taupe', '#9b8c7c'); M['char'] = lin('char', '#45464a'); M['rose'] = lin('rose', '#93716c'); M['cream'] = lin('cream', '#e5dccd'); M['sandl'] = lin('sandl', '#cdbca4')
    M['leather'] = plain('leather', '#a4622f', .42, coat=.2, bump=.15, bscale=30); M['ash'] = scan('ash', 'oak_veneer_01', 1.5, '#cbb9a2', .6, rough=1, bright=.86, sat=.45, nor=.4); M['dark'] = scan('darkw', 'walnut_veneer', 1.6, '#a59483', .55, rough=1, bright=.8, sat=.5, nor=.4); M['copper'] = plain('copper', '#9a6b4c', .26, 1); M['beige'] = plain('beigef', '#dccdbb', .35, coat=.2); M['steel'] = plain('steel', '#a3a09b', .5, .5); M['tv'] = plain('tvs', '#08090a', .08, coat=1)
    M['navy'] = plain('navy', '#26475f', .18, coat=.8); M['peach'] = plain('peach', '#d2a487', .75); M['ribs'] = plain('ribs', '#1c1c1e', .5); M['terr'] = plain('terr', '#e7ddd0', .3, coat=.3); M['ceram'] = plain('ceram', '#f3f1ec', .1, coat=1); M['mirror'] = plain('mirror', '#e8ecec', .02, 1, var=.01); M['wine'] = plain('winet', '#6d2f34', .4); M['tileg'] = plain('tileg', '#cfcac1', .3); M['fl'] = glass('flute', '#e6ebe8', .25); return M
def bold():
    m, n, l, b = __import__('lib')._new('boldmarble'); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.5, .6, .8); l.new(tc.outputs['Object'], mp.inputs[0]); w = n.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = .38; w.inputs['Distortion'].default_value = 14; w.inputs['Detail'].default_value = 5; w.inputs['Detail Scale'].default_value = 1.3; l.new(mp.outputs[0], w.inputs['Vector'])
    r = home._ramp(n, l, w.outputs[0], [(0, '#6f6256'), (.03, '#a89a8a'), (.1, '#ddd4c6'), (.6, '#ece6db'), (.96, '#ddd3c5'), (1, '#a3968a')]); l.new(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .14; return m
def picture(name, tile=None, rough=.4):
    """A picture from assets/vienta on a flat piece; tile = metres per repeat."""
    key = 'pic_' + name; L = __import__('lib')
    if key in L._m: return L._m[key]
    m, n, l, b = L._new(key); i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.join(ASSETS, 'vienta', name + '.png'), check_existing=True); i.image.pack(); uv = n.new('ShaderNodeUVMap'); l.new(uv.outputs[0], i.inputs[0]); l.new(i.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; L._m[key] = m; return m
def quad(mat, pts, u=1, v=1):
    """Corners in order: bottom-left, bottom-right, top-right, top-left, as (x, z, y)."""
    o = mesh('quad', [at(*p) for p in pts], [(0, 1, 2, 3)], mat, False); lay = o.data.uv_layers.new(name='UVMap')
    for i, c in enumerate([(0, 0), (u, 0), (u, v), (0, v)]): lay.data[i].uv = c
    return o
def flat(mat, x1, y1, x2, y2, h=.004, tile=None): a, b, c, d = X(x1), Z(y1), X(x2), Z(y2); return quad(mat, [(a, d, h), (c, d, h), (c, b, h), (a, b, h)], *((c - a) / tile, (d - b) / tile) if tile else (1, 1))
def blk(x1, y1, x2, y2, h, mat, y=0, r=.004, **k): return box(abs(x2 - x1) * K, h, abs(y2 - y1) * K, mat, X((x1 + x2) / 2), y + h / 2, Z((y1 + y2) / 2), r=r, **k)
def poly(pts, y0, y1, mat, name='poly'):
    P = [at(X(a), Z(b)) for a, b in pts]; n = len(P); ar = sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n)); P = P if ar > 0 else P[::-1]
    return mesh(name, [(p.x, p.y, h) for h in (y0, y1) for p in P], [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat, False)
def lamp(px, py, w, y=2.2, s=.5, k=2900): light('AREA', X(px), Z(py), y, w, k, s)
def strip(x1, y1, x2, y2, y, t=.02): blk(x1, y1, x2, y2, t, glow('strip', 2700, 45), y, r=0) if x1 != x2 and y1 != y2 else box(max(t, abs(x2 - x1) * K), t, max(t, abs(y2 - y1) * K), glow('strip', 2700, 45), X((x1 + x2) / 2), y, Z((y1 + y2) / 2), r=0)
def shell(M):
    poly(OUT, -.32, -.03, M['bronze'], 'base'); poly([(a + (4 if a < CX else -4), b) for a, b in OUT], -.03, 0, M['white'], 'floor')
    for w in WALLS: blk(*w, TOP, M['vwall'], r=0); blk(*w, .012, M['cap'], TOP, r=0)
    for x1, y1, x2, y2 in GLASS:
        n = max(1, round(math.hypot(x2 - x1, y2 - y1) * K / 1.15)); ax = y1 == y2; L = math.hypot(x2 - x1, y2 - y1) * K; cx, cz = X((x1 + x2) / 2), Z((y1 + y2) / 2)
        for i in range(n + 1): o = -L / 2 + i * L / n; box(.05 if ax else .08, TOP, .08 if ax else .05, M['bronze'], cx + (o if ax else 0), TOP / 2, cz + (0 if ax else o), r=0)
        for y in (.03, TOP - .02): box(L if ax else .09, .05, .09 if ax else L, M['bronze'], cx, y, cz, r=0)
        box(L if ax else .01, TOP, .01 if ax else L, M['glass'], cx, TOP / 2, cz, r=0)
    # balcony railing, wood deck, and the ledges
    flat(M['ash'], 650, 64, 1021, 158, .003); box((1021 - 650) * K, 1.05, .012, M['glass'], X(835), .55, Z(68), r=0); box((1021 - 650) * K, .04, .05, M['bronze'], X(835), 1.08, Z(68)); blk(830, 67, 840, 86, TOP, M['vwall'], r=0)
    for a in ((66, 40, 313, 92), (1358, 40, 1604, 92), (434, 64, 620, 106), (1052, 64, 1236, 106), (12, 362, 44, 574), (1627, 362, 1658, 574), (420, 612, 502, 762), (1168, 612, 1250, 762)): blk(*a, .02, M['tileg'], .001, r=0)
    # floors that are not plain white
    flat(picture('triangles', rough=.3), 752, 548, 907, 683, .004, 1.3)
    for k in ('parents-bath', 'main-bath', 'common-bath', 'daughter-bath'): p = ROOMS[k]; flat(M['tileg'] if k == 'common-bath' else M['marble'], *p[0], *p[2], .003)
    flat(picture('mosaic', rough=.25), 1228, 440, 1370, 598, .006, .8)
    # doors, standing open
    for x, z, a, w in ((316, 426, 180, .88), (322, 352, 0, .7), (433, 352, 90, .86), (386, 431, 90, .85), (522, 432, 90, .8), (1183, 356, 180, .001), (1240, 352, 90, .86), (1246, 362, -90, .86), (1373, 472, 180, .75), (911, 569, 0, .84)):
        if w > .1: g = group(X(x), Z(z), 0, a); box(w, 2.1, .045, M['ash'], w / 2, 1.05, 0, r=.004, parent=g); tube([(w - .08, -.05, .95), (w - .08, -.05, 1.15)], .009, M['copper'], g, False)
    g = group(X(835), Z(687)); [box(.88, 2.2, .06, M['ash'], s * .45, 1.1, 0, parent=g) for s in (-1, 1)]; [box(.04, 1.5, .04, M['copper'], s * .06, 1.1, -.05, parent=g) for s in (-1, 1)]

def channels(w, h, d, mat, x, y, z, parent, n=None, r=None, axis='x'):
    """Channelled upholstery: a row of soft vertical rolls."""
    n = n or max(2, round(w / .17)); s = w / n
    return [box(s * 1.01, h, d, mat, x - w / 2 + s * (i + .5), y + h / 2, z, r=r or min(s * .42, h * .3), seg=5, parent=parent) for i in range(n)]
def csofa(M, px, py, rot, w, d=.95):
    g = group(X(px), Z(py), 0, rot); f = M['blush']; box(w - .1, .06, d - .1, M['black'], 0, .03, 0, parent=g); channels(w, .36, d, f, 0, .05, 0, g); channels(w, .66, .24, f, 0, .06, -d / 2 + .12, g); [channels(.2, .56, d - .1, f, s * (w / 2 - .1), .06, .04, g, 1) for s in (-1, 1)]
    for i, (u, m, s, t) in enumerate(((-.36, 'char', .5, 10), (-.2, 'greyl', .44, -12), (.33, 'char', .5, -8), (.18, 'cream', .42, 12))): place(cushion(s, s, .13, M[m], 1.4, int(s * 100)), u * w, -.1, .62, 62, t, i * 4 - 6, g)
    return g
def tub(M, px, py, rot, mat, s=1.0):
    """A round tub chair."""
    g = group(X(px), Z(py), 0, rot); f = M[mat]; lathe([(0, .1), (.3, .1), (.34, .14), (.34, .4), (.3, .44), (0, .45)], f, parent=g, soft=1)
    n = 28; v = []
    for t in (0, 1):
        for i in range(n + 1): a = math.pi * (-.12 + 1.24 * i / n); R = (.43 - .1 * t) * s; h = .5 + .27 * math.sin(math.pi * i / n) ** .6; v += [(R * math.cos(a), R * math.sin(a), .12), (R * math.cos(a), R * math.sin(a), h)]
    c = 2 * (n + 1); fs = []
    for i in range(n): j = 2 * i; fs += [(j, j + 2, j + 3, j + 1), (c + j, c + j + 1, c + j + 3, c + j + 2), (j + 1, j + 3, c + j + 3, c + j + 1)]
    fs += [(0, 1, c + 1, c), (2 * n, c + 2 * n, c + 2 * n + 1, 2 * n + 1)]; o = mesh('tub', v, fs, f, True, g); m = o.modifiers.new('b', 'BEVEL'); m.width = .03; m.segments = 4; m.limit_method = 'ANGLE'; disc(.24, .1, M['black'], parent=g); return g
def vbed(M, px, py, rot, w, l=2.0, frame='taupe', cover='cream', throw='sandl', head=.95, chan=False, pillows=('cream', 'taupe')):
    x, z = X(px), Z(py); g = group(x, z, 0, rot); f = M[frame]
    if chan: [channels(w + .24, .4, l + .2, f, 0, .02, .02, g, 4, .14)]; channels(w + .1, head, .2, f, 0, .1, -l / 2 - .02, g, 6)
    else: box(w + .16, .3, l + .1, f, 0, .17, 0, r=.05, seg=6, parent=g); box(w + .24, head, .12, f, 0, head / 2 + .02, -l / 2 - .06, r=.05, seg=6, parent=g)
    mt = box(w, .26, l - .02, M['cream'], 0, .45, 0, r=.07, seg=6, parent=g); bpy.context.view_layer.update()
    for s in (-1, 1): place(cushion(w * .46, .5, .17, M[pillows[0]], 1.0, 30), s * w * .25, -l / 2 + .2, .76, 58, s * 2, 0, g); place(cushion(w * .4, .42, .14, M[pillows[1]], 1.05, 31), s * w * .22, -l / 2 + .4, .74, 50, -s * 3, s * 3, g)
    c, s_ = math.cos(rad(rot)), math.sin(rad(rot)); W = lambda lx, lz: (x + lx * c + lz * s_, z - lx * s_ + lz * c)
    d1 = drape(w + .3, l * .7, [mt], M[cover], *W(0, .2), .74, rot, 40, 60, 7, .02); drape(w + .42, .72, [mt, d1], M[throw], *W(0, .52), .84, rot, 40, 60, 9, .01); return g
def side(M, px, py, rot, mat='ash', w=.5, lampy=True):
    g = group(X(px), Z(py), 0, rot); box(w, .4, .42, M[mat], 0, .27, 0, r=.02, parent=g); box(w - .04, .006, .01, M['copper'], 0, .28, .212, r=0, parent=g); books(M, -.08, .02, .47, 2, 10, g, int(px) % 7)
    if lampy: lathe([(0, 0), (.07, 0), (.07, .015), (.012, .03), (.012, .2), (0, .2)], M['copper'], .1, .47, -.05, parent=g); lathe([(.05, .2), (.11, .2), (.075, .36), (.05, .36)], glow('shade', 2700, 5), .1, .47, -.05, parent=g); light('POINT', .1, -.05, .75, 5, 2700, .08, parent=g)
def wardrobe(M, x1, y1, x2, y2, mat, face, h=2.25, n=None, trim='copper'):
    """face: which way the doors look, n s e w."""
    blk(x1, y1, x2, y2, h, M[mat], r=.006); ew = face in 'ns'; L = (x2 - x1 if ew else y2 - y1); n = n or max(2, round(L * K / .55))
    for i in range(1, n): q = i * L / n; (blk(x1 + q - .5, y2 - .2 if face == 's' else y1 - .6, x1 + q + .5, y2 + .6 if face == 's' else y1 + .2, h - .1, M[trim], .05, r=0) if ew else blk(x2 - .2 if face == 'e' else x1 - .6, y1 + q - .5, x2 + .6 if face == 'e' else x1 + .2, y1 + q + .5, h - .1, M[trim], .05, r=0))
def wc(M, px, py, rot): g = group(X(px), Z(py), 0, rot); box(.4, 1.05, .14, M['marble'], 0, .53, -.33, parent=g); box(.36, .32, .52, M['ceram'], 0, .28, 0, r=.1, seg=6, parent=g); box(.37, .035, .5, M['ceram'], 0, .455, 0, r=.016, parent=g); box(.2, .012, .12, M['copper'], 0, 1.062, -.33, parent=g)
def basin(M, px, py, y, r=.19): lathe([(0, .02), (r * .7, .02), (r * .93, .1), (r * .95, .13), (r, .13), (r * .97, .06), (r * .75, 0), (0, 0)], M['ceram'], X(px), y, Z(py))
def spout(M, px, py, y, dx, dz): x, z = X(px), Z(py); tube([tuple(at(x, z, y)), tuple(at(x, z, y + .26)), tuple(at(x + dx * .06, z + dz * .06, y + .3)), tuple(at(x + dx * .17, z + dz * .17, y + .27))], .011, M['copper'])
def screen(M, x1, y1, x2, y2, h=2.05, fl=False):
    L = math.hypot(x2 - x1, y2 - y1) * K; g = group(X((x1 + x2) / 2), Z((y1 + y2) / 2), 0, -math.degrees(math.atan2(y2 - y1, x2 - x1))); box(L, h, .012, M['fl'] if fl else M['glass'], 0, h / 2, 0, r=0, parent=g); [box(L, .03, .03, M['copper'], 0, y, 0, r=0, parent=g) for y in (.015, h)]; [box(.025, h, .03, M['copper'], s * L / 2, h / 2, 0, r=0, parent=g) for s in (-1, 1)]
def shower(M, px, py): disc(.13, .012, M['copper'], X(px), 2.1, Z(py)); disc(.05, .006, M['steel'], X(px), .005, Z(py))
def rug(M, x1, y1, x2, y2, mat, border='taupe'): blk(x1, y1, x2, y2, .014, M[border], r=.004); blk(x1 + 5, y1 + 5, x2 - 5, y2 - 5, .012, M[mat], .006, r=.004)
def sheers(M, x1, y1, x2, y2, seed=1, mat='sheer', gather=.32, h=TOP - .04):
    ax = y1 == y2; L = abs(x2 - x1 if ax else y2 - y1) * K; w = L * gather
    for s in (-1, 1): o = s * (L - w) / 2; curtain(w, h, M[mat], X((x1 + x2) / 2) + (o if ax else 0), Z((y1 + y2) / 2) + (0 if ax else o), folds=max(4, int(w * 8)), seed=seed + s, turn=0 if ax else 90)
def tvset(M, x, y, rot, w=1.45): g = group(X(x), Z(y), 0, rot); box(w, w * .57, .05, M['tv'], 0, 1.25, .03, r=.006, parent=g)

def living(M):
    rug(M, 672, 224, 850, 392, 'greyl'); csofa(M, 756, 206, 0, 2.15); csofa(M, 658, 308, 90, 2.3)
    for px, py, r, h, m in ((744, 312, .55, .3, 'gran'), (775, 286, .25, .42, 'white')): disc(r, .035, M[m], X(px), h, Z(py), .01); disc(r * .5, h, M['bronze'], X(px), 0, Z(py))
    books(M, X(740), Z(318), .335, 3, 14, seed=3); model('ceramic_vase_03', X(775), Z(286), .455, 0, .8)
    for py in (199, 411): disc(.29, .03, M['white'], X(664), .5, Z(py)); disc(.05, .5, M['copper'], X(664), 0, Z(py)); disc(.18, .02, M['copper'], X(664), 0, Z(py))
    model('potted_plant_04', X(664), Z(411), .53, 0, 1.0); lathe([(0, 0), (.09, 0), (.09, .02), (.015, .05), (.015, .3), (0, .3)], M['copper'], X(664), .53, Z(199)); lathe([(.07, .3), (.17, .3), (.12, .52), (.07, .52)], glow('shade', 2700, 5), X(664), .53, Z(199)); light('POINT', X(664), Z(199), 1.0, 9, 2700, .1)
    g = group(X(847), Z(309), 0, 90); channels(1.35, .4, .6, M['blush2'], 0, .04, 0, g, 9)
    # hanging seat
    g = group(X(763), Z(414), 0, 180); f = M['greyl']; box(1.55, .16, .72, f, 0, .42, 0, r=.075, seg=8, parent=g); tb = tube([(.8 * math.cos(a), .06 + .36 * math.sin(a), .62) for a in [math.pi * i / 12 for i in range(13)]], .13, f, g); [tube([(sx * .74, sy, .5), (sx * .74, sy, TOP - .05)], .007, M['black'], g, False) for sx in (-1, 1) for sy in (-.22, .2)]; tube([(-.8, .2, TOP - .05), (.8, .2, TOP - .05)], .015, M['copper'], g, False)
    # stone TV wall with a low ledge
    blk(988, 176, 1000, 352, TOP - .04, M['bold'], r=.002); blk(966, 176, 988, 372, .2, M['gran'], .16, r=.01); strip(980, 180, 980, 366, .13); tvset(M, 988, 306, -90, 1.6); model('ceramic_vase_02', X(977), Z(196), .36, 0, .95); branches(M, X(977), Z(196), .6, 6, 4, .7); model('ceramic_vase_04', X(977), Z(214), .36, 20, .8)
    # lattice screen to the passage
    for i in range(8): blk(620, 361 + i * 9.7, 626, 363 + i * 9.7, TOP - .15, M['cream'], r=0)
    for j in range(8): blk(621, 361, 625, 431, .035, M['cream'], .2 + j * .27, r=0)
    sheers(M, 676, 168, 996, 168, 3); sheers(M, 672, 172, 1000, 172, 9, 'sandl', .1); lamp(760, 300, 60, 2.3, 1.6); lamp(930, 270, 26, 2.3, 1.0)
    # tall joinery beside the dining side
    blk(543, 426, 612, 499, TOP, M['cream'], r=0); blk(543, 426, 612, 499, .012, M['cap'], TOP, r=0); g = group(X(612.5), Z(462), 0, 90); box(.62, .92, .03, M['ash'], 0, 1.45, .02, parent=g); box(.56, .86, .034, M['paper'], 0, 1.45, .021, r=0, parent=g)
    model('potted_plant_01', X(640), Z(478), 0, 0, 1.05)
def dining(M):
    x, z = X(987), Z(479); disc(.72, .035, M['white'], x, .725, z, .012); lathe([(0, 0), (.34, 0), (.3, .1), (.2, .72), (0, .72)], M['gran'], x, 0, z); disc(.33, .025, M['ash'], x, .762, z)
    for i in range(6): a = i * math.pi / 3; dchair(M, x + 1.02 * math.cos(a), z + 1.02 * math.sin(a), -90 - math.degrees(a), 'blush2'); setting(M, x + .52 * math.cos(a), z + .52 * math.sin(a), -90 - math.degrees(a))
    model('ceramic_vase_04', x, z, .787, 0, .7); branches(M, x, z, .98, 6, 12, .45); ring(.62, .03, M['copper'], x, 2.2, z); ring(.62, .012, glow('ringglow', 2800, 30), x, 2.165, z); lamp(987, 479, 34, 2.1, .8)
    for i in range(4): a = i * 1.57; lathe([(0, 0), (.05, .02), (.03, .16), (0, .17)], M['copper'], x + .16 * math.cos(a), 1.6 + .08 * (i % 2), z + .16 * math.sin(a)); lathe([(0, -.02), (.028, 0), (0, .03)], glow('bulb', 2700, 60), x + .16 * math.cos(a), 1.59 + .08 * (i % 2), z + .16 * math.sin(a))
    # mirror wall with copper lines, copper doors, toile panels
    blk(1112, 428, 1126, 558, TOP - .03, M['mirror'], r=0); blk(1112, 428, 1127, 558, .012, M['cap'], TOP - .03, r=0)
    for i in range(7): blk(1109, 430 + i * 20, 1113, 433 + i * 20, TOP - .02, M['copper'], r=0)
    blk(1060, 552, 1112, 559, TOP - .1, M['copper'], r=0); [blk(1060 + i * 6.5, 550.6, 1061.2 + i * 6.5, 552, TOP - .1, M['bronze'], r=0) for i in range(9)]
    blk(909, 555, 1058, 559, TOP - .02, M['ash'], r=0); w = 34 * K
    for i in range(3): cx = X(934 + i * 48); quad(picture('toile', rough=.6), [(cx + w, Z(554.6), .4), (cx - w, Z(554.6), .4), (cx - w, Z(554.6), 2.1), (cx + w, Z(554.6), 2.1)]); [box(.03, 1.74, .035, M['copper'], cx + s * w, 1.25, Z(554.4), parent=None) for s in (-1, 1)]; [box(2 * w, .03, .035, M['copper'], cx, y, Z(554.4)) for y in (.4, 2.1)]
    # handwash in the passage
    blk(1147, 452, 1224, 478, .1, M['marble'], .74, r=.01); basin(M, 1180, 464, .84, .2); spout(M, 1180, 475, .84, 0, -1); blk(1150, 475, 1222, 478, 1.0, M['mirror'], 1.05, r=0); lamp(1185, 455, 8, 2.2, .3)
def entrance(M):
    wardrobe(M, 884, 622, 907, 683, 'beige', 'w', n=2, trim='bronze'); wardrobe(M, 750, 618, 756, 681, 'fl', 'e', n=2, trim='bronze'); lamp(830, 625, 26, 2.3, .9)
    box(.7, .5, .36, M['ash'], X(768), .25, Z(535)); model('ceramic_vase_02', X(768), Z(535), .5, 0, .9); lamp(560, 395, 14, 2.3, .4); lamp(450, 395, 14, 2.3, .4); lamp(1090, 392, 16, 2.3, .4); lamp(1200, 392, 12, 2.3, .4)
def counter(M, x1, y1, x2, y2, front, top, n=4, face='s', h=.88):
    wardrobe(M, x1, y1, x2, y2, front, face, h, n, 'bronze'); blk(x1 - 1, y1 - 1, x2 + 1, y2 + 1, .04, M[top], h, r=.004)
def kitchen(M):
    counter(M, 546, 508, 706, 546, 'beige', 'gran', 5, 's'); blk(706, 508, 743, 546, 2.2, M['beige'], r=.005); blk(710, 545.5, 739, 547, 1.1, M['tv'], .7, r=.002); counter(M, 520, 708, 728, 744, 'beige', 'gran', 6, 'n'); blk(546, 508, 706, 526, .62, M['ash'], 1.5, r=.004); strip(550, 522, 702, 522, 1.49)
    blk(618, 516, 668, 538, .012, M['black'], .922); [disc(.075, .02, M['bronze'], X(a), .932, Z(b)) for a in (630, 656) for b in (521, 533)]
    blk(564, 716, 616, 737, .008, M['bronze'], .921); spout(M, 591, 740, .92, 0, -1); blk(697, 619, 742, 676, 2.1, M['steel'], r=.02); blk(695.5, 640, 697.5, 643, 1.2, M['bronze'], .5, r=0); blk(548, 610, 577, 634, 2.2, M['bronze'], r=.004); [blk(546, 612, 579, 613.5, 2.1, M['bronze'], .03, r=0), blk(547, 631, 578, 632.5, 2.1, M['bronze'], .03, r=0)]; blk(519, 610, 547, 634, .9, M['beige'], r=.004)
    model('wooden_bowl_01', X(680), Z(528), .92, 0, .8); [bottle(M, X(560 + i * 7), .92, Z(518), None, .26 - .03 * i) for i in range(3)]; model('jug_01', X(640), Z(726), .92, 30, .7); lamp(630, 620, 52, 2.3, 1.4)
def seva(M):
    flat(picture('inlay', rough=.2), 503, 135, 573, 290, .006); flat(picture('trellis', rough=.2), 468, 135, 500, 290, .005, 1.1)
    counter(M, 433, 130, 467, 235, 'cream', 'gran', 4, 'e'); basin(M, 450, 182, .9, .17); spout(M, 438, 182, .92, 1, 0); counter(M, 582, 118, 620, 310, 'cream', 'gran', 6, 'w'); blk(588, 136, 612, 160, .012, M['black'], .922); blk(604, 170, 620, 308, .7, M['cream'], 1.5, r=.004); strip(608, 172, 608, 306, 1.48); blk(582, 312, 620, 349, 1.9, M['steel'], r=.02)
    # carved temple
    g = group(X(535), Z(331)); w = M['ceramic']; box(1.45, .75, .6, M['cream'], 0, .375, 0, r=.01, parent=g); box(1.3, .1, .52, w, 0, .8, -.02, parent=g); [lathe([(0, 0), (.05, 0), (.035, .05), (.035, .9), (.05, .95), (0, .95)], w, sx * .56, .85, .2 * sz, parent=g) for sx in (-1, 1) for sz in (-1, 1)]; box(1.36, .12, .56, w, 0, 1.86, 0, r=.02, parent=g); lathe([(.36, 0), (.38, .06), (.28, .2), (.12, .3), (.03, .4), (0, .46)], w, 0, 1.92, 0, parent=g); lathe([(0, 0), (.13, 0), (.1, .06), (.12, .2), (.06, .32), (.05, .4), (0, .44)], M['brass'], 0, .85, 0, parent=g); light('POINT', 0, -.1, 1.6, 14, 2700, .08, parent=g); [model('brass_vase_01', X(535 + s * 27), Z(318), .85, 0, .5) for s in (-1, 1)]
    curtain(1.0, TOP - .05, M['sandl'], X(468), Z(122), folds=7, seed=31); curtain(1.0, TOP - .05, M['sandl'], X(556), Z(122), folds=7, seed=32); lamp(522, 230, 34, 2.3, 1.0)
def main(M):
    rug(M, 1392, 190, 1500, 340, 'greyl'); vbed(M, 1487, 262, -90, 1.85, 2.05, 'taupe', 'cream', 'taupe', .95); side(M, 1543, 180, -90, 'dark'); side(M, 1543, 345, -90, 'dark'); blk(1552, 150, 1557, 346, TOP - .03, M['dark'], r=0)
    for i in range(16): blk(1550.6, 152 + i * 12.2, 1552.4, 157 + i * 12.2, TOP - .3, M['ash'], .1, r=0)
    # tree mural and TV
    x = X(1356.6); quad(picture('trees', rough=.8), [(x, Z(335), .02), (x, Z(190), .02), (x, Z(190), TOP - .02), (x, Z(335), TOP - .02)]); tvset(M, 1357, 262, 90, 1.5); blk(1356, 150, 1359, 189, TOP - .02, M['dark'], r=0)
    model('mid_century_lounge_chair', X(1522), Z(133), 0, -140, .95); g = group(X(1490), Z(150), 0, 40); box(.5, .1, .42, M['leather'], 0, .38, 0, r=.045, seg=6, parent=g); disc(.2, .02, M['steel'], parent=g); disc(.02, .36, M['steel'], parent=g)
    wardrobe(M, 1490, 405, 1606, 443, 'dark', 's', n=4); wardrobe(M, 1379, 520, 1571, 557, 'cream', 'n', n=6); blk(1571, 519, 1613, 558, 2.25, M['dark'], r=.004); blk(1586, 444, 1612, 518, .08, M['gran'], .72, r=.01); [blk(1588, y, 1610, y + 3, .72, M['dark'], r=0) for y in (445, 514)]; g = group(X(1611), Z(481), 0, -90); box(.7, 1.1, .03, M['copper'], 0, 1.45, .02, r=.02, parent=g); box(.64, 1.04, .034, M['mirror'], 0, 1.45, .021, r=0, parent=g); g = group(X(1560), Z(481)); box(.46, .42, .42, M['cream'], 0, .23, 0, r=.12, seg=8, parent=g)
    sheers(M, 1372, 106, 1556, 106, 40); sheers(M, 1370, 110, 1560, 110, 44, 'taupe', .14); lamp(1455, 230, 46, 2.3, 1.4); lamp(1480, 482, 34, 2.3, 1.0); lamp(1320, 398, 12, 2.3, .4); model('potted_plant_01', X(1375), Z(135), 0, 0, 1.0)
def mainbath(M):
    screen(M, 1226, 484, 1226, 549); shower(M, 1186, 518); blk(1147, 484, 1160, 550, .45, M['marble'], r=.01); wc(M, 1350, 571, -90); blk(1236, 437, 1330, 462, .1, M['marble'], .72, r=.01); [(basin(M, a, 450, .82, .2), spout(M, a, 440, .82, 0, 1)) for a in (1262, 1304)]; [box(.55, .9, .03, M['mirror'], X(a), 1.55, Z(437.5), r=.01) for a in (1262, 1304)]; lamp(1290, 520, 30, 2.3, .8); lamp(1186, 515, 10, 2.3, .4); screen(M, 1283, 556, 1370, 556); model('potted_plant_04', X(1240), Z(585), 0, 0, 1.1)
def daughter(M):
    disc(.95, .014, M['grey'], X(1110), 0, Z(205)); [ring(.18 * i, .009, M['greyl'], X(1110), .016, Z(205)) for i in range(1, 6)]
    vbed(M, 1093, 285, 180, 1.55, 1.95, 'grey', 'greyl', 'rose', .95, True, ('greyl', 'rose')); side(M, 1024, 334, 180, 'white', .45); side(M, 1166, 334, 180, 'white', .45)
    # the wave: a pink panel whose lit top edge rises to a peak in the corner
    def wave(p, q, hs, nrm):
        n = 60; f = lambda t: (lambda u, i: hs[i] + (hs[i + 1] - hs[i]) * (3 * u * u - 2 * u ** 3))((t * (len(hs) - 1)) % 1 if t < 1 else 1, min(len(hs) - 2, int(t * (len(hs) - 1)))); A = [at(X(p[0] + (q[0] - p[0]) * i / n), Z(p[1] + (q[1] - p[1]) * i / n)) for i in range(n + 1)]; N = Vector((nrm[0], -nrm[1], 0)) * .05; H_ = [f(i / n) for i in range(n + 1)]
        v = [a + N + Vector((0, 0, h * k)) for k in (0, 1) for a, h in zip(A, H_)] + [a + Vector((0, 0, h)) for a, h in zip(A, H_)]; m_ = n + 1; mesh('wave', v, [(i, i + 1, m_ + i + 1, m_ + i) for i in range(n)] + [(m_ + i, m_ + i + 1, 2 * m_ + i + 1, 2 * m_ + i) for i in range(n)], M['pink'], False); tube([tuple(a + N * .5 + Vector((0, 0, h + .012))) for a, h in zip(A, H_)], .012, glow('strip', 2700, 45), None, False)
    wave((1006, 175), (1006, 350), [.75, 1.15, 1.45, 1.5, 2.2], (1, 0)); wave((1006, 350), (1180, 350), [2.2, 1.45, 1.25, 1.2, .8], (0, -1)); blk(1050, 118, 1062, 172, TOP - .02, M['pink'], r=0)
    # desk that becomes a window seat
    blk(1066, 121, 1160, 152, .05, M['white'], .72, r=.02); blk(1154, 121, 1160, 152, .72, M['white'], r=.02); blk(1160, 121, 1249, 156, .42, M['pink'], r=.01); blk(1160, 121, 1249, 156, .09, M['grey'], .42, r=.04); blk(1214, 156, 1249, 186, .42, M['pink'], r=.01); blk(1214, 156, 1249, 186, .09, M['grey'], .42, r=.04); box(.5, .32, .02, M['tv'], X(1100), .98, Z(127), r=.004); disc(.09, .01, M['steel'], X(1100), .77, Z(128)); place(cushion(.44, .44, .13, M['rose'], 1.4, 44), X(1236), Z(128), .66, 60, 10); dchair(M, X(1098), Z(170), 180, 'cream')
    wardrobe(M, 1216, 188, 1250, 257, 'white', 'w', n=3); sheers(M, 1069, 118, 1220, 118, 60, 'sheer', .3); lamp(1110, 225, 44, 2.3, 1.3); art(M, X(1003), Z(150), .01, .01, 1.5, 21) if False else None
def daughterbath(M):
    screen(M, 1258, 178, 1350, 178); shower(M, 1300, 146); blk(1347, 180, 1350, 316, TOP - .02, M['peach'], r=0); wc(M, 1326, 204, -90); blk(1322, 226, 1347, 316, .09, M['terr'], .74, r=.01); basin(M, 1334, 248, .83, .19); spout(M, 1344, 248, .83, -1, 0); g = group(X(1347), Z(250), 0, -90); lathe([(0, 0), (.42, 0), (.44, .02), (0, .02)], M['copper'], 0, 0, 0, parent=g).rotation_euler = (rad(90), 0, 0); g.location.z = 1.5; lathe([(0, 0), (.39, 0), (.39, .03), (0, .03)], M['mirror'], 0, 0, 0, parent=g).rotation_euler = (rad(90), 0, 0)
    [blk(1272, 186 + i * 12, 1304, 191 + i * 12, .003, M['leather'], .004, r=0) for i in range(10)]; wardrobe(M, 1250, 319, 1349, 353, 'ash', 's', n=4); lamp(1300, 240, 22, 2.3, .7); lamp(1300, 148, 8, 2.3, .3)
def parents(M):
    rug(M, 172, 128, 262, 292, 'greyl'); vbed(M, 243, 210, -90, 1.8, 2.05, 'greyl', 'cream', 'sandl', .9); side(M, 300, 131, -90); side(M, 300, 288, -90); blk(311, 118, 316, 304, TOP - .03, M['sandl'], r=0); [blk(309.8, 120 + i * 11.5, 311.4, 126 + i * 11.5, TOP - .1, M['ash'], r=0) for i in range(16)]
    tvset(M, 113, 205, 90, 1.4); tub(M, 142, 325, 135, 'taupe', 1.05); disc(.02, 1.5, M['copper'], X(122), 0, Z(338)); disc(.13, .02, M['copper'], X(122), 0, Z(338)); lathe([(.09, 0), (.19, 0), (.15, .26), (.09, .26)], glow('shade', 2700, 5), X(122), 1.45, Z(338)); light('POINT', X(122), Z(338), 1.5, 9, 2700, .1)
    blk(57, 392, 85, 526, .42, M['ash'], r=.006); blk(57, 392, 85, 526, .08, M['cream'], .42, r=.035); [place(cushion(.44, .44, .13, M[m], 1.4, 44), X(66), Z(y), .66, 60, 90) for y, m in ((408, 'taupe'), (510, 'sandl'))]; blk(57, 363, 138, 390, .5, M['ash'], r=.006); model('ceramic_vase_02', X(100), Z(376), .5, 0, .8); wardrobe(M, 221, 426, 257, 522, 'ash', 'w', n=4); wardrobe(M, 58, 521, 257, 558, 'ash', 'n', n=6)
    sheers(M, 112, 106, 306, 106, 80); sheers(M, 108, 110, 308, 110, 84, 'sandl', .14); sheers(M, 58, 392, 58, 526, 88, 'sheer', .24); lamp(205, 210, 46, 2.3, 1.4); lamp(150, 455, 34, 2.3, 1.0)
def parentsbath(M):
    screen(M, 322, 205, 420, 205, fl=True); shower(M, 360, 160); blk(323, 120, 336, 204, .42, M['marble'], r=.01); wc(M, 398, 237, -90); blk(418, 262, 421, 350, TOP - .02, M['navy'], r=0); [blk(417.4, 264 + i * 4, 418.4, 266 + i * 4, TOP - .05, M['navy'], r=0) for i in range(21)]; wardrobe(M, 389, 276, 418, 342, 'ash', 'w', .5, 3); blk(388, 275, 418, 343, .04, M['ceram'], .82, r=.01); [blk(a, b, a + 2, b + 2, .82, M['copper'], r=0) for a in (390, 414) for b in (277, 339)]; basin(M, 403, 309, .86, .2); spout(M, 414, 309, .86, -1, 0)
    g = group(X(417.4), Z(309), 1.5, -90); [setattr(lathe([(0, 0), (r_, 0), (r_, t), (0, t)], m_, parent=g), 'rotation_euler', (rad(90), 0, 0)) for r_, t, m_ in ((.4, .02, glow('mirrorglow', 2900, 6)), (.37, .035, M['mirror']))]; [(lathe([(0, -.07), (.05, -.05), (.07, 0), (.05, .05), (0, .07)], glow('globe', 2700, 7), X(410), 1.35, Z(b), soft=1), light('POINT', X(405), Z(b), 1.35, 3, 2700, .08)) for b in (270, 348)]; lamp(365, 270, 24, 2.3, .7); lamp(360, 160, 9, 2.3, .4)
def commonbath(M):
    blk(398, 437, 401, 550, TOP - .02, M['ribs'], r=0); blk(401, 436, 470, 439, TOP - .02, M['bold'], r=0); blk(465, 548, 523, 551, TOP - .02, M['ribs'], r=0); blk(520, 482, 524, 550, TOP - .02, M['bold'], r=0); [blk(401, 440 + i * 4, 402, 442 + i * 4, TOP - .05, M['black'], r=0) for i in range(12)]
    wc(M, 415, 460, 90); [screen(M, *s) for s in ((400, 489, 433, 489), (433, 489, 462, 518), (462, 518, 462, 550))]; shower(M, 422, 525); disc(.21, .85, M['ceram'], X(494), 0, Z(531), .03); disc(.17, .004, M['tileg'], X(494), .85, Z(531)); blk(472, 543, 518, 548, .12, M['wine'], .8, r=.004); disc(.3, .025, M['mirror'], X(494), 1.4, Z(546)); lamp(462, 480, 24, 2.3, .7)
def utility(M):
    blk(266, 436, 304, 511, .9, M['cream'], r=.006); blk(265, 435, 305, 512, .04, M['gran'], .9); blk(363, 517, 387, 562, .86, M['ceram'], r=.02); wardrobe(M, 292, 562, 318, 598, 'cream', 'e', 2.0, 2); lamp(325, 500, 16, 2.3, .6)
def guest(M):
    rug(M, 958, 598, 1092, 700, 'sandl'); vbed(M, 1025, 678, 180, 1.55, 1.95, 'sandl', 'cream', 'greyl', .9, False, ('cream', 'taupe')); side(M, 957, 726, 180, 'ash', .45); wardrobe(M, 1079, 709, 1145, 744, 'cream', 'n', n=3); wardrobe(M, 912, 624, 940, 683, 'cream', 'e', n=3); blk(942, 742, 1078, 745, TOP - .02, M['ash'], r=0); [blk(944 + i * 6, 741, 946 + i * 6, 742, 1.1, M['taupe'], r=0) for i in range(22)]
    sheers(M, 1152, 622, 1152, 724, 95, 'sheer', .3); sheers(M, 1149, 620, 1149, 726, 97, 'sandl', .14); lamp(1040, 640, 40, 2.3, 1.2); tvset(M, 1030, 566.5, 0, 1.1); blk(985, 567, 1075, 578, .3, M['ash'], .25, r=.006)
def balcony(M):
    disc(.27, .03, M['white'], X(918), .68, Z(110)); disc(.03, .68, M['bronze'], X(918), 0, Z(110)); disc(.18, .02, M['bronze'], X(918), 0, Z(110)); dchair(M, X(879), Z(110), 90, 'sandl'); dchair(M, X(957), Z(110), -90, 'sandl'); tub(M, 728, 112, 20, 'greyl', 1.15); model('potted_plant_02', X(672), Z(95), 0, 0, 1.0); model('potted_plant_01', X(1002), Z(92), 0, 0, 1.0); [model('fern_02', X(770 + i * 22), Z(80), 0, i * 80, 1.0, only=i % 3) for i in range(3)]; lamp(800, 115, 12, 2.3, .5); lamp(940, 115, 12, 2.3, .5)
PARTS = [living, dining, entrance, kitchen, seva, main, mainbath, daughter, daughterbath, parents, parentsbath, commonbath, utility, guest, balcony]
def full():
    """The furnished home as one collection, cached so cloth is only settled once."""
    name = 'VIENTA_FULL'; cache = os.path.join(WORK, name + '.blend'); newest = max(os.path.getmtime(os.path.join(HERE, f)) for f in ('lib.py', 'home.py', 'rooms.py', 'vienta.py'))
    if os.path.exists(cache) and os.path.getmtime(cache) > newest:
        with bpy.data.libraries.load(cache, link=False) as (a, b): b.collections = [name]
        return bpy.data.collections[name]
    root = bpy.context.scene.collection; keep = list(root.objects); M = mats(home.mats()); shell(M); [f(M) for f in PARTS]; c = bpy.data.collections.new(name)
    for o in list(root.objects):
        if o not in keep: root.objects.unlink(o); c.objects.link(o)
    bpy.data.libraries.write(cache, {c}, fake_user=True); return c
if __name__ == '__main__':   # blender -b -P vienta.py -- WIDTH HEIGHT SAMPLES [px py height span]: the home on its own, for checking
    a = sys.argv[sys.argv.index('--') + 1:]; W, HH, N = map(int, a[:3]); t = time.time(); reset(); c = full(); bpy.context.scene.collection.children.link(c); print(f'BUILT {time.time() - t:.1f}s objects {len(c.all_objects)}', flush=True)
    sky('kloppenheim_06', .7) if any(f.startswith('kloppenheim_06') for f in os.listdir(os.path.join(ASSETS, 'hdris'))) else sky(os.listdir(os.path.join(ASSETS, 'hdris'))[0].split('_4k')[0].split('.')[0], .7)
    px, py, dist = (float(v) for v in a[3:6]) if len(a) > 5 else (835, 410, 34); e = rad(64); camera((X(px), Z(py) + dist * math.cos(e), dist * math.sin(e)), (X(px), Z(py), 0), 38, level=False); render(os.path.join(WORK, a[6] if len(a) > 6 else 'vienta.png'), W, HH, N, -.2, bounces=6, noise=.05)
