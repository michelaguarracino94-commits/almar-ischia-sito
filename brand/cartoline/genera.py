# Cartoline Almar da dare agli ospiti a bordo, da scrivere e spedire. Stile «ceramica dipinta»:
# fondo crema, un disegno, un bordo blu tirato col pennello, una scritta a mano. Una è blu notte col logo.
# Formato 148 x 105 mm + 3 mm di abbondanza. Il PDF alterna fronte e retro, pronto per la stampa fronte/retro.
# Uso, dalla cartella del progetto:  python3 brand/cartoline/genera.py && node brand/cartoline/render.js
import pathlib, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from comune import segno_in, _segno, mappa, pennellata, rettangolo, cerchio, tratto  # noqa: E402

BLU, NOTTE, CREMA, CIELO = "#3D5A80", "#0D1B2A", "#F2EFE7", "#C8D9E6"
W, H, AB = 154, 111, 3          # pagina con abbondanza; il taglio è a 3 mm dal bordo
FONTS = ('<link rel="stylesheet" href="/social/sorgente/caratteri/fonts.css">'
         '<link rel="stylesheet" href="/brand/ceramica/caratteri/fonts.css">')


def tela(dentro, colore=BLU):
    return (f'<svg class="tela" viewBox="0 0 {W} {H}" style="width:{W}mm;height:{H}mm">'
            f'<g fill="{colore}" color="{colore}">{dentro}</g></svg>')


def bordo(seme, colore=BLU):
    """Il bordo dipinto, a 6 mm dal taglio."""
    return pennellata(rettangolo(AB + 6, AB + 6, 148 - 12, 105 - 12, 3.5, n=900), 1.15, .45, seme=seme)


def sole_svg(size, colore):
    vb, inner = _segno("sole")
    return (f'<svg viewBox="{" ".join(map(str, vb))}" style="width:{size}mm;height:{size}mm;display:block">'
            f'<g fill="{colore}">{inner}</g></svg>')


# ---------------------------------------------------------------- i fronti
# Le scritte a mano dei fronti sono in italiano anche per gli ospiti stranieri, come il «dolce far niente»
# del piatto di riferimento; il retro spiega ogni cartolina in italiano e in inglese.
MAPPA = mappa("ischia-round-the-island", "it", "", vb=(686, 450, 304, 196),
              etichette={"forio": (180, 5), "imperatore": (180, 5), "santangelo": (270, 9.5),
                         "ischiaporto": (215, 2.5), "fungo": (90, 8.5)}, ink=BLU)

INTORNO = [("limone", -.5, -.38, 21, -20), ("gelato", .02, -.62, 11, 12), ("ostrica", .5, -.4, 13, 18),
           ("stella", .62, .14, 13, -8), ("salvagente", -.64, .12, 13, 0), ("barca", .0, .56, 20, 0),
           ("perla", .44, .5, 11, -15), ("cavalluccio", -.4, .52, 11, 10)]
R, CX, CY = 41, W / 2, H / 2 + 1

CARTOLINE = [
    dict(nome="saluti", fronte=tela(pennellata(cerchio(104, H / 2, 40, n=800, smerli=14, alto=1.1), 1.5, .6, seme=71))
         + f'<div class="f-mappa">{MAPPA}</div>'
         + '<p class="mano f-saluti">Saluti<br>da Ischia</p>',
         it="Il giro dell’isola, da Marina di Forio", en="Round the island, from Marina di Forio"),
    dict(nome="barca", fronte=tela(bordo(72) + segno_in("barca", W / 2, H / 2 - 7, 50))
         + '<p class="mano f-sotto">da Marina di Forio</p>',
         it="La barca, a Marina di Forio", en="The boat, at Marina di Forio"),
    dict(nome="tramonto", fronte=tela(bordo(73) + segno_in("sole", W / 2, H / 2 - 16, 32)
                                      + segno_in("onda", W / 2, H / 2 + 6, 44) + segno_in("onda", W / 2 + 3, H / 2 + 12, 32))
         + '<p class="mano f-sotto">Forio guarda a ovest</p>',
         it="Il tramonto dietro Punta Imperatore", en="The sunset behind Punta Imperatore"),
    dict(nome="limoni", fronte=tela(bordo(74) + segno_in("limoni", W / 2, H / 2 - 7, 42, -10))
         + '<p class="mano f-sotto">Amalfi e Positano</p>',
         it="Amalfi e Positano, in giornata da Ischia", en="Amalfi and Positano, a day from Ischia"),
    dict(nome="alla-boa", fronte=tela(pennellata(cerchio(CX, CY, R, n=800, smerli=15, alto=1.2), 1.5, .6, seme=75)
                                      + "".join(segno_in(n, CX + dx * R, CY + dy * R, s, r) for n, dx, dy, s, r in INTORNO))
         + '<p class="mano f-boa">alla boa</p>',
         it="Alla boa, per un bagno", en="At the buoy, for a swim"),
    dict(nome="buon-mare", notte=True,
         fronte=tela(bordo(76), CREMA)
         + f'<div class="f-marchio">{sole_svg(13, CREMA)}<b>Almar</b><small>Ischia</small></div>'
         + '<p class="mano f-buon">Buon mare!</p>',
         it="Buon mare! Il saluto di chi va per mare", en="Buon mare! Italian for “fair seas”"),
]


def retro(c, i):
    righe = "".join(tratto(86, 140, y, seme=90 + i * 5 + k, spessore=.4) for k, y in enumerate((60, 71, 82, 93)))
    divisorio = pennellata([(77, 18 + 74 * j / 159, 1, 0) for j in range(160)], .5, .3, seme=80 + i, chiuso=False)
    francobollo = pennellata(rettangolo(121, 15, 21, 25, 1.2, n=300), .45, .25, seme=85 + i)
    return f"""<section class="pag retro">
  {tela(divisorio + righe + francobollo)}
  <p class="r-tipo caps">Cartolina · Postcard</p>
  <div class="r-bollo">{sole_svg(9, "rgba(61,90,128,.35)")}</div>
  <div class="r-dida"><p>{c["it"]}</p><p class="en">{c["en"]}</p></div>
  <div class="r-firma">{sole_svg(5.5, BLU)}<div><b>Almar</b><small>Marina di Forio · Ischia</small><small>@almar.ischia</small></div></div>
</section>"""


pagine = "".join(
    f'<section class="pag{" notte" if c.get("notte") else ""}" id="{c["nome"]}">{c["fronte"]}</section>' + retro(c, i)
    for i, c in enumerate(CARTOLINE))

html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Almar · cartoline</title>{FONTS}
<style>
@page{{size:{W}mm {H}mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#999;color:{BLU};font-family:Figtree,sans-serif}}
.pag{{position:relative;overflow:hidden;width:{W}mm;height:{H}mm;background:{CREMA};break-after:page;page-break-after:always}}
.pag.notte{{background:{NOTTE};color:{CREMA}}}
.tela{{position:absolute;left:0;top:0;display:block}}
.mano{{font-family:"Nothing You Could Do",cursive;font-weight:400;position:absolute;left:0;right:0;text-align:center}}
.caps{{text-transform:uppercase;letter-spacing:.2em;font-weight:500}}
.mappa text{{font-family:Figtree,sans-serif}}
/* fronti */
.f-mappa{{position:absolute;left:{104 - 38}mm;top:{H / 2 - 38}mm;width:76mm;height:76mm;border-radius:50%;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.f-mappa .mappa{{width:100%;margin-top:-3mm}}
.f-saluti{{left:13mm;right:auto;top:36mm;width:50mm;font-size:21pt;line-height:1.35;transform:rotate(-7deg)}}
.f-sotto{{top:{H - 34}mm;font-size:15pt}}
.f-boa{{top:{CY - 8}mm;font-size:24pt;transform:rotate(-5deg)}}
.f-marchio{{position:absolute;left:0;right:0;top:25mm;display:grid;justify-items:center}}
.f-marchio b{{font:400 30pt/0.9 "Bebas Neue",sans-serif;letter-spacing:.16em;margin:1.5mm -.16em 0 0}}
.f-marchio small{{font:400 6pt/1 Figtree,sans-serif;letter-spacing:.62em;text-transform:uppercase;margin:2mm -.62em 0 0}}
.f-buon{{top:70mm;font-size:17pt;color:{CIELO}}}
/* retro */
.r-tipo{{position:absolute;left:12mm;top:13mm;font-size:5.6pt}}
.r-bollo{{position:absolute;left:127mm;top:23mm}}
.r-dida{{position:absolute;left:12mm;width:60mm;bottom:22mm;font-size:6.6pt;line-height:1.45}}
.r-dida .en{{font-style:italic;font-weight:300}}
.r-firma{{position:absolute;left:12mm;bottom:12mm;display:flex;align-items:center;gap:2mm;font-size:5.2pt;line-height:1.35}}
.r-firma b{{font:400 9pt/1 "Bebas Neue",sans-serif;letter-spacing:.14em;display:block}}
.r-firma small{{display:block;font-weight:300}}
</style></head><body>{pagine}
<script>document.fonts.ready.then(()=>document.body.classList.add("ready"))</script></body></html>"""
(HERE / "cartoline.html").write_text(html)
print("ok")
