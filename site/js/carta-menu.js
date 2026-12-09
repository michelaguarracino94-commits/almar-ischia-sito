// The sea menu: the photograph in the third column follows the line being pointed at or focused.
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
