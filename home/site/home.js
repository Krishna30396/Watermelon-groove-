// Home page: four small answers change the page. Nothing is stored or sent.
const copy = JSON.parse(document.querySelector('#copy').textContent), body = document.body, $ = s => document.querySelector(s);
const TEL = '+12817163566', pill = $('.yours'), reply = $('.reply'), glow = $('.glow');
let why = 'none', day = 'Sunday', paid = false;
const speak = () => { const c = copy[why], bits = ['Hi, I’m a new patient.', c.say, $('#nervous').checked && 'I’m a bit nervous.', paid && (body.dataset.pay === 'plan' ? 'I have insurance.' : 'I’m paying myself.'), why !== 'hurts' && `Can I come in on ${day}?`]; $('#speech').textContent = '“' + bits.filter(Boolean).join(' ') + '”'; };
function pick(k) {
  why = k; const c = copy[k]; body.dataset.why = k;
  document.querySelectorAll('[data-k]').forEach(e => { e.textContent = c[e.dataset.k]; });
  reply.classList.remove('in'); reply.innerHTML = `<h2>${c.re}</h2><p class="lead">${c.rep}</p><p class="acts">${k === 'hurts' ? `<a class="btn" href="tel:${TEL}">Call 281-716-3566</a>` : '<a class="btn" href="#visit">See your visit</a>'}<a class="text" href="${c.page}.html">${c.more}</a></p>`; void reply.offsetWidth; reply.classList.add('in');
  glow.dataset.picked = k; // the lamp's light grows into the watermelon
  if (glow.getBoundingClientRect().top < -40 || reply.getBoundingClientRect().top < 70) scrollTo({ top: glow.getBoundingClientRect().top + scrollY, behavior: document.documentElement.classList.contains('motion') ? 'smooth' : 'auto' });
  pill.querySelector('span').textContent = c.label; pill.hidden = false; speak(); dispatchEvent(new Event('scroll'));
}
document.querySelectorAll('[name=why]').forEach(i => i.addEventListener('change', () => pick(i.value)));
$('#nervous').addEventListener('change', e => { body.toggleAttribute('data-nervous', e.target.checked); speak(); });
document.querySelectorAll('[name=pay]').forEach(i => i.addEventListener('change', () => { paid = true; body.dataset.pay = i.value; speak(); dispatchEvent(new Event('scroll')); }));
document.querySelectorAll('[name=day]').forEach(i => i.addEventListener('change', () => { day = i.value; speak(); }));
// The reminder of what you picked hides where it would only repeat the page
const hide = new Set(), io = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? hide.add(e.target) : hide.delete(e.target)); pill.classList.toggle('off', hide.size > 0); }, { rootMargin: '0px 0px -20% 0px' });
['.glow', '#price', '#when', 'footer'].forEach(s => io.observe($(s)));

// Version 3 of the opening: once the lamp fills the screen, the real lamp room takes its place
const week = $('.week'); if (week) { const swap = () => week.classList.toggle('gone', glow.getBoundingClientRect().top <= 1); addEventListener('scroll', swap, { passive: true }); swap(); }
