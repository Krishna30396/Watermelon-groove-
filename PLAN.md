# Watermelon Grove Dental: home page first

December 25, 2026. Confidential until opening day.

## The goal

A home page that calms a nervous person, shows how carefully a crown is made, and lets them book. It moves with the scroll like an Apple product page. Vignesh reviews it on **January 8**, before any other page starts.

## Where the latest site stands

It is a strong base. The crown film already runs as one move from lamp to glove, and the $99, moon and watermelon scenes work. It does not match the handoff yet.

| Scene | Handoff | Latest site | What we do |
| --- | --- | --- | --- |
| 1 Lamp | "Take a breath." | "One of our dentists had a bad time at the dentist." | Ask which words win |
| 2 Water | Lamp light becomes the drop | A cracked tooth story comes first | Ask: keep the crack? |
| 3 Scan | "First, light." | "The tooth is trimmed, then scanned." | Ask which words win |
| 4 Block | "One block of ceramic." | "Then it's cut from a block of ceramic." | Ask which words win |
| 5 Glove | "The edge is everything." | "Look at the edge, where the crown meets the tooth." | Ask which words win |
| 6 Clinic | Space kept for the real video | Missing | **Build** the reserved space |
| 7 Doctors | Two large portraits | Present, new words | Keep; larger photos needed |
| 8 Aligner | "Barely there." | "Clear aligners are hard to see." | Ask which words win |
| 9 Night guard | "Sleep isn't a contact sport." | "Many people who grind their teeth don't know it." | Ask which words win |
| 10 Slice | "Go on. Bite." | "Battikha is Arabic for watermelon." | Ask which words win |
| 11 Offer | Full terms on the same screen | Full terms one scroll below | **Fix** |
| 12 End | "Come and sit by the lake.", dark | Missing; goes to a pale footer | **Build** |

The latest site also has four home sections that are not in the handoff: the first visit, cracked tooth choices, the treatment list and weekend hours. They interrupt the film. Our suggestion is to move them to their own pages or below the offer.

## Fix whatever Vignesh answers

1. Put the full $99 terms on the $99 screen, at 18 px. The offer stays off the live site until the regular fee and dates arrive.
2. Fix the booking form. Choosing "New patient special" makes the script say "an appointment for undefined".
3. Give reduced-motion visitors every caption. Several are hidden today, including scan, block and glove.
4. Make a phone film set. Today phones download the same opening film as laptops: about 12 MB as served, against a 4 MB limit.
5. Host the fonts ourselves instead of loading them from Google.
6. Use a darker focus outline. Pink on cream is 2.6 to 1, and it needs 3 to 1.
7. Give each page a real address, title and description instead of `#name`.
8. Add the map link and license numbers to the footer (license numbers still to come).

## Who does what

| Role | Job |
| --- | --- |
| **You** | Creative lead. Pick every direction, approve every asset, test on your phone, talk to Vignesh |
| Design check (agent) | Compares each finished scene with both documents. Reports only, never edits |
| Film and motion (agent) | Scene joins, timing, phone crops |
| Stills and production (agent) | Posters, icons, sharing picture, film compression |
| Claude (this session) | Builds the page and brings you the choices |

**How an asset gets made:** the agents bring two options, you pick or change one, it gets made, the design check reviews it, and you approve it. Nothing goes on the page without your yes.

## Your first picks

Decided December 25: go with the suggestion on all six.

| Decision | Option A | Option B | Chosen |
| --- | --- | --- | --- |
| 1. Clinic space until the real video | Pale sage screen with the words and a small "Reserved for our clinic video" label; the light slowly warms | Three plain color panels: the water, the door, the chair | A |
| 2. $99 screen | Giant centered $99, terms below | $99 on the left, full terms on the right; stacked on phones | B |
| 3. End screen | Plain dark screen, one line, phone and Book | Same words over the dark water from the night guard film | A |
| 4. Portraits for now | Full height, edge to edge | Smaller matched pair on sage and blush, so 700 px photos stay sharp | B now, A when larger photos arrive |
| 5. Sharing picture | Salt lamp | Watermelon slice on sage | B |
| 6. Doctors to aligner | Cream cools to sage as you scroll (code only) | A line of water runs into the aligner (new film frames) | A |

## Schedule

| Dates | Work | Done when |
| --- | --- | --- |
| Dec 25 to 27 | Open the website pack, your six picks, send questions to Vignesh | Questions sent as one list |
| Dec 28 to 31 | Run the prototype, project set-up, test 40 phone frames | Password-protected preview opens on your phone |
| Jan 1 to 3 | Scenes 1 to 5, as one unbroken move, with the phone film | Opening film 4 MB or less on a phone |
| Jan 4 to 5 | Scenes 6 to 9 | Design check passes each scene |
| Jan 6 | Scenes 10 to 12 and the footer | $99 and terms on one screen |
| Jan 7 | Real iPhone and Android, keyboard, reduced motion, speed | Every handoff speed target measured |
| **Jan 8** | **Vignesh reviews the home page** | He approves it in writing |

After approval: treatment pages (crowns first), then the doctors, your visit, new patients, membership and book. English goes live January 15. The other languages follow by January 31.

All wording will sit in one file, so a change of copy never means rebuilding a scene.

## Not checked yet

- Real phones. Our small-screen test in the browser did not display properly, so it tells us nothing.
- The inner pages were compared as text and code, not looked at on screen.
- Real iPhone and Android phones, Safari, screen readers and Lighthouse.

## Status, December 25

- All film scenes (1 to 5, 8 to 10) are on the home page, using the pack's films. Logo, icons and portraits are in.
- Opening film on a phone: 3.06 MB with every frame kept (limit 4 MB). All phone films together: 5.4 MB.
- To remake the film files: `python -I home/tools/encode-films.py pack home/films`
- Left on the home page: self-hosted fonts, sharing picture, clinic video, Vignesh's answers.
