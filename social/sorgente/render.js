// Fotografa ogni riquadro di tavola.html in PNG, in inglese e in italiano.
// Uso, dalla cartella social/sorgente:  node render.js   (le immagini vanno in ../instagram-lancio)
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");

const ROOT = __dirname, OUT = path.join(__dirname, "..", "instagram-lancio");
const TYPES = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml", ".jpg": "image/jpeg", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const port = server.address().port;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 1 });
  for (const lang of ["en", "it"]) {
    await page.goto(`http://localhost:${port}/tavola.html?lang=${lang}`);
    await page.waitForSelector("body.ready");
    await page.waitForTimeout(300);
    for (const id of await page.$$eval("section.f", (s) => s.map((x) => x.id))) {
      const cover = id.startsWith("cover-");
      if (cover && lang === "it") continue; // le copertine non hanno testo
      const dir = path.join(OUT, cover ? "copertine" : id[0] === "p" ? "post" : "storie");
      fs.mkdirSync(dir, { recursive: true });
      const name = cover ? id : `${id}-${lang}`;
      await page.locator("#" + id).screenshot({ path: path.join(dir, name + ".jpg"), type: "jpeg", quality: 92 });
    }
  }
  await browser.close();
  server.close();
  console.log("fatto:", OUT);
})();
