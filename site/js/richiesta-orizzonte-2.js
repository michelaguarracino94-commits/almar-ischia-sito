// Booking form (12 December 2026; worded as «Prenota» / «Book» since 14 December, Michela's choice): no calendar, no online payment. The guest picks an outing from the
// menu or a free request, a date, how many people and, for a full day, lunch on board or not.
// Requests go to the Wix Forms form "Richiesta Almar" and arrive in the Wix dashboard (Forms, and the contact list).
// 16 December 2026 (ideas from Airbabo's form, approved by Michela): boarding point, people with − and +, phone with the country
// prefix, the reply time under the button, «my dates are flexible», and Transfer in the menu (it sends the guest to WhatsApp).
// Boarding point and flexible dates travel inside the message, so the Wix form keeps the same fields.
// Copy for the Orizzonte preview only (19 December 2026, Michela approved the review of the request path): «Richiedi» wording,
// room for special requests in the message, lunch no longer compulsory, «Your stay at sea» in the menu (sent to Wix as a
// free request, its name at the top of the message, so the Wix form keeps the same fields). acqua and navy keep richiesta-anteprima.js.
// 30 December 2026 (Michela): for «Your stay at sea» the guest gives the first day, how many days, where they are staying and the outings they would like;
// all of it travels at the top of the message (Wix takes 1000 characters in all, so the free text is shorter here). No boarding point: it is agreed from where they stay.
// Orizzonte 2 only (30 December 2026, Michela): a copy of richiesta-orizzonte.js. Reply within 2 hours; Amalfi and Positano 9 hours, 08:30–17:30;
// surname, children, preferred reply channel and «booking for a guest» (concierge). The new answers travel in the message, so the Wix form is unchanged.
import { wixRequest } from "/js/wix/client.js";
import { WA, waHref } from "/js/contatti.js?v=1";   // the WhatsApp number lives only in contatti.js

const FORM_ID = "c954b9f0-3467-481c-96e9-396ffdb065a0";
const FULL = ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene"];
const OUTINGS = [
  ["ischia-round-the-island", "Ischia, il giro dell’isola", "Ischia, round the island"],
  ["ischia-and-procida", "Ischia e Procida", "Ischia and Procida"],
  ["capri", "Capri", "Capri"],
  ["amalfi-and-positano", "Amalfi e Positano", "Amalfi and Positano"],
  ["sorrento", "Sorrento", "Sorrento"],
  ["ventotene", "Ventotene", "Ventotene"],
  ["ischia-half-day", "Ischia, mezza giornata", "Ischia, half day"],
  ["sant-angelo-and-ischia-ponte", "Sant’Angelo e Ischia Ponte", "Sant’Angelo and Ischia Ponte"],
  ["the-sunset", "Il tramonto", "The sunset"],
  ["dinner-in-procida", "Cena a Procida", "Dinner in Procida"],
  ["americas-cup", "America’s Cup, Napoli 2027", "America’s Cup, Naples 2027"],
  ["your-stay-at-sea", "Il tuo soggiorno in mare", "Your stay at sea"],
  ["richiesta-libera", "Richiesta libera", "Something else"],
  ["transfer", "Transfer", "Transfer"]
];
// Short list of country prefixes; «altro» lets the guest type their own with the +
const PREFIX = [["+39", "Italia", "Italy"], ["+44", "Regno Unito", "United Kingdom"], ["+1", "Stati Uniti", "United States"], ["+49", "Germania", "Germany"],
  ["+33", "Francia", "France"], ["+41", "Svizzera", "Switzerland"], ["+34", "Spagna", "Spain"], ["+31", "Paesi Bassi", "Netherlands"], ["", "Altro", "Other"]];
const T = {
  it: {
    title: "Richiedi la tua giornata", exp: "La giornata", full: "Giornate intere", other: "Mezze giornate e sera",
    free: "Altro", date: "Data", people: "Persone", lunch: "Il pranzo", with: "Pranzo a bordo", without: "Pranzo a terra, su richiesta (tassa di sbarco a parte)", dep: "Partenza", depHint: "La giornata dura 7 ore. Salvo disponibilità, puoi chiedere altri orari o ore extra nel messaggio.", badPhone: "Controlla il numero: solo cifre, con il prefisso giusto",
    surname: "Cognome", kids: "Bambini a bordo (facoltativo)", kidsHint: "Quanti sono e che età hanno.", msgKids: "Bambini", via: "Dove preferisci la risposta", msgVia: "Risposta preferita", phoneReq: "Telefono, per risponderti su WhatsApp",
    guest: "Prenoto per un ospite", guestAt: "Il tuo hotel o la tua agenzia", msgGuest: "Prenota per un ospite", depHintLong: "La giornata dura 9 ore, con rientro alle 17:30. Salvo disponibilità, puoi chiedere altri orari o ore extra nel messaggio.",
    name: "Nome", email: "Email", phone: "Telefono (facoltativo)", msg: "Messaggio", msgHint: "Facoltativo. Un’occasione da festeggiare, un’allergia, un bambino a bordo, una giornata diversa: scrivici tutto qui.",
    msgStay: "Facoltativo. Chi viene con te, un’allergia, un’occasione da festeggiare, un desiderio per quei giorni.",
    from: "Data di inizio", days: "Quanti giorni", lessN: "Un giorno in meno", moreN: "Un giorno in più", msgDays: "Giorni", until: "fino al",
    stay: "Dove soggiorni", stayHint: "Il nome dell’hotel o della villa, oppure la zona. Se non lo sai ancora, scrivi «da decidere».", msgStayAt: "Soggiorno",
    wish: "Quali uscite ti piacerebbe fare", wishHint: "Scegline quante vuoi. Se preferisci un consiglio, lascia in bianco: il programma lo facciamo insieme.", msgWish: "Uscite",
    board: "Imbarco", boardForio: "Marina di Forio", boardHotel: "Il pontile del mio hotel", boardOther: "Un altro porto del Golfo", boardWhere: "Quale hotel o porto?",
    less: "Una persona in meno", more: "Una persona in più", prefix: "Prefisso", prefixOther: "Altro: scrivi il prefisso con il + nel numero",
    flex: "Le mie date sono flessibili", reply: "Ti rispondiamo entro 2 ore.",
    trH: "Il transfer si chiede su WhatsApp", trP: "Scrivici data, orario, da dove a dove e quanti siete: ti mandiamo il preventivo. Disponibile 24 ore su 24.",
    msgBoard: "Imbarco", msgFlex: "Date flessibili: sì",
    send: "Invia la richiesta", sending: "Invio…", or: "oppure", wa: "Chiedi su WhatsApp",
    waHi: "Ciao Almar, vorrei informazioni su:", waDate: "Data", waPeople: "Persone", waName: "Nome", req: "Campo da compilare", bad: "Controlla questo campo",
    done: "Richiesta ricevuta", doneP: "Grazie. Ti rispondiamo entro 2 ore con la disponibilità e una proposta su misura. Se hai fretta, scrivici su WhatsApp.",
    fail: "La richiesta non è partita. Riprova tra poco, o scrivici su WhatsApp.",
    note: "Nessun pagamento adesso. La giornata si conferma con un acconto del 30%, il saldo 24 ore prima.",
    meteo: "Se il mare non lo permette, te lo diciamo almeno 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo."
  },
  en: {
    title: "Request your day", exp: "Your day", full: "Full days", other: "Half days and evenings",
    free: "Other", date: "Date", people: "People", lunch: "Lunch", with: "Lunch on board", without: "Lunch ashore, on request (landing tax extra)", dep: "Departure", depHint: "The day lasts 7 hours. Subject to availability, you can ask for other times or extra hours in the message.", badPhone: "Please check the number: digits only, with the right prefix",
    surname: "Surname", kids: "Children on board (optional)", kidsHint: "How many, and how old they are.", msgKids: "Children", via: "Where you’d like our reply", msgVia: "Preferred reply", phoneReq: "Phone, so we can reply on WhatsApp",
    guest: "I’m booking for a guest", guestAt: "Your hotel or agency", msgGuest: "Booking for a guest", depHintLong: "The day lasts 9 hours, back at 17:30. Subject to availability, you can ask for other times or extra hours in the message.",
    name: "Name", email: "Email", phone: "Phone (optional)", msg: "Message", msgHint: "Optional. Something to celebrate, an allergy, a little one on board, a different day: tell us everything here.",
    msgStay: "Optional. Who’s coming with you, an allergy, something to celebrate, a wish for those days.",
    from: "Start date", days: "How many days", lessN: "One day less", moreN: "One day more", msgDays: "Days", until: "until",
    stay: "Where you’re staying", stayHint: "The name of your hotel or villa, or the area. If you don’t know yet, write “to be decided”.", msgStayAt: "Staying at",
    wish: "Which outings would you like", wishHint: "Choose as many as you like. If you’d rather have our advice, leave it blank: we’ll plan it together.", msgWish: "Outings",
    board: "Boarding", boardForio: "Marina di Forio", boardHotel: "My hotel’s jetty", boardOther: "Another harbour in the Gulf", boardWhere: "Which hotel or harbour?",
    less: "One person less", more: "One person more", prefix: "Prefix", prefixOther: "Other: type the prefix with the + in the number",
    flex: "My dates are flexible", reply: "We reply within 2 hours.",
    trH: "Transfers are arranged on WhatsApp", trP: "Send us the date, the time, from where to where and how many of you there are: we’ll send a quote. Available 24 hours a day.",
    msgBoard: "Boarding", msgFlex: "Flexible dates: yes",
    send: "Send your request", sending: "Sending…", or: "or", wa: "Ask on WhatsApp",
    waHi: "Hello Almar, I’d like to know more about:", waDate: "Date", waPeople: "People", waName: "Name", req: "Please fill this in", bad: "Please check this",
    done: "Request received", doneP: "Thank you. We’ll reply within 2 hours with availability and a tailored proposal. In a hurry? Message us on WhatsApp.",
    fail: "Your request didn’t go through. Try again shortly, or message us on WhatsApp.",
    note: "Nothing to pay now. A 30% deposit confirms the day, the balance is due 24 hours before.",
    meteo: "If the sea doesn’t allow it, we tell you at least 24 hours before departure, before the balance is due: we move the day to another date, subject to availability, or refund you."
  }
};
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
let n = 0;
// The few rules the new parts need, added once (the rest of the form is styled in rifinitura.css)
const CSS = ".rq form>[hidden]{display:none!important}.rq .rq-step{display:flex;align-items:stretch}.rq-step input{text-align:center;flex:1;min-width:0;-moz-appearance:textfield}" +
  ".rq-step input::-webkit-inner-spin-button,.rq-step input::-webkit-outer-spin-button{-webkit-appearance:none;margin:0}" +
  ".rq .rq-step button{margin:0;grid-column:auto;flex:0 0 44px;border:1px solid var(--line,currentColor);background:transparent;color:inherit;font:inherit;font-size:20px;cursor:pointer;padding:0}" +
  ".rq-tel{display:flex;gap:8px}.rq-tel select{flex:0 0 auto;width:auto}.rq-tel input{flex:1;min-width:0}" +
  ".rq .rq-chk{display:flex;justify-content:flex-start;align-items:center;gap:10px;min-height:40px;font-size:15px!important;letter-spacing:0!important}" +
  ".rq .rq-chk input{flex:0 0 18px;width:18px;height:18px;min-height:0;padding:0;margin:0;accent-color:currentColor}" +
  ".rq .rq-reply{grid-column:1/-1;font-size:13px;margin:-4px 0 0;opacity:.85}.rq-tr{grid-column:1/-1}.rq-tr[hidden],.rq-where[hidden],.rq-dep[hidden],.rq-guest[hidden]{display:none}.rq .rq-ws{display:grid;grid-template-columns:1fr 1fr;gap:0 22px}@media(max-width:560px){.rq .rq-ws{grid-template-columns:1fr}}.rq .rq-ws .rq-chk{min-height:44px;text-transform:none}.rq-tr h3{margin:0 0 6px;font-size:18px}.rq-tr p{margin:0}";
function addCss() {
  if (document.getElementById("rq-css")) return;
  const st = document.createElement("style"); st.id = "rq-css"; st.textContent = CSS; document.head.appendChild(st);
}

export function mountRequest(el, { slug = "", lang = "it", heading = false } = {}) {
  const L = T[lang] || T.it;
  addCss();
  const id = "rq" + (++n);
  if (slug === "your-own-day") slug = "richiesta-libera";
  if (!OUTINGS.some((o) => o[0] === slug)) slug = "";
  const nameOf = (o) => (lang === "it" ? o[1] : o[2]);
  const opt = (o) => '<option value="' + o[0] + '"' + (o[0] === slug ? " selected" : "") + ">" + esc(nameOf(o)) + "</option>";
  const today = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  el.classList.add("rq");
  el.innerHTML =
    (heading ? '<p class="label">' + esc(L.title) + "</p>" : "") +
    '<form novalidate>' +
    '<div class="rq-f rq-wide"><label for="' + id + 'e">' + esc(L.exp) + '</label><select id="' + id + 'e" name="esperienza" required>' +
      (slug ? "" : '<option value="" selected disabled>—</option>') +
      '<optgroup label="' + esc(L.full) + '">' + OUTINGS.slice(0, 6).map(opt).join("") + "</optgroup>" +
      '<optgroup label="' + esc(L.other) + '">' + OUTINGS.slice(6, 10).map(opt).join("") + "</optgroup>" +
      '<optgroup label="' + esc(L.free) + '">' + OUTINGS.slice(10).map(opt).join("") + "</optgroup></select></div>" +
    '<div class="rq-tr" hidden><h3>' + esc(L.trH) + "</h3><p>" + esc(L.trP) + "</p></div>" +
    '<div class="rq-f"><label for="' + id + 'd">' + esc(L.date) + '</label><input id="' + id + 'd" name="data" type="date" min="' + today + '" required></div>' +
    '<div class="rq-f rq-days" hidden><label for="' + id + 'g">' + esc(L.days) + '</label><div class="rq-step"><button type="button" data-step="-1" aria-label="' + esc(L.lessN) + '">−</button>' +
      '<input id="' + id + 'g" name="giorni" type="number" min="1" max="30" step="1" inputmode="numeric" required disabled>' +
      '<button type="button" data-step="1" aria-label="' + esc(L.moreN) + '">+</button></div></div>' +
    '<div class="rq-f rq-wide rq-stay" hidden><label for="' + id + 's">' + esc(L.stay) + '</label><input id="' + id + 's" name="alloggio" maxlength="80" required disabled aria-describedby="' + id + 'sh"><p class="rq-h" id="' + id + 'sh">' + esc(L.stayHint) + "</p></div>" +
    '<fieldset class="rq-f rq-wide rq-wish" hidden aria-describedby="' + id + 'uh"><legend>' + esc(L.wish) + '</legend><div class="rq-ws">' +
      OUTINGS.slice(0, 10).map((o) => '<label class="rq-chk"><input type="checkbox" name="uscite" value="' + o[0] + '" disabled> ' + esc(nameOf(o)) + "</label>").join("") +
      '</div><p class="rq-h" id="' + id + 'uh">' + esc(L.wishHint) + "</p></fieldset>" +
    '<div class="rq-f"><label for="' + id + 'p">' + esc(L.people) + '</label><div class="rq-step"><button type="button" data-step="-1" aria-label="' + esc(L.less) + '">−</button>' +
      '<input id="' + id + 'p" name="persone" type="number" min="1" max="10" step="1" value="2" inputmode="numeric" required>' +
      '<button type="button" data-step="1" aria-label="' + esc(L.more) + '">+</button></div></div>' +
    '<div class="rq-f rq-wide rq-dep" hidden><label for="' + id + 'o">' + esc(L.dep) + '</label><select id="' + id + 'o" name="partenza" aria-describedby="' + id + 'oh">' +
      ["09:00", "09:30", "10:00", "10:30"].map((h) => "<option>" + h + "</option>").join("") + '</select><p class="rq-h" id="' + id + 'oh">' + esc(L.depHint) + "</p></div>" +
    '<div class="rq-f rq-wide rq-board"><label for="' + id + 'b">' + esc(L.board) + '</label><select id="' + id + 'b" name="imbarco">' +
      '<option value="forio">' + esc(L.boardForio) + '</option><option value="hotel">' + esc(L.boardHotel) + '</option><option value="altro">' + esc(L.boardOther) + "</option></select></div>" +
    '<div class="rq-f rq-wide rq-where" hidden><label for="' + id + 'w">' + esc(L.boardWhere) + '</label><input id="' + id + 'w" name="dove" maxlength="120" disabled required></div>' +
    '<div class="rq-f rq-wide"><label for="' + id + 'k">' + esc(L.kids) + '</label><input id="' + id + 'k" name="bambini" maxlength="60" aria-describedby="' + id + 'kh"><p class="rq-h" id="' + id + 'kh">' + esc(L.kidsHint) + "</p></div>" +
    '<fieldset class="rq-f rq-wide rq-lunch" hidden><legend>' + esc(L.lunch) + "</legend>" +
      '<label class="rq-r"><input type="radio" name="pranzo" value="con-pranzo"> ' + esc(L.with) + "</label>" +
      // "senza-pranzo" = no lunch on board (the guests eat ashore): the value stays the same as in the Wix form
      '<label class="rq-r"><input type="radio" name="pranzo" value="senza-pranzo"> ' + esc(L.without) + "</label></fieldset>" +
    '<div class="rq-f"><label for="' + id + 'n">' + esc(L.name) + '</label><input id="' + id + 'n" name="nome" autocomplete="given-name" maxlength="60" required></div>' +
    '<div class="rq-f"><label for="' + id + 'c">' + esc(L.surname) + '</label><input id="' + id + 'c" name="cognome" autocomplete="family-name" maxlength="60" required></div>' +
    '<div class="rq-f"><label for="' + id + 'm">' + esc(L.email) + '</label><input id="' + id + 'm" name="email" type="email" autocomplete="email" required></div>' +
    '<div class="rq-f"><label for="' + id + 'v">' + esc(L.via) + '</label><select id="' + id + 'v" name="risposta"><option>Email</option><option>WhatsApp</option></select></div>' +
    '<div class="rq-f rq-wide"><label for="' + id + 't">' + esc(L.phone) + '</label><div class="rq-tel"><select name="prefisso" aria-label="' + esc(L.prefix) + '">' +
      PREFIX.map((x) => '<option value="' + x[0] + '"' + (x[0] === (lang === "it" ? "+39" : "+44") ? " selected" : "") + ">" + esc((lang === "it" ? x[1] : x[2]) + (x[0] ? " " + x[0] : "")) + "</option>").join("") +
      '</select><input id="' + id + 't" name="telefono" type="tel" autocomplete="tel-national" inputmode="tel"></div></div>' +
    '<label class="rq-chk rq-wide"><input type="checkbox" name="flessibili" value="si"> ' + esc(L.flex) + "</label>" +
    '<label class="rq-chk rq-wide"><input type="checkbox" name="per_ospite" value="si"> ' + esc(L.guest) + "</label>" +
    '<div class="rq-f rq-wide rq-guest" hidden><label for="' + id + 'a">' + esc(L.guestAt) + '</label><input id="' + id + 'a" name="struttura" maxlength="80" autocomplete="organization" required disabled></div>' +
    '<div class="rq-f rq-wide"><label for="' + id + 'x">' + esc(L.msg) + '</label><textarea id="' + id + 'x" name="messaggio" rows="3" maxlength="500" aria-describedby="' + id + 'h"></textarea><p class="rq-h" id="' + id + 'h">' + esc(L.msgHint) + "</p></div>" +
    '<p class="rq-err" role="alert" hidden></p>' +
    '<button class="btn btn-solid" type="submit">' + esc(L.send) + "</button>" +
    '<p class="rq-reply">' + esc(L.reply) + "</p>" +
    '<p class="rq-or"><span>' + esc(L.or) + "</span></p>" +
    '<a class="btn rq-wa" href="#" target="_blank" rel="noopener">' + esc(L.wa) + "</a>" +
    '<p class="rq-note">' + esc(L.note) + "</p>" +
    '<p class="rq-note">' + esc(L.meteo) + "</p>" +
    "</form>";

  const form = el.querySelector("form");
  const sel = form.elements.esperienza;
  const lunchSet = form.querySelector(".rq-lunch");
  const depBox = form.querySelector(".rq-dep");
  const syncLunch = () => {
    const on = FULL.includes(sel.value);
    lunchSet.hidden = !on;
    depBox.hidden = !on; form.elements.partenza.disabled = !on;
    // Amalfi and Positano: 9 hours, one departure
    const long = sel.value === "amalfi-and-positano";
    if (depBox.dataset.long !== String(long)) {
      depBox.dataset.long = String(long);
      form.elements.partenza.innerHTML = (long ? ["08:30"] : ["09:00", "09:30", "10:00", "10:30"]).map((h) => "<option>" + h + "</option>").join("");
      depBox.querySelector(".rq-h").textContent = long ? L.depHintLong : L.depHint;
    }
    form.querySelectorAll('input[name="pranzo"]').forEach((r) => { r.disabled = !on; });
  };
  sel.addEventListener("change", syncLunch);
  syncLunch();
  const hint = form.querySelector("#" + id + "h");
  // Il tuo soggiorno in mare: data di inizio, giorni, dove soggiornano, uscite preferite
  const stayBoxes = form.querySelectorAll(".rq-days,.rq-stay,.rq-wish");
  const syncStay = () => {
    const on = sel.value === "your-stay-at-sea";
    hint.textContent = on ? L.msgStay : L.msgHint;
    form.querySelector('label[for="' + id + 'd"]').textContent = on ? L.from : L.date;
    stayBoxes.forEach((b) => { b.hidden = !on; b.querySelectorAll("input").forEach((f) => { f.disabled = !on; }); });
    form.elements.messaggio.maxLength = on ? 350 : 500;
    form.elements.persone.closest(".rq-f").classList.toggle("rq-wide", on);
  };
  sel.addEventListener("change", syncStay);
  syncStay();
  const stayLines = (v) => {
    let end = "";
    if (v.data && v.giorni) { const d = new Date(v.data + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + Number(v.giorni) - 1); end = " (" + L.until + " " + d.toISOString().slice(0, 10).split("-").reverse().join("/") + ")"; }
    const wish = new FormData(form).getAll("uscite").map((x) => nameOf(OUTINGS.find((o) => o[0] === x)));
    return (v.giorni ? [L.msgDays + ": " + v.giorni + end] : []).concat(v.alloggio && v.alloggio.trim() ? [L.msgStayAt + ": " + v.alloggio.trim()] : [], wish.length ? [L.msgWish + ": " + wish.join(", ")] : []);
  };

  // Transfer: no form, only WhatsApp (the request fields are hidden and switched off)
  const trBox = form.querySelector(".rq-tr");
  const parts = [...form.children].filter((c) => c !== trBox && c !== sel.closest(".rq-f") && !c.classList.contains("rq-wa") && !c.classList.contains("rq-err"));
  const syncTransfer = () => {
    const tr = sel.value === "transfer";
    trBox.hidden = !tr;
    for (const c of parts) if (!c.matches(".rq-lunch,.rq-where,.rq-dep,.rq-days,.rq-stay,.rq-wish,.rq-board,.rq-guest")) c.hidden = tr;
    if (tr) { lunchSet.hidden = true; whereBox.hidden = true; depBox.hidden = true; } else { syncLunch(); syncBoard(); }
    syncGuest();
    form.querySelectorAll("input,select,textarea,button[type=submit]").forEach((f) => { if (f !== sel && !f.closest(".rq-lunch,.rq-where,.rq-dep,.rq-days,.rq-stay,.rq-wish,.rq-board,.rq-guest")) f.disabled = tr; });
  };
  // Boarding: the hotel's or harbour's name only when it isn't Marina di Forio
  const board = form.elements.imbarco;
  const whereBox = form.querySelector(".rq-where");
  const syncBoard = () => { const off = ["your-stay-at-sea", "transfer"].includes(sel.value), on = !off && board.value !== "forio"; board.closest(".rq-f").hidden = off; board.disabled = off; whereBox.hidden = !on; form.elements.dove.disabled = !on; };
  board.addEventListener("change", syncBoard);
  syncBoard();
  // Concierge: the hotel's or agency's name only when booking for a guest
  const guestBox = form.querySelector(".rq-guest");
  const syncGuest = () => { const on = form.elements.per_ospite.checked && sel.value !== "transfer"; guestBox.hidden = !on; form.elements.struttura.disabled = !on; };
  form.elements.per_ospite.addEventListener("change", syncGuest);
  // A reply on WhatsApp needs the phone number
  const wantsWa = () => form.elements.risposta.value === "WhatsApp";
  form.elements.risposta.addEventListener("change", () => { form.querySelector('label[for="' + id + 't"]').textContent = wantsWa() ? L.phoneReq : L.phone; form.elements.telefono.required = wantsWa(); if (!wantsWa()) check(form.elements.telefono); });
  sel.addEventListener("change", syncTransfer);
  syncTransfer();
  // People (1 to 10) and days (1 to 30): − and +
  form.querySelectorAll("[data-step]").forEach((b) => b.addEventListener("click", () => {
    const q = b.parentElement.querySelector("input");
    q.value = Math.min(Number(q.max), Math.max(1, (parseInt(q.value, 10) || 0) + Number(b.dataset.step)));
    q.dispatchEvent(new Event("input", { bubbles: true })); check(q);
  }));

  // Telefono: il numero completo di prefisso, come lo vuole Wix (+ e da 7 a 15 cifre); vuoto se non c'è
  const phone = () => {
    let n = form.elements.telefono.value.replace(/[^\d+]/g, "").replace(/^00/, "+");
    const p = form.elements.prefisso.value;
    if (n && n[0] !== "+") n = p + (p === "+39" ? n : n.replace(/^0/, ""));
    return n;
  };
  const phoneOk = () => !form.elements.telefono.value.trim() || /^\+[1-9]\d{6,14}$/.test(phone());
  const mark = (input, msg) => {
    const box = input.closest(".rq-f");
    let p = box.querySelector(".rq-e");
    const ids = (input.getAttribute("aria-describedby") || "").split(" ").filter((x) => x && x !== input.id + "-e");
    if (msg) ids.push(input.id + "-e");
    if (ids.length) input.setAttribute("aria-describedby", ids.join(" ")); else input.removeAttribute("aria-describedby");
    if (!msg) { input.removeAttribute("aria-invalid"); if (p) p.remove(); return; }
    input.setAttribute("aria-invalid", "true");
    if (!p) { p = document.createElement("p"); p.className = "rq-e"; p.id = input.id + "-e"; box.appendChild(p); }
    p.textContent = msg;
  };
  const check = (input) => {
    if (input.disabled || input.type === "radio" || input.type === "checkbox" || !input.closest(".rq-f")) return true;
    if (input.name === "prefisso") input = form.elements.telefono;
    if (input.name === "telefono") { const none = wantsWa() && !input.value.trim(), good = !none && phoneOk(); mark(input, good ? "" : none ? L.req : L.badPhone); return good; }
    const ok = input.checkValidity() && !(input.maxLength > 0 && input.value.length > input.maxLength);
    mark(input, ok ? "" : input.validity.valueMissing ? L.req : L.bad);
    return ok;
  };
  // WhatsApp: the same request, already written, with whatever the guest has filled in so far
  const waLink = form.querySelector(".rq-wa");
  const boardLine = (v) => L.msgBoard + ": " + board.options[board.selectedIndex].text + (v.imbarco !== "forio" && v.dove && v.dove.trim() ? " (" + v.dove.trim() + ")" : "");
  if (!WA) waLink.removeAttribute("target");
  const fullName = (v) => [v.nome, v.cognome].map((x) => (x || "").trim()).filter(Boolean).join(" ");
  const guestLines = (v) => (v.bambini && v.bambini.trim() ? [L.msgKids + ": " + v.bambini.trim()] : []).concat(v.per_ospite ? [L.msgGuest + (v.struttura && v.struttura.trim() ? ": " + v.struttura.trim() : "")] : []);
  const waText = () => {
    const v = Object.fromEntries(new FormData(form).entries());
    const o = OUTINGS.find((x) => x[0] === v.esperienza);
    const lines = [L.waHi + " " + (o ? nameOf(o) : "")];
    if (o && FULL.includes(o[0]) && v.pranzo) lines.push(v.pranzo === "con-pranzo" ? L.with : L.without);
    if (v.data) lines.push((v.esperienza === "your-stay-at-sea" ? L.from : L.waDate) + ": " + v.data.split("-").reverse().join("/"));
    lines.push(...stayLines(v));
    if (v.partenza) lines.push(L.dep + ": " + v.partenza);
    if (v.persone && v.esperienza !== "transfer") lines.push(L.waPeople + ": " + v.persone);
    if (v.imbarco && v.esperienza !== "transfer") lines.push(boardLine(v));
    if (v.flessibili) lines.push(L.msgFlex);
    lines.push(...guestLines(v));
    const who = fullName(v);
    if (who) lines.push(L.waName + ": " + who);
    if (v.messaggio && v.messaggio.trim()) lines.push(v.messaggio.trim());
    return lines.join("\n");
  };
  // without the number the button stays visible (it's a preview) but opens nothing
  const syncWa = () => { waLink.href = waHref(waText()) || "#"; };
  form.addEventListener("input", syncWa);
  form.addEventListener("change", syncWa);
  syncWa();
  // an error goes away while the guest is correcting it, so nothing moves under the finger at the next tap
  form.addEventListener("input", (e) => { if (e.target.getAttribute("aria-invalid") && e.target.validity.valid) check(e.target); });
  form.addEventListener("focusout", (e) => { if (e.target.name) check(e.target); });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (sel.value === "transfer") return;
    const err = form.querySelector(".rq-err");
    err.hidden = true;
    let first = null;
    for (const f of form.querySelectorAll("input:not([type=radio]),select,textarea")) if (!check(f) && !first) first = f;
    if (first) { first.focus(); return; }
    const v = Object.fromEntries(new FormData(form).entries());
    const submissions = { nome: fullName(v), email: v.email.trim(), esperienza: v.esperienza, data: v.data, persone: Number(v.persone), lingua: lang === "it" ? "it" : "en" };
    if (v.telefono && v.telefono.trim()) {
      submissions.telefono = phone();
    }
    if (!lunchSet.hidden && v.pranzo) submissions.pranzo = v.pranzo;
    const extra = (v.giorni ? [L.from + ": " + v.data.split("-").reverse().join("/"), ...stayLines(v)] : []).concat(v.partenza ? [L.dep + ": " + v.partenza] : []).concat(v.imbarco ? [boardLine(v)] : []).concat(v.flessibili ? [L.msgFlex] : [], guestLines(v), [L.msgVia + ": " + v.risposta]);
    if (v.esperienza === "your-stay-at-sea" || v.esperienza === "americas-cup") { submissions.esperienza = "richiesta-libera"; extra.unshift(nameOf(OUTINGS.find((o) => o[0] === v.esperienza))); }
    submissions.messaggio = extra.join("\n") + (v.messaggio && v.messaggio.trim() ? "\n\n" + v.messaggio.trim() : "");
    const btn = form.querySelector("button[type=submit]");
    btn.disabled = true; btn.textContent = L.sending;
    try {
      await wixRequest("/form-submission-service/v4/submissions", { method: "POST", body: { submission: { formId: FORM_ID, submissions } } });
      el.innerHTML = (heading ? '<p class="label">' + esc(L.title) + "</p>" : "") + '<div class="rq-done" tabindex="-1"><h3>' + esc(L.done) + "</h3><p>" + esc(L.doneP) + "</p></div>";
      el.querySelector(".rq-done").focus();
    } catch (x) {
      err.textContent = L.fail; err.hidden = false;
      btn.disabled = false; btn.textContent = L.send;
    }
  });
}

// The experiences page: any element marked data-richiesta gets the form, with no outing chosen yet.
document.querySelectorAll("[data-richiesta]").forEach((el) => mountRequest(el, { lang: document.body.dataset.lang === "it" ? "it" : "en", heading: false }));