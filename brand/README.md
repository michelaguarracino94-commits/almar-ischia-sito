# Almar · prove di brand

Tutte le prove di immagine del marchio in un solo posto: logo, biglietti, gadget (cappellini, magliette…) e grafiche varie.
Ogni prova ha una cartella sua e una riga qui sotto, con lo stato: **da valutare**, **approvata** o **scartata**.

Le basi comuni stanno nel sito e nei materiali Instagram, e ogni prova le riprende da lì:

- colori: blu notte #0D1B2A, blu #1B263B, blu mare #3D5A80, blu grigio #4B6B7C, cielo #C8D9E6, sabbia #F2EFE7;
- caratteri: Bebas Neue per i titoli, Figtree per i testi, il corsivo Gambetta (nelle prove c'è Newsreader al suo posto);
- disegni a mano: `social/sorgente/segni/` (21 disegni: sole, barca, conchiglie, limoni, onde…);
- logo di oggi: il sole sopra ALMAR, con ISCHIA piccolo sotto.

## Le prove

| Data | Prova | Stato | Dove |
|---|---|---|---|
| 14 dic 2026 | Lancio Instagram: 9 post, 4 gruppi di storie, copertine in evidenza | da valutare | `social/instagram-lancio/` (piano e immagini) |
| 15 dic 2026 | Biglietto da visita: fronte con i disegni accennati, retro con il sole e i contatti | da valutare | `brand/biglietti/` |
| 15 dic 2026 | Confronto logo: il sole, la spirale e la A a vela | da valutare | solo nella [galleria](https://claude.ai/artifact/WyNTL4LFq6WWw5XLoGrLXS) |
| 15 dic 2026 | Cancelleria nello stile «carta da regalo»: biglietto, conferma di prenotazione, carta del mare | da valutare | `brand/cancelleria/` |
| 15 dic 2026 | Ceramica dipinta: biglietti, sottobicchieri, conferma di prenotazione, carta del mare | da valutare | `brand/ceramica/` |
| 15 dic 2026 | Cartoline da dare agli ospiti: sei fronti e il retro da scrivere e spedire | da valutare | `brand/cartoline/` |
| 16 dic 2026 | Brand board: logo, colori, caratteri, disegni, voce, tutte le prove e le scelte ancora aperte in una tavola | da valutare | `brand/board/` |
| — | Cappellini | da fare | — |

## Note sulle prove

**Biglietto da visita.** 85 × 55 mm con 3 mm di abbondanza, PDF vettoriale per la tipografia. Mancano i contatti (tra parentesi quadre in `brand/biglietti/genera.py`). Da chiarire con la tipografia: colori RGB o CMYK/Pantone.

**Confronto logo.** La spirale e la A a vela vengono da immagini di riferimento di altri marchi: le ho usate solo per valutare la direzione e non sono salvate nel progetto. Conclusione proposta: la direzione più forte è una A di Almar che sia anche vela e onda, disegnata da una persona nello stile a mano dei disegni; fino ad allora resta il sole.

**Cancelleria.** Ripresa l'impostazione di due foto di riferimento (inviti con disegni fitti come carta da regalo, caratteri da macchina da scrivere, mappa disegnata, saluto in corsivo), con i colori e i disegni Almar. Tutto a un solo inchiostro, il blu mare #3D5A80, su carta bianca, cielo o sabbia. Caratteri nuovi solo per questa prova: DM Mono e Yellowtail (in `brand/cancelleria/caratteri/`). Il saluto è «Buon mare!», in italiano anche nelle versioni inglesi. La conferma mostra come esempio il giro dell'isola: la mappa si può fare per ogni uscita del sito. La carta del mare usa i prezzi delle tre stagioni e il pranzo a bordo a € 200 (da confermare se va scritto). Si rifà con `python3 brand/cancelleria/genera.py && node brand/cancelleria/render.js`.

**Ceramica.** Ripresa l'impostazione di tre foto di riferimento (piatti dipinti a mano e sottobicchieri): fondo crema, un solo disegno al centro, un bordo blu irregolare come tirato col pennello, una scritta a mano, e un pezzo blu notte col logo. Quattro fronti diversi per i biglietti, come un servizio di piatti; quattro sottobicchieri da 95 mm; la mappa dell'uscita dentro un piatto a festoni. Carattere a mano solo per questa prova: Nothing You Could Do (in `brand/ceramica/caratteri/`); per il resto i caratteri del sito. Si rifà con `python3 brand/ceramica/genera.py && node brand/ceramica/render.js`.

**Cartoline.** Nello stile della ceramica, 148 × 105 mm con 3 mm di abbondanza. Sei fronti: «Saluti da Ischia» con la mappa del giro dell'isola, la barca, il tramonto, i limoni, «alla boa» con i disegni intorno, e una blu notte col logo. Le scritte dei fronti sono in italiano anche per gli stranieri; sul retro ogni cartolina è spiegata in italiano e in inglese, con lo spazio per il messaggio, il francobollo e l'indirizzo. Il PDF alterna fronte e retro per la stampa. Si rifà con `python3 brand/cartoline/genera.py && node brand/cartoline/render.js`.

**Brand board.** Una tavola sola (2400 px di larghezza, PNG e PDF) per vedere il marchio nell'insieme: logo primario, secondario (in riga) e singolo (il sole), chiari e scuri, con il profilo Instagram, l'icona del sito e lo spazio libero intorno; i sei blu (e in piccolo la palette acqua del sito), Bebas Neue, Gambetta e Figtree, i 21 disegni, le frasi di Almar, il sito, il video in apertura, Instagram e le quattro prove di stampa. In fondo le cinque scelte ancora da fare. Il corsivo Gambetta è in `brand/board/caratteri/` (Fontshare, gratuito anche per uso commerciale). Si rifà con `python3 brand/board/genera.py && node brand/board/render.js`.

Disegni, pennello, mappa e testi in comune tra le prove stanno in `brand/comune.py`.

## Come si aggiunge una prova

1. Una cartella nuova in `brand/` (per esempio `brand/cappellini/`).
2. Una riga nella tabella qui sopra.
3. Le immagini nella galleria privata «Almar · prove di brand»: https://claude.ai/artifact/WyNTL4LFq6WWw5XLoGrLXS (si aggiorna a ogni prova).
