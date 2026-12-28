// Day thumbnail (1280x720) in the GATE CSE in 40 Days series style.   node thumb/thumb.mjs OUT.jpg
import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
import { chromium } from '/home/claude/techvibe24-studio/gtv/node_modules/playwright/index.mjs';
const ROOT = path.dirname(fileURLToPath(import.meta.url));
const T = { '.html': 'text/html; charset=utf-8', '.ttf': 'font/ttf', '.woff2': 'font/woff2', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': T[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
const b = await chromium.launch(); const pg = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
await pg.goto(`http://127.0.0.1:${srv.address().port}/thumb.html`, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: process.argv[2], type: 'jpeg', quality: 93 }); await b.close(); srv.close(); console.log('thumbnail ok');
