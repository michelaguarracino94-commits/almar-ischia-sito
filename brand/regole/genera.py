"""Scheda delle regole di Orizzonte (19/12/2026).
Legge i colori dal blocco :root di site/css/orizzonte.css e usa le classi vere del sito,
così la scheda resta sempre uguale al sito. Uscita: brand/regole/regole.html (+ png e pdf con render.js)."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CSS = os.path.join(ROOT, "site", "css", "orizzonte.css")
css = open(CSS).read()
root = css[css.index(":root{"):css.index("}", css.index(":root{"))]
V = dict(re.findall(r"--([a-z0-9-]+):\s*([^;]+);", root))
sole = open(os.path.join(ROOT, "site", "img", "segni", "sole.svg")).read()
sole = re.sub(r"<\?xml[^>]*>", "", sole)

def contrast(a, b):
    def L(h):
        h = h.lstrip("#"); r, g, bb = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
        f = lambda c: c/12.92 if c <= .03928 else ((c+.055)/1.055)**2.4
        return .2126*f(r)+.7152*f(g)+.0722*f(bb)
    x, y = sorted([L(a), L(b)]); return (y+.05)/(x+.05)

COL = [("ink", "Blu notte", "testi, titoli, fondi scuri (video, fasce, footer)", "#F6F6F4"),
       ("bg", "Bianco", "fondo di tutte le pagine", None),
       ("paper", "Bianco pieno", "fasce laterali, schede bianche, modulo", None),
       ("stone", "Pietra", "linee forti e bordi", None),
       ("stone-light", "Pietra chiara", "schede di secondo piano", None),
       ("acc", "Ottone", "solo dettagli: bottone tondo, filetti, sole del logo su fondo scuro", "#13233A"),
       ("acc-t", "Ottone scuro", "numeri piccoli su fondo chiaro", "#F6F6F4"),
       ("error", "Rosso", "solo gli errori del modulo", "#F6F6F4")]
sw = ""
for k, n, r, on in COL:
    h = V[k].strip()
    dark = k in ("ink", "acc", "acc-t", "error")
    c = (" · contrasto %.1f:1" % contrast(h, on)) if on else ""
    sw += f'<div class="sw"><div class="chip" style="background:{h}{";border:1px solid var(--line)" if not dark else ""}"></div><b>{n}</b><code>{h}</code><span>{r}{c}</span></div>'

MOV = [("Titolo della home", "cambia destinazione insieme al taglio del video"),
       ("Foto che si scoprono", "entrano dall'alto quando arrivano sullo schermo · 1,3 s"),
       ("Foto al passaggio del mouse", "si avvicinano appena · 1,2 s"),
       ("Schede", "si alzano di 4 px al passaggio del mouse · 0,5 s"),
       ("Tappe della giornata", "si accendono una alla volta mentre scorri"),
       ("Foto accanto al prezzo e gallerie della barca", "cambiano da sole · ogni 4,5 e 5 s"),
       ("Local, by local", "le foto scorrono piano · un giro in 90 s"),
       ("Modulo di richiesta", "si apre in un pannello laterale · 0,45 s")]
mov = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in MOV)

SI = ["Fondo sempre bianco; il colore lo portano le foto del mare.",
      "Titoli in Marcellus, mai in corsivo: le parole in evidenza cambiano solo colore.",
      "L'ottone solo nei dettagli, mai per i testi su fondo chiaro.",
      "Un solo bottone pieno per sezione; gli altri sono collegamenti sottolineati.",
      "Foto vere di Almar e del Golfo, senza filtri né cornici.",
      "Testi in italiano e in inglese; dati mancanti tra [parentesi quadre]."]
NO = ["Niente prezzi in home.",
      "Niente riquadri con numeri grandi in fila, icone o emoji.",
      "Niente sfumature di colore, ombre forti, angoli arrotondati sulle schede.",
      "Niente scritte piccole in maiuscolo dove non aggiungono informazioni.",
      "Niente animazioni oltre a quelle dell'elenco.",
      "Parole vietate: esperienza unica, angolo di paradiso, mare cristallino, scopri, eleva; mai «alla fonda»."]
si = "".join(f"<li>{x}</li>" for x in SI); no = "".join(f"<li>{x}</li>" for x in NO)

html = f"""<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>Almar · Orizzonte · Scheda delle regole</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=block">
<link rel="stylesheet" href="../../site/css/orizzonte.css">
<style>
body{{background:var(--bg)}} .pg{{width:1600px;margin:0 auto;padding:70px 80px 90px}}
.hd{{display:flex;justify-content:space-between;align-items:end;border-bottom:1px solid var(--line);padding-bottom:34px;margin-bottom:46px}}
.hd h1{{font:400 64px/1 var(--f-title)}} .hd p{{max-width:560px;color:var(--muted)}}
.grid{{display:grid;grid-template-columns:repeat(12,1fr);gap:28px}} .box{{background:var(--paper);padding:34px}}
.box>h2{{font:400 30px/1.1 var(--f-title);margin-bottom:6px}} .box>.k{{color:var(--muted);margin-bottom:22px;display:block}}
.c12{{grid-column:span 12}}.c7{{grid-column:span 7}}.c5{{grid-column:span 5}}.c6{{grid-column:span 6}}.c4{{grid-column:span 4}}.c8{{grid-column:span 8}}
.sws{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}} .sw .chip{{height:92px;margin-bottom:12px}}
.sw b{{display:block;font:400 20px/1.2 var(--f-title)}} .sw code{{font:500 12px/1.6 var(--f-text);letter-spacing:.08em;color:var(--muted)}} .sw span{{display:block;font-size:13px;line-height:1.45;margin-top:4px}}
.prop{{display:flex;height:22px;margin-top:26px;border:1px solid var(--line)}} .prop span{{display:block}}
.ty>div{{display:grid;grid-template-columns:170px 1fr;gap:20px;align-items:baseline;padding:16px 0;border-top:1px solid var(--line)}}
.ty .m{{font:500 11px/1.5 var(--f-text);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.lg{{display:flex;gap:28px;align-items:stretch}} .lg>div{{flex:1;display:grid;place-items:center;padding:34px 10px;text-align:center}}
.mk{{display:inline-flex;flex-direction:column;align-items:center;gap:8px}} .mk svg{{width:56px;height:56px}}
.mk .a{{font:400 34px/1 var(--f-logo);letter-spacing:.32em;padding-left:.32em}} .mk .i{{font:500 10px/1 var(--f-text);letter-spacing:.4em;padding-left:.4em}}
.bt{{display:flex;flex-wrap:wrap;gap:22px;align-items:center}} .bt .dk{{background:var(--dark);padding:22px;display:flex;gap:22px;align-items:center}}
.rnd{{width:54px;height:54px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font-size:20px}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}} .cards .card h3{{font:400 22px/1.2 var(--f-title);margin-bottom:8px}} .cards .card p{{font-size:14px;line-height:1.5}}
.sp div{{display:flex;gap:18px;align-items:center;padding:10px 0;border-top:1px solid var(--line);font-size:14px}} .sp i{{display:block;height:14px;background:var(--stone)}} .sp b{{width:200px;font-weight:500}}
.mv li,.rl li{{padding:11px 0;border-top:1px solid var(--line);font-size:14px;line-height:1.45}} .mv b{{display:block;font:400 18px/1.3 var(--f-title)}} .mv span{{color:var(--muted)}}
.rl h3{{font:400 22px/1.2 var(--f-title);margin-bottom:8px}} .rl.no h3{{color:var(--error)}} .rl li{{padding-left:18px;position:relative}} .rl li::before{{content:"✓";position:absolute;left:0;color:var(--acc-t)}} .rl.no li::before{{content:"×";color:var(--error)}}
.foot-n{{margin-top:34px;color:var(--muted);font-size:13px}}
</style></head><body><div class="pg">
<header class="hd"><div><p class="k" style="color:var(--acc-t);margin-bottom:14px">Almar Ischia · direzione Orizzonte</p><h1>Scheda delle regole</h1></div>
<p>Le regole della grafica del sito, raccolte in un posto. I colori sono letti direttamente dal sito: se cambiano lì, cambiano anche qui. Aggiornata il 19 dicembre 2026.</p></header>
<div class="grid">
<section class="box c12"><h2>Colori e ruoli</h2><span class="k">Ogni colore ha un compito solo</span><div class="sws">{sw}</div>
<div class="prop"><span style="flex:62;background:var(--bg)"></span><span style="flex:14;background:var(--paper)"></span><span style="flex:16;background:var(--ink)"></span><span style="flex:6;background:var(--stone-light)"></span><span style="flex:2;background:var(--acc)"></span></div>
<p class="foot-n">Proporzione indicativa in una pagina: 62 bianco · 14 bianco pieno · 16 blu notte · 6 pietra · 2 ottone.</p></section>
<section class="box c7 ty"><h2>Caratteri</h2><span class="k">Marcellus per i titoli · Figtree per i testi</span>
<div><span class="m">Titolo d'apertura<br>Marcellus 48–128 px</span><span style="font:400 76px/1 var(--f-title)">Capri</span></div>
<div><span class="m">Titolo di sezione<br>Marcellus 40–78 px</span><span style="font:400 44px/1.05 var(--f-title)">Il pranzo, <em style="color:rgba(var(--ink-rgb),.55)">scegli tu</em></span></div>
<div><span class="m">Introduzione<br>Marcellus 21–26 px</span><span class="lead">Mare aperto all'andata e al ritorno, i Faraglioni visti dal basso.</span></div>
<div><span class="m">Testo<br>Figtree 17 px</span><span>Un tavolo a Capri durante le ore a terra: il ristorante lo scegli tu, oppure te ne consigliamo uno noi.</span></div>
<div><span class="m">Etichette e bottoni<br>Figtree 11–12 px maiuscolo</span><span class="k">Giornata intera · 08:30–17:30</span></div>
<p class="foot-n">Niente corsivo. La parola in evidenza in un titolo cambia solo colore (blu al 55%).</p></section>
<section class="box c5"><h2>Logo</h2><span class="k">Il sole disegnato a mano, sempre lo stesso</span>
<div class="lg"><div style="background:var(--bg)"><span class="mk" style="color:var(--ink)">{sole}<span class="a">ALMAR</span><span class="i">ISCHIA</span></span></div>
<div style="background:var(--dark)"><span class="mk" style="color:var(--on-dark)"><span style="color:var(--acc)">{sole}</span><span class="a">ALMAR</span><span class="i">ISCHIA</span></span></div></div>
<p class="foot-n">ALMAR in Marcellus, ISCHIA in Figtree. Su fondo scuro il sole è in ottone. Intorno al logo, almeno l'altezza del sole di spazio libero. Non si disegnano loghi nuovi.</p></section>
<section class="box c6"><h2>Bottoni e collegamenti</h2><span class="k">Dicono sempre cosa succede: «Richiedi»</span>
<div class="bt"><a class="btn btn-dark">Richiedi una giornata</a><a class="lnk">Tutte le giornate</a><span class="rnd">→</span>
<span class="dk"><a class="btn btn-light">Richiedi una giornata</a><a class="lnk" style="color:var(--on-dark)">Chiedi su WhatsApp</a></span></div>
<p class="foot-n">Bottone pieno blu su fondo chiaro, bianco su fondo scuro; il tondo ottone vive solo nella fascia destra su computer. Gli angoli sono sempre vivi, senza ombre.</p></section>
<section class="box c6"><h2>Schede</h2><span class="k">Tre toni, un compito ciascuno</span>
<div class="cards"><div class="card card-a" style="border:1px solid var(--line)"><h3>Compreso</h3><p>Ciò che c'è sempre: bianco pieno.</p></div><div class="card card-b"><h3>Scegli tu</h3><p>Le scelte dell'ospite: pietra.</p></div><div class="card card-c"><h3>Da sapere</h3><p>Avvisi e regole: blu notte.</p></div></div></section>
<section class="box c4 sp"><h2>Spazi</h2><span class="k">Le misure fisse</span>
<div><b>Fasce laterali</b>84 px, solo su computer</div><div><b>Margine della pagina</b>da 20 a 80 px</div><div><b>Larghezza massima</b>1.360 px</div><div><b>Spazio tra sezioni</b>da 50 a 110 px</div><div><b>Lunghezza di una pagina</b>circa 3 schermate</div></section>
<section class="box c4 mv"><h2>Movimento</h2><span class="k">Solo questi, chiesti da Michela</span><ul>{mov}</ul>
<p class="foot-n">Chi ha chiesto al telefono di ridurre le animazioni vede tutto fermo.</p></section>
<section class="box c4"><div class="rl"><h3>Sempre</h3><ul>{si}</ul></div><div class="rl no" style="margin-top:26px"><h3>Mai</h3><ul>{no}</ul></div></section>
</div></div></body></html>"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "regole.html"), "w").write(html)
print("ok", len(html))
