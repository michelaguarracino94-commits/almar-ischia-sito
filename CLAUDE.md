# Almar Ischia — istruzioni per Claude

Sito di Almar Ischia (charter, tour e transfer da Marina di Forio). Leggi `docs/brief.md` prima di lavorare e `README.md` per la struttura dei file.

## Regole del progetto

- Il risultato non deve sembrare fatto con l'AI: niente stile o frasi generiche, nessun dato inventato.
- Tono elegante, italiano, glocal; si dà del tu.
- Parole vietate: «esperienza unica», «angolo di paradiso», «mare cristallino», «scopri», «eleva».
- In italiano sempre «alla boa», mai «alla fonda».
- I dati mancanti restano come [segnaposto tra parentesi quadre]: chiedi, non inventare prezzi, tempi, nomi o recensioni.
- Lavoriamo per fasi e ogni fase si chiude con l'approvazione di Michela.
- Michela non è tecnica: spiega in italiano semplice, senza gergo.
- Direzione di design B «Editoriale elegante», senza animazioni, tranne dove Michela le chiede (il blocco «Local, by local» con le foto che scorrono; le sezioni della home che entrano allo scorrimento; nelle anteprime ardesia, cipria e acqua: video della barca in apertura, disegni che oscillano, schede e foto che reagiscono al passaggio del mouse). Token in `site/css/almar.css` (bg #FAF8F4, ink #121417, accento #7A5C2E; Cormorant Garamond + Jost; nelle anteprime ardesia, cipria e acqua Michela ha scelto Bebas Neue per i titoli, Gambetta per i corsivi, Figtree per i testi).
- Palette scelte da Michela (12 dicembre 2026): si lavora solo sulle anteprime `anteprima/acqua/` e `anteprima/navy/` (costruite da `tools/build_palette.py`, colori in `site/css/palette-acqua.css` e `palette-navy.css`). Le altre anteprime di palette non si toccano più.
- Ogni modifica di testo va fatta in inglese e in italiano.

## Wix

- siteId / metaSiteId: `3e8729b0-09b4-42e0-8d78-1d45df25eecc`
- clientId: `d0715e48-02a4-4b1b-a8e3-9941f250766e` (in `site/js/wix/config.js`)
- Sito: https://headless-iuwjxejuwon-michelaguarracino9-1412.wix-site-host.com
- `site/` è identico ai file online. Per pubblicare: con il connettore Wix, `wix.headless.files.patch` per modifiche puntuali o caricamento dei file modificati; controlla prima che online non ci siano modifiche più recenti.
- `site/js/wix/` sono i moduli Bookings installati da Wix: non modificarli.
- 17 servizi Bookings, tutti APPOINTMENT con approvazione manuale e prezzo CUSTOM. Il testo inglese e il prezzo «From …» stanno in Wix; l'italiano sta in `site/js/it.js` per slug.
- Prezzi IVA inclusa (bassa apr/mag/ott/nov · media giu/set · alta lug/ago): Ischia 1500/2000/2300; Ischia e Procida 1700/2200/2500; Capri 1950/2600/3000; Amalfi e Positano 2300/3050/3500; Ventotene 2300/3050/3500; Sunset 400/800/1000; Cena a Procida 500/900/1100. Pranzo a bordo +€200 a barca. Transfer: solo WhatsApp, preventivo su richiesta, 24 ore su 24.
- Pagamento: acconto 30% alla conferma, saldo 24 ore prima. Meteo: avviso entro 24 ore prima, prima del saldo; si ripianifica salvo disponibilità o si rimborsa.

## Controlli

- `node --check` su ogni file JS modificato.
- Le mappe si rigenerano con `python3 tools/build_maps.py` (richiede shapely e numpy).
