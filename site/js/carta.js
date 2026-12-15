// The experiences page: the menu ("la carta") read live from Wix Bookings, beside the Gulf.
// Choosing a line draws its route and opens its details under the map; the calendar is on the day's own page.
import { createServicesStore } from "/js/wix/services-store.js";
import { fetchServiceBySlug } from "/js/wix/services.js";
import { arrange, text, price, duration, esc } from "/js/it.js";
import { drawRoute } from "/js/gulfmap.js";
import { waHref } from "/js/layout-mare.js";

const lang = document.body.dataset.lang === "it" ? "it" : "en";
const XP = lang === "it" ? "/esperienza.html" : "/experience.html";
const L = lang === "it" ? {
  loading: "Carico la carta…", error: "La carta non si è caricata. Ricarica la pagina, oppure scrivici.", empty: "La carta è in preparazione.",
  time: "Durata", price: "Prezzo", board: "Imbarco", boardV: "Marina di Forio o il molo del tuo hotel",
  date: "Scegli la data", ask: "Chiedi su WhatsApp", quote: "Preventivo su richiesta",
  trTag: "Nei due sensi, con i bagagli a bordo, 24 ore su 24.", trTo: "Da Forio o dal molo del tuo hotel a", other: "Altri porti su richiesta.",
  ownP: "Una festa, una sorpresa, un servizio fotografico, un percorso diverso: scrivici e costruiamo la giornata intorno a te.",
  start: { "ischia-round-the-island": "Forio, ore 9:00", "capri": "Forio, ore 8:30", "amalfi-and-positano": "Forio, ore 8:30", "ischia-half-day": "Forio", "the-sunset": "Forio, verso le 18", "dinner-in-procida": "Forio, ore 18:30" },
  route: "Il percorso di "
} : {
  loading: "Loading the menu…", error: "The menu didn’t load. Refresh the page, or write to us.", empty: "The menu is being prepared.",
  time: "Duration", price: "Price", board: "Boarding", boardV: "Marina di Forio or your hotel’s jetty",
  date: "Choose the date", ask: "Ask on WhatsApp", quote: "Quote on request",
  trTag: "Either direction, luggage on board, 24 hours a day.", trTo: "From Forio or your hotel’s jetty to", other: "Other ports on request.",
  ownP: "A celebration, a surprise, a photo shoot, a different route: write to us and we build the day around you.",
  start: { "ischia-round-the-island": "Forio, 09:00", "capri": "Forio, 08:30", "amalfi-and-positano": "Forio, 08:30", "ischia-half-day": "Forio", "the-sunset": "Forio, about 18:00", "dinner-in-procida": "Forio, 18:30" },
  route: "The route of "
};

const list = document.getElementById("carta");
const side = document.getElementById("side");
const svg = document.getElementById("map");
const panel = document.getElementById("detail");
const card = document.getElementById("map-card"), cardImg = card.querySelector("img"), cardCap = card.querySelector("figcaption");
const narrow = () => matchMedia("(max-width:900px)").matches;
const place = (s) => text(s, lang).name.replace(/^Transfer · /, "");
const wa = (label) => (waHref ? '<a class="more" href="' + waHref + '">' + esc(label || L.ask) + "</a>" : "");

let services = [], current = "";
const details = {};

// The menu, set like a restaurant's: numeral, name, dotted leader, price; one line underneath.
function row(s, num, meta) {
  const t = text(s, lang);
  return '<li><button type="button" class="dish" data-s="' + esc(s.slug) + '" aria-controls="detail" aria-expanded="false">' +
    '<span class="th" aria-hidden="true">' + (s.imageUrl ? '<img src="' + esc(s.imageUrl) + '" alt="" loading="lazy" decoding="async">' : "") + "</span>" +
    '<span class="num">' + esc(num || "") + '</span><span class="nm">' + esc(t.name.replace(/^Transfer · /, "")) + "</span>" +
    '<span class="dots" aria-hidden="true"></span><span class="pr">' + esc(meta) + "</span>" +
    (t.tag && !/^(transfer privato|private transfer)/i.test(t.tag) ? '<span class="sub">' + esc(t.tag) + "</span>" : "") + "</button></li>";
}
function menuHTML(groups) {
  return groups.map((g) => {
    let rows;
    if (g.shared) rows = '<p class="grp-note">' + esc(L.trTag) + " " + esc(L.quote) + ".</p>" +
      g.items.map((s) => row(s, "", "")).join("");
    else rows = g.items.map((s) => row(s, s._num, price(s, lang) || duration(s, lang))).join("");
    return '<section class="grp" id="' + g.key + '"><h2 class="h3">' + (g.num ? '<span class="num">' + esc(g.num) + "</span>" : "") + esc(g[lang]) + "</h2><ul>" + rows + "</ul></section>";
  }).join("");
}

function factsHTML(s) {
  const f = [[L.time, duration(s, lang)], [L.price, price(s, lang)], [L.board, s.slug.indexOf("transfer-") === 0 || s.slug === "your-own-day" ? "" : L.boardV]];
  return '<dl class="facts">' + f.filter((x) => x[1]).map(([k, v]) => "<div><dt>" + esc(k) + "</dt><dd>" + esc(v) + "</dd></div>").join("") + "</dl>";
}
function detailHTML(s, desc) {
  const t = text(s, lang), tr = s.slug.indexOf("transfer-") === 0, own = s.slug === "your-own-day";
  let h = '<h3 class="h2">' + esc(tr ? place(s) : t.name) + "</h3>";
  if (tr) return h + '<p class="tag">' + esc(L.trTo) + " " + esc(place(s)) + ". " + esc(L.trTag) + '</p><p class="small">' + esc(L.other) + '</p><div class="acts">' + (wa(L.quote) || '<span class="small">' + esc(L.quote) + "</span>") + "</div>";
  if (own) return h + '<p class="tag">' + esc(L.ownP) + '</p><div class="acts">' + (wa() || '<a class="btn" href="' + XP + "?slug=your-own-day" + '">' + esc(L.date) + "</a>") + "</div>";
  h += t.tag ? '<p class="tag">' + esc(t.tag) + "</p>" : "";
  h += factsHTML(s);
  h += desc ? '<div class="desc">' + desc + "</div>" : '<div class="desc"><p class="small">…</p></div>';
  h += '<div class="acts"><a class="btn" href="' + XP + "?slug=" + encodeURIComponent(s.slug) + '">' + esc(L.date) + "</a>" + wa() + "</div>";
  return h;
}

// The Italian text lives in it.js; the English description is read from Bookings once, then kept.
async function descFor(s) {
  if (lang === "it") return text(s, lang).desc;
  if (details[s.slug] !== undefined) return details[s.slug];
  try { const d = await fetchServiceBySlug(s.slug); details[s.slug] = d ? d.description : ""; }
  catch (e) { details[s.slug] = ""; }
  return details[s.slug];
}

async function select(slug, { scroll = false, push = true } = {}) {
  const s = services.find((x) => x.slug === slug);
  if (!s) return;
  current = slug;
  for (const b of list.querySelectorAll(".dish")) {
    const on = b.dataset.s === slug;
    b.setAttribute("aria-pressed", on ? "true" : "false");
    b.setAttribute("aria-expanded", on ? "true" : "false");
  }
  // on a phone the map and the details open right under the chosen line
  const btn = list.querySelector('.dish[data-s="' + CSS.escape(slug) + '"]');
  if (narrow() && btn) btn.closest("li").after(side); else if (!narrow() && side.parentElement !== document.getElementById("aside")) document.getElementById("aside").appendChild(side);
  drawRoute(svg, slug, { start: L.start[slug] || "Forio", lang, left: s.imageUrl ? (narrow() ? 0.42 : 0.3) : 0 });
  // the day's own photo, pinned on the map like a postcard
  card.hidden = !s.imageUrl;
  if (s.imageUrl) { cardImg.src = s.imageUrl; cardImg.alt = text(s, lang).name; cardCap.textContent = place(s); }
  svg.setAttribute("aria-label", L.route + text(s, lang).name);
  panel.innerHTML = detailHTML(s, lang === "it" ? text(s, lang).desc : details[slug]);
  if (push) history.replaceState(null, "", "#" + slug);
  if (scroll && narrow() && btn) btn.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  if (lang !== "it" && details[slug] === undefined) {
    const d = await descFor(s);
    if (current === slug) { const el = panel.querySelector(".desc"); if (el) el.innerHTML = d || ""; }
  }
}

list.addEventListener("click", (e) => { const b = e.target.closest(".dish"); if (b) select(b.dataset.s, { scroll: true }); });

const store = createServicesStore({ syncUrl: false });
let asked = false;
store.subscribe((st) => {
  if (st.error) { list.innerHTML = '<p class="state">' + esc(L.error) + "</p>"; return; }
  if (!st.services) { list.innerHTML = '<p class="state">' + esc(L.loading) + "</p>"; return; }
  if (st.hasMore && !st.loadingMore && !asked) { asked = true; store.loadMore().then(() => { asked = false; }); return; }
  if (!st.services.length) { list.innerHTML = '<p class="state">' + esc(L.empty) + "</p>"; return; }
  services = st.services.slice();
  list.innerHTML = menuHTML(arrange(services.slice()));
  const want = decodeURIComponent(location.hash.slice(1));
  select(services.some((s) => s.slug === want) ? want : (current || "ischia-round-the-island"), { push: false, scroll: !!want });
});
store.start();

let w = innerWidth;
addEventListener("resize", () => { if (Math.abs(innerWidth - w) > 40 && current) { w = innerWidth; select(current, { push: false }); } });
