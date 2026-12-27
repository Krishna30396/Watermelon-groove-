// Home page: the four doors, the scan that opens to full screen, the phone sentence, and the watermelon that is carried down to booking. Nothing is stored or sent.
const $ = s => document.querySelector(s), all = s => [...document.querySelectorAll(s)], moves = document.documentElement.classList.contains('motion');
const doors = all('.pl button'); doors.forEach(b => b.addEventListener('click', () => doors.forEach(d => d.setAttribute('aria-expanded', d === b))));
all('[name=day]').forEach(i => i.addEventListener('change', () => { $('#speech').textContent = `“Hi, I’m a new patient. Can I come in on ${i.value}?”`; }));
// Doctors: the names appear once; then the watermelon is carried down the booking section by the scroll
const who = $('.who5'), end = $('.end'), carry = $('.carry'), see = $('.see'), hero = $('.hero'), price = $('.cost99'), card = $('.see .stick');
new IntersectionObserver(([e], o) => { if (e.isIntersecting) { who.classList.add('in'); o.disconnect(); } }, { threshold: .3 }).observe(who);
window.onpaint = () => {
  const r = end.getBoundingClientRect(), vh = innerHeight, small = matchMedia('(max-width:800px),(max-aspect-ratio:1/1)').matches;
  // The menu gets a solid backing as soon as words or the lamp would pass behind it
  const set = (e, tone, bar) => { if (e.dataset.bar !== bar) { e.dataset.tone = tone; e.dataset.bar = bar; dispatchEvent(new Event('resize')); } };
  set(hero, 'light', scrollY > 24 ? '#F8C1C3' : '');
  if (!moves) { set(see, 'dark', '#060a08'); return; }
  const leaving = price.getBoundingClientRect().top < vh * .7; set(see, 'dark', leaving ? '#060a08' : '');
  // The scan arrives as a rounded card and is full screen by the time it reaches the header
  const y = see.getBoundingClientRect().top, o = Math.min(1, Math.max(0, (vh * .72 - y) / (vh * .72 - 40)));
  card.style.setProperty('--o', (o * o * (3 - 2 * o)).toFixed(4));
  if ( r.top > vh || r.bottom < 0) return;
  const size = carry.offsetHeight, from = small ? r.bottom - size * 1.15 : r.top + size * .1, t = Math.min(1, Math.max(0, (vh - from) / (r.bottom - from - 4)));
  carry.style.setProperty('--t', t.toFixed(4)); carry.style.setProperty('--fall', `${small ? 0 : Math.round((r.height + size * .2) * (1 - t))}px`);
  if (t > .93) carry.classList.add('open'); else if (t < .8) carry.classList.remove('open');
};
