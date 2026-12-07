// Home page: the day picker in the hero and "Where shall we take you?" on the Gulf.
import { MAPS } from "/js/maps-data.js";
import { contours } from "/js/layout-mare.js";

const it = document.body.dataset.lang === "it";
const XP = it ? "/esperienza.html" : "/experience.html";

// Every bookable day, in menu order. Transfers and the made-to-measure day are handled on WhatsApp.
const DAYS = [
  ["ischia-round-the-island", "Ischia, round the island", "Ischia, il giro dell’isola"],
  ["ischia-and-procida", "Ischia and Procida", "Ischia e Procida"],
  ["capri", "Capri", "Capri"],
  ["amalfi-and-positano", "Amalfi and Positano", "La Costiera: Amalfi e Positano"],
  ["sorrento", "Sorrento", "Sorrento"],
  ["ventotene", "Ventotene", "Ventotene"],
  ["ischia-half-day", "Ischia, half day", "Ischia, mezza giornata"],
  ["sant-angelo-and-ischia-ponte", "Sant’Angelo and Ischia Ponte", "Sant’Angelo e Ischia Ponte"],
  ["the-sunset", "The sunset", "Il tramonto"],
  ["dinner-in-procida", "Dinner in Procida", "Cena a Procida"]
];

// Three days we love, with the skipper's notes. Only facts already on the menu.
const FEAT = [
  { s: "ischia-round-the-island", start: ["Forio, 09:00", "Forio, ore 9:00"],
    notes: { sorgeto: ["Sorgeto", "Sorgeto"], castello: ["the Castello", "il Castello"] } },
  { s: "capri", start: ["Forio, 08:30", "Forio, ore 8:30"],
    notes: { faraglioni: ["under the Faraglioni", "sotto i Faraglioni"], marinagrande: ["three hours ashore", "tre ore a terra"] } },
  { s: "the-sunset", start: ["Forio, about 18:00", "Forio, verso le 18"],
    notes: { imperatore: ["the sun sets here", "qui scende il sole"] } }
];

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const r1 = (v) => Math.round(v * 10) / 10;
function curve(a) {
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

// Hero: the day picker sends the guest to that day's page, where the calendar lives.
const pick = document.getElementById("pick");
if (pick) {
  pick.innerHTML = DAYS.map(([s, en, itn]) => '<option value="' + s + '">' + esc(it ? itn : en) + "</option>").join("");
  document.getElementById("book").addEventListener("submit", (e) => {
    e.preventDefault();
    location.href = XP + "?slug=" + encodeURIComponent(pick.value);
  });
}

// The Gulf with the selected route drawn on it.
const svg = document.getElementById("gulf");
const list = document.getElementById("days");
function draw(slug) {
  const f = FEAT.find((x) => x.s === slug), rt = MAPS.routes[slug], L = it ? 1 : 0;
  const mob = matchMedia("(max-width:860px)").matches;
  const vb = mob ? [620, 330, 1000, 760] : [-100, 300, 2100, 900];
  svg.setAttribute("preserveAspectRatio", "xMidYMid " + (mob ? "slice" : "meet"));
  let s = contours(svg, vb, "#e4eef6", "#cfdeec", "#f5f8fb", "#0f1f3d73");
  for (const [n, x, y] of MAPS.labels) if (x > 400) s += '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Figtree, sans-serif" font-size="15" letter-spacing="6" fill="#0f1f3d" fill-opacity=".55">' + n + "</text>";
  for (const l of rt.legs) s += '<path class="route" pathLength="100" d="' + curve(l) + '" fill="none" stroke="#b08d57" stroke-width="2.6" stroke-dasharray="1.1 .85" stroke-linecap="round"/>';
  for (const [x, y, , , kind] of rt.stops) if (kind !== 2) s += '<circle cx="' + x + '" cy="' + y + '" r="' + (kind === 0 ? 6 : 4.5) + '" fill="' + (kind === 0 ? "#0f1f3d" : "#fff") + '" stroke="#0f1f3d" stroke-width="1.4"/>';
  for (const [x, y, k] of rt.stops) {
    const note = k === "forio" ? f.start[L] : f.notes[k] && f.notes[k][L];
    if (!note) continue;
    const up = k === "forio", lx = up ? x - 6 : x + 34, ly = up ? y - 34 : y + 48;
    s += '<text x="' + lx + '" y="' + ly + '" text-anchor="' + (up ? "end" : "start") + '" font-family="Nothing You Could Do, cursive" font-size="' + (mob ? 30 : 26) + '" fill="#1b315c" transform="rotate(-2 ' + lx + " " + ly + ')">' + esc(note) + "</text>";
  }
  svg.innerHTML = s;
  for (const b of list.querySelectorAll(".day")) b.setAttribute("aria-pressed", b.dataset.s === slug ? "true" : "false");
  svg.setAttribute("aria-label", (it ? "Il Golfo di Napoli con il percorso di " : "The Gulf of Naples with the route of ") + list.querySelector('[data-s="' + slug + '"] b').textContent);
}
if (svg && list) {
  list.addEventListener("click", (e) => { const b = e.target.closest(".day"); if (b) draw(b.dataset.s); });
  list.addEventListener("mouseover", (e) => { const b = e.target.closest(".day"); if (b && matchMedia("(hover:hover)").matches && b.getAttribute("aria-pressed") !== "true") draw(b.dataset.s); });
  let w = innerWidth;
  addEventListener("resize", () => { if (Math.abs(innerWidth - w) > 40) { w = innerWidth; const on = list.querySelector('[aria-pressed="true"]'); draw(on ? on.dataset.s : FEAT[0].s); } });
  draw(FEAT[0].s);
}
