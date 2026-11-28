// Shared header and footer for every page. Each page sets <body data-lang data-page>.
// WhatsApp number: put it in WA once known (digits only, with country code), e.g. "39333...".
var WA = "";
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
  en: { exp: "Experiences", fleet: "Fleet", about: "About", journal: "Journal", cup: "America’s Cup", faq: "FAQ", partners: "Concierge & partners",
        reserve: "Reserve", plan: "Plan your day at sea", write: "Write on WhatsApp", wa: "WhatsApp", other: "IT", otherLabel: "Italiano",
        legal: "Marina di Forio, Ischia · [Company name] · VAT [—] · Terms of hire · Privacy · Cookies" },
  it: { exp: "Esperienze", fleet: "Flotta", about: "Chi siamo", journal: "Diario", cup: "America’s Cup", faq: "Domande", partners: "Concierge e partner",
        reserve: "Prenota", plan: "Organizza la tua giornata in mare", write: "Scrivici su WhatsApp", wa: "WhatsApp", other: "EN", otherLabel: "English",
        legal: "Marina di Forio, Ischia · [Ragione sociale] · P.IVA [—] · Condizioni di noleggio · Privacy · Cookie" }
};
(function () {
  var b = document.body, lang = b.dataset.lang === "it" ? "it" : "en", i = lang === "it" ? 1 : 0, t = T[lang];
  var page = b.dataset.page || "home";
  var p = function (k) { return "/" + PAGES[k][i]; };
  var waHref = WA ? "https://wa.me/" + WA : "#whatsapp";
  var other = "/" + (PAGES[page] || PAGES.home)[1 - i] + (page === "experience" ? location.search : "");
  var cur = function (k) { return k === page || (page === "experience" && k === "experiences") || ((page === "amalfi" || page === "ischia") && k === "journal") ? ' aria-current="page"' : ""; };
  var head = document.getElementById("head");
  if (head) {
    head.className = "site-head caps" + (b.dataset.head === "dark" ? " head-dark" : "");
    head.innerHTML =
      '<nav aria-label="Main">' +
      '<a href="' + p("experiences") + '"' + cur("experiences") + ">" + t.exp + "</a>" +
      '<a href="' + p("fleet") + '"' + cur("fleet") + ">" + t.fleet + "</a>" +
      '<a href="' + p("about") + '"' + cur("about") + ">" + t.about + "</a>" +
      '<a href="' + p("journal") + '"' + cur("journal") + ">" + t.journal + "</a>" +
      '<a href="' + p("cup") + '"' + cur("cup") + ">" + t.cup + "</a>" +
      "</nav>" +
      '<a class="brand" href="' + p("home") + '" aria-label="Almar Ischia"><b>ALMAR</b><small>ISCHIA</small></a>' +
      '<div class="tools"><a href="' + other + '" lang="' + (lang === "it" ? "en" : "it") + '" aria-label="' + t.otherLabel + '">' + t.other + "</a>" +
      '<a class="btn" href="' + p("experiences") + '">' + t.reserve + "</a></div>";
  }
  var foot = document.getElementById("foot");
  if (foot) {
    foot.className = "site-foot";
    foot.innerHTML =
      '<div class="inner"><div class="top">' +
      '<div class="cta"><p>' + t.plan + '</p><a class="btn btn-light" style="align-self:flex-start" href="' + waHref + '">' + t.write + "</a></div>" +
      '<nav aria-label="Footer" class="caps">' +
      '<a href="' + p("experiences") + '">' + t.exp + '</a><a href="' + p("faq") + '">' + t.faq + "</a>" +
      '<a href="' + p("fleet") + '">' + t.fleet + '</a><a href="' + p("partners") + '">' + t.partners + "</a>" +
      '<a href="' + p("about") + '">' + t.about + '</a><a href="#instagram">Instagram</a>' +
      '<a href="' + p("journal") + '">' + t.journal + '</a><a href="' + waHref + '">' + t.wa + "</a>" +
      '<a href="' + p("cup") + '">' + t.cup + "</a>" +
      "</nav></div>" +
      '<div class="bottom"><b>ALMAR</b><span>' + t.legal + "</span></div></div>";
  }
  Array.prototype.forEach.call(document.querySelectorAll("[data-wa]"), function (a) { a.href = waHref; });
  var wa = document.createElement("a");
  wa.className = "wa"; wa.href = waHref; wa.textContent = t.wa;
  document.body.appendChild(wa);
})();