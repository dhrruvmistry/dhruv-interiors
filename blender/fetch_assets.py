"""Download CC0 assets from Poly Haven into blender/assets. Usage: python3 fetch_assets.py models|textures|hdris RES name..."""
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets'))
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'asset-fetch/1.0'}), timeout=120).read()
def save(job):
    url, rel = job; p = os.path.realpath(os.path.join(ROOT, rel)); assert p.startswith(ROOT + os.sep)
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p), exist_ok=True); b = get(url); open(p + '.part', 'wb').write(b); os.replace(p + '.part', p)
def jobs(kind, res, n):
    f = json.loads(get('https://api.polyhaven.com/files/' + n))
    if kind == 'hdris': u = f['hdri'][res]['exr' if 'exr' in f['hdri'][res] else 'hdr']; return [(u['url'], f"hdris/{n}.{u['url'].rsplit('.', 1)[1]}")]
    if kind == 'textures':
        out = []
        for k, v in f.items():
            if k in ('Diffuse', 'Rough', 'nor_gl', 'Displacement') or k.lower() in ('diffuse', 'rough'):
                r = v.get(res) or v[sorted(v)[0]]; e = r.get('jpg') or r.get('png'); out.append((e['url'], f"textures/{n}/{k.lower()}.{e['url'].rsplit('.', 1)[1]}"))
        return out
    if 'gltf' not in f: print('no gltf', n); return []
    g = f['gltf'].get(res) or f['gltf'][sorted(f['gltf'])[-1]]; g = g['gltf']
    return [(g['url'], f'models/{n}/{n}.gltf')] + [(v['url'], f'models/{n}/{k}') for k, v in g['include'].items()]
if __name__ == '__main__':
    kind, res, names = sys.argv[1], sys.argv[2], sys.argv[3:]
    with ThreadPoolExecutor(10) as ex:
        all_ = [j for l in ex.map(lambda n: jobs(kind, res, n), names) for j in l]; list(ex.map(save, all_))
    print(kind, len(all_), 'files')
