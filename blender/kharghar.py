"""Floor 8, Kharghar Residence. Built from the design pictures; no drawing yet, so sizes are estimates."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
ID, NAME, FIT, EYE = 'kharghar-residence', 'KHARGHAR_FULL', .715, {}
W_, D_ = 2500, 1100; plan(W_, D_, FIT)
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
ROOMS = {'wardrobe': R(8, 8, 330, 440), 'main-bath': R(8, 455, 435, 760), 'main': R(345, 8, 895, 515), 'parents': R(450, 640, 895, 1092), 'parents-bath': R(8, 775, 435, 1092), 'living': R(910, 8, 1560, 640), 'mandir': R(910, 655, 1060, 1092), 'dining': R(1470, 670, 1950, 1092), 'children': R(1575, 8, 2070, 520), 'common-bath': R(2085, 250, 2492, 540), 'kitchen': R(1965, 660, 2492, 1092)}
OUT = [(-8, -8), (2085, -8), (2085, 236), (2508, 236), (2508, 1108), (-8, 1108)]
WALLS = [(0, 0, 40, 0), (290, 0, 390, 0), (850, 0, 960, 0), (1520, 0, 1620, 0), (2030, 0, 2078, 0), (0, 0, 0, 540), (0, 690, 0, 860), (0, 1000, 0, 1100), (0, 1100, 500, 1100), (850, 1100, 2500, 1100, [(1285, 1385)]), (2500, 243, 2500, 300), (2500, 400, 2500, 740), (2500, 960, 2500, 1100), (2078, 243, 2500, 243),
    (337, 0, 337, 447, [(355, 440)]), (0, 447, 442, 447, [(70, 155)]), (442, 447, 442, 767), (0, 767, 442, 767), (442, 767, 442, 1100, [(785, 865)]), (902, 0, 902, 1100, [(530, 625)]), (337, 522, 902, 522, [(760, 845)]), (442, 632, 902, 632, [(470, 555)]), (1567, 0, 1567, 590), (1567, 660, 1957, 660), (1957, 660, 1957, 1100, [(675, 765)]), (1567, 530, 2078, 530, [(1960, 2045)]), (2078, 0, 2078, 530), (2078, 548, 2500, 548, [(2100, 2180)]), (1957, 652, 2500, 652)]
GLASS = [(40, 0, 290, 0), (390, 0, 850, 0), (960, 0, 1520, 0), (1620, 0, 2030, 0), (0, 540, 0, 690), (0, 860, 0, 1000), (500, 1100, 850, 1100), (2500, 300, 2500, 400), (2500, 740, 2500, 960), (2500, 555, 2500, 645)]
def look(M): M['toileb'] = picture('toile', rough=.6)
def shell(M):
    base(M, OUT, 'floorc'); walls(M, WALLS); windows(M, GLASS)
    flat(M['onyx'], 7, 454, 435, 760, .004); flat(M['tileg'], 7, 774, 435, 1093, .004); flat(M['sagest'], 2085, 250, 2493, 541, .004); flat(picture('flowertile', rough=.3), 2085, 250, 2360, 541, .006, .3)
    for x, y, a in ((337, 440, 0), (155, 447, 100), (442, 785, -20), (845, 522, 80), (470, 632, -80), (1957, 675, -20), (2045, 530, 95), (2100, 548, -85)): door(M, x, y, a)
    g = group(X(1335), Z(1098)); box(.98, 2.2, .06, M['ivory'], 0, 1.1, 0, parent=g); box(.05, .28, .05, M['black'], .38, 1.05, .04, parent=g); lamp(1230, 1000, 24, 2.3, .8); lamp(650, 577, 16, 2.3, .4); lamp(1100, 577, 10, 2.3, .4); lamp(1800, 595, 14, 2.3, .4); lamp(2280, 600, 12, 2.3, .4)
def living(M):
    rug(M, 1085, 120, 1440, 510, 'greyl'); settee(M, 1505, 315, -90, 2.5, 'cream', .95, ('rose', 'taupe', 'cream', 'rose')); armch(M, 1340, 95, 10, 'cream', 1.1); armch(M, 1340, 535, 170, 'cream', 1.1); armch(M, 1140, 150, 35, 'blush2', 1.05)
    box(.75, .32, 1.35, M['blush2'], X(1290), .18, Z(315), r=.09, seg=6); box(.78, .04, 1.38, M['white'], X(1290), .36, Z(315), r=.05, seg=5); model('wooden_bowl_01', X(1290), Z(340), .38, 0, .8); books(M, X(1290), Z(275), .38, 2, 10, seed=3)
    pic(picture('waves', rough=.7), 1558.5, 190, 1558.5, 440, .55); [blk(1554, y, 1560, y + 6, TOP - .04, M['ashg'], r=0) for y in (184, 440)]
    for y in (110, 520): blk(1553, y - 5, 1557, y + 5, .55, glow('sconce', 2700, 9), 1.25, r=.01); light('POINT', X(1545), Z(y), 1.5, 5, 2700, .08)
    blk(909, 90, 914, 640, TOP - .03, M['ashg'], r=0); slats(M, 914, 455, 914, 525, 'oakl', 9, 5, 2); tv(M, 914, 250, 90, 1.6, 'ivory', 2.4); blk(914, 60, 940, 86, 2.0, M['oakl'], r=.004); [blk(916, 62, 941, 87, .012, M['glass'], .4 + i * .4, r=0) for i in range(4)]; model('ceramic_vase_02', X(932), Z(150), .39, 0, .8)
    framed(M, 910, 655, 90, .7, 1.05, picture('watercolour')); sheers(M, 960, 16, 1520, 16, 3); sheers(M, 955, 22, 1525, 22, 9, 'sandl', .14); lamp(1230, 310, 70, 2.3, 1.8); lamp(1000, 420, 22, 2.3, .8); model('potted_plant_04', X(1520), Z(60), 0, 0, 1.2)
def mandir(M):
    blk(910, 740, 975, 760, 2.25, M['ivory'], r=.004); blk(910, 880, 975, 900, 2.25, M['ivory'], r=.004); blk(910, 760, 970, 880, .8, M['ivory'], r=.006); blk(910, 758, 972, 882, .04, M['white'], .8, r=.004); blk(909, 760, 914, 880, 2.2, M['white'], r=0); blk(910, 740, 975, 900, .06, M['ivory'], 2.2, r=.004); strip(918, 764, 918, 876, 2.15)
    g = group(X(935), Z(820), .84, 90); lathe([(0, 0), (.13, 0), (.12, .05), (.13, .16), (.07, .28), (.05, .36), (0, .4)], M['silver'], parent=g); [model('brass_vase_01', s * .36, 0, 0, 0, .55, g) for s in (-1, 1)]; light('POINT', X(950), Z(820), 1.6, 14, 2700, .08); [tube([tuple(at(X(955), Z(y), 2.2)), tuple(at(X(955), Z(y), 1.75))], .004, M['brass'], None, False) or lathe([(0, 0), (.05, 0), (.035, .06), (0, .09)], M['brass'], X(955), 1.68, Z(y)) for y in (775, 865)]
    wardrobe(M, 910, 915, 960, 1088, 'smoke', 'e', n=3, trim='copper'); wardrobe(M, 910, 675, 968, 738, 'ivory', 'e', n=1); [model('ceramic_vase_03', X(935), Z(940 + i * 55), .5, 0, .7) for i in range(3)]
def dining(M):
    tableset(M, 1745, 890, 2.3, 1.0, 'white', 'ashg', 'blush2', 3, (1,)); bench(M, 1745, 1010, 180, 2.1, 'cream', .45, 'ashg'); channels(2.6, 1.95, .1, M['taupe'], X(1745), .1, Z(1086), None, 15); [blk(a, 1087, a + 60, 1092, TOP - .04, M['ivory'], r=0) for a in (1550, 1880)]
    pic(M['toileb'], 1949, 780, 1949, 1090); [blk(1944, y, 1950, y + 5, TOP - .03, M['copper'], r=0) for y in (778, 855, 932, 1009)]; framed(M, 1745, 668, 0, .75, 1.4, M['mirror'], 1.35); box(.95, 1.6, .02, M['ceramic'], X(1745), 1.35, Z(668), r=.02); lamp(1745, 890, 46, 2.3, 1.2); ring(.5, .02, M['copper'], X(1745), 2.25, Z(890))
def kitchen(M):
    counter(M, 2432, 670, 2492, 1092, 'ivory', 'wild', 6, 'w'); counter(M, 2100, 1032, 2430, 1092, 'ivory', 'wild', 5, 'n'); blk(2100, 1056, 2430, 1092, .66, M['oakl'], 1.5, r=.004); strip(2105, 1060, 2425, 1060, 1.48); blk(2200, 1040, 2275, 1082, .012, M['black'], .922); [disc(.08, .02, M['bronze'], X(a), .932, Z(b)) for a in (2220, 2256) for b in (1050, 1072)]; blk(2442, 820, 2482, 890, .008, M['bronze'], .921); spout(M, 2486, 855, .92, -1, 0)
    blk(2250, 660, 2345, 728, 2.0, M['fridge'], r=.02); blk(2296, 727, 2299, 729.5, 1.2, M['silver'], .5, r=0); blk(2350, 660, 2428, 722, 2.25, M['oakl'], r=.004); [blk(2358, 721, 2420, 724, .45, M['tv'], y, r=.004) for y in (.7, 1.25)]; blk(2100, 659, 2248, 668, TOP - .05, M['greyl'], r=0)
    pic(picture('trees', rough=.8), 1965.5, 1090, 1965.5, 790); blk(1968, 940, 2095, 1000, .9, M['ivory'], r=.006); blk(1966, 938, 2098, 1002, .05, M['wild'], .9, r=.006); blk(1966, 920, 2098, 945, 1.1, M['darkw'], r=.004); blk(1964, 905, 2100, 947, .05, M['wild'], 1.1, r=.006); [stool(M, X(a), Z(885), 0) for a in (2005, 2062)]; [tube([tuple(at(X(a), Z(930), 1.75)), tuple(at(X(a), Z(930), TOP))], .012, M['copper'], None, False) for a in (1990, 2020, 2050, 2080)]
    model('wooden_bowl_01', X(2462), Z(760), .92, 0, .8); [bottle(M, X(2380 + i * 9), .92, Z(1050), None, .26 - .03 * i) for i in range(3)]; lamp(2230, 860, 56, 2.3, 1.5)
def main(M):
    rug(M, 520, 150, 820, 420, 'greyl'); vbed(M, 780, 275, -90, 1.9, 2.1, 'greyl', 'cream', 'rosec', 1.25, False, ('cream', 'rose')); side(M, 870, 150, -90, 'ivory'); side(M, 870, 400, -90, 'ivory'); blk(888, 110, 894, 440, TOP - .03, M['sandl'], r=0); [blk(886, 112 + i * 82, 889, 114 + i * 82, TOP - .05, M['copper'], r=0) for i in range(5)]
    r = random.Random(2)
    for i in range(9): o = lathe([(0, 0), (.09, .01), (.1, .03), (0, .05)], M['silver' if i % 3 else 'copper'], X(884), 1.45 + r.random() * .6, Z(160 + i * 27)); o.rotation_euler = (0, rad(-90), 0)
    blk(345, 100, 350, 340, TOP - .03, M['weave'], r=0); slats(M, 345, 60, 345, 100, 'ashg'); tv(M, 350, 220, 90, 1.5, 'ivory', 1.9); wardrobe(M, 420, 468, 755, 514, 'ivory', 'n', n=6); armch(M, 520, 70, 20, 'rosec', 1.0); armch(M, 680, 70, -20, 'rosec', 1.0); slab(M, 600, 62, .4, .4, .5, 'white', 'ashg'); model('ceramic_vase_04', X(600), Z(62), .5, 0, .7); branches(M, X(600), Z(62), .7, 6, 5, .5); [lathe([(0, 0), (.09, 0), (.11, .3), (.08, .5), (0, .5)], M['ceramic'], X(868), 0, Z(y)) for y in (460, 485)]
    sheers(M, 390, 16, 850, 16, 40); sheers(M, 385, 22, 855, 22, 44, 'sandl', .14); lamp(620, 260, 58, 2.3, 1.6)
def dressing(M):
    wardrobe(M, 8, 150, 72, 435, 'weave', 'e', n=5); wardrobe(M, 280, 60, 330, 340, 'weave', 'w', n=5); blk(8, 40, 60, 145, .09, M['ashg'], .7, r=.01); blk(10, 42, 58, 80, .7, M['ivory'], r=.006); roundm(M, 8, 95, 90, .42, 1.45); g = group(X(100), Z(110)); lathe([(0, 0), (.2, 0), (.22, .05), (.22, .4), (.18, .45), (0, .46)], M['rosec'], parent=g, soft=1); sheers(M, 40, 16, 290, 16, 21, 'sandl', .2); lamp(170, 230, 40, 2.3, 1.1)
def mainbath(M):
    tubb(M, 345, 465, 432, 755); wc(M, 290, 722, 180); vanity(M, 130, 700, 250, 758, 's', 'oakl', 'onyx', 'round'); screen(M, 115, 455, 115, 640); shower(M, 55, 560); blk(8, 700, 110, 758, .45, M['onyx'], r=.01); [blk(7, y0, 10, y1, TOP - .02, M['onyx'], r=0) for y0, y1 in ((455, 540), (690, 760))]; blk(10, 757, 435, 760, TOP - .02, M['onyx'], r=0); blk(432, 455, 435, 760, TOP - .02, M['onyx'], r=0); lamp(230, 600, 32, 2.3, 1.0)
def parents(M):
    vbed(M, 785, 890, -90, 1.8, 2.05, 'sandl', 'cream', 'rose', .95, False, ('rose', 'cream')); side(M, 872, 770, -90, 'oakl'); side(M, 872, 1012, -90, 'oakl'); blk(888, 700, 894, 1090, TOP - .03, M['taupe'], r=0); framed(M, 888, 890, -90, .5, .85, M['paper'], 1.75); wardrobe(M, 610, 640, 895, 692, 'weave', 's', n=4)
    tvset(M, 450, 930, 90, 1.4); [framed(M, 450, 1045, 90, .32, .42, M['paper'], y) for y in (1.25, 1.8)]; blk(565, 640, 608, 686, .4, M['oakl'], .35, r=.01); framed(M, 586, 641, 0, .45, 1.5, M['mirror'], 1.3); sheers(M, 500, 1084, 850, 1084, 80); sheers(M, 495, 1078, 855, 1078, 84, 'sandl', .16); lamp(670, 890, 56, 2.3, 1.5)
def parentsbath(M):
    screen(M, 135, 775, 135, 1092); shower(M, 70, 930); vanity(M, 270, 776, 400, 832, 'n', 'sandl', 'darkw', 'tall'); wc(M, 200, 812, 0); blk(150, 774, 435, 777, TOP - .02, M['burnt'], r=0); blk(8, 1089, 435, 1093, TOP - .02, M['goldv'], r=0); blk(7, 774, 10, 860, TOP - .02, M['goldv'], r=0); blk(7, 1000, 10, 1092, TOP - .02, M['goldv'], r=0); blk(20, 1040, 128, 1088, .45, M['darkw'], r=.01); lamp(280, 940, 30, 2.3, .9)
def children(M):
    rug(M, 1700, 150, 1960, 420, 'grey'); vbed(M, 1955, 290, -90, 1.7, 2.05, 'terra', 'greyl', 'grey', 1.05, False, ('greyl', 'grey')); side(M, 2045, 180, -90, 'ashg'); side(M, 2045, 400, -90, 'ashg'); framed(M, 2071, 290, -90, .75, .75, picture('watercolour'), 1.7); blk(2068, 100, 2071, 480, TOP - .03, M['ivory'], r=0)
    pic(picture('watercolour', rough=.8), 1575.5, 380, 1575.5, 60, .8); tvset(M, 1577, 260, 90, 1.2); blk(1575, 50, 1632, 385, .05, M['ashg'], .73, r=.012); blk(1575, 250, 1630, 385, .5, M['ivory'], .2, r=.008); dchair(M, X(1665), Z(120), -90, 'cream'); blk(1575, 390, 1620, 462, 2.2, M['ivory'], r=.004); [blk(1612, 394, 1622, 458, .3, M['oakl'], .9 + i * .42, r=0) for i in range(3)]; wardrobe(M, 1625, 470, 1930, 522, 'ashg', 'n', n=5); books(M, X(1605), Z(90), .78, 3, 10, seed=5)
    sheers(M, 1620, 16, 2030, 16, 60); sheers(M, 1615, 22, 2035, 22, 64, 'sandl', .14); lamp(1810, 260, 54, 2.3, 1.5)
def commonbath(M):
    screen(M, 2370, 250, 2370, 541); shower(M, 2430, 340); wc(M, 2300, 500, 180); vanity(M, 2195, 485, 2262, 540, 's', 'ashg', 'sagest', 'tall'); blk(2375, 480, 2492, 540, .45, M['sagest'], r=.01); blk(2085, 250, 2492, 253, TOP - .02, M['sagest'], r=0); blk(2489, 400, 2493, 541, TOP - .02, M['sagest'], r=0); ring(.2, .012, M['brass'], X(2240), 2.15, Z(390)); [lathe([(0, 0), (.02, .02), (0, .07)], glow('bulb', 2700, 60), X(2240) + .2 * math.cos(a), 2.16, Z(390) + .2 * math.sin(a)) for a in [i * 1.047 for i in range(6)]]; lamp(2230, 390, 28, 2.2, .7)
PARTS = [living, mandir, dining, kitchen, main, dressing, mainbath, parents, parentsbath, children, commonbath]
def full(): plan(W_, D_, FIT); return kit.full(NAME, look, shell, PARTS, 'kharghar.py')
if __name__ == '__main__': preview(full, 'kharghar.png', W_, D_)
