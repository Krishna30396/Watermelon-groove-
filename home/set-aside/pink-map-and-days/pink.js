// The rest of the pink page: the four doors, the sentence to say on the phone, and the clock beside the opening hours. Nothing is stored or sent.
const all = s => [...document.querySelectorAll(s)], doors = all('.pl button'), now = document.getElementById('now');
doors.forEach(b => b.addEventListener('click', () => doors.forEach(d => d.setAttribute('aria-expanded', d === b))));
all('[name=day]').forEach(i => i.addEventListener('change', () => { document.getElementById('speech').textContent = `“Hi, I’m a new patient. Can I come in on ${i.value}?”`; }));
// Always the time in Sugar Land, wherever the visitor is
const time = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', weekday: 'long', hour: 'numeric', minute: '2-digit' });
const tick = () => { const p = Object.fromEntries(time.formatToParts(new Date()).map(x => [x.type, x.value])); now.querySelector('b').textContent = `${p.weekday}, ${p.hour}:${p.minute} ${p.dayPeriod}`; now.hidden = false; };
tick(); setInterval(tick, 10000);
