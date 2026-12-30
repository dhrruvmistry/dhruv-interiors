"""Kitchen and dining, bedroom, bathroom, and the smaller rooms."""
from home import *
import home
def pendant(M, x, z, y=1.72): lathe([(0, 0), (.02, .235), (.028, .235), (.045, .2), (.075, .1), (.105, .012), (.1, .01), (.07, .1), (.04, .19), (.018, .22)], M['brass'], x, y, z); lathe([(0, -.03), (.03, -.015), (.038, .01), (.025, .04), (0, .05)], glow('bulb', 2700, 60), x, y + .04, z, soft=1); tube([tuple(at(x, z, y + .23)), tuple(at(x, z, H))], .002, M['black'], smooth=False); light('POINT', x, z, y - .02, 14, 2700, .05)
def handleless(M, w, h, mat, x, y, z, parent, r=.0025): return box(w - .004, h - .004, .022, mat, x, y, z, r=r, parent=parent)
def tap(M, x, y, z, parent, h=.34, reach=.2): tube([(x, -z, y), (x, -z, y + h * .8), (x, -z - reach * .25, y + h), (x, -z - reach * .8, y + h * .97), (x, -z - reach, y + h * .78)], .011, M['brass'], parent); disc(.024, .012, M['brass'], x, y, z, .003, parent); tube([(x + .024, -z, y + .05), (x + .075, -z, y + .065)], .005, M['brass'], parent, False)
def bottle(M, x, y, z, parent, h=.26, mat=None): lathe([(0, 0), (.034, .002), (.037, .02), (.037, h * .55), (.03, h * .68), (.013, h * .78), (.013, h), (0, h)], mat or plain('btl', '#2c3a22', .08, coat=.5), x, y, z, 48, parent)
def dchair(M, x, z, rot, mat='rust'):
    g = group(x, z, 0, rot); place(cushion(.5, .49, .075, M[mat], .5, 71), 0, .02, .455, parent=g); v, f = [], []; n, k = 36, 7
    for t in (0, 1):
        for i in range(n + 1):
            a = math.pi * (.06 + .88 * i / n); R = .265 - .035 * t; edge = 1 - abs(i / n * 2 - 1) ** 3 * .45
            for j in range(k + 1): v.append((R * math.cos(a), R * math.sin(a) * .98 - .02 + .05 * j / k, .5 + (.32 * edge) * j / k))
    c = (n + 1) * (k + 1); q = lambda i, j: i * (k + 1) + j
    for i in range(n):
        for j in range(k): a = [q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)]; f += [tuple(a), tuple(c + x for x in reversed(a))]
        f += [(q(i, k), q(i + 1, k), c + q(i + 1, k), c + q(i, k)), (q(i + 1, 0), q(i, 0), c + q(i, 0), c + q(i + 1, 0))]
    for i in (0, n): f += [(q(i, j), q(i, j + 1), c + q(i, j + 1), c + q(i, j)) for j in range(k)]
    o = mesh('shellback', v, f, M[mat], True, g); m = o.modifiers.new('b', 'BEVEL'); m.width = .01; m.segments = 4; m.limit_method = 'ANGLE'; m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 1
    for sx in (-1, 1): tube([(sx * .2, -.19, .43), (sx * .225, -.225, 0)], .014, M['walnut'], g, False); tube([(sx * .2, .19, .43), (sx * .235, .26, 0)], .014, M['walnut'], g, False)
    box(.4, .03, .38, M['walnut'], 0, .425, 0, parent=g)
def stool(M, x, z, rot):
    g = group(x, z, 0, rot); disc(.2, .02, M['brass'], bev=.004, parent=g); tube([(0, 0, .02), (0, 0, .62)], .018, M['brass'], g, False); ring(.15, .009, M['brass'], 0, .26, 0, g); tube([(0, 0, .26), (.15, 0, .26)], .007, M['brass'], g, False); lathe([(0, 0), (.15, 0), (.19, .02), (.2, .055), (.185, .085), (.1, .095), (0, .093)], M['rust'], 0, .62, 0, parent=g); tube([(.2 * math.cos(a), .2 * math.sin(a) - .01, .84) for a in [math.pi * i / 10 for i in range(11)]], .034, M['rust'], g)
    for a in (.25, .5, .75): tube([(.18 * math.cos(math.pi * a), .18 * math.sin(math.pi * a), .68), (.2 * math.cos(math.pi * a), .2 * math.sin(math.pi * a) - .01, .84)], .007, M['brass'], g, False)
def setting(M, x, z, rot, parent=None):
    g = group(x, z, .752, rot, parent); lathe([(0, .004), (.09, .004), (.13, .014), (.138, .02), (.13, .018), (.09, .01), (0, .009)], M['ceramic'], parent=g); lathe([(0, .012), (.06, .012), (.088, .03), (.092, .034), (.085, .031), (.055, .018), (0, .017)], M['clay'], parent=g); b = box(.1, .008, .2, M['linen'], -.2, .006, 0, r=.003, parent=g)
    for i in (0, 1): box(.012, .003, .2, M['brass'], .175 + i * .022, .004, 0, r=.0012, parent=g)
    lathe([(0, 0), (.032, 0), (.033, .003), (.005, .008), (.004, .09), (.03, .115), (.041, .15), (.035, .205), (.034, .205), (.039, .15), (.028, .117), (0, .1)], glass('wine', '#fbfdfc'), .15, 0, -.18, 48, g)
def kitchen(M):
    g = group(6.8, -5.15, 0); f, d = M['walnut_v'], .6; run = 3.0; x0 = -2.13; bw = run / 4
    box(run, .1, d - .1, M['black'], x0 + run / 2, .05, -.04, parent=g); box(run - .01, .79, d - .03, M['bronze'], x0 + run / 2, .495, -.02, parent=g)
    for i in range(4):
        X = x0 + bw * (i + .5)
        if i == 1: [handleless(M, bw, .26, f, X, .235 + k * .262, d / 2 - .01, g) for k in range(3)]
        else: handleless(M, bw, .785, f, X, .497, d / 2 - .01, g)
    box(run, .02, .03, M['brass'], x0 + run / 2, .905, d / 2 - .03, r=.001, parent=g); box(run + .02, .03, d + .02, M['stone'], x0 + run / 2, .93, 0, r=.003, parent=g); box(run, .56, .02, M['stone'], x0 + run / 2, 1.225, -d / 2 + .01, r=0, parent=g)
    box(run, .035, .26, M['walnut'], x0 + run / 2, 1.525, -d / 2 + .13, r=.004, parent=g); box(run - .06, .006, .012, glow('strip', 2700, 45), x0 + run / 2, 1.505, -d / 2 + .05, r=0, parent=g); light('AREA', x0 + run / 2, -d / 2 + .12, 1.49, 16, 2800, run - .1, sizey=.05, parent=g)
    r = random.Random(8); X = x0 + .14
    while X < x0 + run - .15:
        k = r.random(); h = 0
        if k < .3: [lathe([(0, 0), (.05, .0), (.08, .03), (.085, .045), (.078, .035), (0, .012)], M['ceramic'], X, 1.543 + i * .017, -d / 2 + .13, parent=g) for i in range(5)]; X += .22
        elif k < .5: lathe([(0, 0), (.05, 0), (.055, .02), (.055, .16), (.05, .165), (0, .165)], M['clay'], X, 1.543, -d / 2 + .13, parent=g); disc(.052, .02, M['walnut'], X, 1.708, -d / 2 + .13, parent=g); X += .15
        elif k < .7: bottle(M, X, 1.543, -d / 2 + .13, g, .28); X += .1
        elif k < .85: [lathe([(0, 0), (.028, 0), (.035, .05), (.036, .09), (.033, .09), (0, .01)], M['ceramic'], X + i * .085, 1.543, -d / 2 + .13, parent=g) for i in range(3)]; X += .32
        else: X += .16
    box(.74, .006, .5, M['black'], x0 + bw * 1.5, .948, 0, r=.002, parent=g); lathe([(0, 0), (.1, 0), (.115, .02), (.118, .12), (.112, .12), (.108, .02), (0, .008)], plain('enamel', '#c9bda9', .25, coat=.6), x0 + bw * 1.3, .952, -.08, parent=g)
    box(.52, .004, .4, M['bronze'], x0 + bw * 3.2, .946, .02, r=.001, parent=g); tap(M, x0 + bw * 3.2, .945, -.2, g)
    box(.36, .025, .5, M['oak'], x0 + bw * 2.35, 1.18, -.235, r=.008, parent=g, rot=(rad(-10), 0, 0)); model('jug_01', x0 + .25, -.05, .945, 30, .8, g) if os.path.exists(os.path.join(ASSETS, 'models', 'jug_01', 'jug_01.gltf')) else None
    tw = 1.26; tx = x0 + run + tw / 2; box(tw, H - .02, d, M['bronze'], tx, H / 2, -.01, parent=g)
    for h, y in ((.66, .43), (.94, 2.38)): handleless(M, tw / 2, h, f, tx - tw / 4, y, d / 2, g)
    for h, y in ((.6, 1.07), (.5, 1.64)): box(tw / 2 - .008, h, .026, plain('ovenglass', '#0a0a0b', .06, coat=1), tx - tw / 4, y, d / 2, r=.004, parent=g); tube([(tx - tw / 4 - .24, -d / 2 - .05, y + h / 2 - .06), (tx - tw / 4 + .24, -d / 2 - .05, y + h / 2 - .06)], .008, M['brass'], g, False)
    handleless(M, tw / 2, 2.75, f, tx + tw / 4, 1.475, d / 2, g); tube([(tx + .06, -d / 2 - .045, .9), (tx + .06, -d / 2 - .045, 1.9)], .009, M['brass'], g, False)
    # island
    g = group(6.75, -2.35); w = 2.7; box(w, .05, 1.0, M['stone'], 0, .925, 0, r=.004, parent=g); [box(.05, .9, 1.0, M['stone'], s * (w / 2 - .025), .45, 0, r=.004, parent=g) for s in (-1, 1)]; box(w - .1, .88, .58, M['bronze'], 0, .46, -.17, parent=g); flutes(w - .1, .88, M['walnut_v'], .045, .02, 0, .46, .122, g); box(w - .14, .006, .012, glow('strip', 2700, 45), 0, .893, .17, r=0, parent=g); light('AREA', 0, .2, .885, 7, 2700, w - .2, sizey=.04, parent=g)
    for i in range(3): handleless(M, (w - .1) / 3, .86, f, (i - 1) * (w - .1) / 3, .47, -.47, g)
    model('wooden_bowl_01', .55, -.1, .95, 0, 1.0, g); r = random.Random(4); lem = plain('lemon', '#d9a92e', .45, bump=.2, bscale=90, sss=.15)
    for i in range(5): a = i * 1.3; o = lathe([(0, -.036), (.012, -.033), (.026, -.018), (.03, 0), (.026, .018), (.012, .033), (0, .037)], lem, .55 + .055 * math.cos(a), 1.02 + (.02 if i == 4 else 0), -.1 + .055 * math.sin(a), 40, g); o.rotation_euler = (r.uniform(0, 3), r.uniform(0, 3), 0)
    box(.44, .022, .28, M['oak'], -.55, .961, .05, r=.008, parent=g).rotation_euler.z = .25; model('ceramic_vase_01', -.95, -.15, .95, 0, 1.0, g); branches(M, 6.75 - .95, -2.5, 1.28, 6, 9, .7)
    for x in (-.8, 0, .8): stool(M, 6.75 + x, -1.6, 0)
    for x in (-.8, 0, .8): pendant(M, 6.75 + x, -2.3)
    # dining
    cx, cz = 6.9, 2.5; box(2.9, .012, 3.7, M['rugbase'], cx, .006, cz, r=.003); pile(2.88, 3.68, M['rug'], cx, cz, .01, density=26000, seed=5)
    L, D, k = 2.5, 1.08, 40; pts = [((D / 2) * math.copysign(abs(math.cos(a)) ** .62, math.cos(a)), (L / 2) * math.copysign(abs(math.sin(a)) ** .62, math.sin(a))) for a in [i / 96 * 2 * math.pi for i in range(96)]]
    o = mesh('top', [(x, y, z) for z in (.71, .752) for x, y in pts], [tuple(reversed(range(96))), tuple(range(96, 192))] + [(i, (i + 1) % 96, 96 + (i + 1) % 96, 96 + i) for i in range(96)], M['walnut'], True); o.location = at(cx, cz); m = o.modifiers.new('b', 'BEVEL'); m.width = .014; m.segments = 5; m.limit_method = 'ANGLE'; m.harden_normals = True
    for s in (-1, 1): disc(.26, .71, M['stone'], cx, 0, cz + s * .62, .01)
    for s in (-1, 1):
        for i in (-1, 0, 1): dchair(M, cx + s * .82, cz + i * .72, 90 * -s if s < 0 else -90); setting(M, cx + s * .34, cz + i * .72, 90 if s > 0 else -90)
    model('ceramic_vase_04', cx, cz + .15, .752, 40, .9); branches(M, cx, cz + .15, 1.04, 6, 21, .6)
    box(.05, .045, 1.7, M['brass'], cx, 1.78, cz, r=.02); box(.026, .008, 1.64, glow('strip', 2700, 45), cx, 1.756, cz, r=0); [tube([tuple(at(cx, cz + s * .65, 1.8)), tuple(at(cx, cz + s * .65, H))], .002, M['black'], smooth=False) for s in (-1, 1)]; light('AREA', cx, cz, 1.745, 30, 2700, .06, sizey=1.6)
    curtain(1.0, H - .002, M['sheer'], 8.35, 5.28, folds=8, seed=5)
    model('modern_wooden_cabinet', 3.0, -1.55); art(M, 3.0, -1.82, 1.5, 1.05, 1.7, 3); model('ceramic_vase_02', 2.35, -1.55, .69, 0, 1.0); books(M, 3.5, -1.55, .69, 4, 6, seed=6)
    for x, z, w in ((5.6, .3, 16), (7.6, .3, 16), (5.4, -4.3, 14), (7.4, -4.3, 14), (6.9, 4.6, 12), (3.0, -.7, 22)): downlight(M, x, z, (x, z if x != 3 else -1.8, 0 if x != 3 else 1.5), w)
def art(M, x, z, w, h, y, seed=1, rot=0):
    g = group(x, z, 0, rot); name = f'art{seed}'; m, n, l, b = __import__('lib')._new(name); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (seed * 3.1, 0, seed * 1.7); mp.inputs['Scale'].default_value = (1.1, 1, 2.0); l.new(tc.outputs['Object'], mp.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.15; t.inputs['Detail'].default_value = 1.2; t.inputs['Distortion'].default_value = .5; l.new(mp.outputs[0], t.inputs['Vector']); r = home._ramp(n, l, t.outputs[0], [(0, '#22262a'), (.4, '#8a4227'), (.47, '#c9a77c'), (.53, '#e9e0d0'), (.62, '#5d6049')]); r.color_ramp.interpolation = 'CONSTANT'; l.new(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85; c = n.new('ShaderNodeTexNoise'); c.inputs['Scale'].default_value = 60; l.new(tc.outputs['Object'], c.inputs['Vector']); bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; bp.inputs['Distance'].default_value = .004; l.new(c.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    for s in (-1, 1): box(.022, h + .044, .045, M['oak'], s * (w / 2 + .011), y, .023, r=.002, parent=g); box(w, .022, .045, M['oak'], 0, y + s * (h / 2 + .011), .023, r=.002, parent=g)
    box(w, h, .02, m, 0, y, .02, r=0, parent=g)
def bed(M, x, z, rot, w=1.8, throw='rust', head=True):
    g = group(x, z, 0, rot); l = 2.1; f = M['boucle']; box(w - .2, .08, l - .25, M['black'], 0, .04, 0, parent=g); base = box(w + .16, .22, l + .1, f, 0, .19, 0, r=.07, seg=8, parent=g)
    if head: box(w + .16, .95, .14, f, 0, .56, -l / 2 - .08, r=.065, seg=8, parent=g)
    mt = box(w, .24, l - .02, M['linen'], 0, .42, 0, r=.07, seg=8, parent=g); bpy.context.view_layer.update()
    for s in (-1, 1): place(cushion(w * .46, .5, .17, M['linen'], 1.0, 30), s * w * .25, -l / 2 + .2, .74, 58, s * 2, 0, g); place(cushion(w * .43, .44, .15, M['sand'], 1.05, 31), s * w * .235, -l / 2 + .4, .73, 52, -s * 3, s * 3, g)
    place(cushion(.62, .3, .12, M[throw], 1.2, 33), .04, -l / 2 + .6, .67, 48, 3, 0, g)
    c = math.cos(rad(rot)); s_ = math.sin(rad(rot)); W = lambda lx, lz: (x + lx * c + lz * s_, z - lx * s_ + lz * c)
    a = W(0, .28); d1 = drape(w + .62, 1.62, [base, mt], M['linen'], *a, .72, rot, 50, 90, 7, .022); b_ = W(0, .62); drape(w + .5, .68, [base, mt, d1], M[throw], *b_, .8, rot, 50, 84, 9, .009)
def nightstand(M, x, z, rot):
    g = group(x, z, 0, rot); box(.54, .36, .42, M['walnut'], 0, .33, 0, r=.02, parent=g); box(.5, .004, .01, M['black'], 0, .34, .209, r=0, parent=g); disc(.13, .15, M['bronze'], parent=g); books(M, -.1, .02, .51, 2, 10, g, 5); lathe([(0, 0), (.03, 0), (.036, .04), (.035, .085), (.032, .085), (0, .01)], M['ceramic'], .15, .51, .06, parent=g)
def globe(M, x, z, y=1.32): lathe([(0, -.1), (.05, -.087), (.087, -.05), (.1, 0), (.087, .05), (.05, .087), (0, .1)], glow('globe', 2700, 7), x, y, z, soft=2); disc(.022, .05, M['brass'], x, y + .09, z); tube([tuple(at(x, z, y + .13)), tuple(at(x, z, H))], .002, M['black'], smooth=False); light('POINT', x, z, y, 9, 2700, .1)
def bedroom(M):
    g = group(-4.07, 2.4, 0, -90); w = 5.3; n = 10
    for i in range(n): box(w / n - .008, 1.32, .09, M['sand'], -w / 2 + w / n * (i + .5), .68, .045, r=.035, seg=6, parent=g)
    box(w, .03, .14, M['walnut'], 0, 1.36, .07, r=.004, parent=g); box(w - .1, .006, .012, glow('strip', 2700, 45), 0, 1.382, .03, r=0, parent=g); light('AREA', 0, .06, 1.4, 10, 2700, w - .2, to=None, sizey=.04, parent=g).rotation_euler = (math.pi, 0, 0)
    box(3.5, .012, 3.6, M['rugbase'], -6.45, .006, 2.4, r=.003); pile(3.48, 3.58, M['rug'], -6.45, 2.4, .01, density=24000, seed=9)
    bed(M, -5.3, 2.4, -90, 1.8, head=False); nightstand(M, -4.42, 1.05, -90); nightstand(M, -4.42, 3.75, -90); globe(M, -4.45, 1.05); globe(M, -4.45, 3.75)
    b = group(-6.85, 2.4, 0, -90); box(1.55, .13, .44, M['boucle_o'], 0, .41, 0, r=.055, seg=8, parent=b); [box(.05, .35, .4, M['walnut'], s * .55, .175, 0, r=.005, parent=b) for s in (-1, 1)]; books(M, .4, 0, .475, 2, 14, b, 3)
    model('modern_arm_chair_01', -8.05, 4.45, 0, 140, .92); model('potted_plant_01', -4.65, 4.95, 0, 40, 1.0); curtain(1.5, H - .002, M['sheer'], -8.15, 5.28, folds=12, seed=7); curtain(1.0, H - .002, M['sheer'], -4.65, 5.28, folds=8, seed=8); art(M, -7.6, -.92, .8, 1.1, 1.6, 8)
    for x, z in ((-7.9, .5), (-7.9, 4.2), (-6, .4)): downlight(M, x, z, (x, z, 0), 11)
def bathroom(M):
    x, z = -8.1, -3.1; N = 96; prof = [(0, .13), (.55, .13), (.72, .16), (.83, .26), (.9, .42), (.955, .56), (.985, .585), (1.0, .575), (.985, .5), (.92, .3), (.84, .1), (.78, .02), (.7, 0), (0, 0)]
    v = [(r * .43 * math.cos(a) , r * .88 * math.sin(a), h + (.06 * abs(math.sin(a)) ** 3 * (h / .585) ** 2 if h > .3 else 0)) for a in [i / N * 2 * math.pi for i in range(N)] for r, h in prof]; k = len(prof)
    o = mesh('tub', v, [(i * k + j, i * k + j + 1, ((i + 1) % N) * k + j + 1, ((i + 1) % N) * k + j) for i in range(N) for j in range(k - 1)], plain('stoneresin', '#efeae1', .32, coat=.25)); o.location = at(x, z); m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 1
    tube([tuple(at(x + .52, z + .1, .02)), tuple(at(x + .52, z + .1, .95)), tuple(at(x + .47, z + .1, 1.06)), tuple(at(x + .3, z + .1, 1.05)), tuple(at(x + .24, z + .1, .94))], .014, M['brass']); disc(.045, .012, M['brass'], x + .52, .002, z + .1); box(1.0, .022, .2, M['oak'], x, .632, z - .35, r=.005); lathe([(0, 0), (.03, 0), (.035, .01), (.035, .07), (.032, .07), (0, .06)], M['ceramic'], x + .1, .643, z - .35); d = place(cushion(.3, .2, .05, M['linen'], .5, 55), x - .2, z - .35, .67)
    g = group(-6.95, -5.42, 0); w = 2.2; [handleless(M, w / 2, .4, M['walnut'], s * w / 4, .62, .5, g, .004) for s in (-1, 1)]; box(w - .01, .39, .48, M['bronze'], 0, .62, .25, parent=g); box(w + .02, .05, .54, M['stone'], 0, .85, .27, r=.004, parent=g); box(w - .2, .006, .012, glow('strip', 2700, 45), 0, .412, .2, r=0, parent=g); light('AREA', 0, .25, .4, 7, 2700, w - .3, sizey=.05, parent=g)
    for s in (-1, 1): b = lathe([(0, .015), (.13, .015), (.185, .08), (.205, .125), (.215, .125), (.2, .07), (.15, 0), (0, 0)], M['stone'], s * .55, .875, .27, parent=g); tap(M, s * .55, .875, .06, g, .24, .15)
    lathe([(0, 0), (.032, 0), (.034, .01), (.034, .12), (.012, .13), (.012, .16), (0, .16)], plain('amber', '#6b3714', .1, coat=.6), 0, .875, .2, parent=g); lathe([(0, 0), (.032, 0), (.034, .01), (.034, .1), (.012, .11), (.012, .14), (0, .14)], M['ceramic'], .1, .875, .17, parent=g); model('potted_plant_04', -.98, .22, .875, 0, .8, g)
    for r_, y, mt, t in ((.0, 0, glow('mirrorglow', 2900, 6), .03), (.02, 0, plain('mirror', '#e8ecec', .02, 1, var=.01), .045)):
        a, b = 1.0 - r_, .46 - r_; pts = [(a * math.copysign(abs(math.cos(q)) ** .55, math.cos(q)), b * math.copysign(abs(math.sin(q)) ** .8, math.sin(q))) for q in [i / 128 * 2 * math.pi for i in range(128)]]; mesh('mirror', [(px, -t, py) for px, py in pts], [tuple(range(128))], mt, False, g).location = (0, 0, 1.68)
    light('AREA', 0, .02, 1.68, 10, 2900, 2.0, (0, 0, 0), sizey=.9, parent=g).rotation_euler = (rad(90), 0, math.pi)
    g = group(-5.72, -4.4, 0, -90); [tube([(s * .26, -.3, 0), (s * .26, -.03, 1.95)], .016, M['walnut'], g, False) for s in (-1, 1)]; [tube([(-.26, -.3 + .27 * t, 1.95 * t), (.26, -.3 + .27 * t, 1.95 * t)], .011, M['walnut'], g, False) for t in (.2, .4, .6, .8, .95)]
    for y, t, h, mt in ((1.56, .8, .62, 'linen'), (1.17, .6, .5, 'sand')):
        zr = .3 - .27 * t   # the front falls along the ladder, the back hangs straight
        box(.4, h, .016, M[mt], 0, y - h / 2 + .02, zr + h * .5 * .138 + .03, r=.007, parent=g, rot=(rad(-7.9), 0, 0)); box(.4, h * .75, .014, M[mt], 0, y - h * .375 + .02, zr - .022, r=.006, parent=g)
        box(.4, .03, .055, M[mt], 0, y + .012, .3 - .27 * t, r=.014, parent=g)
    disc(.18, .44, M['oak'], -7.2, 0, -3.15, .012); model('potted_plant_02', -8.45, -1.55, 0, 0, .95); box(.62, .022, .9, M['sand'], -7.0, .012, -4.35, r=.01).rotation_euler.z = math.pi / 2
    lathe([(0, 0), (.04, 0), (.042, .05), (.042, .09), (.038, .09), (.036, .055), (0, .05)], M['clay'], -7.24, .44, -3.12); books(M, -7.15, -3.2, .44, 1, 30, seed=2)
    for px, pz, w in ((-8.1, -3.1, 12), (-6.9, -4.6, 9), (-6.6, -2.0, 9)): downlight(M, px, pz, (px, pz, 0), w)
def others(M):
    for x, w in ((-2.2, 1.5), (3.35, 1.35)): bed(M, x, -4.35, 0, w, 'olive' if x < 0 else 'rust')
    nightstand(M, -3.35, -5.2, 0); nightstand(M, -1.05, -5.2, 0); nightstand(M, 2.3, -5.2, 0); globe(M, -3.35, -5.2); globe(M, 2.3, -5.2)
    box(1.4, .04, .6, M['walnut'], 2.6, .74, -2.32, r=.005); [box(.04, .72, .55, M['walnut'], 2.6 + s * .64, .36, -2.32, r=.004) for s in (-1, 1)]; dchair(M, 2.6, -2.85, 0, 'sand'); art(M, -.47, -4.7, .7, .9, 1.6, 5, -90)
    g = group(-4.35, -3.3, 0, -90); [handleless(M, .55, 2.7, M['walnut_v'], -1.93 + i * .55, 1.38, .3, g) for i in range(8)]; box(4.38, H - .05, .58, M['bronze'], 0, H / 2, 0, parent=g)
    box(1.1, 2.3, .05, M['walnut_v'], .5, 1.15, -5.4, r=.003); tube([tuple(at(.9, -5.33, .7)), tuple(at(.9, -5.33, 1.5))], .01, M['brass'], smooth=False); box(.9, .012, 2.5, M['sand'], .5, .01, -3.7, r=.004)
    for x, z in ((-2.2, -3.3), (3, -3.4), (.5, -3.7), (-4.9, -3.2)): downlight(M, x, z, (x, z, 0), 16)

def full(piles=True):
    """The whole furnished home as one collection, cached so cloth is only simulated once."""
    name = 'HOME_FULL' if piles else 'HOME_LITE'; cache = os.path.join(WORK, name + '.blend'); newest = max(os.path.getmtime(os.path.join(HERE, f)) for f in ('lib.py', 'home.py', 'rooms.py')); lib = __import__('lib')
    if os.path.exists(cache) and os.path.getmtime(cache) > newest:
        with bpy.data.libraries.load(cache, link=False) as (a, b): b.collections = [name]
        return bpy.data.collections[name]
    lib.NOPILE = not piles; M = home.mats(); shell(M); living(M); kitchen(M); bedroom(M); bathroom(M); others(M); c = bpy.data.collections.new(name); root = bpy.context.scene.collection
    for o in list(root.objects): root.objects.unlink(o); c.objects.link(o)
    bpy.data.libraries.write(cache, {c}, fake_user=True); return c
