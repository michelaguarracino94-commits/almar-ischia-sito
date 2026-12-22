// The Gulf of Naples drawn faintly (depth lines), with Almar's routes on it. Shared by the home and the experiences pages.
import { MAPS } from "/js/maps-data.js";
import { contours } from "/js/layout-mare.js";

export const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const r1 = (v) => Math.round(v * 10) / 10;
export function curve(a) {
  const p = [];
  for (let i = 0; i < a.length; i += 2) p.push([a[i], a[i + 1]]);
  if (p.length < 3) return "M" + p.map((q) => q.join(" ")).join(" L");
  const P = [p[0], ...p, p[p.length - 1]];
  let d = "M" + p[0].join(" ");
  for (let i = 1; i < P.length - 2; i++) {
    const [p0, p1, p2, p3] = [P[i - 1], P[i], P[i + 1], P[i + 2]];
    d += " C" + r1(p1[0] + (p2[0] - p0[0]) / 6) + " " + r1(p1[1] + (p2[1] - p0[1]) / 6) + " " +
      r1(p2[0] - (p3[0] - p1[0]) / 6) + " " + r1(p2[1] - (p3[1] - p1[1]) / 6) + " " + p2.join(" ");
  }
  return d;
}
// A small chevron halfway along a leg, pointing the way the boat goes.
function chevron(a, size, color) {
  const n = a.length / 2, seg = [];
  let total = 0;
  for (let i = 0; i < n - 1; i++) { const l = Math.hypot(a[2 * i + 2] - a[2 * i], a[2 * i + 3] - a[2 * i + 1]); seg.push(l); total += l; }
  let half = total / 2, i = 0;
  while (i < seg.length - 1 && half > seg[i]) { half -= seg[i]; i++; }
  const x0 = a[2 * i], y0 = a[2 * i + 1], x1 = a[2 * i + 2], y1 = a[2 * i + 3];
  const t = seg[i] ? half / seg[i] : 0, x = x0 + (x1 - x0) * t, y = y0 + (y1 - y0) * t;
  const ang = Math.atan2(y1 - y0, x1 - x0) * 180 / Math.PI;
  return '<path d="M' + r1(-size) + " " + r1(-size * 0.75) + " L0 0 L" + r1(-size) + " " + r1(size * 0.75) + '" transform="translate(' + r1(x) + " " + r1(y) + ") rotate(" + r1(ang) + ')" fill="none" stroke="' + color + '" stroke-width="' + r1(size * 0.32) + '" stroke-linecap="round" stroke-linejoin="round"/>';
}

// Fit a box to the screen's aspect ratio, padded, and centred in the part of the map not covered by the text panel.
function frame(box, aspect, left) {
  let [x, y, w, h] = box;
  const pad = Math.max(w, h) * 0.14;
  x -= pad; y -= pad; w += 2 * pad; h += 2 * pad;
  if (w < 520) { x -= (520 - w) / 2; w = 520; }
  const Ht = Math.max(h, w / (1 - left) / aspect), Wt = Ht * aspect;
  const x0 = x + w / 2 - (left * Wt + (1 - left) * Wt / 2), y0 = y + h / 2 - Ht / 2;
  return [x0, y0, Wt, Ht].map(Math.round);
}

// The Gulf, zoomed on one day, with the route, its direction and the names of its places.
// `start` is the handwritten note at Forio (the departure time); `left` the share of the width kept free for text.
export function drawRoute(svg, slug, { start = "", left = 0, lang = "en" } = {}) {
  const L = lang === "it" ? 1 : 0;
  const rt = MAPS.routes[slug];
  const W = svg.clientWidth || 1200, H = svg.clientHeight || 700;
  if (!rt) return drawGulf(svg);
  const vb = frame(rt.vb, W / H, left);
  const px = vb[2] / W;                     // map units per screen pixel
  svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
  let s = contours(svg, vb, "#e4eef6", "#cfdeec", "#f5f8fb", "#0f1f3d73");
  for (const [n, x, y] of MAPS.labels) s += '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Figtree, sans-serif" font-size="' + r1(12 * px) + '" letter-spacing="' + r1(5 * px) + '" fill="#0f1f3d" fill-opacity=".45">' + n + "</text>";

  // route: a white halo under a solid line, the way back lighter, a chevron on each leg
  for (const b of rt.back) s += '<path d="' + curve(b) + '" fill="none" stroke="#8f6f3e" stroke-opacity=".55" stroke-width="' + r1(1.6 * px) + '" stroke-dasharray="' + r1(5 * px) + " " + r1(5 * px) + '" stroke-linecap="round"/>';
  for (const l of rt.legs) {
    const d = curve(l);
    s += '<path d="' + d + '" fill="none" stroke="#fff" stroke-width="' + r1(7 * px) + '" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>' +
      '<path class="route" pathLength="1" d="' + d + '" fill="none" stroke="#8f6f3e" stroke-width="' + r1(2.6 * px) + '" stroke-linecap="round" stroke-linejoin="round"/>' +
      chevron(l, 6 * px, "#8f6f3e");
  }

  // places: Forio is the start, real stops are numbered, places passed are small dots.
  const boxes = [], fs = 13 * px;
  const gap = 3 * px;
  const hit = (q) => q.x < vb[0] + 8 * px || q.y < vb[1] + 8 * px || q.x + q.w > vb[0] + vb[2] - 8 * px || q.y + q.h > vb[1] + vb[3] - 8 * px ||
    boxes.some((o) => q.x < o.x + o.w + gap && q.x + q.w + gap > o.x && q.y < o.y + o.h + gap && q.y + q.h + gap > o.y);
  const marks = rt.stops.map(([x, y, key, dir, kind]) => ({ x, y, key, dir, kind, rad: (kind === 0 ? 7 : kind === 1 ? 9 : 3.5) * px }));
  for (const k of marks) boxes.push({ x: k.x - k.rad, y: k.y - k.rad, w: 2 * k.rad, h: 2 * k.rad });
  let n = 0, dots = "", names = "";
  for (const k of marks) {
    if (k.kind === 0) dots += '<circle cx="' + k.x + '" cy="' + k.y + '" r="' + r1(k.rad) + '" fill="#0f1f3d"/>';
    else if (k.kind === 1) {
      n++;
      dots += '<circle cx="' + k.x + '" cy="' + k.y + '" r="' + r1(k.rad) + '" fill="#fff" stroke="#0f1f3d" stroke-width="' + r1(1.2 * px) + '"/>' +
        '<text x="' + k.x + '" y="' + r1(k.y + 4 * px) + '" text-anchor="middle" font-family="Figtree, sans-serif" font-size="' + r1(11 * px) + '" font-weight="500" fill="#0f1f3d">' + n + "</text>";
    } else dots += '<circle cx="' + k.x + '" cy="' + k.y + '" r="' + r1(k.rad) + '" fill="#0f1f3d" fill-opacity=".7"/>';
    const label = k.kind === 0 ? (start || "Forio") : MAPS.names[k.key][L];
    const size = k.kind === 0 ? 22 * px : k.kind === 1 ? fs * 1.05 : fs * 0.92;
    const tw = label.length * size * (k.kind === 0 ? 0.42 : 0.5), th = size * 1.1;
    let best = null;
    for (const dist of [6, 12, 20, 30]) {
      for (const off of [0, 35, -35, 70, -70, 110, -110, 150, -150, 180]) {
        const a = (k.dir + off) * Math.PI / 180, dx = Math.cos(a), dy = -Math.sin(a);
        const cx = k.x + dx * (k.rad + dist * px), cy = k.y + dy * (k.rad + dist * px);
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
    names += k.kind === 0
      ? '<text x="' + r1(tx) + '" y="' + r1(best.y + th * 0.8) + '" text-anchor="' + best.anchor + '" font-family="Nothing You Could Do, cursive" font-size="' + r1(size) + '" fill="#1b315c" stroke="#e4eef6" stroke-width="' + r1(4 * px) + '" paint-order="stroke">' + esc(label) + "</text>"
      : '<text x="' + r1(tx) + '" y="' + r1(best.y + th * 0.8) + '" text-anchor="' + best.anchor + '" font-family="Figtree, sans-serif" font-size="' + r1(size) + '" font-weight="' + (k.kind === 1 ? 500 : 400) + '" fill="#0f1f3d" fill-opacity="' + (k.kind === 1 ? 1 : 0.75) + '" stroke="#e4eef6" stroke-width="' + r1(4 * px) + '" stroke-linejoin="round" paint-order="stroke">' + esc(label) + "</text>";
  }
  svg.innerHTML = s + dots + names;

  // the one motion on the page: the route is drawn once, as if by hand
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    for (const p of svg.querySelectorAll(".route")) {
      p.style.strokeDasharray = "1"; p.style.strokeDashoffset = "1";
      p.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1400, easing: "cubic-bezier(.22,1,.36,1)", fill: "forwards" });
    }
  }
}

// The whole Gulf with the main routes, very faint: used when a day has no fixed route.
export function drawGulf(svg) {
  const vb = [450, 300, 1500, 800];
  svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
  let s = contours(svg, vb, "#e4eef6", "#cfdeec", "#f5f8fb", "#0f1f3d59");
  for (const k of ["ischia-round-the-island", "ischia-and-procida", "capri"])
    for (const l of MAPS.routes[k].legs) s += '<path d="' + curve(l) + '" fill="none" stroke="#8f6f3e" stroke-opacity=".5" stroke-width="2" stroke-dasharray="7 6" stroke-linecap="round"/>';
  for (const [n, x, y] of MAPS.labels) if (x > 450 && y > 400) s += '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Figtree, sans-serif" font-size="15" letter-spacing="6" fill="#0f1f3d" fill-opacity=".45">' + n + "</text>";
  s += '<circle cx="798" cy="523" r="6" fill="#0f1f3d"/>';
  svg.innerHTML = s;
}
