# Design options (review only)

Two design directions (options 2 and 5; 1 and 3 were dropped 11/12, 4 on 11/24, keeping its rounded pill navigation) for the timgutowski.com redesign, at /design-options/. These pages are
`noindex`, blocked in robots.txt, and not linked from the site.

- `index.html`: the review page; `preview.html`: phone-size view.
- `assets/palettes.css`: the color palettes. Add or edit a block to try new colors (keep text
  contrast at 4.5:1 or better).
- `_src/`: the Python generator. Edit `content.py` (copy), `palettes.py`, or `options.py` (layouts),
  then regenerate (below).

Regenerate from the repo root:

    python3 design-options/_src/build.py .

Screenshots in `shots/` were rendered with Playwright.


11/25: both options now include every page (index, work, services, about, contact, resume, 404). Inner pages are built by `_src/pages.py`; content mirrors the live consulting/about/contact/resume/404 pages. The contact forms are preview-only (they don't post).

11/25: all Consultancy copy now lives in `_src/consultancy_copy.py`, page by page (home, work, services, about, contact, resume, 404, footer). Edit there, then rebuild. `content.py` just re-exports it.
