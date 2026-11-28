// The menu, read live from Wix Bookings: the short list on the home pages (#menu)
// and the full listing on the experiences pages (#list).
import { createServicesStore } from "/js/wix/services-store.js";
import { arrange, text, price, duration, esc } from "/js/it.js";
import { lunchOptions } from "/js/lunch.js";
import { ownIdeas } from "/js/own.js";

const lang = document.body.dataset.lang === "it" ? "it" : "en";
const XP = lang === "it" ? "/esperienza.html" : "/experience.html";
const L = lang === "it"
  ? { loading: "Carico la carta…", error: "La carta non si è caricata. Ricarica la pagina, o scrivici su WhatsApp.", empty: "La carta è in preparazione.",
      book: "Prenota questa uscita", ask: "Chiedi su WhatsApp", time: "Durata", price: "Prezzo", board: "Imbarco", boardV: "Marina di Forio o molo del tuo hotel",
      routes: "rotte", transfersTag: "Nei due sensi, con i bagagli a bordo · 24 ore su 24 · preventivo su richiesta", from: "Da Forio o dal molo del tuo hotel a", bookT: "Prenota", lunch: "Ogni giornata intera si fa in due modi: con il pranzo a bordo incluso, per goderti la giornata in mare fino in fondo, oppure con una sosta pranzo al ristorante lungo il percorso.",
      other: "Altri porti su richiesta." }
  : { loading: "Loading the menu…", error: "The menu didn’t load. Refresh the page, or write to us on WhatsApp.", empty: "The menu is being prepared.",
      book: "Book this trip", ask: "Ask on WhatsApp", time: "Duration", price: "Price", board: "Boarding", boardV: "Marina di Forio or your hotel’s jetty",
      routes: "routes", transfersTag: "Either direction, luggage on board · 24 hours a day · quote on request", from: "From Forio or your hotel’s jetty to", bookT: "Book", lunch: "Every full day comes two ways: lunch on board, included, to make the most of the day at sea, or a lunch stop at a restaurant on the route.",
      other: "Other ports on request." };
const WA_HREF = (typeof WA !== "undefined" && WA) ? "https://wa.me/" + WA : "#whatsapp";
const place = (s) => text(s, lang).name.replace(/^Transfer · /, "");

function homeHTML(groups) {
  const col = (gs) => '<div class="menu-group">' + gs.map((g) =>
    '<p class="label" style="margin-top:' + (g === gs[0] ? 0 : 40) + 'px">' + esc(g[lang]) + "</p>" +
    (g.shared
      ? '<a class="menu-row" href="/' + (lang === "it" ? "esperienze" : "experiences") + '.html#transfer"><span class="num">' + g.num + '</span><span class="name">' +
        esc(g.items.map(place).join(", ")) + '</span><span class="meta">' + g.items.length + " " + L.routes + "</span></a>"
      : g.items.map((s) => '<a class="menu-row" href="' + XP + "?slug=" + encodeURIComponent(s.slug) + '"><span class="num">' + (s._num || "") +
        '</span><span class="name">' + esc(text(s, lang).name) + '</span><span class="meta">' + esc(duration(s, lang)) + "</span></a>").join(""))
  ).join("") + "</div>";
  const left = groups.filter((g) => g.key === "full");
  const right = groups.filter((g) => g.key !== "full");
  return col(left) + col(right);
}

function lunchHTML(slug) {
  const o = lunchOptions(slug, lang);
  if (!o) return "";
  return '<div class="lunch">' + o.map((x) => '<div class="opt"><p class="label">' + esc(x.title) + '</p><p>' + esc(x.text) + '</p><p class="note">' + esc(x.price) + "</p></div>").join("") + "</div>";
}

function ideasHTML(slug) {
  const o = ownIdeas(slug, lang);
  if (!o) return "";
  return '<ul class="ideas">' + o.map((x) => "<li>" + esc(x) + "</li>").join("") + "</ul>";
}

function fact(k, v) { return v ? "<div><dt>" + esc(k) + "</dt><dd>" + esc(v) + "</dd></div>" : ""; }

function listHTML(groups) {
  return groups.map((g) => {
    let h = '<section class="cat" id="' + g.key + '"><div class="cat-head"><h2 class="h2s">' + esc(g[lang]) + "</h2>" +
      (g.key === "full" ? "<p>" + esc(L.lunch) + "</p>" : "") + "</div>";
    if (g.shared) {
      h += '<article class="card"><div class="num">' + g.num + '</div><div class="body"><h3>' + esc(lang === "it" ? "Nel Golfo di Napoli" : "Across the Gulf of Naples") + '</h3><p class="tag">' + esc(L.transfersTag) + '</p>' +
        '<p class="label" style="margin-top:12px">' + esc(L.from) + '</p><dl class="specs">' +
        g.items.map((s) => "<div><dt><a href=\"" + XP + "?slug=" + encodeURIComponent(s.slug) + '">' + esc(place(s)) + "</a>" +
          (s.slug === "transfer-naples" ? ' <span class="note">· ' + esc(text(s, lang).tag) + "</span>" : "") +
          "</dt><dd>" + esc(duration(s, lang)) + "</dd></div>").join("") +
        '</dl><p class="note">' + esc(L.other) + '</p><div class="actions"><a class="btn" href="' + WA_HREF + '">' + esc(L.ask) + "</a></div></div></article>";
    } else {
      h += g.items.map((s) => {
        const t = text(s, lang), href = XP + "?slug=" + encodeURIComponent(s.slug);
        return '<article class="card"><div class="num">' + (s._num || "") + '</div><div class="body">' +
          '<h3><a href="' + href + '">' + esc(t.name) + '</a></h3><p class="tag">' + esc(t.tag) + "</p>" +
          '<dl class="facts">' + fact(L.time, duration(s, lang)) + fact(L.price, price(s, lang)) + fact(L.board, s.slug === "your-own-day" ? "" : L.boardV) + "</dl>" +
          lunchHTML(s.slug) +
          ideasHTML(s.slug) +
          '<div class="actions"><a class="btn btn-solid" href="' + href + '">' + esc(L.book) + '</a><a class="btn" href="' + WA_HREF + '">' + esc(L.ask) + "</a></div></div></article>";
      }).join("");
    }
    return h + "</section>";
  }).join("");
}

for (const el of [document.getElementById("menu"), document.getElementById("list")]) {
  if (!el) continue;
  const home = el.id === "menu";
  const store = createServicesStore({ syncUrl: false });
  let asked = false;
  store.subscribe((st) => {
    if (st.error) { el.innerHTML = '<p class="state">' + esc(L.error) + "</p>"; return; }
    if (!st.services) { el.innerHTML = '<p class="state">' + esc(L.loading) + "</p>"; return; }
    if (st.hasMore && !st.loadingMore && !asked) { asked = true; store.loadMore().then(() => { asked = false; }); }
    if (!st.services.length) { el.innerHTML = '<p class="state">' + esc(L.empty) + "</p>"; return; }
    el.innerHTML = home ? homeHTML(arrange(st.services.slice())) : listHTML(arrange(st.services.slice()));
    if (!home && location.hash) { const t = document.querySelector(location.hash); if (t && !el.dataset.scrolled) { el.dataset.scrolled = "1"; t.scrollIntoView(); } }
  });
  store.start();
}