// Orizzonte 2 (29/12/2026): testata, foto che cambiano accanto alle giornate, modulo di richiesta, titolo del video.
import { mountRequest } from "/js/richiesta-orizzonte.js?v=1";

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const root = document.documentElement, body = document.body;

// Testata: trasparente sopra la foto d'apertura, piena appena si scorre
const hd = $(".hd"), top = $(".hero, .cv");
if (top) new IntersectionObserver(([e]) => hd.classList.toggle("on", !e.isIntersecting), { rootMargin: "-72px 0px 0px 0px" }).observe($(".hero-logo, .cv-t"));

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

// Le giornate: la foto grande segue il testo che stai leggendo
const arts = $$(".rm article"), ph = $$(".rm-p");
if (arts.length) {
  const io = new IntersectionObserver((es) => {
    for (const e of es) if (e.isIntersecting) ph.forEach((p, i) => { const on = i === +e.target.dataset.i; p.classList.toggle("on", on); p.inert = !on; });
  }, { rootMargin: "-50% 0px -50% 0px" });
  arts.forEach((a) => io.observe(a));
  ph.forEach((p, i) => { p.inert = i > 0; });
}

// Le foto grandi si scoprono una volta sola
if (!still) {
  const io = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting) { e.target.classList.add("seen"); io.unobserve(e.target); } }, { threshold: .12 });
  $$("[data-rv]").forEach((f) => { if (f.getBoundingClientRect().top > innerHeight) { f.classList.add("rv"); io.observe(f); } });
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
