// Preview only: try other font pairings on the palette previews (?font=… or the small chooser at the bottom).
(() => {
  const G = "https://fonts.googleapis.com/css2?display=swap&family=";
  const FS = "https://api.fontshare.com/v2/css?display=swap&f[]=";
  const SETS = {
    attuali: { label: "Cormorant + Jost" },
    gambetta: { label: "Gambetta + General Sans", css: [FS + "gambetta@400,500,401,501&f[]=general-sans@300,400,500"], disp: "Gambetta", serif: "Gambetta", sans: "General Sans" },
    bodoni: { label: "Bodoni Moda + Figtree", css: [G + "Bodoni+Moda:ital,opsz,wght@0,6..96,400..600;1,6..96,400..600&family=Figtree:wght@300..600"], disp: "Bodoni Moda", serif: "Bodoni Moda", sans: "Figtree" },
    fraunces: { label: "Fraunces + Figtree", css: [G + "Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..600&family=Figtree:wght@300..600"], disp: "Fraunces", serif: "Fraunces", sans: "Figtree" },
    merriweather: { label: "Merriweather + General Sans", css: [G + "Merriweather:ital,wght@0,300;0,400;1,300;1,400", FS + "general-sans@300,400,500"], disp: "Merriweather", serif: "Merriweather", sans: "General Sans" },
    bebas: { label: "Bebas Neue + Gambetta + General Sans", css: [G + "Bebas+Neue", FS + "gambetta@400,401&f[]=general-sans@300,400,500"], disp: "Bebas Neue", serif: "Gambetta", sans: "General Sans" }
  };
  let key = new URLSearchParams(location.search).get("font");
  try { if (key) localStorage.setItem("almar-font", key); else key = localStorage.getItem("almar-font"); } catch (e) {}
  if (!SETS[key]) key = "attuali";
  const s = SETS[key];
  if (s.css) {
    s.css.forEach(href => { const l = document.createElement("link"); l.rel = "stylesheet"; l.href = href; document.head.appendChild(l); });
    const st = document.createElement("style");
    st.textContent = `:root{--disp:"${s.disp}",serif;--serif:"${s.serif}",serif;--script:"${s.serif}",serif;--sans:"${s.sans}",sans-serif}` +
      (key === "bebas" ? "h1,h2,h3,.fav-n,.hero-logo span{letter-spacing:.04em!important;font-weight:400!important}h1 i,h2 i,h1 .script,.lbl-t i{font-family:var(--serif);text-transform:none}" : "");
    document.head.appendChild(st);
  }
  const bar = document.createElement("nav");
  bar.setAttribute("aria-label", "Prova caratteri");
  bar.style.cssText = "position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9999;display:flex;flex-wrap:wrap;gap:4px;justify-content:center;max-width:94vw;padding:6px;background:rgba(20,20,20,.82);border-radius:6px;font:12px/1.2 system-ui,sans-serif";
  for (const [k, v] of Object.entries(SETS)) {
    const a = document.createElement("a");
    a.href = "?font=" + k + (location.search.match(/[?&]slug=[^&]+/) ? "&" + location.search.match(/slug=[^&]+/)[0] : "");
    a.textContent = v.label;
    a.style.cssText = "padding:6px 9px;border-radius:4px;text-decoration:none;color:#fff;" + (k === key ? "background:#fff;color:#111" : "");
    bar.appendChild(a);
  }
  const add = () => document.body.appendChild(bar);
  document.body ? add() : addEventListener("DOMContentLoaded", add);
})();
