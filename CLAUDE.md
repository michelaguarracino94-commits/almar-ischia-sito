# Almar Ischia — istruzioni per Claude

Sito di Almar Ischia (charter, tour e transfer da Marina di Forio). Leggi `docs/brief.md` e `PRODUCT.md` prima di lavorare e `README.md` per la struttura dei file.

## Dove si lavora

- Il lavoro sul sito è nel ramo `redesign-mare`. `main` è fermo alla prima versione.
- Online c'è ancora il sito «vecchio» (`site/index.html`, `site/it.html` e le pagine principali): prezzi visibili e prenotazione con il calendario di Wix Bookings.
- La nuova direzione è nelle anteprime. Dal 12 dicembre 2026 il risultato da curare è **solo** `site/anteprima/acqua/` e `site/anteprima/navy/`: Michela deve ancora scegliere tra le due palette. Le altre anteprime di palette (sabbia-forme, ardesia, cipria, avorio, mare, retro, riviera, corallo, scoglio, ghiaccio, oceano, capri, nuova) non si rigenerano e non si toccano più.
- Le pagine si generano a catena, e le modifiche vanno nello script giusto, non a mano nelle pagine generate (si perderebbero alla rigenerazione):
  1. `tools/build_pages.py` → pagine di base in `site/anteprima/`
  2. `tools/build_azzurro.py` (regole in `tools/azzurro_rules.json`) → `site/anteprima/azzurro/`, che è la base di acqua e navy: non va abbandonata
  3. `tools/build_palette.py` (più i file che legge, come `tools/costiera_copy.json`) → `site/anteprima/acqua/` e `navy/`. Le scelte del 12 dicembre stanno qui.
- Altri rami di sessioni di Claude: `claude/dazzling-bohr-st4k5k` (materiali di brand: biglietti, cartoline, cancelleria, post Instagram), `claude/jolly-maxwell-e7eyoi` (skill Founder). Non fanno parte del sito.

## Regole del progetto

- Il risultato non deve sembrare fatto con l'AI: niente stile o frasi generiche, nessun dato inventato.
- Tono elegante, italiano, glocal; si dà del tu. Frase di chiusura nel footer: «Can't wait to *sea* you». «For dreamers» è stato tolto dal sito.
- Parole vietate: «esperienza unica», «angolo di paradiso», «mare cristallino», «scopri», «eleva».
- In italiano sempre «alla boa», mai «alla fonda».
- I dati mancanti restano come [segnaposto tra parentesi quadre]: chiedi, non inventare prezzi, tempi, nomi o recensioni.
- Lavoriamo per fasi e ogni fase si chiude con l'approvazione di Michela.
- Michela non è tecnica: spiega in italiano semplice, senza gergo.
- Ogni modifica di testo va fatta in inglese e in italiano.

## Scelte della nuova direzione (anteprime acqua e navy, 12 dicembre 2026)

- **Niente prenotazione diretta né calendario.** Al posto di Wix Bookings c'è un modulo di richiesta (`site/js/richiesta.js`, modulo Wix Forms «Richiesta Almar»): l'ospite sceglie un'uscita della carta o una richiesta libera, la data, quante persone e, per le giornate intere, se vuole il pranzo a bordo. Le richieste arrivano nella dashboard di Wix (Moduli e contatti). Accanto c'è l'opzione «Chiedi su WhatsApp»: il numero non c'è ancora ([numero WhatsApp] in `richiesta.js`).
- **Prezzi:** nessun prezzo in home. Nelle pagine delle uscite solo il prezzo «da», per la barca intera, IVA inclusa, in bassa stagione (aprile, maggio, ottobre, novembre). Il pranzo a bordo è «a prezzo fisso», senza cifra.
- **Ospiti:** fino a 10 a bordo. L'imbarco è da Marina di Forio o dal pontile dell'hotel, in tutto il Golfo.
- **Meteo:** una sola frase, uguale ovunque.
- **Testi rivisti da Michela:** Amalfi e Positano sono bagni al largo della costa; lo sbarco (qui e ovunque) si fa su richiesta e il costo del porto è a parte (Michela, 17/12); Ischia e Procida fanno il giro completo con bagno davanti alla Corricella; la mezza giornata è il giro completo con meno soste; il tramonto (giro serale) va dalle 18:00 alle 21:30; le giornate intere partono circa alle 09:30 e durano circa 7 ore; la mezza giornata è 09:30–13:00 o 13:30–17:00; niente numero di bagni né ore precise; «fino a 10 ospiti» senza «un solo gruppo» (Michela, 21/12); la cena rientra entro le 23:00; la barca è lunga 10,9 m; a bordo si parla italiano e inglese.
- **Partner:** nella pagina partner c'è il noleggio di più giorni (gli ospiti in hotel, la barca resta al porto a loro disposizione).
- **Instagram:** profilo `almar.ischia`, con un'anteprima del profilo in home e l'icona nel footer.
- **Footer:** niente link alle pagine; solo Instagram e i dati legali, ancora come segnaposto (ragione sociale, sede, P. IVA, REA, privacy e cookie policy).
- **Home:** titolo con la destinazione che cambia («Il Golfo di Napoli, dal mare»); mosaico con foto della barca solo da fuori.

## Design

- **Fase grafica (dal 17 dicembre 2026):** Michela ha scelto la direzione **Orizzonte** della tavola di stile (`brand/tavola-stile/`): blu notte #13233A, fondo bianco neutro #F6F6F4 (il latte #F5F1EA tirava al giallo: tolto il 18/12), pietra #DADAD5, ottone #A8834B solo per i dettagli; titoli e testi d'accento in **Marcellus**, lo stesso carattere della scritta del logo, **senza corsivo** (scelta di Michela del 19/12: troppo corsivo; prima c'era il Bodoni Moda «irrobustito»); le parole in evidenza nei titoli si distinguono solo per il colore; testi in Figtree; impaginazione da rivista. **Il logo resta il sole disegnato a mano di sempre**, sopra la scritta ALMAR in **Marcellus** (scelta di Michela, 17/12), con ISCHIA piccolo sotto in Figtree: non si propongono loghi nuovi. Le regole vanno costruite come variabili, perché alla fine Michela potrebbe voler vedere il sito anche con le direzioni Terracotta e Pompei. Le scelte qui sotto su caratteri e palette acqua/navy valgono fino a quando la nuova grafica non le sostituisce. Domande e critica: `docs/risposte-grafica.md`, `docs/critica-grafica.md`.

- **Regole e confronto (19/12/2026):** in `site/css/orizzonte.css` colori, caratteri e movimento stanno solo nel blocco `:root` in cima, con il nome del ruolo (`--ink`, `--bg`, `--dark` per i fondi scuri, `--action` per i bottoni, `--acc` e `--acc-t` per l'ottone): nel resto del file non si scrivono colori a mano. `orizzonte-terracotta.css` e `orizzonte-pompei.css` cambiano solo quei colori, sempre su fondo bianco (Michela: «lo sfondo mi piace sempre bianco»), e `build_orizzonte.py` genera le copie per il confronto in `site/anteprima/orizzonte-terracotta/` e `orizzonte-pompei/`. La scelta resta Orizzonte finché Michela non dice altro.
- **Orizzonte, impianto (18/12/2026):** anteprima in `site/anteprima/orizzonte/`, generata da `tools/build_orizzonte.py` (testi in `tools/orizzonte_uscite.py` e `tools/orizzonte_pagine.py`, stili in `site/css/orizzonte.css`). Su computer due fasce laterali bianche: a sinistra logo e menu, a destra il bottone tondo ottone «Richiedi una giornata». Pagine corte, sul modello della scheda camera di Villa Flori (circa 3 schermate). Home: video, carosello di tutte le giornate con frecce (senza prezzi), il pranzo, la barca, «Local, by local», chiusura. Il modulo di richiesta si apre in un pannello laterale dal bottone «Richiedi». Moodboard «dolce vita» (fondo caldo, righe, grana) provata e scartata.
- Caratteri scelti da Michela: Bebas Neue per i titoli, Gambetta per i corsivi, Figtree per i testi.
- Stili delle anteprime: `site/css/palette-acqua.css` e `palette-navy.css` (colori), più `venezia.css`, `caratteri.css` e `rifinitura.css`, comuni a tutte e due. `site/css/almar.css` (Cormorant Garamond + Jost) vale per il sito online.
- Un disegno di Almar per ogni sezione (i segni vettoriali tratti dai suoi fogli di disegni).
- Animazioni solo dove Michela le ha chieste: video della barca in apertura (quattro clip in sequenza al centro, una a sinistra e una a destra, tutte dalla cartella Drive e caricate in Wix Media; sui telefoni i video laterali non si caricano), disegni che oscillano, schede e foto che reagiscono al passaggio del mouse, il blocco «Local, by local» (foto ferme dal 22/12: Michela, «non deve muoversi»), il titolo della home che cambia destinazione. Niente altro.
- Riferimenti e divieti di stile: in `PRODUCT.md`.
- **Movimento (22/12/2026):** anteprima `site/anteprima/orizzonte-movimento/` con effetti «esagerati» da ridurre insieme a Michela; tutti in `site/css/orizzonte-movimento.css` e `site/js/orizzonte-movimento.js`, numerati M1…M19. Già tolti: l'accelerazione e lo scorrimento di «Local, by local», l'onda sotto «sea» (ora solo inclinata). Il bottone tondo respira lentamente.
- Video: si lavora sempre con la skill HyperFrames (progetto in `video/apertura/`). Per le revisioni si usano i suoi comandi di controllo: `check`, `snapshot --review`, `measure`, e il risultato va in `video/apertura/REVIEW.md`.

- **Regole delle uscite (29/12/2026, Michela; superano prezzi, orari e testi scritti altrove in questo file):** nessun prezzo sul sito, solo «su richiesta»; ormeggio mai incluso; nessuna uscita prevede lo sbarco, tranne Sant'Angelo e Ischia Ponte e la Cena a Procida (si cena a terra); tassa di sbarco a parte, inclusa solo nella Cena a Procida; giornate intere sempre 7 ore con partenza a scelta tra le 09:00 e le 10:30; tramonto 19:00–22:00, adattato all'ora del tramonto; Cena a Procida 19:00–23:00; modifiche e ore extra su richiesta, salvo disponibilità; un aperitivo sempre incluso, vino incluso con il pranzo a bordo, il resto dalla cantinetta su richiesta; nel giro dell'isola e nella mezza giornata niente «senso antiorario» né tappe con i nomi; nelle altre uscite solo le mete principali, senza sequenza di tappe, con la nota che le soste dipendono dal mare e dal meteo; il conto del ristorante a Procida non è compreso. Transfer in qualsiasi posto del Golfo, non per forza da o per Forio; sulla terraferma porto di Pozzuoli o Mergellina, mai il Beverello. I testi di Orizzonte 2 si cambiano in `tools/orizzonte2_testi.py`.
- **America's Cup (30/12/2026, Michela):** voce propria nel menu in alto, con un colore suo (ottone chiaro `--acc-luce`), e link nel footer; non è più tra le uscite né tra «Le altre giornate», e non va in home. Pagina pensata per le ricerche su Google: testi, date e fonti in `tools/orizzonte2_coppa.py`. Date controllate su americascup.com; le regole 2027 per le barche spettatori non sono ancora uscite: quando escono, aggiornare testo e data. Almar non è un partner dell'evento: la pagina lo dice.
- **Orizzonte 2 (29/12/2026), la versione su cui si lavora:** anteprima `site/anteprima/orizzonte-2/`, generata da `tools/build_orizzonte_2.py`, stili in `site/css/orizzonte-2.css`; riferimento di Michela: hotelcasapavesi.it. Dove differisce dalle voci qui sopra vale questa. Menu in alto, niente fasce laterali né bottone tondo; logo completo con il sole sopra e ISCHIA; home breve (circa 4 schermate e mezza) e misure contenute; i disegni di Almar al posto delle foto piccole (abbinamenti in `SEGNI`), foto vere in apertura, nelle giornate e per la barca; il pranzo è una sezione essenziale su bianco con il disegno di Michela.
- **Movimento di Orizzonte 2 (29/12/2026, Michela: «aggiungi un po di movimento»):** leggero e una volta sola per elemento. Il sole sorge in apertura, le foto si scoprono, titoli e righe salgono, i disegni si tracciano da sinistra, le onde dondolano, su computer le foto delle giornate passano da sole una volta. «Local, by local» e la sezione del pranzo restano fermi (Michela, 29/12: «non far muovere il pranzo per il resto ok»). Con le animazioni disattivate tutto è visibile e fermo. Vale al posto dell'elenco «Animazioni solo dove Michela le ha chieste» qui sopra.
- **Foto di Orizzonte 2 (29/12/2026, Michela: «in alcune parti sono tagliate, altre sono foto brutte»):** le scelte stanno in `tools/build_orizzonte_2.py` (`HERO` aperture, `TALL` accanto alle tappe, `STRIP` fila di quattro verticali, `FOCUS` punto da tenere nel taglio). Una foto verticale non va mai in un riquadro largo. Fuori le foto sfocate e quelle della barca con i palazzi della costa dietro. Sei scatti nuovi dello shooting in `brand/foto-barca/`.
- **Palette (29/12/2026; Michela ha lasciato a noi la scelta finale):** bianco #F6F6F4, blu notte #13233A, teak #7A5236 (un blocco per pagina), pietra chiara #E7E6E1; toni di mare: blu Golfo #3D5A80, foschia #A9BDC6, acqua chiara #D4E1E2; ottone #A8834B solo nei dettagli minimi. Niente sabbia né nocciola: tirano al giallo. Tavola in `brand/palette/`.

## Wix

- siteId / metaSiteId: `3e8729b0-09b4-42e0-8d78-1d45df25eecc`
- clientId: `d0715e48-02a4-4b1b-a8e3-9941f250766e` (in `site/js/wix/config.js`)
- Sito: https://headless-iuwjxejuwon-michelaguarracino9-1412.wix-site-host.com
- Per pubblicare: con il connettore Wix, `wix.headless.files.patch` per modifiche puntuali o caricamento dei file modificati. Controlla prima che online non ci siano modifiche più recenti: il 12 dicembre online c'erano script e stili cambiati fuori dal progetto, poi riallineati.
- `site/js/wix/` sono i moduli installati da Wix: non modificarli.
- Sito online: 17 servizi Bookings, tutti APPOINTMENT con approvazione manuale e prezzo CUSTOM. Il testo inglese e il prezzo «From …» stanno in Wix; l'italiano sta in `site/js/it.js` per slug.
- Prezzi IVA inclusa (bassa apr/mag/ott/nov · media giu/set · alta lug/ago): Ischia 1500/2000/2300; Ischia e Procida 1700/2200/2500; Capri 1950/2600/3000; Amalfi e Positano 2300/3050/3500; Ventotene 2300/3050/3500; Sunset 400/800/1000; Cena a Procida 500/900/1100. Pranzo a bordo +€200 a barca (nelle anteprime: «a prezzo fisso»). Transfer: solo WhatsApp, preventivo su richiesta, 24 ore su 24.
- Pagamento: acconto 30% alla conferma, saldo 24 ore prima. Meteo: avviso entro 24 ore prima, prima del saldo; si ripianifica salvo disponibilità o si rimborsa.

## Plugin del progetto

- In `.claude/settings.json`: frontend-design, hyperframes (video), claude-code-setup, security-guidance, chrome-devtools-mcp, context7 (catalogo ufficiale Anthropic), humanizer e marketing-skills (autori esterni).
- Humanizer e marketing-skills sono bloccati alla versione controllata il 15 dicembre 2026 (`ref` in `settings.json`). Prima di aggiornarli, rileggi cosa contengono: devono restare solo istruzioni, senza hook o server MCP.
- Frontend-design tende ad aggiungere animazioni: qui valgono le regole della sezione Design.

## Controlli

- `node --check` su ogni file JS modificato.
- Le mappe si rigenerano con `python3 tools/build_maps.py` (richiede shapely e numpy).
- Dopo una modifica alle anteprime: rilancia gli script della catena dal punto modificato in giù (`build_palette.py` è sempre l'ultimo), poi controlla le pagine di acqua e navy in inglese e in italiano.
