# Little Letters

Private, single-file cards you make in the browser and send as one HTML file or a private link. Nothing is
uploaded.

**[Open Little Letters →](https://lindenwang1.github.io/letters/)**

| Card | What It Is | Live |
|---|---|---|
| [`thanksgiving/`](thanksgiving/) | The full autumn thank-you desk: letter, cider, gratitude bag, ticket, photos, gift card, music, finale | [Sample](https://lindenwang1.github.io/letters/thanksgiving/) |
| [`holidays/`](holidays/) | A Happy Holidays card that opens in fall and turns into winter while it's read | [Sample](https://lindenwang1.github.io/letters/holidays/) |
| [`index.html`](index.html) | The landing page that links to the cards | |
| [`tools/new_card.py`](tools/new_card.py) | Starts a new card (for example graduation) as a copy of the holiday card | |
| [`docs/ADDING-A-CARD.md`](docs/ADDING-A-CARD.md) | Step-by-step guide to adding a card, with graduation as the example | |
| [`tests/smoke.js`](tests/smoke.js) | Browser smoke test that opens every page, gift, and editor download | |

Each card is self-contained: its own `index.html`, create flow, example JSON, `tools/make_card.py`, and docs.
They're separate copies on purpose so one card can change without affecting another. A fix to the shared desk
has to be made in each card. Each card sets `window.CARD_KIND` near the top of its `index.html`, which names its
downloads and keeps its drafts separate from the other cards on the same site.

## Privacy

- **Nothing is uploaded.** A card lives inside its HTML file, or in the part of its link after `#`. Browsers never
  send that part to a server, so GitHub only ever serves the blank sample.
- **Whoever has the link or file can open it.** There's no password, so send it straight to the person, the way you
  would a letter. Gift codes travel with the card.
- **Photos lose their hidden details.** The editor redraws each photo and `make_card.py` strips it, so no GPS
  location, camera, or time taken goes along with the card. A `make_card.py` JPEG keeps only its rotation.
- **Links leave uploads out.** Uploaded photos, audio, and voice notes only fit in a downloaded file. The editor lists
  anything a link leaves out.
- **Drafts stay in this browser**, one per card, until you choose **Start Over** in the editor.
- **Downloaded cards ask search engines not to index them.**
- **What loads from elsewhere:** the fonts, from Google Fonts, and any photo or song you add as a web address, from
  that site.
- **A shared link can't run code on the reader's page.** Every address in a card is checked and escaped before it's
  used, and the smoke test opens a deliberately hostile link on every card to prove it.

## Adding a Card

```bash
python tools/new_card.py graduation --title "Happy Graduation"
```

This copies the holiday card into `graduation/` with its own name, address, and drafts. It stays off the landing
page until you add its tile. See [docs/ADDING-A-CARD.md](docs/ADDING-A-CARD.md) for the full steps.

## Preview Locally

```bash
python -m http.server 3847 --bind 127.0.0.1
```

Then open `http://127.0.0.1:3847/`, `/thanksgiving/`, or `/holidays/`. (On macOS or Linux, use `python3` in
these commands.)

## Test

```bash
npm install --no-save playwright && npx playwright install chromium
node tests/smoke.js
```

It opens every page at desktop and phone sizes and with reduced motion, opens the letter, every gift, and the P.S.,
downloads a card from the editor, opens a hostile card link to check it stays harmless, and fails on any console
error or broken step.

## Build a Private Card From JSON

```bash
python thanksgiving/tools/make_card.py private/sam/thanksgiving.json
python holidays/tools/make_card.py private/sam/holidays.json
```

Keep personal cards, photos, and gift codes in `private/`. Git ignores that folder, along with `*.private.html`,
`thanksgiving-*.html`, and `holidays-*.html` (`tools/new_card.py` adds the pattern for each new card).

## Hosting

GitHub Pages → Deploy from a branch → `main` / `(root)`. Each card's address is set near the top of its
`index.html` (`window.SITE_URL`) and in its `og:image` tag.
