import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve('www');
const T = { '.html': 'text/html; charset=utf-8', '.ttf': 'font/ttf' };
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': T[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
const b = await chromium.launch(); const pg = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
await pg.goto(`http://127.0.0.1:${srv.address().port}/thumb.html`, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: process.argv[2], type: 'jpeg', quality: 93 }); await b.close(); srv.close(); console.log('ok');
