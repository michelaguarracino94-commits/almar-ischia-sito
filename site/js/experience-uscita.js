// Preview copy of experience.js (acqua and navy only): the calendar shows only the outing's own departure
// (the start times in its tag) and only season months, April to November. experience.js stays as it is online.
import { fetchServiceBySlug } from "/js/wix/services.js";
import { createBookingFlowStore } from "/js/wix/booking-flow-store.js";
import { text, price, duration, esc, numeralFor } from "/js/it.js";
import { lunchOptions } from "/js/lunch.js?v=2";
import { routeMap, routeInfo } from "/js/map.js";

const lang = document.body.dataset.lang === "it" ? "it" : "en";
const locale = lang === "it" ? "it-IT" : "en-GB";
const L = lang === "it" ? {
  loading: "Carico l’uscita…", missing: "Questa uscita non è in carta.", back: "Torna alle esperienze", error: "La pagina non si è caricata. Ricarica, o scrivici su WhatsApp.",
  time: "Durata", price: "Prezzo", board: "Imbarco", boardV: "Marina di Forio o molo del tuo hotel",
  pick: "Scegli il giorno", hour: "Partenza", none: "Nessuna partenza libera in questa settimana.", next: "Prima data libera", prev: "Settimana precedente", nextW: "Settimana successiva",
  details: "I tuoi dati", book: "Prenota", request: "Invia la richiesta", sending: "Invio…",
  doneReq: "Richiesta inviata", doneReqP: "La richiesta è arrivata. Ti rispondiamo per confermare la data.",
  done: "Prenotazione fatta", doneP: "La prenotazione è registrata.", note: "Acconto del 30% alla conferma della prenotazione, saldo 24 ore prima della partenza.", weather: "Se il meteo non permette l’uscita, ti avvisiamo entro le 24 ore prima della partenza, prima del saldo, e ripianifichiamo l’uscita, salvo disponibilità, oppure ti rimborsiamo.", cross: "Percorrenza", trTitle: "Transfer privato", trH24: "Disponibile 24 ore su 24, nei due sensi, con i bagagli a bordo.", trQuote: "Preventivo su richiesta: scrivici data, orario e quanti siete.",
  ask: "Chiedi su WhatsApp", lunch: "Il pranzo, scegli tu", lunchPick: "Come pranzate?", msg: "Messaggio (facoltativo)", lunchNeed: "Scegli come pranzare per inviare la richiesta."
} : {
  loading: "Loading the trip…", missing: "This trip isn’t on the menu.", back: "Back to experiences", error: "The page didn’t load. Refresh, or write to us on WhatsApp.",
  time: "Duration", price: "Price", board: "Boarding", boardV: "Marina di Forio or your hotel’s jetty",
  pick: "Choose the day", hour: "Departure", none: "No free departures this week.", next: "First free date", prev: "Previous week", nextW: "Next week",
  details: "Your details", book: "Book", request: "Send the request", sending: "Sending…",
  doneReq: "Request sent", doneReqP: "Your request has reached us. We’ll reply to confirm the date.",
  done: "Booked", doneP: "Your booking is registered.", note: "30% deposit when the booking is confirmed, the balance 24 hours before departure.", weather: "If the weather doesn’t allow the trip, we let you know within 24 hours of departure, before you pay the balance, and either move the trip to another date, subject to availability, or refund you.", cross: "Crossing time", trTitle: "Private transfer", trH24: "Available 24 hours a day, either direction, luggage on board.", trQuote: "Quote on request: send us the date, the time and how many of you.",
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

async function main() {
  if (!slug) { root.innerHTML = '<p class="state">' + esc(L.missing) + ' <a href="' + LIST + '">' + esc(L.back) + "</a></p>"; return; }
  let service;
  try { service = await fetchServiceBySlug(slug); }
  catch (e) { root.innerHTML = '<p class="state">' + esc(L.error) + "</p>"; return; }
  if (!service) { root.innerHTML = '<p class="state">' + esc(L.missing) + ' <a href="' + LIST + '">' + esc(L.back) + "</a></p>"; return; }

  const t = text(service, lang);
  setMeta(t.name, t.desc);
  const numeral = numeralFor(service.slug);
  const lunch = lunchOptions(service.slug, lang);
  if (service.imageUrl) { const band = document.getElementById("band"); if (band) { band.src = service.imageUrl.replace(/\/v1\/fill\/w_\d+,h_\d+,/, "/v1/fill/w_2200,h_940,"); band.alt = t.name; } }
  const crumb = document.getElementById("crumbname"); if (crumb) crumb.textContent = t.name;

  root.innerHTML =
    '<div class="xp-text">' +
    '<p class="label">' + esc(numeral ? numeral + " · " : "") + esc(t.tag) + "</p>" +
    "<h1>" + esc(t.name) + "</h1>" +
    '<dl class="facts">' +
    (duration(service, lang) ? "<div><dt>" + (slug.indexOf("transfer-") === 0 ? L.cross : L.time) + "</dt><dd>" + esc(duration(service, lang)) + "</dd></div>" : "") +
    (price(service, lang) && !(slug.indexOf("transfer-") === 0) ? "<div><dt>" + L.price + "</dt><dd>" + esc(price(service, lang)) + "</dd></div>" : "") +
    (slug !== "your-own-day" ? "<div><dt>" + L.board + "</dt><dd>" + esc(L.boardV) + "</dd></div>" : "") +
    "</dl>" +
    (lunch ? '<div><p class="label" style="margin-bottom:14px">' + esc(L.lunch) + '</p><div class="lunch">' + lunch.map((x) => '<div class="opt"><p class="label">' + esc(x.title) + "</p><p>" + esc(x.text) + '</p><p class="note">' + esc(x.price) + "</p></div>").join("") + "</div></div>" : "") +
    '<div class="desc">' + t.desc + "</div>" +
    "</div>" +
    '<aside class="book" id="book" aria-live="polite"><p class="state">' + esc(L.loading) + "</p></aside>";

  if (slug.indexOf("transfer-") === 0) {
    document.getElementById("book").innerHTML = '<p class="label">' + esc(L.trTitle) + '</p><p class="light">' + esc(L.trH24) + '</p><p class="light">' + esc(L.trQuote) + '</p><a class="btn btn-solid" style="align-self:flex-start" href="' + WA_HREF + '">' + esc(L.ask) + "</a>";
    return;
  }
  const box = document.getElementById("book");
  const store = createBookingFlowStore(service);
  let day = null, lastSig = "", choice = "", note = "", jumped = false;
  const dep = [...(t.tag || "").matchAll(/(\d{2}:\d{2})\s*[–-]/g)].map((m) => m[1]);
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
