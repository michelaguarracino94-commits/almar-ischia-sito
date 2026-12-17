# Testi delle pagine delle singole giornate, anteprima Orizzonte (17/12/2026).
# Sono i testi approvati da Michela, come online nell'anteprima acqua: la descrizione di Wix Bookings (inglese)
# e it.js (italiano), con le revisioni del 12 e del 16 dicembre (REWORK e ROUTE in experience-uscita-anteprima.js).
# Regola del 17/12: lo sbarco si fa sempre su richiesta e il costo del porto è a parte.
# I dati che mancano restano tra parentesi quadre.

ORDER = ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene",
         "ischia-half-day", "sant-angelo-and-ischia-ponte", "the-sunset", "dinner-in-procida", "your-own-day", "transfer"]

FULL = ORDER[:6]

# Pranzo a bordo e a terra (lunch.js), con il tavolo prenotato da noi (Michela, 16/12) e senza cifra (scelta del 12/12)
ANCHOR = {
    "it": {"capri": "Il pranzo servito alla boa davanti a Capri.", "amalfi-and-positano": "Il pranzo servito alla boa lungo la Costiera.",
           "sorrento": "Il pranzo servito alla boa lungo la penisola."},
    "en": {"capri": "Lunch served on board, moored off Capri.", "amalfi-and-positano": "Lunch served on board, moored along the coast.",
           "sorrento": "Lunch served on board, moored along the peninsula."},
}
ASHORE = {
    "it": {"ischia-and-procida": "Un tavolo a terra, a Ischia o a Procida.", "capri": "Un tavolo a Capri durante le ore a terra.",
           "amalfi-and-positano": "Un tavolo a Positano o ad Amalfi.", "sorrento": "Un tavolo a Sorrento.", "ventotene": "Un tavolo a Ventotene."},
    "en": {"ischia-and-procida": "A table ashore, on Ischia or Procida.", "capri": "A table on Capri during your hours ashore.",
           "amalfi-and-positano": "A table in Positano or Amalfi.", "sorrento": "A table in Sorrento.", "ventotene": "A table on Ventotene."},
}


def lunch(slug, lang):
    if slug not in FULL:
        return None
    if lang == "it":
        return [("Pranzo a bordo", (ANCHOR["it"].get(slug) or "Il pranzo servito alla boa, tutta la giornata in mare.") +
                 " Sempre a base di pesce, con il pescato fresco del giorno; drink e vino inclusi, e una cantinetta di bordo per le richieste degli ospiti.",
                 "a prezzo fisso"),
                ("Sosta pranzo al ristorante", (ASHORE["it"].get(slug) or "Un tavolo a terra lungo il percorso.") +
                 " Il ristorante lo scegli tu, oppure te ne consigliamo uno noi e ti prenotiamo il tavolo.",
                 "il conto del ristorante è vostro")]
    return [("Lunch on board", (ANCHOR["en"].get(slug) or "Lunch served on board, moored offshore, the whole day on the water.") +
             " Always fish, with the fresh catch of the day; drinks and wine included, and a small wine cellar on board for whatever guests ask for.",
             "at a fixed price"),
            ("Lunch stop at a restaurant", (ASHORE["en"].get(slug) or "A table ashore on the route.") +
             " Choose your own restaurant, or let us suggest one and book the table for you.",
             "the restaurant bill is yours")]


# kind: full / half / evening / own / transfer.  img: (id, estensione).  num: il numero della carta.
U = {
    "ischia-round-the-island": dict(
        kind="full", num=1, img=("8f142d1dfbd04bbc803ab701802b10ee", "jpg"),
        it=dict(name="Ischia, il giro dell’isola", tag="09:00–16:00 · quattro bagni", time="09:00–16:00", price="da € 1.500",
                lede="Tutta l’isola in una giornata, in senso antiorario, con le soste lunghe dal lato dove il mare è più calmo. Quattro bagni, il pranzo e il rientro prima che cali la luce.",
                body=[], route_k="La giornata, tappa per tappa",
                route=["Forio e la chiesa del Soccorso, poi Punta Imperatore con il faro", "Punta dello Schiavo, primo bagno",
                       "Sorgeto: l’acqua termale che esce dalla roccia, direttamente in mare",
                       "Cava Scura, poi Sant’Angelo; se vuoi, scendi a fare due passi nel borgo",
                       "I Maronti, la Scarrupata e la baia di San Pancrazio: bagno e aperitivo",
                       "Cartaromana e gli scogli di Sant’Anna, sotto il Castello Aragonese; le bollicine termali che salgono dal fondo",
                       "Il pranzo: a bordo, oppure a Cartaromana con vista sul Castello",
                       "Lacco Ameno e il Fungo, San Montano, e il rientro a Forio"],
                know=["L’ordine lo decide il vento: il lato ovest non è sempre quello calmo. Prima il mare, poi il programma."],
                no="tasse di sbarco e biglietti d’ingresso"),
        en=dict(name="Ischia, round the island", tag="09:00–16:00 · four swims", time="09:00–16:00", price="from € 1,500",
                lede="The whole island in one day, anticlockwise, with the long stops on whichever side the sea is calmest. Four swims, lunch, and home before the light goes.",
                body=[], route_k="The day, stop by stop",
                route=["Forio and the Soccorso church, then Punta Imperatore and its lighthouse", "Punta dello Schiavo, first swim",
                       "Sorgeto: hot spring water running out of the rock into the sea",
                       "Cava Scura, then Sant’Angelo; step ashore for a walk if you like",
                       "The Maronti, the Scarrupata and San Pancrazio bay: a swim and the aperitivo",
                       "Cartaromana and the Sant’Anna rocks below the Castello Aragonese; thermal bubbles rising from the seabed",
                       "Lunch: on board, or at Cartaromana facing the Castello",
                       "Lacco Ameno and the Fungo, San Montano, and back to Forio"],
                know=["The wind sets the order: the west side isn’t always the calm one. Sea first, plan second."],
                no="landing taxes and entrance fees")),
    "ischia-and-procida": dict(
        kind="full", num=2, img=("773b9d27570d455d9427e138182e0282", "jpg"),
        it=dict(name="Ischia e Procida", tag="due isole", time="[orari]", price="da € 1.700",
                lede="Due isole in una giornata: il giro completo di Ischia, poi la breve traversata fino a Procida, il giro dell’isola dal mare e un bagno davanti alla Corricella, con le case colorate a pochi metri.",
                body=[], route_k="La giornata, tappa per tappa",
                route=["Ischia, come nel giro dell’isola, con meno soste", "La traversata verso Procida", "Il giro di Procida dal mare",
                       "Bagno davanti alla Corricella", "Se vuoi, scendi alla Corricella per un giro nel borgo"],
                know=[], no="tasse di sbarco, ormeggio a Procida, biglietti d’ingresso"),
        en=dict(name="Ischia and Procida", tag="two islands", time="[hours]", price="from € 1,700",
                lede="Two islands in one day: the full round of Ischia, then the short crossing to Procida, round the island by sea, and a swim off the Corricella with the coloured houses a few strokes away.",
                body=[], route_k="The day, stop by stop",
                route=["Ischia, as on the round-the-island day, with fewer stops", "The crossing to Procida", "Round Procida by sea",
                       "A swim off the Corricella", "Step ashore at the Corricella for a walk if you like"],
                know=[], no="landing taxes, mooring fees in Procida, entrance fees")),
    "capri": dict(
        kind="full", num=3, img=("ab686b83b7f5433f8c888082783a00ed", "jpeg"),
        it=dict(name="Capri", tag="08:30–17:30 · tre ore a terra", time="08:30–17:30", price="da € 1.950",
                lede="Mare aperto all’andata e al ritorno, i Faraglioni visti dal basso e tre ore sull’isola mentre ti aspettiamo alla boa.",
                body=[], route_k="La giornata, tappa per tappa",
                route=["La traversata da Ischia", "I Faraglioni; si passa sotto l’arco del Faraglione di Mezzo",
                       "Le grotte lungo la costa: la Grotta Bianca, la Grotta Verde",
                       "Tre ore sull’isola: sbarco a Marina Piccola, la Piazzetta, il pranzo", "Il bagno prima del rientro"],
                know=["Alla Grotta Azzurra si entra solo con le barche a remi che aspettano davanti all’ingresso: il biglietto non è compreso."],
                no="tassa di sbarco a Capri e ormeggi a terra, funicolare, biglietti d’ingresso"),
        en=dict(name="Capri", tag="08:30–17:30 · three hours ashore", time="08:30–17:30", price="from € 1,950",
                lede="Open water each way, the Faraglioni seen from below, and three hours on the island while we wait for you moored offshore.",
                body=[], route_k="The day, stop by stop",
                route=["The crossing from Ischia", "The Faraglioni; through the arch of the middle stack",
                       "The sea caves along the coast: the Grotta Bianca, the Grotta Verde",
                       "Three hours on the island: ashore at Marina Piccola, the Piazzetta, lunch", "A last swim before heading home"],
                know=["The Blue Grotto is entered only on the rowing boats waiting at the mouth: the ticket isn’t included."],
                no="Capri landing tax and mooring fees ashore, the funicular, entrance fees")),
    "amalfi-and-positano": dict(
        kind="full", num=4, img=("850812dd077e42309af45a6321c138a7", "jpg"),
        it=dict(name="Amalfi e Positano", tag="08:30–17:30 · la Costiera Amalfitana", time="08:30–17:30", price="da € 2.300",
                lede="La più lunga: il Golfo alle prime luci, poi la Costiera vista come va vista, dal mare. I bagni lungo la costa e al largo di Amalfi e Positano, il fiordo di Furore al ritorno.",
                body=["Se vuoi del tempo libero ad Amalfi o a Positano, lo sbarco si fa su richiesta: il costo del porto è a parte."],
                route_k="La giornata, tappa per tappa",
                route=["La traversata del Golfo", "Positano dal mare, le case una sopra l’altra fino alla montagna", "I bagni lungo la Costiera",
                       "Amalfi, con il campanile del Duomo visto dall’acqua", "Il fiordo di Furore, al ritorno"],
                know=[], no="sbarchi e ormeggi a terra, ingresso alla Grotta dello Smeraldo"),
        en=dict(name="Amalfi and Positano", tag="08:30–17:30 · the Amalfi Coast", time="08:30–17:30", price="from € 2,300",
                lede="The long one: across the gulf at first light, then the coast seen the way it was meant to be seen. Swims along the coast and off Amalfi and Positano, and the Furore fjord on the way back.",
                body=["If you’d like time ashore in Amalfi or Positano, going ashore is on request: the harbour fee is extra."],
                route_k="The day, stop by stop",
                route=["Across the gulf", "Positano from the sea, houses stacked up to the mountain", "Swims along the coast",
                       "Amalfi, the cathedral bell tower seen from the water", "The Furore fjord, on the way back"],
                know=[], no="landing and mooring fees ashore, the Grotta dello Smeraldo entrance")),
    "sorrento": dict(
        kind="full", num=5, img=("ab9970f22e1c45d785bcc3bda08a5b4a", "jpg"),
        it=dict(name="Sorrento", tag="la penisola sorrentina", time="[orari]", price="[prezzo]",
                lede="Attraverso il Golfo fino alla penisola sorrentina: il paese sulle falesie visto dal mare, i bagni nelle calette lungo la costa, poi il tempo a terra a Sorrento.",
                body=["[Percorso, orari e soste bagno — da confermare]"], route_k="", route=[], know=[],
                no="sbarco e ormeggio a Sorrento, biglietti d’ingresso"),
        en=dict(name="Sorrento", tag="the Sorrento peninsula", time="[hours]", price="[price]",
                lede="Across the gulf to the Sorrento peninsula: the town on its cliffs seen from the water, swims in the coves along the coast, then time ashore in Sorrento.",
                body=["[Route, times and swim stops — to confirm]"], route_k="", route=[], know=[],
                no="landing and mooring fees in Sorrento, entrance fees")),
    "ventotene": dict(
        kind="full", num=6, img=("d641550de0364b57ac289f0ba57c8fee", "jpg"),
        it=dict(name="Ventotene", tag="le isole Pontine", time="[orari]", price="da € 2.300",
                lede="In mare aperto fino a Ventotene, nelle isole Pontine: un’isola piccola, il porto romano scavato nella roccia e, di fronte, Santo Stefano. Bagno nelle calette della costa. Una lunga navigata all’andata e al ritorno.",
                body=["[Orari e tempo a terra — da confermare]"], route_k="", route=[], know=[],
                no="sbarco e ormeggio a Ventotene, biglietti d’ingresso"),
        en=dict(name="Ventotene", tag="the Pontine Islands", time="[hours]", price="from € 2,300",
                lede="Across open water to Ventotene, in the Pontine Islands: a small island, the Roman harbour cut into the rock and, across the water, Santo Stefano. A swim in the coves along the coast. A long run out and back.",
                body=["[Times and time ashore — to confirm]"], route_k="", route=[], know=[],
                no="landing and mooring fees in Ventotene, entrance fees")),
    "ischia-half-day": dict(
        kind="half", num=7, img=("0d5838a374234dc6a0ec09842c5f9e18", "jpg"),
        it=dict(name="Ischia, mezza giornata", tag="14:00–17:30 o 09:30–13:00 · due bagni", time="14:00–17:30 o 09:30–13:00", price="[prezzo]",
                lede="Il giro completo dell’isola, come nella giornata intera, con meno soste: due bagni invece di quattro. Abbastanza breve da stare intorno a un pranzo a terra.",
                body=[], route_k="Il percorso",
                route=["Forio, la chiesa del Soccorso", "Punta Imperatore e il faro", "Sorgeto, l’acqua termale in mare", "Sant’Angelo", "I Maronti",
                       "Il Castello Aragonese e Ischia Ponte", "Cartaromana e gli scogli di Sant’Anna", "Lacco Ameno e il Fungo", "San Montano"],
                know=[], no="tasse di sbarco, biglietti d’ingresso e tutto ciò che si mangia a terra"),
        en=dict(name="Ischia, half day", tag="14:00–17:30 or 09:30–13:00 · two swims", time="14:00–17:30 or 09:30–13:00", price="[price]",
                lede="The full round of the island, as on the full day, with fewer stops: two swims instead of four. Short enough to fit around lunch ashore.",
                body=[], route_k="The route",
                route=["Forio, the Soccorso church", "Punta Imperatore and its lighthouse", "Sorgeto, hot springs in the sea", "Sant’Angelo", "The Maronti",
                       "The Castello Aragonese and Ischia Ponte", "Cartaromana and the Sant’Anna rocks", "Lacco Ameno and the Fungo", "San Montano"],
                know=[], no="landing taxes, entrance fees and anything eaten ashore")),
    "sant-angelo-and-ischia-ponte": dict(
        kind="half", num=8, img=("d11d0ff45f0a489a855cbd57091ef05d", "jpg"),
        it=dict(name="Sant’Angelo e Ischia Ponte", tag="aprile, maggio, ottobre, novembre", time="[orari] · aprile, maggio, ottobre e novembre", price="[prezzo]",
                lede="Una mezza giornata per i mesi più tranquilli. Il giro dell’isola via mare, con due soste a terra e un’ora di tempo libero in ciascuna: Sant’Angelo, il borgo di pescatori sulla costa sud, e Ischia Ponte, ai piedi del Castello Aragonese.",
                body=[], route_k="", route=[], know=[], no="biglietti d’ingresso e tutto ciò che si mangia a terra"),
        en=dict(name="Sant’Angelo and Ischia Ponte", tag="April, May, October, November", time="[hours] · April, May, October and November", price="[price]",
                lede="A half day for the quieter months. Round the island by sea, with two stops ashore and an hour of free time at each: Sant’Angelo, the fishing village on the south coast, and Ischia Ponte, below the Castello Aragonese.",
                body=[], route_k="", route=[], know=[], no="entrance fees and anything eaten ashore")),
    "the-sunset": dict(
        kind="evening", num=9, img=("43647a4de23240c3b017f296c236158b", "jpg"),
        it=dict(name="Il tramonto", tag="3 ore · partenza alle 18:30", time="dalle 18:30, tre ore", price="da € 400",
                lede="Forio guarda a ovest, ed è tutto il senso di questa uscita. Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore, l’aperitivo alla boa, poi il rientro con l’isola accesa alle spalle.",
                body=[], route_k="", route=[], know=[], no="cena a terra"),
        en=dict(name="The sunset", tag="3 hours · out at 18:30", time="from 18:30, three hours", price="from € 400",
                lede="Forio faces west, which is the whole reason for this one. A cove to ourselves while the sun goes down behind Punta Imperatore, an aperitivo on board offshore, then home with the island lit up behind us.",
                body=[], route_k="", route=[], know=[], no="dinner ashore")),
    "dinner-in-procida": dict(
        kind="evening", num=10, img=("f39747b0e36c4b2c9321e21a19ce9efc", "jpg"), extra_in=True,
        it=dict(name="Cena a Procida", tag="partenza alle 18:30 · sera", time="dalle 18:30, rientro entro le 23:00", price="da € 500",
                lede="Fino a Procida, ed entrata alla Corricella all’imbrunire, il porticciolo più bello del Golfo. Restiamo alla boa mentre ceni, poi rientriamo con le luci alle spalle.",
                body=["L’attesa a Procida è compresa nella tariffa. Rientro a fine cena, entro le 23:00; ore in più su richiesta."],
                route_k="", route=[], know=[], no="cena, ormeggio a Procida",
                extra=["Attesa a Procida", "Coperte per il ritorno"]),
        en=dict(name="Dinner in Procida", tag="out at 18:30 · evening", time="from 18:30, back by 23:00", price="from € 500",
                lede="Across to Procida and into the Corricella at dusk, the best-looking harbour in the gulf. We wait moored offshore while you eat, then run home with the lights behind us.",
                body=["The waiting time in Procida is part of the rate. Back when dinner is over, by 23:00; extra hours on request."],
                route_k="", route=[], know=[], no="dinner, mooring fees in Procida",
                extra=["Waiting time in Procida", "Blankets for the return"])),
    "your-own-day": dict(
        kind="own", num=None, img=("1e09839c21c24aacb6ff6c811724af08", "jpg"),
        it=dict(name="La tua giornata", tag="su misura · feste, sorprese, shooting", time="su misura", price="su richiesta",
                lede="Una giornata costruita intorno a te: un percorso diverso, una giornata più lunga, un tavolo nel ristorante che scegli tu, oppure qualcosa da festeggiare.",
                body=["<strong>Su richiesta:</strong> una festa o una sorpresa a bordo, per un compleanno o un anniversario; una torta preparata per l’occasione; uno shooting a bordo con un fotografo professionista; un pranzo speciale, anche sushi.",
                      "Raccontaci cosa hai in mente e costruiamo la giornata insieme. Mandaci la data o qualche data possibile, quanti siete e il tuo hotel, e cosa vorresti vedere, mangiare o festeggiare."],
                route_k="", route=[], know=[], no=""),
        en=dict(name="Your own day", tag="made to measure · celebrations, surprises, photo shoots", time="made to measure", price="on request",
                lede="A day built around you: a different route, a longer day, a table at the restaurant you choose, or something to celebrate.",
                body=["<strong>On request:</strong> a celebration or a surprise on board, for a birthday or an anniversary; a cake made for the day; a photo shoot on board with a professional photographer; a special lunch, sushi included.",
                      "Tell us what you have in mind and we put the day together with you. Send us the date or a few dates, how many of you and your hotel, and what you’d like to see, eat or celebrate."],
                route_k="", route=[], know=[], no="")),
    "transfer": dict(
        kind="transfer", num=None, img=("d24e450af0504fc099bf12cf93681d4f", "jpg"),
        it=dict(name="Transfer", tag="privati, nei due sensi · giorno e notte", time="24 ore su 24", price="preventivo su richiesta",
                lede="Transfer privati tra Forio, o il pontile del tuo hotel, e i porti del Golfo, nei due sensi, con i bagagli a bordo.",
                body=["Disponibili 24 ore su 24. Il preventivo si chiede su WhatsApp: scrivici data, orario, da dove a dove e quanti siete."],
                route_k="Le destinazioni",
                route=["Napoli · Molo Beverello o Mergellina, per voli e treni", "Procida", "Capri", "Sorrento", "Positano", "Amalfi"],
                know=["[Tempi di traversata — da confermare]"], no=""),
        en=dict(name="Transfers", tag="private, both ways · day and night", time="24 hours a day", price="quote on request",
                lede="Private transfers between Forio, or your hotel’s jetty, and the harbours of the Gulf, in either direction, with your luggage on board.",
                body=["Available 24 hours a day. Quotes are arranged on WhatsApp: send us the date, the time, from where to where and how many of you."],
                route_k="Destinations",
                route=["Naples · Molo Beverello or Mergellina, for flights and trains", "Procida", "Capri", "Sorrento", "Positano", "Amalfi"],
                know=["[Crossing times — to confirm]"], no="")),
}

# Etichette comuni
LB = {
    "it": dict(full="Giornata intera", half="Mezza giornata", evening="Sera", own="Su misura", transfer="Transfer",
               back="La carta", next="La prossima", time="Orari", board="Imbarco", boardV="Marina di Forio o il pontile del tuo hotel",
               guests="A bordo", guestsV="Fino a 10 ospiti, un solo gruppo", price="Prezzo",
               priceN="la barca intera, IVA inclusa, in bassa stagione (aprile, maggio, ottobre, novembre)",
               lunch_k="Il pranzo", lunch_h="Scegli <i>tu</i>", incl_k="Sempre a bordo", incl_h="Compreso <i>nel prezzo</i>", no="Non incluso",
               know_k="Da sapere", land="Lo sbarco si può sempre chiedere: il costo del porto è a parte.",
               rq_k="La richiesta", rq_h="Richiedi <i>questa giornata</i>", tr_h="Chiedi <i>il preventivo</i>",
               own_h="Raccontaci <i>la tua giornata</i>", crumb="Le giornate"),
    "en": dict(full="Full day", half="Half day", evening="Evening", own="Made to measure", transfer="Transfers",
               back="The menu", next="Next", time="Hours", board="Boarding", boardV="Marina di Forio or your hotel’s jetty",
               guests="On board", guestsV="Up to 10 guests, one party", price="Price",
               priceN="the whole boat, VAT included, in low season (April, May, October, November)",
               lunch_k="Lunch", lunch_h="Your <i>choice</i>", incl_k="Always on board", incl_h="Included <i>in the price</i>", no="Not included",
               know_k="Good to know", land="You can always ask to go ashore: the harbour fee is extra.",
               rq_k="Your request", rq_h="Request <i>this day</i>", tr_h="Ask for <i>a quote</i>",
               own_h="Tell us <i>about your day</i>", crumb="Days at sea"),
}
