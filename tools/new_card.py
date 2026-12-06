#!/usr/bin/env python3
"""
new_card.py: start a new card (for example graduation) as a copy of the Happy Holidays card.

Usage (run from the top of the repo):
    python tools/new_card.py graduation --title "Happy Graduation"
    python tools/new_card.py graduation --title "Happy Graduation" --dry-run

What it does:
  1. Copies holidays/ to <name>/ (without the holiday screenshots and preview images).
  2. Sets the new card's identity in <name>/index.html:
       window.CARD_KIND  -> "<name>"   (download names and drafts are kept separate per card)
       window.SITE_URL   -> https://<user>.github.io/<repo>/<name>/
       og:image          -> .../<name>/og.png
       page title, description, and link-preview title
  3. Retitles create.html / customize.html, and starts a fresh README and docs/CHANGES.md
     with a checklist of what still needs designing.
  4. Adds "<name>-*.html" to .gitignore so personal cards built for it are never committed.

It does NOT add the card to the landing page. Do that when the card is ready to share
(see docs/ADDING-A-CARD.md). Only the Python standard library is used.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "holidays"
SKIP = {"og.png", "preview.png", "thumb.webp", "media"}  # holiday-specific images: the new card gets its own


def sub_once(text: str, pattern: str, repl: str, what: str) -> str:
    new, n = re.subn(pattern, repl, text, count=1)
    if n != 1:
        sys.exit(f"Couldn't find {what} in holidays/index.html; the template may have changed.")
    return new


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", help="folder and URL name, lowercase letters/numbers/dashes (e.g. graduation)")
    ap.add_argument("--title", required=True, help='page title, e.g. "Happy Graduation"')
    ap.add_argument("--description", default="", help="one-line page description for link previews")
    ap.add_argument("--site", default="https://lindenwang1.github.io/letters",
                    help="site root without a trailing slash (default: %(default)s)")
    ap.add_argument("--dry-run", action="store_true", help="show what would happen without writing anything")
    args = ap.parse_args()

    name = args.name.strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,30}", name):
        sys.exit("Name must be 2-31 characters: lowercase letters, numbers, and dashes.")
    if name in {"holidays", "thanksgiving", "tools", "docs", "private"}:
        sys.exit(f'"{name}" is already used in this repo. Pick another name.')
    dest = ROOT / name
    if dest.exists():
        sys.exit(f"{dest.relative_to(ROOT)}/ already exists. Delete it first or pick another name.")

    title = args.title.strip()
    desc = args.description.strip() or f"A private {title} card you make in your browser and send without uploading a word."
    url = f"{args.site.rstrip('/')}/{name}/"

    html = (SOURCE / "index.html").read_text(encoding="utf-8")
    html = sub_once(html, r'window\.CARD_KIND = "[^"]*";', f'window.CARD_KIND = "{name}";', "window.CARD_KIND")
    html = sub_once(html, r'window\.SITE_URL = "[^"]*";', f'window.SITE_URL = "{url}";', "window.SITE_URL")
    html = sub_once(html, r'(<meta property="og:image" content=")[^"]*(")', rf"\g<1>{url}og.png\g<2>", "the og:image tag")
    html = sub_once(html, r"<title>[^<]*</title>", f"<title>{title}</title>", "the <title> tag")
    html = sub_once(html, r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", "the description tag")
    html = sub_once(html, r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{title}\g<2>", "the og:title tag")
    html = sub_once(html, r'(<meta name="author" content=")[^"]*(")', rf"\g<1>{title} Card\g<2>", "the author tag")

    plan = [
        f"copy holidays/ -> {name}/ (skipping {', '.join(sorted(SKIP))})",
        f"{name}/index.html: CARD_KIND={name}, SITE_URL={url}, title/description/og tags",
        f"{name}/create.html, customize.html: retitled",
        f"{name}/README.md, {name}/docs/CHANGES.md: fresh, with a to-do checklist",
        f".gitignore: add {name}-*.html",
    ]
    if args.dry_run:
        print("Dry run. Would:\n  - " + "\n  - ".join(plan))
        return

    shutil.copytree(SOURCE, dest, ignore=lambda d, names: [n for n in names if n in SKIP or n == "__pycache__"])
    (dest / "index.html").write_text(html, encoding="utf-8")
    for page in ("create.html", "customize.html"):
        p = dest / page
        p.write_text(p.read_text(encoding="utf-8")
                     .replace("Create a Holiday Card", f"Create a {title} Card")
                     .replace("Quick Holidays Template", "Quick Template"), encoding="utf-8")

    (dest / "README.md").write_text(f"""# {title} Card

A private {title} card, started as a copy of the [Happy Holidays card](../holidays/). It works as-is (with
holiday art) so you can build it up step by step.

**Address once published:** {url}

## To Do Before Sharing

- [ ] Default letter, P.S., greeting, subtitle, and gift titles (`window.CARD` near the top of `index.html`, and the
      "quick default" template in the editor code)
- [ ] Decide on the season system: set `"season": "winter"` or replace the fall → winter look with this card's own
- [ ] Desk art: drink, bag, seal, stamp, and gift box (the `desk-fall` / `desk-winter` groups in `index.html`)
- [ ] The snow globe gift: give it a scene and message that fit, or set `"enabled": false` under `globe`
- [ ] Postmark wording (`postmarkInfo` in `index.html`) and the time-of-day light
- [ ] Icons and starter covers for this occasion (`ICONS`, `CATEGORIES`, and `COVER_PRESETS`)
- [ ] Wording in the editor (search `index.html` for "Holiday")
- [ ] `og.png` (1200x630 link preview), `thumb.webp` (880x462 landing tile), and `preview.png` (README screenshot) in this folder
- [ ] Add a tile on the landing page (see `docs/ADDING-A-CARD.md` at the top of the repo)

## Build a Card From JSON

```bash
python {name}/tools/make_card.py private/sam/{name}.json
```

Output is saved as `{name}-<their name>.html`. Keep personal cards in `private/` (git ignores it).
""", encoding="utf-8")
    (dest / "docs" / "CHANGES.md").write_text(f"""# {title}: What Changed

## Update 1: Started (Current)

- Created with `tools/new_card.py` as a copy of the Happy Holidays card.
""", encoding="utf-8")

    gi = ROOT / ".gitignore"
    lines = gi.read_text(encoding="utf-8").splitlines()
    if f"{name}-*.html" not in lines:
        last = max((i for i, l in enumerate(lines) if l.endswith("-*.html")), default=len(lines) - 1)
        lines.insert(last + 1, f"{name}-*.html")
        gi.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"✓ Created {name}/ from holidays/")
    for step in plan[1:]:
        print(f"  · {step}")
    print(f"\nPreview: python -m http.server 3847 --bind 127.0.0.1, then open http://127.0.0.1:3847/{name}/")
    print(f"Next: work through the checklist in {name}/README.md")


if __name__ == "__main__":
    main()
