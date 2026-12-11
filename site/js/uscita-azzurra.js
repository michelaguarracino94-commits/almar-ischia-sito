// Azzurro preview only: the single outing page dressed like the sea menu.
// Once experience.js has drawn the page, this moves the title into a sand band with the outing's big drawing,
// and adds a row of photos. The drawings are Almar's own; the photos are Michela's choices in Wix Media.
const M = "https://static.wixstatic.com/media/600071_";
const it = document.documentElement.lang === "it";
const T = (en, itx) => (it ? itx : en);

const SIGN = {
  "ischia-round-the-island": "spirale", "ischia-and-procida": "onde", "capri": "conchiglia", "amalfi-and-positano": "limoni",
  "sorrento": "ventaglio", "ventotene": "cavalluccio", "ischia-half-day": "onda", "sant-angelo-and-ischia-ponte": "stella",
  "the-sunset": "sole", "dinner-in-procida": "perla"
};

const F = {
  sa: ["f19874adaf8d41bbb50abd360c13e9f4", "Sant’Angelo, Ischia", "Sant’Angelo, Ischia"],
  cs: ["8c7c243211d5445080e2a785ff50b089", "The Castello Aragonese, Ischia", "Il Castello Aragonese, Ischia"],
  hm: ["142e72b574d848d2a743199d1c6c39cc", "A house on the sea, Ischia", "Una casa sul mare, Ischia"],
  pr: ["47d3ce4971174ca1ad6ca4d3fed6c3af", "Marina Corricella from the sea, Procida", "La Corricella dal mare, Procida"],
  pd: ["f39747b0e36c4b2c9321e21a19ce9efc", "Marina Corricella from above, Procida", "La Corricella dall’alto, Procida"],
  pk: ["9a7e1ef578df4eadb418b7c269853fca", "The houses of the Corricella, Procida", "Le case della Corricella, Procida"],
  pv: ["f69b5101f1e74849875ecfaacf6678bf", "A lane in Procida", "Un vicolo di Procida"],
  pp: ["f681c624f8304818afc80af6a4d31949", "Marina Corricella, Procida", "La Corricella, Procida"],
  pc: ["daddb528b5a94c509d0503526f1b348d", "Marina Corricella at sunset, Procida", "La Corricella al tramonto, Procida"],
  ca: ["d63acceb66444a50bfe1fffad806ca21", "The Faraglioni from the bow, Capri", "I Faraglioni dalla prua, Capri"],
  fa: ["ee13865c7112482f9556972eb2dc4f62", "The Faraglione with the arch, Capri", "Il Faraglione con l’arco, Capri"],
  fh: ["b4e845fea035488caaa0653fd82da248", "The Faraglioni from above, Capri", "I Faraglioni dall’alto, Capri"],
  po: ["537e4c340eca4825b9718d64f55ac874", "Positano from the sea", "Positano dal mare"],
  am: ["3388bed303fa416aafa6b4060a1e5069", "Amalfi from the sea", "Amalfi dal mare"],
  as: ["d92c5eb306ad4883b9d58bb234516180", "The beach at Amalfi", "La spiaggia di Amalfi"],
  vt: ["d641550de0364b57ac289f0ba57c8fee", "Santo Stefano, off Ventotene", "Santo Stefano, davanti a Ventotene"],
  pl: ["0d5838a374234dc6a0ec09842c5f9e18", "The bathing platform of the Aprea 36", "La plancetta bagno dell’Aprea 36"],
  so: ["1051e4bfbfbf4c54b9a1319e8c9cdd49", "The sofa at the stern", "Il divano a poppa"],
  ck: ["b3e9ac7652ca4b8587feb1edbd7d95f3", "The cockpit under the canopy", "Il pozzetto sotto il tendalino"],
  su: ["1e09839c21c24aacb6ff6c811724af08", "The sun pad on the bow", "Il prendisole a prua"],
  ct: ["e8e0658eea3441dbb8245157f6858364", "Citara beach at sunset, Forio", "La spiaggia di Citara al tramonto, Forio"],
  cc: ["6503c4bc7e79487f8f351cbbf72bc566", "The Castello Aragonese from Cartaromana", "Il Castello Aragonese da Cartaromana"],
  ix: ["ce714eed02f944c786151b26fa0f57c5", "Ischia Ponte from the Castello", "Ischia Ponte vista dal Castello"],
  fu: ["636aa4dc6f274e4581b12911e3dd338f", "The Furore fjord", "Il fiordo di Furore"],
  bp: ["d778a72ac5a94f98a2a96857ecded0ac", "Boats in a small harbour, Ischia", "Barche nel porticciolo, Ischia"],
  lo: ["ad578374e2b842e292e7218db9fa09c0", "Straw umbrellas by the sea, Ischia", "Ombrelloni di paglia sul mare, Ischia"],
  cg: ["b9ece4de28b245da9c6e0d86fcc395eb", "The harbour and its yellow houses, Ischia", "Il porto e le case gialle, Ischia"],
  s1: ["769577dc331c401d8c1e7efdeaa25f11", "The beach and the little harbour, Sorrento", "La spiaggia e il porticciolo, Sorrento"],
  s2: ["41cbd116c99b4f1fb9c333bfbad25830", "A bathing pier over the sea, Sorrento", "Un pontile sul mare, Sorrento"],
  s3: ["3f367857deeb44d0b8e48eee66c1b3ef", "The cliffs of Sorrento at sunset", "Le falesie di Sorrento al tramonto"],
  s4: ["f22de2d0cb474ab98858fb522bc41a7f", "The bathing piers below the cliffs, Sorrento", "I pontili sotto le falesie, Sorrento"],
  lh: ["ef4527307caa4e85b1d502f9da5361e7", "The lighthouse, Ventotene", "Il faro, Ventotene"],
  ma: ["dcb00431503c4634ae7dbf2881be57d1", "The Maronti beach, Ischia", "La spiaggia dei Maronti, Ischia"],
  tg: ["18de9cce040d455cb776c57b50831c76", "Table and galley", "Il tavolo e la cucina"],
  bt: ["bd0fac23be01497fac62a3b4d9263abd", "Fratelli Aprea, Sorrento 36", "Fratelli Aprea, Sorrento 36"]
};

// Three photos per outing. Where there is no photo of the place yet (Ventotene), the boat fills in.
const PHOTOS = {
  "ischia-round-the-island": ["sa", "cc", "bp"],
  "ischia-and-procida": ["cg", "pr", "pk"],
  "capri": ["ca", "fa", "fh"],
  "amalfi-and-positano": ["po", "am", "fu"],
  "sorrento": ["s3", "s1", "s4"],
  "ventotene": ["vt", "lh", "bt"],
  "ischia-half-day": ["lo", "ck", "tg"],
  "sant-angelo-and-ischia-ponte": ["ma", "ix", "cs"],
  "the-sunset": ["ct", "su", "so"],
  "dinner-in-procida": ["pc", "pv", "pp"]
};

// Previous / next and three other outings, so the pages lead into each other.
const ORDER = [
  ["ischia-round-the-island", "Ischia, round the island", "Ischia, il giro dell’isola"],
  ["ischia-and-procida", "Ischia and Procida", "Ischia e Procida"],
  ["capri", "Capri", "Capri"],
  ["amalfi-and-positano", "Amalfi and Positano", "Amalfi e Positano"],
  ["sorrento", "Sorrento", "Sorrento"],
  ["ventotene", "Ventotene", "Ventotene"],
  ["ischia-half-day", "Ischia, half a day", "Ischia, mezza giornata"],
  ["sant-angelo-and-ischia-ponte", "Sant’Angelo and Ischia Ponte", "Sant’Angelo e Ischia Ponte"],
  ["the-sunset", "The sunset", "Il tramonto"],
  ["dinner-in-procida", "Dinner in Procida", "Cena a Procida"]
];
const DEST = {
  "ischia-round-the-island": "ischia", "ischia-half-day": "ischia", "sant-angelo-and-ischia-ponte": "ischia", "the-sunset": "ischia",
  "amalfi-and-positano": "amalfi"
};

function more() {
  const at = ORDER.findIndex(o => o[0] === slug);
  if (at < 0 || document.querySelector(".xa-more")) return;
  const page = it ? "esperienza.html" : "experience.html";
  const go = n => ORDER[(at + n + ORDER.length) % ORDER.length];
  const name = o => T(o[1], o[2]);
  const prev = go(-1);
  const next = go(1);
  const others = [go(2), go(3), go(4)];
  let dest = "";
  if (DEST[slug] === "ischia") dest = '<p class="xa-dest">' + T("This outing goes round ", "Questa uscita gira intorno a ") + '<a href="' + T("ischia.html", "isola-d-ischia.html") + '">' + T("Ischia, from the water", "Ischia, vista dal mare") + "</a></p>";
  if (DEST[slug] === "amalfi") dest = '<p class="xa-dest">' + T("The stops of this day: ", "Le tappe di questa giornata: ") + '<a href="' + T("amalfi-coast.html", "costiera-amalfitana.html") + '">' + T("the Amalfi Coast, from the water", "la Costiera Amalfitana, dal mare") + "</a></p>";
  const box = document.createElement("nav");
  box.className = "xa-more";
  box.setAttribute("aria-label", T("More outings", "Altre uscite"));
  box.innerHTML =
    '<div class="xa-pn"><a href="' + page + "?slug=" + prev[0] + '"><small>← ' + T("Previous outing", "Uscita precedente") + "</small><span>" + name(prev) + "</span></a>" +
    '<a href="' + page + "?slug=" + next[0] + '"><small>' + T("Next outing", "Uscita successiva") + " →</small><span>" + name(next) + "</span></a></div>" +
    dest +
    '<h2 class="xa-h">' + T("The other <i>outings</i>", "Le altre <i>uscite</i>") + "</h2>" +
    '<div class="xa-oth">' + others.map(o => '<a href="' + page + "?slug=" + o[0] + '"><i class="segno ' + (SIGN[o[0]] || "sole") + '" aria-hidden="true"></i><span>' + name(o) + "</span></a>").join("") + "</div>" +
    '<a class="link" href="' + T("experiences.html", "esperienze.html") + '">' + T("The whole sea menu", "Tutta la carta del mare") + "</a>";
  const pg = document.querySelector(".xpage");
  pg.parentNode.insertBefore(box, pg.nextSibling);
}

const slug = new URLSearchParams(location.search).get("slug") || "";
const xp = document.getElementById("xp");

function dress() {
  const h1 = xp && xp.querySelector(".xp-text h1");
  if (!h1 || document.querySelector(".xa-head")) return !!h1;
  const page = document.querySelector(".xpage");
  const kicker = xp.querySelector(".xp-text > .label");
  const crumb = page.querySelector(".crumb");
  const sign = SIGN[slug];

  const head = document.createElement("section");
  head.className = "xa-head";
  if (crumb) head.appendChild(crumb);
  if (kicker) head.appendChild(kicker);
  head.appendChild(h1);
  if (sign) head.insertAdjacentHTML("beforeend", '<i class="segno ' + sign + ' xa-big" aria-hidden="true"></i>');
  page.parentNode.insertBefore(head, page);

  const keys = PHOTOS[slug];
  if (keys) {
    const row = document.createElement("div");
    row.className = "xa-foto";
    row.innerHTML = keys.map((k, n) => '<img src="' + M + F[k][0] + '~mv2.jpg/v1/fit/w_1400,h_1400,q_85/foto.jpg" alt="' + T(F[k][1], F[k][2]) + '"' +
      (n ? ' loading="lazy"' : ' fetchpriority="high"') + ' decoding="async">').join("");
    page.parentNode.insertBefore(row, page);
    // same height for the three photos, each shown whole: its width follows its own proportions
    row.querySelectorAll("img").forEach(i => {
      const fit = () => { i.style.flexGrow = (i.naturalWidth / i.naturalHeight).toFixed(3); };
      if (i.complete && i.naturalWidth) fit(); else i.addEventListener("load", fit);
    });
  }
  document.body.classList.add("xa");
  more();
  return true;
}

if (xp && !dress()) {
  const watch = new MutationObserver(() => { if (dress()) watch.disconnect(); });
  watch.observe(xp, { childList: true });
}
