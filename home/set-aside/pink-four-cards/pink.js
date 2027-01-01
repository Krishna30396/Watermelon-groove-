// The four doors on the pink page. Nothing is stored or sent.
const doors = [...document.querySelectorAll('.pl button')];
doors.forEach(b => b.addEventListener('click', () => doors.forEach(d => d.setAttribute('aria-expanded', d === b))));
// Always the time in Sugar Land, wherever the visitor is
const now = document.getElementById('now'), time = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', weekday: 'long', hour: 'numeric', minute: '2-digit' });
const tick = () => { const p = Object.fromEntries(time.formatToParts(new Date()).map(x => [x.type, x.value])); now.querySelector('b').textContent = `${p.weekday}, ${p.hour}:${p.minute} ${p.dayPeriod}`; now.hidden = false; };
tick(); setInterval(tick, 10000);
