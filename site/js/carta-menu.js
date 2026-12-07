// "The sea menu": the Gulf drawn faintly on the night-blue table, and a postcard of the place being read.
import { contours } from "/js/layout-mare.js";

const svg = document.getElementById("table-gulf");
if (svg) {
  svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
  svg.innerHTML = contours(svg, [450, 300, 1500, 800], "#0f1f3d", "#24406f", "#132a52", "#b08d5766");
}

// The postcard in the third column shows the place of the line being pointed at or focused.
const pc = document.getElementById("menu-pc");
const img = pc && pc.querySelector("img"), cap = pc && pc.querySelector("figcaption");
function show(a) {
  if (!pc || !a.dataset.img || img.getAttribute("src") === a.dataset.img) return;
  pc.classList.add("swap");
  setTimeout(() => { img.src = a.dataset.img; cap.textContent = a.dataset.alt || ""; pc.classList.remove("swap"); }, 180);
}
for (const a of document.querySelectorAll(".plate")) {
  a.addEventListener("pointerenter", () => show(a));
  a.addEventListener("focus", () => show(a));
}
