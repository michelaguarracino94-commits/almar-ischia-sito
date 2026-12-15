# Biglietto da visita Almar: fronte con i disegni accennati, retro con il sole e i contatti.
# Formato 85 x 55 mm + 3 mm di abbondanza per lato (91 x 61 mm). Uso: python3 genera.py && node render.js
import pathlib, re

HERE = pathlib.Path(__file__).parent
SEGNI = HERE.parent.parent / "social" / "sorgente" / "segni"

NAVY = "#0D1B2A"      # fondo
SEGNO = "#4B6B7C"     # disegni accennati (il blu grigio della palette del sito)
TESTO = "#F2EFE7"     # sabbia chiara
SKY = "#C8D9E6"

# I dati che mancano restano tra parentesi quadre: si completano qui sotto.
CONTATTI = [
    ("nome", "[Nome Cognome] — [Ruolo]"),
    ("riga", "WhatsApp +39 [numero]"),
    ("riga", "[email]@[dominio]"),
    ("riga", "[dominio del sito] · @almar.ischia"),
]


def svg(nome, x, y, w, rot=0, flip=False):
    """Disegno del sito in vettoriale, posizionato in mm dentro la pagina con abbondanza."""
    src = (SEGNI / f"{nome}.svg").read_text()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    h = w * vb[3] / vb[2]
    inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", src, flags=re.S)
    cx, cy = vb[0] + vb[2] / 2, vb[1] + vb[3] / 2
    t = f"rotate({rot} {cx} {cy})" + (f" translate({2*cx} 0) scale(-1 1)" if flip else "")
    return (f'<svg class="d" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm" viewBox="{" ".join(map(str, vb))}">'
            f'<g fill="{SEGNO}" color="{SEGNO}" transform="{t}">{inner}</g></svg>')


# fronte: i disegni grandi, tagliati dai bordi, come una stampa a tutto campo
FRONTE = "".join([
    svg("conchiglia", -6, -7, 40, rot=-12),
    svg("ventaglio", 31, 1, 29, rot=4),
    svg("cavalluccio", 66, -6, 15, rot=8),
    svg("perla", 77, 11, 17, rot=-20),
    svg("stella2", -3, 33, 32, rot=14),
    svg("limoni", 33, 29, 21, rot=-10),
    svg("granchio", 53, 31, 38, rot=-6),
])

# retro: il sole grande e accennato a destra, i contatti in alto, il nome in basso
RETRO = svg("sole", 44, 6, 66) + f"""
<div class="info">{''.join(f'<p class="{c}">{t}</p>' for c, t in CONTATTI)}</div>
<div class="marchio"><b>Almar</b><small>Ischia</small></div>
<p class="dove">Marina di Forio · Ischia</p>
"""

html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Almar · biglietto da visita</title>
<link rel="stylesheet" href="/social/sorgente/caratteri/fonts.css">
<style>
@page{{size:91mm 61mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#888}}
.card{{width:91mm;height:61mm;position:relative;overflow:hidden;background:{NAVY};page-break-after:always;break-after:page}}
.d{{position:absolute;overflow:visible}}
/* testo dentro la zona sicura: 3 mm di abbondanza + 4,5 mm di margine */
.info{{position:absolute;left:7.5mm;top:8mm;color:{TESTO};font-family:Figtree,sans-serif}}
.info .nome{{font-size:8.2pt;font-weight:500;margin-bottom:1.6mm}}
.info .riga{{font-size:7.2pt;font-weight:300;line-height:1.55}}
.marchio{{position:absolute;left:7.5mm;bottom:9.5mm;display:grid;justify-items:start;color:{TESTO}}}
.marchio b{{font:400 21pt/0.9 "Bebas Neue",sans-serif;letter-spacing:.16em}}
.marchio small{{font:400 5pt/1 Figtree,sans-serif;letter-spacing:.62em;text-transform:uppercase;margin-top:1.4mm;margin-left:.3mm}}
.dove{{position:absolute;left:7.5mm;bottom:7mm;font:italic 400 6.4pt/1 Newsreader,Georgia,serif;color:{SKY};display:none}}
</style></head><body>
<section class="card" id="fronte">{FRONTE}</section>
<section class="card" id="retro">{RETRO}</section>
<script>document.fonts.ready.then(() => document.body.classList.add("ready"));</script>
</body></html>"""

(HERE / "biglietto.html").write_text(html)
print("ok")
