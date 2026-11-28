// "Your own day": what can be arranged on request. Shown on the listing; the full text is in Bookings (EN) and it.js (IT).
const IDEAS = {
  en: ["A celebration on board: a birthday, an anniversary, a surprise", "A cake made for the day", "A photo shoot on board with a professional photographer", "A special lunch on board, sushi included", "A different route, a longer day, a table at the restaurant you choose"],
  it: ["Una festa a bordo: un compleanno, un anniversario, una sorpresa", "Una torta preparata per l’occasione", "Uno shooting a bordo con un fotografo professionista", "Un pranzo speciale a bordo, anche sushi", "Un percorso diverso, una giornata più lunga, il ristorante che scegli tu"]
};
export function ownIdeas(slug, lang) {
  return slug === "your-own-day" ? IDEAS[lang === "it" ? "it" : "en"] : null;
}