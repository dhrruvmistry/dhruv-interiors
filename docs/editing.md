# Editing the site

## Contact details

These are in `src/data/site.js`. Enquire writes an email to `email`. If `whatsapp` is filled in, it opens WhatsApp instead.

## Change a project

Each project is one block in `src/data/projects.js`. Its pictures are in `public/projects/<id>/` (JPG or WebP, about 2500 px wide, under 600 KB each).

- **Text:** change `name`, `type`, `facts` and `story`.
- **Room pictures:** list them in order, such as `photos: ['living-1.webp', 'living-2.webp']`. A picture can carry a short `label`.
- **Upright version for phones:** `{ wide: 'living.jpg', tall: 'living-tall.jpg' }`.
- **Day and night versions:** put `{mode}` in the file name. `{mode}-living.webp` loads `day-living.webp` or `night-living.webp`.

## Add a project

1. Copy a whole `{ ... }` block in `projects`.
2. Change its `id` and its `floor` (1 to 12).
3. Set `top` to any picture for the view from above. Without it, the first room picture is used.

It works without any 3D: the site zooms in instead of playing an animation, and visitors choose rooms from the list.

## Render the 3D scenes

You need Blender 5.3. The scripts were written on a Mac. The models, textures and elevation data they use are not in this repo, so the scripts will not run from a fresh copy. `fetch_assets.py` downloads Poly Haven files by name. The elevation tiles are the terrarium PNGs from [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/), saved in `blender/assets/dem/`.

| File | What it makes |
|---|---|
| `setting.py`, `dem.py` | Island, lake, mountains, sky and sun |
| `tower.py` | The building |
| `vienta.py`, `kharghar.py`, `byculla.py`, `residence10.py` | The plans on floors 7, 8, 9 and 10 |
| `kit.py`, `lib.py`, `home.py`, `rooms.py` | Shared furniture, materials and rooms |
| `journey.py` | The cameras, and every picture and animation |
| `sketch.py` | The ink lines and depth map for the opening |
| `encode.py` | Turns finished frames into videos |

```bash
cd blender
FLOOR=7 ./films.sh       # one floor
./floors.sh 8 9 10       # several floors
```

One floor takes a few hours. You can stop and run it again, and finished frames are kept.

## Publish

`./deploy.sh` builds the site and publishes only the finished files to Vercel.
