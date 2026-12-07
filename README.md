# WOW Skin Science: Bottle Break (concept)

An interactive product-reveal concept with two ingredients. Hover over the bottle (tap on phones) and it crouches, jumps, lands, then springs back up as the top half pops open.

- **Avocado:** reveals the avocado slice inside, and the avocado oil surges out along its splash.
- **Coconut:** cracks open to the coconut, with husk fibres springing out and a puff of shredded coconut.

> **Unofficial concept piece.** Not affiliated with or endorsed by WOW Skin Science. Product imagery belongs to its owner.

## Built with
- **[GSAP](https://gsap.com/) 3.12** (loaded from cdnjs) for all the motion: squash and stretch, elastic lid pop, bounce on close, and a floor shadow that follows the bottle's height.
- **WebGL** (plain, no library) for the "Liquid" oil reveal. A fragment shader reveals the splash along a precomputed flow map, with a noisy liquid leading edge, a refraction-like ripple and a glint, then settles to the exact still image.
- **SVG mask** for the "Classic" oil reveal, and as the fallback when WebGL isn't available.
- No build step: one `index.html` plus images.

## Structure
```
index.html            page, styles and animation (all in one file)
assets/v10/           avocado bottle: closed, top (the "lid"), bottom with the avocado slice
assets/v9/            avocado oil splash, its flow map (Liquid reveal), floor shadows
assets/coco/          coconut bottle: closed, top, bottom, husk fibres, coconut flakes
tools/make_flowmap.py regenerates a flow map for a new splash
.nojekyll             tells GitHub Pages to serve files as-is
```

## Run locally
Use a local server, not a double-clicked file. Browsers block WebGL textures loaded from `file://`, so the Liquid reveal wouldn't show up.
```
npx serve .
# or
python3 -m http.server
```
VS Code's Live Server also works.

## Publish on GitHub Pages
1. **GitHub Desktop:** File → Add Local Repository → choose this folder → "create a repository" → Publish repository.
2. **On github.com:** open the repo → Settings → Pages → Source: *Deploy from a branch* → Branch: `main` / `(root)` → Save.
3. After a minute, the site is live at `https://<username>.github.io/<repo-name>/`.

## Adding a new ingredient
Export the same set of images as the avocado: Closed, Top, Bottom with the ingredient, Open (reference), plus any extras such as a splash. Add an entry to `VARIANTS` near the top of the script in `index.html`. If the new ingredient has a liquid splash, build its flow map with:
```
python tools/make_flowmap.py Splash.png <x> <y> assets/<folder>/flow.png
```
`<x> <y>` is where the liquid should start, in the splash image's pixels.

When you replace an image, put it in a new folder rather than overwriting the old file, so browsers don't show a cached copy.
