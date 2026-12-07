// Lunch on the full days: two ways to take the day. The choice the guest makes is written into the
// booking (in its message), so it reaches you with the request.
export const FULL_DAYS = ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene"];
const ASHORE = {
  en: { "ischia-and-procida": "A table ashore, on Ischia or Procida.", "capri": "A table on Capri during your hours ashore.", "amalfi-and-positano": "A table in Positano or Amalfi.", "sorrento": "A table in Sorrento.", "ventotene": "A table on Ventotene." },
  it: { "ischia-and-procida": "Un tavolo a terra, a Ischia o a Procida.", "capri": "Un tavolo a Capri durante le ore a terra.", "amalfi-and-positano": "Un tavolo a Positano o ad Amalfi.", "sorrento": "Un tavolo a Sorrento.", "ventotene": "Un tavolo a Ventotene." }
};
const ANCHOR = {
  en: { "capri": "Lunch served at anchor off Capri.", "amalfi-and-positano": "Lunch served at anchor along the coast.", "sorrento": "Lunch served at anchor along the peninsula." },
  it: { "capri": "Il pranzo servito alla boa davanti a Capri.", "amalfi-and-positano": "Il pranzo servito alla boa lungo la costiera.", "sorrento": "Il pranzo servito alla boa lungo la penisola." }
};
export function lunchOptions(slug, lang) {
  if (!FULL_DAYS.includes(slug)) return null;
  const it = lang === "it";
  return [
    { key: "onboard", title: it ? "Pranzo a bordo · incluso" : "Lunch on board · included",
      text: (ANCHOR[lang][slug] || (it ? "Il pranzo servito alla boa, tutta la giornata in mare." : "Lunch served at anchor, the whole day on the water.")) + (it ? " Sempre a base di pesce, con il pescato fresco del giorno; drink e vino inclusi, e una cantinetta di bordo per le richieste degli ospiti." : " Always fish, with the fresh catch of the day; drinks and wine included, and a small wine cellar on board for whatever guests ask for."),
      price: it ? "+ € 200 a barca sulla tariffa della giornata, IVA inclusa" : "+ €200 for the boat on the day rate, VAT included",
      line: "Lunch: on board, included (+€200)" },
    { key: "ashore", title: it ? "Sosta pranzo al ristorante" : "Lunch stop at a restaurant",
      text: (ASHORE[lang][slug] || (it ? "Un tavolo a terra lungo il percorso." : "A table ashore on the route.")) + (it ? " Il ristorante lo scegli tu, oppure te ne consigliamo uno noi; il conto è a carico degli ospiti." : " Choose your own restaurant, or let us suggest one; the bill is paid by guests."),
      price: it ? "Tariffa della giornata · conto del ristorante a parte" : "Day rate · restaurant bill separate",
      line: "Lunch: stop at a restaurant" }
  ];
}