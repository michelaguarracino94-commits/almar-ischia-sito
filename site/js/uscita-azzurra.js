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
  cg: ["b9ece4de28b245da9c6e0d86fcc395eb", "The harbour and its yellow houses, Ischia", "Il porto e le case gialle, Ischia"]
};

// Three photos per outing. Where there is no photo of the place yet (Sorrento, Ventotene), the boat fills in.
const PHOTOS = {
  "ischia-round-the-island": ["sa", "cc", "bp"],
  "ischia-and-procida": ["cc", "pr", "pk"],
  "capri": ["ca", "fa", "fh"],
  "amalfi-and-positano": ["po", "am", "fu"],
  "sorrento": ["pl", "so", "su"],
  "ventotene": ["vt", "pl", "so"],
  "ischia-half-day": ["lo", "cg", "pl"],
  "sant-angelo-and-ischia-ponte": ["sa", "ix", "cs"],
  "the-sunset": ["ct", "su", "so"],
  "dinner-in-procida": ["pc", "pv", "pp"]
};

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
  }
  document.body.classList.add("xa");
  return true;
}

if (xp && !dress()) {
  const watch = new MutationObserver(() => { if (dress()) watch.disconnect(); });
  watch.observe(xp, { childList: true });
}
