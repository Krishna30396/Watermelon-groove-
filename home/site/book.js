// The booking calendar. Only the listed opening days and hours can be picked. Nothing is stored or sent: the page ends in a phone call until a booking system is chosen.
const $ = i => document.getElementById(i), OPENS = new Date(2027, 1, 14), HOURS = [8, 9, 10, 11, 12, 13, 14], AHEAD = 11;
const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, +x.value]));
const today = new Date(p.year, p.month - 1, p.day), first = today > OPENS ? today : OPENS, from = new Date(first.getFullYear(), first.getMonth(), 1); // the day in Sugar Land, not where the visitor is
const same = (a, b) => a && b && a.getTime() === b.getTime(), open = d => d >= first && (d.getDay() === 0 || d.getDay() === 6), late = (d, h) => same(d, today) && h <= p.hour;
const long = d => d.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' }), h12 = h => h % 12 || 12, half = h => h < 12 ? 'am' : 'pm';
const opening = $('say').innerHTML;
let step = 0, day = null, hour = null;
const tile = (text, label, off, on, go) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = text; b.setAttribute('aria-label', label); b.disabled = off; if (!off) { b.setAttribute('aria-pressed', on); b.onclick = go; } return b; };
const draw = () => {
  const m = new Date(from.getFullYear(), from.getMonth() + step, 1), n = new Date(m.getFullYear(), m.getMonth() + 1, 0).getDate(), days = [];
  $('name').textContent = m.toLocaleDateString('en-US', { month: 'long', year: 'numeric' }); $('prev').disabled = step === 0; $('next').disabled = step === AHEAD;
  for (let i = 1; i <= n; i++) { const d = new Date(m.getFullYear(), m.getMonth(), i), b = tile(i, long(d) + (open(d) ? '' : ', closed'), !open(d), same(d, day), () => { day = d; if (hour !== null && late(d, hour)) hour = null; draw(); $('days').children[i - 1].focus(); }); if (i === 1) b.style.gridColumnStart = (d.getDay() + 6) % 7 + 1; days.push(b); }
  $('days').replaceChildren(...days);
  $('times').replaceChildren(...HOURS.map((h, i) => tile(`${h12(h)}–${h12(h + 1)}${half(h + 1)}`, `${h12(h)} ${half(h)} to ${h12(h + 1)} ${half(h + 1)}`, !!day && late(day, h), h === hour, () => { hour = h; draw(); $('times').children[i].focus(); })));
  const t = hour === null ? '' : `${h12(hour)} ${half(hour)}`;
  // What was picked takes the place of the opening line, so the left side stays short. On phones the button itself says it, at the bottom of the screen
  if (day && t) { $('say').innerText = `${long(day)}, at ${t}.\nYour time is confirmed when you call.`; $('ask').textContent = `Call for ${day.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}, ${t}`; } else $('say').innerHTML = opening;
  document.body.classList.toggle('ready', !!day && !!t);
};
$('prev').onclick = () => { step--; draw(); }; $('next').onclick = () => { step++; draw(); };
draw(); document.querySelector('.pick').hidden = false;
