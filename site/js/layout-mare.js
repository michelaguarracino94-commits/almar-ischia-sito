// Shared header and footer for the "Golfo accennato" pages. Each page sets <body data-lang data-page>.
// Contact and legal details: fill these in once known. Anything left empty is simply not shown.
import { MAPS } from "/js/maps-data.js";

const WA = "";          // WhatsApp number, digits only with country code, e.g. "39333..."
const INSTAGRAM = "";   // full profile address
const COMPANY = "";     // legal company name
const VAT = "";         // partita IVA

export const PAGES = {
  home: ["index.html", "it.html"],
  experiences: ["experiences.html", "esperienze.html"],
  experience: ["experience.html", "esperienza.html"],
  fleet: ["fleet.html", "flotta.html"],
  about: ["about.html", "chi-siamo.html"],
  journal: ["journal.html", "diario.html"],
  amalfi: ["amalfi-coast.html", "costiera-amalfitana.html"],
  faq: ["faq.html", "domande.html"],
  partners: ["partners.html", "partner.html"],
  ischia: ["ischia.html", "isola-d-ischia.html"],
  cup: ["americas-cup.html", "coppa-america.html"]
};
const T = {
  en: { exp: "Experiences", fleet: "The boat", dest: "Destinations", cup: "America’s Cup", about: "About", faq: "Questions",
        partners: "Concierge & partners", reserve: "Book a day", plan: "Plan your day at sea", write: "Write on WhatsApp",
        wa: "WhatsApp", other: "Italiano", menu: "Menu", close: "Close", vat: "VAT", skip: "Skip to content" },
  it: { exp: "Esperienze", fleet: "La barca", dest: "Destinazioni", cup: "America’s Cup", about: "Chi siamo", faq: "Domande",
        partners: "Concierge e partner", reserve: "Prenota", plan: "Organizza la tua giornata in mare", write: "Scrivici su WhatsApp",
        wa: "WhatsApp", other: "English", menu: "Menu", close: "Chiudi", vat: "P.IVA", skip: "Vai al contenuto" }
};

const b = document.body, lang = b.dataset.lang === "it" ? "it" : "en", i = lang === "it" ? 1 : 0, t = T[lang];
const page = b.dataset.page || "home";
// While the new design is previewed under /anteprima/, the home links stay inside the preview.
const pre = location.pathname.startsWith("/anteprima/") ? "/anteprima" : "";
const p = (k) => (k === "home" ? pre : "") + "/" + PAGES[k][i];
export const waHref = WA ? "https://wa.me/" + WA : "";
const other = (page === "home" ? pre : "") + "/" + (PAGES[page] || PAGES.home)[1 - i] + (page === "experience" ? location.search : "");
const cur = (k) => (k === page || (page === "experience" && k === "experiences") || ((page === "amalfi" || page === "ischia") && k === "journal")) ? ' aria-current="page"' : "";

const head = document.getElementById("head");
if (head) {
  head.classList.add("site-head");
  if (b.dataset.head === "solid") head.classList.add("solid");
  head.innerHTML =
    '<div class="bar"><a class="brand" href="' + p("home") + '" aria-label="Almar Ischia"><b>ALMAR</b><small>ISCHIA · FORIO</small></a>' +
    '<nav id="site-nav" aria-label="Main">' +
    '<a href="' + p("experiences") + '"' + cur("experiences") + ">" + t.exp + "</a>" +
    '<a href="' + p("fleet") + '"' + cur("fleet") + ">" + t.fleet + "</a>" +
    '<a href="' + p("journal") + '"' + cur("journal") + ">" + t.dest + "</a>" +
    '<a href="' + p("cup") + '"' + cur("cup") + ">" + t.cup + "</a>" +
    '<a href="' + p("about") + '"' + cur("about") + ">" + t.about + "</a>" +
    '<a class="lang" href="' + other + '" hreflang="' + (i ? "en" : "it") + '" lang="' + (i ? "en" : "it") + '">' + t.other + "</a>" +
    '<button class="menu-toggle close" type="button" aria-label="' + t.close + '"><span aria-hidden="true"></span></button>' +
    "</nav>" +
    '<button class="menu-toggle open" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="' + t.menu + '"><span aria-hidden="true"></span></button></div>';
  const nav = head.querySelector("nav"), openBtn = head.querySelector(".open"), closeBtn = head.querySelector(".close");
  const set = (on) => { nav.classList.toggle("open", on); openBtn.setAttribute("aria-expanded", on ? "true" : "false"); };
  openBtn.addEventListener("click", () => set(true));
  closeBtn.addEventListener("click", () => { set(false); openBtn.focus(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.classList.contains("open")) { set(false); openBtn.focus(); } });
}

// The Gulf, as depth lines only: the quiet signature of the footer.
export function contours(svg, vb, ground, line, landFill, edge) {
  svg.setAttribute("viewBox", vb.join(" "));
  let s = '<rect x="' + vb[0] + '" y="' + vb[1] + '" width="' + vb[2] + '" height="' + vb[3] + '" fill="' + ground + '"/>';
  for (const w of [300, 230, 170, 120, 80, 48, 24]) {
    s += '<path d="' + MAPS.land + '" fill="none" stroke="' + line + '" stroke-width="' + w + '" stroke-linejoin="round"/>' +
         '<path d="' + MAPS.land + '" fill="none" stroke="' + ground + '" stroke-width="' + (w - 2) + '" stroke-linejoin="round"/>';
  }
  s += '<path d="' + MAPS.land + '" fill="' + landFill + '" stroke="' + edge + '" stroke-width="1.4" stroke-linejoin="round"/>';
  return s;
}

const foot = document.getElementById("foot");
if (foot) {
  foot.classList.add("site-foot");
  const cta = waHref ? '<a class="btn light" href="' + waHref + '">' + t.write + "</a>" : '<a class="btn light" href="' + p("experiences") + '">' + t.reserve + "</a>";
  const links = [
    '<a href="' + p("experiences") + '">' + t.exp + "</a>",
    '<a href="' + p("faq") + '">' + t.faq + "</a>",
    '<a href="' + p("fleet") + '">' + t.fleet + "</a>",
    '<a href="' + p("partners") + '">' + t.partners + "</a>",
    '<a href="' + p("journal") + '">' + t.dest + "</a>",
    INSTAGRAM ? '<a href="' + INSTAGRAM + '" rel="noopener">Instagram</a>' : "",
    '<a href="' + p("cup") + '">' + t.cup + "</a>",
    waHref ? '<a href="' + waHref + '">' + t.wa + "</a>" : "",
    '<a href="' + p("about") + '">' + t.about + "</a>"
  ].filter(Boolean).join("");
  const legal = ["Marina di Forio, Ischia", COMPANY, VAT ? t.vat + " " + VAT : ""].filter(Boolean).join(" · ");
  foot.innerHTML =
    '<svg aria-hidden="true" preserveAspectRatio="xMidYMid slice"></svg>' +
    '<div class="wrap"><div class="top"><div><h2 class="h2">' + t.plan + "</h2>" + cta + "</div>" +
    '<nav aria-label="Footer">' + links + "</nav></div>" +
    '<div class="bottom"><b>ALMAR</b><span>' + legal + "</span></div></div>";
  foot.querySelector("svg").innerHTML = contours(foot.querySelector("svg"), [500, 250, 1500, 800], "#0f1f3d", "#24395f", "#132648", "#2f4a78");
}

const skip = document.createElement("a");
skip.className = "skip"; skip.href = "#main"; skip.textContent = t.skip;
document.body.prepend(skip);

for (const a of document.querySelectorAll("[data-wa]")) { if (waHref) a.href = waHref; else a.hidden = true; }
if (waHref) {
  const wa = document.createElement("a");
  wa.className = "wa-float"; wa.href = waHref; wa.textContent = t.wa;
  document.body.appendChild(wa);
}
