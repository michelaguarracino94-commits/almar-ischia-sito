// Route map for one trip, drawn like a small nautical chart in the brand colours. Pure SVG, no libraries.
// Sea in depth bands round the coast, a faint graticule with real coordinates, a compass, a scale in km.
import { MAPS } from "/js/maps-data.js";

const NAVY = "#083A4F", TEAL = "#407E8C", TEALD = "#2F6572", SAND = "#E5E1DD", PAPER = "#F3F1EE", RED = "#7A1012", MUTED = "#44585F";
const SEA = ["#B4CFD2", "#C3DADC", "#D3E4E5", "#E2EEEE"];   // deep water to shallows

// Map units to geography. Forio is the anchor; checked against Capri, Sorrento and Procida.
const KM = 17.9;                                              // map units per kilometre
const LON0 = 13.8553, LAT0 = 40.7425, X0 = 798, Y0 = 523, KX = 1511, KY = 1987;   // units per degree
const gx = (lon) => X0 + (lon - LON0) * KX;
const gy = (lat) => Y0 - (lat - LAT0) * KY;
const dm = (deg, pos, neg) => {
  const a = Math.abs(deg); let d = Math.floor(a + 1e-9), m = Math.round((a - d) * 60);
  if (m === 60) { d += 1; m = 0; }
  return d + "°" + String(m).padStart(2, "0") + "′" + (deg >= 0 ? pos : neg);
};

// Sea names: [Italian, English, x, y]
const SEAS = [["GOLFO DI NAPOLI", "GULF OF NAPLES", 1330, 548], ["MAR TIRRENO", "TYRRHENIAN SEA", 470, 625]];

const r = (v) => Math.round(v * 10) / 10;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

// Catmull-Rom through the control points, as an SVG path.
function curve(a) {
  const p = [];
  for (let i = 0; i < a.length; i += 2) p.push([a[i], a[i + 1]]);
  if (p.length < 3) return "M" + p.map((q) => q.join(" ")).join(" L");
  const P = [p[0], ...p, p[p.length - 1]];
  let d = "M" + p[0].join(" ");
  for (let i = 1; i < P.length - 2; i++) {
    const [p0, p1, p2, p3] = [P[i - 1], P[i], P[i + 1], P[i + 2]];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += " C" + c1.map(r).join(" ") + " " + c2.map(r).join(" ") + " " + p2.join(" ");
  }
  return d;
}

// A small arrow halfway along a leg, pointing the way the boat goes.
function arrow(a, size) {
  const n = a.length / 2;
  let total = 0; const seg = [];
  for (let i = 0; i < n - 1; i++) { const l = Math.hypot(a[2 * i + 2] - a[2 * i], a[2 * i + 3] - a[2 * i + 1]); seg.push(l); total += l; }
  let half = total / 2, i = 0;
  while (i < seg.length - 1 && half > seg[i]) { half -= seg[i]; i++; }
  const x0 = a[2 * i], y0 = a[2 * i + 1], x1 = a[2 * i + 2], y1 = a[2 * i + 3];
  const t = seg[i] ? half / seg[i] : 0, x = x0 + (x1 - x0) * t, y = y0 + (y1 - y0) * t;
  const ang = Math.atan2(y1 - y0, x1 - x0) * 180 / Math.PI;
  return '<path d="M' + r(-size) + " " + r(-size * 0.7) + " L0 0 L" + r(-size) + " " + r(size * 0.7) + '" transform="translate(' + r(x) + " " + r(y) + ") rotate(" + r(ang) + ')" fill="none" stroke="' + NAVY + '" stroke-width="' + r(size * 0.3) + '" stroke-linecap="round" stroke-linejoin="round"/>';
}

const polyLen = (a) => { let t = 0; for (let i = 0; i + 3 < a.length; i += 2) t += Math.hypot(a[i + 2] - a[i], a[i + 3] - a[i + 1]); return t; };

// Text facts about a trip, for the legend under the map: numbered stops, places passed, distance.
export function routeInfo(slug, lang) {
  const m = MAPS.routes[slug];
  if (!m) return null;
  const k = lang === "it" ? 1 : 0;
  let units = 0;
  m.legs.forEach((l) => { units += polyLen(l); });
  m.back.forEach((b) => { units += polyLen(b); });
  const km = units / KM, nm = km / 1.852;
  const round = (v) => (v < 20 ? Math.max(1, Math.round(v)) : Math.round(v / 5) * 5);
  const name = (s) => MAPS.names[s[2]][k];
  return {
    km: round(km), nm: round(nm),
    stops: m.stops.filter((s) => s[4] === 1).map(name),
    passing: m.stops.filter((s) => s[4] === 2).map(name)
  };
}

export function routeMap(slug, lang, scale = 1) {
  const m = MAPS.routes[slug];
  if (!m) return "";
  const it = lang === "it";
  const [vx, vy, vw, vh] = m.vb;
  const u = vw / 100;                              // one percent of the map width
  const id = "m" + Math.random().toString(36).slice(2, 7);
  const fs = Math.max(u * 2.3, 2.2) * scale;       // larger type on small screens
  const inside = (x, y, pad) => x > vx + pad && x < vx + vw - pad && y > vy + pad && y < vy + vh - pad;
  let s = '<svg class="route-map" viewBox="' + m.vb.join(" ") + '" role="img" aria-label="' + esc(it ? "Mappa del percorso" : "Route map") + '" xmlns="http://www.w3.org/2000/svg">';
  s += "<defs>" +
    '<filter id="' + id + 'r" filterUnits="userSpaceOnUse" x="' + vx + '" y="' + vy + '" width="' + vw + '" height="' + vh + '"><feTurbulence type="fractalNoise" baseFrequency="' + (Math.round(8 / vw * 1e5) / 1e5) + '" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="' + r(u * 0.8) + '" xChannelSelector="R" yChannelSelector="G"/></filter>' +
    '<pattern id="' + id + 'h" width="' + r(u * 1.1) + '" height="' + r(u * 1.1) + '" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><line x1="0" y1="0" x2="0" y2="' + r(u * 1.1) + '" stroke="' + TEALD + '" stroke-width="' + r(u * 0.09) + '" stroke-opacity="0.28"/></pattern>' +
    '<clipPath id="' + id + 'c"><rect x="' + vx + '" y="' + vy + '" width="' + vw + '" height="' + vh + '"/></clipPath>' +
    "</defs>";
  // sea: deep water, then three lighter bands towards the coast, then the land on top
  s += '<rect x="' + vx + '" y="' + vy + '" width="' + vw + '" height="' + vh + '" fill="' + SEA[0] + '"/>';
  s += '<g clip-path="url(#' + id + 'c)">';
  s += '<g filter="url(#' + id + 'r)">';
  [[10, 1], [6.4, 2], [3.2, 3]].forEach(([w, i]) => { s += '<path d="' + MAPS.land + '" fill="none" stroke="' + SEA[i] + '" stroke-width="' + r(u * w) + '" stroke-linejoin="round"/>'; });
  // graticule under the land
  s += "</g>";
  const step = vw < 520 ? 0.1 : 0.2;
  const lon0 = (vx - X0) / KX + LON0, lon1 = (vx + vw - X0) / KX + LON0;
  const lat1 = LAT0 - (vy - Y0) / KY, lat0 = LAT0 - (vy + vh - Y0) / KY;
  const gt = fs * 0.5;
  let grid = "", gl = "";
  for (let k = Math.ceil(lon0 / step - 1e-9); k * step <= lon1; k++) {
    const lon = Math.round(k * step * 100) / 100, x = gx(lon);
    grid += '<line x1="' + r(x) + '" y1="' + vy + '" x2="' + r(x) + '" y2="' + (vy + vh) + '"/>';
    if (x > vx + u * 8 && x < vx + vw - u * 10) gl += '<text x="' + r(x + u * 0.5) + '" y="' + r(vy + u * 2.3) + '" font-size="' + r(gt) + '">' + dm(lon, "E", "W") + "</text>";
  }
  for (let k = Math.ceil(lat0 / step - 1e-9); k * step <= lat1; k++) {
    const lat = Math.round(k * step * 100) / 100, y = gy(lat);
    grid += '<line x1="' + vx + '" y1="' + r(y) + '" x2="' + (vx + vw) + '" y2="' + r(y) + '"/>';
    if (y > vy + u * 5 && y < vy + vh - u * 7) gl += '<text x="' + r(vx + u * 1.2) + '" y="' + r(y - u * 0.6) + '" font-size="' + r(gt) + '">' + dm(lat, "N", "S") + "</text>";
  }
  s += '<g stroke="' + NAVY + '" stroke-opacity="0.13" stroke-width="' + r(u * 0.08) + '" stroke-dasharray="' + r(u * 0.8) + " " + r(u * 0.8) + '">' + grid + "</g>";
  s += '<g filter="url(#' + id + 'r)">' +
    '<path d="' + MAPS.land + '" fill="' + SAND + '"/>' +
    '<path d="' + MAPS.land + '" fill="url(#' + id + 'h)"/>' +
    '<path d="' + MAPS.land + '" fill="none" stroke="' + NAVY + '" stroke-width="' + r(u * 0.2) + '" stroke-linejoin="round"/>' +
    '<path d="' + MAPS.land + '" fill="none" stroke="' + NAVY + '" stroke-opacity="0.3" stroke-width="' + r(u * 0.11) + '" transform="translate(' + r(u * 0.25) + " " + r(u * 0.18) + ')"/>' +
    "</g>";
  s += '<g font-family="Jost, sans-serif" fill="' + MUTED + '" fill-opacity="0.8">' + gl + "</g>";
  // sea and land names
  for (const [a, b, sx, y] of SEAS) {
    if (!inside(sx, y, u * 14)) continue;
    const word = it ? a : b;
    let sz = fs * 0.95, ls = fs * 0.5;
    const w = word.length * (sz * 0.45 + ls);
    if (w > vw * 0.5) { const f = vw * 0.5 / w; sz *= f; ls *= f; }      // shrink to fit small screens
    const half = word.length * (sz * 0.5 + ls) / 2;
    const x = Math.min(Math.max(sx, vx + u * 4 + half), vx + vw - u * 4 - half);   // keep inside the frame
    s += '<text x="' + r(x) + '" y="' + y + '" text-anchor="middle" font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="' + r(sz) + '" letter-spacing="' + r(ls) + '" fill="' + TEALD + '" fill-opacity="0.75">' + word + "</text>";
  }
  for (const [n, x, y] of MAPS.labels) {
    if (!inside(x, y, 0)) continue;
    s += '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Jost, sans-serif" font-size="' + r(fs * 0.62) + '" letter-spacing="' + r(fs * 0.3) + '" fill="' + NAVY + '" fill-opacity="0.55">' + n + "</text>";
  }
  // route: way back lighter, way out dashed and heavier, an arrow on each leg
  for (const b of m.back) s += '<path d="' + curve(b) + '" fill="none" stroke="' + TEALD + '" stroke-opacity="0.55" stroke-width="' + r(u * 0.3) + '" stroke-dasharray="' + r(u * 0.6) + " " + r(u * 0.9) + '" stroke-linecap="round"/>';
  for (const l of m.legs) s += '<path d="' + curve(l) + '" fill="none" stroke="' + NAVY + '" stroke-width="' + r(u * 0.42) + '" stroke-dasharray="' + r(u * 1.6) + " " + r(u * 0.9) + '" stroke-linecap="round" filter="url(#' + id + 'r)"/>' + arrow(l, u * 1.1);
  // stops: Forio is the start, real stops are numbered, places passed are small dots.
  // Labels go on the sea side, nudged round until they don't overlap or leave the map.
  const boxes = [];
  const hit = (q) => q.x < vx + u || q.y < vy + u || q.x + q.w > vx + vw - u || q.y + q.h > vy + vh - u ||
    boxes.some((o) => q.x < o.x + o.w && q.x + q.w > o.x && q.y < o.y + o.h && q.y + q.h > o.y);
  const marks = m.stops.map(([x, y, key, dir, kind]) => ({ x, y, key, dir, kind, rad: kind === 0 ? u * 1.25 : kind === 1 ? u * 1.05 : u * 0.5 }));
  for (const k of marks) boxes.push({ x: k.x - k.rad, y: k.y - k.rad, w: k.rad * 2, h: k.rad * 2 });
  let n = 0, out = "";
  for (const k of marks) {
    const { x, y, kind, rad } = k;
    const size = kind === 2 ? fs * 1.05 : fs * 1.3;
    const label = kind === 0 ? (it ? "Forio · partenza" : "Forio · start") : MAPS.names[k.key][it ? 1 : 0];
    if (kind === 2) out += '<circle cx="' + x + '" cy="' + y + '" r="' + r(rad) + '" fill="' + NAVY + '"/>';
    else {
      out += '<circle cx="' + x + '" cy="' + y + '" r="' + r(rad) + '" fill="' + (kind === 0 ? RED : PAPER) + '" stroke="' + (kind === 0 ? PAPER : NAVY) + '" stroke-width="' + r(u * 0.3) + '"/>';
      if (kind === 1) { n++; out += '<text x="' + x + '" y="' + r(y + fs * 0.32) + '" text-anchor="middle" font-family="Jost, sans-serif" font-size="' + r(fs * 0.78) + '" font-weight="500" fill="' + NAVY + '">' + n + "</text>"; }
    }
    const tw = label.length * size * 0.47, th = size * 0.95;
    // try positions round the stop; keep the one that overlaps and overflows least
    let best = null, bestPenalty = Infinity;
    search:
    for (const dist of [1, 1.9, 3, 4.5]) {
      for (const off of [0, 35, -35, 70, -70, 110, -110, 150, -150, 180]) {
        const a = (k.dir + off) * Math.PI / 180, dx = Math.cos(a), dy = -Math.sin(a);
        const cx = x + dx * (rad + u * dist), cy = y + dy * (rad + u * dist);
        const anchor = dx > 0.3 ? "start" : dx < -0.3 ? "end" : "middle";
        const bx = anchor === "start" ? cx : anchor === "end" ? cx - tw : cx - tw / 2;
        const by = dy > 0.3 ? cy : dy < -0.3 ? cy - th : cy - th / 2;
        const q = { x: bx, y: by, w: tw, h: th, anchor };
        const over = Math.max(0, vx + u - q.x) + Math.max(0, q.x + q.w - (vx + vw - u)) + Math.max(0, vy + u - q.y) + Math.max(0, q.y + q.h - (vy + vh - u));
        const overlaps = boxes.filter((o) => q.x < o.x + o.w && q.x + q.w > o.x && q.y < o.y + o.h && q.y + q.h > o.y).length;
        const penalty = over * 3 + overlaps * u * 4 + dist * 0.01;
        if (penalty < bestPenalty) { best = q; bestPenalty = penalty; }
        if (!hit(q)) { best = q; break search; }
      }
    }
    if (kind === 2 && bestPenalty >= u * 3) continue;   // no room: keep the dot, the name is in the legend
    boxes.push(best);
    const tx =best.anchor === "start" ? best.x : best.anchor === "end" ? best.x + tw : best.x + tw / 2;
    out += '<text x="' + r(tx) + '" y="' + r(best.y + th * 0.78) + '" text-anchor="' + best.anchor + '" font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-weight="500" font-size="' + r(size) + '" fill="' + NAVY + '" stroke="' + SEA[2] + '" stroke-width="' + r(size * 0.24) + '" paint-order="stroke" stroke-linejoin="round">' + esc(label) + "</text>";
  }
  s += out;
  s += "</g>";

  // frame, compass, scale bar
  s += '<rect x="' + r(vx + u * 0.5) + '" y="' + r(vy + u * 0.5) + '" width="' + r(vw - u) + '" height="' + r(vh - u) + '" fill="none" stroke="' + NAVY + '" stroke-width="' + r(u * 0.22) + '"/>';
  s += '<rect x="' + r(vx + u * 1) + '" y="' + r(vy + u * 1) + '" width="' + r(vw - u * 2) + '" height="' + r(vh - u * 2) + '" fill="none" stroke="' + NAVY + '" stroke-opacity="0.45" stroke-width="' + r(u * 0.09) + '"/>';
  const cx = vx + vw - u * 6.5, cy = vy + u * 7.5, cr = u * 3;
  s += '<g stroke="' + NAVY + '" fill="none" stroke-width="' + r(u * 0.14) + '"><circle cx="' + r(cx) + '" cy="' + r(cy) + '" r="' + r(cr) + '" fill="' + PAPER + '" fill-opacity="0.75"/>' +
    '<circle cx="' + r(cx) + '" cy="' + r(cy) + '" r="' + r(cr * 0.72) + '" stroke-opacity="0.4"/>' +
    '<path d="M' + r(cx) + " " + r(cy - cr * 0.95) + " L" + r(cx + cr * 0.2) + " " + r(cy) + " L" + r(cx) + " " + r(cy + cr * 0.95) + " L" + r(cx - cr * 0.2) + " " + r(cy) + 'Z" stroke-linejoin="round"/>' +
    '<path d="M' + r(cx) + " " + r(cy - cr * 0.95) + " L" + r(cx + cr * 0.2) + " " + r(cy) + " L" + r(cx) + " " + r(cy) + 'Z" fill="' + NAVY + '"/>' +
    '<path d="M' + r(cx - cr * 0.95) + " " + r(cy) + " L" + r(cx + cr * 0.95) + " " + r(cy) + '" stroke-opacity="0.4"/></g>' +
    '<text x="' + r(cx) + '" y="' + r(cy - cr - u * 0.7) + '" text-anchor="middle" font-family="Jost, sans-serif" font-size="' + r(fs * 0.75) + '" font-weight="500" letter-spacing="' + r(fs * 0.15) + '" fill="' + NAVY + '">N</text>';
  let km = 1;
  for (const c of [1, 2, 5, 10, 20, 50]) if (c * KM <= vw * 0.26) km = c;
  const bw = km * KM, bx = vx + u * 3.5, by = vy + vh - u * 4.2, bh = u * 0.75;
  s += '<rect x="' + r(bx - u * 1.2) + '" y="' + r(by - fs * 1.15) + '" width="' + r(bw + u * 2.4) + '" height="' + r(bh + fs * 1.15 + u * 1.2) + '" fill="' + PAPER + '" fill-opacity="0.82"/>';
  s += '<g stroke="' + NAVY + '" stroke-width="' + r(u * 0.12) + '"><rect x="' + r(bx) + '" y="' + r(by) + '" width="' + r(bw / 2) + '" height="' + r(bh) + '" fill="' + NAVY + '"/><rect x="' + r(bx + bw / 2) + '" y="' + r(by) + '" width="' + r(bw / 2) + '" height="' + r(bh) + '" fill="' + PAPER + '"/></g>' +
    '<g font-family="Jost, sans-serif" font-size="' + r(fs * 0.62) + '" fill="' + NAVY + '"><text x="' + r(bx) + '" y="' + r(by - u * 0.6) + '">0</text><text x="' + r(bx + bw) + '" y="' + r(by - u * 0.6) + '" text-anchor="end">' + km + " km</text></g>";
  s += "</svg>";
  return s;
}