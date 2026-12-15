// Shared header and footer for every page. Each page sets <body data-lang data-page>.
// Contact and legal details: fill these in once known. Anything left empty is simply not shown.
var WA = "";          // WhatsApp number, digits only with country code, e.g. "39333..."
var INSTAGRAM = "";
var IG_POSTS = [];   // addresses of the posts to show on the home page, e.g. "https://www.instagram.com/p/XXXXXXXXXXX/"   // full profile address, e.g. "https://www.instagram.com/..."
var COMPANY = "";     // legal company name
var VAT = "";         // partita IVA
var PAGES = {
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
var T = {
  en: { exp: "Experiences", fleet: "The boat", about: "About", journal: "Journal", cup: "America’s Cup", faq: "FAQ", partners: "Concierge & partners",
        reserve: "Book a day", plan: "Plan your day at sea", write: "Write on WhatsApp", wa: "WhatsApp", other: "IT", otherLabel: "Italiano",
        menu: "Menu", vat: "VAT" },
  it: { exp: "Esperienze", fleet: "La barca", about: "Chi siamo", journal: "Diario", cup: "America’s Cup", faq: "Domande", partners: "Concierge e partner",
        reserve: "Prenota", plan: "Organizza la tua giornata in mare", write: "Scrivici su WhatsApp", wa: "WhatsApp", other: "EN", otherLabel: "English",
        menu: "Menu", vat: "P.IVA" }
};
(function () {
  var b = document.body, lang = b.dataset.lang === "it" ? "it" : "en", i = lang === "it" ? 1 : 0, t = T[lang];
  var page = b.dataset.page || "home";
  var p = function (k) { return "/" + PAGES[k][i]; };
  var waHref = WA ? "https://wa.me/" + WA : "";
  var other = "/" + (PAGES[page] || PAGES.home)[1 - i] + (page === "experience" ? location.search : "");
  var cur = function (k) { return k === page || (page === "experience" && k === "experiences") || ((page === "amalfi" || page === "ischia") && k === "journal") ? ' aria-current="page"' : ""; };
  var head = document.getElementById("head");
  if (head) {
    head.className = "sh";
    var A = function (k, txt, cls) { return '<a' + (cls ? ' class="' + cls + '"' : "") + ' href="' + p(k) + '"' + cur(k) + ">" + txt + "</a>"; };
    head.innerHTML =
      '<nav id="site-nav" aria-label="Main">' + A("experiences", t.exp) + A("fleet", t.fleet) + A("journal", t.journal) + A("cup", t.cup, "m") + A("about", t.about, "m") +
      '<a class="nav-cta m" href="' + p("experiences") + '">' + t.reserve + "</a></nav>" +
      '<a class="brand" href="' + p("home") + '" aria-label="Almar Ischia"><b>ALMAR</b><small>ISCHIA</small></a>' +
      '<div class="tools">' + A("cup", t.cup, "d") + A("about", t.about, "d") +
      '<a href="' + other + '" lang="' + (lang === "it" ? "en" : "it") + '" hreflang="' + (lang === "it" ? "en" : "it") + '" aria-label="' + t.otherLabel + '">' + t.other + "</a>" +
      '<a class="btn" href="' + p("experiences") + '">' + t.reserve + "</a></div>" +
      '<button class="sh-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="' + t.menu + '"><span class="sh-bars" aria-hidden="true"></span></button>';
    var nav = document.getElementById("site-nav"), btn = head.querySelector(".sh-toggle");
    var setOpen = function (open) { nav.classList.toggle("open", open); btn.setAttribute("aria-expanded", open ? "true" : "false"); };
    btn.addEventListener("click", function () { setOpen(!nav.classList.contains("open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setOpen(false); btn.focus(); } });
    window.addEventListener("resize", function () { if (window.innerWidth > 980) setOpen(false); });
  }
  var foot = document.getElementById("foot");
  if (foot) {
    foot.className = "site-foot";
    var cta = waHref
      ? '<a class="btn btn-light" style="align-self:flex-start" href="' + waHref + '">' + t.write + "</a>"
      : '<a class="btn btn-light" style="align-self:flex-start" href="' + p("experiences") + '">' + t.reserve + "</a>";
    var links = [
      ['<a href="' + p("experiences") + '">' + t.exp + "</a>", '<a href="' + p("faq") + '">' + t.faq + "</a>"],
      ['<a href="' + p("fleet") + '">' + t.fleet + "</a>", '<a href="' + p("partners") + '">' + t.partners + "</a>"],
      ['<a href="' + p("about") + '">' + t.about + "</a>", INSTAGRAM ? '<a href="' + INSTAGRAM + '" rel="noopener">Instagram</a>' : ""],
      ['<a href="' + p("journal") + '">' + t.journal + "</a>", waHref ? '<a href="' + waHref + '">' + t.wa + "</a>" : ""],
      ['<a href="' + p("cup") + '">' + t.cup + "</a>", ""]
    ].map(function (r) { return r.join(""); }).join("");
    var legal = ["Marina di Forio, Ischia", COMPANY, VAT ? t.vat + " " + VAT : ""].filter(Boolean).join(" · ");
    foot.innerHTML =
      '<div class="inner"><div class="top">' +
      '<div class="cta"><p>' + t.plan + "</p>" + cta + "</div>" +
      '<nav aria-label="Footer" class="caps">' + links + "</nav></div>" +
      '<div class="bottom"><b>ALMAR</b><span>' + legal + "</span></div></div>";
  }
  Array.prototype.forEach.call(document.querySelectorAll("[data-wa]"), function (a) { if (waHref) a.href = waHref; else a.hidden = true; });
  if (waHref) {
    var wa = document.createElement("a");
    wa.className = "wa"; wa.href = waHref; wa.textContent = t.wa;
    document.body.appendChild(wa);
  }
})();

// Display face for the editorial headings, loaded without blocking the page.
(function () {
  var l = document.createElement("link");
  l.rel = "stylesheet";
  l.href = "https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@1,6..96,400;1,6..96,500&display=swap";
  document.head.appendChild(l);
  var t = document.querySelector('meta[name="theme-color"]');
  if (t) t.setAttribute("content", "#FFFFFF");
})();
