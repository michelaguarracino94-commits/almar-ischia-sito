// Disegna il logo della firma (sole in ottone, ALMAR in Marcellus, ISCHIA in Figtree) come PNG trasparente a doppia risoluzione.
// Nelle email i caratteri del sito non si caricano: per questo il logo è un'immagine. Uso: node brand/firma/logo.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const root = path.join(__dirname, '..', '..');
const sole = fs.readFileSync(path.join(root, 'site/img/segni/sole.svg'), 'utf8').replace(/<\?xml[^>]*>/, '');
const css = fs.readFileSync(path.join(root, 'site/css/orizzonte.css'), 'utf8');
const v = (k) => css.match(new RegExp('--' + k + ':\\s*([^;]+);'))[1].trim();
const html = (ink, acc) => `<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@500&display=swap">
<style>html,body{margin:0;background:transparent}
#l{display:inline-flex;flex-direction:column;align-items:center;padding:4px 6px;color:${ink}}
#l svg{width:46px;height:46px;color:${acc};display:block}
#l b{font:400 27px/1 Marcellus,serif;letter-spacing:.2em;margin:6px 0 0 .2em}
#l i{font:500 7.5px/1 Figtree,sans-serif;font-style:normal;letter-spacing:.42em;margin:6px 0 0 .42em;text-transform:uppercase}</style></head>
<body><div id="l">${sole}<b>ALMAR</b><i>Ischia</i></div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [name, ink, acc] of [['logo-firma.png', v('ink'), v('acc')]]) {
    await p.setContent(html(ink, acc), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    const el = await p.$('#l'); await el.screenshot({ path: path.join(__dirname, name), omitBackground: true });
    console.log(name, await el.boundingBox());
  }
  await b.close();
})();
