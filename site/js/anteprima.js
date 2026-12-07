// Preview only: switch between the candidate openings of the home page (#golfo, #bandiera, #cornice, #santangelo).
const IMG = "https://static.wixstatic.com/media/";
const it = document.body.dataset.lang === "it";
const V = [
  ["golfo", it ? "Il Golfo" : "The Gulf", null],
  ["bandiera", it ? "La bandiera a poppa" : "Flag at the stern", "600071_43647a4de23240c3b017f296c236158b~mv2.jpg"],
  ["cornice", it ? "Cartolina" : "Postcard", null],
  ["santangelo", "Sant’Angelo", "600071_d11d0ff45f0a489a855cbd57091ef05d~mv2.jpg"]
];
const bar = document.createElement("nav");
bar.className = "preview-bar"; bar.setAttribute("aria-label", "Anteprima: apertura della home");
bar.innerHTML = V.map(([k, n]) => '<a href="#' + k + '">' + n + "</a>").join("");
document.body.appendChild(bar);
const img = document.querySelector(".hero>img");
function show() {
  const k = (V.find((v) => "#" + v[0] === location.hash) || V[0])[0];
  document.body.dataset.hero = k;
  const v = V.find((x) => x[0] === k);
  if (v[2]) img.src = IMG + v[2];
  for (const a of bar.querySelectorAll("a")) a.toggleAttribute("aria-current", a.getAttribute("href") === "#" + k);
}
addEventListener("hashchange", show);
show();
