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

## Testi e bottoni sopra il video (16/12/2026)
Controllati con l'elenco di HyperFrames dei segni tipici di un lavoro generato («BANNED by default» in `spec.md`, «Tells» in `story.md` §8, «Defaults that look generated» in `motion.md`), con `snapshot --zoom .hero` sulla pagina online e con il CSS online (`venezia.css`, `rifinitura.css`, `editoriale.css`).
- P0 · all'apertura logo, titolo e «Marina di Forio · Ischia» entrano uno dopo l'altro sfumando e salendo (`venezia.css`, animazione `up`). È il segno più tipico, e Michela non l'ha chiesto → apparire subito, fermi, insieme al video.
- P1 · il titolo che cambia: ogni parola sfuma e sale di 0,25 em (`rifinitura.css`, `.rot`) → cambio netto, nello stesso istante del taglio del video.
- P1 · a destra un bottone tondo con la freccia e la scritta «Prenota una giornata» ruotata in verticale, molto piccola; a sinistra «MENU» ruotato. Bottoni tondi ed etichette piccole ruotate sono modelli da template → un bottone rettangolare con la scritta orizzontale, come «Prenota» sul telefono.
- P1 · testo: «Prenota» / «Book a day» promette una prenotazione, ma il sito manda una richiesta → «Richiedi una giornata» / «Request a day» (da decidere con Michela).
- P2 · su computer il logo compare due volte: piccolo in alto a sinistra e grande al centro.
- Tenuti: Gambetta corsivo per «dal mare», Bebas Neue, «ISCHIA» spaziato sotto il logo: sono scelte di Michela e parte del marchio, non impostazioni predefinite.

## Decisioni di Michela (16/12/2026)
- Sì: niente entrata a cascata; il titolo cambia di colpo insieme al taglio del video; «Richiedi» / «Request» al posto di «Prenota» / «Book» sui bottoni.
- No: il bottone laterale rettangolare. Resta il bottone tondo con la freccia e la scritta in verticale.

## Colori: clip dei luoghi e clip della barca (16/12/2026)
`media-treatment --analyze` su ogni clip: le clip gratuite hanno neri pieni (minimo 6–10 su 255) e bianchi al massimo (255), Capri molto saturo (27); le clip della barca hanno neri più morbidi (14–23), bianchi più bassi (224–236) e mare turchese. Tre proposte in `grade/grades.json` (A leggero, B medio, C turchese), confrontate con `grade-compare` su Capri, Ischia e Positano. In attesa della scelta di Michela.
- Scelta di Michela: B medio. Applicata con `media-treatment --apply` a Ischia, Capri e Positano (computer e telefono). `check` senza errori, `snapshot --review` controllato: luoghi e barca ora hanno lo stesso tono. Video rifatto; pubblicato il 16/12/2026 (computer 600071_08201d86bbd94acdae5edd8af014644f, telefono 600071_24c69c48836741f2aaff7b05f75358ba).
