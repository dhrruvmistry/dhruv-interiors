"""Compare mountain views: blender -b -P views.py -- W H SPP VIEW ..."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tower, setting; from tower import *
a = sys.argv[sys.argv.index('--') + 1:]
for i, v in enumerate(a[3:]): reset(); lib._lib.clear(); setting.VIEW[:] = v.split(','); setting.lake(); setting.mountains(); setting.sky_light(sky); cam_building(False); render(os.path.join(WORK, f'view-{MODE_ if 0 else setting.MODE}-{v.replace(",", "_")}.png'), int(a[0]), int(a[1]), int(a[2]), .2, bounces=5)
