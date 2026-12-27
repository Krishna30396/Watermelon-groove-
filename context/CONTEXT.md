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
- $99 special: its full terms must be on the same screen as the price. Regular fee and offer dates are still missing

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
