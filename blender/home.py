"""The sample home: shell and furnished rooms. Same plan as the website (18 x 11 m)."""
from lib import *
H = 2.9
def mats():
    M = {}
    M['floor'] = scan('floor', 'herringbone_parquet', 2.2, '#e3cdb0', .3, rough=2.1, bright=1.0, sat=.42, nor=.6); M['floor'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .22
    M['walnut'] = scan('walnut', 'walnut_veneer', 1.6, '#d9b490', .3, rough=1, bright=.8, nor=.4, axis=(0, 0, 0)); M['walnut_v'] = scan('walnut_v', 'walnut_veneer', 1.6, '#d9b490', .3, rough=1, bright=.78, nor=.4, axis=(rad(90), 0, 0))
    M['oak'] = scan('oak', 'oak_veneer_01', 1.4, '#e8d3b5', .3, rough=1, bright=.95, sat=.75, nor=.4)
    M['wall'] = plain('wall', '#e4dccf', .92, bump=.12, bscale=14, var=.05); M['ceiling'] = plain('ceiling', '#efeae1', .95, var=.03)
    M['plaster'] = scan('plaster', 'white_plaster_02', 2.4, '#cdbfa9', 1, keep_color=False, nor=1.4)
    M['boucle'] = boucle('boucle', '#dcd2c2'); M['linen'] = scan('linen', 'rough_linen', .5, '#ece4d6', keep_color=False, sheen=.2); M['rust'] = scan('rust', 'rough_linen', .45, '#8a4227', keep_color=False, sheen=.35); M['sand'] = scan('sand', 'rough_linen', .5, '#b79f80', keep_color=False, sheen=.25); M['olive'] = scan('olive', 'rough_linen', .45, '#5d5f44', keep_color=False, sheen=.3)
    M['boucle_o'] = boucle('boucle_o', '#5f6349', '#474a36'); M['rug'] = plain('rugf', '#f2ebdf', .95, sheen=.2); M['rugbase'] = plain('rugbase', '#a99a83', 1)
    M['stone'] = travertine(); M['marble'] = marble(); M['brass'] = plain('brass', '#c79a56', .24, 1, var=.09); M['bronze'] = plain('bronze', '#2a221b', .38, .85, var=.08); M['black'] = plain('black', '#100f0e', .3, var=.1)
    M['ceramic'] = plain('ceramic', '#e9e3d8', .35, coat=.3, bump=.15, bscale=22); M['clay'] = plain('clay', '#a4583a', .75, bump=.25, bscale=30); M['paper'] = plain('paper', '#efe9dd', .85); M['sheer'] = sheer(); M['glass'] = glass()
    return M
def _ramp(n, l, src, stops):
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) > 1: e.remove(e[0])
    e[0].position, e[0].color = stops[0][0], hexc(stops[0][1])
    for p, c in stops[1:]: q = e.new(p); q.color = hexc(c)
    l.new(src, r.inputs[0]); return r
def boucle(name, color, deep='#b9ae9d'):
    m, n, l, b = __import__('lib')._new(name); tc = n.new('ShaderNodeTexCoord'); v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 170; v.inputs['Randomness'].default_value = 1; w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 60; w.inputs['Detail'].default_value = 4; l.new(tc.outputs['Object'], w.inputs['Vector']); a = n.new('ShaderNodeMix'); a.data_type = 'VECTOR'; a.inputs[0].default_value = .035; l.new(tc.outputs['Object'], a.inputs[4]); l.new(w.outputs[1], a.inputs[5]); l.new(a.outputs[1], v.inputs['Vector'])
    r = _ramp(n, l, v.outputs['Distance'], [(0, color), (.45, color), (.95, deep)]); l.new(r.outputs[0], b.inputs['Base Color']); bp = n.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .85; bp.inputs['Distance'].default_value = .008; l.new(v.outputs['Distance'], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = 1; b.inputs['Sheen Weight'].default_value = .3; return m
def travertine():
    m, n, l, b = __import__('lib')._new('travertine'); tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.7, .7, 5); l.new(tc.outputs['Object'], mp.inputs[0])
    a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 2.2; a.inputs['Detail'].default_value = 12; a.inputs['Distortion'].default_value = .6; l.new(mp.outputs[0], a.inputs['Vector']); r = _ramp(n, l, a.outputs[0], [(.3, '#a88f70'), (.45, '#cbb698'), (.58, '#ddcdb4'), (.75, '#c3aa88')]); l.new(r.outputs[0], b.inputs['Base Color'])
    p = n.new('ShaderNodeTexNoise'); p.inputs['Scale'].default_value = 24; p.inputs['Detail'].default_value = 5; l.new(mp.outputs[0], p.inputs['Vector']); q = _ramp(n, l, p.outputs[0], [(.3, '#000000'), (.38, '#ffffff')]); bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .003; l.new(q.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .42; return m
def marble():
    m, n, l, b = __import__('lib')._new('marble'); tc = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 1.1; w.inputs['Detail'].default_value = 14; w.inputs['Distortion'].default_value = 1.8; l.new(tc.outputs['Object'], w.inputs['Vector'])
    s = n.new('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.inputs[1].default_value = .5; l.new(w.outputs[0], s.inputs[0]); a = n.new('ShaderNodeMath'); a.operation = 'ABSOLUTE'; l.new(s.outputs[0], a.inputs[0]); r = _ramp(n, l, a.outputs[0], [(0, '#8b7b68'), (.008, '#b9aa95'), (.03, '#e6dfd2'), (.2, '#efeae0')]); l.new(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .16; return m

def wall(M, x1, z1, x2, z2, door=None, mat=None, t=.14):
    ax = z1 == z2; s, e, c = (x1, x2, z1) if ax else (z1, z2, x1); mat = mat or M['wall']
    def seg(a, b, y0, y1, mt=mat, th=t):
        if b - a > .01: box(b - a if ax else th, y1 - y0, th if ax else b - a, mt, (a + b) / 2 if ax else c, (y0 + y1) / 2, c if ax else (a + b) / 2, r=.002)
    if door: seg(s, door[0], 0, H); seg(door[1], e, 0, H); seg(door[0], door[1], 2.35, H); [seg(k - .02, k + .02, 0, 2.35, M['walnut_v'], t + .03) for k in door]; seg(door[0] - .02, door[1] + .02, 2.33, 2.37, M['walnut_v'], t + .03)
    else: seg(s, e, 0, H)
def glazing(M, x1, z1, x2, z2, n):
    ax = z1 == z2; L = (x2 - x1) if ax else (z2 - z1); cx, cz = (x1 + x2) / 2, (z1 + z2) / 2
    for i in range(n + 1): o = -L / 2 + i * L / n; box(.05 if ax else .11, H, .11 if ax else .05, M['bronze'], cx + (o if ax else 0), H / 2, cz + (0 if ax else o), r=.004)
    for y, h in ((.04, .08), (H - .03, .06)): box(L if ax else .12, h, .12 if ax else L, M['bronze'], cx, y, cz, r=.004)
    g = box(L if ax else .01, H, .01 if ax else L, M['glass'], cx, H / 2, cz, r=0)
def shell(M, ceiling=True):
    box(18.4, .3, 11.4, M['bronze'], 0, -.17, 0)
    box(18, .02, 11, M['floor'], 0, -.01, 0, r=0); box(3.4, .024, 4.5, M['marble'], -7.3, -.01, -3.25, r=0); box(1.8, .024, 3.6, M['marble'], .5, -.01, -3.7, r=0)
    for w in [(-9, -5.5, 9, -5.5), (-9, -5.5, -9, -4.9), (9, -5.5, 9, -1), (-4, -5.5, -4, 5.5, (-.9, .05)), (-9, -1, -4, -1, (-5.35, -4.4)), (-5.6, -5.5, -5.6, -1, (-3.5, -2.6)), (-4, -1.9, -.4, -1.9), (1.4, -1.9, 4.6, -1.9), (-.4, -5.5, -.4, -1.9, (-3, -2.1)), (1.4, -5.5, 1.4, -1.9, (-3, -2.1)), (4.6, -5.5, 4.6, -1.9)]: wall(M, *w[:4], door=w[4] if len(w) > 4 else None)
    glazing(M, -9, 5.5, 9, 5.5, 8); glazing(M, -9, -4.9, -9, 5.5, 5); glazing(M, 9, -1, 9, 5.5, 3)
    if ceiling: box(18.3, .1, 11.3, M['ceiling'], 0, H + .05, 0, r=0).name = 'CEIL'

def books(M, x, z, y, n=3, turn=0, parent=None, seed=0):
    r = random.Random(seed); g = group(x, z, y, turn, parent); h = 0; cs = ['#d8cdbb', '#2b2622', '#8a4227', '#6b6a55', '#b99d78', '#e7e0d3']
    for i in range(n):
        w, d, t = r.uniform(.25, .33), r.uniform(.19, .25), r.uniform(.018, .04); c = plain('bk' + str((i + seed) % 6), cs[(i + seed) % 6], .55, bump=.05); k = group(0, 0, h, r.uniform(-9, 9), g)
        box(w, .003, d, c, 0, .0015, 0, r=.001, parent=k); box(w, .003, d, c, 0, t - .0015, 0, r=.001, parent=k); box(.003, t, d, c, -w / 2, t / 2, 0, r=.001, parent=k); box(w - .012, t - .006, d - .012, M['paper'], .002, t / 2, 0, r=.001, parent=k); h += t
    return h
def sofa(M, x, z, rot, w=3.2, mat=None, throw=True):
    g = group(x, z, 0, rot); f = mat or M['boucle']; d = 1.05; iw = w - .44; n = 3; sw = iw / n
    box(w - .16, .09, d - .16, M['black'], 0, .045, 0, parent=g)
    b = box(w, .2, d, f, 0, .19, 0, r=.07, seg=8, parent=g); bk = box(w, .56, .24, f, 0, .47, -d / 2 + .12, r=.1, seg=10, parent=g); col = [b, bk]
    for s in (-1, 1): col.append(box(.23, .42, d, f, s * (w / 2 - .115), .4, 0, r=.1, seg=10, parent=g))
    for i in range(n):
        X = -iw / 2 + sw * (i + .5); c = place(cushion(sw - .01, .8, .17, f, .55, i), X, .1, .385, parent=g); col.append(c); place(cushion(sw - .03, .47, .17, f, .9, 10 + i), X, -.27, .69, 77, (-1, 1.5, .5)[i], 0, g)
    for X, m, s, t, rr in ((-iw / 2 + .22, 'rust', .5, 8, 14), (-iw / 2 + .55, 'linen', .46, -10, -6), (iw / 2 - .26, 'sand', .52, -12, -10)): place(cushion(s, s, .12, M[m], 1.5, int(s * 100)), X, -.05, .7, 66, t, rr, g)
    bpy.context.view_layer.update(); return g, col
def ottoman(M, x, z): lathe([(0, .02), (.3, .02), (.34, .05), (.375, .13), (.38, .2), (.37, .28), (.33, .345), (.26, .365), (.12, .372), (0, .373)], M['boucle_o'], x, 0, z, soft=2); lathe([(.372, .2), (.384, .195), (.384, .205), (.372, .2)], M['olive'], x, 0, z)
def round_table(M, x, z, r, h, mat, leg): disc(r, .045, mat, x, h - .045, z, .014); disc(r * .52, h - .045, leg, x, 0, z, .008)
def arclamp(M, x, z, rot):
    g = group(x, z, 0, rot); disc(.2, .045, M['marble'], bev=.01, parent=g); tube([(0, 0, .04), (0, 0, 1.3), (.16, 0, 1.95), (.7, 0, 2.28), (1.2, 0, 2.12), (1.36, 0, 1.86)], .012, M['brass'], g)
    sh = lathe([(.02, .2), (.09, .185), (.16, .13), (.2, .04), (.205, 0), (.2, 0), (.155, .125), (.088, .178), (.02, .192)], M['brass'], 1.36, 1.7, 0, parent=g, soft=2); lathe([(0, -.045), (.03, -.035), (.045, 0), (.03, .035), (0, .045)], glow('bulb', 2700, 60), 1.36, 1.76, 0, parent=g); light('SPOT', 1.36, 0, 1.75, 70, 2700, .05, angle=140, blend=.8, parent=g); return g
def living(M):
    # feature wall: fluted walnut either side of a travertine block with a recessed shelf
    g = group(-3.93, 2.3, 0, 90)
    for s in (-1, 1): flutes(1.72, H, M['walnut_v'], .045, .02, s * 1.98, H / 2, .01, g)
    box(2.24, .62, .22, M['stone'], 0, .31, .11, r=.006, parent=g); box(2.24, H - 1.42, .22, M['stone'], 0, 1.42 + (H - 1.42) / 2, .11, r=.006, parent=g)
    for s in (-1, 1): box(.22, .8, .22, M['stone'], s * 1.01, 1.02, .11, r=.004, parent=g)
    box(1.8, .8, .02, M['bronze'], 0, 1.02, .012, parent=g); box(1.78, .008, .012, glow('strip', 2700, 45), 0, 1.405, .04, r=0, parent=g); light('AREA', 0, .1, 1.38, 9, 2700, 1.7, sizey=.04, parent=g)
    box(5.55, .16, .46, M['walnut'], 0, .33, .25, r=.006, parent=g); box(5.4, .006, .014, glow('strip', 2700, 45), 0, .245, .08, r=0, parent=g); light('AREA', 0, .2, .235, 14, 2700, 5.3, sizey=.05, parent=g)
    lathe([(0, 0), (.06, 0), (.11, .06), (.115, .12), (.07, .21), (.03, .25), (.034, .29), (.028, .29), (.024, .25), (0, .24)], M['ceramic'], -.55, .62, .13, parent=g); lathe([(0, 0), (.05, 0), (.075, .05), (.06, .13), (.025, .16), (.03, .18), (0, .17)], M['clay'], -.33, .62, .13, parent=g); books(M, .35, .12, .62, 3, 4, g, 2); model('marble_bust_01', .72, .12, .62, 18, .8, g)
    books(M, -2.1, .27, .41, 4, 8, g, 4); model('ceramic_vase_03', 2.2, .25, .41, 0, 1, g); model('wooden_bowl_01', 1.75, .27, .41, 40, .8, g)
    # seating
    box(3.7, .012, 3.0, M['rugbase'], -.35, .006, 2.6, r=.003); pile(3.68, 2.98, M['rug'], -.35, 2.6, .01, density=34000)
    sg, col = sofa(M, 1.75, 2.45, -90, 3.3); drape(.62, 1.5, [col[2], col[3], col[0], col[1], col[4]], M['rust'], 1.62, 1.12, .82, 0, 60); ottoman(M, -1.75, 1.5)
    round_table(M, -.55, 2.25, .5, .34, M['stone'], M['stone']); round_table(M, -.12, 3.0, .33, .46, M['walnut'], M['bronze'])
    books(M, -.66, 2.12, .34, 3, 12, seed=0); lathe([(0, 0), (.09, 0), (.15, .035), (.17, .07), (.165, .07), (.14, .04), (0, .012)], M['clay'], -.32, .34, 2.42)
    model('ceramic_vase_02', -.12, 3.0, .46, 0, .75); branches(M, -.12, 3.0, .66)
    model('mid_century_lounge_chair', -1.75, 4.45, 0, 160, .86); model('modern_arm_chair_01', -.35, 4.75, 0, 190, .92)
    model('potted_plant_01', -3.3, 4.75, 0, 0, 1.25)
    arclamp(M, 2.62, 3.7, 188)
    # sheers drawn back at the glass
    curtain(1.5, H - .002, M['sheer'], -3.1, 5.28, folds=12, seed=1); curtain(1.1, H - .002, M['sheer'], 4.0, 5.28, folds=9, seed=2); box(18, .03, .06, M['bronze'], 0, H - .015, 5.28, r=.002)
    # brass ring light
    ring(.62, .011, M['brass'], -.55, 2.2, 2.45); ring(.62, .006, glow('ringglow', 2800, 30), -.55, 2.187, 2.45)
    for i in range(3): a = i * 2.094; tube([(-.55 + .62 * math.cos(a), -2.45 + .62 * math.sin(a), 2.2), (-.55, -2.45, H)], .0018, M['black'], smooth=False)
    light('AREA', -.55, 2.45, 2.15, 22, 2800, 1.1)
    for x, z, tx in ((-3.1, .6, -3.95), (-3.1, 2.3, -3.95), (-3.1, 4.0, -3.95)): downlight(M, x, z, (tx, z, .9), 26)
    for x, z in ((1.75, 1.5), (1.75, 3.5), (3.4, .5)): downlight(M, x, z, (x, z, 0), 16)
def downlight(M, x, z, to, w): disc(.042, .012, glow('dl', 2700, 25), x, H - .009, z, .002).name = 'CEIL'; ring(.05, .006, M['bronze'], x, H - .002, z).name = 'CEIL'; light('SPOT', x, z, H - .03, w, 2700, .03, to, 52, .75)
def branches(M, x, z, y, n=7, seed=3, h=.75):
    r = random.Random(seed); bark = plain('bark', '#5b4632', .85, bump=.3); leaf = plain('leaf', '#6d7350', .6, sss=.1); g = group(x, z, y); v, f = [], []
    for i in range(n):
        a = r.uniform(0, 6.28); lean = r.uniform(.12, .5); p = Vector((0, 0, -.12)); pts = [tuple(p)]
        for k in range(1, 6): t = k / 5; p = Vector((math.cos(a) * lean * t ** 1.5 + r.uniform(-.02, .02), math.sin(a) * lean * t ** 1.5 + r.uniform(-.02, .02), h * r.uniform(.9, 1.1) * t)); pts.append(tuple(p))
        tube(pts, .0022, bark, g)
        for k in range(26):
            t = r.uniform(.3, 1); j = min(4, int(t * 5)); q = Vector(pts[j]).lerp(Vector(pts[j + 1]), t * 5 - j); d = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.1, .9))).normalized(); s = d.cross(Vector((r.uniform(-1, 1), r.uniform(-1, 1), 1))).normalized(); L = r.uniform(.03, .055); up = d.cross(s) * .004; b = len(v)
            v += [q, q + d * L * .35 + s * L * .2 + up, q + d * L * .7 + s * L * .16 + up, q + d * L, q + d * L * .7 - s * L * .16 + up, q + d * L * .35 - s * L * .2 + up]; f += [(b, b + 1, b + 2, b + 3), (b, b + 3, b + 4, b + 5)]
    mesh('leaves', v, f, leaf, True, g)
