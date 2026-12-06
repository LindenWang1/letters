# Adding a New Card (Example: Graduation)

Every card in this repo is its own folder with its own `index.html`, editor, example JSON, and build script.
A new card starts as a copy of the **Happy Holidays** card. It works right away (with holiday art) and you
reshape it from there. Nothing goes on the landing page until you add its tile.

## 1. Create the Folder

From the top of the repo:

```bash
python tools/new_card.py graduation --title "Happy Graduation"
```

Add `--dry-run` first to see what it will do. The script:

- copies `holidays/` to `graduation/`, without the holiday screenshots and preview images
- sets `window.CARD_KIND = "graduation"`, which names downloads `graduation-<name>.html` and keeps graduation
  drafts separate from the other cards
- points `window.SITE_URL` and the `og:image` tag at `lindenwang1.github.io/letters/graduation/`
- sets the page title and link-preview text, and retitles `create.html` and `customize.html`
- writes a fresh `graduation/README.md` (with a to-do checklist) and `graduation/docs/CHANGES.md`
- adds `graduation-*.html` to `.gitignore`

## 2. Preview It

```bash
python -m http.server 3847 --bind 127.0.0.1
```

Open `http://127.0.0.1:3847/graduation/`. It isn't linked from the landing page yet, so you can push work in
progress and only people with the address will find it.

## 3. Make It a Graduation Card

Work through the checklist in `graduation/README.md`. The main places in `graduation/index.html`:

| What | Where |
|---|---|
| Sample letter and P.S., greeting, gifts | `window.CARD` near the top, between `CONFIG START` and `CONFIG END` |
| Season behavior | `"season"`: set `"winter"` to turn the morph off, or replace the fall → winter styles with your own two looks |
| Desk drawings (drink, bag, seal, stamp, box) | SVG groups marked `desk-fall` / `desk-winter` |
| Icons and starter covers | `ICONS`, `CATEGORIES`, and `COVER_PRESETS` (add a "Graduation" group: cap, diploma, confetti) |
| Editor wording | search for "Holiday" |

## 4. Make Its Pictures

Save a 1200×630 `og.png` (link preview) and a `preview.png` (README screenshot) in `graduation/`. A screenshot
of the desk at that size works well. Then save a smaller 880×462 copy of `og.png` as `thumb.webp` for the landing
page tile, which keeps the landing page light.

## 5. Put It on the Landing Page

In the top-level `index.html`, find the comment that starts with `Graduation: uncomment` and remove the
`<!--` and `-->` around the tile. The tile's colors are already styled. Then update the table in the top-level
`README.md`.

## 6. Commit

```bash
git add -A
git commit -m "Add the Graduation Card"
git push
```

GitHub Pages publishes it at `lindenwang1.github.io/letters/graduation/` within a minute or two.
