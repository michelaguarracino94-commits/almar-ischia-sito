// Hand-drawn route map for one trip, in the brand colours. Pure SVG, no libraries.
import { MAPS } from "/js/maps-data.js";

const INK = "#121417", MUTED = "#4E5156", ACCENT = "#7A5C2E", SOFT = "#ECE8E0", BG = "#FAF8F4";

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
const r = (v) => Math.round(v * 10) / 10;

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
  return '<path d="M' + r(-size) + " " + r(-size * 0.7) + " L0 0 L" + r(-size) + " " + r(size * 0.7) + '" transform="translate(' + r(x) + " " + r(y) + ") rotate(" + r(ang) + ')" fill="none" stroke="' + ACCENT + '" stroke-width="' + r(size * 0.28) + '" stroke-linecap="round" stroke-linejoin="round"/>';
}

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

export function routeMap(slug, lang, scale = 1) {
  const m = MAPS.routes[slug];
  if (!m) return "";
  const it = lang === "it";
  const [vx, vy, vw, vh] = m.vb;
  const u = vw / 100;                     // one percent of the map width
  const id = "m" + Math.random().toString(36).slice(2, 7);
  const fs = Math.max(u * 2.3, 2.2) * scale;   // larger type on small screens
  let s = '<svg class="route-map" viewBox="' + m.vb.join(" ") + '" role="img" aria-label="' + esc(it ? "Mappa del percorso" : "Route map") + '" xmlns="http://www.w3.org/2000/svg">';
  s += "<defs>" +
    '<filter id="' + id + 'r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="' + r(1.6 / vw * 10) / 10 + '" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="' + r(u * 1.2) + '" xChannelSelector="R" yChannelSelector="G"/></filter>' +
    '<pattern id="' + id + 'h" width="' + r(u * 1.1) + '" height="' + r(u * 1.1) + '" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><line x1="0" y1="0" x2="0" y2="' + r(u * 1.1) + '" stroke="' + MUTED + '" stroke-width="' + r(u * 0.09) + '" stroke-opacity="0.35"/></pattern>' +
    '<clipPath id="' + id + 'c"><rect x="' + vx + '" y="' + vy + '" width="' + vw + '" height="' + vh + '"/></clipPath>' +
    "</defs>";
  s += '<rect x="' + vx + '" y="' + vy + '" width="' + vw + '" height="' + vh + '" fill="' + BG + '"/>';
  s += '<g clip-path="url(#' + id + 'c)">';
  // land: soft fill, hatching, a sketched double outline
  s += '<g filter="url(#' + id + 'r)">' +
    '<path d="' + MAPS.land + '" fill="' + SOFT + '"/>' +
    '<path d="' + MAPS.land + '" fill="url(#' + id + 'h)"/>' +
    '<path d="' + MAPS.land + '" fill="none" stroke="' + INK + '" stroke-width="' + r(u * 0.22) + '" stroke-linejoin="round"/>' +
    '<path d="' + MAPS.land + '" fill="none" stroke="' + INK + '" stroke-opacity="0.35" stroke-width="' + r(u * 0.12) + '" transform="translate(' + r(u * 0.25) + " " + r(u * 0.18) + ')"/>' +
    "</g>";
  // place names
  for (const [n, x, y] of MAPS.labels) {
    if (x < vx || x > vx + vw || y < vy || y > vy + vh) continue;
    s += '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Jost, sans-serif" font-size="' + r(fs * 0.62) + '" letter-spacing="' + r(fs * 0.3) + '" fill="' + MUTED + '">' + n + "</text>";
  }
  // route: way out solid-dashed, way back lighter
  for (const b of m.back) s += '<path d="' + curve(b) + '" fill="none" stroke="' + ACCENT + '" stroke-opacity="0.45" stroke-width="' + r(u * 0.3) + '" stroke-dasharray="' + r(u * 0.6) + " " + r(u * 0.9) + '" stroke-linecap="round"/>';
  for (const l of m.legs) s += '<path d="' + curve(l) + '" fill="none" stroke="' + ACCENT + '" stroke-width="' + r(u * 0.42) + '" stroke-dasharray="' + r(u * 1.6) + " " + r(u * 0.9) + '" stroke-linecap="round" filter="url(#' + id + 'r)"/>' + arrow(l, u * 1.1);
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
    if (kind === 2) out += '<circle cx="' + x + '" cy="' + y + '" r="' + r(rad) + '" fill="' + ACCENT + '"/>';
    else {
      out += '<circle cx="' + x + '" cy="' + y + '" r="' + r(rad) + '" fill="' + (kind === 0 ? ACCENT : BG) + '" stroke="' + ACCENT + '" stroke-width="' + r(u * 0.3) + '"/>';
      if (kind === 1) { n++; out += '<text x="' + x + '" y="' + r(y + fs * 0.32) + '" text-anchor="middle" font-family="Jost, sans-serif" font-size="' + r(fs * 0.78) + '" font-weight="500" fill="' + ACCENT + '">' + n + "</text>"; }
    }
    const tw = label.length * size * 0.43, th = size * 0.95;
    let best = null;
    for (const dist of [1, 1.9, 3]) {
      for (const off of [0, 35, -35, 70, -70, 110, -110, 150, -150, 180]) {
        const a = (k.dir + off) * Math.PI / 180, dx = Math.cos(a), dy = -Math.sin(a);
        const cx = x + dx * (rad + u * dist), cy = y + dy * (rad + u * dist);
        const anchor = dx > 0.3 ? "start" : dx < -0.3 ? "end" : "middle";
        const bx = anchor === "start" ? cx : anchor === "end" ? cx - tw : cx - tw / 2;
        const by = dy > 0.3 ? cy : dy < -0.3 ? cy - th : cy - th / 2;
        const q = { x: bx, y: by, w: tw, h: th, anchor };
        if (!hit(q)) { best = q; break; }
        if (!best) best = q;
      }
      if (best && !hit(best)) break;
    }
    boxes.push(best);
    const tx = best.anchor === "start" ? best.x : best.anchor === "end" ? best.x + tw : best.x + tw / 2;
    out += '<text x="' + r(tx) + '" y="' + r(best.y + th * 0.78) + '" text-anchor="' + best.anchor + '" font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="' + r(size) + '" fill="' + (kind === 2 ? MUTED : INK) + '" stroke="' + BG + '" stroke-width="' + r(size * 0.22) + '" paint-order="stroke">' + esc(label) + "</text>";
  }
  s += out;
  s += "</g>";
  // north arrow, hand-drawn
  const nx = vx + vw - u * 5, ny = vy + u * 6;
  s += '<g filter="url(#' + id + 'r)" stroke="' + INK + '" stroke-width="' + r(u * 0.2) + '" fill="none" stroke-linecap="round"><path d="M' + r(nx) + " " + r(ny + u * 3) + " L" + r(nx) + " " + r(ny - u * 2.4) + " M" + r(nx - u * 0.9) + " " + r(ny - u * 1.2) + " L" + r(nx) + " " + r(ny - u * 2.6) + " L" + r(nx + u * 0.9) + " " + r(ny - u * 1.2) + '"/></g>' +
    '<text x="' + r(nx) + '" y="' + r(ny + u * 5.6) + '" text-anchor="middle" font-family="Jost, sans-serif" font-size="' + r(fs * 0.7) + '" letter-spacing="' + r(fs * 0.2) + '" fill="' + INK + '">N</text>';
  s += "</svg>";
  return s;
}