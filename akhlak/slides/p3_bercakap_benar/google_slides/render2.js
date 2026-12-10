// Render each slide as a static background + one transparent PNG per animated element.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const root = process.argv[2];
const out = process.argv[3];
const S = '/tmp/claude-0/-home-user-Test-Rawang/a2869492-f02d-50b5-bdf1-8f886fd5f8b1/scratchpad';
const AF = S + '/artifact-files/bf1cdcb0-3e5b-4501-b418-ad923e9971f5/';
const blobs = {
  c395dacda9de9fefdbf2347cb262be34: AF + 'c395dacda9de9fefdbf2347cb262be34.png',
  '77ef9a686268b455a59ec69dd09f559e': AF + '77ef9a686268b455a59ec69dd09f559e.jpg',
  e1001156f33b996dfb9e92dd0dd81e10: AF + 'e1001156f33b996dfb9e92dd0dd81e10.jpg',
  '39ed8d329bce7cc4fe030a06cd8982f3': AF + '39ed8d329bce7cc4fe030a06cd8982f3.jpg',
  fe7e39ebb3697bbef6ee6b2eb8e5abfb: S + '/p4/up/foto_guru.jpg',
  '4dda6844c3497bd23254ba6efa4ea4ef': S + '/p4/up/poster.jpg',
  c416507b1c90006bbf7a9721c2a1e108: S + '/p4/up/poster_patung.jpg',
  '749d9be3b121943410fbab7ebf8a9f4d': S + '/p4/up/poster_pasu.jpg',
};
const deck = JSON.parse(fs.readFileSync(root + '/project/deck.json', 'utf8'));
const css = `* { margin: 0 } body { font: 32px/1.2 sans-serif } body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate } section[hidden], aside, noscript { display: none !important } h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 } p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty } x-shape, x-icon, x-embed { display: block }
*{animation:none!important;transition:none!important}
body.bg [data-anim], body.bg [data-anim] *{visibility:hidden!important}
body.layer, body.layer > section{background:transparent!important;background-image:none!important}
body.layer > section::before, body.layer > section::after{display:none!important}
body.layer > section *{visibility:hidden!important}
body.layer [data-l], body.layer [data-l] *{visibility:visible!important}
body.layer [data-l] [data-anim], body.layer [data-l] [data-anim] *{visibility:hidden!important}`;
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
  // Mark animated elements, show all fragments in their final state.
  await page.evaluate(() => {
    for (const s of document.querySelectorAll('body > section')) {
      const kids = [...s.children];
      const fi = kids.findIndex(k => getComputedStyle(k).position !== 'absolute' && k.tagName !== 'ASIDE');
      kids.forEach((k, i) => { if (getComputedStyle(k).position === 'absolute' && (fi < 0 || i < fi)) k.style.zIndex = -1; });
      s.querySelectorAll('.fragment').forEach(f => f.classList.add('visible'));
      let n = 0;
      s.querySelectorAll('.rise, .pop, .fade, .fragment').forEach(e => { if (!e.closest('aside')) e.setAttribute('data-anim', String(n++)); });
      s.querySelectorAll('.logo').forEach(e => { if (!e.closest('[data-anim]')) { e.setAttribute('data-anim', String(n++)); e.setAttribute('data-static', '1'); } });
      // links: put the href on the animated pill if it holds only the link, else make the link its own layer
      s.querySelectorAll('a[href]').forEach(a => {
        const anc = a.closest('[data-anim]');
        if (anc && anc.innerText.trim() === a.innerText.trim()) anc.setAttribute('data-href', a.href);
        else { a.setAttribute('data-anim', String(n++)); a.setAttribute('data-href', a.href); a.setAttribute('data-linkonly', anc ? anc.getAttribute('data-anim') : ''); }
      });
    }
  });
  const meta = [];
  const secs = await page.$$('body > section');
  for (let i = 0; i < secs.length; i++) {
    const id = deck.order[i];
    const n = String(i + 1).padStart(2, '0');
    await page.evaluate(k => { document.querySelectorAll('body > section').forEach((e, j) => e.style.display = j === k ? '' : 'none'); window.scrollTo(0, 0); }, i);
    await page.waitForTimeout(150);
    const info = await secs[i].evaluate(s => {
      const r0 = s.getBoundingClientRect();
      const box = e => { const r = e.getBoundingClientRect(); return { x: r.left - r0.left, y: r.top - r0.top, w: r.width, h: r.height }; };
      const delayOf = e => { const m = e.className.match && String(e.className).match(/\bd(\d)\b/); return m ? +m[1] : 0; };
      const layers = [...s.querySelectorAll('[data-anim]')].map(e => {
        const cls = String(e.className || '');
        const kind = e.hasAttribute('data-static') ? 'static' : e.hasAttribute('data-linkonly') ? 'link' : cls.includes('fragment') ? 'frag' : cls.includes('pop') ? 'pop' : cls.includes('fade') ? 'fade' : 'rise';
        const vid = e.matches('img[data-video]') ? e : e.querySelector('img[data-video]');
        return { idx: +e.getAttribute('data-anim'), kind, delay: delayOf(e), href: e.getAttribute('data-href'), parent: e.getAttribute('data-linkonly'),
          inside: (() => { const p = e.parentElement && e.parentElement.closest('[data-anim]'); return p ? +p.getAttribute('data-anim') : null; })(),
          box: box(e), video: vid ? box(vid) : null };
      });
      return { layers, notes: (s.querySelector('aside') || {}).innerText || '', r0: { x: r0.left, y: r0.top } };
    });
    // background
    await page.evaluate(() => document.body.className = 'bg');
    await secs[i].screenshot({ path: `${out}/${n}_bg.png` });
    await page.evaluate(() => document.body.className = 'layer');
    for (const L of info.layers) {
      await secs[i].evaluate((s, k) => { s.querySelectorAll('[data-l]').forEach(e => e.removeAttribute('data-l')); s.querySelector(`[data-anim="${k}"]`).setAttribute('data-l', '1'); }, String(L.idx));
      const pad = 20;
      const x0 = Math.max(0, Math.floor(L.box.x - pad)), y0 = Math.max(0, Math.floor(L.box.y - pad));
      const x1 = Math.min(1920, Math.ceil(L.box.x + L.box.w + pad)), y1 = Math.min(1080, Math.ceil(L.box.y + L.box.h + pad));
      L.clip = { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
      await page.screenshot({ path: `${out}/${n}_L${L.idx}.png`, omitBackground: true, clip: { x: info.r0.x + x0, y: info.r0.y + y0, width: x1 - x0, height: y1 - y0 } });
    }
    await page.evaluate(() => document.body.className = '');
    meta.push({ id, n, layers: info.layers, notes: info.notes });
  }
  fs.writeFileSync(out + '/meta.json', JSON.stringify(meta, null, 1));
  await b.close();
})();
