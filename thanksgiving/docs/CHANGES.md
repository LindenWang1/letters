# What Changed

A unified **Create → Customize → Send** experience on top of the cozy desk card. Private by default: nothing
about a card is uploaded to a server. For how to use it, see the [README](../README.md).

## Update 20: Wide Photos, Whole (Current)

- **Wide photos fit their polaroid:** a wide photo now sits in a wide polaroid, like an Instax Wide, instead of
  being cropped to a square, so no one at the edge of a group photo is cut off. Tall and square photos keep the
  square frame, and the album stays the same height as you flip through.

## Update 19: Cleaner Edges and a Steadier Desk

- **Softer edges:** rounded buttons, pills and panels draw their outline as a soft ring instead of a border, so
  their corners stay crisp. The ring is defined once and every control keeps its old size.
  The gift-code box and the signature pad keep their dashed outline, now with square corners.
- **Calmer labels:** "Open the Letter to Begin", the progress line, the ticket's "When" and "Where" and the
  editor's "Off" badges read in normal case instead of spaced-out capitals.
- **Drawn icons:** the Send step's download, link and preview buttons and the privacy note use small drawn icons
  instead of emoji, so they look the same on every device.
- **Even labels on phones:** gift labels break into balanced lines ("a warm / drink, on me", not "on / me").
- **A steadier tilt:** the desk's tilt eases by time instead of by frame, so it settles in about two seconds even
  on a slow device. Before, a busy computer could leave the gifts drifting for many seconds.
- **Clearer editor wording:** a few messages were rewritten in plain sentences, for example "Opens straight to the
  letter, with no cover to design."
- **One name for the quick start:** the sample page's "Quick Default" button is now "Quick Thank-You", the
  same name the editor uses.
- **Tidier code:** unused variables are gone.

## Update 18: Little Touches

- **A leaf comes to rest:** one leaf drifts down and rests on the envelope. It stays away when leaves are turned off.
- **Gifts open from where they sit:** a gift's card grows out of the gift itself and folds back into it when
  closed, so it feels like opening that gift. The letter does the same with the envelope.
- **A lined envelope:** when the flap lifts, a plaid liner in the card's colors shows inside.
- **Letter paper:** the letter has a soft paper grain and a hand-torn edge. Browsers without that support keep the
  plain sheet.
- **A name tag on the gift box:** the box carries a small tag that says "for" and their name. A long name uses
  their first name and shrinks to fit.
- **Confetti in the finale:** the finale's burst of leaves now includes confetti in the card's own colors.
- **A gentle tilt:** on a computer, the gifts drift a few pixels with the mouse, nearer gifts more, so the desk
  feels deep. On phones that share motion without asking, tipping the phone does the same. It pauses while a gift
  is open and stays off with reduced motion.

## Update 17: A Desk That Fits Its Gifts

- **Gifts lift on hover:** once the letter is open, pointing at a gift (or tabbing to it) lifts it a little, so
  it's clear what can be opened. Phones and tablets skip it, and it stays gentle with reduced motion.
- **A desk that fits the gifts that are on:** turn gifts on or off and the desk rearranges itself. Up to four sit
  around the envelope, two to a row, and the rest share the bottom row with the gift box. A row of one or two is
  centered under the envelope, a row of three or four spreads evenly, and gifts that are off leave no gaps.
  On phones, gifts stack two to a row with an odd one centered.

## Update 16: Final Touches

- **A P.S. on a letter-only card:** a card with no gifts shows its P.S. from the first read, and the footer shows
  the closing greeting instead of "0 of 0 Opened".
- **See the P.S. while writing:** with the editor open, the P.S. shows at the bottom of the letter as you type.
  Preview still hides it until every gift is open, the way they'll see it.
- **Notes brought up to date:** the READMEs mention the P.S., and the Thanksgiving README describes
  `customize.html` as it works today.

## Update 15: A P.S. and a Roomier Desk

- **A P.S. saved for last:** add an optional P.S. under the sign-off. Once they've opened every gift, a small "P.S."
  appears on the letter in the envelope, the envelope glows, and the hint reads "One More Thing: Your Letter Has a
  P.S." Reopening the letter shows it inked in under the signature. The sample card comes with one.
- **Room on tall screens:** on a tablet held upright, the gifts spread down the page instead of huddling under the
  header, and the "Open Me First" note steps aside once the letter is out.
- **Notes that fit on phones:** short notes at the bottom of the screen stay on one line and sit above the Create
  buttons on the sample.
- **The smoke test checks the P.S.:** after opening every gift, it confirms the envelope glows, the P.S. appears,
  and the envelope settles once it's read.

## Update 14: Privacy and Safety

- **Safer card links:** a web address in a card link can no longer step outside the picture or link it belongs to,
  so a link someone tampered with can't run code on the page that opens it.
- **Built-in names ignored:** a card link that names something like "constructor" as its icon or palette now finds
  nothing and falls back to the default, instead of picking up the browser's own internals.
- **Private photos from make_card.py:** photos the card maker builds into a card lose their hidden details, like
  where they were taken and the camera, and keep only which way is up. The editor already did this.
- **The editor says what private means:** the lock note now reads "Private by Design. Nothing uploads. Only people
  you give the link or file to can open it."
- **A hostile link test:** `tests/smoke.js` now opens each card from a link stuffed with markup and bad addresses,
  opens every gift, and fails if anything runs.
- **Privacy in the README:** a new section explains what stays on your device, what a link carries and who can open
  a card.

## Update 13: Polish and Fixes

- **Photos in the sample:** the sample card's Photos gift now shows illustrated snapshots instead of an empty frame,
  so the desk looks finished before you add your own. Making a card still starts with no photos.
- **A heads-up before sending an empty Photos gift:** if Photos is on but has no pictures, the Send step says so and
  suggests adding a few or turning the gift off.
- **Smoother on fast screens:** falling leaves now move at the same speed on 60 Hz and 120 Hz screens, and the
  desk stops redrawing when nothing is moving.
- **A balanced desk with gifts off:** turn off a few gifts and the rest fill the spots around the envelope,
  alternating left and right, instead of leaving holes where the missing gifts would be.
- **Off gifts are marked in the editor:** the Gifts step shows a small **Off** badge beside each gift that's turned
  off, so you can see what's included without opening every row.
- **Clearer warnings before sending:** heads-ups on the Send step, like an empty Photos gift, sit in their own tinted
  box instead of running into the privacy checklist.
- **Calendar invites:** the invitation's **Add to Calendar** file is named after the event when
  your message starts with one (for example "Friendsgiving" from "Friendsgiving: good food, board games…"),
  and folds long lines so every calendar app reads it.
- **Music:** after you switch away from the page and come back, the music picks up where it was instead of rushing
  through the notes it missed.
- **Back closes a gift:** on a phone, pressing Back or swiping back closes the open gift instead of leaving
  the card.
- **Tidier line breaks:** on narrow phones, the subtitle no longer leaves one word on a line of its own.
- **Easier to read and use:** the music player's **Menu** label has stronger contrast, and the editor's step bar is
  announced as navigation to screen readers.
- **Clearer card-maker errors:** `tools/make_card.py` now says when it can't find the person's file, or where a typo
  breaks the JSON (line and column), instead of printing a Python traceback.
- **Fix:** making a card on a tablet, the desk now fits beside the editor panel instead of hiding its right-hand
  gifts under it, and the panel's steps and buttons no longer wrap awkwardly.
- **Fix:** on an iPhone or iPad, tapping a field in the editor no longer zooms the whole page in.
- **Fix:** on phones, a tall gift and the editor fit the space above the address bar instead of running under it.
- **Fix:** on iPhones, the editor's buttons sit above the home bar, and turned sideways, the corner buttons
  and the editor stay clear of the notch.
- **Fix:** on iPhones, text keeps its size when the phone is turned sideways, and on older iPhones the corner
  buttons keep their frosted look.
- **Fix:** a card for a name with accents keeps its letters in the file name (José → `-jose.html`), whether
  downloaded from the editor or made with `tools/make_card.py`.
- **Fix:** on phones, scrolling inside an open gift or the editor no longer moves the desk behind it.
- **Fix:** on phones, a gift you've opened and closed settles back onto the desk instead of staying raised.
- **Fix:** on a phone turned sideways, the editor's header and buttons take less room, leaving more space to
  write and pick gifts.
- **Fix:** on landscape phones, the letter's cover shrinks so **Open the Card** stays on screen.
- **Fix:** on narrow screens, the invitation's date and time break between parts instead of splitting a date
  across lines.
- **Fix:** notices in the editor (like **Private Link Copied**) no longer sit under the editor panel or its buttons.
- **Fix:** a very long word or link in a gift, like a line in the thankful list, wraps instead of
  running off the sheet.
- **Fix:** cards made with `tools/make_card.py` keep the built-in sample snapshots instead of warning that they're
  missing and leaving an empty frame.
- **Fix:** the close button on the letter is tappable again on phones (the letter's cover was sitting over it).
- **Fix:** tapping the envelope twice quickly no longer opens the letter twice.
- **Fix:** on phones, **Create a Card** and its partner button sit centered in one row at the bottom instead of
  sliding off to the side.
- **Fix:** on the Dusk theme, the create buttons are readable (they were light text on a light button).
- **Fix:** the Gifts step in the editor no longer shows a second Send button next to Continue.

## Update 12: A Voice Note

- **Your voice in the letter:** record a voice note right in the editor (Write → **A Voice Note**), or attach an audio
  file. It sits by your sign-off as a little voice memo with a play button, a waveform drawn from your recording,
  and a timer. The background music pauses while it plays. Up to 3 minutes, saved inside the downloaded card.

![The voice note by the sign-off](media/tg-voice-note.png)

## Update 11: A New Cover

- **The cover is now a small illustrated scene:** a garland of autumn leaves with warm fairy lights across the top,
  rolling fall hills with little trees, a fine double-line frame, and die-cut stickers with soft shadows. The
  spotlight icon glows. On the letter, the lights twinkle, leaves drift down, and a soft shine passes over the title.
- **Personal details:** a **ribbon with their name** ("For Sam"), their **initials on a small wax seal** under the
  title, and a line with your name, your town, and the year ("From Linden · Berkeley · Thanksgiving 2026"). The seal
  and town come from **Wax Seal Initials** and **Postmark Place** in Write.
- **Cover settings:** **Small Line Above the Title** (default "With Gratitude") and **Name Ribbon & Details** (show
  or hide). Every starter, palette, icon style, and icon count was checked.

![The new Thanksgiving cover](media/tg-cover-v2.png)

## Update 10: Personal Touches

- **Wax seal with their initials:** the seal on the envelope carries the recipient's initials ("Grandma & Grandpa"
  → **GG**). With no name yet it keeps the leaf. **Wax Seal Initials** in Write overrides the automatic letters.
- **Your handwritten signature:** sign with a mouse, finger, or stylus under **Your Signature (Optional)**. It
  writes itself in under your sign-off when the letter opens.
- **A real postmark:** add a **Postmark Place**. The envelope's postmark and a larger stamp beside your sign-off
  show the place and date. A blank date becomes the day you download the card or copy its link.
- **Time-of-day light:** morning sunbeams, golden evening light, and a lamp-lit desk at night, following the
  reader's clock. **Time-of-Day Light** can also fix one time of day or turn it off.
- **Fixes:** text in open gifts is readable on the dark **Dusk** theme; long names on the envelope shrink to fit
  beside the postmark; the desk refits after closing the editor.
- **Every theme checked:** buttons, the letter's postmark, and the finale heading use a slightly deeper shade of
  the theme color so they stay readable on all 8 themes, gift labels are fully opaque once unlocked, and morning and
  evening light are softer on **Dusk**.

## Update 9: Fits the Screen

- **Whole desk on one screen:** on laptops and desktops the desk zooms down just enough (never below 72%) that
  every gift and caption fits without scrolling; phones keep the scrolling layout.
- **Headline stays clear** of the Create buttons and music button, even with a long name.
- **More room for the music player**, which no longer crowds the cider.
- **Letter higher on the desk:** the envelope sits centered in its space instead of resting on the gift box.
- **Phones:** the public sample leaves room at the bottom so the last caption clears the Create buttons.

## Update 8: New Home and Easier Reading

- The repo was renamed from `thanksgiving` to `letters`, and this card moved into the `thanksgiving/` folder
  beside the new [Happy Holidays](../../holidays/) card. Address: `lindenwang1.github.io/letters/thanksgiving/`.
- `SITE_URL` and the `og:image` tag point to the new address.
- **Easier to read:** gift labels, the subtitle, and the editor's help text are a little darker, meeting the WCAG
  4.5:1 contrast guideline (they measured about 4.0 before). Same fix as the Happy Holidays card.

## Update 7: Drink Pictures and Thankful-List Icons

- **Warm drink:** the desk keeps its cider mug, but the opened gift can now show **Iced Matcha**, **Coffee**,
  **Hot Cocoa**, **Tea**, or **Boba**, each drawn in the same soft style as the cider mug, or **your own photo**.
  Picking a drink suggests a matching title and message (for example "a matcha treat, on me") unless you've
  written your own.
- **Thankful list:** a line-by-line editor. Tap the leaf next to any line to give it a picture from the
  116-icon bank, or keep the leaf.
- Drink photos are embedded by downloads and `tools/make_card.py`; private links show the drawing instead, and
  the Send step says so.
- Older cards and links work unchanged: thankful lines can still be plain text.

## Update 6: Consistency Pass

- **Repo layout:** the site lives at the top of the repo again, so GitHub Pages (`main` / root) serves it at
  `lindenwang1.github.io/Thanksgiving/` and the existing `SITE_URL` and preview image stay correct. These notes and
  the screenshots moved to `docs/`.
- **New page theme and cover palette: Juniper** (soft teal with deep teal accents). Now 8 page themes and 12 cover
  palettes, with a matching new starter cover, **Fresh Air**. Chosen over a plum option because no other page
  theme is teal, and the autumn leaves stand out against it.
- **Icons:** removed four that didn't read clearly (Waffles, Gravy Boat, Gardening, Pottery), leaving **116**.
  The Brunch and Studio starter covers now use Croissant and Origami instead.
- **Privacy fix for `tools/make_card.py`:** scripted cards now get the same treatment as downloads from the
  editor: hidden from search engines, opened as a personal card, and no **Create a Thank-You** buttons.
- **Editor:**
  - Each step's title appears once, in the panel header, with a one-line description of the step.
  - The **Fully Private** note shows on Start and Send, where it matters.
  - **Send →** is now an outline button so **Continue →** is the clear next step.
  - Compact header on phones, leaving more room for the step itself.
- **Docs:** README rewritten to match the current card (themes, palettes, starter covers, all 116 icon names,
  layout, and hosting). Screenshots refreshed.

## Update 5: 120 Icons and Brighter Themes

- Added Mittens, Journal, Hot Cocoa, and Kite (120 icons at the time).
- Brightened the page themes toward light, warm, and pastel. Matching cover palettes; Lavender shows as
  **Petal** and Mist as **Soft Mist**. New **Petal** starter cover.

## Update 4: Icons and Themes

- **Captions:** rolled back the oversized gap from Update 3, keeping a small one (about 12px under each gift).
- **Icons:** added 16 (Yoga, Skiing, Waffles, Pretzel, Apple, Soup, Blocks, Darts, Flute, Gardening, Fishing,
  Pottery, Butterfly, Peace, Gravy Boat, Wheat), bringing the bank to 116.
- **Page themes:** Maple, Cider, and Mist added alongside Harvest (default), Cranberry, Sage, and Dusk, with
  matching cover palettes.
- **Starter covers:** Trail Day (Maple), Brunch (Cider), and Studio (Mist).

## Update 3: Shippable Polish

- Downloads are hardened: hidden from search engines, marked as a personal card, with the create bar and skip
  link removed. Cards opened from a private link are marked personal too.
- Send warns when the Cover path has no icons; cleaner private-link addresses; close-button focus ring;
  reduced-motion handling for the cover and captions.

## Update 2: Title Case and Polish

- Consistent Title Case on titles, step headings, buttons, sheet actions (**Open Me First**, **Open the Card →**,
  **See the Cover**), Send cards, and field labels. The letter, subtitles, and gift captions stay in sentence case.
- Quick Thank-You greeting fixed at **Happy Thanksgiving, You**; clearing the name falls back to it.
- Larger touch targets, step focus rings, scroll-to-top on step change, skip link, and labeled controls.

## Update 1: Create → Customize → Send

- **Guided steps** (Start → Write → Cover → Gifts → Send) replace one long editor.
- **Clear Send step:** download and private link side by side, in plain language.
- **Card Studio merged** into the Cover step: starter covers, the icon bank with categories and search,
  Surprise Me, and Re-Tilt.
- **Create buttons** on the public sample (**Create a Thank-You** / **Quick Default**), hidden on personal cards.
- Still one HTML file with no build step; `create.html` and `customize.html` are small entry pages.
- Body font changed to Source Sans 3, alongside Playfair Display and Caveat.

## Screenshots

| File | Shows |
|---|---|
| `media/tg-sample-desk.png` | Public sample with the create buttons |
| `media/tg-create-flow.png` | Step 1: choosing a path |
| `media/tg-write-step.png` | Step 2: Write |
| `media/tg-cover-step.png` | Step 3: starter covers |
| `media/tg-card-open.png` | The cover, as the recipient sees it |
| `media/tg-letter-open.png` | The letter after the cover flips |
| `media/tg-send-download.png` | Step 5: Send |
| `media/tg-private-card-open.png` | A downloaded personal card |
| `media/tg-create-send-demo.webm` | Create → download → open, recorded |

## Ideas for Later

1. **Sharing:** a QR code for the private link, the phone share sheet, and clearer photo-vs-link guidance on Send.
2. **New gift types:** a playlist, without breaking the one-file design (the voice note arrived in Update 12).
3. **More icons** as friends ask for them (pets, cities, niche hobbies).
