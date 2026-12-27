// Builds the home page and five treatment pages from src/. Run: node home/site/build.mjs
import { readFileSync, writeFileSync } from 'node:fs'; import * as D from './src/drawings.mjs';
const d = new URL('.', import.meta.url), read = f => readFileSync(new URL('src/' + f, d), 'utf8');
const doctor = (n, deg, lang, word, code, f) => `<figure class="doc ${f}"><img src="../img/${f}.jpg" alt="Portrait of ${n}, smiling, in a white coat" width="700" height="700"><figcaption><h3>${n}</h3><p>${deg}. General Dentistry</p><p>English and ${lang} <span lang="${code}" class="hi">${word}</span></p></figcaption></figure>`;
const v = Date.now().toString(36);
const parts = {
  DOCTORS: doctor('Dr. Jude Roy', 'BDS, DDS', 'Tamil', 'வணக்கம்', 'ta', 'jude') + doctor('Dr. Karmen Battikha', 'DDS', 'Arabic', 'أهلاً', 'ar', 'karmen'),
  TERMS: `<div class="terms"><p>Limited-time special. $99 for our first 500 new adult patients paying without insurance. Includes one comprehensive exam, a full-mouth X-ray series when clinically indicated, one 3D scan and one routine cleaning (prophylaxis).</p><p>Minimum fee. Charges may increase depending on the treatment required. Not included: additional X-rays, periodontal treatment (including scaling and root planing) and any other services. We explain them and their cost before any charge.</p><p><span class="tbc">Regular fee, offer dates and what the 3D scan covers: to be confirmed</span></p></div>`,
  CALL: `<a class="btn" href="tel:+12817163566">Call 281-71-MELON</a><span class="text">281-716-3566</span>`,
  WHERE: `<address>7215 New Territory Blvd, Suite 200<br>Sugar Land, TX 77479</address><p>Saturday and Sunday, 8 to 3</p><p><span class="tbc">Weekday hours and online booking: to be confirmed</span></p>`,
};

const file = f => JSON.parse(read(f)), T = file('treatments.json'), TBC = s => `<span class="tbc">${s}: to be confirmed</span>`;
const seed = '<svg viewBox="0 0 60 96" aria-hidden="true"><path d="M30 8C41 8 56 42 56 62a26 28 0 0 1-52 0C4 42 19 8 30 8Z"/><path d="M17 46q-4 10-2 20"/></svg>';
const list = here => T.map(t => t.file === here ? '' : `<a href="${t.file}.html"><b>${t.name.replace('check-ups','check‑ups')}</b><span>: ${t.short}</span></a>`).join('');
const page = (name, title, desc, body, home, extra = '', js = 'home.js') => { for (const p in parts) body = body.replaceAll(`{{${p}}}`, parts[p]); const h = home ? '' : 'index.html';
  const nav = `<a href="${h}#treatments">What’s going on?</a><a href="${h}#visit">Your visit</a><a href="${h}#price">Cost</a><a href="${h}#doctors">Who we are</a><a href="${h}#when">Hours</a>`;
  writeFileSync(new URL(name + '.html', d), `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>${title}</title><meta name="description" content="${desc}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&amp;family=Fraunces:opsz,wght@9..144,400&amp;display=swap"><!-- TEMPORARY: own font files before sharing -->
<script>if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.createImageBitmap)document.documentElement.className='motion'</script>
<link rel="stylesheet" href="site.css?${v}">${extra}<link rel="icon" href="../img/icon-32.png"></head>
<body class="${home ? 'home' : 'inner p-' + name}"><a class="skip" href="#main">Skip to the text</a>
<header class="top" data-tone="${(body.match(/data-tone="(\w+)"/) || [])[1]}"><a class="logo" href="${home ? '#main' : 'index.html'}" aria-label="Watermelon Grove Dental, home"><img src="../img/logo.svg" alt="" width="89" height="64"><img src="../img/logo-for-dark-backgrounds.svg" alt="" width="89" height="64"></a>
<nav aria-label="Main">${nav}</nav><details class="menu"><summary>Menu</summary><nav aria-label="Main, small screens">${nav}</nav></details><a class="btn" href="#book">Book</a></header>
<main id="main">${body}</main>
<footer data-tone="light" data-bar="#E2EAD3"><img src="../img/logo.svg" alt="Watermelon Grove Dental" width="134" height="96"><p>Dr. Jude Roy, BDS, DDS, General Dentistry<br>Dr. Karmen Battikha, DDS, General Dentistry</p><p>7215 New Territory Blvd, Suite 200<br>Sugar Land, TX 77479<br><a href="https://www.google.com/maps/search/?api=1&amp;query=7215+New+Territory+Blvd+Suite+200+Sugar+Land+TX+77479" rel="noreferrer">See the map</a></p><p>Saturday and Sunday, 8 to 3<br><a href="tel:+12817163566">281-71-MELON (281-716-3566)</a></p><p>${TBC('Weekday hours, license numbers, owner, privacy policy and accessibility statement')}</p><p class="fine">The films and object pictures on this site are computer-made. Private design draft. The doctors have not approved these words yet.</p></footer>
<script src="core.js?${v}" type="module" onerror="document.documentElement.className=''"></script>${home ? `<script src="${js}?${v}" type="module"></script>` : ''}</body></html>`); };

// Home: words for each kind of visitor come from src/visitors.json
const c = file('visitors.json'), ks = Object.keys(c).filter(k => k !== 'none');
let home = read('home.html').replace('{{KERNELS}}', ks.map((k, i) => `<label style="--y:${[0, .66, 1, 1, .66, 0][i]};--t:${[36, 20, 7, -7, -20, -36][i]}deg"><input type="radio" name="why" value="${k}">${seed}<span>${c[k].label}</span></label>`).join('')).replace('{{COPY}}', JSON.stringify(c).replaceAll('<', '\\u003c')).replace('{{TREATMENTS}}', list());
for (const k in c.none) home = home.replaceAll(`{{${k}}}`, c.none[k]);
page('home-lamp', 'Watermelon Grove Dental | Dentists in Sugar Land, Texas', 'Watermelon Grove Dental opens in Sugar Land, Texas on February 14, 2027. Two dentists, a calm visit and care explained in plain words.', home, true);

// Three versions of the first screen (src/hero-1..3.html). Each sits on the full home page; the lamp and seeds follow it.
const HURT = '<a class="hurt" href="emergencies.html">In pain? What to do now</a>', FACTS = '<span>Two dentists in Sugar&nbsp;Land, Texas</span><span>Open Saturday and Sunday, 8 to 3</span><span>From February&nbsp;14,&nbsp;2027</span>';
const CURVE = '<svg viewBox="0 0 1440 95" preserveAspectRatio="none" aria-hidden="true"><path fill="#ED757E" d="M0 0Q720 122 1440 0V95H0Z"/><path fill="#E2EAD3" d="M0 7Q720 128 1440 7V95H0Z"/><path fill="#809761" d="M0 13Q720 133 1440 13V95H0Z"/><path fill="#2F4A3B" d="M0 40Q720 150 1440 40V96H0Z"/></svg>';
const later = home.replace(/<div class="say">.*?<\/div>/s, '<div class="say"><h2>Nothing happens until you understand it.</h2><p class="lead">Tell us what brings you in, and this page changes to fit you.</p></div>').replace('fetchpriority="high"', 'loading="lazy"');
for (const n of [1, 2, 3]) page(`hero-${n}`, 'Watermelon Grove Dental | Dentists in Sugar Land, Texas', 'Watermelon Grove Dental opens in Sugar Land, Texas on February 14, 2027. Two dentists, a calm visit and care explained in plain words.', read(`hero-${n}.html`).replace('{{HURT}}', HURT).replace('{{FACTS}}', FACTS).replace('{{CURVE}}', CURVE) + later + `<nav class="draft" aria-label="Draft versions, not part of the site">${['Know', 'Meet', 'Weekend'].map((t, i) => `<a href="hero-${i + 1}.html"${i + 1 === n ? ' aria-current="page"' : ''}>${i + 1}<span>. ${t}</span></a>`).join('')}</nav>`, true, `<link rel="stylesheet" href="hero.css?${v}">`);

// The home page: six sections in the order a first-time visitor needs them (src/start.html)
page('index', 'Watermelon Grove Dental | Dentists in Sugar Land, Texas', 'Watermelon Grove Dental opens in Sugar Land, Texas on February 14, 2027. Two dentists, a calm visit and care explained in plain words.', read('start.html').replace('{{CURVE}}', CURVE), true, `<link rel="stylesheet" href="hero.css?${v}"><link rel="stylesheet" href="start.css?${v}">`, 'start.js');

// Five visual settings for the chosen line (src/apple.html, pictures from home/tools/apple)
const BODY = `<p class="lead">Small problems rarely hurt. A checkup can find them early.</p><div class="go"><a class="btn" href="#book">Book a checkup</a>${HURT}</div><p class="facts">${FACTS}</p>`;
page('apple', 'Watermelon Grove Dental | Opening drafts', 'Private design drafts.', read('apple.html').replaceAll('{{BODY}}', BODY) + home.slice(home.indexOf('<section class="end"')).split('<a class="yours"')[0] + `<nav class="draft" aria-label="Draft versions, not part of the site">${[1, 2, 3, 4, 5].map(i => `<a href="#v${i}" aria-label="Draft ${i}">${i}</a>`).join('')}</nav>`, false, `<link rel="stylesheet" href="apple.css?${v}">`);

// Treatment pages: each opens in its own way (src/open-*.html), then answers the same questions
for (const t of T) { const f = t.file, sos = f === 'emergencies', intro = t.intro.split(/(?<=\.) (?=If you have trouble)/), step = i => t.steps[i];
  const more = t.added, say = (s, i) => s.replace(/^./, m => m.toUpperCase()), rest = i => say(step(i).slice(step(i).indexOf(':') + 1).trim());
  const lines = i => rest(i).split(/(?<=\.) /), card = (id, i, extra) => `<article id="${id}"><h2>${step(i).split(':')[0].replace('knocked-out', 'knocked\u2011out')}</h2><div><p>${rest(i)}</p><p>${extra}</p></div></article>`;
  const aid = sos ? `<article id="tooth" class="now"><h2>${step(0).split(':')[0].replace('knocked-out', 'knocked\u2011out')}</h2><div><p class="tag">${more.tooth[0]}</p><ol>${lines(0).map((l, i, a) => `<li>${l}${i === 1 ? ` <span>${more.tooth[1]}</span>` : ''}${i === 2 ? ` <span>${more.back} ${more.noMilk}</span>` : ''}${i === a.length - 1 ? ` <span>${more.tooth[2]}</span>` : ''}</li>`).join('')}</ol><p class="stop">${more.baby}</p><p class="stop">${more.drowsy}</p></div></article>${card('broken', 1, more.broken)}${card('lost', 2, more.lost)}${card('ache', 3, more.ache)}` : '';
  let open = read(`open-${f}.html`); for (const [k, x] of Object.entries({ HEAD: t.headline, INTRO: intro[0], URGENT: intro[1] || '', WHY: more.why || t.why,  WAIT: t.ifItWaits, S1: step(0), S2: step(1), S3: step(2), S4: step(3) || '', AID: aid, '+er': (more.er || []).map(x => `<li>${x}</li>`).join('') })) open = open.replaceAll(`{{${k}}}`, x);
  for (const [k, x] of Object.entries(more)) if (typeof x === 'string') open = open.replaceAll(`{{+${k}}}`, x);
  D.arches.forEach((x, i) => { open = open.replace(`{{D.a${i + 1}}}`, x); }); for (const k in D) if (typeof D[k] === 'string') open = open.replaceAll(`{{D.${k}}}`, D[k]);
  if (sos) open = open.replace('data-status', `data-status data-before="${more.statusBefore}" data-closed="${more.statusClosed}" data-open="${more.statusOpen}"`);
  page(f, `${t.name} | Watermelon Grove Dental, Sugar Land`, t.short, `${open}
<section class="cost" data-tone="light" data-bar="#C9D4B5"><h2>What will it cost me?</h2><div><p class="big">We look first. Then we explain what you need, and its cost, before any charge.</p><dl><div><dt>${sos ? 'Emergency exam' : 'Price'}</dt><dd><span class="tbc">To be confirmed</span></dd></div><div><dt>Time in the chair</dt><dd><span class="tbc">To be confirmed</span></dd></div><div><dt>Visits</dt><dd><span class="tbc">To be confirmed</span></dd></div></dl></div></section>
<section class="asks" data-tone="light" data-bar="#FEF7F1"><h2>What else do people ask?</h2><div>${t.questions.map(q => `<details><summary>${q.q}</summary><p>${q.a}</p>${sos && q.q.includes('cost') ? `<p>${TBC('Exam price')}</p>` : ''}</details>`).join('')}</div></section>
<section class="bye" id="book" data-tone="light" data-bar="#F8C1C3"><h2>${sos ? 'Call us.' : 'See you Sunday.'}<span class="from">We open February&nbsp;14,&nbsp;2027.</span></h2><div class="call"><p>Not sure what to say? Read this out.</p><blockquote>${more.say}</blockquote><div class="acts">{{CALL}}</div><p>Open Saturday and Sunday, 8 to 3.</p></div></section>
<section class="all" id="treatments" data-tone="light" data-bar="#FEF7F1"><h2>Something else?</h2><nav aria-label="Other treatments">${list(f)}</nav></section>`, false, `<link rel="stylesheet" href="treat.css?${v}">`); }
