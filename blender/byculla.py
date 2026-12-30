"""Floor 9, Bar and Lobby (an additional project): the private bar and its lift lobby. Built from the design pictures; no drawing yet, so sizes are estimates."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
def strip(x1, y1, x2, y2, y): box(max(.014, abs(x2 - x1) * .01), .014, max(.014, abs(y2 - y1) * .01), glow('softstrip', 2700, 12), X((x1 + x2) / 2), y, Z((y1 + y2) / 2), r=0)
ID, NAME, FIT, EYE = 'bar-and-lobby', 'BYCULLA_FULL', 1.05, {}
W_, D_ = 1560, 960; plan(W_, D_, FIT)
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
ROOMS = {'bar': R(540, 8, 1020, 640), 'lobby': R(8, 660, 1552, 952)}
OUT = [(525, -8), (1035, -8), (1035, 640), (1568, 640), (1568, 968), (-8, 968), (-8, 640), (525, 640)]
WALLS = [(532, 0, 610, 0), (950, 0, 1028, 0), (532, 0, 532, 650), (1028, 0, 1028, 650), (0, 650, 1560, 650, [(570, 990)]), (0, 960, 1560, 960), (0, 650, 0, 720), (0, 890, 0, 960), (1560, 650, 1560, 720), (1560, 890, 1560, 960)]
GLASS = [(610, 0, 950, 0), (0, 720, 0, 890), (1560, 720, 1560, 890)]
def look(M): M['maze'] = picture('maze', rough=.2); M['circ'] = picture('circles', rough=.2); M['gm'] = picture('glassmosaic', rough=.15); M['grad'] = plain('gradcu', '#8c4a2c', .3, .6); M['gradb'] = plain('gradbl', '#1f4a66', .3, .5)
def shell(M):
    base(M, OUT, 'nero'); walls(M, WALLS, 'darkw'); windows(M, GLASS); flat(M['maze'], 539, 225, 1021, 643, .005, 1.9); flat(M['circ'], 70, 735, 1490, 880, .006, .62)
def bar(M):
    # counter: copper at the top fading to blue at the foot, dark stone top
    for x1, y1, x2, y2 in ((600, 330, 665, 560), (540, 500, 665, 560)):
        blk(x1, y1, x2, y2, .36, M['gradb'], 0, r=.004); blk(x1, y1, x2, y2, .5, M['grad'], .36, r=.004); blk(x1 - 4, y1 - 4, x2 + 4, y2 + 4, .16, M['nero'], .86, r=.006)
    slats(M, 665, 332, 665, 556, 'copper', 8, 2, 2, .84); strip(669, 332, 669, 556, .84); blk(539, 230, 543, 640, TOP - .02, M['nero'], r=0); [blk(540, 520, 566, 640, .03, M['oakl'], h, r=.003) for h in (1.3, 1.6, 1.9)]; [bottle(M, X(552), h + .03, Z(530 + i * 16), None, .24) for h in (1.3, 1.6) for i in range(6)]
    g = group(X(543), Z(430), 1.6, 90)   # the lit web
    for r_ in (.1, .18, .26, .34): p = [(r_ * math.cos(a), -.03, r_ * math.sin(a)) for a in [i * math.pi / 4 for i in range(9)]]; tube(p, .008, glow('web', 12000, 9), g, False)
    [tube([(0, -.03, 0), (.36 * math.cos(a), -.03, .36 * math.sin(a))], .006, glow('web', 12000, 9), g, False) for a in [i * math.pi / 4 for i in range(8)]]
    # round shelf tower beside the glass
    x, y = 575, 262; disc(.27, .46, M['oakl'], X(x), .1, Z(y)); disc(.27, .5, M['oakl'], X(x), .8, Z(y)); [disc(.3, .035, M['brass'], X(x), h, Z(y)) for h in (.06, .56, .78, 1.3, 1.62, 1.95)]; disc(.05, 1.95, M['bronze'], X(x), 0, Z(y)); [bottle(M, X(x) + .17 * math.cos(a), 1.34, Z(y) + .17 * math.sin(a), None, .2) for a in (0, 1.2, 2.4, 3.6, 4.8)]
    # smoking corner behind glass
    screen(M, 610, 222, 760, 222, 2.2); screen(M, 865, 222, 1021, 222, 2.2); pic(picture('lines', rough=.5), 539.5, 222, 539.5, 7); pic(M['gm'], 1020.5, 7, 1020.5, 222, tile=.9); [pic(M['gm'], a, 7.5, b, 7.5, tile=.9) for a, b in ((540, 610), (950, 1020))]
    blk(620, 60, 940, 190, .012, M['smoke'], .004, r=0); [blk(a, b, a + 130, b + 48, .01, glow('floorlight', 2700, 1.1), .01, r=0) for a in (630, 800) for b in (66, 136)]; x, y = 780, 125; disc(.36, .03, M['nero'], X(x), .92, Z(y)); disc(.04, .92, M['black'], X(x), 0, Z(y)); disc(.22, .02, M['black'], X(x), .01, Z(y)); lathe([(0, 0), (.09, .02), (.1, .08), (.04, .16), (.02, .3), (.02, .5), (.06, .52), (0, .54)], M['silver'], X(x), .95, Z(y))
    for a in (20, 160, 270):
        px, pz = X(x) + .78 * math.cos(rad(a)), Z(y) + .5 * math.sin(rad(a)); g = group(px, pz, 0, -90 - a); disc(.2, .02, M['black'], parent=g); disc(.03, .6, M['black'], parent=g); box(.5, .16, .46, M['redc'], 0, .68, 0, r=.07, seg=6, parent=g); [box(.18, .17, .15, M['redc'], .24 * math.cos(t), .84 + .13 * j, -.24 * math.sin(t), r=.065, seg=5, parent=g) for t in [.0 + k * math.pi / 5 for k in range(6)] for j in (0, 1)]
    # art wall, tall dark panel, hanging driftwood light, fluted sliding doors
    blk(1005, 235, 1021, 330, 2.25, M['black'], r=.004); blk(1010, 380, 1021, 560, 1.2, M['darkw'], .75, r=.004); framed(M, 1010, 470, -90, .75, 1.0, M['brass'], 1.4)
    tube([tuple(at(X(700 + i * 14), Z(400 + 26 * math.sin(i * .7)), 2.02 + .05 * math.cos(i))) for i in range(15)], .075, M['copper']); strip(700, 330, 960, 330, 2.3); strip(960, 330, 960, 520, 2.3)
    for a in (575, 715, 855): screen(M, a, 648, a + 132, 648, 2.25, True); [blk(a, 647, a + 132, 650, .02, M['black'], h, r=0) for h in (.6, 1.2, 1.75)]
    for a, b, w in ((800, 420, 34), (800, 560, 22), (620, 440, 14), (780, 130, 26)): lamp(a, b, w, 2.3, 1.2)
def lobby(M):
    # lift side: two lifts either side of a pale stone panel, dark doors at the ends, ribbed ivory walls between
    for a, b, m, h in ((8, 1552, 'darkw', .01), (400, 1160, 'nero', TOP - .04), (690, 870, 'marble', 2.2)): blk(a, 948 if m != 'marble' else 944, b, 953, h, M[m], r=0)
    slats(M, 300, 949, 400, 949, 'ivory', 7, 4, 3); slats(M, 1160, 949, 1260, 949, 'ivory', 7, 4, 3); [blk(a, 942, a + 105, 949, 2.1, M['silver'], r=.003) for a in (480, 975)]; [blk(a + 51.5, 940, a + 53.5, 943, 2.1, M['black'], r=0) for a in (480, 975)]; [blk(a, 942, a + 110, 950, 2.2, M['black'], r=.004) for a in (110, 1340)]; [tube([tuple(at(X(a), Z(940), .95)), tuple(at(X(a), Z(940), 1.2))], .01, M['silver'], None, False) for a in (206, 1354)]
    slab(M, 780, 926, 1.5, .34, .82, 'marble'); [tube([tuple(at(X(780 + s * 60), Z(926), .8)), tuple(at(X(780 + s * 25), Z(926), .4)), tuple(at(X(780 + s * 55), Z(926), 0))], .025, M['copper']) for s in (-1, 1)]; model('ceramic_vase_03', X(740), Z(926), .82, 0, .7); model('brass_vase_01', X(830), Z(926), .82, 0, .6)
    # facing side: coloured plates on one wall, mirrors on the other, copper consoles
    blk(150, 657, 430, 661, TOP - .06, M['black'], r=0); cols = ('#d9a53a', '#4d9cc0', '#7fb5c4', '#5c9a5a', '#c8553d')
    for i, (a, h) in enumerate(((210, 1.75), (340, 1.85), (280, 1.4), (220, 1.0), (350, .95))): g = group(X(a), Z(661), h, 0); lathe([(0, 0), (.17, 0), (.18, .02), (0, .025)], plain(f'plate{i}', cols[i], .2, coat=.8), parent=g).rotation_euler = (rad(90), 0, 0); lathe([(0, .025), (.07, .025), (.07, .03), (0, .03)], plain(f'platec{i}', cols[(i + 2) % 5], .2, coat=.8), parent=g).rotation_euler = (rad(90), 0, 0)
    blk(1120, 657, 1400, 661, TOP - .06, M['mirror'], r=0); [blk(a, 656, a + 5, 663, TOP - .06, M['copper'], r=0) for a in (1118, 1188, 1328, 1398)]; blk(1190, 657, 1328, 663, TOP - .06, M['nero'], r=0); roundm(M, 1259, 663, 0, .27, 1.5); slab(M, 1259, 684, .8, .3, .8, 'marble'); [tube([tuple(at(X(1259 + s * 34), Z(684), .78)), tuple(at(X(1259 + s * 20), Z(684), 0))], .02, M['copper'], None, False) for s in (-1, 1)]
    for x in (14, 1500): blk(x, 740, x + 46, 870, .6, M['greyl'], r=.006); [model('brass_vase_01', X(x + 23), Z(b), .6, 0, .8) for b in (770, 835)]
    for x in (345, 1215): model('potted_plant_04', X(x), Z(912), 0, 0, 2.4)
    for i, (a, b) in enumerate(((730, 800), (800, 825), (770, 780))): w = 55; p = [tuple(at(X(a + dx), Z(b + dy), 2.1 - i * .09)) for dx, dy in ((-w, -9), (w, -9), (w, 9), (-w, 9), (-w, -9))]; tube(p, .014, glow('strip', 2700, 45), None, False)
    strip(20, 935, 1540, 935, 2.3); strip(20, 668, 560, 668, 2.3); strip(1000, 668, 1540, 668, 2.3); [lamp(a, 805, 30, 2.3, 1.0) for a in (170, 480, 780, 1080, 1390)]
PARTS = [bar, lobby]
def full(): plan(W_, D_, FIT); return kit.full(NAME, look, shell, PARTS, 'byculla.py')
if __name__ == '__main__': preview(full, 'byculla.png', W_, D_)
