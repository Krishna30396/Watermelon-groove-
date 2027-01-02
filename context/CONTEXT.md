# Project context
Last updated December 27, 2026.

## The job
A website for Watermelon Grove Dental, a new office in Sugar Land, Texas, run by two general dentists, Dr. Jude Roy (BDS, DDS; English and Tamil) and Dr. Karmen Battikha (DDS; English and Arabic). Questions go to Vignesh in one list, never to the doctors.

## Dates
- Dec 31: questions to Vignesh; prototype on a password-protected preview
- Jan 8: home page reviewed on a real iPhone and Android
- Jan 14: other pages. Jan 15: English live. Jan 31: Spanish, Tamil, Arabic
- Feb 14, 2027 (Sunday): opening day

## Confirmed facts
- 281-71-MELON, 281-716-3566 (`tel:+12817163566`)
- 7215 New Territory Blvd, Suite 200, Sugar Land, TX 77479
- Saturday and Sunday, 8 to 3. Weekday hours are not confirmed
- $99 special: its full terms must be on the same screen as the price. Regular fee and offer dates are still missing. Sri Krishna removed the "to be confirmed" box from the page (Dec 28, 2026), so this is tracked here and in `questions-for-vignesh.md` (question 10)

Anything not listed as confirmed is shown on the page as "to be confirmed", never guessed.

## Rules
- Previews need a password and must be hidden from search engines. No passwords or keys in code
- No ad pixels, chat widgets or recorders without Vignesh's written yes
- Forms ask only for name, phone, preferred time and general reason. Never send them by plain email or keep them in a spreadsheet
- No stock photos, no Instagram pictures, no computer-made rooms, buildings or people. Computer-made objects are allowed and disclosed in the footer
- Never redraw, recolor, crop, stretch or animate the logo
- Don't write: best, painless, same-day, guaranteed results, or claims about strength. No drills or needles

## Brand
- Colors: cream #FEF7F1, pale #E2EAD3, light sage #C9D4B5, sage #809761, leaf #2F4A3B, night #121B14, blush #F8C1C3, watermelon pink #ED757E, dark red #B93A47, seed brown #6B2C24
- Fraunces 400 for headlines, letter spacing about -0.035em. DM Sans for text, 18 px or larger
- Doctors' wishes: calm opening from the salt lamp, light colors with dark only in film scenes, sage and soft pink, watermelon and tooth together in the logo
- Watermelon is the signature (name, logo, phone, one film), not wallpaper

## What was decided, in order
1. First build copied the supplied prototype. Rejected
2. Four directions were drafted. A and C were liked; a personalized page, D, was chosen
3. Redesign: lamp opening, six "What brings you in?" choices, home page cut from about 19 to 10 screens, each treatment page with its own opening
4. Three heroes (tooth as watermelon, meet the doctors, weekend dentist). Rejected: the hero must be about the visitor
5. "Eat the apple. See the dentist anyway." was chosen and shown in five settings
6. The fruit was questioned, because the brand is watermelon. More sarcastic lines were requested
7. December 27: six-section home page, one visitor question each: hero, What's going on, You see it then you decide, $99, Two dentists, Saturday or Sunday. Buttons are 44 px tall; the standard is WCAG 2.2 AA

8. December 27: treatment pages rebuilt below their openings. Research found the old lower halves were the same text blocks on every page

## Where it stands
- **Hero line:** "Eat the apple. Visit the dentist anyway."
- **Hero picture:** a still picture: the whole watermelon slice (img/slice-hd.webp, from home/tools/hdslice.py) tilted, with the bitten apple tucked under its right edge, away from the text. No motion, by request
- **Section joins (Rivian as the reference):** the 3D scan arrives as a rounded card and opens to full screen. Sections meet at clean edges: the user tried and rejected blending one background into the next
- Doctors section: plain green band from the business card. A whole watermelon rolls from it down to booking and opens there
- $99 fine print is 14 px by request (the brand notes ask for 18 px or larger)
- `home/site/index.html` is the new page (`src/start.html`, `start.css`, `start.js`). The older lamp page is `home-lamp.html`
- The text in sections 2 to 6 is temporary; the project owner is writing the final text
- **Treatment pages** (`src/open-*.html`, `src/drawings.mjs`, `treat.css`): one drawing explains each idea. Crowns: the cap comes down, the crack runs deeper. Aligners: crowded teeth move into line, a day with trays. Night guards: teeth wear flat and stay flat, beside a guard. Cleanings: the gap a toothbrush misses. Emergencies: no pictures, 911 line first, numbered steps, open or closed in Texas time
- Supplied treatment words are unchanged; our own draft lines sit under "added" in `src/treatments.json` until a dentist approves them
- **Private preview:** `home/tools/pack-preview.mjs dist` makes a flat copy with the films as MP4 for a claude.ai artifact
- Not done: real phone and Safari tests, screen readers, speed test, own font files (Google Fonts are temporary), password-protected hosting, booking system
- Doctors still need to approve all new wording, above all the emergency advice
- The two source PDFs ("What the doctors asked for" and "Website handoff") are not in this repository

## Header panels and tooth film (Dec 28, 2026)
- Header: headings centred; each opens its own panel in one sheet. Words in `home/site/src/panels.json`, styles in `home/site/header.css`, script in `core.js`. One-line titles, two sentences at most
- Card pictures: `home/crown-film/cards.py` (Blender), then `python home/tools/cards.py <PNG folder>`. One object and one colour per card
- The $99 is not shown in the Cost panel, because its full terms must sit beside it
- The Blender tooth film (`home/crown-film/film.py`) was rejected by Sri Krishna: no Blender from now on. The header card pictures were made with it before that
- Vercel: `vercel.json` builds and serves only the six finished pages

## Tooth and map sections (Dec 28, 2026)
- Tooth: `home/site/tooth3d.js` draws it live in the browser (still, blueprint, enamel, slow turn) with no background. Transparent copies are in `home/tooth/`
- Map: `home/tools/map.py` makes `img/map.svg` and `src/map.json` from OpenStreetMap files; `map.css` and `map.js` run it. The credit link must stay
- Each day shows only offices whose listed hours include it. Of 46 offices, 11 list hours, 4 list Saturday and none lists Sunday. Never write that the others are closed until someone has checked
- To be confirmed: other offices’ hours, our exact pin (placed by house numbers), all words in both sections

## "You see it" section: one circle, four things (Dec 28, 2026)
- Sri Krishna picked idea 1 of 4: hand mirror, 3D scan, cup of tea, stop button. It is one live 3D shape that keeps changing with the scroll (`home/site/round.js`, `round.css`), with layers in front and behind moving at different speeds. After "stop" nothing moves
- It replaced the dark crown film and its card-to-full-screen opening on the home page. The film files stay, because the crowns page uses them
- Words are unchanged. Four stills (`img/round-1..4.webp`) show when motion is off or 3D is not available
- Check page: `home/tools/round.html?p=.1,.5`

## Removed: 3D tooth section and changing circle (Dec 28, 2026)
- Sri Krishna removed both: "it looks childish". The files are in `home/set-aside/` and are not part of the site
- The realistic crown film is back in "You see it". Avoid toy-like 3D from now on

## Map scroll and four visit cards (Dec 28, 2026)
- Map: starts full screen with every marker, shrinks to the right with the scroll, then the question "But are they open when you need them?" shows on the left. Markers leave (Saturday, then Sunday) and the answer is "We’re open Saturday and Sunday. 8 to 3, on New Territory Blvd." DRAFT WORDS. Code: `home/site/map.js`, `map.css`
- "You see it. Then you decide." is now a dark row of four cards (class `visit4`), layout idea from Sri Krishna: words on top, picture growing out of the bottom edge. Pictures are the realistic stills we already had: tooth in water, scan, moon, salt lamp. Phones swipe sideways
- Words are the same as before; the first sentence was split into a card title and a line. The crown film is no longer on the home page, only on the crowns page
- Sri Krishna may supply their own card pictures with seamless backgrounds. Card colour #101814, section #060A08

## Map text and card drawings (Dec 28, 2026)
- Map: no Saturday/Sunday bar. Big text on exactly two lines, details small (18px), source note 14px
- The four visit cards will get drawn illustrations (idea B) instead of the photos. Sample of card 1 (eye and magnifying glass) is in `home/drawings/`, view page `home/tools/card-sample.html`. Waiting for Sri Krishna’s OK before the other three: phone with a tooth, two doors, raised hand

## Old-file mix-up fixed, card drawings in place (Dec 28, 2026)
- Sri Krishna saw the new page with old style files. `pack-preview.mjs` now puts a content code in every CSS and JS file name, so old and new can’t mix
- The dentists’ photos were squeezed because the header used the class name `in`. It is now `.panel .in`. Don’t use short class names like `in` or `four`
- The four visit cards use drawings: eye, phone with tooth, two doors, raised hand. Sources: `home/drawings/look.py` and `draw.py`; copies in `home/site/img/draw-*.svg`

## White header, names, no "to be confirmed" notes (Dec 29, 2026)
- The header is a white rounded bar, 8px from the edges, that never changes colour or hides. Page openings start at least 104px down
- Each dentist’s name is centred under their own photo: one line for the name, one for the languages (phones break the name in two)
- Sri Krishna asked for all "to be confirmed" notes to go. Missing facts live only in `questions-for-vignesh.md`; still never guess them

## New pink opening (Dec 30, 2026)
- Sri Krishna’s higher-up rejected the site’s colours and pictures. New direction, from a reference: pink card, huge white sans headline, giant glossy tooth with a tiny crew using soft tools, a happy person with a board at bottom left, a round button on the bottom edge
- Built as a separate page, `home/site/smile.html` (`src/smile.html`, `smile.css`, `smile.js`). `index.html` is unchanged. The header is clear at the top and becomes the white bar on scroll
- Pictures: instructions in `home/tools/hero-pictures.md`; save as `home/site/img/hero-tooth.webp` and `hero-cheer.webp`. Computer-made people are a DRAFT to show Vignesh, not approved
- The reference’s “98%” and “+2k” were not copied: no invented numbers. The headline and small text are drafts

### Pictures of the pink opening (Dec 30)
- Google/Gemini is not used. The giant tooth, crew and tools are modelled from scratch in `home/hero-scene/` (`scene.py`, `stage.py`; saved clothes in `cloth/`; `sim.sh` re-dresses the crew, `test.sh` makes quick looks). Result: `home/site/img/hero-tooth.webp`.
- Wide screens show the real portraits of both dentists behind the board, with only the white background removed (`portrait.py`, `portrait-jude.py`). Nothing on either person was changed. Phones and upright tablets show the small circles by the headline instead, never both (user's choice). Results: `hero-cheer.webp`, `hero-jude.webp`.
- Second colour on the pink page is our own green #2F4A3B with cream on it (buttons, arrow). The user rejected the yellow-lime. The portraits are square photos: keep width and height equal.
- `smile.html` is separate; `index.html` still has the old opening, and the packed online version does not include the pink page yet.
- Vignesh needs to approve: the computer-made crew, using the portrait this way, and the headline.
- Treatments section (`src/care.html`, styles in `smile.css`): five cards that widen on hover or keyboard focus, in the pink colours; pictures from `home/hero-scene/care.py` (`care.sh` renders all five). Heading "What we can do for you" is a draft.

### Pink page, rest of the sections (December 30)
- `src/rest.html`, `pink.css`, `pink.js` hold everything below the five cards. The words match `start.html` except small labels in the map section. The pink page no longer loads hero.css, start.css or map.css; `index.html` still does.
- Map section follows the user's reference: big bold words top left, opening hours + live Sugar Land time + green "Book a visit" tile below, map on the right. The full-screen-to-right scroll motion stays (`map.js`). `img/map-rose.svg` is made by the build from `map.svg`.
- Left out on purpose: the old photos in "What's going on?" and the rolling watermelon in booking (old look, rejected by the higher-up). The header's drop-down menus still use the old pictures.
- LATER THE SAME DAY: the user had both the map section and "Saturday or Sunday?" removed from the pink page. Copies: `home/set-aside/pink-map-and-days` (plus `map.js`, still used by index.html). Book buttons and "Hours" now lead to the page end (`#book` phone button, `#when` footer).
- Booking page `book.html` (`src/book.html`, `book.css`, `book.js`), after the user's calendar reference. Only Saturdays and Sundays from February 14, 2027 can be picked, 8 to 3. One-hour steps are an assumption to confirm. It sends and stores nothing: it ends in a phone call until Vignesh picks a booking system. Every Book button on the pink page opens it.
- Header menus on the pink page use rose glass pictures: `hero-scene/menu.py` + `menu.sh` -> `img/menu-*.webp`; the four treatments reuse `care-*.webp`.

### Pink page changes (December 31)
- Hero: no box. The pink is the page background and fades into the next section's colour. The doctors' photos are out of the hero for now ("let's just see without it"); they stay in the doctors section and the menu.
- Hero: headline on two lines ("Be Kind To / Your Smile"), small text 18px white, header words white on the pink and black once the bar is white (all the user's choice). OPEN: white on rose is 3.1:1, below WCAG 2.2 AA (4.5:1) for text this small; a deeper rose would fix it, user to decide.
- Green is now `#3B7A4A` (hover `#2F653C`); the user found `#2F4A3B` too dark.
- The map section is back at the end of `src/rest.html` with new DRAFT words: "Where do you go on a Sunday?" then "Find us in Sugar Land." The user had wanted new words, not the map gone. "Saturday or Sunday?" stays out.
- Order (user's choice): hero, "What's going on?", "You see it. Then you decide.", treatments (five cards), $99, dentists, map. The treatments section is plain white edge to edge, not a box.
- Header: one layout for both states; only colours change, all over `--turn` (.75s). Never let the logo or Book button move or resize.
- The pink page is now the main home page: `index.html` (built from `src/smile.html`, `care.html`, `rest.html`). The fruit home page moved to `home-fruit.html`. `smile.html` only forwards to `index.html`. `pack-preview.mjs` packs index, book and the five treatment pages.
- Header Book button: white with a green circle on the pink, green with a white circle on the white bar. The "Book a visit" button under the treatments is pink `#C7325F` (white text needs this deeper pink to be readable).
- Header Book on the treatment pages opens `book.html`, except on emergencies, where it stays on the page.
- Header menus (user's rule): big one-line titles, small text of two lines at most on every screen from 360px up. Right-side links have no underline; hovering or pressing shows a grey rounded container.
- Menu cards are light grey `#F2F1F1` with black words; pink fades in on hover, focus and press (user's Rivian reference). Only the two dentists' cards stay rose and green.

### January 1, 2027
- $99 section: list, lines and "for your first visit" are white; the small legal terms stay dark so they can be read.
- Hero headline is bigger (118u, still two lines). Next: a girl in a pink dress holding the "Feb 14" board, bottom left, as in the reference. Sri Krishna supplies the picture; the description is in `home/tools/hero-pictures.md`. If she is computer-made, Vignesh must approve.
- WORDING (user's choice): calm, polished tone like mercadodentalstudio.com. Graceful full sentences, short confident headings, "Book your visit" everywhere, no jokes, no pressure. Their sentences are not copied, and no superiority claims ("best", "exceptional") or facts we don't have.
- All words on the home, booking and treatment pages and menus were rewritten this way. Unchanged on purpose: the headline, the full $99 terms, and the emergency first-aid, 911 and ER words. Menu names: Treatments, Your visit, Fees, Our dentists, Hours.
- Old words: `home/set-aside/words-before-mercado`. The handoff says not to rewrite given copy, so Vignesh must approve the new words.
- Cards in "What Brings You In?" have one picture each (glass tooth, hourglass with pearls, clear aligner, porcelain tooth with brush). Sri Krishna asked us to make them, without Blender: they come from our own browser light renderer in `home/card-art/` (`node card-art/serve.mjs`, then `render(i,1200,1400,true)` in the page). Clear background, so the card colour comes from `pink.css`. Site files: `site/img/brings-*.webp`. Card 4 is blush #FCE8EC.
- Footer on every page except booking follows Sri Krishna's "otto" reference: one bold colour, thin lines (its centred Book button was removed at Sri Krishna's request) between logo, Menu, Treatments, Visit us and Your first visit. Styles at the end of `site/header.css`, markup in `build.mjs`. No social links: none were given.
- Hero girl added (`home/site/img/hero-girl.webp`, picture supplied by Sri Krishna, already cut out; not altered). The "Feb 14" board is real text behind her, and her hand closes over its lower edge. She is on desktop and phone. Computer-made, so Vignesh must approve.
- Map on the home page: scrolling only moves the map from full screen to the right side. Then `site/near.js` plays by itself: "Dentists Near You" (45 markers pop in), "But on the Weekend?" (Saturday, then Sunday: they leave), then our pin, address, hours and booking. Keep it under 5 seconds (WCAG 2.2.2). Background is plain white, no container. Data: 45 offices on OpenStreetMap, 4 list Saturday hours, none list Sunday. DRAFT WORDS. The older `map.js` only serves the old fruit page. The page cannot be scrolled past the map until the story is over (the footer is put away until then).
- **Header on all pages:** look lives in `site/bar.css` (class `rosy`), menus filled by `rosy()` in `build.mjs`. **Booking page:** white with green words and boxes; the Book arrow circle grows to white first (end of `core.js`).
- **"See Clearly" is now a walk through the visit** (`.tour`, `site/walk.js`): still panel, four steps by scroll. **"What Brings You In?" is now open** (`.brings` in `pink.css`): four large pictures, no boxes, readable without clicks (user approved on 2027-01-01). The old four cards are in `home/set-aside/pink-four-cards`.
- The walk's heading is now "Your Visit, Step by Step" (DRAFT WORDS). The user found "See Clearly. Decide Freely." unclear: headings should say plainly what the section is.
- **One heading size everywhere (user was firm about this):** all section titles use `.head5` in `pink.css` (small line, title clamp(40px,4.2vw,64px) weight 500, small line, centred). The dentists and map titles sit in a left column but use the same size. "What Brings You In?" is now small equal pictures with words beside them, 2 by 2.
- User asked for NO secondary text under section headings; the small line above stays. Price, dentists and map now have headings too (DRAFT WORDS): "Know the Cost Before You Begin", "Meet Your Dentists", "Where to Find Us". The four "What Brings You In?" items sit on white cards with pink picture tiles.
- **Second home page `slides.html` (Jan 2, 2027, not chosen yet):** Sri Krishna asked for a version built on Vignesh's own films and photos, slide-like and minimal, same pink theme and topics. Source `src/slides.html`, `slides.css`, `slides.js`, media in `slides/`. `index.html` is still the main page. `pack-preview.mjs` now includes it.
- `.reasons` is the class of the "What Brings You In?" cards. It was `.open`, which clashed with the header's open state and broke the desktop menus. Don't use `.open` for page content.
- The $99 terms had lost the supplied last sentence ("The dentist confirms at the exam whether a routine cleaning is right for you."). It is back, in `build.mjs` TERMS.
- Ask Vignesh about `slides.html`: films that play by themselves (the crown scan in "What Brings You In?", the booking slice, the treatment round) and the gloved hand for Emergencies.
- `slides.html`, Sri Krishna's placement (Jan 2): the salt lamp belongs on the opening (calm), the crown scan plays by itself in "What Brings You In?", and "Your Visit" is the original section with its four drawings (taken from `rest.html`). The lamp is the whole background of the opening, not a window. A green "Book your visit" button under the four answers.
- `slides.html`, later on Jan 2: the lamp stays still (no zoom), the "What Brings You In?" heading sits above the picture panel, never on it, the $99 band has no heading and is short, and the small lines under the answers and treatments are 13px (17, then 15, were too big for Sri Krishna).
- `slides.html`, Sri Krishna's next round (Jan 2): the hero and "What Brings You In?" are one dark ground (`#0b100d`), no pink between them and generous space around the text, the button and the bottom. The "Your Visit" heading sits inside the pinned container (moved there by build.mjs, only on this page).
- `slides.html`: the $99 section is a full screen again (Sri Krishna: the short band felt too small), still without a heading, with a much larger $99 and all its terms on the same screen.
