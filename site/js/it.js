// Shared content rules for the listings and the booking page, in both languages.
// Bookings holds one language (English). The Italian pages read name, tagline and description from
// IT below, keyed by the service slug; price, duration and availability always come from Bookings.
// If you change a service's text in the Wix dashboard, change its Italian twin here too.

// Fixed order of the menu. The roman numerals are worked out from this order on the page.
export const ORDER = [
  "ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene",
  "ischia-half-day", "sant-angelo-and-ischia-ponte", "the-sunset", "dinner-in-procida",
  "transfer-naples", "transfer-procida", "transfer-capri", "transfer-sorrento", "transfer-positano", "transfer-amalfi",
  "your-own-day"
];

// Groups, in order. Transfers share one numeral.
export const GROUPS = [
  { key: "full", en: "Full days", it: "Giornate intere", match: (s) => ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene"].includes(s) },
  { key: "half", en: "Half days and evenings", it: "Mezze giornate e sera", match: (s) => ["ischia-half-day", "sant-angelo-and-ischia-ponte", "the-sunset", "dinner-in-procida"].includes(s) },
  { key: "transfer", en: "Transfers", it: "Transfer", shared: true, match: (s) => s.indexOf("transfer-") === 0 },
  { key: "own", en: "Made to measure", it: "Su misura", match: (s) => s === "your-own-day" }
];

// Durations stored in Bookings only so a slot can be offered; the real length is still to confirm.
export const DURATION_TBC = ["ischia-and-procida", "sorrento", "ventotene", "sant-angelo-and-ischia-ponte", "dinner-in-procida",
  "transfer-naples", "transfer-procida", "transfer-capri", "transfer-sorrento", "transfer-positano", "transfer-amalfi", "your-own-day"];

const ROMAN = [[10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
export function roman(n) {
  let out = "";
  for (const [v, r] of ROMAN) while (n >= v) { out += r; n -= v; }
  return out;
}

export function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Sorts services by ORDER and attaches numeral and group. Unknown services go to the end, unnumbered.
export function arrange(services) {
  const known = services.filter((s) => ORDER.includes(s.slug)).sort((a, b) => ORDER.indexOf(a.slug) - ORDER.indexOf(b.slug));
  const extra = services.filter((s) => !ORDER.includes(s.slug));
  let n = 0;
  const groups = GROUPS.map((g) => ({ ...g, items: [] }));
  for (const s of known) {
    const g = groups.find((x) => x.match(s.slug));
    if (g.shared) { if (!g.items.length) n += 1; g.num = roman(n); }
    else { n += 1; s._num = roman(n); }
    g.items.push(s);
  }
  if (extra.length) groups.push({ key: "more", en: "More", it: "Altro", items: extra });
  return groups.filter((g) => g.items.length);
}

// The numeral a slug carries in the full menu (transfers share one).
export function numeralFor(slug) {
  const groups = arrange(ORDER.map((s) => ({ slug: s })));
  for (const g of groups) for (const s of g.items) if (s.slug === slug) return s._num || g.num || "";
  return "";
}

export function text(s, lang) {
  if (lang !== "it" || !IT[s.slug]) return { name: s.name, tag: s.tagLine, desc: s.description || "" };
  const t = IT[s.slug];
  return { name: t.name, tag: t.tag, desc: t.desc };
}

export function price(s, lang) {
  let p = s.price || "";
  if (lang === "it") {
    if (p === "[Price to be confirmed]") p = "[Prezzo da confermare]";
    else if (p === "On request") p = "Su richiesta";
    else if (p === "Quote on request") p = "Preventivo su richiesta";
    else if (/^From /.test(p)) p = "Da " + p.slice(5);
    p = p.replace(/€\s?(\d{1,3}(?:,\d{3})+|\d+)/g, (m, n) => "€ " + n.replace(/,/g, "."));
  }
  if (p && s.priceFrom) p = (lang === "it" ? "Da " : "From ") + p;
  return p;
}

export function duration(s, lang) {
  if (DURATION_TBC.includes(s.slug)) return lang === "it" ? "[da confermare]" : "[to confirm]";
  const m = s.durationMinutes;
  if (!m) return "";
  if (lang !== "it") return s.durationLabel;
  const h = Math.floor(m / 60), r = m % 60;
  return (h ? h + (h === 1 ? " ora" : " ore") : "") + (h && r ? " e " : "") + (r ? r + " min" : "");
}

const LUNCH_IT = "<p><strong>Il pranzo, scegli tu:</strong> a bordo, incluso, per goderti la giornata in mare fino in fondo, oppure una sosta pranzo in un ristorante lungo il percorso.</p>";
const INCL_FULL_IT = "<p><strong>Incluso:</strong> skipper ed equipaggio, carburante e ormeggi, teli mare per ogni ospite, acqua, bibite e ghiaccio, un aperitivo, attrezzatura da snorkeling, assicurazione e diritti portuali.</p>";
const BOARD_IT = "<p><strong>Imbarco:</strong> Marina di Forio o il molo privato del tuo hotel.</p>";
const transferIT = (place) => "<p>Transfer privato tra Forio, o il molo del tuo hotel, e " + place + ", nei due sensi, con i bagagli a bordo. [Percorrenza — da confermare]</p><p>Disponibile 24 ore su 24. Preventivo su richiesta.</p>";

export const IT = {
  "ischia-round-the-island": {
    name: "Ischia, il giro dell’isola", tag: "Giornata intera · 09:00–16:00 · quattro bagni",
    desc: "<p>Tutta l’isola, in senso antiorario, con le soste lunghe sul lato tranquillo. Sette ore bastano per quattro bagni, il pranzo e il rientro prima che cali la luce.</p><p><em>L’ordine cambia con il vento: il lato ovest non è sempre quello calmo. Prima il mare, poi il programma.</em></p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 1.500 · giugno e settembre € 2.000 · luglio e agosto € 2.300. Pranzo a bordo, se lo desideri: + € 200 a barca.</p>" + LUNCH_IT + INCL_FULL_IT + "<p><strong>Non incluso:</strong> tasse di sbarco e biglietti d’ingresso.</p>" + BOARD_IT
  },
  "ischia-and-procida": {
    name: "Ischia e Procida", tag: "Giornata intera · due isole",
    desc: "<p>Due isole in una giornata: la costa di Ischia, poi la breve traversata fino a Procida e i suoi porticcioli visti dal mare. [Percorso, orari e soste — da confermare]</p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 1.700 · giugno e settembre € 2.200 · luglio e agosto € 2.500. Pranzo a bordo, se lo desideri: + € 200 a barca.</p>" + LUNCH_IT + INCL_FULL_IT + "<p><strong>Non incluso:</strong> tasse di sbarco, ormeggio a Procida, biglietti d’ingresso.</p>" + BOARD_IT
  },
  "capri": {
    name: "Capri", tag: "Giornata intera · 08:30–17:30 · tre ore a terra",
    desc: "<p>Una traversata, non un giro turistico: mare aperto all’andata e al ritorno, i Faraglioni visti dal basso e tre ore sull’isola mentre ti aspettiamo alla boa.</p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 1.950 · giugno e settembre € 2.600 · luglio e agosto € 3.000. Pranzo a bordo, se lo desideri: + € 200 a barca.</p>" + LUNCH_IT + INCL_FULL_IT + "<p><strong>Non incluso:</strong> tassa di sbarco a Capri e ormeggi a terra, funicolare, biglietti d’ingresso.</p>" + BOARD_IT
  },
  "amalfi-and-positano": {
    name: "La Costiera: Amalfi e Positano", tag: "Giornata intera · 08:30–17:30 · la Costiera Amalfitana",
    desc: "<p>La più lunga: il Golfo alle prime luci, poi la costiera vista come va vista, dal mare. Positano alla boa, Amalfi a terra, il fiordo di Furore al ritorno.</p><p><em>Dove sbarcare lo scegli tu.</em></p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 2.300 · giugno e settembre € 3.050 · luglio e agosto € 3.500. Pranzo a bordo, se lo desideri: + € 200 a barca.</p>" + LUNCH_IT + INCL_FULL_IT + "<p><strong>Non incluso:</strong> sbarchi e ormeggi a terra, ingresso alla Grotta dello Smeraldo.</p>" + BOARD_IT
  },
  "sorrento": {
    name: "Sorrento", tag: "Giornata intera · la penisola sorrentina",
    desc: "<p>Attraverso il Golfo fino alla penisola sorrentina: il paese sulle falesie visto dal mare, poi il tempo a terra a Sorrento. [Percorso, orari e soste bagno — da confermare]</p>" + LUNCH_IT + INCL_FULL_IT + "<p><strong>Non incluso:</strong> sbarco e ormeggio a Sorrento, biglietti d’ingresso.</p>" + BOARD_IT
  },
  "ventotene": {
    name: "Ventotene", tag: "Giornata intera · le isole Pontine",
    desc: "<p>In mare aperto fino a Ventotene, nelle isole Pontine: un’isola piccola, un porto romano scavato nella roccia e una lunga navigata all’andata e al ritorno. [Percorso, orari e tempo a terra — da confermare]</p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 2.300 · giugno e settembre € 3.050 · luglio e agosto € 3.500. Pranzo a bordo, se lo desideri: + € 200 a barca.</p>" + LUNCH_IT + INCL_FULL_IT + "<p><strong>Non incluso:</strong> sbarco e ormeggio a Ventotene, biglietti d’ingresso.</p>" + BOARD_IT
  },
  "ischia-half-day": {
    name: "Ischia, mezza giornata", tag: "14:00–17:30 o 09:30–13:00 · due bagni",
    desc: "<p>Il lato ovest dell’isola, andata e ritorno, all’ora in cui le barche della giornata sono già rientrate. Abbastanza breve da stare intorno a un pranzo a terra, abbastanza lunga per due bagni veri.</p><p><em>Stesso percorso al mattino, dalle 9:30 alle 13:00.</em></p>" + INCL_FULL_IT + "<p><strong>Non incluso:</strong> tasse di sbarco, biglietti d’ingresso e tutto ciò che si mangia a terra.</p>" + BOARD_IT
  },
  "sant-angelo-and-ischia-ponte": {
    name: "Sant’Angelo e Ischia Ponte", tag: "Bassa stagione · aprile, maggio, ottobre, novembre",
    desc: "<p>Una mezza giornata per i mesi più tranquilli. Il giro dell’isola via mare, con due soste a terra e un’ora di tempo libero in ciascuna: Sant’Angelo, il borgo di pescatori sulla costa sud, e Ischia Ponte, ai piedi del Castello Aragonese.</p><p><strong>Disponibile ad aprile, maggio, ottobre e novembre.</strong> [Orari — da confermare]</p><p><strong>Incluso:</strong> skipper ed equipaggio, carburante e ormeggi, acqua, bibite e ghiaccio, assicurazione e diritti portuali.</p><p><strong>Non incluso:</strong> biglietti d’ingresso e tutto ciò che si mangia a terra.</p>" + BOARD_IT
  },
  "the-sunset": {
    name: "Il tramonto", tag: "3 ore · circa 18:00–21:00",
    desc: "<p>Forio guarda a ovest, ed è tutto il senso di questa uscita. Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore, poi il rientro con il buio e l’isola accesa alle spalle.</p><p><em>La partenza segue il tramonto: prima a settembre, più tardi a luglio.</em></p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 400 · giugno e settembre € 800 · luglio e agosto € 1.000.</p><p><strong>Incluso:</strong> skipper ed equipaggio, carburante e ormeggi, teli mare, acqua, bibite e ghiaccio, aperitivo alla boa, assicurazione e diritti portuali.</p><p><strong>Non incluso:</strong> cena a terra.</p>" + BOARD_IT
  },
  "dinner-in-procida": {
    name: "Cena a Procida", tag: "Partenza alle 18:30 · sera",
    desc: "<p>Fino a Procida, ed entrata alla Corricella all’imbrunire, il porticciolo più bello del Golfo. Restiamo alla boa mentre ceni, poi rientriamo con le luci alle spalle.</p><p><em>L’attesa a Procida è compresa nella tariffa.</em> [Orario di rientro — da confermare]</p><p><strong>Prezzo della barca, IVA inclusa:</strong> aprile, maggio, ottobre e novembre € 500 · giugno e settembre € 900 · luglio e agosto € 1.100.</p><p><strong>Incluso:</strong> skipper ed equipaggio, carburante e ormeggi, attesa a Procida, acqua, bibite e ghiaccio, aperitivo durante la traversata, coperte per il ritorno, assicurazione e diritti portuali.</p><p><strong>Non incluso:</strong> cena, ormeggio a Procida.</p>" + BOARD_IT
  },
  "transfer-naples": { name: "Transfer · Napoli", tag: "Molo Beverello o Mergellina, per voli e treni", desc: transferIT("Napoli") },
  "transfer-procida": { name: "Transfer · Procida", tag: "Transfer privato, nei due sensi", desc: transferIT("Procida") },
  "transfer-capri": { name: "Transfer · Capri", tag: "Transfer privato, nei due sensi", desc: transferIT("Capri") },
  "transfer-sorrento": { name: "Transfer · Sorrento", tag: "Transfer privato, nei due sensi", desc: transferIT("Sorrento") },
  "transfer-positano": { name: "Transfer · Positano", tag: "Transfer privato, nei due sensi", desc: transferIT("Positano") },
  "transfer-amalfi": { name: "Transfer · Amalfi", tag: "Transfer privato, nei due sensi", desc: transferIT("Amalfi") },
  "your-own-day": {
    name: "La tua giornata", tag: "Su misura · feste, sorprese, shooting",
    desc: "<p>Una giornata costruita intorno a te: un percorso diverso, una giornata più lunga, un tavolo nel ristorante che scegli tu, oppure qualcosa da festeggiare.</p><p><strong>Su richiesta:</strong> una festa o una sorpresa a bordo, per un compleanno o un anniversario; una torta preparata per l’occasione; uno shooting a bordo con un fotografo professionista; un pranzo speciale, anche sushi.</p><p>Raccontaci cosa hai in mente e costruiamo la giornata insieme. Mandaci la data o qualche data possibile, quanti siete e il tuo hotel, e cosa vorresti vedere, mangiare o festeggiare.</p>"
  }
};