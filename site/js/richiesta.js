// Request form (12 December 2026): no calendar, no direct booking. The guest picks an outing from the
// menu or a free request, a date, how many people and, for a full day, lunch on board or not.
// Requests go to the Wix Forms form "Richiesta Almar" and arrive in the Wix dashboard (Forms, and the contact list).
// Preview only (acqua and navy): used by the outing pages and by the request section on the experiences page.
import { wixRequest } from "/js/wix/client.js";

const FORM_ID = "c954b9f0-3467-481c-96e9-396ffdb065a0";
const WA = "";   // Almar's WhatsApp number, digits only with country code (e.g. "39333..."): [numero WhatsApp]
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
  ["richiesta-libera", "Richiesta libera", "Something else"]
];
const T = {
  it: {
    title: "Richiedi la tua giornata", exp: "Esperienza", full: "Giornate intere", other: "Mezze giornate e sera",
    free: "Altro", date: "Data", people: "Persone", lunch: "Il pranzo", with: "Con pranzo a bordo", without: "Senza pranzo a bordo",
    name: "Nome", email: "Email", phone: "Telefono", msg: "Messaggio", msgHint: "Facoltativo. Per una richiesta libera, raccontaci cosa hai in mente.",
    send: "Invia la richiesta per email", sending: "Invio…", or: "oppure", wa: "Chiedi su WhatsApp",
    waHi: "Ciao Almar, vorrei informazioni su:", waDate: "Data", waPeople: "Persone", waName: "Nome", req: "Campo da compilare", bad: "Controlla questo campo",
    done: "Richiesta inviata", doneP: "Grazie, l’abbiamo ricevuta. Ti rispondiamo per confermare disponibilità e dettagli.",
    fail: "La richiesta non è partita. Riprova tra poco, o scrivici su WhatsApp.",
    note: "Non è una prenotazione: ti rispondiamo noi per confermare. Acconto del 30% alla conferma, saldo 24 ore prima. Se il mare non lo permette, te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo."
  },
  en: {
    title: "Request your day", exp: "Experience", full: "Full days", other: "Half days and evenings",
    free: "Other", date: "Date", people: "People", lunch: "Lunch", with: "With lunch on board", without: "Without lunch on board",
    name: "Name", email: "Email", phone: "Phone", msg: "Message", msgHint: "Optional. For something else, tell us what you have in mind.",
    send: "Send the request by email", sending: "Sending…", or: "or", wa: "Ask on WhatsApp",
    waHi: "Hello Almar, I’d like to know more about:", waDate: "Date", waPeople: "People", waName: "Name", req: "Please fill this in", bad: "Please check this",
    done: "Request sent", doneP: "Thank you, it has reached us. We’ll reply to confirm availability and details.",
    fail: "The request didn’t go through. Try again shortly, or write to us on WhatsApp.",
    note: "This is not a booking yet: we reply to confirm. 30% deposit on confirmation, the balance 24 hours before. If the sea doesn’t allow it, we tell you within 24 hours of departure, before the balance: we move the day to another date, subject to availability, or refund you."
  }
};
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
let n = 0;

export function mountRequest(el, { slug = "", lang = "it", heading = false } = {}) {
  const L = T[lang] || T.it;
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
    '<div class="rq-f"><label for="' + id + 'd">' + esc(L.date) + '</label><input id="' + id + 'd" name="data" type="date" min="' + today + '" required></div>' +
    '<div class="rq-f"><label for="' + id + 'p">' + esc(L.people) + '</label><input id="' + id + 'p" name="persone" type="number" min="1" max="10" step="1" inputmode="numeric" required></div>' +
    '<fieldset class="rq-f rq-wide rq-lunch" hidden><legend>' + esc(L.lunch) + "</legend>" +
      '<label class="rq-r"><input type="radio" name="pranzo" value="con-pranzo" required> ' + esc(L.with) + "</label>" +
      '<label class="rq-r"><input type="radio" name="pranzo" value="senza-pranzo"> ' + esc(L.without) + "</label></fieldset>" +
    '<div class="rq-f"><label for="' + id + 'n">' + esc(L.name) + '</label><input id="' + id + 'n" name="nome" autocomplete="given-name" required></div>' +
    '<div class="rq-f"><label for="' + id + 'm">' + esc(L.email) + '</label><input id="' + id + 'm" name="email" type="email" autocomplete="email" required></div>' +
    '<div class="rq-f rq-wide"><label for="' + id + 't">' + esc(L.phone) + '</label><input id="' + id + 't" name="telefono" type="tel" autocomplete="tel" inputmode="tel"></div>' +
    '<div class="rq-f rq-wide"><label for="' + id + 'x">' + esc(L.msg) + '</label><textarea id="' + id + 'x" name="messaggio" rows="3" maxlength="1000" aria-describedby="' + id + 'h"></textarea><p class="rq-h" id="' + id + 'h">' + esc(L.msgHint) + "</p></div>" +
    '<p class="rq-err" role="alert" hidden></p>' +
    '<button class="btn btn-solid" type="submit">' + esc(L.send) + "</button>" +
    '<p class="rq-or"><span>' + esc(L.or) + "</span></p>" +
    '<a class="btn rq-wa" href="#" target="_blank" rel="noopener">' + esc(L.wa) + "</a>" +
    '<p class="rq-note">' + esc(L.note) + "</p>" +
    "</form>";

  const form = el.querySelector("form");
  const sel = form.elements.esperienza;
  const lunchSet = form.querySelector(".rq-lunch");
  const syncLunch = () => {
    const on = FULL.includes(sel.value);
    lunchSet.hidden = !on;
    form.querySelectorAll('input[name="pranzo"]').forEach((r) => { r.disabled = !on; });
  };
  sel.addEventListener("change", syncLunch);
  syncLunch();

  const mark = (input, msg) => {
    const box = input.closest(".rq-f");
    let p = box.querySelector(".rq-e");
    if (!msg) { input.removeAttribute("aria-invalid"); if (p) p.remove(); return; }
    input.setAttribute("aria-invalid", "true");
    if (!p) { p = document.createElement("p"); p.className = "rq-e"; box.appendChild(p); }
    p.textContent = msg;
  };
  const check = (input) => {
    if (input.disabled || input.type === "radio") return true;
    const ok = input.checkValidity();
    mark(input, ok ? "" : input.validity.valueMissing ? L.req : L.bad);
    return ok;
  };
  // WhatsApp: the same request, already written, with whatever the guest has filled in so far
  const waLink = form.querySelector(".rq-wa");
  const waText = () => {
    const v = Object.fromEntries(new FormData(form).entries());
    const o = OUTINGS.find((x) => x[0] === v.esperienza);
    const lines = [L.waHi + " " + (o ? nameOf(o) : "")];
    if (o && FULL.includes(o[0]) && v.pranzo) lines.push(v.pranzo === "con-pranzo" ? L.with : L.without);
    if (v.data) lines.push(L.waDate + ": " + v.data.split("-").reverse().join("/"));
    if (v.persone) lines.push(L.waPeople + ": " + v.persone);
    if (v.nome && v.nome.trim()) lines.push(L.waName + ": " + v.nome.trim());
    if (v.messaggio && v.messaggio.trim()) lines.push(v.messaggio.trim());
    return lines.join("\n");
  };
  const syncWa = () => { waLink.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(waText()); };
  form.addEventListener("input", syncWa);
  form.addEventListener("change", syncWa);
  syncWa();

  form.addEventListener("focusout", (e) => { if (e.target.name) check(e.target); });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const err = form.querySelector(".rq-err");
    err.hidden = true;
    let first = null;
    for (const f of form.querySelectorAll("input:not([type=radio]),select,textarea")) if (!check(f) && !first) first = f;
    if (!lunchSet.hidden && !form.querySelector('input[name="pranzo"]:checked')) {
      if (!first) first = form.querySelector('input[name="pranzo"]');
      lunchSet.classList.add("rq-miss");
    } else lunchSet.classList.remove("rq-miss");
    if (first) { first.focus(); return; }
    const v = Object.fromEntries(new FormData(form).entries());
    const submissions = { nome: v.nome.trim(), email: v.email.trim(), esperienza: v.esperienza, data: v.data, persone: Number(v.persone) };
    if (v.telefono && v.telefono.trim()) submissions.telefono = v.telefono.replace(/[^\d+]/g, "");
    if (!lunchSet.hidden && v.pranzo) submissions.pranzo = v.pranzo;
    if (v.messaggio && v.messaggio.trim()) submissions.messaggio = v.messaggio.trim();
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
