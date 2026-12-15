// Dal biglietto.html: il PDF per la tipografia (2 pagine, con abbondanza),
// le immagini dei due lati già rifilati e un'anteprima dei due biglietti appoggiati.
// Uso, dalla cartella stampa/biglietti:  node render.js
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");

const ROOT = path.join(__dirname, "..", ".."), HERE = __dirname;
const TYPES = { ".html": "text/html", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/stampa/biglietti/`;
  const browser = await chromium.launch();

  // 1. PDF per la stampa: 91 x 61 mm, fronte e retro
  const page = await browser.newPage();
  await page.goto(url + "biglietto.html");
  await page.waitForSelector("body.ready");
  await page.pdf({ path: path.join(HERE, "almar-biglietto-stampa.pdf"), width: "91mm", height: "61mm", printBackground: true, pageRanges: "1-2" });

  // 2. i due lati rifilati (85 x 55 mm) in PNG, a 600 dpi circa
  const big = await browser.newPage({ deviceScaleFactor: 6.3 });
  await big.goto(url + "biglietto.html");
  await big.waitForSelector("body.ready");
  const mm = 96 / 25.4;
  for (const lato of ["fronte", "retro"]) {
    const b = await big.locator("#" + lato).boundingBox();
    await big.screenshot({ path: path.join(HERE, `${lato}.png`), clip: { x: b.x + 3 * mm, y: b.y + 3 * mm, width: 85 * mm, height: 55 * mm } });
  }

  // 3. anteprima: i due biglietti appoggiati su un fondo sabbia, formato storia
  const mock = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await mock.goto(url + "anteprima.html");
  await mock.waitForTimeout(500);
  await mock.screenshot({ path: path.join(HERE, "anteprima.png") });

  await browser.close();
  server.close();
  console.log("fatto");
})();
