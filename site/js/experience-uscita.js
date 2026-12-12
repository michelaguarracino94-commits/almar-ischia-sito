// Preview copy of experience.js (acqua and navy only). Since 12 December 2026 the aside holds the request form
// (js/richiesta.js) instead of the calendar, and no prices are shown. Before that: the calendar showed only the outing's own departure
// (the start times in its tag) and only season months, April to November. experience.js stays as it is online.
import { fetchServiceBySlug } from "/js/wix/services.js";
import { createBookingFlowStore } from "/js/wix/booking-flow-store.js";
import { text, price, duration, esc, numeralFor } from "/js/it.js";
import { lunchOptions } from "/js/lunch.js?v=2";
import { mountRequest } from "/js/richiesta.js?v=3";
import { routeMap, routeInfo } from "/js/map.js";

const lang = document.body.dataset.lang === "it" ? "it" : "en";
const locale = lang === "it" ? "it-IT" : "en-GB";
const L = lang === "it" ? {
  loading: "Carico l’uscita…", missing: "Questa uscita non è in carta.", back: "Torna alle esperienze", error: "La pagina non si è caricata. Ricarica, o scrivici su WhatsApp.",
  notes: "Note di bordo", incl: "A bordo è incluso", excl: "Non incluso", route: "Il percorso", time: "Durata", price: "Prezzo", board: "Imbarco", boardV: "Marina di Forio o il molo del tuo hotel, a Ischia e in tutto il Golfo", boat: "Barca intera", vat: "IVA inclusa", guests: "Ospiti", guestsV: "Fino a 10, un solo gruppo alla volta",
  pick: "Scegli il giorno", hour: "Partenza", none: "Nessuna partenza libera in questa settimana.", next: "Prima data libera", prev: "Settimana precedente", nextW: "Settimana successiva",
  details: "I tuoi dati", book: "Prenota", request: "Invia la richiesta", sending: "Invio…",
  doneReq: "Richiesta inviata", doneReqP: "La richiesta è arrivata. Ti rispondiamo per confermare la data.",
  done: "Prenotazione fatta", doneP: "La prenotazione è registrata.", note: "Acconto del 30% alla conferma della prenotazione, saldo 24 ore prima della partenza.", weather: "Se il mare non lo permette, te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo.", cross: "Percorrenza", trTitle: "Transfer privato", trH24: "Disponibile 24 ore su 24, nei due sensi, con i bagagli a bordo.", trQuote: "Preventivo su richiesta: scrivici data, orario e quanti siete.",
  ask: "Chiedi su WhatsApp", lunch: "Il pranzo, scegli tu", lunchPick: "Come pranzate?", msg: "Messaggio (facoltativo)", lunchNeed: "Scegli come pranzare per inviare la richiesta."
} : {
  loading: "Loading the trip…", missing: "This trip isn’t on the menu.", back: "Back to experiences", error: "The page didn’t load. Refresh, or write to us on WhatsApp.",
  notes: "Notes on board", incl: "Included on board", excl: "Not included", route: "The route", time: "Duration", price: "Price", board: "Boarding", boardV: "Marina di Forio or your hotel’s jetty, on Ischia and across the Gulf", boat: "Whole boat", vat: "VAT included", guests: "Guests", guestsV: "Up to 10, one party at a time",
  pick: "Choose the day", hour: "Departure", none: "No free departures this week.", next: "First free date", prev: "Previous week", nextW: "Next week",
  details: "Your details", book: "Book", request: "Send the request", sending: "Sending…",
  doneReq: "Request sent", doneReqP: "Your request has reached us. We’ll reply to confirm the date.",
  done: "Booked", doneP: "Your booking is registered.", note: "30% deposit when the booking is confirmed, the balance 24 hours before departure.", weather: "If the sea doesn’t allow it, we tell you within 24 hours of departure, before the balance: we move the day to another date, subject to availability, or refund you.", cross: "Crossing time", trTitle: "Private transfer", trH24: "Available 24 hours a day, either direction, luggage on board.", trQuote: "Quote on request: send us the date, the time and how many of you.",
  ask: "Ask on WhatsApp", lunch: "Lunch, your choice", lunchPick: "How would you like lunch?", msg: "Message (optional)", lunchNeed: "Choose how to have lunch to send the request."
};
const FIELD_IT = { first_name: "Nome", last_name: "Cognome", email: "Email", phone: "Telefono" };
const MSG = "add_your_message";
const WA_HREF = (typeof WA !== "undefined" && WA) ? "https://wa.me/" + WA : "#whatsapp";
const LIST = lang === "it" ? "/esperienze.html" : "/experiences.html";
const root = document.getElementById("xp");
const slug = new URLSearchParams(location.search).get("slug") || "";

const dayLabel = (k) => new Date(k + "T12:00:00").toLocaleDateString(locale, { weekday: "short", day: "numeric", month: "short" });
const timeLabel = (s) => (s.startLocal || "").slice(11, 16) || s.label;
const fieldLabel = (f) => (lang === "it" && FIELD_IT[f.target]) || f.label;

function setMeta(name, desc) {
  document.title = name + " · Almar Ischia";
  const plain = desc.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim().slice(0, 155);
  for (const [sel, val] of [['meta[name="description"]', plain], ['meta[property="og:title"]', document.title], ['meta[property="og:description"]', plain]]) {
    const m = document.querySelector(sel); if (m) m.setAttribute("content", val);
  }
}

function legendHTML(slug) {
  const i = routeInfo(slug, lang);
  if (!i) return "";
  const d = lang === "it"
    ? "≈ " + i.nm + " miglia nautiche · " + i.km + " km di rotta indicativa"
    : "≈ " + i.nm + " nautical miles · " + i.km + " km of indicative route";
  let h = '<div class="route-legend"><p class="route-dist">' + esc(d) + "</p>";
  if (i.stops.length) h += '<ol class="route-stops">' + i.stops.map((n) => "<li>" + esc(n) + "</li>").join("") + "</ol>";
  if (i.passing.length) h += '<p class="route-pass">' + esc((lang === "it" ? "Si passa da: " : "Passing: ") + i.passing.join(" · ")) + "</p>";
  return h + "</div>";
}

function mapHTML(slug) {
  const svg = routeMap(slug, lang, window.innerWidth < 700 ? 1.8 : 1);
  if (!svg) return "";
  const transfer = slug.indexOf("transfer-") === 0;
  const cap = lang === "it"
    ? (transfer ? "Transfer nei due sensi. Partenza da Marina di Forio o dal molo privato del tuo hotel." : "Percorso indicativo: l’ordine lo decide il mare. Partenza da Marina di Forio o dal molo privato del tuo hotel.")
    : (transfer ? "Either direction. From Marina di Forio or your hotel’s private jetty." : "An indicative route: the sea decides the order. From Marina di Forio or your hotel’s private jetty.");
  return '<figure class="route"><p class="label">' + (lang === "it" ? "Il percorso" : "The route") + "</p>" + svg + legendHTML(slug) + '<figcaption class="note">' + esc(cap) + "</figcaption></figure>";
}


// Preview only: Michela's text review of 12 December 2026, applied on top of the Bookings/it.js texts
// (the live site keeps its texts until she approves them for publication).
const REWORK = {
  "amalfi-and-positano": {
    it: { name: "Amalfi e Positano", first: "La più lunga: il Golfo alle prime luci, poi la Costiera vista come va vista, dal mare. I bagni lungo la costa e davanti ad Amalfi e Positano, il fiordo di Furore al ritorno.",
          swap: [["Dove sbarcare lo scegli tu.", "Se vuoi del tempo libero ad Amalfi o a Positano, lo sbarco non è compreso nel prezzo."]] },
    en: { name: "Amalfi and Positano", first: "The long one: across the gulf at first light, then the coast seen the way it was meant to be seen. Swims along the coast and off Amalfi and Positano, and the Furore fjord on the way back.",
          swap: [["Where to land is yours to choose.", "If you’d like time ashore in Amalfi or Positano, landing is not included in the price."]] }
  },
  "ischia-and-procida": {
    it: { first: "Due isole in una giornata: il giro completo di Ischia, poi la breve traversata fino a Procida e un bagno davanti alla Corricella." },
    en: { first: "Two islands in one day: the full round of Ischia, then the short crossing to Procida and a swim off the Corricella." }
  },
  "ischia-half-day": {
    it: { first: "Il giro completo dell’isola, come nella giornata intera, con meno soste: due bagni invece di quattro. Abbastanza breve da stare intorno a un pranzo a terra.", drop: ["Stesso percorso al mattino"] },
    en: { first: "The full round of the island, as on the full day, with fewer stops: two swims instead of four. Short enough to fit around lunch ashore.", drop: ["Same route in the morning"] }
  },
  "sant-angelo-and-ischia-ponte": {
    it: { swap: [["Disponibile ad aprile, maggio, ottobre e novembre. ", ""], ["Disponibile ad aprile, maggio, ottobre e novembre.", ""]] },
    en: { swap: [["Available in April, May, October and November. ", ""], ["Available in April, May, October and November.", ""]] }
  },
  "the-sunset": {
    it: { tag: "3 ore · partenza alle 18:30", drop: ["La partenza segue il tramonto"] },
    en: { tag: "3 hours · out at 18:30", drop: ["Departure follows the sunset"] }
  },
  "dinner-in-procida": {
    it: { swap: [["[Orario di rientro — da confermare]", "Rientro a fine cena, entro le 23:00; ore in più su richiesta."]] },
    en: { swap: [["[Return time — to confirm]", "Back when dinner is over, by 23:00; extra hours on request."]] }
  }
};
// «Il percorso»: stop by stop, only where the stops are already on the site (Ischia page, Costiera page)
const ISCHIA_IT = ["Forio, la chiesa del Soccorso", "Punta Imperatore e il faro", "Sorgeto, l’acqua termale in mare", "Sant’Angelo", "I Maronti", "Il Castello Aragonese e Ischia Ponte", "Cartaromana e gli scogli di Sant’Anna", "Lacco Ameno e il Fungo", "San Montano"];
const ISCHIA_EN = ["Forio, the Soccorso church", "Punta Imperatore and its lighthouse", "Sorgeto, hot springs in the sea", "Sant’Angelo", "The Maronti", "The Castello Aragonese and Ischia Ponte", "Cartaromana and the Sant’Anna rocks", "Lacco Ameno and the Fungo", "San Montano"];
const ROUTE = {
  "ischia-round-the-island": { it: ISCHIA_IT, en: ISCHIA_EN },
  "ischia-half-day": { it: ISCHIA_IT, en: ISCHIA_EN },
  "ischia-and-procida": { it: ISCHIA_IT.concat(["Procida, un bagno davanti alla Corricella"]), en: ISCHIA_EN.concat(["Procida, a swim off the Corricella"]) },
  "amalfi-and-positano": { it: ["La traversata del Golfo", "Positano, dal mare", "I bagni lungo la Costiera", "Amalfi", "Il fiordo di Furore, al ritorno"],
                           en: ["Across the gulf", "Positano, from the sea", "Swims along the coast", "Amalfi", "The Furore fjord, on the way back"] }
};

// Every outing: no seasonal price list (the "from" price is in the facts above), no second lunch paragraph
// where the lunch box already explains it, no boarding line (it is in the facts).
const DROP_ALL = ["Prezzo della barca", "Price for the boat", "Imbarco:", "Boarding:"];
const DROP_LUNCH = ["Il pranzo, scegli tu", "Lunch, your choice"];
// «A bordo è incluso»: the Incluso / Non incluso paragraphs come out of the description and become a panel
// with one drawing per item (Almar's own drawings), as on the reference site's «Note di bordo».
const INCL_ICON = [[/skipper/i, "barca"], [/carburante|fuel/i, "onde"], [/teli|towel|coperte|blanket/i, "telo"], [/acqua|water/i, "limone"],
  [/aperitiv/i, "uva"], [/snorkel/i, "conchiglia"], [/assicurazione|insurance/i, "salvagente"]];
const ALWAYS_ON = [[/teli|towel/i, "teli mare per ogni ospite", "beach towels for every guest"], [/aperitiv/i, "un aperitivo", "an aperitivo"],
  [/snorkel/i, "attrezzatura da snorkeling", "snorkelling gear"]];
function included(desc) {
  const grab = (re) => { const m = desc.match(re); if (m) desc = desc.replace(m[0], ""); return m ? m[1].replace(/<[^>]+>/g, "").trim().replace(/\.$/, "") : ""; };
  const inc = grab(/<p><strong>(?:Incluso|Included):<\/strong>\s*([\s\S]*?)<\/p>/);
  const exc = grab(/<p><strong>(?:Non incluso|Not included):<\/strong>\s*([\s\S]*?)<\/p>/);
  const items = [];
  for (const x of inc ? inc.split(/,\s*/) : []) {
    if (items.length && /^(acqua|water)$/i.test(items[items.length - 1])) items[items.length - 1] += ", " + x;
    else items.push(x);
  }
  if (!items.length) return { desc, html: "" };
  // Michela, 12 December: towels, snorkelling gear and the aperitivo come with every outing
  for (const [re, it, en] of ALWAYS_ON) if (!items.some((x) => re.test(x))) items.splice(items.length - 1, 0, lang === "it" ? it : en);
  const cap = (x) => x.charAt(0).toUpperCase() + x.slice(1);
  const html = '<div class="incl"><p class="label">' + esc(L.incl) + "</p><ul>" +
    items.map((x) => { const ic = (INCL_ICON.find((p) => p[0].test(x)) || [0, "perla"])[1];
      return '<li><i class="segno ' + ic + '" aria-hidden="true"></i><span>' + esc(cap(x.replace(/^(un|an)\s+/i, ""))) + "</span></li>"; }).join("") +
    "</ul>" + (exc ? '<p class="incl-no"><strong>' + esc(L.excl) + ":</strong> " + esc(exc) + "</p>" : "") + "</div>";
  return { desc, html };
}

function rework(t, slug, lang, hasLunchBox) {
  const r = (REWORK[slug] || {})[lang] || {};
  const out = Object.assign({}, t);
  if (r.name) out.name = r.name;
  if (r.tag) out.tag = r.tag;
  let paras = (t.desc || "").match(/<p>[\s\S]*?<\/p>/g) || [];
  const plain = (p) => p.replace(/<[^>]+>/g, "");
  const drop = DROP_ALL.concat(hasLunchBox ? DROP_LUNCH : [], r.drop || []);
  paras = paras.filter((p) => !drop.some((d) => plain(p).trim().indexOf(d) === 0));
  if (r.first && paras.length) paras[0] = "<p>" + r.first + "</p>";
  let desc = paras.join("");
  for (const [a, b] of r.swap || []) desc = desc.split(a).join(b);
  out.desc = desc.replace(/<p>\s*<\/p>/g, "");
  return out;
}

async function main() {
  if (!slug) { root.innerHTML = '<p class="state">' + esc(L.missing) + ' <a href="' + LIST + '">' + esc(L.back) + "</a></p>"; return; }
  let service;
  try { service = await fetchServiceBySlug(slug); }
  catch (e) { root.innerHTML = '<p class="state">' + esc(L.error) + "</p>"; return; }
  if (!service) { root.innerHTML = '<p class="state">' + esc(L.missing) + ' <a href="' + LIST + '">' + esc(L.back) + "</a></p>"; return; }

  const t = rework(text(service, lang), service.slug, lang, !!lunchOptions(service.slug, lang));
  setMeta(t.name, t.desc);
  const inc = included(t.desc); t.desc = inc.desc;
  const numeral = numeralFor(service.slug);
  const lunch = lunchOptions(service.slug, lang);
  if (service.imageUrl) { const band = document.getElementById("band"); if (band) { band.src = service.imageUrl.replace(/\/v1\/fill\/w_\d+,h_\d+,/, "/v1/fill/w_2200,h_940,"); band.alt = t.name; } }
  const crumb = document.getElementById("crumbname"); if (crumb) crumb.textContent = t.name;

  root.innerHTML =
    '<div class="xp-text">' +
    '<p class="label">' + esc(numeral ? numeral + " · " : "") + esc(t.tag) + "</p>" +
    "<h1>" + esc(t.name) + "</h1>" +
    '<p class="label facts-l">' + esc(L.notes) + "</p>" +
    '<dl class="facts">' +
    (duration(service, lang) ? "<div><dt>" + (slug.indexOf("transfer-") === 0 ? L.cross : L.time) + "</dt><dd>" + esc(duration(service, lang)) + "</dd></div>" : "") +
    (slug !== "your-own-day" ? "<div><dt>" + L.board + "</dt><dd>" + esc(L.boardV) + "</dd></div>" : "") +
    "<div><dt>" + L.guests + "</dt><dd>" + esc(L.guestsV) + "</dd></div>" +
    (price(service, lang) && slug.indexOf("transfer-") !== 0 && slug !== "your-own-day" ? '<div class="fact-price"><dt>' + L.boat + "</dt><dd>" + esc(price(service, lang)) + (/\d/.test(price(service, lang)) ? " · " + L.vat : "") + "</dd></div>" : "") +
    "</dl>" +
    inc.html +
    (lunch ? '<div><p class="label" style="margin-bottom:14px">' + esc(L.lunch) + '</p><div class="lunch">' + lunch.map((x) => '<div class="opt"><p class="label">' + esc(x.title) + "</p><p>" + esc(x.text) + "</p></div>").join("") + "</div></div>" : "") +
    '<div class="desc">' + t.desc + "</div>" +
    (ROUTE[service.slug] ? '<div class="route"><p class="label">' + esc(L.route) + '</p><ol>' + ROUTE[service.slug][lang].map((x) => "<li>" + esc(x) + "</li>").join("") + "</ol></div>" : "") +
    "</div>" +
    '<aside class="book" id="book" aria-live="polite"><p class="state">' + esc(L.loading) + "</p></aside>";

  if (slug.indexOf("transfer-") === 0) {
    document.getElementById("book").innerHTML = '<p class="label">' + esc(L.trTitle) + '</p><p class="light">' + esc(L.trH24) + '</p><p class="light">' + esc(L.trQuote) + '</p><a class="btn btn-solid" style="align-self:flex-start" href="' + WA_HREF + '">' + esc(L.ask) + "</a>";
    return;
  }
  // 12 December 2026: no calendar, no direct booking: the request form (experience, date, people, lunch formula)
  mountRequest(document.getElementById("book"), { slug: service.slug, lang, heading: true });
  return;
  const box = document.getElementById("book");
  const store = createBookingFlowStore(service);
  let day = null, lastSig = "", choice = "", note = "", jumped = false;
  const dep = [...(t.tag || "").matchAll(/(\d{2}:\d{2})\s*[–-]|(?:alle|at)\s+(\d{2}:\d{2})/g)].map((m) => m[1] || m[2]);
  const hasMsg = () => store.getState().formFields.some((f) => f.target === MSG);
  const writeMsg = () => {
    const line = lunch && choice ? lunch.find((x) => x.key === choice).line : "";
    if (hasMsg()) store.setValue(MSG, [line, note].filter(Boolean).join("\n"));
  };
  const lunchOk = () => !lunch || !!choice;

  box.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    const st = store.getState();
    if (b.dataset.act === "prev") { day = null; store.prevWeek(); }
    else if (b.dataset.act === "next") { day = null; store.nextWeek(); }
    else if (b.dataset.day) { day = b.dataset.day; store.setSelectedSlot(null); render(store.getState()); }
    else if (b.dataset.jump) { day = b.dataset.jump; store.jumpTo(b.dataset.jump); }
    else if (b.dataset.slot) {
      const all = (st.days || []).flatMap((d) => d.slots);
      store.setSelectedSlot(all.find((s) => s.key === b.dataset.slot) || null);
    }
    else if (b.dataset.act === "book") {
      store.book().then((r) => { if (r && r.kind === "redirect") location.href = r.url; }).catch(() => {});
    }
  });
  box.addEventListener("input", (e) => {
    const n = e.target.name;
    if (!n) return;
    if (n === "lunch") { choice = e.target.value; writeMsg(); lastSig = ""; render(store.getState()); return; }
    if (n === MSG) { note = e.target.value; writeMsg(); return; }
    store.setValue(n, e.target.value);
  });

  function render(st) {
    if (st.confirmed) {
      const req = st.ctaState === "requestToBook";
      box.innerHTML = '<div class="done"><h3>' + esc(req ? L.doneReq : L.done) + "</h3><p class=\"light\">" + esc(req ? L.doneReqP : L.doneP) +
        '</p><a class="link" href="' + LIST + '">' + esc(L.back) + "</a></div>";
      return;
    }
    // While the visitor types, only the button changes: keep the inputs as they are.
    const sig = JSON.stringify([day, st.days && st.days.map((d) => d.dayKey + d.slots.length), st.selectedSlot && st.selectedSlot.key,
      st.formFields.length, st.booking, st.error, st.nextAvailable && st.nextAvailable.length, choice]);
    if (sig === lastSig && box.querySelector('[data-act="book"]')) {
      box.querySelector('[data-act="book"]').disabled = !(st.canBook && !st.booking && lunchOk());
      return;
    }
    lastSig = sig;
    let h = '<p class="label">' + esc(L.pick) + "</p>";
    if (st.days === null) { box.innerHTML = h + '<p class="state">' + esc(L.loading) + "</p>"; return; }
    const inSeason = (k) => { const m = +k.slice(5, 7); return m >= 4 && m <= 11; };
    const ownSlots = (d) => (dep.length ? d.slots.filter((s) => dep.includes(timeLabel(s))) : d.slots);
    const days = st.days.filter((d) => inSeason(d.dayKey)).map((d) => Object.assign({}, d, { slots: ownSlots(d) })).filter((d) => d.slots.some((s) => s.bookable));
    if (!days.length && !jumped && st.days.length && !inSeason(st.days[st.days.length - 1].dayKey)) {
      jumped = true; const now = new Date(); const y = now.getMonth() >= 3 && now.getMonth() <= 10 ? now.getFullYear() : now.getFullYear() + (now.getMonth() > 10 ? 1 : 0);
      store.jumpTo(y + "-04-01"); box.innerHTML = h + '<p class="state">' + esc(L.loading) + "</p>"; return;
    }
    if (!day || !days.find((d) => d.dayKey === day)) day = days.length ? days[0].dayKey : null;
    h += '<div class="days"><button class="wk" data-act="prev" aria-label="' + esc(L.prev) + '">‹</button>' +
      days.map((d) => '<button data-day="' + esc(d.dayKey) + '" aria-pressed="' + (d.dayKey === day) + '">' + esc(dayLabel(d.dayKey)) + "</button>").join("") +
      '<button class="wk" data-act="next" aria-label="' + esc(L.nextW) + '">›</button></div>';
    if (!days.length) {
      h += '<p class="state">' + esc(L.none) + "</p>";
      if (st.nextAvailable && st.nextAvailable.length && inSeason(st.nextAvailable[0].dayKey)) h += '<button class="btn" data-jump="' + esc(st.nextAvailable[0].dayKey) + '">' + esc(L.next) + " · " + esc(dayLabel(st.nextAvailable[0].dayKey)) + "</button>";
    } else {
      const d = days.find((x) => x.dayKey === day);
      h += '<p class="label">' + esc(L.hour) + '</p><div class="slots">' + d.slots.map((s) =>
        '<button data-slot="' + esc(s.key) + '" aria-pressed="' + (!!st.selectedSlot && st.selectedSlot.key === s.key) + '"' + (s.bookable ? "" : " disabled") + ">" + esc(timeLabel(s)) + "</button>").join("") + "</div>";
    }
    if (st.selectedSlot) {
      if (lunch) h += '<fieldset class="choice"><legend class="label">' + esc(L.lunchPick) + "</legend>" + lunch.map((x) =>
        '<label><input type="radio" name="lunch" value="' + x.key + '"' + (choice === x.key ? " checked" : "") + "> " + esc(x.title) + "</label>").join("") + "</fieldset>";
      h += '<p class="label">' + esc(L.details) + "</p>" + st.formFields.map((f) => {
        if (f.target === MSG) return '<div class="field"><label for="f-msg">' + esc(L.msg) + '</label><textarea id="f-msg" name="' + MSG + '" rows="3">' + esc(note) + "</textarea></div>";
        const id = "f-" + f.target, type = f.type === "EMAIL" ? "email" : f.type === "PHONE" ? "tel" : f.type === "NUMBER" ? "number" : f.type === "URL" ? "url" : "text";
        const val = st.values[f.target] || "";
        const input = f.options && f.options.length
          ? '<select id="' + id + '" name="' + esc(f.target) + '"' + (f.required ? " required" : "") + '><option value=""></option>' + f.options.map((o) => '<option' + (o === val ? " selected" : "") + ">" + esc(o) + "</option>").join("") + "</select>"
          : '<input id="' + id + '" name="' + esc(f.target) + '" type="' + type + '" value="' + esc(val) + '"' + (f.required ? " required" : "") + ">";
        return '<div class="field"><label for="' + id + '">' + esc(fieldLabel(f)) + (f.required ? " *" : "") + "</label>" + input + "</div>";
      }).join("");
      h += '<button class="btn btn-solid" data-act="book"' + (st.canBook && !st.booking && lunchOk() ? "" : " disabled") + ">" +
        esc(st.booking ? L.sending : st.ctaState === "requestToBook" ? L.request : L.book) + "</button>";
      if (lunch && !choice) h += '<p class="note">' + esc(L.lunchNeed) + "</p>";
    }
    if (st.error) h += '<p class="err" role="alert">' + esc(st.error) + "</p>";
    h += '<p class="note">' + esc(L.note) + '</p><p class="note">' + esc(L.weather) + '</p><a class="link" style="align-self:flex-start" href="' + WA_HREF + '">' + esc(L.ask) + "</a>";
    box.innerHTML = h;
  }
  store.subscribe(render);
  render(store.getState());
  store.start();
}
main();
