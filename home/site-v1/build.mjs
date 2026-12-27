// Builds the home page and five treatment pages from src/. Run: node home/site/build.mjs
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

const file = f => JSON.parse(read(f)), T = file('treatments.json'), TBC = s => `<span class="tbc">${s}: to be confirmed</span>`;
const seed = '<svg viewBox="0 0 60 96" aria-hidden="true"><path d="M30 8C41 8 56 42 56 62a26 28 0 0 1-52 0C4 42 19 8 30 8Z"/><path d="M17 46q-4 10-2 20"/></svg>';
const list = here => T.map(t => t.file === here ? '' : `<a href="${t.file}.html"><b>${t.name}</b><span>${t.short}</span></a>`).join('');
const page = (name, title, desc, body, home) => { for (const p in parts) body = body.replaceAll(`{{${p}}}`, parts[p]); const h = home ? '' : 'index.html';
  const nav = `<a href="${h}#visit">What happens</a><a href="${h}#doctors">Who I’ll meet</a><a href="#treatments">Treatments</a><a href="${h}#price">Cost</a><a href="${h}#when">When</a>`;
  writeFileSync(new URL(name + '.html', d), `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>${title}</title><meta name="description" content="${desc}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&amp;family=Fraunces:opsz,wght@9..144,400&amp;display=swap"><!-- TEMPORARY: own font files before sharing -->
<script>if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.createImageBitmap)document.documentElement.className='motion'</script>
<link rel="stylesheet" href="site.css?${v}"><link rel="icon" href="../img/icon-32.png"></head>
<body class="${home ? 'home' : 'inner p-' + name}"><a class="skip" href="#main">Skip to the text</a>
<header class="top"><a class="logo" href="${home ? '#main' : 'index.html'}" aria-label="Watermelon Grove Dental, home"><img src="../img/logo.svg" alt="" width="89" height="64"><img src="../img/logo-for-dark-backgrounds.svg" alt="" width="89" height="64"></a>
<nav aria-label="Main">${nav}</nav><details class="menu"><summary>Menu</summary><nav aria-label="Main, small screens">${nav}</nav></details><a class="btn" href="#book">Book</a></header>
<main id="main">${body}</main>
<footer data-tone="light" data-bar="#E2EAD3"><img src="../img/logo.svg" alt="Watermelon Grove Dental" width="134" height="96"><p>Dr. Jude Roy, BDS, DDS<br>Dr. Karmen Battikha, DDS<br>General Dentistry</p><p>7215 New Territory Blvd, Suite 200<br>Sugar Land, TX 77479<br><a href="tel:+12817163566">281-716-3566</a></p><p>Saturday and Sunday, 8 to 3</p><p>${TBC('License numbers, owner and privacy policy')}</p><p class="fine">The films and object pictures on this site are computer-made. Private design draft.</p></footer>
<script src="core.js?${v}" type="module" onerror="document.documentElement.className=''"></script>${home ? `<script src="home.js?${v}" type="module"></script>` : ''}</body></html>`); };

// Home: words for each kind of visitor come from src/visitors.json
const c = file('visitors.json'), ks = Object.keys(c).filter(k => k !== 'none');
let home = read('home.html').replace('{{KERNELS}}', ks.map((k, i) => `<label style="--y:${[0, .7, 1, 1, .7, 0][i]};--t:${[36, 20, 7, -7, -20, -36][i]}deg"><input type="radio" name="why" value="${k}">${seed}<span>${c[k].label}</span></label>`).join('')).replace('{{COPY}}', JSON.stringify(c).replaceAll('<', '\\u003c')).replace('{{TREATMENTS}}', list());
for (const k in c.none) home = home.replaceAll(`{{${k}}}`, c.none[k]);
page('index', 'Watermelon Grove Dental | Dentists in Sugar Land, Texas', 'Watermelon Grove Dental opens in Sugar Land, Texas on February 14, 2027. Two dentists, a calm visit and care explained in plain words.', home, true);

// Treatment pages: same questions in the same order, so nobody has to relearn the page
const look = { crowns: ['light', '#FEF7F1'], aligners: ['light', '#E2EAD3'], 'night-guards': ['dark', '#121B14'], cleanings: ['light', '#F8C1C3'], emergencies: ['light', '#FEF7F1'] };
for (const t of T) { const [tone, bar] = look[t.file], sos = t.file === 'emergencies', film = ['crowns', 'aligners', 'night-guards'].includes(t.file) ? read(`film-${t.file}.html`) : '';
  const [first, ...rest] = t.intro.split(/(?<=\.) (?=If you have trouble)/);
  const visits = sos || t.visits_TO_CONFIRM === undefined ? '' : `<p>${TBC('How many visits')}</p>`;
  const steps = sos ? `<ul class="firstaid">${t.steps.map(s => { const i = s.indexOf(':'); return `<li><h3>${s.slice(0, i).replace('knocked-out', 'knocked\u2011out')}</h3><p>${s.slice(i + 1).trim().replace(/^./, m => m.toUpperCase())}</p></li>`; }).join('')}</ul>` : `<ol class="how">${t.steps.map(s => `<li>${s}</li>`).join('')}</ol>${visits}`;
  page(t.file, `${t.name} | Watermelon Grove Dental, Sugar Land`, t.short, `
<section class="open" data-tone="${tone}" data-bar="${bar}"><h1>${t.headline}</h1>${sos ? `<div class="sos"><p class="lead"><b>${rest.join(' ')}</b></p><p class="acts"><a class="btn" href="tel:+12817163566">Call 281-716-3566</a><a class="text" href="#how">What to do first</a></p><p class="lead">${t.why}</p></div>` : `<div><p class="lead">${t.intro}</p><p class="acts"><a class="btn" href="#book">Book a visit</a><a class="text" href="#how">How it goes</a></p></div>`}</section>
${film}
${sos ? '' : `<section class="need" data-tone="light" data-bar="#E2EAD3"><h2>Do I need this?</h2><p class="big">${t.why}</p></section>`}
<section class="goes" id="how" data-tone="light" data-bar="#FEF7F1"><h2>${sos ? 'What should I do first?' : 'What will happen to me?'}</h2>${steps}</section>
<section class="canit" data-tone="light" data-bar="#C9D4B5"><h2>Can it wait?</h2><p class="big">${t.ifItWaits}</p></section>
<section class="asks" data-tone="light" data-bar="#FEF7F1"><h2>What else do people ask?</h2><div>${t.questions.map(q => `<details><summary>${q.q}</summary><p>${q.a}</p>${sos && q.q.includes('cost') ? `<p>${TBC('Exam price')}</p>` : ''}</details>`).join('')}${sos ? '' : `<details><summary>What will it cost me?</summary><p>We look first. Then we explain what you need, and its cost, before any charge.</p><p>${TBC('Prices we can publish')}</p></details>`}</div></section>
<section class="end" id="book" data-tone="light" data-bar="#F8C1C3"><h2>${sos ? 'Call us.' : 'See you Sunday.'}</h2><div class="call"><p>Not sure what to say? Read this out.</p><blockquote>${t.say}</blockquote><div class="acts">{{CALL}}</div><p>Saturday and Sunday, 8 to 3. We open February&nbsp;14,&nbsp;2027.</p></div></section>
<section class="all" id="treatments" data-tone="light" data-bar="#E2EAD3"><h2>Something else?</h2><nav aria-label="Other treatments">${list(t.file)}</nav></section>`); }
