// Crea regole.png e regole.pdf dalla scheda (node brand/regole/render.js)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const f = 'file://' + path.join(__dirname, 'regole.html');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto(f, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  await p.screenshot({ path: path.join(__dirname, 'regole.png'), fullPage: true });
  const h = await p.evaluate(() => document.body.scrollHeight);
  await p.pdf({ path: path.join(__dirname, 'regole.pdf'), width: '1600px', height: h + 'px', printBackground: true });
  await b.close();
})();
