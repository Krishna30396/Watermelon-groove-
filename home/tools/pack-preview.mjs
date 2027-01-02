// Copies the finished pages and only the files they use into one flat folder, ready to publish as a private preview.
// Run: node home/tools/pack-preview.mjs <output folder>
import { readFileSync, writeFileSync, mkdirSync, cpSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto'; import { join, dirname } from 'node:path'; import { fileURLToPath } from 'node:url';
const home = join(dirname(fileURLToPath(import.meta.url)), '..'), site = join(home, 'site'), out = process.argv[2];
const pages = ['index', 'book', 'crowns', 'aligners', 'night-guards', 'cleanings', 'emergencies', 'slides'], text = new Map(), seen = new Set(), copy = new Map();
mkdirSync(join(out, 'films'), { recursive: true }); cpSync(join(site, 'slides'), join(out, 'slides'), { recursive: true });
const flat = s => s.replaceAll('../films/', 'films/').replaceAll('../img/', 'brand/').replace(/((?:href|src)="[\w./-]+\.(?:css|js))\?\w+/g, '$1');
const add = f => { if (seen.has(f) || !existsSync(join(site, f))) return; seen.add(f); const s = readFileSync(join(site, f), 'utf8'); text.set(f, flat(s));
  for (const [, u] of s.matchAll(/["'(]((?:\.\.\/)?[\w./-]+\.(?:css|js|webp|svg|png|jpg|woff2))/g)) { if (/\.(css|js)$/.test(u)) add(u); else if (existsSync(join(site, u))) copy.set(flat('"' + u).slice(1), join(site, u)); } };
pages.forEach(p => add(p + '.html'));
const films = ['crown', 'aligner', 'guard']; for (const f of films) copy.set(`films/${f}.mp4`, join(home, 'films/video', f + '.mp4'));
const about = 'A private draft of a website for a dental office: a pink home page with a giant tooth, a booking page and five treatment pages with films that follow the scroll, plain words and clear ways to call.';
// Styles and scripts get their content in their name, so a browser can never pair a new page with an old file
const named = new Map(); for (const [f, s] of text) if (/\.(css|js)$/.test(f)) named.set(f, f.replace(/\.(\w+)$/, `.${createHash('sha256').update(s).digest('hex').slice(0, 8)}.$1`));
for (const [f, s] of [...text]) if (named.has(f)) { text.delete(f); text.set(named.get(f), s); } else text.set(f, s.replace(/((?:href|src)=")([\w-]+\.(?:css|js))"/g, (m, a, u) => `${a}${named.get(u) || u}"`));
for (const [f, s] of text) writeFileSync(join(out, f), f.endsWith('.html') ? s.replace('</title>', `</title><meta name="claude:search" content="${about}">`) : s);
for (const [to, from] of copy) { mkdirSync(dirname(join(out, to)), { recursive: true }); cpSync(from, join(out, to)); }
text.set('films/index.json'); writeFileSync(join(out, 'films/index.json'), JSON.stringify(Object.fromEntries(films.map(f => [f, { video: f + '.mp4' }]))));
console.log(JSON.stringify([...text.keys(), ...copy.keys()].map(f => ({ as: f, path: join(out, f).replaceAll('\\', '/') }))));
