// Crea board.png e board.pdf dalla scheda (node brand/orizzonte/render.js)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const f = 'file://' + path.join(__dirname, 'board.html');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2400, height: 1200 }, deviceScaleFactor: 1 });
  await p.goto(f, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  await p.screenshot({ path: path.join(__dirname, 'board.png'), fullPage: true });
  const h = await p.evaluate(() => document.body.scrollHeight);
  await p.pdf({ path: path.join(__dirname, 'board.pdf'), width: '2400px', height: h + 'px', printBackground: true });
  await b.close();
})();
