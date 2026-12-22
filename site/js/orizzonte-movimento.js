// Almar · Orizzonte «Movimento» (22/12/2026). Michela: «metti le movimentazioni, elegante ma strafare, poi riduciamo».
// Ogni effetto ha un numero (M1, M2…) uguale a quello in /css/orizzonte-movimento.css: per toglierne uno si toglie il suo blocco.
// Chi ha chiesto al sistema meno movimento (prefers-reduced-motion) non vede niente di tutto questo.
(() => {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const fine = matchMedia("(pointer: fine)").matches;
  const lang = (document.documentElement.lang || "it").slice(0, 2);
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const sunSvg = () => { const s = $(".top .logo svg"); return s ? s.outerHTML : ""; };
  const ss = (() => { try { return sessionStorage; } catch (e) { return { getItem() {}, setItem() {}, removeItem() {} }; } })();

  // Un solo osservatore per tutto ciò che «entra» nello schermo
  const io = "IntersectionObserver" in window ? new IntersectionObserver((es) => {
    for (const e of es) if (e.isIntersecting) { e.target.classList.add("in"); e.target.dispatchEvent(new Event("mv:in")); io.unobserve(e.target); }
  }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }) : null;
  const pend = new Set();
  const watch = (el) => { if (io) { io.observe(el); pend.add(el); } else el.classList.add("in"); };
  // rete di sicurezza: se si scorre velocissimi, ciò che è già passato si mostra comunque
  const catchUp = () => {
    for (const el of pend) {
      if (el.classList.contains("in")) { pend.delete(el); continue; }
      const r = el.getBoundingClientRect();
      if (r.top < innerHeight && r.right > 0 && r.left < innerWidth && (r.width || r.height)) { el.classList.add("in"); el.dispatchEvent(new Event("mv:in")); io.unobserve(el); pend.delete(el); }
    }
  };

  // M2 · Arrivo da un'altra pagina: la tenda si apre verso l'alto
  const arrived = ss.getItem("mv-wipe") === "1";
  ss.removeItem("mv-wipe");
  const wipe = document.createElement("div");
  wipe.className = "mv-wipe" + (arrived ? " on" : "");
  wipe.setAttribute("aria-hidden", "true");
  wipe.innerHTML = sunSvg();
  document.body.appendChild(wipe);
  if (arrived) requestAnimationFrame(() => requestAnimationFrame(() => { wipe.classList.remove("on"); wipe.classList.add("off"); }));

  // M1 · Sipario d'apertura, solo alla prima pagina della visita
  if (!arrived && !ss.getItem("mv-intro")) {
    ss.setItem("mv-intro", "1");
    const intro = document.createElement("div");
    intro.className = "mv-intro";
    intro.setAttribute("aria-hidden", "true");
    intro.innerHTML = '<div class="mv-in-c">' + sunSvg() + '<span class="mv-in-w">Almar</span><span class="mv-in-i">Ischia</span></div>';
    document.body.appendChild(intro);
    setTimeout(() => intro.classList.add("go"), 1700);
    setTimeout(() => intro.remove(), 3000);
  }

  // M2 · Partenza verso un'altra pagina del sito: la tenda scende, poi si cambia pagina
  document.addEventListener("click", (e) => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest("a[href]");
    if (!a || a.target || a.hasAttribute("download")) return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || !/\.html$/.test(u.pathname) || (u.pathname === location.pathname && u.hash)) return;
    e.preventDefault();
    ss.setItem("mv-wipe", "1");
    wipe.classList.remove("off");
    wipe.classList.add("on");
    setTimeout(() => { location.href = a.href; }, 520);
  });
  addEventListener("pageshow", (e) => { if (e.persisted) { wipe.classList.remove("on"); wipe.classList.add("off"); } });

  // M3 · Cursore
  let mx = innerWidth / 2, my = innerHeight / 2;
  addEventListener("mousemove", (e) => { mx = e.clientX; my = e.clientY; }, { passive: true });
  if (fine) {
    const dot = document.createElement("div"), ring = document.createElement("div");
    dot.className = "mv-cur"; ring.className = "mv-ring";
    dot.setAttribute("aria-hidden", "true"); ring.setAttribute("aria-hidden", "true");
    document.body.append(dot, ring);
    let rx = mx, ry = my;
    const loop = () => {
      rx += (mx - rx) * 0.16; ry += (my - ry) * 0.16;
      dot.style.transform = `translate3d(${mx}px,${my}px,0)`;
      ring.style.transform = `translate3d(${rx}px,${ry}px,0)`;
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
    document.addEventListener("mouseover", (e) => {
      const t = e.target;
      const look = t.closest("a figure, a img, .gal-main, .igp-grid a");
      const link = t.closest("a, button, summary, label, select, input, textarea");
      ring.classList.toggle("look", !!look);
      ring.classList.toggle("link", !look && !!link);
      ring.textContent = look ? (lang === "it" ? "Guarda" : "View") : "";
      ring.classList.toggle("dark", !!t.closest(".hero, .lbl, .foot, .card-c, .extra, .rq-dlg"));
    });
    document.addEventListener("mouseleave", () => document.body.classList.add("mv-hide"));
    document.addEventListener("mouseenter", () => document.body.classList.remove("mv-hide"));
  }

  // M4 · Linea di lettura
  const prog = document.createElement("div");
  prog.className = "mv-prog"; prog.setAttribute("aria-hidden", "true");
  document.body.appendChild(prog);

  // M5 · Titoli parola per parola (i testi restano testi: solo avvolti in span)
  const split = (el) => {
    let i = 0;
    const walk = (node) => {
      for (const n of [...node.childNodes]) {
        if (n.nodeType === 3) {
          const parts = n.textContent.split(/(\s+)/);
          const frag = document.createDocumentFragment();
          for (const p of parts) {
            if (!p) continue;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); continue; }
            const w = document.createElement("span"), inner = document.createElement("span");
            w.className = "mv-w"; inner.textContent = p; inner.style.setProperty("--i", i++);
            w.appendChild(inner); frag.appendChild(w);
          }
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && !n.classList.contains("rot")) walk(n);
      }
    };
    walk(el);
    el.classList.add("mv-t");
    watch(el);
  };
  $$("main h1, main h2, .lbl-t, .foot-sea, .occ h2").filter((h) => !h.closest(".hero") && !h.closest(".rq-dlg")).forEach(split);

  // M6 · Linee che si disegnano
  $$(".sh").forEach((s) => { s.classList.add("mv-line"); watch(s); });

  // M7 · Foto: sipario e parallasse (al posto del vecchio sipario semplice)
  $$(".rv").forEach((el) => el.classList.remove("rv"));
  const figs = $$("main figure, .feat-img, .us-pics figure").filter((f, i, a) => a.indexOf(f) === i && f.querySelector("img") && !f.closest(".hero, .gal-main, .mv-peek"));
  figs.forEach((f) => { f.classList.add("mv-img"); watch(f); });
  const par = $$(".feat-img, .boat-g .b1, .us-mood figure").filter((f) => f.querySelector("img"));
  par.forEach((f) => { f.classList.add("mv-par", "mv-img"); watch(f); });

  // M8 · Schede che si inclinano
  if (fine) {
    $$(".days-l a, .card, .igp-card, .us-cards .card").forEach((c) => {
      c.classList.add("mv-tilt");
      c.addEventListener("mousemove", (e) => {
        const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        c.classList.add("hov");
        c.style.setProperty("--rx", ((0.5 - y) * 7).toFixed(2) + "deg");
        c.style.setProperty("--ry", ((x - 0.5) * 9).toFixed(2) + "deg");
        c.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
        c.style.setProperty("--my", (y * 100).toFixed(1) + "%");
      });
      c.addEventListener("mouseleave", () => { c.classList.remove("hov"); c.style.setProperty("--rx", "0deg"); c.style.setProperty("--ry", "0deg"); });
    });

    // M9 · Bottoni magnetici
    $$(".btn, .car-b, .rq-c, .igp-hl a").forEach((b) => {
      b.classList.add("mv-mag");
      const host = b.classList.contains("rq-c") ? b.closest(".top-req") : b;
      host.addEventListener("mousemove", (e) => {
        const r = b.getBoundingClientRect();
        const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
        b.style.transform = `translate(${dx * 0.25}px,${dy * 0.35}px)`;
      });
      host.addEventListener("mouseleave", () => { b.style.transform = ""; });
    });
  }

  // M12 · Apertura
  const hero = $(".hero"), heroMedia = $(".hero-media"), heroTxt = $(".hero-txt");
  if (hero) {
    const s = document.createElement("span");
    s.className = "mv-scroll"; s.setAttribute("aria-hidden", "true");
    hero.appendChild(s);
  }

  // M13 · Foto che segue il mouse sulla carta
  const rows = $$(".cr a[data-img]");
  let peek, px = 0, py = 0, pvx = 0, peekOn = false;
  if (fine && rows.length) {
    peek = document.createElement("div");
    peek.className = "mv-peek"; peek.setAttribute("aria-hidden", "true");
    peek.innerHTML = '<img alt="">';
    document.body.appendChild(peek);
    const img = peek.querySelector("img");
    rows.forEach((a) => {
      a.addEventListener("mouseenter", () => { if (img.getAttribute("src") !== a.dataset.img) img.src = a.dataset.img; peekOn = true; peek.classList.add("on"); });
      a.addEventListener("mouseleave", () => { peekOn = false; peek.classList.remove("on"); });
    });
    px = mx; py = my;
    const loop = () => {
      const nx = px + (mx + 40 - px) * 0.12, ny = py + (my - 160 - py) * 0.12;
      pvx = nx - px; px = nx; py = ny;
      if (peekOn) {
        peek.style.setProperty("--x", px + "px"); peek.style.setProperty("--y", py + "px");
        peek.style.setProperty("--r", Math.max(-10, Math.min(10, pvx * 0.6)).toFixed(2) + "deg");
      }
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
  }

  // M14 · «Local, by local»
  const lbl = $(".lbl"), lblT = $(".lbl-t"), lblRow = $(".lbl-row");
  const lblAnims = lblRow && lblRow.getAnimations ? lblRow.getAnimations() : [];

  // M15 · Numeri che contano
  $$(".num").forEach((n) => {
    const v = parseInt(n.textContent, 10);
    if (!(v > 0)) return;
    const pad = n.textContent.trim().length;
    n.textContent = "0".repeat(pad);
    n.addEventListener("mv:in", () => {
      let k = 0;
      const step = () => { n.textContent = String(k).padStart(pad, "0"); if (k++ < v) setTimeout(step, 520 / v); };
      step();
    }, { once: true });
    watch(n);
  });

  // M16 · Footer
  $$(".foot").forEach(watch);

  // M19 · Carosello da trascinare
  const car = $(".days-car");
  if (car && fine) {
    let down = false, sx = 0, sl = 0, moved = 0, last = 0;
    car.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse") return; down = true; moved = 0; sx = e.clientX; sl = car.scrollLeft; last = e.clientX; });
    addEventListener("pointermove", (e) => {
      if (!down) return;
      const d = e.clientX - sx; moved = Math.max(moved, Math.abs(d));
      if (moved > 5) { car.classList.add("drag"); car.scrollLeft = sl - d; }
      car.style.setProperty("--sk", Math.max(-6, Math.min(6, (e.clientX - last) * 0.25)).toFixed(2) + "deg");
      last = e.clientX;
    });
    addEventListener("pointerup", () => { if (!down) return; down = false; setTimeout(() => car.classList.remove("drag"), 0); });
    car.addEventListener("click", (e) => { if (moved > 5) { e.preventDefault(); e.stopPropagation(); moved = 0; } }, true);
    car.addEventListener("dragstart", (e) => e.preventDefault());
  }

  // Un solo ciclo per tutto ciò che dipende dallo scorrimento (M4, M7, M11, M12, M14)
  const suns = $$(".top .logo svg, .top .logo .sole");
  let lastY = scrollY, vel = 0;
  const frame = () => {
    const y = scrollY, vh = innerHeight, max = document.documentElement.scrollHeight - vh;
    vel = vel * 0.9 + (y - lastY) * 0.1; lastY = y;
    prog.style.transform = `scaleY(${max > 0 ? Math.min(1, y / max) : 0})`;
    suns.forEach((s) => s.style.setProperty("--sun", (y * 0.12).toFixed(1) + "deg"));
    if (heroMedia && y < vh * 1.2) {
      heroMedia.style.setProperty("--hy", (y * 0.35).toFixed(1) + "px");
      heroMedia.style.setProperty("--hs", (y / vh * 0.12).toFixed(3));
      if (heroTxt) { heroTxt.style.setProperty("--ty", (-y * 0.25).toFixed(1) + "px"); heroTxt.style.setProperty("--to", Math.max(0, 1 - y / (vh * 0.6)).toFixed(3)); }
    }
    for (const f of par) {
      const r = f.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) continue;
      f.style.setProperty("--py", (((r.top + r.height / 2) - vh / 2) * -0.08).toFixed(1) + "px");
    }
    if (lbl && lblT) {
      const r = lbl.getBoundingClientRect();
      if (r.bottom > 0 && r.top < vh) lblT.style.setProperty("--lx", ((r.top + r.height / 2 - vh / 2) * 0.25).toFixed(1) + "px");
      for (const a of lblAnims) a.playbackRate = 1 + Math.min(10, Math.abs(vel) * 0.6);
    }
    if (++tick % 12 === 0) catchUp();
    requestAnimationFrame(frame);
  };
  let tick = 0;
  requestAnimationFrame(frame);
})();
