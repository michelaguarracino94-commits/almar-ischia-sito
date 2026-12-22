// "A day round the island": the Gulf stays on screen while the day is read, stop by stop.
// Each chapter that reaches the middle of the screen moves the view to its stop and draws the route that far.
import { MAPS } from "/js/maps-data.js";
import { contours } from "/js/layout-mare.js";
import { curve, esc } from "/js/gulfmap.js";

const R = MAPS.routes["ischia-round-the-island"];
const svg = document.getElementById("voyage-map");
const chapters = [...document.querySelectorAll("[data-stop]")];
const clock = document.getElementById("voyage-clock");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const narrow = () => matchMedia("(max-width:900px)").matches;
const stopIndex = (key) => R.stops.findIndex((s) => s[2] === key);

// The whole picture is drawn once; moving along the day only changes the view and a few classes.
function build() {
  const world = [560, 380, 620, 330];
  let s = contours(svg, world, "#e4eef6", "#cfdeec", "#f5f8fb", "#0f1f3d80");
  R.legs.forEach((l, i) => {
    const d = curve(l);
    s += '<path class="leg-base" d="' + d + '" fill="none" stroke="#8f6f3e" stroke-opacity=".28" stroke-width="1.1" stroke-dasharray="3 3" stroke-linecap="round"/>' +
      '<path class="leg" data-leg="' + i + '" pathLength="1" d="' + d + '" fill="none" stroke="#8f6f3e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>';
  });
  R.stops.forEach(([x, y, key, dir, kind], i) => {
    const name = key === "forio" ? "Forio" : MAPS.names[key][0];
    const a = dir * Math.PI / 180, dx = Math.cos(a), dy = -Math.sin(a);
    const tx = x + dx * 9, ty = y + dy * 9 + 2, anchor = dx > 0.3 ? "start" : dx < -0.3 ? "end" : "middle";
    s += '<g class="stop" data-i="' + i + '"><circle cx="' + x + '" cy="' + y + '" r="' + (kind === 0 ? 3.2 : 2.4) + '"/>' +
      '<text x="' + tx.toFixed(1) + '" y="' + ty.toFixed(1) + '" text-anchor="' + anchor + '">' + esc(name) + "</text></g>";
  });
  svg.innerHTML = s;
}

// The view: a box around a stop, or the whole island. On a wide screen the text column covers the left,
// so the stop sits in the middle of what stays visible.
function boxFor(i) {
  const W = svg.clientWidth || 1200, H = svg.clientHeight || 800, aspect = W / H;
  const left = narrow() ? 0 : 0.42;
  if (i < 0) {
    const [x, y, w, h] = R.vb, pad = 30, cw = w + 2 * pad;
    const Ht = Math.max(h + 2 * pad, cw / (1 - left) / aspect), Wt = Ht * aspect;
    return [x + w / 2 - (left * Wt + (1 - left) * Wt / 2), y + h / 2 - Ht / 2, Wt, Ht];
  }
  const [x, y] = R.stops[i];
  const Wt = narrow() ? 240 : 520, Ht = Wt / aspect;
  return [x - (left * Wt + (1 - left) * Wt / 2), y - Ht / 2, Wt, Ht];
}

let view = null, anim = 0;
function moveTo(box) {
  cancelAnimationFrame(anim);
  if (!view || reduce) { view = box; svg.setAttribute("viewBox", box.map((v) => v.toFixed(1)).join(" ")); return; }
  const from = view.slice(), t0 = performance.now(), dur = 1300;
  const step = (t) => {
    const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4);
    view = from.map((v, j) => v + (box[j] - v) * e);
    svg.setAttribute("viewBox", view.map((v) => v.toFixed(1)).join(" "));
    if (k < 1) anim = requestAnimationFrame(step);
  };
  anim = requestAnimationFrame(step);
}

// Legs before the stop are drawn, the leg arriving at it is drawn now, the rest wait faintly.
let current = null;
function show(ch) {
  const key = ch.dataset.stop, i = key === "start" ? -1 : key === "end" ? R.stops.length : stopIndex(key);
  if (i === current) return;
  const prev = current; current = i;
  for (const c of chapters) c.classList.toggle("on", c === ch);
  svg.querySelectorAll(".leg").forEach((p, k) => {
    const done = i === R.stops.length ? true : k < i;
    const arriving = k === i - 1 && prev !== null && prev < i;
    p.getAnimations().forEach((a) => a.cancel());
    p.style.strokeDasharray = "1";
    if (arriving && !reduce) {
      p.style.strokeDashoffset = "0";
      p.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1300, easing: "cubic-bezier(.22,1,.36,1)" });
    } else p.style.strokeDashoffset = done ? "0" : "1";
  });
  svg.querySelectorAll(".stop").forEach((g) => {
    const k = +g.dataset.i;
    g.classList.toggle("seen", i >= R.stops.length || k <= i);
    g.classList.toggle("here", k === i || (i === R.stops.length && k === 0));
  });
  moveTo(boxFor(i === R.stops.length ? -1 : i));
  if (clock) clock.textContent = ch.dataset.clock || "";
}

build();
view = null; moveTo(boxFor(-1));
const io = new IntersectionObserver((entries) => {
  for (const e of entries) if (e.isIntersecting) show(e.target);
}, { rootMargin: "-45% 0px -45% 0px" });
chapters.forEach((c) => io.observe(c));

let w = innerWidth;
addEventListener("resize", () => { if (Math.abs(innerWidth - w) > 40) { w = innerWidth; view = null; moveTo(boxFor(current === null || current >= R.stops.length ? -1 : current)); } });
