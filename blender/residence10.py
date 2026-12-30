"""Floor 10, Godrej Planet, Byculla. Built from the design pictures; no drawing yet, so sizes are estimates."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
ID, NAME, FIT, EYE = 'godrej-planet-byculla', 'RESIDENCE10_FULL', .69, {}
W_, D_ = 2600, 1080; plan(W_, D_, FIT)
R = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
ROOMS = {'main-bath': R(8, 8, 365, 262), 'powder': R(8, 555, 365, 860), 'main': R(380, 8, 935, 540), 'living': R(950, 8, 1645, 500), 'dining': R(380, 560, 940, 865), 'entrance': R(950, 510, 1645, 865), 'kitchen': R(380, 880, 1240, 1072),
    'second': R(1660, 8, 2130, 465), 'wardrobe': R(2145, 215, 2592, 465), 'second-bath': R(2145, 8, 2592, 200), 'third': R(1760, 595, 2255, 1072), 'third-bath': R(2270, 595, 2592, 1072)}
OUT = [(-8, -8), (2608, -8), (2608, 1088), (1745, 1088), (1745, 880), (1255, 880), (1255, 1088), (365, 1088), (365, 875), (-8, 875)]
WALLS = [(0, 0, 90, 0), (250, 0, 430, 0), (890, 0, 1010, 0), (1590, 0, 1720, 0), (2090, 0, 2250, 0), (2430, 0, 2600, 0), (0, 0, 0, 867), (0, 867, 1255, 867, [(470, 860)]), (372, 867, 372, 1080), (372, 1080, 560, 1080), (1060, 1080, 1247, 1080), (1247, 867, 1247, 1080), (1247, 867, 1752, 867, [(1400, 1500)]), (1752, 867, 1752, 1080), (1752, 1080, 1830, 1080), (2210, 1080, 2600, 1080), (2600, 0, 2600, 760), (2600, 900, 2600, 1080),
    (372, 0, 372, 548, [(180, 262)]), (0, 270, 372, 270), (0, 548, 372, 548), (372, 548, 372, 867, [(770, 850)]), (372, 548, 942, 548, [(400, 485)]), (942, 0, 942, 548), (1652, 0, 1652, 475), (1652, 475, 2600, 475, [(1680, 1765)]), (2138, 0, 2138, 475, [(300, 385)]), (2138, 208, 2600, 208, [(2490, 2570)]), (1652, 587, 2600, 587, [(1775, 1860)]), (1652, 587, 1652, 867), (1752, 587, 1752, 867), (2262, 587, 2262, 1080, [(610, 690)]), (2600, 475, 2600, 587)]
GLASS = [(90, 0, 250, 0), (430, 0, 890, 0), (1010, 0, 1590, 0), (1720, 0, 2090, 0), (2250, 0, 2430, 0), (560, 1080, 1060, 1080), (1830, 1080, 2210, 1080), (2600, 760, 2600, 900)]
def look(M): M['pinks'] = plain('pinks', '#dccbbd', .3, coat=.3); M['paleb'] = plain('paleb', '#dad1c8', .3, coat=.3); M['blackm'] = plain('blackm', '#1c1a19', .4, .6)
def shell(M):
    base(M, OUT, 'greym'); walls(M, WALLS); windows(M, GLASS); flat(M['pinks'], 7, 7, 365, 263, .004); flat(M['redv'], 7, 555, 365, 860, .004); flat(M['cream'], 2145, 7, 2593, 201, .004); flat(M['paleb'], 2269, 594, 2593, 1073, .004)
    for x, y, a in ((372, 262, 170), (372, 850, 170), (485, 548, 100), (1680, 475, 75), (2490, 208, 80), (1860, 587, -100), (2262, 690, 20)): door(M, x, y, a, mat='oakl')
    g = group(X(2138), Z(385), 0, 75); box(.84, 2.1, .04, M['smoke'], .42, 1.05, 0, parent=g); g = group(X(1450), Z(866)); box(.98, 2.2, .06, M['oakl'], 0, 1.1, 0, parent=g)
    blk(1660, 595, 1744, 860, .03, M['cap'], TOP - .03, r=0)   # shaft
    lamp(1900, 530, 14, 2.3, .4); lamp(2200, 530, 14, 2.3, .4); lamp(190, 410, 10, 2.3, .4); wardrobe(M, 8, 420, 365, 541, 'ivory', 'n', n=5)
    for i in range(3):   # sliding doors in fluted glass: dining side and entrance side
        screen(M, 470 + i * 130, 865, 600 + i * 130, 865, 2.25, True); [blk(470 + i * 130, 864, 600 + i * 130, 868, .025, M['oakl'], h, r=0) for h in (.5, 1.0, 1.5, 2.0)]; [blk(468 + i * 130 + k * 43, 863, 472 + i * 130 + k * 43, 869, 2.25, M['oakl'], r=0) for k in range(4)]
def living(M):
    rug(M, 1080, 90, 1400, 420, 'rugb', 'sandl'); settee(M, 1005, 270, 90, 2.7, 'cream', .95, ('rose', 'greyl', 'char', 'rose')); settee(M, 1230, 75, 0, 1.9, 'cream', .95, ('rose', 'char')); bench(M, 1440, 270, 90, 1.6, 'sage', .5)
    slab(M, 1200, 270, .8, .8, .36, 'white', 'ashg'); slab(M, 1260, 330, .6, .5, .28, 'white', 'ashg'); slab(M, 1255, 215, .45, .45, .44, 'white', 'ashg'); books(M, X(1200), Z(270), .37, 3, 12, seed=2)
    blk(949, 60, 953, 140, TOP - .03, M['ashg'], r=0); slats(M, 949, 20, 949, 130, 'ashg'); [blk(949, y, 953, y + 2, TOP - .05, M['copper'], r=0) for y in (190, 290, 390)]; blk(1640, 150, 1645, 360, TOP - .03, M['ivory'], r=0); tv(M, 1640, 255, -90, 1.7, 'cream', 1.7); [(blk(1639, y - 3, 1643, y + 3, .4, glow('sconce', 2700, 9), 1.3, r=.01), light('POINT', X(1630), Z(y), 1.5, 5, 2700, .08)) for y in (125, 385)]
    # swing between living and dining
    g = group(X(1130), Z(500), 0, 180); box(1.6, .14, .7, M['cream'], 0, .42, 0, r=.06, seg=6, parent=g); box(1.6, .4, .1, M['cream'], 0, .66, -.3, r=.045, seg=5, parent=g); [tube([(sx * .76, sy, .5), (sx * .76, sy, TOP - .05)], .008, M['silver'], g, False) for sx in (-1, 1) for sy in (-.25, .25)]
    disc(.02, 1.5, M['bronze'], X(1000), 0, Z(80)); disc(.13, .02, M['bronze'], X(1000), 0, Z(80)); lathe([(.12, 0), (.2, 0), (.2, .24), (.12, .24)], glow('shade', 2700, 5), X(1000), 1.45, Z(80)); light('POINT', X(1000), Z(80), 1.5, 9, 2700, .1)
    sheers(M, 1010, 16, 1590, 16, 3); sheers(M, 1005, 22, 1595, 22, 9, 'cream', .2); lamp(1280, 240, 70, 2.3, 1.8)
def dining(M):
    tableset(M, 670, 730, 2.5, 1.1, 'white', 'oakl', 'cream', 3); [dchair(M, X(670) + s * 1.5, Z(730), 90 * s * -1 if s > 0 else 90, 'cream') for s in (-1, 1)]
    blk(530, 555, 850, 600, .85, M['sage'], r=.004); [blk(530 + i * 53, 599, 531.5 + i * 53, 601, .8, M['bronze'], r=0) for i in range(1, 6)]; blk(528, 554, 852, 602, .04, M['white'], .85, r=.004); [blk(560, 555, 820, 580, .025, M['oakl'], h, r=.002) for h in (1.3, 1.65)]; strip(560, 560, 820, 560, 2.25); [blk(a, 555, a + 45, 600, 2.25, M['smoke'], r=0) for a in (485, 850)]; [model(f'ceramic_vase_0{1 + i % 4}', X(580 + i * 62), Z(570), .89 if i % 2 else 1.33, 0, .6) for i in range(5)]
    blk(379, 640, 384, 760, TOP - .04, M['ivory'], r=0); slats(M, 384, 640, 384, 660, 'bronze', 5, 1.5, 1); roundm(M, 384, 700, 90, .3, 1.5); blk(384, 650, 415, 750, .05, M['white'], .8, r=.006); lamp(670, 720, 52, 2.3, 1.4)
def entrance(M):
    blk(1090, 855, 1215, 861, 1.9, M['sage'], .2, r=.01); [tube([tuple(at(X(1152 + s * 4), Z(851), .8)), tuple(at(X(1152 + s * 4), Z(851), 1.6))], .012, M['oakl'], None, False) for s in (-1, 1)]; slats(M, 960, 857, 1085, 857, 'ivory', 6, 3, 3); slats(M, 1220, 857, 1390, 857, 'ivory', 6, 3, 3); model('potted_plant_01', X(985), Z(825), 0, 0, 1.3)
    blk(1640, 595, 1646, 860, TOP - .04, M['ivory'], r=0); [blk(1638, 595, 1641, 860, .012, M['black'], h, r=0) for h in (1.1, 1.4)]; blk(1600, 690, 1645, 770, .8, M['sage'], r=.004); blk(1599, 688, 1645, 772, .04, M['white'], .8, r=.004); model('ceramic_vase_02', X(1622), Z(730), .84, 0, .9); branches(M, X(1622), Z(730), 1.1, 6, 7, .6); lamp(1300, 690, 48, 2.3, 1.6); lamp(1550, 720, 18, 2.3, .7)
    lamp(1690, 530, 8, 2.3, .3)
def kitchen(M):
    counter(M, 382, 1015, 1238, 1072, 'ivory', 'gran', 12, 'n'); counter(M, 382, 878, 440, 1010, 'ivory', 'gran', 2, 'e'); blk(720, 1025, 800, 1062, .012, M['black'], .922); blk(940, 1025, 1010, 1060, .008, M['bronze'], .921); spout(M, 975, 1066, .92, 0, -1); blk(1165, 878, 1238, 960, 2.0, M['steel'], r=.02); lamp(800, 950, 40, 2.3, 1.1)
def main(M):
    rug(M, 440, 130, 760, 420, 'greyl', 'char'); vbed(M, 510, 275, 90, 1.9, 2.1, 'taupe', 'cream', 'char', 1.05, True, ('rose', 'rosec')); side(M, 405, 130, 90, 'white'); side(M, 405, 420, 90, 'white'); blk(379, 20, 384, 178, TOP - .03, M['oakl'], r=0); blk(379, 264, 384, 540, TOP - .03, M['oakl'], r=0)
    blk(930, 130, 936, 400, 1.9, M['weave'], .25, r=.03); tv(M, 930, 265, -90, 1.4, 'oakl', 2.0); wardrobe(M, 520, 490, 860, 541, 'weave', 'n', n=6); blk(880, 420, 935, 530, .16, M['oakl'], .66, r=.01); framed(M, 935, 475, -90, .5, 1.1, M['mirror'], 1.45); sheers(M, 430, 16, 890, 16, 40); sheers(M, 425, 22, 895, 22, 44, 'taupe', .16); lamp(660, 270, 58, 2.3, 1.6)
def mainbath(M):
    screen(M, 130, 8, 130, 262); shower(M, 70, 130); vanity(M, 215, 205, 345, 262, 's', 'ivory', 'white', 'tall'); wc(M, 175, 232, 180); [framed(M, a, 8, 0, w, h, M['redc' if w > .4 else 'sage'], 1.5) for a, w, h in ((290, .5, .75), (345, .22, .5))]; lamp(230, 120, 28, 2.3, .9)
def second(M):
    rug(M, 1740, 90, 1990, 350, 'rugb', 'greyl'); vbed(M, 1870, 150, 0, 1.8, 2.05, 'brownv', 'cream', 'rose', 1.05, False, ('char', 'greyl')); side(M, 1745, 50, 0, 'white'); side(M, 1995, 50, 0, 'white'); blk(1770, 440, 1935, 465, .75, M['ashg'], r=.01); blk(1950, 415, 2130, 466, .05, M['ashg'], .73, r=.01); blk(1952, 418, 1956, 464, .73, M['bronze'], r=0); dchair(M, X(2040), Z(385), 0, 'cream'); box(.34, .22, .02, M['tv'], X(2040), .9, Z(445), r=.004); blk(1775, 463, 2130, 468, TOP - .03, M['weave'], r=0)
    model('potted_plant_01', X(2095), Z(60), 0, 0, 1.2); sheers(M, 1720, 16, 2090, 16, 60); sheers(M, 1700, 22, 2110, 22, 64, 'greyl', .2); lamp(1890, 240, 54, 2.3, 1.5)
def dressing(M):
    for r_ in ((2545, 216, 2592, 466), (2230, 418, 2545, 466)): blk(*r_, 2.25, M['ashg'], r=.004)
    for i in range(5): blk(2232 + i * 63, 416, 2293 + i * 63, 419, 2.15, M['smoke'], .06, r=0); strip(2236 + i * 63, 415, 2289 + i * 63, 415, 1.8)
    for i in range(4): blk(2542, 220 + i * 50, 2546, 266 + i * 50, 2.15, M['smoke'], .06, r=0); strip(2541, 224 + i * 50, 2541, 262 + i * 50, 1.8)
    blk(2160, 216, 2330, 258, .14, M['oakl'], .68, r=.01); framed(M, 2245, 216, 0, .5, .95, M['mirror'], 1.4); model('ceramic_vase_04', X(2200), Z(236), .82, 0, .7); branches(M, X(2200), Z(236), .98, 6, 3, .35); lamp(2360, 330, 40, 2.3, 1.1)
def secondbath(M):
    screen(M, 2300, 8, 2300, 200); shower(M, 2220, 100); blk(2150, 8, 2295, 45, .45, M['ashg'], r=.01); wc(M, 2360, 38, 0); vanity(M, 2430, 8, 2560, 62, 'n', 'ashg', 'ashg', 'round'); lamp(2400, 110, 26, 2.3, .8)
def third(M):
    rug(M, 1800, 740, 2130, 1040, 'sandl', 'cream'); vbed(M, 2140, 890, -90, 1.8, 2.05, 'cream', 'cream', 'char', 1.0, False, ('brownv', 'cream')); side(M, 2235, 770, -90, 'white'); side(M, 2235, 1010, -90, 'white'); blk(2248, 720, 2254, 1070, TOP - .03, M['ivory'], r=0); [blk(2246, y, 2249, y + 3, TOP - .05, M['copper'], r=0) for y in (740, 830, 920, 1010)]; wardrobe(M, 1880, 595, 2200, 648, 'ivory', 's', n=6)
    blk(1760, 800, 1805, 1010, .4, M['oakl'], .4, r=.01); [blk(1764, y, 1800, y + 20, .4, M['oakl'], r=.004) for y in (820, 970)]; framed(M, 1760, 905, 90, .95, .75, M['sandl'], 1.55); model('ceramic_vase_02', X(1782), Z(840), .8, 0, .9); blk(1760, 690, 1800, 770, 2.2, M['blackm'], r=.004); blk(1799, 695, 1802, 765, 2.1, M['smoke'], .05, r=0); sheers(M, 1830, 1064, 2210, 1064, 80); sheers(M, 1800, 1058, 2235, 1058, 84, 'brownv', .18); lamp(1990, 850, 56, 2.3, 1.5)
def thirdbath(M):
    screen(M, 2470, 595, 2470, 940, 2.05, True); shower(M, 2535, 780); vanity(M, 2300, 1010, 2440, 1072, 's', 'ivory', 'white', 'tall'); wc(M, 2520, 1040, 180); lamp(2370, 830, 32, 2.3, 1.0)
def powder(M):
    screen(M, 140, 555, 140, 860); shower(M, 70, 640); wc(M, 200, 588, 0); vanity(M, 255, 556, 355, 606, 'n', 'oakl', 'redv', 'round'); roundm(M, 190, 556, 0, .25, 1.5); blk(8, 555, 365, 558, TOP - .02, M['redv'], r=0); lamp(240, 710, 28, 2.3, .9)
PARTS = [living, dining, entrance, kitchen, main, mainbath, second, dressing, secondbath, third, thirdbath, powder]
def full(): plan(W_, D_, FIT); return kit.full(NAME, look, shell, PARTS, 'residence10.py')
if __name__ == '__main__': preview(full, 'residence10.png', W_, D_)
