"""Makes the two pictures the opening is drawn from: ink lines, and depth with height.
/opt/anaconda3/bin/python sketch.py      after: j.sh day lines building 2560 1600 12
For phones: sketch.py -tall                       after: j.sh day lines building 1200 2400 12"""
import os, subprocess, sys, numpy as np
T = "-tall" if "-tall" in sys.argv else ""
from PIL import Image
from scipy import ndimage as nd
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, 'work'); OUT = os.path.join(H, '..', 'public', 'media')
d = np.asarray(Image.open(os.path.join(W, 'drawing' + T + '.png')).convert('RGB')).astype(np.float32) / 255; ink, far, hgt = d[..., 0], d[..., 1], d[..., 2]; h, w = ink.shape
photo = np.asarray(Image.open(os.path.join(W, 'day-building' + T + '.png')).convert('L').resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
step = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
# glass leaves specks in the windows: keep only marks that run on as a line
def runs(v, L):
    best = np.zeros_like(v)
    for a in np.arange(0, 180, 7.5):
        k = np.zeros((L, L), np.float32); t = np.linspace(-(L // 2), L // 2, L * 3); k[np.round(L // 2 - t * np.sin(np.radians(a))).astype(int), np.round(L // 2 + t * np.cos(np.radians(a))).astype(int)] = 1
        best = np.maximum(best, nd.convolve(v, k / k.sum(), mode='nearest'))
    return best
best = runs(ink, 25)
tower = hgt > .03; ink = np.where(nd.binary_dilation(tower, iterations=6), ink * step(best, .5, .78), ink)
# ridges and gullies: a thin stroke along every edge between snow and rock in the photograph
def stroke(a, b, lo, hi, wide): t = nd.gaussian_filter(photo, a) - nd.gaussian_filter(photo, b); gy, gx = np.gradient(t); m = np.hypot(gx, gy); return np.clip(wide - np.abs(t) / (m + 1e-5), 0, 1) * step(m, lo, hi)
hills = (far > .3) & (far < .985) & ~nd.binary_dilation(tower, iterations=8); slope = np.where(hills, stroke(3, 16, .003, .012, 1.6), 0); slope = slope * step(runs(slope, 41), .3, .55)
ink = nd.gaussian_filter(np.maximum(ink, .75 * slope), .6)
s8 = lambda a: (np.clip(a, 0, 1) * 255).round().astype(np.uint8)
Image.fromarray(s8(ink)).save(os.path.join(W, 'ink' + T + '.png')); half = lambda a: np.asarray(Image.fromarray(s8(a)).resize((w // 2, h // 2), Image.BOX))
Image.fromarray(np.stack([half(far), half(hgt), half(far) * 0], -1)).save(os.path.join(W, 'depth' + T + '.png'))
for n, o in (('ink', ['-q', '62']), ('depth', ['-lossless', '-z', '9'])): subprocess.run(['cwebp', '-quiet', *o, os.path.join(W, n + T + '.png'), '-o', os.path.join(OUT, n + T + '.webp')], check=True); print(n, os.path.getsize(os.path.join(OUT, n + T + '.webp')) // 1024, 'KB')
