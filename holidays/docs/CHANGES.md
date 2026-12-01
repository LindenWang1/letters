# Happy Holidays: What Changed

A holiday card that opens in fall and turns into winter while the person reads it. It runs on the same
**Create → Customize → Send** desk as the [Thanksgiving card](../../thanksgiving/) and is private by default.
For how to use it, see the [README](../README.md).

## Update 4: Ready to Be Copied (Current)

- **One identity setting:** `window.CARD_KIND = "holidays"` near the top of `index.html` now names downloads,
  picks the draft key, and sets the `make_card.py` output prefix. A copy of this card only changes that line.
- **Title Case everywhere it belongs:** editor labels and menu options now follow the same rule as the Thanksgiving
  card (for example **Fall Greeting (When Swapping)**, **Timed: Fall, Then Winter**, **10 Seconds**). The letter,
  subtitle, and gift captions stay in sentence case.
- **New cards start here:** `tools/new_card.py` (at the top of the repo) copies this card to start new ones, such as
  graduation. See `docs/ADDING-A-CARD.md`.

## Update 3: Quality Pass

- **Dark winter looks fixed:** on Candlelight and Nordic Night, the letter, gift sheets, and editor text were
  almost invisible (light text on light paper). They now use dark text.
- **No fall flash:** a "winter only" card, download, or private link now shows winter on the very first frame
  instead of fading in from fall.
- **More of the card is wintry:** the thankful-list bullets become snowflakes, the gift card shows cocoa by a
  snowy window instead of a pie, and the music player shows a night sky instead of a sunset.
- **Downloads** are named `holidays-<name>.html` (they were named `thanksgiving-…`). The ticket's calendar file
  says "letters" and defaults to "Holiday Hang".
- **Wording:** the editor says "Write Your Card", "Grateful List", and "One private holiday card" instead of the
  Thanksgiving wording.
- **Preview taps stay previews:** tapping Fall / Winter on a "fall only" or "winter only" card used to change the
  card's Season Mode, so a creator's quick peek could change the card they sent. Now it only previews.
- **Easier to read:** gift labels, the subtitle, and the editor's help text are a little darker. They now meet
  the WCAG 4.5:1 contrast guideline on every look (they measured 3.9 to 4.4 on the light ones).
- **Code:** the eleven copies of the "is this a Thanksgiving card?" check are now one `isThanksgiving()` helper.
- **Landing page:** each card's tile shows a real preview of the card, and the page has its own link preview.

## Update 2: Fixes, Winter Icons, and Its Own Address

- **New address:** `lindenwang1.github.io/letters/holidays/`. `SITE_URL` and the link-preview image point here.
- **Link preview:** a new `og.png` showing the desk going from fall to winter. Before this, it showed the Thanksgiving image.
- **Timer you can set:** Write → **Winter Arrives After** has 6 s, 10 s, 20 s, 45 s, and 1½ min. The default is 10 s everywhere now.
  Before, the sample used 9 s and the code used 10 s.
- **Winter waits for the reader:** if the timer ends while a gift or the letter is open, winter arrives right
  after they close it, so they see the change.
- **Reduced motion:** phones with "reduce motion" on now get winter too, without the fade. Before, they stayed in fall.
- **12 new icons** in a new **Winter & Holidays** group at the top of the bank: Christmas Tree, Ornament, Wreath,
  Gingerbread, Stocking, Candy Cane, Snowman, Sled, Scarf, Fireplace, Fireworks, and New Year Popper (128 total).
- **Starter covers:** Snowfall, Christmas Morning, Evergreen, Fireside, Snow Day, and Midnight (New Year).
  Holiday covers are decorated with snowflakes instead of leaves.
- **More of the desk turns to winter:** the gift box becomes cranberry red with a gold ribbon, and the
  sample photo becomes a snowy night.
- **Snow is easier to see** on the light winter looks (Frost, Evergreen, Cranberry, Hearth).
- **Phones:** the Fall/Winter switch is a small pill in the top-left corner, and messages appear at the bottom,
  so neither covers the headline or the gifts.
- **Layout:** five gifts sit evenly on the desk. Turning on the ticket or gift card adds a row instead of
  overlapping.
- **Separate drafts:** Holidays saves drafts under its own key. Both cards share one `github.io` address, so
  before this, a Holidays draft and a Thanksgiving draft would have overwritten each other.
- **Browser bar color** follows the fall theme or winter look you picked.
- **Cleanup:** removed the workaround that relabeled the stamp by matching its text, the `Proxy` around the
  greeting select, an unused variable, and about 8 MB of copied Thanksgiving screenshots.

## Update 1: Crystal Snow and Winter Themes

- **Season modes:** timed fall → winter (manual Fall/Winter always available), fall only, or winter only.
- **Greeting:** Happy Holidays, Merry Christmas, Happy New Year, or custom, with an optional fall greeting
  ("Grateful for You") that switches when winter arrives.
- **Winter looks:** Frost, Evergreen, Cranberry, Hearth, Candlelight, and Nordic Night.
- **Atmosphere:** crystal snowflakes and soft distant flakes, pine garland, twinkling lights, frost vignette, and
  snow along the bottom.
- **Gifts that change:** cider → cocoa, bag → "joy" with a snowflake, wax seal, stamp, and the music player's
  night screen.
- **Fewer gifts:** drink, gratitude, music, photos, and finale (ticket and gift card are off by default).

## Screenshots

| File | Shows |
|---|---|
| `media/hol-fall-desk.png` | Sample desk in fall |
| `media/hol-winter-desk.png` | The same desk after winter arrives (Frost) |
| `media/hol-nordic-night.png` | Nordic Night winter look |
| `media/hol-phone-fall-winter.png` | Phone, fall and winter |
| `media/hol-write-step.png` | Write step: greeting, season mode, and timer |
| `media/hol-cover-step.png` | Cover step with the winter starter covers |

## Ideas for Later

1. **More New Year:** a countdown finale that opens at midnight.
2. **Sharing:** a QR code for the private link.
3. **Shared code:** if both cards keep growing, move the common desk into one file so fixes only happen once.
