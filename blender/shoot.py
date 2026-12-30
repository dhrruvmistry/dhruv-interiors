"""blender -b -P shoot.py -- SHOT [WIDTH HEIGHT SPP]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; import home, rooms
a = sys.argv[sys.argv.index('--') + 1:]; shot = a[0]; W, HH, N = (int(v) for v in (a[1:4] if len(a) > 3 else (960, 600, 64))); t = time.time(); reset()
if shot in ('building', 'top'): import tower; tower.main(W, HH, N, [shot]); sys.exit()
bpy.context.scene.collection.children.link(rooms.full(True)); tall = HH > W
SHOTS = {
 'kitchen': dict(build=[rooms.kitchen], pos=(5.35, 4.9, 1.3), look=(6.95, -5, 1.0), lens=23, focus=(6.7, -1.8, 1), ev=.6, sky=dict(strength=1.5, camera_strength=.5, turn=-18)),
 'bedroom': dict(build=[rooms.bedroom], pos=(-8.65, -.45, 1.2), look=(-4.6, 4.6, .9), lens=21, focus=(-5.6, 2.2, .6), ev=.6, sky=dict(strength=1.5, camera_strength=.5, turn=104)),
 'bath': dict(build=[rooms.bathroom], pos=(-6.35, -1.25, 1.3), look=(-7.75, -5.5, 1.0), lens=20, focus=(-7.4, -4, .8), ev=.8, sky=dict(strength=1.5, camera_strength=.5, turn=150)),
 'living': dict(build=[home.living], pos=(.25, -1.75, 1.25), look=(-.3, 5.5, 1.0), lens=23, focus=(-.5, 2.6, .4), ev=.6, sky=dict(strength=1.5, camera_strength=.5, turn=72))}
TALL = {'living': dict(pos=(1.0, -1.7, 1.3), look=(-1.4, 5.5, 1.0), lens=20), 'kitchen': dict(pos=(5.15, 5.0, 1.35), look=(7.0, -5, 1.0), lens=20), 'bedroom': dict(pos=(-8.65, -.45, 1.3), look=(-5.0, 3.6, .8), lens=19), 'bath': dict(pos=(-6.35, -1.25, 1.35), look=(-7.35, -5.5, 1.0), lens=18)}
s = dict(SHOTS[shot]); s.update(TALL[shot] if tall else {}); sky(os.environ.get('SKY', 'venice_sunset'), **s['sky']); camera(s['pos'], s['look'], s['lens'], s['focus'], s.get('fstop', 5.6), portrait=tall); print(f'BUILT in {time.time() - t:.1f}s', flush=True)
mp = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'MAPPING')
for v in os.environ.get('SWEEP', '').split(',') if os.environ.get('SWEEP') else [None]:
    if v: mp.inputs['Rotation'].default_value.z = rad(float(v))
    render(os.path.join(WORK, f"{shot}{'-tall' if tall else ''}{'_' + v if v else ''}.png"), W, HH, N, s.get('ev', 0), wb=5050)
