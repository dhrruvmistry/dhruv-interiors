"""Turns finished frames into films (forwards and backwards), and stills into web pictures.
FLOOR=7 blender -b -P encode.py -- [day] [night]     only what is complete and new"""
import bpy, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); PUB = os.path.join(HERE, '..', 'public')
only = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def fresh(w, h):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100; s.view_settings.view_transform = 'Standard'; s.render.dither_intensity = 0; s.render.fps = 30; return s
def film(src, n, out, back):
    im = bpy.data.images.load(os.path.join(src, '0000.png')); w, h = im.size; s = fresh(w, h); s.sequence_editor_create(); st = s.sequence_editor.strips.new_image('f', os.path.join(src, '0000.png'), 1, 1)
    [st.elements.append(f'{i:04d}.png') for i in range(1, n)]; st.frame_final_duration = n; st.use_reverse_frames = back; s.frame_start, s.frame_end = 1, n; f = s.render.image_settings; f.media_type = 'VIDEO'; f.file_format = 'FFMPEG'; r = s.render.ffmpeg; r.format = 'MPEG4'; r.codec = 'H264'; r.constant_rate_factor = 'HIGH'; r.ffmpeg_preset = 'BEST'; r.gopsize = 30; r.audio_codec = 'NONE'; s.render.filepath = out; s.render.use_file_extension = False; os.makedirs(os.path.dirname(out), exist_ok=True); bpy.ops.render.render(animation=True); print('FILM', os.path.relpath(out, PUB), os.path.getsize(out) // 1024, 'KB', flush=True)
def still(src, out, q=84):
    s = fresh(8, 8); im = bpy.data.images.load(src); s.render.image_settings.file_format = 'WEBP'; s.render.image_settings.quality = q; os.makedirs(os.path.dirname(out), exist_ok=True); im.save_render(out, scene=s); print('STILL', os.path.relpath(out, PUB), os.path.getsize(out) // 1024, 'KB', flush=True)
FLOOR = os.environ.get('FLOOR', '7'); HOME = {'7': 'kalpataru-vienta', '8': 'kharghar-residence', '9': 'bar-and-lobby', '10': 'godrej-planet-byculla'}[FLOOR]; N = f'f{FLOOR}-'
for m in only or ('day', 'night'):
    J = os.path.join(W, 'journey')
    for d in sorted(os.listdir(J)):   # a film is ready once count.txt matches its frames
        c = os.path.join(J, d, 'count.txt')
        if not d.startswith(f'{m}-{N}') or not os.path.exists(c): continue
        if '-out' not in d and not os.environ.get('ROOMFILMS'): continue   # the site only uses the slide-out films
        n = int(open(c).read()); have = len([f for f in os.listdir(os.path.join(J, d)) if len(f) == 8 and f.endswith('.png')])
        for b in (False, True):
            out = os.path.join(PUB, 'media', 'films', f"{d}{'-back' if b else ''}.mp4")
            if have == n and not (os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(os.path.join(J, d, f'{n - 1:04d}.png'))): film(os.path.join(J, d), n, out, b)
    for T in ('', '-tall'):
        for src, out in ((f'{m}-building{T}', f'media/{m}-building{T}'), (f'{m}-{N}top{T}', f'projects/{HOME}/{m}-top{T}')):
            p, o = os.path.join(W, src + '.png'), os.path.join(PUB, out + '.webp')
            if os.path.exists(p) and not (os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(p)): still(p, o)
fl = os.path.join(PUB, 'media', 'films'); json.dump(sorted(f[:-4] for f in os.listdir(fl) if f.endswith('.mp4')) if os.path.isdir(fl) else [], open(os.path.join(PUB, 'media', 'films.json'), 'w'))
if os.path.exists(os.path.join(W, 'map.json')): json.dump(json.load(open(os.path.join(W, 'map.json'))), open(os.path.join(PUB, 'media', 'map.json'), 'w'))
