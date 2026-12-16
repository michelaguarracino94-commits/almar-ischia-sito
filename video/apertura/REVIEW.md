# Revisione del video in apertura (16/12/2026)

Fatta con i comandi di revisione di HyperFrames: `check --include-unmounted --json`, `snapshot --review` (fogli in `review/`, non salvati su GitHub) e prova sulle pagine online di acqua e navy, computer e telefono, con il titolo e il logo del sito sopra il video.

## Misurato
- `check`: nessun errore. Avvisi: il video è muto (voluto); `telefono.html` non è montato da `index.html` (voluto: è un video a parte, si crea con `render -c`).
- Tagli: tutti e 5 netti, nessun fotogramma nero o doppio.
- Luminosità media dietro il titolo (0–255, il titolo è bianco): Capri 46, cruscotto 134, scia 146, prendisole 160; sul telefono, dietro «Marina di Forio · Ischia» sul prendisole, 196.

## Note
- P0 · t=7–9 s · computer · titolo bianco sopra il prendisole color crema: «dal mare» e «Marina di Forio · Ischia» si leggono poco → scurire un po' la clip in basso o inquadrarla più in alto (più mare, meno cuscino) · resta la clip.
- P1 · t=11,5–14 s · telefono · in alto si legge il marchio «LOWRANCE» dell'ecoscandaglio, un marchio di altri in apertura → inquadrare più in basso o usare un'altra clip della barca.
- P1 · t=11,5–14 s · computer · la scritta «Fratelli Aprea» finisce sotto il logo ALMAR e i due si sovrappongono → spostare l'inquadratura.
- P1 · t=2,5–4,5 s · computer · titolo bianco sopra la schiuma bianca: si legge, ma al limite → stesso intervento del prendisole.
- P2 · Ischia: il drone si muove pochissimo nei 2,5 s, la prima inquadratura sembra quasi ferma.

## Non controllato
- Il sito su un telefono vero (solo simulato nel browser).
- La velocità di caricamento su rete mobile.

## Seconda revisione, dopo le correzioni (16/12/2026)
Stessi comandi (`check`, `snapshot --review`, `measure`) e stessa prova sulle pagine online.
- Luminosità dietro il titolo sul computer: scia 146 → 111, prua 160 → 125, ultima clip della barca 134 → 110. Il titolo si legge su tutte le inquadrature.
- Il marchio «LOWRANCE» e la sovrapposizione con «Fratelli Aprea» non ci sono più: la clip del cruscotto è stata tolta.
- Resta (P2): sul telefono, durante la prua (7–9 s), la scritta piccola «Marina di Forio · Ischia» in fondo passa sopra il cuscino chiaro. Il titolo grande sta nel riquadro bianco e non ne risente.
- Resta (P2): sul computer, a 8 s, «dal mare» tocca il bordo del cuscino; si legge.
