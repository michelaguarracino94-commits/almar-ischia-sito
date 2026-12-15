# Prova «ceramica»: biglietti da visita, sottobicchieri, conferma di prenotazione e carta del mare
# come piatti dipinti a mano. Fondo crema, un solo disegno al centro, un bordo blu tirato col pennello,
# una scritta a mano. Il pezzo col logo è blu notte, come il sottobicchiere scuro dei riferimenti.
# Uso, dalla cartella del progetto:  python3 brand/ceramica/genera.py && node brand/ceramica/render.js
import math, pathlib, random, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from comune import segno_in, _segno, mappa, TESTI, CARTA, CONTATTI  # noqa: E402

BLU = "#3D5A80"       # l'inchiostro dei disegni e dei bordi
NOTTE = "#0D1B2A"     # il pezzo col logo
CREMA = "#F2EFE7"     # la ceramica
FONTS = ('<link rel="stylesheet" href="/social/sorgente/caratteri/fonts.css">'
         '<link rel="stylesheet" href="/brand/ceramica/caratteri/fonts.css">')
SALUTO = "Buon mare!"


# ---------------------------------------------------------------- il pennello
def _onda(rnd, n=6, da=2):
    """Una variazione morbida e chiusa su se stessa: somma di poche sinusoidi."""
    comp = [(k, rnd.uniform(-1, 1) / k ** .9, rnd.uniform(0, 2 * math.pi)) for k in range(da, da + n)]
    norma = sum(abs(a) for _, a, _ in comp)
    return lambda t: sum(a * math.sin(k * 2 * math.pi * t + f) for k, a, f in comp) / norma


def pennellata(punti, spessore=1.0, tremolio=.35, seme=1, chiuso=True):
    """Un bordo dipinto: segue i punti (x, y, nx, ny), con spessore e linea che variano come a mano."""
    rnd = random.Random(seme)
    w, s = _onda(rnd), _onda(rnd, 9)
    w2, s2 = _onda(rnd, 18, 14), _onda(rnd, 24, 18)   # il tremolio fine della mano
    n = len(punti)
    fuori, dentro = [], []
    for i, (x, y, nx, ny) in enumerate(punti):
        t = i / n
        sp = spessore * (1 + .42 * s(t) + .16 * s2(t))
        if not chiuso:
            sp *= min(1, 5 * t, 5 * (1 - t)) ** .6
        o = tremolio * (w(t) + .22 * w2(t))
        fuori.append((x + nx * (o + sp / 2), y + ny * (o + sp / 2)))
        dentro.append((x + nx * (o - sp / 2), y + ny * (o - sp / 2)))
    pts = lambda L: " ".join(f"{a:.2f} {b:.2f}" for a, b in L)
    if chiuso:
        return f'<path fill-rule="evenodd" d="M{pts(fuori)}Z M{pts(dentro[::-1])}Z"/>'
    return f'<path d="M{pts(fuori)} {pts(dentro[::-1])}Z"/>'


def rettangolo(x, y, w, h, r, n=700):
    """Punti e normali (verso l'esterno) di un rettangolo con gli angoli arrotondati."""
    lati = [(w - 2 * r, (x + r, y), (1, 0), (0, -1)), (h - 2 * r, (x + w, y + r), (0, 1), (1, 0)),
            (w - 2 * r, (x + w - r, y + h), (-1, 0), (0, 1)), (h - 2 * r, (x, y + h - r), (0, -1), (-1, 0))]
    centri = [(x + w - r, y + r), (x + w - r, y + h - r), (x + r, y + h - r), (x + r, y + r)]
    giro = 2 * (w + h) - 8 * r + 2 * math.pi * r
    out = []
    for i, (lung, (sx, sy), (dx, dy), (nx, ny)) in enumerate(lati):
        m = max(2, round(n * lung / giro))
        out += [(sx + dx * lung * j / m, sy + dy * lung * j / m, nx, ny) for j in range(m)]
        cx, cy = centri[i]
        a0 = [-math.pi / 2, 0, math.pi / 2, math.pi][i]
        m = max(2, round(n * math.pi * r / 2 / giro))
        for j in range(m):
            a = a0 + math.pi / 2 * j / m
            out.append((cx + r * math.cos(a), cy + r * math.sin(a), math.cos(a), math.sin(a)))
    return out


def cerchio(cx, cy, r, n=500, smerli=0, alto=0.0):
    """Punti di un cerchio; con smerli > 0 il bordo è ondulato come un piatto a festoni."""
    out = []
    for j in range(n):
        a = 2 * math.pi * j / n
        rr = r + alto * math.sin(smerli * a)
        out.append((cx + rr * math.cos(a), cy + rr * math.sin(a), math.cos(a), math.sin(a)))
    return out


def tratto(x1, x2, y, seme=1, spessore=.45):
    """Una riga dipinta, sottile e un po' storta."""
    n = 160
    return pennellata([(x1 + (x2 - x1) * j / (n - 1), y, 0, 1) for j in range(n)],
                      spessore, .25, seme, chiuso=False)


def svg(w, h, dentro, colore=BLU, classe="tela"):
    return (f'<svg class="{classe}" viewBox="0 0 {w} {h}" style="width:{w}mm;height:{h}mm">'
            f'<g fill="{colore}" color="{colore}">{dentro}</g></svg>')


def marchio(size=1.0, colore=CREMA):
    vb, inner = _segno("sole")
    return (f'<div class="marchio" style="font-size:{size}em;color:{colore}">'
            f'<svg class="sole" viewBox="{" ".join(map(str, vb))}" style="width:{9 * size}mm;height:{9 * size}mm">'
            f'<g fill="{colore}">{inner}</g></svg><b>Almar</b><small>Ischia</small></div>')


CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#999;color:{BLU};font-family:Figtree,sans-serif}}
.pag{{position:relative;overflow:hidden;break-after:page;page-break-after:always;background:{CREMA}}}
.pag.notte{{background:{NOTTE};color:{CREMA}}}
.tela{{position:absolute;left:0;top:0;display:block}}
.marchio{{display:grid;justify-items:center}}
.marchio .sole{{display:block;margin-bottom:1mm}}
.marchio b{{font:400 22pt/0.9 "Bebas Neue",sans-serif;letter-spacing:.16em;margin-right:-.16em}}
.marchio small{{font:400 5pt/1 Figtree,sans-serif;letter-spacing:.62em;text-transform:uppercase;margin:1.6mm -.62em 0 0}}
.mano{{font-family:"Nothing You Could Do",cursive;font-weight:400}}
.titolo{{font:400 20pt/1 "Bebas Neue",sans-serif;letter-spacing:.14em}}
.mappa text{{font-family:Figtree,sans-serif}}
.caps{{text-transform:uppercase;letter-spacing:.16em;font-size:.82em;font-weight:500}}
"""


def pagina(titolo, w, h, corpo, extra=""):
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{titolo}</title>{FONTS}
<style>@page{{size:{w}mm {h}mm;margin:0}}{CSS}.pag{{width:{w}mm;height:{h}mm}}{extra}</style></head>
<body>{corpo}<script>document.fonts.ready.then(()=>document.body.classList.add("ready"))</script></body></html>"""


# ---------------------------------------------------------------- 1. biglietti da visita
# 85 x 55 mm + 3 mm di abbondanza. Quattro fronti, come un servizio di piatti, e un retro blu notte.
BW, BH, AB = 91, 61, 3
FRONTI = [("conchiglia", 25, -8), ("granchio", 27, 4), ("limoni", 22, -14), ("barca", 30, 0)]
fronti = "".join(
    f'<section class="pag" id="fronte-{i + 1}">'
    + svg(BW, BH, pennellata(rettangolo(AB + 3.4, AB + 3.4, 85 - 6.8, 55 - 6.8, 3.2), .95, .3, seme=10 + i)
          + segno_in(nome, BW / 2, BH / 2, size, rot))
    + "</section>" for i, (nome, size, rot) in enumerate(FRONTI))
retro = f"""<section class="pag notte" id="retro">
  <div class="b-marchio">{marchio(.92)}</div>
  <div class="b-info"><p class="b-nome caps">[Nome Cognome]</p><p class="b-ruolo">[Ruolo]</p>
    <p>{CONTATTI[0]}</p><p>{CONTATTI[1]}</p><p>{CONTATTI[2]} · {CONTATTI[3]}</p></div>
</section>"""
(HERE / "biglietti.html").write_text(pagina("Almar · biglietti da visita", BW, BH, fronti + retro, """
.b-marchio{position:absolute;left:0;right:0;top:10mm}
.b-info{position:absolute;left:0;right:0;top:32mm;text-align:center;font-size:6pt;font-weight:300;line-height:1.6}
.b-nome{font-size:6.2pt;letter-spacing:.2em}
.b-ruolo{margin-bottom:1.4mm;font-style:italic}
"""))


# ---------------------------------------------------------------- 2. sottobicchieri
# Ø 95 mm, fustellati tondi; la pagina ha 3 mm di abbondanza intorno al cerchio.
SD = 95 + 2 * AB
SOTTO = [("granchio", 50, 0), ("anemone", 40, 10), ("conchiglia", 46, -6)]
sotto = "".join(
    f'<section class="pag" id="sotto-{i + 1}">'
    + svg(SD, SD, pennellata(cerchio(SD / 2, SD / 2, 95 / 2 - 3.6), 1.6, .45, seme=30 + i)
          + segno_in(nome, SD / 2, SD / 2, size, rot)) + "</section>"
    for i, (nome, size, rot) in enumerate(SOTTO))
sotto += f"""<section class="pag notte" id="sotto-4">
  {svg(SD, SD, pennellata(cerchio(SD / 2, SD / 2, 95 / 2 - 3.6), 1.1, .4, seme=34), colore=CREMA)}
  <div class="s-marchio">{marchio(1.25)}<p class="mano">{SALUTO}</p></div>
</section>"""
(HERE / "sottobicchieri.html").write_text(pagina("Almar · sottobicchieri", SD, SD, sotto, """
.s-marchio{position:absolute;left:0;right:0;top:30mm}
.s-marchio p{text-align:center;font-size:15pt;margin-top:5mm;color:#C8D9E6}
"""))


# ---------------------------------------------------------------- 3. conferma di prenotazione (A4)
# La mappa dell'uscita sta in un piatto tondo col bordo dipinto.
def piatto_mappa(lingua, titolo, d=80):
    m = mappa("ischia-round-the-island", lingua, titolo, vb=(686, 450, 304, 196),
              etichette={"forio": (180, 5), "imperatore": (180, 5), "santangelo": (270, 9.5),
                         "ischiaporto": (215, 2.5), "fungo": (90, 8.5)}, ink=BLU)
    return (f'<div class="piatto" style="width:{d}mm;height:{d}mm">'
            f'<div class="piatto-mappa">{m}</div>'
            + svg(d, d, pennellata(cerchio(d / 2, d / 2, d / 2 - 2.4, smerli=13, alto=.9), 1.6, .6, seme=51))
            + "</div>")


for lingua, t in TESTI.items():
    righe = "".join(f'<div class="riga"><dt class="caps">{k}</dt><dd>{v}</dd></div>' for k, v in t["campi"])
    pag = "".join(f'<div class="riga"><dt class="caps">{k}</dt><dd><b>{v}</b> · {n}</dd></div>' for k, v, n in t["pag"])
    corpo = f"""<section class="pag">
  {svg(210, 297, pennellata(rettangolo(9, 9, 192, 279, 5, n=1400), 1.3, .5, seme=40)
                  + segno_in("barca", 105, 33, 34))}
  <header class="c-testa"><h1 class="titolo">{t["conferma"]}</h1><p>{t["numero"]}</p></header>
  <p class="c-intro">{t["intro"]}</p>
  <div class="c-griglia">
    <div><dl>{righe}</dl>
      <h2 class="caps">{t["pagamenti"]}</h2><dl>{pag}</dl>
      <h2 class="caps">{t["meteo_t"]}</h2><p class="c-meteo">{t["meteo"]}</p></div>
    <div class="c-destra">{piatto_mappa(lingua, t["mappa"])}</div>
  </div>
  <p class="mano c-saluto">{SALUTO}</p>
  <footer class="c-piede"><span class="caps">{t["scrivici"]}</span>{" · ".join(CONTATTI)}</footer>
</section>"""
    (HERE / f"conferma-{lingua}.html").write_text(pagina(f"Almar · {t['conferma']}", 210, 297, corpo, """
.c-testa{position:absolute;left:0;right:0;top:56mm;text-align:center}
.c-testa p{font-size:7.6pt;letter-spacing:.14em;margin-top:2.2mm}
.c-intro{position:absolute;left:24mm;right:24mm;top:74mm;text-align:center;font-size:9.4pt;font-weight:300;line-height:1.55}
.c-griglia{position:absolute;left:22mm;right:20mm;top:90mm;display:grid;grid-template-columns:1fr 80mm;gap:10mm}
dl{font-size:8.8pt;line-height:1.45}
.riga{display:grid;grid-template-columns:24mm 1fr;padding:1.9mm 0;border-bottom:.2mm solid rgba(61,90,128,.45)}
.riga dd b{font-weight:600}
dt{font-size:6.4pt;padding-top:.5mm}
h2{font-size:7pt;margin:7mm 0 1mm}
.c-meteo{font-size:8.8pt;line-height:1.6;margin-top:2mm;font-weight:300}
.c-destra{padding-top:2mm}
.piatto{position:relative}
.piatto .tela{position:absolute}
.piatto-mappa{position:absolute;left:3mm;right:3mm;top:3mm;bottom:3mm;border-radius:50%;overflow:hidden;display:flex;align-items:center;justify-content:center}
.piatto-mappa .mappa{width:100%;margin-top:2mm}
.c-saluto{position:absolute;left:0;right:0;bottom:44mm;text-align:center;font-size:24pt}
.c-piede{position:absolute;left:24mm;right:24mm;bottom:20mm;text-align:center;font-size:7pt;line-height:2;font-weight:300}
.c-piede span{display:block;font-size:6.4pt}
"""))


# ---------------------------------------------------------------- 4. la carta del mare (A5)
# Copertina: un piatto a festoni con i disegni intorno alla scritta, come il piatto «dolce far niente».
INTORNO = [("limone", -.46, -.36, 27, -20), ("gelato", .02, -.56, 15, 12), ("ostrica", .46, -.38, 17, 18),
           ("stella", .56, .2, 18, -8), ("conchiglietta", -.58, .3, 13, 0), ("barca", .02, .52, 26, 0),
           ("perla", .4, .52, 14, -15), ("cavalluccio", -.34, .56, 13, 10)]
for lingua, t in CARTA.items():
    euro = lambda n: f"{n:,}".replace(",", t["migliaia"])
    R, CX, CY = 56, 74, 88
    decori = "".join(segno_in(n, CX + dx * R, CY + dy * R, s, r) for n, dx, dy, s, r in INTORNO)
    righe = ""
    for gi, (gruppo, voci) in enumerate(t["gruppi"]):
        righe += f'<tr class="g"><th colspan="2"><span class="mano">{gruppo.lower()}</span></th>' + "".join(
            f'<th class="caps">{s}</th>' for s in t["stagioni"]) + "</tr>"
        for num, nome, sotto_, p in voci:
            righe += (f'<tr><td class="n">{num}</td><td><b>{nome}</b><small>{sotto_}</small></td>'
                      + "".join(f'<td class="p">{euro(v)}</td>' for v in p) + "</tr>")
    corpo = f"""<section class="pag">
  {svg(148, 210, pennellata(cerchio(CX, CY, R, n=900, smerli=16, alto=1.6), 1.9, .7, seme=60) + decori)}
  <p class="mano m-titolo">{t["titolo"]}</p>
  <div class="m-marchio">{marchio(.85, BLU)}<p class="caps">{t["sotto"]}</p></div>
</section>
<section class="pag">
  {svg(148, 210, pennellata(rettangolo(7, 7, 134, 196, 4, n=1100), 1.1, .45, seme=61)
                  + segno_in("limoni", 118, 150, 20, -12))}
  <h1 class="titolo m-testa">{t["titolo"]}</h1>
  <p class="m-prezzi">{t["prezzi"]} (€)</p>
  <table>{righe}</table>
  <p class="m-legenda">{t["legenda"]}</p>
  <dl class="m-extra">
    <div><dt class="caps">{t["pranzo"][0]}</dt><dd>{t["pranzo"][1]}</dd></div>
    <div><dt class="caps">{t["transfer"][0]}</dt><dd>{t["transfer"][1]}</dd></div>
  </dl>
  <p class="m-regole">{t["regole"]}</p>
  <p class="mano m-saluto">{SALUTO}</p>
</section>"""
    (HERE / f"carta-{lingua}.html").write_text(pagina(f"Almar · {t['titolo']}", 148, 210, corpo, """
.m-titolo{position:absolute;left:0;right:0;top:79mm;transform:rotate(-4deg);text-align:center;font-size:25pt;line-height:1}
.m-marchio{position:absolute;left:0;right:0;top:158mm}
.m-marchio p{text-align:center;font-size:6.6pt;margin-top:3.5mm}
.m-testa{position:absolute;left:0;right:0;top:16mm;text-align:center}
.m-prezzi{position:absolute;left:0;right:0;top:24.5mm;text-align:center;font-size:6.8pt;font-weight:300}
table{position:absolute;left:15mm;top:30mm;width:118mm;border-collapse:collapse;font-size:7.4pt}
th{font-size:5.6pt;text-align:right;padding:4mm 0 1.4mm;border-bottom:.3mm solid #3D5A80;vertical-align:bottom}
th[colspan]{text-align:left;padding-bottom:.4mm}
th .mano{font-size:13pt;letter-spacing:0;text-transform:none;font-weight:400}
td{padding:1.8mm 0;border-bottom:.2mm solid rgba(61,90,128,.4);vertical-align:top}
td.n{width:8mm;font-size:6.4pt;padding-top:2mm;font-weight:300}
td b{font-weight:600;display:block}
td small{font-size:6.2pt;display:block;margin-top:.4mm;font-weight:300}
td.p{text-align:right;width:15mm}
.m-legenda{position:absolute;left:15mm;right:15mm;top:127mm;font-size:5.8pt;line-height:1.5;font-weight:300}
.m-extra{position:absolute;left:15mm;right:42mm;top:137mm;font-size:6.8pt;line-height:1.5;font-weight:300}
.m-extra div{display:grid;grid-template-columns:25mm 1fr;margin-bottom:2.4mm}
.m-extra dt{font-size:5.6pt;padding-top:.3mm}
.m-regole{position:absolute;left:15mm;right:42mm;top:164mm;font-size:6.6pt;line-height:1.5;font-weight:300}
.m-saluto{position:absolute;right:16mm;bottom:12mm;font-size:16pt}
"""))

print("ok")
