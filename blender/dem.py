"""Finds lake-level viewpoints in real elevation data. blender -b -P dem.py"""
import bpy, os, sys, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'dem'); LAT = dict(paine=-50.98, fitzroy=-49.27, dolomites=46.61)
GRID = dict(teton=(9, 13))   # tiles across, zoom level; the others are 5 across at level 12
LAT['teton'] = 43.79
def load(name):
    """Heights in metres, row 0 = north, and metres per pixel."""
    k, zoom = GRID.get(name, (5, 12)); f = os.path.join(D, name + '.npy'); mpp = 40075016 * np.cos(np.radians(LAT[name])) / 2 ** zoom / 256
    if os.path.exists(f): return np.load(f), mpp
    H = np.zeros((k * 256, k * 256), np.float32)
    for i in range(k):
        for j in range(k):
            im = bpy.data.images.load(os.path.join(D, f'{name}_{i}_{j}.png')); im.colorspace_settings.name = 'Non-Color'; p = np.empty(256 * 256 * 4, np.float32); im.pixels.foreach_get(p); p = np.round(p.reshape(256, 256, 4)[::-1] * 255); H[j * 256:j * 256 + 256, i * 256:i * 256 + 256] = p[..., 0] * 256 + p[..., 1] + p[..., 2] / 256 - 32768; bpy.data.images.remove(im)
    np.save(f, H); return H, mpp
if __name__ == '__main__':
    az = np.radians(np.arange(0, 360, 2)); d = np.arange(60, 560, 3)
    for n in ('paine', 'fitzroy', 'dolomites'):
        H, m = load(n); H = H.copy()
        for _ in range(3): med = np.median(np.stack([np.roll(H, (i, j), (0, 1)) for i in (-2, 0, 2) for j in (-2, 0, 2)]), 0); bad = np.abs(H - med) > 420; H[bad] = med[bad]
        out = []
        for y in range(180, 1100, 14):
            for x in range(180, 1100, 14):
                w = H[y - 40:y + 41:8, x - 40:x + 41:8]
                if w.max() - w.min() > 420: continue
                base = np.percentile(w, 20); X = np.clip((x + np.outer(np.sin(az), d)).astype(int), 1, 1278); Y = np.clip((y - np.outer(np.cos(az), d)).astype(int), 1, 1278); E = np.degrees(np.arctan2(H[Y, X] - base, d * m)); e = E.max(1); far = d[E.argmax(1)]
                for a in range(0, 180, 4):
                    ix = np.arange(a - 13, a + 14) % 180; s = e[ix]; L, C, Q = s[:8].max(), s[9:16].mean(), s[19:].max(); jag = np.abs(np.diff(s, 2)).mean()
                    out.append((float(jag * 6 + min(L, 16) * .5 + min(Q, 16) * .7 - max(0, s.max() - 18) * 1.5 - max(0, 5 - s.min()) + min(far[ix].mean(), 260) / 60), x, y, a * 2, round(float(s.max()), 1), round(float(s.min()), 1), int(far[ix].mean())))
        out.sort(reverse=True); seen = []
        for o in out:
            if all(abs(o[1] - q[1]) + abs(o[2] - q[2]) > 90 or abs(o[3] - q[3]) > 40 for q in seen): seen.append(o); print(n, *o[1:], round(o[0], 1), sep=',')
            if len(seen) > 3: break
