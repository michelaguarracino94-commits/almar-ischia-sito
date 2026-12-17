# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Ospite finale.** Età media sopra i 35 anni, ospiti di hotel 5 stelle e clientela alto-spendente. Provenienza: Stati Uniti e Americhe, Nord Europa, altre provenienze internazionali. Legge in inglese (lingua principale) o in italiano, da telefono e da computer. Il suo compito: scegliere una giornata in barca o un transfer, capire cosa include e mandare la richiesta, oppure scrivere su WhatsApp per una giornata su misura.
- **Chi consiglia o rivende (B2B).** Nella prima fase è il canale principale: concierge degli hotel e piattaforme di esperienze (GetYourGuide, Viator). Il sito deve dare a loro le informazioni per raccomandare Almar con fiducia.
- **Come arrivano:** Google, Instagram, passaparola, portali, intermediari.
- **Cosa li preoccupa prima di prenotare:** meteo e politica di cancellazione, cosa è incluso, l'itinerario.
- **Cosa li convince:** foto e video reali dell'esperienza.

## Product Purpose

Almar Ischia fa charter privati, tour ed escursioni in barca e transfer con base a Marina di Forio, Ischia. L'attività è nuova e parte con la stagione 2027. Il sito deve essere online entro marzo 2027.

Azione principale: mandare la richiesta per un'esperienza della carta (data, persone, pranzo a bordo o no), oppure scrivere su WhatsApp per domande o per una giornata personalizzata. Almar risponde e conferma: dal sito non si prenota direttamente. Azione secondaria: seguire Instagram (@almar.ischia).

Successo: richieste confermate e posizionamento su Google.

## Positioning

Servizio di livello alto, giornata costruita su misura, pranzo a bordo con il pescato del giorno oppure sosta nei ristoranti migliori. La base è Forio e l'equipaggio è locale («local by local»), ma l'offerta copre tutto il Golfo di Napoli e oltre (Procida, Capri, Costiera Amalfitana, Ventotene).

Riferimento di percezione: Elite Villas (elitevillas.it). Non fa charter, ma indica il livello a cui puntare.

## Operating Context

- **Flotta:** Fratelli Aprea 36 e Fratelli Aprea 7,5.
- **Servizi:** giri dell'isola, giornate nel Golfo, sunset tour, cena a Procida, transfer da e per le destinazioni del Golfo di Napoli.
- **Le esperienze sono una «carta»,** come il menu di un ristorante: schede raccolte in un'unica sezione con la mappa dei percorsi, non una pagina separata per ogni servizio. In home ne compaiono solo 2–3 in evidenza, con il bottone per vederle tutte.
- **Richiesta e prenotazione:** dal 12 dicembre 2026 il sito nuovo non ha calendario né prenotazione diretta. C'è un modulo di richiesta (Wix Forms, «Richiesta Almar») con l'opzione WhatsApp; Almar risponde e conferma. Il sito online di oggi usa ancora Wix Bookings (17 servizi, approvazione manuale). Acconto del 30% alla conferma, saldo 24 ore prima.
- **Meteo:** avviso entro 24 ore prima della partenza e prima del saldo; si ripianifica, se c'è disponibilità, oppure si rimborsa. Sul sito è detto con una sola frase, uguale ovunque.
- **Prezzi:** IVA inclusa, su tre stagioni (bassa apr/mag/ott/nov, media giu/set, alta lug/ago). Sul sito nuovo nessun prezzo in home; nelle pagine delle uscite solo il prezzo «da», per la barca intera, in bassa stagione. I transfer si prenotano solo via WhatsApp, con preventivo su richiesta, 24 ore su 24. I valori aggiornati sono in Wix e in CLAUDE.md.
- **Pranzo a bordo:** opzione delle giornate intere, «a prezzo fisso» (la cifra non si mostra sul sito). Sempre a base di pesce, con il pescato fresco del giorno, drink e vino inclusi, cantinetta di bordo per le richieste degli ospiti. In alternativa, sosta al ristorante: lo sceglie il cliente oppure lo consiglia Almar. I nomi dei ristoranti non si pubblicano.
- **Ospiti a bordo:** l'Aprea 36 (10,9 m) porta fino a 10 ospiti. Un solo gruppo alla volta, skipper a bordo. A bordo si parla italiano e inglese.
- **Imbarco:** da Marina di Forio o dal pontile dell'hotel, in tutto il Golfo.
- **Più giorni (per i partner):** la barca si può noleggiare per più giorni; gli ospiti stanno in hotel nella destinazione scelta e la barca resta al porto a loro disposizione.
- **Domande frequenti dei clienti:** quanto dura, quante soste bagno, se cibo e bevande sono compresi, cosa succede con il maltempo, se il telo mare è compreso, se si può deviare dall'itinerario, se l'equipaggio parla inglese.
- **Gestione:** Michela aggiorna il sito senza competenze tecniche. Le spiegazioni e gli strumenti devono restare semplici.

## Capabilities and Constraints

- **Lingue:** inglese (principale) e italiano. Testi tradotti, non adattati per mercato. Ogni modifica va fatta in tutte e due le lingue. Le traduzioni le rivede Michela.
- **Sito:** pagine HTML statiche con fogli di stile e qualche script, senza framework. Le pagine delle anteprime si generano con script Python (la sequenza è in CLAUDE.md). Wix ospita i file e fa da backend (headless): Bookings per il sito online di oggi, Forms per le richieste del sito nuovo. I moduli in `site/js/wix/` non si toccano.
- **Contatti:** WhatsApp (il numero non c'è ancora). Integrazioni: Instagram (@almar.ischia, con anteprima del profilo in home e icona nel footer) e recensioni Google. Analytics gestiti da Michela.
- **Dati mancanti:** restano come [segnaposto tra parentesi quadre] finché non arrivano. Non si inventano prezzi, tempi, nomi o recensioni.
- **Ancora da decidere o da ricevere:** prezzi di alcune esperienze (Sorrento, mezza giornata, Sant'Angelo e Ischia Ponte); tempi di traversata dei transfer; numero WhatsApp; bagno e doccia a bordo; nome dello skipper; testi di Chi siamo e della flotta; dati societari, privacy e cookie policy; licenze e assicurazioni da esporre; regole 2027 della Coppa America; dominio, email sul dominio e piano Wix; concorrenti diretti a Ischia; origine del nome Almar; chi approva le fasi oltre a Michela.

## Brand Commitments

- **Nome:** Almar Ischia (ALMAR ISCHIA). Il logo resta il sole disegnato a mano sopra la scritta ALMAR, che passa al carattere Marcellus (decisioni di Michela, 17/12/2026).
- **Tono:** elegante, italiano, glocal. Si dà del tu al cliente. Il brand non è economico né banale.
- **Espressioni proprie:** «local by local», «glocal», «Can't wait to *sea* you» (chiusura nel footer). «For dreamers» è stato tolto dal sito (dicembre 2026).
- **Parole vietate:** «esperienza unica», «angolo di paradiso», «mare cristallino», «scopri», «eleva», e in generale ogni formula da brochure turistica. Il copy nomina luoghi, durate e cosa è incluso.
- **In italiano** si scrive sempre «alla boa», mai «alla fonda».
- **Divieti di stile:** il sito non deve sembrare fatto con l'AI. Niente sfumature viola-blu, effetto vetro, icone generiche o emoji, hero centrato con tre card sotto, testimonianze inventate, immagini stock o generate.
- **Direzione grafica scelta (17/12/2026):** «Orizzonte», in `brand/tavola-stile/` (blu notte e latte, Bodoni Moda e Figtree, impaginazione da rivista). Sostituisce le palette acqua e navy quando sarà applicata.
- **Colori (fino ad allora):** due palette in prova, acqua e navy (`site/css/palette-acqua.css` e `palette-navy.css`); la scelta finale è di Michela.
- **Caratteri:** scelti da Michela: Bebas Neue per i titoli, Gambetta per i corsivi, Figtree per i testi.
- **Disegni:** i segni disegnati a mano di Almar, uno per sezione.
- **Movimento:** solo dove Michela l'ha chiesto (elenco in CLAUDE.md): video della barca in apertura, disegni che oscillano, schede e foto al passaggio del mouse, foto che scorrono in «Local, by local», titolo della home con la destinazione che cambia.
- **Riferimenti dichiarati:** positanocharter.com (struttura delle pagine, riferimento principale); rgyachtdreamsrl.com, pagina Costiera Amalfitana (sezione destinazioni); labellavitamalficharter.com (impressione generale); elitevillas.it (livello di posizionamento); nautilusibiza.com/en (la mappa disegnata in home con i percorsi come anteprima delle esperienze). Da non imitare: lucibello.it, pagina noleggio barche Positano (sembra economico e fatto con l'AI); caprichrter.it (informazioni complete ma organizzate male).
- **Metodo di lavoro:** ogni fase (sitemap, direzione creativa, wireframe, design, testi, sviluppo) si chiude con l'approvazione di Michela.

## Evidence on Hand

- **Foto e video reali:** nella cartella Google Drive del progetto, https://drive.google.com/drive/folders/17aytvk9BAdxtgcXLe7FRJQKVMOPFr45g. Foto delle esperienze anche in Wix Bookings.
- **Mancano le foto dei luoghi:** Forio, Punta Imperatore, Sorgeto, Cartaromana, Lacco Ameno, San Montano, Furore, Ventotene. Mancano anche i ritratti di equipaggio e skipper. Il budget per un fotografo è da definire.
- **Mappe dei percorsi:** generate da dati reali delle coste (`tools/build_maps.py`).
- **Assenti, da non inventare:** recensioni, testimonianze, numeri di clienti, premi, testi esistenti da riusare.

## Product Principles

1. **Concreto prima che evocativo.** Ogni esperienza dice dove si va, per quanto tempo, cosa è incluso e il prezzo «da» per la barca intera.
2. **Togliere le paure prima della richiesta.** Meteo, cancellazione, inclusioni e itinerario devono essere chiari prima di scrivere e prima di pagare.
3. **Due strade sempre aperte.** Mandare la richiesta per una giornata della carta, oppure parlare con una persona su WhatsApp per una giornata su misura.
4. **Parlare anche a chi consiglia.** Un concierge o una piattaforma deve trovare tutto ciò che serve per raccomandare Almar senza dover chiedere.
5. **Solo materiale vero.** Foto reali, dati confermati, segnaposto visibili dove manca qualcosa.
