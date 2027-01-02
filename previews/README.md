# Opening-effect previews (work in progress)

Two candidate animations for the hero on the redesigned home page. Only one is used at a time.

- **A — glow** (`open-A-glow.html`): the bottle lights up from its base, as if lit from within, then settles into a slow glow. No shapes drawn on the photo.
- **B — arc** (`open-B-arc.html`): a gold arc of about 45% of a circle sweeps around the lower half of the bottle, open at the top, then settles.

Each folder file is a self-contained build of the page so either can be opened directly in a browser.
The matching videos and stills (`*.mp4`, `*.png`) show the opening in motion.

Which one the site uses is one constant in `src.html`:

```js
const HERO_FX = 'glow'; // 'glow' = A, 'arc' = B, 'none' = photo only
```

Rebuild after changing it:

```sh
python3 build.py        # writes index.html from src.html
```

This branch is a work in progress and is not published. The live site is built from `main`.
