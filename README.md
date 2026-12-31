# Trueline website

The site for **Trueline** (App Store name "Tattoo Stencil Maker: Trueline"), the tattoo stencil maker for iPad and iPhone. GitHub Pages serves this repo's `main` branch from the
root at https://coderalert0.github.io/trueline-site/. The app links to this site's home and privacy pages.
Same layout and build as the Milebird site, copied into this repo (nothing here links into another repo).

## Build and check

```
python3 -m venv .venv && .venv/bin/pip install markdown pillow
.venv/bin/python src/build.py          # writes the pages, sitemap, llms.txt, icons and img/og.png into the root
python3 src/check.py                   # pages, internal links and anchors, titles, descriptions, JSON-LD, sitemap
python3 src/check.py --external        # also every outside link
node src/tests/demo_test.js            # the free photo-to-stencil page's tracer
```

## Free tool and guides (Dec 18 2026)

- `stencil-from-photo.html` (source `src/pages/stencil-from-photo.body.html`, listed in `TOOLS` in `src/site_config.py`):
  a free photo-to-stencil preview that runs only in the browser (`stencil-demo.js`, hand-written: Canny-style edges or a
  local threshold, at most 900 px, no real size). Nothing is uploaded. It is meant to be useful but plainly simpler than
  the app, and hands off to the App Store. `?sample` opens it with the sample peony (the app's own practice photo,
  `src/art/demo/peony.jpg`) already traced.
- Guides: `src/pages/guides/*.md` (front matter: title, description, h1, nav, answer, related, and optionally `updated`;
  a `## Frequently asked questions` and a `## Sources` section). Every outside link is checked by
  `src/check.py --external` (Adobe answers it with 403 but opens in a browser). `updated: YYYY-MM-DD` is the day that
  page's facts were checked against the live app and its sources; without it the page uses `UPDATED` from the config.
- Pictures in guides: `src/art/guides/*.jpg`, written in Markdown as `![what it shows](img/guides/x.jpg "caption")` in a
  paragraph of its own. Two halves of 699 px side by side, under 260 KB. The right half is always the app engine's own
  output for the left half, never a retouched stencil.
- Six guides added Dec 30 2026 for the questions people ask ChatGPT and Google: an AI design, a drawing, handwriting,
  solid black, no thermal printer, and what is free. Their ChatGPT prompts were each tried before they were written down.

## App Store links

Every link a visitor can tap is `STORE` in `src/site_config.py`, with one campaign tag for the whole site
(`ct=site-trueline`). App Store Connect shows its downloads under Analytics › Campaigns once five people have used it.
`APP` is the plain address and is only for structured data. `src/check.py` fails on an untagged link.

The build needs macOS (it sizes the icon with `sips` and draws the social card with Helvetica Neue). Edit only `src/`,
`style.css`, `site.js` and `stencil-demo.js`; every `.html`, `sitemap.xml`, `robots.txt`, `llms*.txt`, `icon.png`, `favicon-32.png`,
`img/icon-512.png`, `img/og.png` and `img/shots/` in the root is generated.

Everything about the app (names, prices, facts, privacy facts, wording) is in `src/site_config.py`; the generator
`src/build.py` is shared with the other app sites. Set `APP_ID` once the App Store record exists: until then the pages
say "Coming soon to the App Store". Change `UPDATED` when facts are rechecked against the app.

| Source | Page |
|---|---|
| `src/pages/home.html` | `index.html` |
| `src/pages/support.body.html` | `support.html` (the App Store Support URL) |
| `src/pages/privacy.body.html` | `privacy.html` (the Privacy Policy URL; the app links to it) |
| `src/pages/terms.body.html` | `terms.html` (subscription terms; links Apple's standard EULA) |

The support address is written by `site.js` (pages show "laddothis at gmail dot com" without JavaScript).

## Images

The app's own icon and screenshots, and the guides' before-and-after examples (above). No stock photos.

- App icon: `src/art/icon-1024.png`, copied from `~/trueline-app/design/AppIcon-1024.png`.
- Screenshots: `src/art/shots/` with `shots.json` (file, title, caption, alt, in order). They come from the app's
  opt-in screen tour (`TEST_RUNNER_SCREEN_TOUR=1 TEST_RUNNER_TRUELINE_SHOTS=<folder> xcodebuild … -only-testing:TruelineUITests/FlowTests/testScreenTour`).
