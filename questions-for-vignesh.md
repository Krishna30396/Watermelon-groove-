# Questions for Vignesh (draft)

Hi Vignesh, the home page has moved to a new direction, and these are my questions in one list.

**The new direction: I need a yes before going further**

1. The handoff says to match the prototype's words and timing. The new home page doesn't. It has six sections: the hero, "What's going on?", the 3D scan, $99, the two dentists, and booking. Do you and the doctors agree to this direction?
2. The first screen no longer opens on the lamp. It shows a slice of watermelon and a bitten apple with "Eat the apple. Visit the dentist anyway." Is that all right?
3. You asked to review the home page before the other pages start. The treatment pages are now drafted too, so you can see the direction whole. Is that all right?
4. There's no clinic scene yet, because we have no real video. Should I add a marked space for it now, or wait?
5. The text in home sections 2 to 6 is temporary. I'll send the final words for the doctors to approve.
6. The treatment pages keep the doctors' seven steps in order, but each opens in its own way. On the aligner page, visitors drag a slider to play the film instead of scrolling. Is that all right?
7. The five treatment pages use the draft wording in the pack. Can the doctors approve it? I changed one crown step to "shaped from one solid block" until the milling machine runs.

**Safety and price**

8. What should someone in pain do midweek, or before we open on February 14? I wrote: "If we're closed or not open yet, don't wait for a call back. For a knocked-out tooth, a swollen face or pain that wakes you, find an open dentist today. If you can't, go to an emergency room." Do the doctors approve this, and will anyone check messages?
   - See the emergency questions at the end. They are the most urgent ones here.
9. Does someone in pain get the $99 exam? The draft says the exam price is given by phone.
10. The $99 can't go live without its regular fee and offer dates. What are they, and what does the "3D scan" cover?
11. Which insurance plans are accepted?

**Facts still missing**

12. Weekday hours, license numbers, the owner's legal name and the privacy policy
13. The price, time in the chair and number of visits for a crown, aligners, a night guard and a cleaning. Nervous patients ask for these most, and the pages leave them out until you send them
14. The booking system
15. Is the water behind the office a lake or a river?
16. Larger portraits (ours are 700 px), and whether the university crest on the coats may be shown
17. Clinic video with written permission

**Design and technical**

18. Which colors are right? The Book button is #ED757E in the handoff and #F67183 on the site. Seed brown is #6B2C24 in the handoff and #5A211B on the site.
19. The rules say no computer-made people. Is the gloved hand in the crown film still fine?
20. Who can check the Tamil and Arabic greetings?
21. Is your choice of hosting fine to start with? Please send repository and hosting access. Film requests should stay out of the server logs, because they can hint at what a visitor picked.
22. My title and description for Google: "Watermelon Grove Dental | Dentists in Sugar Land, Texas" and "Watermelon Grove Dental opens in Sugar Land, Texas on February 14, 2027. Two dentists, a calm visit and care explained in plain words." Can you approve or change them?

**Please check these on your latest site**

23. The preview link opened for me without a password. The handoff asks for one on every preview. Do you want to change that?
24. These are on the site but not in either document. Are they confirmed?
    - "Owned by Karmen Battikha Dental PLLC"
    - Where each doctor trained, and the direct quotes from both
    - Two weeks for a temporary crown
    - Paying monthly, and what the membership covers
    - Treatment times and how long things last, such as "5 to 15 years"
25. It has pages for cavities, root canals, missing teeth and gum disease. The doctors' document says to ask first. Are they approved, and should I build them too?
26. Should membership be its own page with plans in columns?
27. Some pages mention drilling, for example "You'll hear a whine". Is that all right, given the no-drills rule?

**Treatment pages: safety first**

The supplied steps, reasons and answers are on the pages word for word, with three exceptions: the crown step in question 7, the emergency hours text in question 8, and the section titles in question 41. I added short draft lines where checking against dental and health sources showed a gap. They sit apart under "added" in `home/site/src/treatments.json`, so each is easy to change or remove. A dentist must approve all of them.

28. **Emergencies, order.** The handoff puts the phone number first. I put the 911 line above it, because someone who can't breathe should not call us. Is that all right?
29. **Emergencies, before opening.** Until February 14 the page says "We are not open yet" in large type and makes your number small. The same happens whenever you are closed. Will anyone answer the phone, and what does the voicemail say?
30. **Emergencies, knocked-out tooth.** "Call us. Then do this." is the wrong order here: the tooth should go back in, or into milk, before the call. I added "Do this before you call". Would the doctors change the headline? One option: "Do this first. Then call a dentist."
31. **Emergencies, new lines to approve:** never put a baby tooth back; don't put a tooth back if the person is drowsy; the longer list of reasons to go to an emergency room; what an emergency room can and can't do; no super glue.
32. **Emergencies, promises.** Will new patients be seen in an emergency? Will the exam price really be given by phone?
33. **Night guards, snoring.** Grinding can come with sleep apnea, which a guard does not treat. I added "Do you snore? Tell us." Do the doctors agree?
34. **Night guards, promises.** "Quieter nights for your teeth" and "It takes the wear so your teeth do not" could be read as promised results. Softer: "It helps protect your teeth from the wear." "Most people need a few nights" had no source I could find.
35. **Crowns, a missing step.** Nothing supplied says the tooth is numbed and shaped, and that shaping can't be undone. I added it. Is it right for how you work, and is there a temporary crown?
36. **Crowns, after care.** "Tender for a few days. If it is more than that, call us" may worry people for nothing: hot and cold can bother a tooth for a couple of weeks. The signs to call about are missing: getting worse, swelling, a bite that feels wrong.
37. **Crowns, cracks.** I found no source for "quiet for months". Suggested: "A crack can stop hurting and still get worse."
38. **Aligners, daily life.** I added that trays come out for any drink but water, and that a new set can feel tight. Do you use small bumps on the teeth to hold the trays? People should know before they start.
39. **Cleanings.** "Twice a year" is custom more than proven; "It depends on your mouth" is the stronger half. "The visit that keeps the others short" may read as a promise. "What has changed since last time" leaves out new patients, who are everyone at opening.
40. **Drawings.** The pages below each opening use simple drawings of teeth. Can a dentist check they are right?

41. **Titles.** I used the visitor's own questions in place of the supplied titles: "What will happen to me?" for "How it goes", "Do I need this?" for "Why you might need it". Also mine: "What will it cost me?", "See you Sunday." and the lines to read out on the phone. All right?
42. **Aligners and age.** You see children from 10, but send under-18s to a specialist for aligners. Should the page say "for adults"?
43. **Films.** The night guard film opens on the finished guard, turns into the moon and comes back. The aligner film follows a slider. Is either a problem?
44. **Colors.** The handoff keeps dark red for small words and blush for the $99. I also use red for the 911 box and blush for booking and the night guard steps. The aligner opening keeps its film's own green. All right?

**For the attorney**

45. Texas rules ask for "General Dentistry" beside each dentist's name, in type at least as large as the largest text naming a service. Do headlines and links count?
46. What wording and place do the owner's name and license numbers need?
47. Do the good faith estimate and privacy (HIPAA) notices belong on this site?
48. Must computer-made pictures be labelled beside the picture, or is the footer enough?

**Taken off the pages on December 29, 2026, still needed**

Sri Krishna removed every "to be confirmed" note from the pages. Nothing was guessed in its place.

49. The exact map pin (ours is placed by house numbers) and the other offices’ listed hours
50. A real photo of the office for the cleanings page
51. Membership plans and prices. The menu card says "Call us to ask." for now, and so does the weekday hours card. Will someone answer?
52. License numbers, the owner’s name, the privacy policy and the accessibility statement for the footer, before the site goes live
