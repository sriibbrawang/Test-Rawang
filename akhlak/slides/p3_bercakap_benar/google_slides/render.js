// Render each deck slide to PNG (before/after fragments), and record link + video boxes.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const root = process.argv[2];
const out = process.argv[3];
const S = '/tmp/claude-0/-home-user-Test-Rawang/a2869492-f02d-50b5-bdf1-8f886fd5f8b1/scratchpad';
const blobs = {
  c395dacda9de9fefdbf2347cb262be34: S + '/artifact-files/bf1cdcb0-3e5b-4501-b418-ad923e9971f5/c395dacda9de9fefdbf2347cb262be34.png',
  '77ef9a686268b455a59ec69dd09f559e': S + '/artifact-files/bf1cdcb0-3e5b-4501-b418-ad923e9971f5/77ef9a686268b455a59ec69dd09f559e.jpg',
  e1001156f33b996dfb9e92dd0dd81e10: S + '/artifact-files/bf1cdcb0-3e5b-4501-b418-ad923e9971f5/e1001156f33b996dfb9e92dd0dd81e10.jpg',
  '39ed8d329bce7cc4fe030a06cd8982f3': S + '/artifact-files/bf1cdcb0-3e5b-4501-b418-ad923e9971f5/39ed8d329bce7cc4fe030a06cd8982f3.jpg',
  fe7e39ebb3697bbef6ee6b2eb8e5abfb: S + '/p4/up/foto_guru.jpg',
  '4dda6844c3497bd23254ba6efa4ea4ef': S + '/p4/up/poster.jpg',
  c416507b1c90006bbf7a9721c2a1e108: S + '/p4/up/poster_patung.jpg',
  '749d9be3b121943410fbab7ebf8a9f4d': S + '/p4/up/poster_pasu.jpg',
};
const deck = JSON.parse(fs.readFileSync(root + '/project/deck.json', 'utf8'));
const css = `* { margin: 0 } body { font: 32px/1.2 sans-serif } body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate } section[hidden], aside, noscript { display: none !important } h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 } p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty } x-shape, x-icon, x-embed { display: block } *{animation:none!important;transition:none!important}`;
const slides = deck.order.map(id => fs.readFileSync(root + '/project/slides/' + id + '.html', 'utf8')).join('\n');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style><link rel="stylesheet" href="/project/deck.css"></head><body>${slides}</body></html>`;
(async () => {
  const b = await chromium.launch({ args: ['--host-resolver-rules=MAP * ^NOTFOUND'] });
  const ctx = await b.newContext({ javaScriptEnabled: false, viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  let first = true;
  await page.route('**/*', r => {
    const u = new URL(r.request().url());
    if (r.request().isNavigationRequest()) {
      if (first) { first = false; return r.fulfill({ body: html, contentType: 'text/html' }); }
      return r.abort('aborted');
    }
    if (u.pathname === '/project/deck.css') return r.fulfill({ body: fs.readFileSync(root + '/project/deck.css'), contentType: 'text/css' });
    const m = u.pathname.match(/^\/_blob\/([0-9a-f]{32})/);
    if (m && blobs[m[1]]) return r.fulfill({ body: fs.readFileSync(blobs[m[1]]), contentType: blobs[m[1]].endsWith('png') ? 'image/png' : 'image/jpeg' });
    return r.abort('aborted');
  });
  await page.goto('http://deck.local/');
  await page.waitForTimeout(800);
  await page.evaluate(() => {
    for (const s of document.querySelectorAll('body > section')) {
      const kids = [...s.children];
      const fi = kids.findIndex(k => getComputedStyle(k).position !== 'absolute' && k.tagName !== 'ASIDE');
      kids.forEach((k, i) => { if (getComputedStyle(k).position === 'absolute' && (fi < 0 || i < fi)) k.style.zIndex = -1; });
    }
  });
  const meta = [];
  const secs = await page.$$('body > section');
  for (let i = 0; i < secs.length; i++) {
    const id = deck.order[i];
    await secs[i].scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
    const info = await secs[i].evaluate(s => {
      const r0 = s.getBoundingClientRect();
      const box = e => { const r = e.getBoundingClientRect(); return { x: r.left - r0.left, y: r.top - r0.top, w: r.width, h: r.height }; };
      return {
        links: [...s.querySelectorAll('a[href]')].map(a => ({ href: a.href, ...box(a) })),
        videos: [...s.querySelectorAll('img[data-video]')].map(v => ({ ...box(v) })),
        notes: (s.querySelector('aside') || {}).innerText || '',
        frags: s.querySelectorAll('.fragment').length,
      };
    });
    const n = String(i + 1).padStart(2, '0');
    await secs[i].screenshot({ path: `${out}/${n}a.png` });
    if (info.frags) {
      await secs[i].evaluate(s => s.querySelectorAll('.fragment').forEach(f => f.classList.add('visible')));
      await page.waitForTimeout(100);
      await secs[i].screenshot({ path: `${out}/${n}b.png` });
    }
    meta.push({ id, n, ...info });
  }
  fs.writeFileSync(out + '/meta.json', JSON.stringify(meta, null, 1));
  await b.close();
})();
