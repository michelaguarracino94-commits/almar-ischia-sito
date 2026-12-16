// Brand board: dal file html fa l'immagine (brand-board.png) e il PDF su una sola pagina.
// Uso, dalla cartella del progetto:  node brand/board/render.js
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");

const ROOT = path.join(__dirname, "..", ".."), HERE = __dirname;
const TYPES = { ".html": "text/html", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  // solo le cartelle che servono alla tavola, niente file nascosti
  const f = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]));
  const rel = path.relative(ROOT, f);
  const ok = !rel.startsWith("..") && !path.isAbsolute(rel) && /^(brand|social)[\\/]/.test(rel) && !rel.split(/[\\/]/).some((p) => p.startsWith("."));
  if (!ok || !fs.existsSync(f) || !fs.statSync(f).isFile()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

(async () => {
  await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
  const browser = await chromium.launch();
  const p = await browser.newPage({ viewport: { width: 2400, height: 1200 }, deviceScaleFactor: 1 });
  p.on("pageerror", (e) => console.log(e.message));
  p.on("requestfailed", (r) => console.log("manca", r.url()));
  p.on("response", (r) => { if (r.status() >= 400) console.log("manca", r.url()); });
  await p.goto(`http://localhost:${server.address().port}/brand/board/board.html`, { waitUntil: "networkidle" });
  await p.evaluate(() => document.fonts.ready);
  const h = await p.evaluate(() => Math.ceil(document.querySelector(".board").getBoundingClientRect().height));
  await p.screenshot({ path: path.join(HERE, "brand-board.png"), fullPage: true });
  await p.pdf({ path: path.join(HERE, "almar-brand-board.pdf"), width: "2400px", height: `${h}px`, printBackground: true, pageRanges: "1" });
  console.log("brand-board.png e almar-brand-board.pdf,", 2400, "x", h);
  await browser.close();
  server.close();
})();
