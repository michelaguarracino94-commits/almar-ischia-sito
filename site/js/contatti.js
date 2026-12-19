// Il numero WhatsApp di Almar: si scrive solo qui (anteprime acqua e navy).
// Solo cifre, con il prefisso e senza «+» né spazi, per esempio "39333…".
// Finché resta vuoto, sul sito si legge «WhatsApp [numero]» e il modulo non apre WhatsApp.
export const WA = "";

// Indirizzo della chat, con un messaggio già scritto se serve. Vuoto se manca il numero.
export const waHref = (text) => (WA ? "https://wa.me/" + WA + (text ? "?text=" + encodeURIComponent(text) : "") : "");

// Le scritte «WhatsApp [numero]» delle pagine diventano un link, appena il numero c'è.
if (WA) {
  document.querySelectorAll(".close-acts .wa, [data-wa]").forEach((el) => {
    const a = document.createElement("a");
    a.className = el.className;
    a.href = waHref();
    a.target = "_blank";
    a.rel = "noopener";
    a.textContent = "WhatsApp";
    el.replaceWith(a);
  });
}