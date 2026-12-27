// Puts the words from src/copy.json into real HTML, so search engines and screen readers get plain text.
import { readFileSync, writeFileSync } from 'node:fs';
const dir = new URL('.', import.meta.url);
const c = JSON.parse(readFileSync(new URL('src/copy.json', dir), 'utf8'));
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const tbc = s => `<p class="tbc">${esc(s)}</p>`;
// One beat = one still picture and its words. With motion on, the beats share one pinned film; without it, they are plain screens.
const beat = (still, caps, first) => `
      <div class="beat"><picture class="still"><source media="(orientation:portrait)" srcset="films/still-${still}-phone.webp"><img src="films/still-${still}.webp" alt="${esc(c.stills[still])}" width="1280" height="716"${first ? ' fetchpriority="high"' : ' loading="lazy"'}></picture>${caps}</div>`;
const cap = (id, cls, h, p, tag = 'h2') => `<div class="cap ${cls}" id="${id}">${h ? `<${tag}>${esc(h)}</${tag}>` : ''}${p ? `<p>${esc(p)}</p>` : ''}</div>`;
const film = (id, tone, beats) => `
  <section class="film" id="${id}" data-tone="${tone}" data-bare>
    <div class="pin">${beats}<canvas aria-hidden="true"></canvas><i class="veil"></i></div>
  </section>`;
const P = c.practice, F = c.footer, links = l => l.map(([h, t]) => `<a href="${h}">${esc(t)}</a>`).join('');
const menu = links(c.menu.items);
const num = s => `<bdi dir="ltr">${s}</bdi>`; // keeps phone numbers in order inside Arabic text
const phone = `<a href="tel:+12817163566">${esc(P.call)} ${num(P.phone)}<br>${num(P.digits)}</a>`;
const map = 'https://www.google.com/maps/search/?api=1&amp;query=7215+New+Territory+Blvd+Suite+200+Sugar+Land+TX+77479';
const ld = { '@context': 'https://schema.org', '@type': 'Dentist', name: 'Watermelon Grove Dental', url: 'https://watermelongrovedental.com/', telephone: '+1-281-716-3566',
  address: { '@type': 'PostalAddress', streetAddress: '7215 New Territory Blvd, Suite 200', addressLocality: 'Sugar Land', addressRegion: 'TX', postalCode: '77479', addressCountry: 'US' },
  openingHoursSpecification: [{ '@type': 'OpeningHoursSpecification', dayOfWeek: ['Saturday', 'Sunday'], opens: '08:00', closes: '15:00', validFrom: '2027-02-14' }] };
const doctor = d => `
      <figure><div class="portrait"><img src="img/${d.photo}" alt="${esc(d.alt)}" width="700" height="700" loading="lazy"></div>
        <figcaption><strong>${esc(d.name)}, ${esc(d.degrees)}</strong><span>${esc(P.kind)}</span><span>${esc(d.speaks)}</span></figcaption></figure>`;

writeFileSync(new URL('index.html', dir), `<!DOCTYPE html>
<html lang="${c.lang}" dir="${c.dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><!-- private preview: remove at launch -->
<title>${esc(c.title)}</title>
<meta name="description" content="${esc(c.description)}">
<link rel="canonical" href="https://watermelongrovedental.com/">
<!-- TEMPORARY: replace with our own font files before launch (handoff, section 4) -->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&amp;family=Fraunces:opsz,wght@9..144,400&amp;display=swap">
<script>if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&!(navigator.connection&&navigator.connection.saveData)&&window.createImageBitmap)document.documentElement.className='motion'</script>
<link rel="stylesheet" href="home.css">
<link rel="icon" href="img/icon-32.png" sizes="32x32">
<link rel="icon" href="img/icon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="img/icon-180.png">
<script type="application/ld+json">${JSON.stringify(ld)}</script>
</head>
<body>
<a class="skip" href="#main">${esc(c.menu.skip)}</a>
<header id="top" data-tone="dark">
  <a class="brand" href="/" aria-label="${esc(P.name)}"><img src="img/icon.svg" alt="" width="68" height="40"><span>${esc(P.name)}</span></a>
  <nav class="wide" aria-label="${esc(c.menu.label)}">${menu}</nav>
  <a class="btn" href="/book">${esc(c.book)}</a>
  <details class="small"><summary>${esc(c.menu.open)}</summary><nav aria-label="${esc(c.menu.smallLabel)}">${menu}${phone}</nav></details>
</header>
<main id="main">${film('crown', 'dark',
    beat('lamp', cap('c-lamp', 'open', c.lamp.h, c.lamp.p, 'h1') + '<i class="hint"></i>', true)
    + beat('water', cap('c-water', 'top', c.water.h, c.water.p))
    + beat('scan', cap('c-scan', 'side', c.scan.h, c.scan.p))
    + beat('block', cap('c-block', 'side', c.block.h, c.block.p))
    + beat('glove', cap('c-glove', 'side before', c.glove.h, c.glove.p)))}

  <section class="scene clinic" id="clinic" data-tone="light" data-scroll>
    <div class="pin">
      <h2>${esc(c.clinic.h)}</h2>
      <p>${esc(c.clinic.p)}</p>
      <p class="label">${esc(c.clinic.label)}</p>
      ${tbc(c.clinic.tbc)}
    </div>
  </section>

  <section class="scene doctors" id="doctors" data-tone="light" data-scroll>
    <h2>${esc(c.doctors.h)}</h2>
    <div class="pair">${c.doctors.people.map(doctor).join('')}
    </div>
  </section>
${film('aligner', 'light', beat('aligner', cap('c-aligner', 'top', c.aligner.h) + cap('c-aligner2', 'low', '', c.aligner.p)))}
${film('guard', 'dark', beat('moon', cap('c-moon', 'horizon', c.guard.h)) + beat('guard', cap('c-guard', 'top smaller', c.guard.h2, c.guard.p)))}
${film('slice', 'light', beat('slice', cap('c-slice', 'top', c.slice.h)))}

  <section class="scene offer" id="offer" data-tone="light">
    <h2 class="price">${esc(c.offer.price)}</h2>
    <div class="terms">
      <p>${esc(c.offer.terms1)}</p>
      <p>${esc(c.offer.terms2)}</p>
      ${tbc(c.offer.tbc)}
      <a class="btn big" href="/book">${esc(c.book)}</a>
    </div>
  </section>

  <section class="scene end" id="end" data-tone="dark">
    <h2>${esc(c.end.h)}</h2>
    <p class="actions"><a class="btn big" href="/book">${esc(c.book)}</a><a class="line big" href="tel:+12817163566">${esc(P.call)}&nbsp;${num(P.phone)}</a></p>
    <p>${num(P.digits)}</p>
    ${tbc(c.end.tbc)}
  </section>
</main>
<footer data-tone="light">
  <img class="mark" src="img/logo.svg" alt="${esc(P.name)}" width="242" height="174" loading="lazy">
  <div><h2>${esc(F.office)}</h2><p>${esc(P.street)}<br>${esc(P.city)}</p><p><a href="${map}">${esc(F.map)}</a></p><p>${phone}</p><p>${esc(P.hours)}</p>${tbc(F.hoursTbc)}</div>
  <div><h2>${esc(F.doctors)}</h2><p>${c.doctors.people.map(d => `${esc(d.name)}, ${esc(d.degrees)}<br>`).join('')}${esc(P.kind)}</p>${tbc(F.ownerTbc)}</div>
  <div><h2>${esc(F.treatments)}</h2><p class="list">${links(F.list)}</p></div>
  <p class="legal">${esc(F.films)}<br><a href="/privacy">${esc(F.privacy)}</a> <a href="/accessibility">${esc(F.accessibility)}</a></p>
</footer>
<script src="home.js" type="module" onerror="document.documentElement.className=''"></script>
</body>
</html>
`);
console.log('Built home/index.html');
