# Happy Holidays Card

A private holiday card that opens in **fall** and turns into **winter** while the person reads it. Leaves turn
to snow, string lights and a pine garland come in, and the cider turns into cocoa.

**[Live Sample →](https://lindenwang1.github.io/letters/holidays/)** · **[Create Your Own →](https://lindenwang1.github.io/letters/holidays/create.html)**

![The holiday desk after winter arrives](preview.png)

## How It Works

1. Open the sample and choose **Create a Card**, or **Quick Holidays** to go straight to the letter.
2. **Write:** names, greeting, letter, and how the seasons behave:
   - **Holiday Greeting:** Happy Holidays, Merry Christmas, Happy New Year, or your own.
   - **Fall → Winter Greeting:** show a fall line ("Grateful for You") first, then switch to the holiday greeting.
   - **Season Mode:** timed fall → winter, fall only, or winter only. The reader can always tap Fall / Winter.
   - **Winter Arrives After:** 6 s to 1½ min. If they're reading a gift when it ends, winter waits until they close it.
   - **Fall Page Theme** and **Winter Look** (Frost, Evergreen, Cranberry, Hearth, Candlelight, Nordic Night).
   - **Personal touches:** their initials on the wax seal, your drawn signature under the letter, a voice note you
     record in the editor, a postmark with your town and the date, **Time-of-Day Light** that follows the
     reader's clock, and a **P.S.** saved for last, which appears once they've opened every gift.
3. **Cover:** start from a holiday cover (Snowfall, Christmas Morning, Evergreen, Fireside, Snow Day, Midnight)
   or pick icons. The **Winter & Holidays** group is at the top of the 128-icon bank. The cover is a small scene: a
   garland of lights, snowy hills, a ribbon with their name, their initials on a wax seal, and your town and the year.
4. **Gifts:** warm drink, things you're grateful for, a song (the original lullaby, Silent Night, Jingle Bells,
   Deck the Halls, or Auld Lang Syne, or your own audio), photos, a snow globe, and a finale. When the
   globe's snow settles, a photo rises out of it and develops like an instant photo (each shake brings the next), or,
   with no photos, their name appears in the frost. Ticket and gift card are off by default; turn them on and they join the bottom row.
5. **Send:** download one HTML file (photos and music included) or copy a private `#` link.

**Little touches:** each gift opens out of the gift itself, the envelope has a plaid liner, the letter is on
torn-edge paper, the gift box wears a name tag, a leaf rests on the envelope in fall and snow settles on the gifts in
winter, the finale adds confetti, and the desk tilts gently with the mouse.

**Private by design.** Nothing about a card is uploaded, and photos lose their location details. Drafts stay on
your device under their own key, separate from Thanksgiving drafts. See [Privacy](../README.md#privacy) for the
details, including who can open a link.

## Build a Card From JSON

```bash
python holidays/tools/make_card.py private/sam/sam.json
```

Run it from the top of the repo. Uses the same fields as `people.example.json`. Paths to local photos, music, and images are embedded, and the
output is saved as `holidays-<name>.html` next to the JSON. Keep personal cards in `private/` (git ignores it).

Season fields in the JSON:

| Field | Values |
|---|---|
| `season` | `"auto"` (timed), `"fall"`, `"winter"` |
| `seasonAfterMs` | Milliseconds before winter in auto mode (minimum 4000, default 10000) |
| `winterTheme` | `frost`, `evergreen`, `cranberry`, `hearth`, `candlelight`, `nordic` |
| `greetingKind` | `holidays`, `christmas`, `newyear`, `custom` (uses `greeting`) |
| `greetingSwapOnWinter` / `fallGreeting` | Show `fallGreeting` first, then the holiday greeting |

Personal touches:

| Field | Values |
|---|---|
| `letter.ps` | A P.S. saved for last: it appears under the signature once they've opened every gift, and the envelope glows to call them back. Leave it `""` for none. |
| `letter.voice`, `letter.voiceLabel` | A voice note by the sign-off: path to an audio file (embedded by `make_card.py`), and the words beside the play button |
| `seal.initials` | Letters on the wax seal. Blank uses their initials from `to`. |
| `postmark.place`, `postmark.date` | Town on the postmark, and `YYYY-MM-DD`. A blank date is stamped with today's date. |
| `light` | `auto` (reader's clock), `morning`, `afternoon`, `evening`, `night`, `off` |
| `letter.signature` | Drawn in the editor (saved as path data). Leave it `""` in hand-written JSON. |
| `globe` | `enabled`, `scene` (`cabin` or `tree`), `title`, `text` (shown when the snow settles) |
| `globe.reveal` | `photo` (a photo rises from the snow), `frost` (their name in the frost), `message` (message only) |
| `globe.items` | Photos for the globe: `[{ "src": "photos/us.jpg", "caption": "first snow", "note": "written on the back" }]`. Empty uses the Photos gift; none at all uses the frost. |
| `globe.frost` | Words written in the frost. Blank uses their first name and a heart. |
| `cover.kicker` | The small line above the cover title (default "Warm Wishes") |
| `cover.palette` | Blank matches the page: the fall theme in fall, the winter look in winter. Or a fixed palette: `frost`, `evergreen`, `cranberry`, `hearth`, `candlelight`, `nordic`, `harvest`, `pumpkin`, `sage`, `maple`, `cider`, `mist`, `juniper`, `ocean`, `sunny`, `lavender`, `dusk` |
| `cover.showNames` | `false` hides the name ribbon, seal, and the From / town / year line |

## Files

| Path | What It Is |
|---|---|
| `index.html` | The whole card: sample, create flow, cover renderer, and icon bank |
| `create.html`, `customize.html` | Small entry pages that link into `index.html` |
| `people.example.json` | Example card config |
| `tools/make_card.py` | Builds a private card from JSON (standard library only) |
| `og.png`, `preview.png` | Link-preview image and README screenshot |
| `docs/CHANGES.md` | What changed in each update, plus screenshots in `docs/media/` |

The site address is set near the top of `index.html` (`window.SITE_URL`) and in the `og:image` tag. Update both
if the repo moves, so private links and link previews point to the right place.

`window.CARD_KIND = "holidays"` (just below `SITE_URL`) names downloads and keeps this card's drafts separate.
To start a new card from this one, use `tools/new_card.py` (see `docs/ADDING-A-CARD.md` at the top of the repo).
