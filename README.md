# WOW Skin Science: Bottle Break (concept)

An interactive product-reveal concept. Hover over the bottle (tap on phones) and it crouches, jumps, lands, then springs back up as the top half pops open. That reveals the avocado slice inside, and the avocado oil surges out along its splash.

> **Unofficial concept piece.** Not affiliated with or endorsed by WOW Skin Science. Product imagery belongs to its owner.

## Built with
- **[GSAP](https://gsap.com/) 3.12** (loaded from cdnjs) for all the motion: squash and stretch, elastic lid pop, bounce on close, and a floor shadow that follows the bottle's height.
- **WebGL** (plain, no library) for the "Liquid" oil reveal. A fragment shader reveals the splash along a precomputed flow map, with a noisy liquid leading edge, a refraction-like ripple and a glint, then settles to the exact still image.
- **SVG mask** for the "Classic" oil reveal, and as the fallback when WebGL isn't available.
- No build step: one `index.html` plus images.

## Structure
```
index.html            page, styles and animation (all in one file)
assets/v9/
  closed.webp         intact bottle (shown at rest)
  top.webp            top half (the "lid")
  bottom.webp         bottom half with the avocado slice
  splash.webp         avocado oil splash
  flow.png            flow map for the Liquid reveal
  shadow*.webp        floor shadows
tools/make_flowmap.py regenerates flow.png for a new splash (e.g. coconut)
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

## Adding a new ingredient (e.g. coconut)
Export the same five images as the avocado set: Closed, Top, Bottom with the ingredient, Open (reference) and Splash. Then:
```
python tools/make_flowmap.py Coconut_Splash.png <x> <y> assets/v10/flow.png
```
`<x> <y>` is where the oil should start, in the splash image's pixels.

Put new images in a new versioned folder (`assets/v10/`) so browsers don't show cached old files.
