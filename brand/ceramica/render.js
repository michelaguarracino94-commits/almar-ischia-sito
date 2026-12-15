// Prova «ceramica»: dai file html fa i PDF, le immagini delle singole pagine
// e una foto d'insieme dei pezzi appoggiati sul marmo (composizione.html).
// Uso, dalla cartella del progetto:  node brand/ceramica/render.js
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");

const ROOT = path.join(__dirname, "..", ".."), HERE = __dirname, IMG = path.join(HERE, "immagini");
const TYPES = { ".html": "text/html", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

const PEZZI = [
  // file html, PDF, misura pagina in mm, abbondanza da togliere nelle immagini (mm)
  ["biglietti.html", "almar-biglietti-stampa.pdf", 91, 61, 3],
  ["sottobicchieri.html", "almar-sottobicchieri-stampa.pdf", 101, 101, 3],
  ["conferma-it.html", "almar-conferma-prenotazione-it.pdf", 210, 297, 0],
  ["conferma-en.html", "almar-booking-confirmation-en.pdf", 210, 297, 0],
  ["carta-it.html", "almar-carta-del-mare-it.pdf", 148, 210, 0],
  ["carta-en.html", "almar-sea-menu-en.pdf", 148, 210, 0],
];

(async () => {
  fs.mkdirSync(IMG, { recursive: true });
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/brand/ceramica/`;
  const browser = await browser_();
  const mm = 96 / 25.4;
  for (const [html, pdf, w, h, bleed] of PEZZI) {
    const p = await browser.newPage({ deviceScaleFactor: 3 });
    p.on("pageerror", (e) => console.log(html, e.message));
    await p.goto(url + html);
    await p.waitForSelector("body.ready");
    await p.pdf({ path: path.join(HERE, pdf), width: w + "mm", height: h + "mm", printBackground: true });
    const pagine = await p.locator("section.pag").all();
    for (let i = 0; i < pagine.length; i++) {
      const nome = path.join(IMG, `${html.replace(".html", "")}-${i + 1}.png`);
      if (!bleed) { await pagine[i].screenshot({ path: nome }); continue; }
      const b = await pagine[i].boundingBox();
      await p.screenshot({
        path: path.join(IMG, `${html.replace(".html", "")}-${i + 1}.png`), fullPage: true,
        clip: { x: b.x + bleed * mm, y: b.y + bleed * mm, width: (w - 2 * bleed) * mm, height: (h - 2 * bleed) * mm },
      });
    }
    await p.close();
  }
  const mock = await browser.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 1.5 });
  await mock.goto(url + "composizione.html");
  await mock.waitForTimeout(800);
  await mock.screenshot({ path: path.join(HERE, "composizione.jpg"), type: "jpeg", quality: 90 });
  await browser.close();
  server.close();
  console.log("fatto");
})();

function browser_() { return chromium.launch(); }
