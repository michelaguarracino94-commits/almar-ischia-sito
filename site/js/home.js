// Home page: the day picker in the hero and "Where shall we take you?" on the Gulf.
import { drawRoute, esc } from "/js/gulfmap.js";

const it = document.body.dataset.lang === "it";
const L = it ? 1 : 0;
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

// Three days we love. The departure note is the only handwriting on the map: a fact from the menu.
const FEAT = {
  "ischia-round-the-island": ["Forio, 09:00", "Forio, ore 9:00"],
  "capri": ["Forio, 08:30", "Forio, ore 8:30"],
  "the-sunset": ["Forio, about 18:00", "Forio, verso le 18"]
};

// Hero: the day picker sends the guest to that day's page, where the calendar lives.
const pick = document.getElementById("pick");
if (pick) {
  pick.innerHTML = DAYS.map(([s, en, itn]) => '<option value="' + s + '">' + esc(it ? itn : en) + "</option>").join("");
  document.getElementById("book").addEventListener("submit", (e) => {
    e.preventDefault();
    location.href = XP + "?slug=" + encodeURIComponent(pick.value);
  });
}

// "Where shall we take you?": the Gulf, zoomed on the chosen day.
const svg = document.getElementById("gulf");
const list = document.getElementById("days");
function draw(slug) {
  drawRoute(svg, slug, { start: FEAT[slug][L], left: matchMedia("(max-width:860px)").matches ? 0 : 0.4, lang: it ? "it" : "en" });
  for (const b of list.querySelectorAll(".day")) b.setAttribute("aria-pressed", b.dataset.s === slug ? "true" : "false");
  svg.setAttribute("aria-label", (it ? "Il percorso di " : "The route of ") + list.querySelector('[data-s="' + slug + '"] b').textContent);
}
if (svg && list) {
  list.addEventListener("click", (e) => { const b = e.target.closest(".day"); if (b) draw(b.dataset.s); });
  list.addEventListener("mouseover", (e) => { const b = e.target.closest(".day"); if (b && matchMedia("(hover:hover)").matches && b.getAttribute("aria-pressed") !== "true") draw(b.dataset.s); });
  let w = innerWidth;
  addEventListener("resize", () => { if (Math.abs(innerWidth - w) > 40) { w = innerWidth; const on = list.querySelector('[aria-pressed="true"]'); draw(on ? on.dataset.s : "ischia-round-the-island"); } });
  draw("ischia-round-the-island");
}
