# Dhruv Interiors

I built this website for my dad's interior design company. It shows the company's projects as one building, with one project on each floor. Pick a floor, it slides out of the tower, and you look around its rooms.

**[See it live](https://dhruv-interiors.vercel.app)**

![The home page by day: a twelve-floor tower on a lake in front of snowy mountains](docs/images/home-day.jpg)

![A floor slides out of the tower and the camera rises to look down into the home](docs/images/floor.gif)

## What it does

- **Opens as a drawing.** The tower is sketched line by line, shaded in pencil, then colour soaks through until it looks real. At night it is a blueprint.
- **Slides each floor out in one move.** The camera follows the floor out of the tower and stops above the furnished home, with no cuts.
- **Shows real projects.** There are three homes, and a private bar with its lift lobby. Choose a room on the plan or from the list, then look through its pictures, full screen if you like.
- **Has day and night.** The first visit follows the time where you are. After that it remembers your choice.
- **Is made for phones too.** Phones get their own upright pictures and animations, not a cropped laptop view.

![Four moments of the opening, from pencil lines to the finished building](docs/images/opening.jpg)

![A home seen from above, with a dot on each room](docs/images/plan.jpg)

![A living room with its name, a short note and the picture controls](docs/images/room.jpg)

![The home page, a floor plan and a room on a phone, at night](docs/images/phone.jpg)

## How it works

The building, lake, mountains and furnished plans are 3D models made by Python scripts in Blender. The mountains follow real elevation data for the Teton Range in Wyoming. The scenes are rendered ahead of time, so the site shows film-quality pictures without asking your phone to draw a 3D scene.

| Part | How it is made |
|---|---|
| Opening | A WebGL2 shader combines three pictures from the same camera: the finished render, its ink lines, and a map of distance and height that decides when each part is drawn and coloured. It lowers its own resolution on slow devices. |
| Floor animations | 16 renders of 108 frames each (four floors, day and night, laptop and phone), saved forwards and backwards as short videos. Their first and last frames match the still pictures, so the change is not visible. |
| Clickable floors and rooms | Blender works out each outline from the same camera and saves it to `map.json`. The site draws them as SVG over the picture. |
| Loading | A laptop loads the floor animations in the background. A phone loads only the first until you choose a floor. If one is missing, the site uses a simple zoom. |

It is built with plain JavaScript, [Vite](https://vite.dev) and [GSAP](https://gsap.com). There is no framework and no server. The Enquire form writes an email in the visitor's own mail app.

It also works with a keyboard, and it skips the opening for people who ask their device for less motion.

## Run it

You need Node 22.12 or newer.

```bash
npm install
npm run dev
```

Add `?skip` to the address to skip the opening.

## Find your way around

- `src/` is the website. Projects and their text are in `src/data/projects.js`.
- `public/` holds the finished pictures and videos.
- `blender/` holds the scripts that build and render the 3D scenes.
- [`docs/editing.md`](docs/editing.md) explains how to add a project, change pictures and render a floor.

## Good to know

- The room pictures are the company's design views, not photographs.
- Floor 7's plan follows the home's drawing. The plans on floors 8, 9 and 10 are worked out from the design pictures, so their sizes are estimates.

## Credits

The sky, furniture models, plants and textures come from [Poly Haven](https://polyhaven.com) (CC0). The mountain shapes use [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) by Mapzen, hosted on AWS. US elevation data is courtesy of the U.S. Geological Survey. The fonts are Big Shoulders and Archivo (SIL Open Font License).

The design pictures belong to Dhruv Interiors. Please don't reuse them.
