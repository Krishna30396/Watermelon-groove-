// Shows the card-art page and saves finished pictures. Run: node card-art/serve.mjs  (http://localhost:8134)
import http from 'node:http'; import { readFileSync, writeFileSync } from 'node:fs';
const d = new URL('.', import.meta.url);
http.createServer((q, r) => { if (q.method === 'POST') { const n = q.url.replace(/[^a-z0-9-]/g, ''), b = []; q.on('data', x => b.push(x)).on('end', () => { writeFileSync(new URL(`out/${n}.png`, d), Buffer.concat(b)); r.end('saved'); }); return; }
  r.setHeader('content-type', 'text/html; charset=utf-8'); r.setHeader('cache-control', 'no-store'); r.end(readFileSync(new URL('art.html', d))); }).listen(8134, '127.0.0.1');
