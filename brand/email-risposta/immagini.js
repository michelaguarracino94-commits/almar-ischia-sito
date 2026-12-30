// Disegna logo.png e apertura.jpg (la passerella della barca con la frase nel cielo), a doppia risoluzione.
// Uso: node immagini.js <foto originale da Wix Media 600071_0d5838a374234dc6a0ec09842c5f9e18~mv2.jpg>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const sole = fs.readFileSync(path.join(__dirname, '../../site/img/segni/sole.svg'), 'utf8').replace(/<\?xml[^>]*>/, '');
const foto = 'data:image/jpeg;base64,' + fs.readFileSync(process.argv[2]).toString('base64');
const font = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@500&display=swap">';
const logo = `<!DOCTYPE html><meta charset="utf-8">${font}<style>body{margin:0}
#l{display:inline-flex;flex-direction:column;align-items:center;padding:4px 6px;color:#13233A}
#l svg{width:46px;height:46px;display:block}#l b{font:400 32px/1 Marcellus,serif;margin:8px 0 0}
#l i{font:500 9px/1 Figtree,sans-serif;letter-spacing:.34em;margin:8px 0 0 .34em;text-transform:uppercase}</style><div id="l">${sole}<b>ALMAR</b><i>Ischia</i></div>`;
// taglio: fuori la fascia sfocata in basso; il bordo della passerella resta al centro
const ap = `<!DOCTYPE html><meta charset="utf-8">${font}<style>body{margin:0}
#l{position:relative;width:600px;height:600px;overflow:hidden}
#l img{position:absolute;width:1012px;left:-206px;top:0}
#l:after{content:"";position:absolute;inset:0 0 auto;height:310px;background:linear-gradient(rgba(19,35,58,.42),rgba(19,35,58,.3) 60%,rgba(19,35,58,0))}
#l p{position:absolute;z-index:1;inset:74px 0 auto;margin:0;text-align:center;font:400 54px/62px Marcellus,serif;color:#fff}</style>
<div id="l"><img src="${foto}"><p>Can’t wait to<br>sea you on board</p></div>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [html, opt] of [[logo, { path: 'logo.png', omitBackground: true }], [ap, { path: 'apertura.jpg', type: 'jpeg', quality: 82 }]]) {
    await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    console.log(opt.path, await p.evaluate(() => document.fonts.check('20px Marcellus')));
    await (await p.$('#l')).screenshot({ ...opt, path: path.join(__dirname, opt.path) });
  }
  await b.close();
})();
