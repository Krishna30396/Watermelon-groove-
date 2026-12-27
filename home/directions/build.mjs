// Builds a.html, b.html and c.html from src/. Run: node home/directions/build.mjs
import { readFileSync, writeFileSync } from 'node:fs';
const d = new URL('.', import.meta.url), read = f => readFileSync(new URL('src/' + f, d), 'utf8');
const doctor = (n, deg, lang, word, code, f) => `<figure class="doc ${f}"><img src="../img/${f}.jpg" alt="Portrait of ${n}, smiling, in a white coat" width="700" height="700"><figcaption><h3>${n}</h3><p>${deg}. General Dentistry</p><p>English and ${lang} <span lang="${code}" class="hi">${word}</span></p></figcaption></figure>`;
const v = Date.now().toString(36);
const parts = {
  DOCTORS: doctor('Dr. Jude Roy', 'BDS, DDS', 'Tamil', 'வணக்கம்', 'ta', 'jude') + doctor('Dr. Karmen Battikha', 'DDS', 'Arabic', 'أهلاً', 'ar', 'karmen'),
  TERMS: `<div class="terms"><p>Limited-time special. $99 for our first 500 new adult patients paying without insurance. Includes one comprehensive exam, a full-mouth X-ray series when clinically indicated, one 3D scan and one routine cleaning (prophylaxis).</p><p>Minimum fee. Charges may increase depending on the treatment required. Not included: additional X-rays, periodontal treatment (including scaling and root planing) and any other services. We explain them and their cost before any charge.</p><p><span class="tbc">Regular fee and offer dates: to be confirmed</span></p></div>`,
  CALL: `<a class="btn" href="tel:+12817163566">Call 281-71-MELON</a><span class="text">281-716-3566</span>`,
  WHERE: `<address>7215 New Territory Blvd, Suite 200<br>Sugar Land, TX 77479</address><p>Saturday and Sunday, 8 to 3</p><p><span class="tbc">Weekday hours and online booking: to be confirmed</span></p>`,
};
// Direction D: words for each kind of visitor come from src/d.json
const about = html => { const c = JSON.parse(read('d.json')), ks = Object.keys(c).filter(k => k !== 'none');
  const seeds = ks.map((k, i) => `<label style="--y:${[0, .7, 1, 1, .7, 0][i]};--t:${[36, 20, 7, -7, -20, -36][i]}deg"><input type="radio" name="why" value="${k}"><svg viewBox="0 0 60 96" aria-hidden="true"><path d="M30 8C41 8 56 42 56 62a26 28 0 0 1-52 0C4 42 19 8 30 8Z"/><path d="M17 46q-4 10-2 20"/></svg><span>${c[k].label}</span></label>`).join('');
  html = html.replace('{{KERNELS}}', seeds).replace('{{COPY}}', JSON.stringify(c).replaceAll('<', '\\u003c')); for (const k in c.none) html = html.replaceAll(`{{${k}}}`, c.none[k]); return html; };
for (const [k, title] of [['a', 'You’ll know first'], ['b', 'One light'], ['c', 'See you Sunday'], ['d', 'About you']]) {
  let body = read(k + '.html'); if (k === 'd') body = about(body);
  const nav = k === 'd' ? '<a href="#visit">What happens</a><a href="#doctors">Who I’ll meet</a><a href="#price">Cost</a><a href="#when">When</a>' : '<a href="#visit">Your first visit</a><a href="#doctors">The doctors</a><a href="#treatments">Treatments</a><a href="#price">Price</a>'; for (const p in parts) body = body.replaceAll(`{{${p}}}`, parts[p]);
  writeFileSync(new URL(k + '.html', d), `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>Direction ${k.toUpperCase()}: ${title} | Watermelon Grove Dental</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&amp;family=Fraunces:opsz,wght@9..144,400&amp;display=swap"><!-- TEMPORARY: own font files later -->
<script>if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.createImageBitmap)document.documentElement.className='motion'</script>
<link rel="stylesheet" href="base.css?${v}">${k === "d" ? `<link rel="stylesheet" href="a.css?${v}">` : ""}<link rel="stylesheet" href="${k}.css?${v}"><link rel="icon" href="../img/icon-32.png"></head>
<body><a class="skip" href="#main">Skip to the text</a>
<header class="top"><a class="logo" href="#main" aria-label="Watermelon Grove Dental"><img src="../img/logo.svg" alt="" width="89" height="64"><img src="../img/logo-for-dark-backgrounds.svg" alt="" width="89" height="64"></a>
<nav aria-label="Main">${nav}</nav><details class="menu"><summary>Menu</summary><nav aria-label="Main, small screens">${nav}</nav></details><a class="btn" href="#book">Book</a></header>
<main id="main">${body}</main>
<footer data-tone="light" data-bar="#E2EAD3"><img src="../img/logo.svg" alt="Watermelon Grove Dental" width="134" height="96"><p>Dr. Jude Roy, BDS, DDS<br>Dr. Karmen Battikha, DDS<br>General Dentistry</p><p>7215 New Territory Blvd, Suite 200<br>Sugar Land, TX 77479<br><a href="tel:+12817163566">281-716-3566</a></p><p>Saturday and Sunday, 8 to 3</p><p><span class="tbc">License numbers, owner and privacy policy: to be confirmed</span></p><p class="fine">The films and object pictures on this site are computer-made. Private design draft.</p></footer>
<nav class="draft" aria-label="Compare drafts (not part of the site)">Drafts ${["a","b","c","d"].map(x => `<a href="${x}.html"${x === k ? ' aria-current="page"' : ""}>${x.toUpperCase()}</a>`).join("")}</nav>
<script src="base.js?${v}" type="module" onerror="document.documentElement.className=''"></script>${k === "d" ? `<script src="d.js?${v}" type="module"></script>` : ""}</body></html>`);
}
