// Hand-drawn maps for the destination pages (palette previews): the same coasts and sea routes as
// maps-data.js, redrawn with a marker stroke like the drawings. Fills every <figure data-map="…">.
import { MAPS } from "/js/maps-data.js";

const IT = document.body.dataset.lang === "it";
const POLYS = M_polys(MAPS.land);
const WAVE = "M0 0 c3 -4 6 -4 9 0 s6 4 9 0 s6 -4 9 0";
// The sailboat drawing (img/segni/barca.svg, 431 × 354), loaded once.
const boat = fetch("/img/segni/barca.svg").then((r) => r.text()).then((t) => (t.match(/ d="([^"]+)"/) || [])[1] || "").catch(() => "");

function M_polys(d) {
  return d.split("M").filter((p) => p.trim()).map((p) => {
    const n = p.match(/-?\d+\.?\d*/g).map(Number), out = [];
    for (let i = 0; i < n.length; i += 2) out.push([n[i], n[i + 1]]);
    return out;
  });
}
function dp(pts, tol) {
  if (pts.length < 3) return pts;
  const a = pts[0], b = pts[pts.length - 1], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1e-9;
  let i = 0, dmax = -1;
  for (let k = 1; k < pts.length - 1; k++) {
    const d = Math.abs(dy * pts[k][0] - dx * pts[k][1] + b[0] * a[1] - b[1] * a[0]) / L;
    if (d > dmax) { i = k; dmax = d; }
  }
  if (dmax <= tol) return [a, b];
  return dp(pts.slice(0, i + 1), tol).slice(0, -1).concat(dp(pts.slice(i), tol));
}
function chaikin(pts, n) {
  for (let r = 0; r < n; r++) {
    const q = [];
    for (let i = 0; i < pts.length; i++) {
      const p0 = pts[i], p1 = pts[(i + 1) % pts.length];
      q.push([.75 * p0[0] + .25 * p1[0], .75 * p0[1] + .25 * p1[1]], [.25 * p0[0] + .75 * p1[0], .25 * p0[1] + .75 * p1[1]]);
    }
    pts = q;
  }
  return pts;
}
// A slow hand tremor along the outline, perpendicular to it.
function wobble(pts, amp, seed) {
  let s = 0;
  return pts.map((p, i) => {
    const a = pts[(i - 1 + pts.length) % pts.length], b = pts[(i + 1) % pts.length];
    const tx = b[0] - a[0], ty = b[1] - a[1], L = Math.hypot(tx, ty) || 1;
    if (i) s += Math.hypot(p[0] - a[0], p[1] - a[1]);
    const k = amp * (Math.sin(s / 23 + seed) * .6 + Math.sin(s / 7.3 + seed * 2.1) * .4);
    return [p[0] - ty / L * k, p[1] + tx / L * k];
  });
}
const f1 = (v) => v.toFixed(1);
function catmull(a) {
  const p = [];
  for (let i = 0; i < a.length; i += 2) p.push([a[i], a[i + 1]]);
  if (p.length < 3) return "M" + p.map((q) => q.map(f1).join(" ")).join(" L");
  const P = [p[0], ...p, p[p.length - 1]];
  let d = "M" + p[0].map(f1).join(" ");
  for (let i = 1; i < P.length - 2; i++) {
    const [p0, p1, p2, p3] = [P[i - 1], P[i], P[i + 1], P[i + 2]];
    d += " C" + f1(p1[0] + (p2[0] - p0[0]) / 6) + " " + f1(p1[1] + (p2[1] - p0[1]) / 6) + " " +
      f1(p2[0] - (p3[0] - p1[0]) / 6) + " " + f1(p2[1] - (p3[1] - p1[1]) / 6) + " " + p2.map(f1).join(" ");
  }
  return d;
}
function inside(pt, poly) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [x1, y1] = poly[i], [x2, y2] = poly[j];
    if ((y1 > pt[1]) !== (y2 > pt[1]) && pt[0] < (x2 - x1) * (pt[1] - y1) / (y2 - y1 + 1e-12) + x1) c = !c;
  }
  return c;
}
function nearLand(pt, r) {
  for (const poly of POLYS) {
    if (inside(pt, poly)) return true;
    for (let i = 0; i < poly.length; i += 2) if (Math.hypot(poly[i][0] - pt[0], poly[i][1] - pt[1]) < r) return true;
  }
  return false;
}
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const name = (k) => MAPS.names[k][IT ? 1 : 0];

function label(s, text, size, sc, ang, pos) {
  const [x, y, , a0] = s;
  if (pos) return [x + pos[0] * sc, y + pos[1] * sc, text, pos[2], size];
  const a = (ang ?? a0) * Math.PI / 180, off = 14 * sc;
  const anchor = Math.cos(a) > .35 ? "start" : Math.cos(a) < -.35 ? "end" : "middle";
  return [x + Math.cos(a) * off, y - Math.sin(a) * off + size * sc * .35, text, anchor, size];
}

function draw(vb, routes, stops, labels, title, boatD) {
  const [x0, y0, w, h] = vb, sc = w / 1000, sw = 4.2 * sc, out = [];
  POLYS.forEach((poly, i) => {
    const xs = poly.map((p) => p[0]), ys = poly.map((p) => p[1]);
    if (Math.max(...xs) < x0 || Math.min(...xs) > x0 + w || Math.max(...ys) < y0 || Math.min(...ys) > y0 + h) return;
    if (Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)) < 7 * sc) return;
    const m = poly.length >> 1;
    let pts = dp(poly.slice(0, m + 1), 1.4 * sc).slice(0, -1).concat(dp(poly.slice(m).concat([poly[0]]), 1.4 * sc).slice(0, -1));
    if (pts.length < 4) return;
    pts = wobble(chaikin(pts, 2), 1.5 * sc, i * 1.7);
    out.push('<path class="mm-land" d="M' + pts.map((p) => p.map(f1).join(" ")).join(" L") + 'Z"/>');
  });
  const step = w / 6.5, waves = [];
  for (let gy = y0 + step * .6, j = 0; gy < y0 + h - step * .3; gy += step * .78, j++) {
    for (let gx = x0 + step * (.55 + (j % 2) * .5); gx < x0 + w - step * .4; gx += step) {
      const pt = [gx + Math.sin(j * 3.1 + gx) * step * .18, gy + Math.cos(j * 1.7 + gx) * step * .12];
      if (!nearLand(pt, step * .55) && !stops.some((s) => Math.hypot(pt[0] - s[0], pt[1] - s[1]) < step * .7))
        waves.push(`<path class="mm-wave" transform="translate(${f1(pt[0])} ${f1(pt[1])}) scale(${(1.05 * sc).toFixed(3)})" d="${WAVE}"/>`);
    }
  }
  out.push(...waves.slice(0, 16));
  for (const [rk, weight] of routes) {
    const r = MAPS.routes[rk];
    for (const leg of r.legs) out.push(`<path class="mm-route${weight < 1 ? " mm-faint" : ""}" d="${catmull(leg)}"/>`);
    for (const leg of r.back || []) out.push(`<path class="mm-route mm-back" d="${catmull(leg)}"/>`);
  }
  for (const [x, y, , , typ] of stops) {
    const rad = (typ !== 2 ? 7 : 5) * sc, c = [];
    for (let t = 0; t < 14; t++) c.push([x + rad * Math.cos(t / 14 * 2 * Math.PI), y + rad * Math.sin(t / 14 * 2 * Math.PI)]);
    out.push(`<path class="mm-stop${typ === 0 ? " mm-home" : ""}" d="M${wobble(c, .35 * sc, x).map((p) => p.map(f1).join(" ")).join(" L")}Z"/>`);
  }
  for (const [x, y, text, anchor, size] of labels)
    out.push(`<text class="mm-label" x="${f1(x)}" y="${f1(y)}" text-anchor="${anchor}" font-size="${f1(size * sc)}">` +
      (text.includes(" · ") ? `<tspan>${esc(text.split(" · ")[0])}</tspan><tspan class="mm-t"> · ${esc(text.split(" · ")[1])}</tspan>` : esc(text)) + "</text>");
  if (boatD) {
    const bs = 46 * sc / 354;
    out.push(`<path class="mm-boat" transform="translate(${f1(798 - 215 * bs - 30 * sc)} ${f1(523 - 354 * bs - 14 * sc)}) scale(${bs.toFixed(4)})" d="${boatD}"/>`);
  }
  return `<svg class="mm" viewBox="${x0} ${y0} ${w} ${h}" role="img" aria-label="${esc(title)}" style="--mm-sw:${sw.toFixed(2)};--mm-fs:${(11.5 * w / 360).toFixed(1)}px">${out.join("")}</svg>`;
}

const MAPDEF = {
  ischia() {
    const r = MAPS.routes["ischia-round-the-island"], [x0, y0, w, h] = r.vb, vb = [x0 - 20, y0 - 22, w + 40, h + 40], sc = vb[2] / 1000;
    const order = ["forio", "imperatore", "sorgeto", "santangelo", "maronti", "castello", "cartaromana", "fungo", "sanmontano"];
    const roman = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"];
    const ANG = { forio: 0, imperatore: 0, cartaromana: 180, castello: 180 };
    const POS = { sanmontano: [-16, 30, "start"], fungo: [14, 56, "start"], sorgeto: [-10, -26, "end"], santangelo: [0, -34, "middle"], maronti: [10, -18, "start"] };
    const st = r.stops.filter((s) => s[2] !== "ischiaporto");
    const labels = st.map((s) => label(s, roman[order.indexOf(s[2])] + " · " + name(s[2]), 17, sc, ANG[s[2]], POS[s[2]]));
    return [vb, [["ischia-round-the-island", 1]], st, labels,
      IT ? "Il giro dell’isola d’Ischia, da Forio in senso antiorario" : "Round the island of Ischia, anticlockwise from Forio"];
  },
  costiera() {
    const r = MAPS.routes["amalfi-and-positano"], vb = [700, 400, 1300, 600], sc = vb[2] / 1000;
    const ANG = { forio: 90, positano: 100, amalfi: 120, furore: 280 };
    const labels = r.stops.map((s) => label(s, name(s[2]), 21, sc, ANG[s[2]]))
      .concat([[871, 560, "Ischia", "middle", 19], [1042, 470, "Procida", "middle", 19], [1367, 950, "Capri", "middle", 19], [1621, 700, "Sorrento", "middle", 19]]);
    return [vb, [["amalfi-and-positano", 1]], r.stops, labels, IT ? "La rotta da Forio a Positano e Amalfi" : "The route from Forio to Positano and Amalfi"];
  },
  golfo() {
    const vb = [700, 230, 1300, 760], sc = vb[2] / 1000;
    const keys = [["ischia-round-the-island", .6], ["ischia-and-procida", .6], ["capri", 1], ["amalfi-and-positano", 1], ["transfer-naples", .6]];
    const all = {};
    for (const [rk] of keys) for (const s of MAPS.routes[rk].stops) all[s[2]] = s;
    const sel = ["forio", "corricella", "marinagrande", "positano", "amalfi", "beverello"].filter((k) => all[k]).map((k) => all[k]);
    const ANG = { forio: 200, corricella: 0, marinagrande: 0, positano: 100, amalfi: 100, beverello: 200 };
    const labels = sel.map((s) => label(s, name(s[2]), 19, sc, ANG[s[2]]))
      .concat([[871, 590, "Ischia"], [1050, 455, "Procida"], [1367, 950, "Capri"], [1400, 270, "Napoli"], [1650, 700, "Sorrento"], [1840, 690, IT ? "Costiera" : "Amalfi Coast"]]
        .map(([x, y, t]) => [x, y, t, "middle", 24]));
    return [vb, keys, sel, labels, IT ? "Il Golfo di Napoli con le rotte di Almar da Forio" : "The Gulf of Naples with Almar’s routes from Forio"];
  },
};

boat.then((boatD) => {
  for (const fig of document.querySelectorAll("figure[data-map]")) {
    const def = MAPDEF[fig.dataset.map];
    if (def) fig.innerHTML = draw(...def(), boatD);
  }
});
