const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const [src, out, hash] of JSON.parse(process.argv[2])) {
    const p = await b.newPage();
    await p.route('**/*', r => r.request().url().startsWith('file:') ? r.continue() : r.abort());
    await p.goto('file://' + src + (hash || ''));
    await p.waitForTimeout(600);
    await p.emulateMedia({ media: 'print' });
    await p.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
    await p.close();
  }
  await b.close();
})();
