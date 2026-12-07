# Happy Holidays: What Changed

A holiday card that opens in fall and turns into winter while the person reads it. It runs on the same
**Create → Customize → Send** desk as the [Thanksgiving card](../../thanksgiving/) and is private by default.
For how to use it, see the [README](../README.md).

## Update 17: Wide Photos, Whole (Current)

- **Wide photos fit their polaroid:** a wide photo now sits in a wide polaroid, like an Instax Wide, instead of
  being cropped to a square, so no one at the edge of a group photo is cut off. Tall and square photos keep the
  square frame, and the album stays the same height as you flip through.
- **Wide photos in the snow globe too:** a wide photo rises out of the snow in a wide frame, and comes out of the
  globe that way when taken out.

## Update 16: An Easier Snow Globe

- **Tap the glass to shake:** a tap anywhere on the globe shakes it, even after a photo has come up. Only a tap
  well inside the photo takes it out, so a tap near its edge no longer lifts it by mistake.
- **A small drag is enough:** sliding a finger or the mouse a little from side to side stirs the snow and brings
  up the next photo. Before, it took a long, fast drag.
- **A gentler shake on phones:** a light shake of the phone now counts, and it can shake again sooner.
- **Photos come up sooner:** the next photo starts to rise about a second earlier while the last flakes are
  still falling.

## Update 15: Cleaner Edges and a Steadier Desk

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
- **Tidier code:** unused variables are gone.

## Update 14: Little Touches

- **Snow that settles:** when winter arrives, little caps of snow settle on top of the envelope, the bag, the music
  player, the photos, the ticket, the gift card and the gift box lid.
- **A leaf comes to rest:** in fall, one leaf drifts down and rests on the envelope. It melts away when winter
  arrives, and stays away when leaves are turned off.
- **Gifts open from where they sit:** a gift's card grows out of the gift itself and folds back into it when
  closed, so it feels like opening that gift. The letter does the same with the envelope.
- **A lined envelope:** when the flap lifts, a plaid liner in the card's colors shows inside.
- **Letter paper:** the letter has a soft paper grain and a hand-torn edge. Browsers without that support keep the
  plain sheet.
- **A name tag on the gift box:** the box carries a small tag that says "for" and their name. A long name uses
  their first name and shrinks to fit.
- **Confetti in the finale:** the finale's burst of leaves or snow now includes confetti in the card's own colors.
- **A gentle tilt:** on a computer, the gifts drift a few pixels with the mouse, nearer gifts more, so the desk
  feels deep. On phones that share motion without asking, tipping the phone does the same. It pauses while a gift
  is open and stays off with reduced motion.

## Update 13: A Desk That Fits Its Gifts

- **Gifts lift on hover:** once the letter is open, pointing at a gift (or tabbing to it) lifts it a little, so
  it's clear what can be opened. Phones and tablets skip it, and it stays gentle with reduced motion.
- **A desk that fits the gifts that are on:** turn gifts on or off and the desk rearranges itself. Up to four sit
  around the envelope, two to a row, and the rest share the bottom row with the gift box. A row of one or two is
  centered under the envelope, a row of three or four spreads evenly, and gifts that are off leave no gaps.
  On phones, gifts stack two to a row with an odd one centered.

## Update 12: Final Touches

- **A P.S. on a letter-only card:** a card with no gifts shows its P.S. from the first read, and the footer shows
  the closing greeting instead of "0 of 0 Opened".
- **See the P.S. while writing:** with the editor open, the P.S. shows at the bottom of the letter as you type.
  Preview still hides it until every gift is open, the way they'll see it.
- **A closing line that matches the greeting:** once every gift is open, the footer says "Merry Christmas" or
  "Happy New Year" when the card uses that greeting, instead of always "Happy Holidays".
- **Notes brought up to date:** the READMEs mention the P.S., and the Thanksgiving README describes
  `customize.html` as it works today.

## Update 11: A P.S. and a Roomier Desk

- **A P.S. saved for last:** add an optional P.S. under the sign-off. Once they've opened every gift, a small "P.S."
  appears on the letter in the envelope, the envelope glows, and the hint reads "One More Thing: Your Letter Has a
  P.S." Reopening the letter shows it inked in under the signature. The sample card comes with one.
- **A centered bottom row:** when the snow globe sits beside the gift box, the pair is centered under the envelope,
  with the box nudged a little right.
- **Room on tall screens:** on a tablet held upright, the gifts spread down the page instead of huddling under the
  header, and the "Open Me First" note steps aside once the letter is out.
- **Notes that fit on phones:** short notes at the bottom of the screen stay on one line.
- **The smoke test checks the P.S.:** after opening every gift, it confirms the envelope glows, the P.S. appears,
  and the envelope settles once it's read.

## Update 10: Privacy and Safety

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

## Update 9: Polish and Fixes

- **Photos in the sample:** the sample card's Photos gift now shows illustrated snapshots instead of an empty frame,
  so the desk looks finished before you add your own. Making a card still starts with no photos.
- **A heads-up before sending an empty Photos gift:** if Photos is on but has no pictures, the Send step says so and
  suggests adding a few or turning the gift off.
- **Snow globe on wide screens:** with the ticket and gift card off (the default), the snow globe sits beside the
  gift box in the bottom row instead of leaving a gap.
- **Smoother on fast screens:** falling leaves and snow now move at the same speed on 60 Hz and 120 Hz screens, and
  the desk stops redrawing when nothing is moving. Crystal snowflakes are drawn once and reused, which keeps heavy
  snowfall smooth.
- **A balanced desk with gifts off:** turn off a few gifts and the rest fill the spots around the envelope,
  alternating left and right, instead of leaving holes where the missing gifts would be.
- **Off gifts are marked in the editor:** the Gifts step shows a small **Off** badge beside each gift that's turned
  off, so you can see what's included without opening every row.
- **Clearer warnings before sending:** heads-ups on the Send step, like an empty Photos gift, sit in their own tinted
  box instead of running into the privacy checklist.
- **Calendar invites:** the invitation's **Add to Calendar** file is named after the event when
  your message starts with one (for example "Cookie Swap" from "Cookie Swap: bring a dozen"),
  and folds long lines so every calendar app reads it.
- **Music:** after you switch away from the page and come back, the music picks up where it was instead of rushing
  through the notes it missed.
- **Winter waits for the reader:** if they switch to another tab before winter arrives, the change waits until
  they're back, so they see it happen.
- **Back closes a gift:** on a phone, pressing Back or swiping back closes the open gift instead of leaving
  the card.
- **Tidier line breaks:** on narrow phones, the subtitle no longer leaves one word on a line of its own.
- **Easier to read and use:** the music player's **Menu** label has stronger contrast, the editor's step bar is
  announced as navigation to screen readers, and the Fall and Winter switch is a labeled region they can jump to.
- **Clearer card-maker errors:** `tools/make_card.py` now says when it can't find the person's file, or where a typo
  breaks the JSON (line and column), instead of printing a Python traceback.
- **Fix:** making a card on a tablet, the desk now fits beside the editor panel instead of hiding its right-hand
  gifts under it, and the panel's steps and buttons no longer wrap awkwardly.
- **Fix:** on an iPhone or iPad, shaking the phone shakes the snow globe. The first tap on the globe asks to
  allow motion, as iOS requires; tapping works either way.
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
- **Fix:** a very long word or link in a gift, like a line in the grateful list, wraps instead of
  running off the sheet.
- **Fix:** the close button on the letter is tappable again on phones (the letter's cover was sitting over it).
- **Fix:** tapping the envelope twice quickly no longer opens the letter twice.
- **Fix:** on phones, **Create a Card** and its partner button sit centered in one row at the bottom instead of
  sliding off to the side.
- **Fix:** on the Dusk theme, the create buttons are readable (they were light text on a light button).
- **Fix:** the Gifts step in the editor no longer shows a second Send button next to Continue.
- **Fix:** the snow globe's **Shake It Again** button is centered until there's a photo to take out, instead of
  sitting beside an empty space.

## Update 8: Your Voice, and Notes on the Back

- **A voice note in the letter:** record one right in the editor (Write → **A Voice Note**), or attach an audio file.
  In the letter it sits by your sign-off as a little voice memo: a play button, a waveform drawn from your
  recording, and a timer. The waveform fills in as it plays, and the background music pauses and comes back after.
  **Words Beside the Play Button** defaults to "hear it in my voice". Up to 3 minutes. It's saved inside the
  downloaded card (private links can't carry it, and the editor says so).

![The voice note by the sign-off](media/hol-voice-note.png)

- **Take the photo out of the snow globe:** once a photo has developed, tap it (or **Take the Photo Out**) and it
  lifts out of the glass, bigger, so it's easy to see.
- **A note on the back:** give a globe photo a note and a little folded corner shows on it. Tap the lifted photo to
  turn it over and read your handwriting on the back; tap again to put it back in the snow. Shaking (or Escape) puts
  it back too. Longer notes get smaller handwriting so they always fit, up to 220 characters. Add notes in Gifts →
  Snow Globe, under each photo.
- **Recording details:** leaving the Write step mid-recording stops the microphone and keeps what you recorded,
  and a voice note playing in the editor stops when you change steps. Recordings from browsers that don't report a
  length (some Chrome versions) still show the right time and waveform.
- **Fix:** private links now leave out uploaded snow globe photos (and say so) instead of making the link huge.

![Taking the photo out and turning it over](media/hol-globe-note.png)

## Update 7: A Photo in the Snow Globe, and a New Cover

- **A photo rises out of the snow:** shake the snow globe, and as the snow settles an instant photo rises out of the
  snowy mound inside the glass. It starts dark and blurry and slowly develops into full color while the last flakes
  fall in front of it. Its caption appears on a small brass plaque on the wooden base, then your message fades in.
- **Shake for the next one:** add several photos and each shake sinks the current photo back into the snow and
  brings up the next. Dots under the globe show how many there are.
- **The desk keeps it:** after you've seen a photo, the little globe on the desk keeps it standing in the snow.
- **Their name in the frost:** with no photos, the glass fogs over as the snow settles and their name appears
  in the frost, as if someone traced it with a finger. **Words in the Frost** changes what it says.
- **Settings:** Gifts → Snow Globe → **When the Snow Settles** (A Photo Rises Out of the Snow, Their Name Appears in
  the Frost, or Just the Message) and **Photos in the Globe**. Leave the globe's photos empty to use your Photos gift.
  The public sample uses a built-in illustrated snapshot; new cards start without it.

![The photo rising and developing in the snow globe](media/hol-globe-reveal.png)

![Their name in the frost when there are no photos](media/hol-globe-frost.png)

- **A new cover:** the cover is now a small illustrated scene instead of icons on a flat page:
  - A **pine garland with colored lights** and a bow across the top. On the letter, the lights twinkle, snow drifts
    down the card, and a soft shine passes over the title.
  - **Rolling snowy hills** with little pine trees, and a fine double-line frame.
  - **Die-cut stickers** with a soft shadow and a glossy edge. The spotlight icon gets a glow and a few sparkles.
  - **Personal details:** a **ribbon with their name** ("For Sam"), their **initials on a small wax seal** under the
    title, and a line with your name, your town, and the season and year ("From Linden · Berkeley · Winter 2026").
    The seal and town come from **Wax Seal Initials** and **Postmark Place** in Write.
  - Titles use the site's serif (Playfair Display) and the ribbon uses the handwriting font.
- **Cover settings:** **Small Line Above the Title** (default "Warm Wishes") and **Name Ribbon & Details**
  (show or hide). All 17 starters, 17 palettes, 3 icon styles, and 1 to 9 icons were checked, including the dark
  Dusk palette.
- **Match Page Theme follows the season:** a cover set to **Match Page Theme** uses the fall theme's colors in fall
  and the winter look's colors in winter. If the season turns while the cover is open (a tap on Fall / Winter), the
  cover fades to the new colors. Five new cover palettes match the winter looks: **Frost**, **Evergreen**,
  **Hearth**, **Candlelight**, and **Nordic Night** (Cranberry already matched). You can also pick them directly.
- **Readable ribbons on every palette:** the ribbon's lettering switches between light and dark, whichever reads
  better on that ribbon color (the light blue Nordic Night ribbon now uses dark lettering).
- **Fix:** winter covers showed a maple leaf under the title. They now show a snowflake (or the seal).

![The new holiday cover](media/hol-cover.png)

![Match Page Theme: the same cover in fall and in winter](media/hol-cover-seasons.png)

## Update 6: Personal Touches

- **Wax seal with their initials:** the seal on the envelope now carries the recipient's initials ("Sam Lee" →
  **SL**) in the season's wax: red in fall, blue in winter. It still cracks in two when the letter opens. With no
  name yet ("You") it keeps the leaf or snowflake. **Wax Seal Initials** in Write overrides the automatic letters.
- **Your handwritten signature:** sign with a mouse, finger, or stylus under **Your Signature (Optional)**. In
  the letter it writes itself in under your sign-off, stroke by stroke. **↶ Undo** and **Clear** are beside the pad.
- **A real postmark:** add a **Postmark Place** (for example Berkeley, CA). The envelope's postmark and a larger
  stamp beside your sign-off show the place, the date, and the greeting (Happy Holidays, Merry Christmas, or Happy
  New Year). Leave the date blank and the card is stamped with the day you download it or copy its link.
- **Time-of-day light:** the room follows the reader's clock: soft sunbeams in the morning, plain daylight in the
  afternoon, golden light in the evening, and a dim room with a warm lamp over the desk at night. **Time-of-Day
  Light** can also fix one time of day or turn it off.
- **Snow globe gift:** a new gift (on by default) with a **Cozy Cabin** or **Little Tree** inside. Opening it
  shakes it, and your message fades in as the snow settles. Tap, drag, press Enter, or shake a phone to do it
  again. On the fall desk, leaves swirl instead of snow. The desk fits it beside the gift box, so even with the
  invitation and gift card on, everything still fits one laptop screen.
- **Fixes:** text in open gifts is readable on the dark **Dusk** fall theme; long names on the envelope shrink to
  fit beside the postmark; the desk refits after closing the editor; a switched-off gift no longer leaves an empty row.
- **Every theme checked:** all 8 fall themes, all 6 winter looks, and every pairing of the two were reviewed.
  Buttons, the letter's postmark, and the finale heading use a slightly deeper shade of the theme color so they
  stay readable on every theme (Cider, Sage, and Hearth were too light before), and gift labels are fully opaque
  once unlocked. **Dusk** no longer leaks into winter: its glowing embers and orange panel buttons stop when winter
  arrives. Morning and evening light are softer on the dark looks (Dusk, Candlelight, Nordic Night).
- **Holiday Greeting fix:** changing it (or the custom / fall greeting) no longer stops partway with an error, so
  the postmark wording follows it and the draft saves.

## Update 5: Fits the Screen

- **Whole desk on one screen:** on laptops and desktops the desk zooms down just enough (never below 72%) that
  every gift and caption fits without scrolling. It re-fits on resize, when gifts are turned on or off, and when
  the headline changes. Phones keep the scrolling layout.
- **Headline stays clear:** if a long name would run under the Fall / Winter switch, the Create buttons, or the
  music button, the header moves down just enough to clear them.
- **More room for the music player:** it sits a little lower and to the right, so it no longer crowds the drink.
- **Phones:** the public sample leaves room at the bottom so the last caption clears the Create buttons.
- **Letter higher on the desk:** the envelope sits centered in its space instead of resting on the gift box.
- **Song choices:** Gifts → Music → **Built-In Song** offers the original Winter Lullaby plus four public-domain
  tunes on the same soft music box: Silent Night, Jingle Bells, Deck the Halls, and Auld Lang Syne (for New
  Year). The subtitle follows the song unless you write your own.
- **A warmer finale:** a small hand-drawn ornament (pine and holly in winter, leaves in fall, with a heart) sits
  above the closing message.
- **Snow:** flakes fade while they drift behind the headline, and on the light winter looks the crystals are a soft
  blue so they show up on pale paper.

## Update 4: Ready to Be Copied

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
