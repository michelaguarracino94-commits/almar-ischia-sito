# Brand board: una sola tavola con logo, colori, caratteri, disegni, voce e tutte le prove,
# per vedere il marchio nell'insieme. Scrive brand/board/board.html; poi render.js fa PNG e PDF.
# Uso, dalla cartella del progetto:  python3 brand/board/genera.py && node brand/board/render.js
import pathlib, re

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
SEGNI = ROOT / "social" / "sorgente" / "segni"


def segno(nome, cls="segno"):
    src = (SEGNI / f"{nome}.svg").read_text()
    return re.sub(r"<svg ", f'<svg class="{cls}" aria-hidden="true" ', src, count=1)


# I colori: quelli del brand (stampa, Instagram, anteprima navy) e, in piccolo, l'alternativa acqua del sito.
NAVY = [
    ("blu notte", "#0D1B2A", "#fff"),
    ("blu", "#1B263B", "#fff"),
    ("blu mare", "#3D5A80", "#fff"),
    ("blu grigio", "#4B6B7C", "#fff"),
    ("cielo", "#C8D9E6", "#0D1B2A"),
    ("sabbia", "#F2EFE7", "#0D1B2A"),
]
ACQUA = [
    ("bianco", "#FFFFFF"),
    ("sabbia chiara", "#F0E6DA"),
    ("acqua chiara", "#D4E1E2"),
    ("nocciola", "#A8916B"),
    ("acqua scura", "#4C6769"),
    ("inchiostro", "#2B2B2A"),
]

DISEGNI = ["sole", "barca", "onde", "onda", "conchiglia", "conchiglietta", "ventaglio", "ostrica", "perla",
           "stella", "stella2", "granchio", "cavalluccio", "anemone", "spirale", "limone", "limoni", "uva",
           "gelato", "telo", "salvagente"]

VIDEO = ["ischia", "scia", "capri", "prua", "positano", "fiancata"]

DECIDERE = [
    ("Colori del sito", "acqua o navy. La stampa, Instagram e la ceramica usano già i blu: con navy tutto il marchio parla la stessa lingua."),
    ("Logo", "resta il sole sopra ALMAR, oppure una A che sia anche vela e onda, disegnata a mano come i disegni."),
    ("Corsivo", "il sito usa Gambetta, le prove di stampa e Instagram Newsreader al suo posto: da portare tutto a Gambetta."),
    ("Caratteri in più", "DM Mono e Yellowtail (cancelleria), Nothing You Could Do (ceramica). Al massimo uno «a mano», oppure nessuno."),
    ("Stile della stampa", "ceramica (fondo crema, un disegno solo, bordo a pennello) o carta da regalo (disegni fitti, macchina da scrivere)."),
]


def logo(cls=""):
    """Primario: il sole sopra il nome, ISCHIA piccolo sotto."""
    return f'<div class="logo {cls}">{segno("sole")}<b>Almar</b><small>Ischia</small></div>'


def logo2():
    """Secondario: in riga, per la testata del sito, le firme e le cose basse e larghe."""
    return f'<div class="logo2">{segno("sole")}<b>Almar</b><i></i><small>Ischia</small></div>'


def logo3(tondo=False):
    """Logo singolo: il sole da solo; nel tondo per l'immagine del profilo e l'icona del sito."""
    return f'<div class="logo3{" tondo" if tondo else ""}">{segno("sole")}</div>'


LOGHI = [
    ("Primario", logo(), "Il marchio intero. Su tutto quello che ha spazio: la home, i biglietti, la ceramica, le cartoline."),
    ("Secondario", logo2(), "In riga, per gli spazi bassi e larghi: la testata del sito, la firma delle email, le conferme."),
    ("Logo singolo", logo3(), "Il sole da solo, quando il nome si legge già vicino o non serve: i sottobicchieri, il timbro, i dettagli."),
]


html = f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>Almar · brand board</title>
<link rel="stylesheet" href="stile.css"></head>
<body><main class="board">

<header class="top">
  <div class="mark">{segno("sole")}<span>Almar · brand board</span></div>
  <p>Marina di Forio, Ischia · dicembre 2026 · loghi, colori, caratteri, disegni, voce e le prove, in una tavola</p>
</header>

<section class="riga r0">
  <h2>Logo</h2>
  <div class="suite">
    {"".join(f'<div class="pezzo"><span class="uso">{n}</span><div class="tile chiaro">{l}</div><div class="tile scuro">{l}</div><p class="nota">{d}</p></div>' for n, l, d in LOGHI)}
  </div>
  <div class="usi">
    <figure><div class="avatar">{logo3(True)}</div><figcaption>Profilo Instagram</figcaption></figure>
    <figure><div class="fav"><span>{logo3(True)}</span><span class="piccolo">{logo3(True)}</span></div><figcaption>Icona del sito, 64 e 32 px</figcaption></figure>
    <figure><div class="spazio">{logo()}<i class="m"></i></div><figcaption>Spazio libero intorno, proposta: almeno l'altezza del sole</figcaption></figure>
  </div>
  <p class="nota">Tutti e tre vengono dallo stesso sole disegnato a mano e dallo stesso ALMAR in Bebas Neue spaziato. Un colore solo per volta: blu notte su chiaro, bianco su blu notte.</p>
</section>

<section class="riga r1">
  <div class="blocco b-colori">
    <h2>Colori</h2>
    <div class="bande">
      {"".join(f'<div class="banda" style="background:{c};color:{t}"><b>{n}</b><span>{c}</span></div>' for n, c, t in NAVY)}
    </div>
    <p class="nota">I blu di Almar: stampa, Instagram, ceramica, cartoline e anteprima navy del sito.</p>
    <div class="alt">
      <span class="alt-t">Anteprima acqua del sito, in alternativa</span>
      <div class="chips">{"".join(f'<i style="background:{c}" title="{n} {c}"></i>' for n, c in ACQUA)}</div>
      <span class="alt-n">{" · ".join(n for n, c in ACQUA)}</span>
    </div>
  </div>

  <div class="blocco b-caratteri">
    <h2>Caratteri</h2>
    <div class="font f-bebas"><span class="uso">Titoli · Bebas Neue</span><p>Il Golfo di Napoli</p></div>
    <div class="font f-gambetta"><span class="uso">Corsivi · Gambetta</span><p>dal mare</p></div>
    <div class="font f-figtree"><span class="uso">Testi · Figtree</span>
      <p>Giornate private in barca da Marina di Forio o dal pontile del tuo hotel, in tutto il Golfo. Fino a 10 ospiti, un solo gruppo a bordo.</p></div>
  </div>
</section>

<section class="riga r2">
  <div class="blocco b-disegni">
    <h2>Disegni</h2>
    <div class="segni">{"".join(f'<figure>{segno(n)}<figcaption>{n}</figcaption></figure>' for n in DISEGNI)}</div>
    <p class="nota">Ventuno segni tratti dai fogli di disegni di Almar. Uno per sezione nel sito, fitti nella cancelleria, da soli al centro nella ceramica.</p>
  </div>

  <div class="blocco b-voce">
    <h2>Voce</h2>
    <ul class="frasi">
      <li><span class="g">Local, by local.</span></li>
      <li><span class="b">Il Golfo di Napoli,</span> <span class="g">dal mare</span></li>
      <li><span class="g">Buon mare!</span></li>
      <li><span class="g">Can't wait to <em>sea</em> you</span></li>
    </ul>
    <p class="nota">Si dà del tu. Italiano e inglese, sempre tutti e due. «Alla boa», mai «alla fonda».</p>
    <p class="nota no">Mai: esperienza unica · angolo di paradiso · mare cristallino · scopri · eleva</p>
  </div>
</section>

<section class="riga r3">
  <h2>Nel digitale</h2>
  <div class="digitale">
    <figure class="sito"><img src="immagini/sito-navy.jpg" alt=""><figcaption>Sito, anteprima navy</figcaption></figure>
    <figure class="sito"><img src="immagini/sito-acqua.jpg" alt=""><figcaption>Sito, anteprima acqua</figcaption></figure>
    <figure class="ig"><img src="../../social/instagram-lancio/post/p01-marchio-it.jpg" alt=""><figcaption>Instagram, primo post</figcaption></figure>
  </div>
  <div class="video">
    {"".join(f'<img src="immagini/video-{v}.jpg" alt="">' for v in VIDEO)}
  </div>
  <p class="nota">Il video in apertura: tre luoghi del Golfo e la barca, uno dopo l'altro, 14 secondi a tutta larghezza.</p>
</section>

<section class="riga r4">
  <h2>Sulla carta</h2>
  <div class="carta">
    <figure><img src="../biglietti/anteprima.png" alt=""><figcaption>Biglietto da visita</figcaption></figure>
    <figure><img src="../ceramica/composizione.jpg" alt=""><figcaption>Ceramica dipinta · con i sottobicchieri</figcaption></figure>
    <figure><img src="../cancelleria/composizione.jpg" alt=""><figcaption>Cancelleria «carta da regalo»</figcaption></figure>
    <figure><img src="../cartoline/composizione.jpg" alt=""><figcaption>Cartoline per gli ospiti</figcaption></figure>
  </div>
</section>

<section class="riga r5">
  <h2>Da decidere</h2>
  <ol class="decidere">
    {"".join(f'<li><b>{t}</b> {d}</li>' for t, d in DECIDERE)}
  </ol>
</section>

<footer class="piede"><span class="g">Can't wait to <em>sea</em> you</span><span>@almar.ischia</span></footer>
</main></body></html>
"""

(HERE / "board.html").write_text(html)
print("board.html")
