// The menu, read live from Wix Bookings: the short list on the home pages (#menu)
// and the full listing on the experiences pages (#list), in a compact or a detailed view.
import { createServicesStore } from "/js/wix/services-store.js";
import { arrange, text, price, duration, esc } from "/js/it.js";
import { lunchOptions } from "/js/lunch.js";
import { ownIdeas } from "/js/own.js";

const lang = document.body.dataset.lang === "it" ? "it" : "en";
const XP = lang === "it" ? "/esperienza.html" : "/experience.html";
const HAS_WA = typeof WA !== "undefined" && !!WA;
const L = lang === "it"
  ? { loading: "Carico la carta…", error: "La carta non si è caricata. Ricarica la pagina." + (HAS_WA ? " Oppure scrivici su WhatsApp." : ""), empty: "La carta è in preparazione.",
      book: "Prenota questa uscita", ask: "Chiedi su WhatsApp", time: "Durata", price: "Prezzo", board: "Imbarco", boardV: "Marina di Forio o molo del tuo hotel",
      routes: "rotte", transfersTag: "Nei due sensi, con i bagagli a bordo · 24 ore su 24 · preventivo su richiesta", from: "Da Forio o dal molo del tuo hotel a", bookT: "Prenota", lunch: "Ogni giornata intera si fa in due modi: con il pranzo a bordo incluso, per goderti la giornata in mare fino in fondo, oppure con una sosta pranzo al ristorante lungo il percorso.",
      other: "Altri porti su richiesta.", view: "Vista", viewC: "Compatta", viewF: "Dettagliata" }
  : { loading: "Loading the menu…", error: "The menu didn’t load. Refresh the page." + (HAS_WA ? " Or write to us on WhatsApp." : ""), empty: "The menu is being prepared.",
      book: "Book this trip", ask: "Ask on WhatsApp", time: "Duration", price: "Price", board: "Boarding", boardV: "Marina di Forio or your hotel’s jetty",
      routes: "routes", transfersTag: "Either direction, luggage on board · 24 hours a day · quote on request", from: "From Forio or your hotel’s jetty to", bookT: "Book", lunch: "Every full day comes two ways: lunch on board, included, to make the most of the day at sea, or a lunch stop at a restaurant on the route.",
      other: "Other ports on request.", view: "View", viewC: "Compact", viewF: "Detailed" };
const WA_HREF = HAS_WA ? "https://wa.me/" + WA : "";
const ask = () => (WA_HREF ? '<a class="btn" href="' + WA_HREF + '">' + esc(L.ask) + "</a>" : "");
const place = (s) => text(s, lang).name.replace(/^Transfer · /, "");

// Home page: the menu laid out like a restaurant menu. Section titles, dotted leaders to the price
// (or the duration when there is no price), and one italic line of description under each dish.
function homeHTML(groups) {
  return groups.map((g) => {
    let rows;
    if (g.shared) {
      rows = '<a class="rm-row" href="/' + (lang === "it" ? "esperienze" : "experiences") + '.html#transfer"><span class="rm-name">' +
        esc(g.items.map(place).join(", ")) + '</span><span class="rm-dots" aria-hidden="true"></span><span class="rm-meta">' +
        g.items.length + " " + esc(L.routes) + "</span></a>";
    } else {
      rows = g.items.map((s) => {
        const t = text(s, lang), pr = price(s, lang), du = duration(s, lang);
        const sub = [pr ? du : "", t.tag].filter(Boolean).join(" · ");
        return '<a class="rm-row" href="' + XP + "?slug=" + encodeURIComponent(s.slug) + '"><span class="rm-name">' + esc(t.name) +
          '</span><span class="rm-dots" aria-hidden="true"></span><span class="rm-meta">' + esc(pr || du) + "</span>" +
          (sub ? '<span class="rm-sub">' + esc(sub) + "</span>" : "") + "</a>";
      }).join("");
    }
    return '<div class="rm-group"><h3 class="rm-title">' + esc(g[lang]) + "</h3>" + rows + "</div>";
  }).join("");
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

function head(g) {
  return '<section class="cat" id="' + g.key + '"><div class="cat-head"><h2 class="h2s">' + esc(g[lang]) + "</h2>" +
    (g.key === "full" ? "<p>" + esc(L.lunch) + "</p>" : "") + "</div>";
}

// Detailed view: one wide card per experience, with lunch options and ideas.
function listHTML(groups) {
  return groups.map((g) => {
    let h = head(g);
    if (g.shared) {
      h += '<article class="card"><div class="num">' + g.num + '</div><div class="body"><h3>' + esc(lang === "it" ? "Nel Golfo di Napoli" : "Across the Gulf of Naples") + '</h3><p class="tag">' + esc(L.transfersTag) + '</p>' +
        '<p class="label" style="margin-top:12px">' + esc(L.from) + '</p><dl class="specs">' +
        g.items.map((s) => "<div><dt><a href=\"" + XP + "?slug=" + encodeURIComponent(s.slug) + '">' + esc(place(s)) + "</a>" +
          (s.slug === "transfer-naples" ? ' <span class="note">· ' + esc(text(s, lang).tag) + "</span>" : "") +
          "</dt><dd>" + esc(duration(s, lang)) + "</dd></div>").join("") +
        '</dl><p class="note">' + esc(L.other) + '</p><div class="actions">' + ask() + "</div></div></article>";
    } else {
      h += g.items.map((s) => {
        const t = text(s, lang), href = XP + "?slug=" + encodeURIComponent(s.slug);
        return '<article class="card"><div class="num">' + (s._num || "") + '</div><div class="body">' +
          '<h3><a href="' + href + '">' + esc(t.name) + '</a></h3><p class="tag">' + esc(t.tag) + "</p>" +
          '<dl class="facts">' + fact(L.time, duration(s, lang)) + fact(L.price, price(s, lang)) + fact(L.board, s.slug === "your-own-day" ? "" : L.boardV) + "</dl>" +
          lunchHTML(s.slug) +
          ideasHTML(s.slug) +
          '<div class="actions"><a class="btn btn-solid" href="' + href + '">' + esc(L.book) + "</a>" + ask() + "</div></div></article>";
      }).join("");
    }
    return h + "</section>";
  }).join("");
}

// Compact view: small cards in a grid, name, one line of description, duration, price, one button.
function compactHTML(groups) {
  return groups.map((g) => {
    let h = head(g);
    if (g.shared) {
      h += '<div class="cc-grid"><article class="cc cc-wide"><p class="cc-tag">' + esc(L.transfersTag) + '</p><p class="label">' + esc(L.from) + '</p><ul class="cc-routes">' +
        g.items.map((s) => '<li><a href="' + XP + "?slug=" + encodeURIComponent(s.slug) + '">' + esc(place(s)) + "</a><span>" + esc(duration(s, lang)) + "</span></li>").join("") +
        '</ul><p class="note">' + esc(L.other) + "</p></article></div>";
    } else {
      h += '<div class="cc-grid">' + g.items.map((s) => {
        const t = text(s, lang), href = XP + "?slug=" + encodeURIComponent(s.slug);
        const facts = [duration(s, lang), price(s, lang)].filter(Boolean).map(esc).join('<span aria-hidden="true"> · </span>');
        return '<article class="cc"><h3><a href="' + href + '">' + esc(t.name) + '</a></h3><p class="cc-tag">' + esc(t.tag) + "</p>" +
          '<div class="cc-foot"><p class="cc-facts">' + facts + '</p><a class="btn btn-solid btn-sm" href="' + href + '">' + esc(L.bookT) + "</a></div></article>";
      }).join("") + "</div>";
    }
    return h + "</section>";
  }).join("");
}

function switchHTML(view) {
  const b = (v, label) => '<button type="button" data-view="' + v + '" aria-pressed="' + (view === v ? "true" : "false") + '">' + esc(label) + "</button>";
  return '<div class="view-switch" role="group" aria-label="' + esc(L.view) + '">' + b("compact", L.viewC) + b("full", L.viewF) + "</div>";
}

let view = "compact";
try { const v = localStorage.getItem("almar-view"); if (v === "full" || v === "compact") view = v; } catch (e) { /* storage unavailable: keep the default */ }

for (const el of [document.getElementById("menu"), document.getElementById("list")]) {
  if (!el) continue;
  const home = el.id === "menu";
  const store = createServicesStore({ syncUrl: false });
  let asked = false, last = null;
  const draw = () => {
    el.classList.toggle("is-compact", view === "compact");
    const groups = arrange(last.slice());
    el.innerHTML = switchHTML(view) + (view === "compact" ? compactHTML(groups) : listHTML(groups));
  };
  if (!home) {
    el.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-view]");
      if (!btn || !last) return;
      view = btn.dataset.view;
      try { localStorage.setItem("almar-view", view); } catch (err) { /* ignore */ }
      draw();
      const again = el.querySelector('[data-view="' + view + '"]');
      if (again) again.focus();
    });
  }
  store.subscribe((st) => {
    if (st.error) { el.innerHTML = '<p class="state">' + esc(L.error) + "</p>"; return; }
    if (!st.services) { el.innerHTML = '<p class="state">' + esc(L.loading) + "</p>"; return; }
    if (st.hasMore && !st.loadingMore && !asked) { asked = true; store.loadMore().then(() => { asked = false; }); }
    if (!st.services.length) { el.innerHTML = '<p class="state">' + esc(L.empty) + "</p>"; return; }
    if (home) { el.innerHTML = homeHTML(arrange(st.services.slice())); return; }
    last = st.services;
    draw();
    if (location.hash) { const t = document.querySelector(location.hash); if (t && !el.dataset.scrolled) { el.dataset.scrolled = "1"; t.scrollIntoView(); } }
  });
  store.start();
}