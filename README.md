# Watermelon Grove Dental website

**Confidential until the office opens on February 14, 2027. Keep this repository private.**

| Folder or file | What it is |
|---|---|
| `home/site/` | The current site: pink home page, booking page, five treatment pages and hero drafts |
| `home/site/home-fruit.html` | The earlier fruit home page, kept for reference |
| `home/hero-scene/` | The Blender scenes behind the home page pictures |
| `home/site/hero-1..3.html` | Three earlier hero drafts (not chosen) |
| `home/site/apple.html` | Five visual settings for the apple line |
| `home/tools/apple/` | The renderer that makes our own apple pictures |
| `home/site-v1/`, `home/directions/`, `home/index.html` | Earlier versions, kept for reference |
| `home/films/` | Film frames packed for the web |
| `pack/` | The files supplied for the project (private, never publish) |
| `context/` | Project context, taste preferences and saved memory. **Start here** |
| `questions-for-vignesh.md` | Open questions, to be sent as one list |
| `PLAN.md`, `DIRECTIONS.md` | Early plan and directions; older than `context/` |

## Run it
From `home/`: `python -m http.server 8123`, then open http://localhost:8123/site/index.html

After changing anything in `home/site/src/`, run `node build.mjs` inside `home/site/`.
