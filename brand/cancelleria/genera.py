# Prova «cancelleria»: biglietto da visita, conferma di prenotazione e carta delle uscite
# nell'impostazione dei riferimenti di Michela (disegni a tutto campo come una carta da regalo,
# caratteri da macchina da scrivere, mappa disegnata, un saluto in corsivo), con i colori Almar.
# Tutto è stampabile a un solo colore: l'inchiostro blu mare su carta bianca, cielo o sabbia.
# Uso, dalla cartella del progetto:  python3 brand/cancelleria/genera.py && node brand/cancelleria/render.js
import pathlib, random, re, sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
from comune import segno_in, _segno, mappa, TESTI, CARTA, CONTATTI  # noqa: E402

INK = "#3D5A80"     # l'unico inchiostro: il blu mare della palette
BIANCO = "#FFFFFF"
CIELO = "#C8D9E6"
SABBIA = "#F2EFE7"

FONTS = '<link rel="stylesheet" href="/social/sorgente/caratteri/fonts.css"><link rel="stylesheet" href="/brand/cancelleria/caratteri/fonts.css">'
SALUTO = "Buon mare!"   # il saluto in corsivo, in italiano anche per gli ospiti stranieri



# ---------------------------------------------------------------- disegni
# disegni e mappa: in brand/comune.py
TUTTI = ["granchio", "limone", "conchiglia", "cavalluccio", "barca", "uva", "stella", "onde", "ventaglio",
         "salvagente", "gelato", "anemone", "limoni", "telo", "ostrica", "perla", "stella2", "conchiglietta",
         "spirale", "onda"]
PICCOLI = {"spirale": .5, "conchiglietta": .55, "ostrica": .7, "perla": .7, "stella2": .7, "onda": .8, "gelato": .9}



def motivo(w, h, cella, seme=7):
    """Disegni fitti a tutto campo, come la carta da regalo dei riferimenti. Misure in mm."""
    rnd = random.Random(seme)
    out, fila, i = [], 0, 0
    ordine = TUTTI[:]
    y = -cella * .3
    while y < h + cella * .5:
        x = -cella * .5 + (cella / 2 if fila % 2 else 0)
        while x < w + cella * .5:
            if i % len(ordine) == 0:
                rnd.shuffle(ordine)
            nome = ordine[i % len(ordine)]
            i += 1
            size = cella * .86 * PICCOLI.get(nome, 1) * rnd.uniform(.92, 1.05)
            out.append(segno_in(nome, x + rnd.uniform(-.08, .08) * cella, y + rnd.uniform(-.08, .08) * cella,
                                size, rnd.uniform(-32, 32)))
            x += cella
        y += cella * .86
        fila += 1
    return (f'<svg class="motivo" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" preserveAspectRatio="none">'
            f'<g fill="{INK}" color="{INK}">{"".join(out)}</g></svg>')


def sole(size_mm):
    vb, inner = _segno("sole")
    return (f'<svg class="sole" viewBox="{" ".join(map(str, vb))}" style="width:{size_mm}mm;height:{size_mm}mm">'
            f'<g fill="{INK}" color="{INK}">{inner}</g></svg>')


def marchio(size=1.0):
    return (f'<div class="marchio" style="font-size:{size}em">{sole(9 * size)}'
            f'<b>Almar</b><small>Ischia</small></div>')


# ---------------------------------------------------------------- mappa disegnata
# ---------------------------------------------------------------- stile comune
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#999;color:{INK};font-family:"DM Mono",monospace}}
.pag{{position:relative;overflow:hidden;break-after:page;page-break-after:always}}
.motivo{{position:absolute;left:0;top:0;display:block}}
.sole{{display:block}}
.marchio{{display:grid;justify-items:center;color:{INK}}}
.marchio .sole{{margin-bottom:.9mm}}
.marchio b{{font:400 22pt/0.9 "Bebas Neue",sans-serif;letter-spacing:.16em;margin-right:-.16em}}
.marchio small{{font:400 5pt/1 Figtree,sans-serif;letter-spacing:.62em;text-transform:uppercase;margin:1.6mm -.62em 0 0}}
.caps{{text-transform:uppercase;letter-spacing:.14em}}
.script{{font-family:Yellowtail,cursive;font-weight:400;letter-spacing:0}}
.etichetta{{position:absolute;background:{BIANCO};border:.35mm solid {INK};outline:1.2mm solid {BIANCO};text-align:center}}
.mappa text{{font-family:"DM Mono",monospace}}
"""


def pagina(titolo, w, h, corpo, extra_css=""):
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{titolo}</title>{FONTS}
<style>@page{{size:{w}mm {h}mm;margin:0}}{CSS}.pag{{width:{w}mm;height:{h}mm}}{extra_css}</style></head>
<body>{corpo}<script>document.fonts.ready.then(()=>document.body.classList.add("ready"))</script></body></html>"""


# ---------------------------------------------------------------- 1. biglietto da visita
# 85 x 55 mm + 3 mm di abbondanza per lato. Fronte: i disegni fitti. Retro: cielo, marchio e contatti.
BW, BH = 91, 61
biglietto = pagina("Almar · biglietto da visita", BW, BH, f"""
<section class="pag" id="fronte" style="background:{BIANCO}">{motivo(BW, BH, 15.5, seme=11)}</section>
<section class="pag" id="retro" style="background:{CIELO}">
  <div class="b-marchio">{marchio(.92)}</div>
  <div class="b-info caps">
    <p class="b-nome">[Nome Cognome]</p><p class="b-ruolo">[Ruolo]</p>
    {"".join(f"<p>{c}</p>" for c in CONTATTI)}
  </div>
  <p class="b-dove caps">Marina di Forio · Ischia</p>
  <p class="b-saluto script">{SALUTO}</p>
</section>""", f"""
.b-marchio{{position:absolute;left:3mm;right:3mm;top:9mm}}
.b-info{{position:absolute;left:3mm;right:3mm;top:30.5mm;text-align:center;font-size:5.4pt;line-height:1.65}}
.b-nome{{font-weight:500;font-size:6.4pt}}
.b-ruolo{{margin-bottom:1.4mm}}
.b-info p:nth-child(5){{display:inline}}
.b-info p:nth-child(6){{display:inline}}
.b-info p:nth-child(6)::before{{content:" · "}}
.b-dove{{display:none}}
.b-saluto{{position:absolute;right:8mm;bottom:6.5mm;font-size:11pt;transform:rotate(-6deg)}}
""")
(HERE / "biglietto.html").write_text(biglietto)


# ---------------------------------------------------------------- 2. conferma di prenotazione (A4)

for lingua, t in TESTI.items():
    campi = "".join(f'<div class="riga"><dt class="caps">{k}</dt><dd>{v}</dd></div>' for k, v in t["campi"])
    pag = "".join(f'<div class="riga"><dt class="caps">{k}</dt><dd><b>{v}</b> · {n}</dd></div>' for k, v, n in t["pag"])
    corpo = f"""
<section class="pag" style="background:{BIANCO}">
  <div class="fascia">{motivo(210, 46, 13, seme=5)}</div>
  <div class="etichetta c-etichetta">{marchio(.95)}</div>
  <header class="c-testa">
    <h1 class="caps">{t["conferma"]}</h1>
    <p class="caps">{t["numero"]}</p>
  </header>
  <p class="c-intro">{t["intro"]}</p>
  <div class="c-griglia">
    <div class="c-dati">
      <dl>{campi}</dl>
      <h2 class="caps">{t["pagamenti"]}</h2>
      <dl>{pag}</dl>
      <h2 class="caps">{t["meteo_t"]}</h2>
      <p class="c-meteo">{t["meteo"]}</p>
    </div>
    <div class="c-carta">{mappa("ischia-round-the-island", lingua, t["mappa"], vb=(686, 450, 304, 196),
                                      etichette={"forio": (180, 5), "imperatore": (180, 5), "santangelo": (270, 9.5),
                                                 "ischiaporto": (215, 2.5), "fungo": (90, 8.5)})}
      <p class="script c-saluto">{SALUTO}</p>
    </div>
  </div>
  <footer class="c-piede caps"><span>{t["scrivici"]}</span>{" · ".join(CONTATTI)}</footer>
</section>"""
    (HERE / f"conferma-{lingua}.html").write_text(pagina(f"Almar · {t['conferma']}", 210, 297, corpo, """
.fascia{position:absolute;left:0;top:0;width:210mm;height:46mm;overflow:hidden;border-bottom:.35mm solid #3D5A80}
.c-etichetta{left:76mm;top:10mm;width:58mm;padding:4mm 0 3.6mm}
.c-testa{position:absolute;left:0;right:0;top:58mm;text-align:center}
.c-testa h1{font-size:12pt;font-weight:500;letter-spacing:.24em}
.c-testa p{font-size:7.5pt;margin-top:2mm}
.c-intro{position:absolute;left:20mm;right:20mm;top:76mm;text-align:center;font-size:8.6pt;line-height:1.6}
.c-griglia{position:absolute;left:18mm;right:18mm;top:92mm;display:grid;grid-template-columns:1fr 84mm;gap:9mm}
dl{font-size:8.2pt;line-height:1.45}
.riga{display:grid;grid-template-columns:24mm 1fr;padding:1.9mm 0;border-bottom:.2mm dashed #3D5A80}
.riga dd b{font-weight:500}
dt{font-size:6.8pt;padding-top:.3mm}
h2{font-size:7.4pt;font-weight:500;margin:7mm 0 1mm;letter-spacing:.2em}
.c-meteo{font-size:8.2pt;line-height:1.6;margin-top:2mm}
.c-carta{background:#C8D9E6;padding:5mm 4mm 6mm;align-self:start}
.c-carta .mappa{width:100%;display:block}
.c-saluto{text-align:right;margin:-2mm 4mm 0 0;font-size:24pt;transform:rotate(-7deg)}
.c-piede{position:absolute;left:18mm;right:18mm;bottom:14mm;text-align:center;font-size:6.6pt;line-height:1.9;border-top:.35mm solid #3D5A80;padding-top:4mm}
.c-piede span{display:block;font-weight:500}
"""))


# ---------------------------------------------------------------- 3. la carta delle uscite (A5, fronte e interno)

for lingua, t in CARTA.items():
    euro = lambda n: f"{n:,}".replace(",", t["migliaia"])
    righe = ""
    for gruppo, voci in t["gruppi"]:
        righe += f'<tr class="g"><th colspan="2" class="caps">{gruppo}</th>' + "".join(
            f'<th class="caps">{s}</th>' for s in t["stagioni"]) + "</tr>"
        for num, nome, sotto, p in voci:
            righe += (f'<tr><td class="n">{num}</td><td><b>{nome}</b><small>{sotto}</small></td>'
                      + "".join(f"<td class=\"p\">{euro(v)}</td>" for v in p) + "</tr>")
    corpo = f"""
<section class="pag" style="background:{BIANCO}">
  {motivo(148, 210, 15, seme=21)}
  <div class="etichetta m-etichetta">
    {marchio(1)}
    <p class="script m-titolo">{t["titolo"]}</p>
    <p class="caps m-sotto">{t["sotto"]}</p>
  </div>
</section>
<section class="pag" style="background:{SABBIA}">
  <p class="caps m-testa">Almar · {t["titolo"]}</p>
  <p class="m-prezzi">{t["prezzi"]} (€)</p>
  <table>{righe}</table>
  <p class="m-legenda">{t["legenda"]}</p>
  <dl class="m-extra">
    <div><dt class="caps">{t["pranzo"][0]}</dt><dd>{t["pranzo"][1]}</dd></div>
    <div><dt class="caps">{t["transfer"][0]}</dt><dd>{t["transfer"][1]}</dd></div>
  </dl>
  <p class="m-regole">{t["regole"]}</p>
  <svg class="m-limoni" viewBox="0 0 40 40"><g fill="{INK}" color="{INK}">{segno_in("limoni", 20, 20, 38, -12)}</g></svg>
  <p class="script m-saluto">{SALUTO}</p>
  <p class="caps m-piede">{" · ".join(CONTATTI)}</p>
</section>"""
    (HERE / f"carta-{lingua}.html").write_text(pagina(f"Almar · {t['titolo']}", 148, 210, corpo, """
.m-etichetta{left:27mm;right:27mm;top:62mm;padding:7mm 4mm 6mm}
.m-titolo{font-size:25pt;line-height:1;margin-top:5mm}
.m-sotto{font-size:6.4pt;margin-top:3.5mm}
.m-testa{position:absolute;left:0;right:0;top:12mm;text-align:center;font-size:8pt;font-weight:500;letter-spacing:.24em}
.m-prezzi{position:absolute;left:0;right:0;top:18mm;text-align:center;font-size:6.6pt}
table{position:absolute;left:12mm;right:12mm;top:27mm;width:124mm;border-collapse:collapse;font-size:7.2pt}
th{font-size:6pt;font-weight:500;text-align:right;padding:4.5mm 0 1.6mm;border-bottom:.35mm solid #3D5A80}
th[colspan]{text-align:left;letter-spacing:.2em}
td{padding:1.9mm 0;border-bottom:.2mm dashed #3D5A80;vertical-align:top}
td.n{width:8mm;font-size:6.4pt;padding-top:2.1mm}
td b{font-weight:500;display:block}
td small{font-size:6pt;display:block;margin-top:.4mm}
td.p{text-align:right;width:15mm;font-size:7pt}
.m-legenda{position:absolute;left:12mm;right:12mm;top:129mm;font-size:5.6pt;line-height:1.5}
.m-extra{position:absolute;left:12mm;right:40mm;top:139mm;font-size:6.6pt;line-height:1.5}
.m-extra div{display:grid;grid-template-columns:26mm 1fr;margin-bottom:2.4mm}
.m-extra dt{font-size:5.8pt;font-weight:500;padding-top:.2mm}
.m-regole{position:absolute;left:12mm;right:40mm;top:167mm;font-size:6.4pt;line-height:1.5}
.m-limoni{position:absolute;right:13mm;top:139mm;width:22mm;height:22mm}
.m-saluto{position:absolute;right:12mm;bottom:17mm;font-size:17pt;transform:rotate(-7deg)}
.m-piede{position:absolute;left:12mm;right:12mm;bottom:8mm;text-align:center;font-size:5.4pt}
"""))

print("ok")
