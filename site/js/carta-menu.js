// "The sea menu": the Gulf drawn faintly on the night-blue table, and a postcard of the place
// that appears beside the menu when a line is pointed at or focused.
import { contours } from "/js/layout-mare.js";

const svg = document.getElementById("table-gulf");
if (svg) {
  svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
  svg.innerHTML = contours(svg, [450, 300, 1500, 800], "#0f1f3d", "#24406f", "#132a52", "#b08d5766");
}

// The language link of the shared header points to the real pages; in the preview it goes to the twin menu.
const twin = document.body.dataset.lang === "it" ? "carta.html" : "carta-it.html";
for (const a of document.querySelectorAll("#head a[lang], #head a[hreflang], #head a")) {
  if (/esperienze\.html$|experiences\.html$/.test(a.getAttribute("href") || "") && /^(English|Italiano)$/.test(a.textContent.trim())) a.href = "/anteprima/" + twin;
}

const pc = document.getElementById("table-pc");
const img = pc && pc.querySelector("img"), cap = pc && pc.querySelector("figcaption");
let side = 0;
function show(a) {
  if (!pc || !a.dataset.img) { pc && pc.classList.remove("on"); return; }
  if (img.getAttribute("src") !== a.dataset.img) {
    img.src = a.dataset.img;
    cap.textContent = a.dataset.alt || "";
    side = 1 - side;
    pc.classList.toggle("right", side === 1);
  }
  pc.classList.add("on");
}
for (const a of document.querySelectorAll(".plate")) {
  a.addEventListener("pointerenter", () => show(a));
  a.addEventListener("focus", () => show(a));
}
document.querySelector(".menu")?.addEventListener("pointerleave", () => pc && pc.classList.remove("on"));
