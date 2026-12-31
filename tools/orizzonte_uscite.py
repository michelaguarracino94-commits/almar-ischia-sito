# Testi delle pagine delle singole giornate, anteprima Orizzonte (17/12/2026).
# Sono i testi approvati da Michela, come online nell'anteprima acqua: la descrizione di Wix Bookings (inglese)
# e it.js (italiano), con le revisioni del 12 e del 16 dicembre (REWORK e ROUTE in experience-uscita-anteprima.js).
# Regola del 17/12: lo sbarco si fa sempre su richiesta e il costo del porto è a parte.
# I dati che mancano restano tra parentesi quadre.

ORDER = ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene",
         "ischia-half-day", "sant-angelo-and-ischia-ponte", "the-sunset", "dinner-in-procida", "americas-cup", "your-stay-at-sea", "your-own-day", "transfer"]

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
                 " Con il pescato fresco del giorno, o con un menù diverso se preferisci; drink e vino inclusi, e una cantinetta di bordo per le richieste degli ospiti.",
                 "a prezzo fisso"),
                ("Sosta pranzo al ristorante", (ASHORE["it"].get(slug) or "Un tavolo a terra lungo il percorso.") +
                 " Il ristorante lo scegli tu, oppure te ne consigliamo uno noi e ti prenotiamo il tavolo.",
                 "il conto del ristorante è vostro")]
    return [("Lunch on board", (ANCHOR["en"].get(slug) or "Lunch served on board, moored offshore, the whole day on the water.") +
             " With the fresh catch of the day, or a different menu if you prefer; drinks and wine included, and a small wine cellar on board for whatever guests ask for.",
             "at a fixed price"),
            ("Lunch stop at a restaurant", (ASHORE["en"].get(slug) or "A table ashore on the route.") +
             " Choose your own restaurant, or let us suggest one and book the table for you.",
             "the restaurant bill is yours")]


# kind: full / half / evening / own / transfer.  img: (id, estensione).  num: il numero della carta.
U = {
    "ischia-round-the-island": dict(
        kind="full", num=1, img=("8f142d1dfbd04bbc803ab701802b10ee", "jpg"),
        it=dict(name="Ischia, il giro dell’isola", tag="il giro completo", time="partenza circa alle 09:30 · circa 7 ore", price="da € 1.500",
                lede="Tutta l’isola in una giornata, in senso antiorario, con le soste lunghe dal lato dove il mare è più calmo. Le soste per il bagno, il pranzo e il rientro prima che cali la luce.",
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
        en=dict(name="Ischia, round the island", tag="the full round", time="out around 09:30 · about 7 hours", price="from € 1,500",
                lede="The whole island in one day, anticlockwise, with the long stops on whichever side the sea is calmest. Swim stops, lunch, and home before the light goes.",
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
        it=dict(name="Ischia e Procida", tag="due isole", time="partenza circa alle 09:30 · circa 7 ore", price="da € 1.700",
                lede="Due isole in una giornata: il giro completo di Ischia, poi la breve traversata fino a Procida, il giro dell’isola dal mare e un bagno davanti alla Corricella, con le case colorate a pochi metri.",
                body=[], route_k="La giornata, tappa per tappa",
                route=["Ischia, come nel giro dell’isola, con meno soste", "La traversata verso Procida", "Il giro di Procida dal mare",
                       "Bagno davanti alla Corricella", "Se vuoi, scendi alla Corricella per un giro nel borgo"],
                know=[], no="tasse di sbarco, ormeggio a Procida, biglietti d’ingresso"),
        en=dict(name="Ischia and Procida", tag="two islands", time="out around 09:30 · about 7 hours", price="from € 1,700",
                lede="Two islands in one day: the full round of Ischia, then the short crossing to Procida, round the island by sea, and a swim off the Corricella with the coloured houses a few strokes away.",
                body=[], route_k="The day, stop by stop",
                route=["Ischia, as on the round-the-island day, with fewer stops", "The crossing to Procida", "Round Procida by sea",
                       "A swim off the Corricella", "Step ashore at the Corricella for a walk if you like"],
                know=[], no="landing taxes, mooring fees in Procida, entrance fees")),
    "capri": dict(
        kind="full", num=3, img=("ab686b83b7f5433f8c888082783a00ed", "jpeg"),
        it=dict(name="Capri", tag="il tempo a terra", time="partenza circa alle 09:30 · circa 7 ore", price="da € 1.950",
                lede="Mare aperto all’andata e al ritorno, i Faraglioni visti dal basso e il tempo sull’isola mentre ti aspettiamo alla boa.",
                body=[], route_k="La giornata, tappa per tappa",
                route=["La traversata da Ischia", "I Faraglioni; si passa sotto l’arco del Faraglione di Mezzo",
                       "Le grotte lungo la costa: la Grotta Bianca, la Grotta Verde",
                       "Il tempo sull’isola: sbarco a Marina Piccola, la Piazzetta, il pranzo", "Il bagno prima del rientro"],
                know=["Alla Grotta Azzurra si entra solo con le barche a remi che aspettano davanti all’ingresso: il biglietto non è compreso."],
                no="tassa di sbarco a Capri e ormeggi a terra, funicolare, biglietti d’ingresso"),
        en=dict(name="Capri", tag="time ashore", time="out around 09:30 · about 7 hours", price="from € 1,950",
                lede="Open water each way, the Faraglioni seen from below, and time on the island while we wait for you moored offshore.",
                body=[], route_k="The day, stop by stop",
                route=["The crossing from Ischia", "The Faraglioni; through the arch of the middle stack",
                       "The sea caves along the coast: the Grotta Bianca, the Grotta Verde",
                       "Time on the island: ashore at Marina Piccola, the Piazzetta, lunch", "A last swim before heading home"],
                know=["The Blue Grotto is entered only on the rowing boats waiting at the mouth: the ticket isn’t included."],
                no="Capri landing tax and mooring fees ashore, the funicular, entrance fees")),
    "amalfi-and-positano": dict(
        kind="full", num=4, img=("850812dd077e42309af45a6321c138a7", "jpg"),
        it=dict(name="Amalfi e Positano", tag="la Costiera Amalfitana", time="partenza circa alle 09:30 · circa 7 ore", price="da € 2.300",
                lede="La più lunga: il Golfo alle prime luci, poi la Costiera vista come va vista, dal mare. I bagni lungo la costa e al largo di Amalfi e Positano, il fiordo di Furore al ritorno.",
                body=["Se vuoi del tempo libero ad Amalfi o a Positano, lo sbarco si fa su richiesta: il costo del porto è a parte."],
                route_k="La giornata, tappa per tappa",
                route=["La traversata del Golfo", "Positano dal mare, le case una sopra l’altra fino alla montagna", "I bagni lungo la Costiera",
                       "Amalfi, con il campanile del Duomo visto dall’acqua", "Il fiordo di Furore, al ritorno"],
                know=[], no="sbarchi e ormeggi a terra, ingresso alla Grotta dello Smeraldo"),
        en=dict(name="Amalfi and Positano", tag="the Amalfi Coast", time="out around 09:30 · about 7 hours", price="from € 2,300",
                lede="The long one: across the Gulf at first light, then the coast seen the way it was meant to be seen. Swims along the coast and off Amalfi and Positano, and the Furore fjord on the way back.",
                body=["If you’d like time ashore in Amalfi or Positano, going ashore is on request: the harbour fee is extra."],
                route_k="The day, stop by stop",
                route=["Across the Gulf", "Positano from the sea, houses stacked up to the mountain", "Swims along the coast",
                       "Amalfi, the cathedral bell tower seen from the water", "The Furore fjord, on the way back"],
                know=[], no="landing and mooring fees ashore, the Grotta dello Smeraldo entrance")),
    "sorrento": dict(
        kind="full", num=5, img=("ab9970f22e1c45d785bcc3bda08a5b4a", "jpg"),
        it=dict(name="Sorrento", tag="la penisola sorrentina", time="partenza circa alle 09:30 · circa 7 ore", price="[prezzo]",
                lede="Attraverso il Golfo fino alla penisola sorrentina: il paese sulle falesie visto dal mare, i bagni nelle calette lungo la costa, poi il tempo a terra a Sorrento.",
                body=["[Percorso, orari e soste bagno — da confermare]"], route_k="", route=[], know=[],
                no="sbarco e ormeggio a Sorrento, biglietti d’ingresso"),
        en=dict(name="Sorrento", tag="the Sorrento peninsula", time="out around 09:30 · about 7 hours", price="[price]",
                lede="Across the Gulf to the Sorrento peninsula: the town on its cliffs seen from the water, swims in the coves along the coast, then time ashore in Sorrento.",
                body=["[Route, times and swim stops — to confirm]"], route_k="", route=[], know=[],
                no="landing and mooring fees in Sorrento, entrance fees")),
    "ventotene": dict(
        kind="full", num=6, img=("d641550de0364b57ac289f0ba57c8fee", "jpg"),
        it=dict(name="Ventotene", tag="le isole Pontine", time="partenza circa alle 09:30 · circa 7 ore", price="da € 2.300",
                lede="In mare aperto fino a Ventotene, nelle isole Pontine: un’isola piccola, il porto romano scavato nella roccia e, di fronte, Santo Stefano. Bagno nelle calette della costa. Una lunga navigata all’andata e al ritorno.",
                body=["[Orari e tempo a terra — da confermare]"], route_k="", route=[], know=[],
                no="sbarco e ormeggio a Ventotene, biglietti d’ingresso"),
        en=dict(name="Ventotene", tag="the Pontine Islands", time="out around 09:30 · about 7 hours", price="from € 2,300",
                lede="Across open water to Ventotene, in the Pontine Islands: a small island, the Roman harbour cut into the rock and, across the water, Santo Stefano. A swim in the coves along the coast. A long run out and back.",
                body=["[Times and time ashore — to confirm]"], route_k="", route=[], know=[],
                no="landing and mooring fees in Ventotene, entrance fees")),
    "ischia-half-day": dict(
        kind="half", num=7, img=("0d5838a374234dc6a0ec09842c5f9e18", "jpg"),
        it=dict(name="Ischia, mezza giornata", tag="09:30–13:00 o 13:30–17:00", time="09:30–13:00 o 13:30–17:00", price="[prezzo]",
                lede="Il giro completo dell’isola, come nella giornata intera, con meno soste. Abbastanza breve da stare intorno a un pranzo a terra.",
                body=[], route_k="Il percorso",
                route=["Forio, la chiesa del Soccorso", "Punta Imperatore e il faro", "Sorgeto, l’acqua termale in mare", "Sant’Angelo", "I Maronti",
                       "Il Castello Aragonese e Ischia Ponte", "Cartaromana e gli scogli di Sant’Anna", "Lacco Ameno e il Fungo", "San Montano"],
                know=[], no="tasse di sbarco, biglietti d’ingresso e tutto ciò che si mangia a terra"),
        en=dict(name="Ischia, half day", tag="09:30–13:00 or 13:30–17:00", time="09:30–13:00 or 13:30–17:00", price="[price]",
                lede="The full round of the island, as on the full day, with fewer stops. Short enough to fit around lunch ashore.",
                body=[], route_k="The route",
                route=["Forio, the Soccorso church", "Punta Imperatore and its lighthouse", "Sorgeto, hot springs in the sea", "Sant’Angelo", "The Maronti",
                       "The Castello Aragonese and Ischia Ponte", "Cartaromana and the Sant’Anna rocks", "Lacco Ameno and the Fungo", "San Montano"],
                know=[], no="landing taxes, entrance fees and anything eaten ashore")),
    "sant-angelo-and-ischia-ponte": dict(
        kind="half", num=8, img=("d11d0ff45f0a489a855cbd57091ef05d", "jpg"),
        it=dict(name="Sant’Angelo e Ischia Ponte", tag="aprile, maggio, ottobre, novembre", time="09:30–13:00 o 13:30–17:00 · aprile, maggio, ottobre e novembre", price="[prezzo]",
                lede="Una mezza giornata per i mesi più tranquilli. Il giro dell’isola via mare, con due soste a terra e un’ora di tempo libero in ciascuna: Sant’Angelo, il borgo di pescatori sulla costa sud, e Ischia Ponte, ai piedi del Castello Aragonese.",
                body=[], route_k="", route=[], know=[], no="biglietti d’ingresso e tutto ciò che si mangia a terra"),
        en=dict(name="Sant’Angelo and Ischia Ponte", tag="April, May, October, November", time="09:30–13:00 or 13:30–17:00 · April, May, October and November", price="[price]",
                lede="A half day for the quieter months. Round the island by sea, with two stops ashore and an hour of free time at each: Sant’Angelo, the fishing village on the south coast, and Ischia Ponte, below the Castello Aragonese.",
                body=[], route_k="", route=[], know=[], no="entrance fees and anything eaten ashore")),
    "the-sunset": dict(
        kind="evening", num=9, img=("43647a4de23240c3b017f296c236158b", "jpg"),
        it=dict(name="Il tramonto", tag="18:00–21:30", time="partenza alle 18:00, rientro alle 21:30", price="da € 400",
                lede="Forio guarda a ovest, ed è tutto il senso di questa uscita. Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore, l’aperitivo alla boa, poi il rientro con l’isola accesa alle spalle.",
                body=[], route_k="", route=[], know=[], no="cena a terra"),
        en=dict(name="The sunset", tag="18:00–21:30", time="out at 18:00, back at 21:30", price="from € 400",
                lede="Forio faces west, which is the whole reason for this one. A cove to ourselves while the sun goes down behind Punta Imperatore, an aperitivo on board offshore, then home with the island lit up behind us.",
                body=[], route_k="", route=[], know=[], no="dinner ashore")),
    "dinner-in-procida": dict(
        kind="evening", num=10, img=("f39747b0e36c4b2c9321e21a19ce9efc", "jpg"), extra_in=True,
        it=dict(name="Cena a Procida", tag="partenza alle 18:30 · sera", time="dalle 18:30, rientro entro le 23:00", price="da € 500",
                lede="Fino a Procida, per entrare all’imbrunire alla Corricella, il porticciolo più bello del Golfo. Restiamo alla boa mentre ceni, poi rientriamo con le luci alle spalle.",
                body=["L’attesa a Procida è compresa nella tariffa. Rientro a fine cena, entro le 23:00; ore in più su richiesta."],
                route_k="", route=[], know=[], no="cena, ormeggio a Procida",
                extra=["Attesa a Procida", "Coperte per il ritorno"]),
        en=dict(name="Dinner in Procida", tag="out at 18:30 · evening", time="from 18:30, back by 23:00", price="from € 500",
                lede="Across to Procida and into the Corricella at dusk, the best-looking harbour in the Gulf. We wait moored offshore while you eat, then run home with the lights behind us.",
                body=["The waiting time in Procida is part of the rate. Back when dinner is over, by 23:00; extra hours on request."],
                route_k="", route=[], know=[], no="dinner, mooring fees in Procida",
                extra=["Waiting time in Procida", "Blankets for the return"])),
    "americas-cup": dict(
        kind="special", num=None, img=("b05e219db1ea45c98ace220301675535", "jpeg"),
        it=dict(name="America’s Cup, Napoli 2027", tag="uscita speciale · maggio–luglio 2027", time="i giorni di regata, da maggio a luglio 2027", price="[tariffa]",
                btn="Richiedi una giornata di regata",
                lede="Per la prima volta l’America’s Cup si corre in Italia: la 38ª edizione, nel Golfo di Napoli, da maggio a luglio 2027. Da Forio, il campo di regata è dall’altra parte del Golfo.",
                body=["Le barche sono AC75: monoscafi che volano sull’acqua sui foil. Prima gli sfidanti si affrontano nella Louis Vuitton Cup; chi vince sfida il detentore, Emirates Team New Zealand, nel Match. Si regata davanti al lungomare di Napoli, sotto il Vesuvio.",
                      "<strong>Dal mare:</strong> una giornata di regata a bordo, da Marina di Forio o dal pontile del tuo hotel fino all’area spettatori, e ritorno. <strong>Da terra:</strong> un transfer privato per Napoli e ritorno, per seguire le regate dal lungomare e dal Race Village. Su richiesta organizziamo anche l’hotel a Ischia, così l’isola diventa la tua base per la Coppa.",
                      "Dicci che giorno vorresti e quanti siete: il resto lo organizziamo intorno al programma delle regate."],
                route_k="Le date",
                route=["22–23 maggio · Louis Vuitton Cup, regate di flotta d’apertura", "26 maggio – 11 giugno · Louis Vuitton Cup, tre round robin tra gli sfidanti",
                       "16–20 giugno · Louis Vuitton Cup, semifinali", "Dal 26 giugno · Louis Vuitton Cup, finale: vince chi arriva a sette",
                       "Dal 10 luglio · America’s Cup Match: Emirates Team New Zealand contro lo sfidante vincitore, vince chi arriva a sette"],
                no="",
                know=["Gli ultimi giorni di regata dipendono dai risultati e dal meteo. Calendario ufficiale su americascup.com.",
                      "Alle regate preliminari di settembre 2026 a Napoli, le barche che seguivano dal mare dovevano registrarsi prima con il sistema Watch on Water degli organizzatori e restare nelle zone riservate agli spettatori. [Regole 2027, da confermare]",
                      "[Tariffa e tempi di traversata, da confermare]"]),
        en=dict(name="America’s Cup, Naples 2027", tag="special outing · May–July 2027", time="race days, May to July 2027", price="[rate]",
                btn="Request a race day",
                lede="For the first time the America’s Cup is sailed in Italy: the 38th edition, in the Gulf of Naples, from May to July 2027. From Forio, the race course is just across the Gulf.",
                body=["The boats are AC75s: foiling monohulls that lift out of the water. The challengers first race each other in the Louis Vuitton Cup; the winner then meets the holder, Emirates Team New Zealand, in the Match. The races are sailed off the Naples waterfront, below Vesuvius.",
                      "<strong>From the water:</strong> a race day on board, from Marina di Forio or your hotel’s jetty to the spectator area and back. <strong>From land:</strong> a private transfer to Naples and back, to follow the races from the waterfront and the Race Village. On request we also arrange your hotel on Ischia, so the island is your base for the Cup.",
                      "Tell us which day you’d like and how many of you there are: we plan the rest around the race programme."],
                route_k="The dates",
                route=["22–23 May · Louis Vuitton Cup, opening fleet races", "26 May – 11 June · Louis Vuitton Cup, three round robins between the challengers",
                       "16–20 June · Louis Vuitton Cup, semifinals", "From 26 June · Louis Vuitton Cup, final: first to seven wins",
                       "From 10 July · America’s Cup Match: Emirates Team New Zealand against the winning challenger, first to seven"],
                no="",
                know=["The last race days depend on results and weather. Official calendar on americascup.com.",
                      "At the September 2026 preliminary regattas in Naples, boats watching from the water had to register in advance with the organisers’ Watch on Water system and keep to the spectator zones. [2027 rules, to confirm]",
                      "[Day rate and crossing times, to confirm]"])),
    "your-stay-at-sea": dict(
        kind="multi", num=None, img=("e1247ae16a384710943d9860cce85467", "jpg"),
        it=dict(name="Il tuo soggiorno in mare", tag="più giorni · su misura", time="giorno per giorno, su misura", price="[prezzo]",
                btn="Richiedi il tuo soggiorno in mare",
                lede="Per chi resta qualche giorno a Ischia e vuole vivere l’isola dal mare.",
                body=["Ogni giorno un’uscita diversa: il giro dell’isola, Capri, un tramonto con cena a Procida. Il programma lo costruiamo con te, giorno per giorno, seguendo il vento e i tuoi impegni a terra.",
                      "Ogni mattina ti veniamo a prendere al pontile del tuo hotel o a Marina di Forio, con la stessa barca e le stesse persone. Che, dal secondo giorno, sanno già dove ti piace fare il bagno, a che ora pranzare e cosa tenere in fresco per te."],
                route_k="", route=[], no="",
                know=["Scegli tu quanti giorni, senza un minimo.", "Un prezzo più vantaggioso rispetto alle giornate singole.", "[Prezzo o sconto, se volete indicarlo]"]),
        en=dict(name="Your stay at sea", tag="several days · made to measure", time="day by day, made to measure", price="[price]",
                btn="Request your stay at sea",
                lede="For guests staying a few days on Ischia who want to see the island from the sea.",
                body=["A different outing every day: around the island, Capri, a sunset and dinner on Procida. We build the programme with you, day by day, around the wind and your plans ashore.",
                      "Every morning we collect you at your hotel’s jetty or in Marina di Forio, with the same boat and the same people. Who, by the second day, already know where you like to swim, when you like to have lunch and what to keep chilled for you."],
                route_k="", route=[], no="",
                know=["You choose how many days, no minimum.", "A better rate than booking single days.", "[Price or discount, if you want to show it]"])),
    "your-own-day": dict(
        kind="own", num=None, img=("1e09839c21c24aacb6ff6c811724af08", "jpg"),
        it=dict(name="La tua giornata", tag="su misura · feste, sorprese, shooting", time="su misura", price="su richiesta",
                lede="Tu ci dici come la immagini, noi ci occupiamo di ogni dettaglio: il percorso, gli orari, il pranzo, la festa.",
                body=["<strong>Su richiesta:</strong> una festa o una sorpresa a bordo, per un compleanno o un anniversario; una torta preparata per l’occasione; uno shooting a bordo con un fotografo professionista; un pranzo speciale, anche sushi.",
                      "Raccontaci cosa hai in mente e costruiamo la giornata insieme. Mandaci la data o qualche data possibile, quanti siete e il tuo hotel, e cosa vorresti vedere, mangiare o festeggiare."],
                route_k="", route=[], know=[], no=""),
        en=dict(name="Your own day", tag="made to measure · celebrations, surprises, photo shoots", time="made to measure", price="on request",
                lede="You tell us how you picture it; we take care of every detail: the route, the timing, the lunch, the celebration.",
                body=["<strong>On request:</strong> a celebration or a surprise on board, for a birthday or an anniversary; a cake made for the day; a photo shoot on board with a professional photographer; a special lunch, sushi included.",
                      "Tell us what you have in mind and we’ll put the day together with you. Send us the date or a few dates, how many of you there are, your hotel, and what you’d like to see, eat or celebrate."],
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
                body=["Available 24 hours a day. Quotes are arranged on WhatsApp: send us the date, the time, from where to where and how many of you there are."],
                route_k="Destinations",
                route=["Naples · Molo Beverello or Mergellina, for flights and trains", "Procida", "Capri", "Sorrento", "Positano", "Amalfi"],
                know=["[Crossing times — to confirm]"], no="")),
}

# Etichette comuni
LB = {
    "it": dict(full="Giornata intera", half="Mezza giornata", evening="Sera", multi="Più giorni", special="Uscita speciale", own="Su misura", transfer="Transfer",
               back="La carta", next="La prossima", time="Orari", board="Imbarco", boardV="Marina di Forio o il pontile del tuo hotel",
               guests="A bordo", guestsV="Fino a 10 ospiti", price="Prezzo",
               priceN="la barca intera, IVA inclusa, in bassa stagione (aprile, maggio, ottobre, novembre)",
               lunch_k="Il pranzo", lunch_h="Scegli <i>tu</i>", incl_k="Sempre a bordo", incl_h="Compreso <i>nel prezzo</i>", no="Non incluso",
               know_k="Da sapere", land="Lo sbarco si può sempre chiedere: il costo del porto è a parte.",
               rq_k="La richiesta", rq_h="Richiedi <i>questa giornata</i>", tr_h="Chiedi <i>il preventivo</i>",
               own_h="Raccontaci <i>la tua giornata</i>", crumb="Le giornate"),
    "en": dict(full="Full day", half="Half day", evening="Evening", multi="Several days", special="Special outing", own="Made to measure", transfer="Transfers",
               back="The menu", next="Next", time="Hours", board="Boarding", boardV="Marina di Forio or your hotel’s jetty",
               guests="On board", guestsV="Up to 10 guests", price="Price",
               priceN="the whole boat, VAT included, in low season (April, May, October, November)",
               lunch_k="Lunch", lunch_h="Your <i>choice</i>", incl_k="Always on board", incl_h="Included <i>in the price</i>", no="Not included",
               know_k="Good to know", land="You can always ask to go ashore: the harbour fee is extra.",
               rq_k="Your request", rq_h="Request <i>this day</i>", tr_h="Ask for <i>a quote</i>",
               own_h="Tell us <i>about your day</i>", crumb="Days at sea"),
}

# Foto in più per ogni giornata (17/12/2026, Michela: «le vedo troppo vuote»): tre foto sotto il testo,
# il pranzo con una foto, e le giornate successive con la loro foto. Solo foto già caricate in Wix.
PH = {
    "8c7c243211d5445080e2a785ff50b089": ("jpg", "Il Castello Aragonese", "The Castello Aragonese"),
    "dcb00431503c4634ae7dbf2881be57d1": ("jpg", "I Maronti", "The Maronti"),
    "f19874adaf8d41bbb50abd360c13e9f4": ("jpg", "Sant’Angelo", "Sant’Angelo"),
    "47d3ce4971174ca1ad6ca4d3fed6c3af": ("jpg", "La Corricella, Procida", "The Corricella, Procida"),
    "b413a6ac5b774fa6804cabf94e669b6d": ("jpg", "Il Castello Aragonese e Ischia Ponte", "The Castello Aragonese and Ischia Ponte"),
    "619adfc6cd55423baeca7241f4f59b0a": ("jpg", "La prua verso la costa", "The bow towards the coast"),
    "d63acceb66444a50bfe1fffad806ca21": ("jpg", "I Faraglioni", "The Faraglioni"),
    "0d5838a374234dc6a0ec09842c5f9e18": ("jpg", "La plancia di poppa, il mare aperto davanti", "The stern platform, open sea ahead"),
    "5c93f7542c5c4aa78c8d85bb2f39f8ba": ("jpg", "Il prendisole a prua e il tendalino", "The bow sun pad and the canopy"),
    "9973be9d5ede41e38066efc19fb54cb0": ("jpg", "Positano", "Positano"),
    "d92c5eb306ad4883b9d58bb234516180": ("jpg", "Amalfi", "Amalfi"),
    "636aa4dc6f274e4581b12911e3dd338f": ("jpg", "Il fiordo di Furore", "The Furore fjord"),
    "d0e570f02259452b97574cc94e7cc699": ("jpg", "Il tricolore a poppa e la scia", "The flag at the stern and the wake"),
    "1e09839c21c24aacb6ff6c811724af08": ("jpg", "Il prendisole a prua", "The sun pad on the bow"),
    "829aeea2bcc84096a19769e3077a2976": ("jpeg", "Il passavanti", "The side deck"),
    "dcc8c13757f0451181bdab0a6b66ce40": ("jpg", "La fiancata con il nome Fratelli Aprea", "The hull with the Fratelli Aprea name"),
    "142e72b574d848d2a743199d1c6c39cc": ("jpg", "Una casa sul mare, Ischia", "A house on the sea, Ischia"),
    "ce714eed02f944c786151b26fa0f57c5": ("jpg", "Ischia Ponte vista dal Castello", "Ischia Ponte from the Castello"),
    "e8e0658eea3441dbb8245157f6858364": ("jpg", "La sera sulla costa di Ischia", "Evening on the coast of Ischia"),
    "1051e4bfbfbf4c54b9a1319e8c9cdd49": ("jpg", "Il divanetto di poppa", "The sofa at the stern"),
    "b3e9ac7652ca4b8587feb1edbd7d95f3": ("jpg", "Il pozzetto, sotto il tendalino", "The cockpit, under the canopy"),
    "9a7e1ef578df4eadb418b7c269853fca": ("jpg", "La Corricella", "The Corricella"),
    "18de9cce040d455cb776c57b50831c76": ("jpg", "Il tavolo e la cucina di bordo", "The table and the galley"),
    "d74167b9fb5d45aba20c1ef1f7c267fa": ("jpg", "La dinette", "The dinette"),
    "a8422742df1a48198ce628a31addf2bf": ("jpg", "La cabina", "The cabin"),
    "8de8596c22e249acb96c30e1ce26ab89": ("jpeg", "Il timone sotto il tendalino", "The helm under the canopy"),
    "b168e3354b034906acdd7d9b87656453": ("jpg", "Limoni di Ischia", "Lemons from Ischia"),
}
GAL = {
    "ischia-round-the-island": ["8c7c243211d5445080e2a785ff50b089", "dcb00431503c4634ae7dbf2881be57d1", "f19874adaf8d41bbb50abd360c13e9f4"],
    "ischia-and-procida": ["47d3ce4971174ca1ad6ca4d3fed6c3af", "b413a6ac5b774fa6804cabf94e669b6d", "619adfc6cd55423baeca7241f4f59b0a"],
    "capri": ["d63acceb66444a50bfe1fffad806ca21", "0d5838a374234dc6a0ec09842c5f9e18", "5c93f7542c5c4aa78c8d85bb2f39f8ba"],
    "amalfi-and-positano": ["9973be9d5ede41e38066efc19fb54cb0", "d92c5eb306ad4883b9d58bb234516180", "636aa4dc6f274e4581b12911e3dd338f"],
    "sorrento": ["619adfc6cd55423baeca7241f4f59b0a", "d0e570f02259452b97574cc94e7cc699", "1e09839c21c24aacb6ff6c811724af08"],
    "ventotene": ["d0e570f02259452b97574cc94e7cc699", "829aeea2bcc84096a19769e3077a2976", "dcc8c13757f0451181bdab0a6b66ce40"],
    "ischia-half-day": ["8c7c243211d5445080e2a785ff50b089", "f19874adaf8d41bbb50abd360c13e9f4", "142e72b574d848d2a743199d1c6c39cc"],
    "sant-angelo-and-ischia-ponte": ["f19874adaf8d41bbb50abd360c13e9f4", "ce714eed02f944c786151b26fa0f57c5", "b413a6ac5b774fa6804cabf94e669b6d"],
    "the-sunset": ["e8e0658eea3441dbb8245157f6858364", "1051e4bfbfbf4c54b9a1319e8c9cdd49", "b3e9ac7652ca4b8587feb1edbd7d95f3"],
    "dinner-in-procida": ["9a7e1ef578df4eadb418b7c269853fca", "e8e0658eea3441dbb8245157f6858364", "1051e4bfbfbf4c54b9a1319e8c9cdd49"],
    "your-own-day": ["18de9cce040d455cb776c57b50831c76", "d74167b9fb5d45aba20c1ef1f7c267fa", "a8422742df1a48198ce628a31addf2bf"],
    "transfer": ["d0e570f02259452b97574cc94e7cc699", "8de8596c22e249acb96c30e1ce26ab89", "dcc8c13757f0451181bdab0a6b66ce40"],
}
LUNCH_PH = "b168e3354b034906acdd7d9b87656453"
LB["it"].update(more="Le altre giornate")
LB["en"].update(more="More days at sea")

# Foto mandate da Michela il 17/12/2026 (caricate in Wix Media): atmosfera a bordo.
PH.update({
    "058002c161474cee94c8ce45fda27089": ("jpg", "Lo spuntino a bordo", "A snack on board"),
    "949bb42aae9d4c27bfcf16406a7e2942": ("jpg", "Un brindisi al tramonto", "A glass at sunset"),
    "5771d6f0269142b485de4a9a54edf3f0": ("jpg", "L’aperitivo servito a bordo", "The aperitivo served on board"),
    "f6d26f56606b417b962eb28d93b67ba9": ("jpg", "Il pranzo a bordo", "Lunch on board"),
    "cf5702ab0f204826b1f65e9726a35a5b": ("jpg", "Al tramonto, in acqua", "At sunset, in the water"),
    "e84c8963094e4d119754b317979a2a54": ("jpg", "Un bicchiere in mare", "A glass in the sea"),
})
NATIVE = {"058002c161474cee94c8ce45fda27089": 1080, "949bb42aae9d4c27bfcf16406a7e2942": 736, "5771d6f0269142b485de4a9a54edf3f0": 736,
          "f6d26f56606b417b962eb28d93b67ba9": 1080, "cf5702ab0f204826b1f65e9726a35a5b": 961, "e84c8963094e4d119754b317979a2a54": 640}
SNACK, TOAST, APE, PASTA, GOLD, BLUE = ("058002c161474cee94c8ce45fda27089", "949bb42aae9d4c27bfcf16406a7e2942", "5771d6f0269142b485de4a9a54edf3f0",
                                        "f6d26f56606b417b962eb28d93b67ba9", "cf5702ab0f204826b1f65e9726a35a5b", "e84c8963094e4d119754b317979a2a54")
LUNCH_PH = PASTA
# una foto d'atmosfera nella fila in alto, e due a metà pagina dove non c'è il pranzo
TOP_MOOD = {"ischia-round-the-island": BLUE, "ischia-and-procida": SNACK, "capri": APE, "amalfi-and-positano": BLUE, "sorrento": SNACK,
            "ventotene": APE, "ischia-half-day": SNACK, "sant-angelo-and-ischia-ponte": APE, "the-sunset": GOLD, "dinner-in-procida": TOAST,
            "your-own-day": BLUE, "your-stay-at-sea": SNACK, "transfer": None}
MID_MOOD = {"ischia-half-day": (APE, BLUE), "sant-angelo-and-ischia-ponte": (SNACK, BLUE), "the-sunset": (TOAST, APE),
            "dinner-in-procida": (GOLD, APE), "your-own-day": (PASTA, GOLD), "your-stay-at-sea": (TOAST, BLUE)}
LB["it"]["ask"] = "<strong>Una richiesta?</strong> Una torta, un brindisi, un ristorante in particolare, un’intolleranza da segnalare: dicci tutto, ci pensiamo noi."
LB["en"]["ask"] = "<strong>Any requests?</strong> A cake, a glass to celebrate, a particular restaurant, a dietary need: tell us everything, we’ll take care of it."
LB["it"].update(close="Chiudi", open_rq="Richiedi ora", rq_note="Il modulo si apre qui sopra la pagina: scegli la data, quanti siete e come preferisci il pranzo.")
LB["en"].update(close="Close", open_rq="Request now", rq_note="The form opens right over the page: choose the date, how many of you there are and how you’d like lunch.")

# Foto del Golfo mandate da Michela il 18/12/2026 (caricate in Wix Media). Permessi confermati da Michela il 18/12; il faro è Capo Miseno (confermato).
G = dict(
    costiera="6477a99c6d7a46529bc967e5981efe81", far_tram="60acf7d42253489a80c6f2da47473b69", far_mare="eed51a3733b64412ab627d556926d21b",
    far_alto="419cf8b44b194570805ef82400a58534", far_blu="624cfe377abd4a899c2157c76b32fcd9", miseno="d0c2b447010e443d8d48595b0babb3f1",
    castello="f3706b549d404e2d87bfceb7e2731196", sa_mare="e1247ae16a384710943d9860cce85467", sa_porto="c8caefd9f75e4e4e9b3a96e52d3c2526",
    boa="f10c2ef0cc9c423babd23565499af891", corricella="ce55e5c5c1c742e1adaab72b5b1cc446", reti="320fe3f4db4c42e0adc049f190a36b9b",
    forio_porto="d0f8b6abff0946f68d93afd683730c27", forio_cupola="92149af3d7b540d2913f3ef0f10f7b6d", ponte="05c2a1f3b1d3412a97a9c3c0fb75870f",
    forio="1d846e54e7764a609853ecbffb07f698")
PH.update({
    G["costiera"]: ("jpg", "La Costiera, verso Positano", "The Amalfi Coast, towards Positano"),
    G["far_tram"]: ("jpg", "I Faraglioni al tramonto", "The Faraglioni at sunset"),
    G["far_mare"]: ("jpg", "I Faraglioni dal mare", "The Faraglioni from the sea"),
    G["far_alto"]: ("jpg", "I Faraglioni dall’alto", "The Faraglioni from above"),
    G["far_blu"]: ("jpg", "Capri, i Faraglioni", "Capri, the Faraglioni"),
    G["miseno"]: ("jpg", "Il faro di Capo Miseno", "The Capo Miseno lighthouse"),
    G["castello"]: ("jpg", "Il Castello Aragonese", "The Castello Aragonese"),
    G["sa_mare"]: ("jpg", "Sant’Angelo dal mare", "Sant’Angelo from the sea"),
    G["sa_porto"]: ("jpg", "Il porticciolo di Sant’Angelo", "The little harbour of Sant’Angelo"),
    G["boa"]: ("jpg", "Le barche alla boa sotto il Castello", "Boats on their moorings below the Castello"),
    G["corricella"]: ("jpg", "La Corricella, Procida", "The Corricella, Procida"),
    G["reti"]: ("jpg", "Le reti alla Corricella", "Nets on the quay at the Corricella"),
    G["forio_porto"]: ("jpg", "Il porto di Forio", "The harbour at Forio"),
    G["forio_cupola"]: ("jpg", "Forio, la cupola sul porto", "Forio, the dome above the harbour"),
    G["ponte"]: ("jpg", "Ischia Ponte dal Castello", "Ischia Ponte from the Castello"),
    G["forio"]: ("jpg", "Forio", "Forio"),
})
NATIVE.update({v: 1333 for v in G.values()})
for k in ("far_tram", "far_alto", "sa_porto", "forio"):
    NATIVE[G[k]] = 2000
for k in ("far_mare", "far_blu", "sa_mare", "corricella"):
    NATIVE[G[k]] = 1500
_new = {
    "ischia-round-the-island": ["castello", "boa", "sa_mare", "ponte"],
    "ischia-and-procida": ["corricella", "reti", "ponte"],
    "capri": ["far_mare", "far_blu", "far_alto", "far_tram"],
    "amalfi-and-positano": ["costiera"],
    "ischia-half-day": ["boa", "castello", "sa_mare"],
    "sant-angelo-and-ischia-ponte": ["sa_porto", "sa_mare", "ponte", "castello"],
    "the-sunset": ["forio", "forio_porto"],
    "dinner-in-procida": ["reti", "corricella"],
    "your-own-day": ["far_tram", "forio"],
    "transfer": ["miseno", "corricella"],
    "your-stay-at-sea": ["far_mare", "corricella", "forio"],
    "americas-cup": ["miseno", "boa", "forio_porto"],
}
for _s, _l in _new.items():
    GAL[_s] = [G[k] for k in _l] + [m for m in GAL.get(_s, []) if m not in [G[k] for k in _l]]

# 18/12/2026, Michela: «cambia queste foto» (schede di mezza giornata, Sant'Angelo e Cena a Procida in home)
for _s, _k in (("ischia-half-day", "boa"), ("sant-angelo-and-ischia-ponte", "sa_porto"), ("dinner-in-procida", "reti")):
    U[_s]["img"] = (G[_k], "jpg")
    GAL[_s] = [m for m in GAL[_s] if m != G[_k]]

# 21/12/2026: foto dell'America's Cup mandate da Michela (caricate in Wix Media)
AC_NAPOLI, AC_VESUVIO = "b3876f4660524dd28eee52c7b59ee862", "94a238d7cc864f4eb71e19a458d96981"
PH.update({
    AC_NAPOLI: ("jpg", "Un AC75 davanti al lungomare di Napoli", "An AC75 off the Naples waterfront"),
    AC_VESUVIO: ("jpg", "Le regate nel Golfo, sotto il Vesuvio", "Racing in the Gulf, below Vesuvius"),
})
NATIVE.update({AC_NAPOLI: 1280, AC_VESUVIO: 1280})
U["americas-cup"]["img"] = (AC_VESUVIO, "jpg")
GAL["americas-cup"] = [AC_NAPOLI, G["miseno"], G["boa"]]
