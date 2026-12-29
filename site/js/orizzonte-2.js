// Orizzonte 2 (29/12/2026): testata, foto che cambiano accanto alle giornate, modulo di richiesta, titolo del video.
import { mountRequest } from "/js/richiesta-orizzonte.js?v=1";

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const root = document.documentElement, body = document.body;

// Testata: trasparente sopra la foto d'apertura, piena appena si scorre
const hd = $(".hd"), top = $(".hero, .cv");
if (top) new IntersectionObserver(([e]) => hd.classList.toggle("on", !e.isIntersecting), { rootMargin: "-92px 0px 0px 0px" }).observe($(".hero-logo, .cv-t"));

// Menu sul telefono
const bg = $(".burger"), nav = $("#nav");
const menu = (on) => { body.classList.toggle("menu-on", on); bg.setAttribute("aria-expanded", on); };
bg.addEventListener("click", () => { const on = !body.classList.contains("menu-on"); menu(on); if (on) $("a", nav).focus({ preventScroll: true }); });
nav.addEventListener("click", (e) => { if (e.target.closest("a")) menu(false); });
addEventListener("keydown", (e) => { if (e.key === "Escape" && body.classList.contains("menu-on")) { menu(false); bg.focus(); } });

// Modulo: si apre di lato, con la giornata già scelta quando si parte da una giornata
const dlg = $("#rq-dlg"), box = $("#rq");
let now = null;
const open = (slug) => {
  if (now !== slug) { const b = document.createElement("div"); b.className = "req-form"; $(".req-form", dlg).replaceWith(b); mountRequest(b, { slug, lang: body.dataset.lang }); now = slug; }
  dlg.showModal(); body.classList.add("dlg-on"); dlg.scrollTop = 0;
};
const own = box.dataset.slug;
$$("[data-rq]").forEach((b) => b.addEventListener("click", () => { menu(false); open(b.dataset.rq || own); }));
$(".rq-x").addEventListener("click", () => dlg.close());
dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
dlg.addEventListener("close", () => body.classList.remove("dlg-on"));

// Le giornate in home: la foto accanto segue la riga su cui passi.
// Su computer, quando la sezione compare, le foto scorrono da sole una volta; si fermano appena tocchi l'elenco.
const ph = $$(".dy-p"), rows = $$(".dy-t [data-i]");
const day = (n) => { ph.forEach((p, i) => p.classList.toggle("on", i === n)); rows.forEach((a, i) => a.classList.toggle("cur", i === n)); };
let tour = 0;
rows.forEach((a) => ["pointerenter", "focus"].forEach((ev) => a.addEventListener(ev, () => { clearInterval(tour); tour = -1; day(+a.dataset.i); })));
if (rows.length && !still && matchMedia("(min-width:901px)").matches) {
  const io = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return;
    io.disconnect(); if (tour) return;
    let n = 0; day(0);
    tour = setInterval(() => { n += 1; day(n % rows.length); if (n === rows.length) clearInterval(tour); }, 2600);
  }, { threshold: .5 });
  io.observe($(".dy"));
}

// Movimento: ogni elemento compare una volta sola, quando ci arrivi. Chi è già sullo schermo resta fermo.
if (!still) {
  const io = new IntersectionObserver((es) => {
    for (const e of es) if (e.isIntersecting || e.boundingClientRect.bottom < 0) { e.target.classList.add("seen"); io.unobserve(e.target); }
  }, { threshold: .1, rootMargin: "0px 0px -5% 0px" });
  const show = (sel, cls) => {
    const g = new Map();
    $$(sel).filter((x) => !x.closest(".in2, dialog") && x.getBoundingClientRect().top > innerHeight * .95).forEach((x) => {
      const k = x.parentElement, n = g.get(k) || 0; g.set(k, n + 1);
      x.style.setProperty("--n", Math.min(n, 6)); x.classList.add(cls); io.observe(x);
    });
  };
  show("[data-rv], .dy-s, .rt-p figure, .st figure, .ig-r a", "rv");
  show("main h2, .ld p, .dy-t li, .rt-t li, .inc li, .nf li, .hw li, .fq details, .tl li, .tre li, .ln2 p, .ln2 dl, .ln2-d>div, .sp-t p, .sp-t dl, .cw li, .cw dl, .two p, .ft-sea", "up");
  show(".sg, .ln2>img", "dr");
}

// Il titolo cambia con l'inquadratura del video (stessi tempi di Orizzonte)
const v = $(".hero-v"), r = $(".rot");
if (v && r) {
  if (still) { v.removeAttribute("autoplay"); v.pause(); }
  else {
    const w = [...r.children], T = [[2.5, 1], [4.5, 0], [7, 2], [9, 0], [11.5, 3], [99, 0]]; let k = -1;
    const f = () => { const n = T.find(([e]) => v.currentTime < e)[1]; if (n !== k) { w.forEach((x, j) => x.classList.toggle("on", j === n)); k = n; } requestAnimationFrame(f); };
    requestAnimationFrame(f);
  }
}
