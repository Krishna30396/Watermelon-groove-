// Direction D: four small answers change the page. Nothing is stored or sent.
const copy = JSON.parse(document.querySelector('#copy').textContent), body = document.body, $ = s => document.querySelector(s);
const TEL = '+12817163566', pill = $('.yours'), reply = $('.reply');
let why = 'none', day = 'Sunday', paid = false;
const light = e => { const w = e.textContent.trim().split(/\s+/); e.innerHTML = w.map((t, i) => `<span style="--i:${i}">${t}</span>`).join(' '); e.style.setProperty('--n', w.length); };
const speak = () => { const c = copy[why], bits = ['Hi, I’m a new patient.', c.say, $('#nervous').checked && 'I’m a bit nervous.', paid && (body.dataset.pay === 'plan' ? 'I have insurance.' : 'I’m paying myself.'), why !== 'hurts' && `Can I come in on ${day}?`]; $('#speech').textContent = '“' + bits.filter(Boolean).join(' ') + '”'; };
function pick(k) {
  why = k; const c = copy[k]; body.dataset.why = k;
  document.querySelectorAll('[data-k]').forEach(e => { e.textContent = c[e.dataset.k]; if ('lit' in e.dataset) light(e); });
  reply.classList.remove('in'); reply.innerHTML = `<h3>${c.re}</h3><p class="lead">${c.rep}</p><p class="acts">${k === 'hurts' ? `<a class="btn" href="tel:${TEL}">Call 281-716-3566</a><a class="text" href="#visit">See what happens</a>` : '<a class="btn" href="#visit">See your visit</a>'}</p>`; void reply.offsetWidth; reply.classList.add('in');
  const r = reply.getBoundingClientRect(), room = $('.kernels').getBoundingClientRect().top - 90;
  if (r.bottom > innerHeight - 10) scrollBy({ top: Math.min(r.bottom - innerHeight + 24, Math.max(room, r.top - 100)), behavior: document.documentElement.classList.contains('motion') ? 'smooth' : 'auto' });
  pill.querySelector('span').textContent = c.label; pill.hidden = false; speak(); dispatchEvent(new Event('scroll'));
}
light($('[data-lit]'));
document.querySelectorAll('[name=why]').forEach(i => i.addEventListener('change', () => pick(i.value)));
$('#nervous').addEventListener('change', e => { body.toggleAttribute('data-nervous', e.target.checked); speak(); });
document.querySelectorAll('[name=pay]').forEach(i => i.addEventListener('change', () => { paid = true; body.dataset.pay = i.value; speak(); dispatchEvent(new Event('scroll')); }));
document.querySelectorAll('[name=day]').forEach(i => i.addEventListener('change', () => { day = i.value; $('#day').textContent = day; speak(); }));
// The reminder of what you picked hides where it would only repeat the page
const hide = new Set(), io = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? hide.add(e.target) : hide.delete(e.target)); pill.classList.toggle('off', hide.size > 0); }, { rootMargin: '0px 0px -20% 0px' });
['.hero', '#you', '#price', '#when', '#book', 'footer'].forEach(s => io.observe($(s)));
