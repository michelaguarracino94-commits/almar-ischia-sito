"""Testi di Orizzonte 2 dopo le regole di Michela del 29/12/2026 (superano i testi in orizzonte_uscite.py,
orizzonte_pagine.py e build_orizzonte.py, che restano com'erano per la vecchia anteprima Orizzonte).

- nessun prezzo: solo «su richiesta»
- ormeggio mai compreso; tassa di sbarco sempre a parte, tranne a Cena a Procida (si cena a terra, tassa inclusa)
- nessuna uscita prevede lo sbarco, tranne Sant'Angelo e Ischia Ponte e Cena a Procida
- giornate intere: 7 ore, partenza a scelta tra le 09:00 e le 10:30; Amalfi e Positano 9 ore, 08:30–17:30 (recuperato dalla versione online il 31/12)
- tramonto 19:00–22:00, ma l'orario si adatta a quello del tramonto; Cena a Procida 19:00–23:00
- modifiche e ore extra su richiesta, salvo disponibilità
- un aperitivo sempre incluso; vino incluso con il pranzo a bordo; il resto dalla cantinetta, su richiesta
"""
import build_orizzonte as B
import orizzonte_pagine as PG
import orizzonte_uscite as US

FULL_TIME = {"it": "7 ore, con partenza a tua scelta tra le 09:00 e le 10:30", "en": "7 hours, leaving when you choose between 09:00 and 10:30"}
AMALFI_TIME = {"it": "9 ore, dalle 08:30 alle 17:30", "en": "9 hours, from 08:30 to 17:30"}
SHORT = {
    "it": {"full": "7 ore · partenza tra le 09:00 e le 10:30", "half": "09:30–13:00 o 13:30–17:00", "the-sunset": "19:00–22:00", "dinner-in-procida": "19:00–23:00 circa", "amalfi-and-positano": "9 ore · 08:30–17:30"},
    "en": {"full": "7 hours · leaving between 09:00 and 10:30", "half": "09:30–13:00 or 13:30–17:00", "the-sunset": "19:00–22:00", "dinner-in-procida": "About 19:00–23:00", "amalfi-and-positano": "9 hours · 08:30–17:30"},
}
# Descrizioni per Google delle uscite con l'apertura troppo lunga (al massimo 155 caratteri)
DESC = {
    "it": {
        "ischia-and-procida": "Due isole in una giornata: il giro completo di Ischia, poi Procida dal mare e un bagno davanti alla Corricella. In barca privata da Forio.",
        "ventotene": "In barca privata da Ischia a Ventotene, in mare aperto: il porto romano scavato nella roccia, Santo Stefano di fronte e un bagno nelle calette.",
        "sant-angelo-and-ischia-ponte": "Mezza giornata in barca nei mesi più tranquilli: il giro di Ischia con un’ora a terra a Sant’Angelo e una a Ischia Ponte.",
        "the-sunset": "Forio guarda a ovest: in barca verso Punta Imperatore al calar del sole, l’aperitivo alla boa, poi il rientro con l’isola accesa.",
        "dinner-in-procida": "In barca da Ischia alla Corricella, all’imbrunire. Scendi a terra per cena, senza fretta, poi si rientra con le luci di Procida alle spalle.",
    },
    "en": {
        "ischia-and-procida": "Two islands in one day: the full round of Ischia, then Procida from the sea and a swim off the Corricella. By private boat from Forio.",
        "ventotene": "By private boat from Ischia to Ventotene, across open water: the Roman harbour cut into the rock, Santo Stefano opposite and a swim in the coves.",
        "sant-angelo-and-ischia-ponte": "A half day by boat in the quieter months: round Ischia, with an hour ashore in Sant’Angelo and another in Ischia Ponte.",
        "the-sunset": "Forio faces west: by boat towards Punta Imperatore as the sun goes down, an aperitivo on board, then home with the island lit up.",
        "dinner-in-procida": "By boat from Ischia into the Corricella at dusk. Step ashore for dinner, in no hurry, then home with the lights of Procida behind you.",
        "transfer": "Private boat transfers anywhere in the Gulf of Naples, from where you are to where you need to be, day and night, with your luggage on board.",
    },
}
FLEX = {"it": "Salvo disponibilità, puoi chiedere modifiche al percorso e agli orari, oppure ore extra.",
        "en": "Subject to availability, you can ask for changes to the route and times, or for extra hours."}
LAND = {
    "it": {"std": "L’uscita non prevede lo sbarco. Se vuoi scendere a terra, chiedilo nella richiesta: ormeggio e tassa di sbarco sono a parte.",
           "sant-angelo-and-ischia-ponte": "Le due soste a terra fanno parte dell’uscita: ormeggio e tassa di sbarco sono a parte.",
           "dinner-in-procida": "Si cena a terra, a Procida: la tassa di sbarco è compresa, l’ormeggio è a parte.",
           "gen": "Lo sbarco si fa su richiesta: ormeggio e tassa di sbarco sono a parte."},
    "en": {"std": "This outing doesn’t include going ashore. If you’d like to, tell us in your request: mooring and landing tax are extra.",
           "sant-angelo-and-ischia-ponte": "The two stops ashore are part of the outing: mooring and landing tax are extra.",
           "dinner-in-procida": "Dinner is ashore, in Procida: the landing tax is included, mooring is extra.",
           "gen": "Going ashore is on request: mooring and landing tax are extra."},
}
NO = {"it": "ormeggio, tassa di sbarco, altri vini e bottiglie dalla cantinetta di bordo", "en": "mooring, landing tax, other wines and bottles from the cellar on board"}

# Michela, 29/12: nelle altre uscite solo le mete principali, senza sequenza di tappe; le soste dipendono dal mare e dal meteo
SEE = {
    "capri": {
        "it": ["I Faraglioni si vedono dal basso e, se il mare lo permette, si passa sotto l’arco del Faraglione di Mezzo. Poi le grotte lungo la costa.",
               "Dove fermarci per il bagno e per il pranzo lo decidiamo quel giorno: le soste dipendono dal mare e dal meteo."],
        "en": ["You see the Faraglioni from below and, if the sea allows, we go through the arch of the middle stack. Then the sea caves along the coast.",
               "We decide on the day where to stop for a swim and for lunch: the stops depend on the sea and the weather."]},
    "amalfi-and-positano": {
        "it": ["Positano, con le case una sopra l’altra fino alla montagna. Amalfi, con il campanile del Duomo visto dall’acqua. E il fiordo di Furore.",
               "Dove fermarci per il bagno e per il pranzo lo decidiamo quel giorno: le soste dipendono dal mare e dal meteo."],
        "en": ["Positano, its houses stacked up to the mountain. Amalfi, the cathedral bell tower seen from the water. And the Furore fjord.",
               "We decide on the day where to stop for a swim and for lunch: the stops depend on the sea and the weather."]},
    "ischia-and-procida": {
        "it": ["Ischia è come nel giro dell’isola, con meno soste. Procida si gira tutta dal mare, e davanti alla Corricella ci si ferma per un bagno.",
               "Le altre soste le decidiamo quel giorno: dipendono dal mare e dal meteo."],
        "en": ["Ischia is as on the round-the-island day, with fewer stops. We go all the way round Procida by sea, and stop for a swim off the Corricella.",
               "The other stops we decide on the day: they depend on the sea and the weather."]},
    # la mezza giornata è il giro dell'isola: come lì, nessun posto con il nome
    "ischia-half-day": {
        "it": ["Ci fermiamo per il bagno, e l’aperitivo è a bordo. A disposizione hai teli e attrezzatura da snorkeling.",
               "Dove fermarci lo decidiamo quel giorno: le soste dipendono dal mare e dal meteo. Se c’è un posto che vuoi vedere, diccelo."],
        "en": ["We stop to swim, and the aperitivo is on board. Towels and snorkelling gear are there for you.",
               "We decide on the day where to stop: it depends on the sea and the weather. If there’s a place you’d like to see, tell us."]},
}
SEE_H = {"it": "Cosa vedi", "en": "What you’ll see"}
SEA = {"it": "Le soste dipendono dal mare e dal meteo: le decidiamo quel giorno.", "en": "The stops depend on the sea and the weather: we decide on the day."}
SEA_IN = ("ventotene", "sorrento", "the-sunset", "sant-angelo-and-ischia-ponte")

LINE = {
    "it": {"ischia-round-the-island": "Tutta l’isola dal mare, con le soste scelte in base al vento e al mare di quel giorno",
           "capri": "Mare aperto all’andata e al ritorno, i Faraglioni dal basso, le grotte lungo la costa",
           "amalfi-and-positano": "La traversata del Golfo, i bagni al largo di Positano e di Amalfi, il fiordo di Furore",
           "sorrento": "Attraverso il Golfo, il paese sulle falesie visto dal mare, i bagni lungo la penisola",
           "sant-angelo-and-ischia-ponte": "Aprile, maggio, ottobre e novembre: il giro dell’isola, con un’ora a terra in ciascuno dei due borghi",
           "dinner-in-procida": "Alla Corricella all’imbrunire, la cena a terra, poi il rientro con le luci alle spalle"},
    "en": {"ischia-round-the-island": "The whole island from the sea, with stops chosen to suit the wind and the water that day",
           "capri": "Open sea both ways, the Faraglioni from below, the sea caves along the coast",
           "amalfi-and-positano": "Across the Gulf, swims off Positano and Amalfi, the fjord of Furore",
           "sorrento": "Across the Gulf, the town on its cliffs seen from the sea, swims along the peninsula",
           "sant-angelo-and-ischia-ponte": "April, May, October and November: round the island, with an hour ashore in each village",
           "dinner-in-procida": "Into the Corricella at dusk, dinner ashore, then home with the lights behind us"},
}

X = {
    # Michela, 29/12: niente «senso antiorario» e niente tappe con i nomi, perché cambiano con il meteo e il mare
    "ischia-round-the-island": {
        "it": dict(lede="Tutta l’isola in una giornata, vista dal mare. Quel giorno guardiamo il vento e il mare, e ti portiamo nei posti più suggestivi dal lato dove l’acqua è più calma.",
                   route=[], know=[], stops_h="Le soste",
                   stops=["Ci fermiamo più volte per fare il bagno, senza fretta. A bordo trovi teli e attrezzatura da snorkeling.",
                          "A metà giornata c’è il pranzo, alla boa. L’aperitivo arriva quando ne hai voglia, prima di tuffarti o sulla via del rientro.",
                          "Dove fermarci lo decidiamo la mattina, in base al meteo e alle condizioni del mare. Se c’è un posto che vuoi vedere, diccelo: se il mare lo permette, ci andiamo."]),
        "en": dict(lede="The whole island in one day, seen from the sea. On the day we look at the wind and the water, and take you to its most striking places on whichever side is calmest.",
                   route=[], know=[], stops_h="The stops",
                   stops=["We stop several times to swim, in no hurry. Towels and snorkelling gear are on board.",
                          "Lunch comes halfway through the day, moored offshore. The aperitivo is whenever you feel like it, before a swim or on the way home.",
                          "We decide where to stop that morning, going by the weather and the state of the sea. If there’s a place you’d like to see, tell us: if the sea allows, we’ll go."])},
    "capri": {
        "it": dict(lede="Mare aperto all’andata e al ritorno, i Faraglioni visti dal basso, le grotte lungo la costa e il tempo per un bagno davanti all’isola.",
                   no=", biglietti d’ingresso"),
        "en": dict(lede="Open water each way, the Faraglioni seen from below, the sea caves along the coast and time for a swim off the island.",
                   no=", entrance fees")},
    "amalfi-and-positano": {
        "it": dict(lede="La traversata del Golfo, poi la Costiera vista come va vista, dal mare. I bagni lungo la costa e al largo di Amalfi e Positano, il fiordo di Furore al ritorno.", body=[], no=", ingresso alla Grotta dello Smeraldo"),
        "en": dict(lede="Across the Gulf, then the coast seen the way it was meant to be seen. Swims along the coast and off Amalfi and Positano, and the Furore fjord on the way back.", body=[], no=", the Grotta dello Smeraldo entrance")},
    "sorrento": {
        "it": dict(lede="Attraverso il Golfo fino alla penisola sorrentina: il paese sulle falesie visto dal mare e i bagni nelle calette lungo la costa.", body=[]),
        "en": dict(lede="Across the Gulf to the Sorrento peninsula: the town on its cliffs seen from the water, and swims in the coves along the coast.", body=[])},
    "ventotene": {"it": dict(body=[]), "en": dict(body=[])},
    "ischia-half-day": {
        "it": dict(lede="Il giro completo dell’isola, come nella giornata intera, con meno soste. Abbastanza breve da lasciarti libera l’altra metà della giornata."),
        "en": dict(lede="The full round of the island, as on the full day, with fewer stops. Short enough to leave you the other half of the day.")},
    "sant-angelo-and-ischia-ponte": {"it": dict(no=", biglietti d’ingresso e tutto ciò che si mangia a terra"), "en": dict(no=", entrance fees and anything eaten ashore")},
    "the-sunset": {"it": dict(time="19:00–22:00, l’orario si adatta a quello del tramonto", no=", cena"), "en": dict(time="19:00–22:00, adjusted to the time of sunset", no=", dinner")},
    "dinner-in-procida": {
        "it": dict(time="dalle 19:00 alle 23:00 circa", extra=["Tassa di sbarco a Procida", "Coperte per il ritorno"], no_all="ormeggio, cena, altri vini e bottiglie dalla cantinetta di bordo",
                   lede="Fino a Procida, per entrare all’imbrunire alla Corricella, il porticciolo più bello del Golfo. Scendi a terra per cena, senza fretta, poi rientriamo con le luci alle spalle.",
                   body=[]),
        "en": dict(time="from about 19:00 to 23:00", extra=["Landing tax in Procida", "Blankets for the return"], no_all="mooring, dinner, other wines and bottles from the cellar on board",
                   lede="Across to Procida and into the Corricella at dusk, the best-looking harbour in the Gulf. You step ashore for dinner, in no hurry, then we run home with the lights behind us.",
                   body=[])},
    "americas-cup": {"it": dict(know={2: "[Tempi di traversata, da confermare]"}), "en": dict(know={2: "[Crossing times, to confirm]"})},
    "your-stay-at-sea": {
        "it": dict(know={2: None}, body={0: "Ogni giorno un’uscita diversa: il giro dell’isola, Capri, una cena a Procida. Il programma lo costruiamo con te, giorno per giorno, seguendo il vento e i tuoi impegni a terra."}),
        "en": dict(know={2: None}, body={0: "A different outing every day: around the island, Capri, dinner in Procida. We build the programme with you, day by day, around the wind and your plans ashore."})},
    # Michela, 29/12: i transfer vanno in qualsiasi posto del Golfo, non per forza da o per Forio; sulla terraferma Pozzuoli, non il Beverello
    "transfer": {
        "it": dict(lede="Transfer privati in tutto il Golfo, da dove sei a dove devi andare. Non serve partire da Forio né arrivarci, e i bagagli viaggiano con te.",
                   route=["Porto di Pozzuoli o Napoli Mergellina, per voli e treni", "Ischia", "Procida", "Capri", "Sorrento", "Positano", "Amalfi", "Qualsiasi altro posto del Golfo"],
                   know={0: "[Tempi di traversata, da confermare]"}),
        "en": dict(lede="Private transfers anywhere in the Gulf, from where you are to where you need to be. There’s no need to start from Forio or end there, and your luggage travels with you.",
                   route=["Pozzuoli harbour or Naples Mergellina, for flights and trains", "Ischia", "Procida", "Capri", "Sorrento", "Positano", "Amalfi", "Anywhere else in the Gulf"],
                   know={0: "[Crossing times, to confirm]"})},
}

METEO = {"it": "Se il mare non lo permette, te lo diciamo almeno 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo.",
         "en": "If the sea doesn’t allow it, we tell you at least 24 hours before departure, before the balance is due: we move the day to another date, subject to availability, or refund you."}

FAQ = {
    "it": {0: "Le giornate intere durano 7 ore, e l’orario di partenza lo scegli tu, tra le 09:00 e le 10:30. Fa eccezione Amalfi e Positano: 9 ore, dalle 08:30 alle 17:30. La mezza giornata va dalle 09:30 alle 13:00 oppure dalle 13:30 alle 17:00, il tramonto dalle 19:00 alle 22:00, con un orario che si adatta a quello del tramonto, la cena a Procida dalle 19:00 alle 23:00 circa. Salvo disponibilità, puoi chiedere ore extra.",
           1: "Un aperitivo è sempre incluso, in ogni uscita, con acqua, bibite e ghiaccio. Nelle giornate intere puoi pranzare a bordo, a prezzo fisso, con il pescato fresco del giorno o con un menù diverso se preferisci: il vino è incluso. Oppure, su richiesta, in un ristorante a terra: il conto e la tassa di sbarco sono a parte. Per tutto il resto a bordo c’è una cantinetta a disposizione degli ospiti, su richiesta.",
           3: METEO["it"],
           6: "Le uscite non prevedono lo sbarco, tranne Sant’Angelo e Ischia Ponte, in bassa stagione, e la cena a Procida, dove la tassa di sbarco è compresa. Se in un’altra uscita vuoi scendere a terra, chiedilo nella richiesta: ormeggio e tassa di sbarco sono a parte.",
           7: "Sì. Salvo disponibilità, puoi chiedere modifiche al percorso e agli orari, oppure ore extra. Per una giornata del tutto diversa c’è La tua giornata."},
    "en": {0: "Full days last 7 hours, and you choose when to leave, between 09:00 and 10:30. Amalfi and Positano is the exception: 9 hours, from 08:30 to 17:30. The half day runs from 09:30 to 13:00 or from 13:30 to 17:00, the sunset from 19:00 to 22:00, adjusted to the time of sunset, dinner in Procida from about 19:00 to 23:00. Subject to availability, you can ask for extra hours.",
           1: "An aperitivo is always included, on every outing, with water, soft drinks and ice. On full days you can have lunch on board, at a fixed price, with the fresh catch of the day or a different menu if you prefer: wine is included. Or, on request, at a restaurant ashore: the bill and the landing tax are extra. For anything else there is a small wine cellar on board, on request.",
           3: METEO["en"],
           6: "Our outings don’t include going ashore, except Sant’Angelo and Ischia Ponte, in low season, and dinner in Procida, where the landing tax is included. If you’d like to go ashore on another outing, tell us in your request: mooring and landing tax are extra.",
           7: "Yes. Subject to availability, you can ask for changes to the route and times, or for extra hours. For a different day altogether, there is Your own day."},
}

WINE = {"it": "Il vino, con il pranzo a bordo", "en": "Wine, with lunch on board"}  # solo dove c'è il pranzo
C = {
    "it": dict(tr_route="Pozzuoli · Napoli · Procida · Capri · Sorrento · Positano · Amalfi",
               desc="Tutte le giornate private in barca da Marina di Forio, con orari, percorsi e cosa è compreso.",
               prices="Ogni uscita è per la barca intera, con lo skipper a bordo e fino a 10 ospiti. Il prezzo te lo mandiamo su richiesta. Si scende a terra solo con Sant’Angelo e Ischia Ponte e con la cena a Procida: se vuoi farlo in un’altra uscita, chiedilo. L’ormeggio è sempre a parte; la tassa di sbarco anche, tranne nella cena a Procida, dove è compresa. Salvo disponibilità, puoi chiedere anche modifiche e ore extra.",
               al=["Skipper ed equipaggio", "Carburante", "Un aperitivo a bordo, con Prosecco e stuzzichini del territorio, da produttori che conosciamo", "Acqua, bibite e ghiaccio",
                   "Il vino, con il pranzo a bordo", "Teli mare per ogni ospite", "Attrezzatura da snorkeling", "Assicurazione"]),
    "en": dict(tr_route="Pozzuoli · Naples · Procida · Capri · Sorrento · Positano · Amalfi",
               desc="All the private boat days from Marina di Forio, with times, routes and what’s included.",
               prices="Every outing is for the whole boat, with the skipper on board and up to 10 guests. We send you the price on request. You go ashore only on Sant’Angelo and Ischia Ponte and on dinner in Procida: if you’d like to on another outing, just ask. Mooring is always extra; so is the landing tax, except for dinner in Procida, where it’s included. Subject to availability, you can also ask for changes and extra hours.",
               al=["Skipper and crew", "Fuel", "An aperitivo on board, with Prosecco and local nibbles from producers we know", "Water, soft drinks and ice",
                   "Wine, with lunch on board", "Beach towels for every guest", "Snorkelling gear", "Insurance"]),
}
LUNCH_P = {"it": "A bordo, alla boa, con il pescato del giorno, o con un menù diverso se preferisci: il vino è incluso. Oppure a terra, su richiesta: dicci cosa ti va e ti riserviamo il tavolo giusto, nel posto giusto.",
           "en": "On board, moored offshore, with the catch of the day, or a different menu if you prefer: wine is included. Or ashore, on request: tell us what you’re in the mood for and we’ll reserve the right table, in the right place."}
ASHORE_L = {"it": {"ischia-and-procida": "Un tavolo a Ischia o a Procida.", "capri": "Un tavolo a Capri."}, "en": {"ischia-and-procida": "A table on Ischia or Procida.", "capri": "A table on Capri."}}


# La storia di Almar: fatti e chiusura di Michela (29/12), forma nostra. Solo il nome Valerio, senza cognome; non aggiungere anni o dettagli.
ABOUT = {
    "it": dict(desc="La storia di Almar: Valerio, nato e cresciuto a Forio, gli anni sugli yacht privati nel Mediterraneo e il ritorno a casa, per far conoscere il suo Golfo.",
               intro="Valerio è nato e cresciuto a Forio. Almar nasce da qui, e dalla sua voglia di mostrare il Golfo a chi ancora non lo conosce.",
               story=["Per anni ha navigato su yacht privati, in giro per il Mediterraneo. Poi ha sentito il bisogno di tornare a casa, per raccontarla con gli occhi di chi la ama da sempre.",
                      "A bordo ti accogliamo con un sorriso e un bicchiere di vino, senza formalità. Si arriva da ospiti e si va via da amici."],
               p="Il tramonto si vede da questo lato dell’isola."),
    "en": dict(desc="The story of Almar: Valerio, born and raised in Forio, years on private yachts around the Mediterranean, and the return home to share his Gulf.",
               intro="Valerio was born and raised in Forio. Almar comes from here, and from his wish to show the Gulf to those who don’t know it yet.",
               story=["For years he sailed on private yachts around the Mediterranean. Then he felt the need to come home, and to tell its story through the eyes of someone who has always loved it.",
                      "On board we welcome you with a smile and a glass of wine, without ceremony. You arrive as a guest and leave as a friend."],
               p="The sunset is seen from this side of the island."),
}


def lunch(slug, lang):
    if slug not in US.FULL:
        return None
    if lang == "it":
        return [("Pranzo a bordo", (US.ANCHOR["it"].get(slug) or "Il pranzo servito alla boa, tutta la giornata in mare.") +
                 " Con il pescato fresco del giorno, o con un menù diverso se preferisci. Il vino è incluso; per il resto c’è la cantinetta di bordo, su richiesta.", "a prezzo fisso"),
                ("Pranzo al ristorante, su richiesta", (ASHORE_L["it"].get(slug) or US.ASHORE["it"].get(slug) or "Un tavolo a terra lungo il percorso.") +
                 " Il ristorante lo scegli tu, oppure te ne consigliamo uno noi e ti prenotiamo il tavolo.", "conto e tassa di sbarco a parte")]
    return [("Lunch on board", (US.ANCHOR["en"].get(slug) or "Lunch served on board, moored offshore, the whole day on the water.") +
             " With the fresh catch of the day, or a different menu if you prefer. Wine is included; for anything else there is the cellar on board, on request.", "at a fixed price"),
            ("Lunch at a restaurant, on request", (ASHORE_L["en"].get(slug) or US.ASHORE["en"].get(slug) or "A table ashore on the route.") +
             " Choose your own restaurant, or let us suggest one and book the table for you.", "bill and landing tax extra")]


def _patch(cur, new):
    """new: una lista (sostituisce) oppure {posizione: testo o None per togliere}."""
    if isinstance(new, list):
        return new
    assert all(i < len(cur) for i in new)
    return [y for y in (new.get(i, x) for i, x in enumerate(cur)) if y is not None]


def apply():
    US.lunch = lunch
    for lg in ("it", "en"):
        req = "su richiesta" if lg == "it" else "on request"
        for s, d in US.U.items():
            x, e = d[lg], X.get(s, {}).get(lg, {})
            if s != "transfer":
                x["price"] = req
            if d["kind"] == "full":
                x["time"] = AMALFI_TIME[lg] if s == "amalfi-and-positano" else FULL_TIME[lg]
            if d["kind"] in ("full", "half", "evening"):
                x["no"] = e.get("no_all") or NO[lg] + e.get("no", "")
            for k in ("time", "lede", "extra", "stops", "stops_h"):
                if k in e:
                    x[k] = e[k]
            for k in ("route", "body", "know"):
                if k in e:
                    x[k] = _patch(x[k], e[k])
            if s in SEE:
                x["route"], x["stops"] = [], SEE[s][lg]
                x["stops_h"] = ({"it": "Le soste", "en": "The stops"} if s == "ischia-half-day" else SEE_H)[lg]
            if s in SEA_IN:
                x["know"] = [SEA[lg]] + list(x["know"])
            if s != "transfer":
                x["know"] = list(x["know"]) + [FLEX[lg]]
        US.LB[lg]["priceN"] = "per la barca intera, IVA inclusa" if lg == "it" else "for the whole boat, VAT included"
        B.C[lg].update(C[lg])
        B.T[lg]["s3lead"] = LUNCH_P[lg]
        PG.FAQ[lg]["q"] = [(q, FAQ[lg].get(i, a)) for i, (q, a) in enumerate(PG.FAQ[lg]["q"])]
        PG.ABOUT[lg].update(ABOUT[lg])
        skipper = PG.ABOUT[lg]["crew"][0]  # Valerio è lo skipper (Michela, 29/12); manca il ritratto
        PG.ABOUT[lg]["crew"][0] = (skipper[0], "Valerio", skipper[2])
        old, new = (("Ogni uscita e ogni transfer parte da", "I transfer vanno da un punto all’altro del Golfo, dove ti serve. Ogni uscita parte da") if lg == "it" else
                    ("Every trip and every transfer starts from", "Transfers go from any point in the Gulf to any other, wherever you need. Every outing starts from"))
        assert sum(old in a for _, a in PG.FAQ[lg]["q"]) == 1
        PG.FAQ[lg]["q"] = [(q, a.replace(old, new)) for q, a in PG.FAQ[lg]["q"]]
        PG.PARTNER[lg]["desk"][0] = (("La carta da stampare", "Tutte le uscite con orari e cosa è incluso, su un solo foglio per il banco del concierge. [PDF, EN · IT, da preparare]") if lg == "it" else
                                     ("The menu, to print", "Every trip with times and what’s included, on one sheet for the concierge desk. [PDF, EN · IT, to be prepared]"))


apply()
