# Prova «cancelleria»: biglietto da visita, conferma di prenotazione e carta delle uscite
# nell'impostazione dei riferimenti di Michela (disegni a tutto campo come una carta da regalo,
# caratteri da macchina da scrivere, mappa disegnata, un saluto in corsivo), con i colori Almar.
# Tutto è stampabile a un solo colore: l'inchiostro blu mare su carta bianca, cielo o sabbia.
# Uso, dalla cartella del progetto:  python3 brand/cancelleria/genera.py && node brand/cancelleria/render.js
import json, math, pathlib, random, re

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
SEGNI = ROOT / "social" / "sorgente" / "segni"
MAPS = json.loads(re.search(r"export const MAPS = (\{.*\});?\s*$",
                            (ROOT / "social" / "sorgente" / "js" / "maps-data.js").read_text(), re.S).group(1))

INK = "#3D5A80"     # l'unico inchiostro: il blu mare della palette
BIANCO = "#FFFFFF"
CIELO = "#C8D9E6"
SABBIA = "#F2EFE7"

FONTS = '<link rel="stylesheet" href="/social/sorgente/caratteri/fonts.css"><link rel="stylesheet" href="/brand/cancelleria/caratteri/fonts.css">'
SALUTO = "Buon mare!"   # il saluto in corsivo, in italiano anche per gli ospiti stranieri

# I dati che mancano restano tra parentesi quadre.
CONTATTI = ["WhatsApp +39 [numero]", "[email]@[dominio]", "[dominio del sito]", "@almar.ischia"]


# ---------------------------------------------------------------- disegni
def _segno(nome):
    src = (SEGNI / f"{nome}.svg").read_text()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", src, flags=re.S)
    return vb, inner


TUTTI = ["granchio", "limone", "conchiglia", "cavalluccio", "barca", "uva", "stella", "onde", "ventaglio",
         "salvagente", "gelato", "anemone", "limoni", "telo", "ostrica", "perla", "stella2", "conchiglietta",
         "spirale", "onda"]
PICCOLI = {"spirale": .5, "conchiglietta": .55, "ostrica": .7, "perla": .7, "stella2": .7, "onda": .8, "gelato": .9}


def segno_in(nome, cx, cy, size, rot=0):
    """Un disegno centrato in (cx, cy), lato maggiore = size, nelle unità dell'svg che lo contiene."""
    vb, inner = _segno(nome)
    s = size / max(vb[2], vb[3])
    return (f'<g transform="translate({cx:.2f} {cy:.2f}) rotate({rot:.1f}) scale({s:.4f}) '
            f'translate({-(vb[0] + vb[2] / 2):.1f} {-(vb[1] + vb[3] / 2):.1f})">{inner}</g>')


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
def _poligoni():
    out = []
    for sub in re.findall(r"M([^MZ]*)", MAPS["land"]):
        n = list(map(float, sub.split()))
        out.append(list(zip(n[0::2], n[1::2])))
    return out


def _dentro(p, poly):
    x, y = p
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def _dist_seg(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    t = 0 if dx == dy == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def mappa(rotta, lingua, titolo, vb=None, etichette=None):
    """La rotta del sito ridisegnata a tratto: costa, percorso tratteggiato, tappe, onde nel mare."""
    r = MAPS["routes"][rotta]
    x0, y0, w, h = vb or r["vb"]
    pad = w * .04
    x0, y0, w, h = x0 - pad, y0 - pad * 2.2, w + 2 * pad, h + pad * 3.2
    u = w / 100          # unità di misura: 1/100 della larghezza
    poly = _poligoni()
    terra = f'<path d="{MAPS["land"]}" fill="none" stroke="{INK}" stroke-width="{u * .32:.2f}" stroke-linejoin="round"/>'
    rotte = "".join(
        f'<polyline points="{" ".join(map(str, leg))}" fill="none" stroke="{INK}" stroke-width="{u * .3:.2f}" '
        f'stroke-dasharray="{u * 1.1:.2f} {u * .9:.2f}" stroke-linecap="round"/>' for leg in r["legs"] + r["back"])
    segni, ingombri = [], []
    for x, y, key, d, kind in r["stops"]:
        nome = MAPS["names"][key][0 if lingua == "en" else 1]
        dist = u * (2.4 if kind == 0 else 1.8)
        if isinstance(etichette, dict) and key in etichette:
            d, dist = etichette[key][0], etichette[key][1] * u
        a = math.radians(d)
        dx, dy = math.cos(a), -math.sin(a)
        tx, ty = x + dx * dist, y + dy * dist + u * .9
        anchor = "start" if dx > .3 else "end" if dx < -.3 else "middle"
        if kind == 0:
            segni.append(f'<circle cx="{x}" cy="{y}" r="{u * 1.1:.2f}" fill="{INK}"/>')
            nome = "Marina di Forio"
        else:
            segni.append(f'<circle cx="{x}" cy="{y}" r="{u * .55:.2f}" fill="{INK}"/>')
        if etichette and key not in etichette:
            continue
        segni.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="{u * 2.3:.2f}">{nome.upper()}</text>')
        ingombri.append((tx, ty, len(nome) * u * 1.8, anchor))
    for nome, lx, ly in MAPS["labels"]:
        if x0 < lx < x0 + w and y0 < ly < y0 + h:
            segni.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" font-size="{u * 3.4:.2f}" '
                         f'letter-spacing="{u * 1.1:.2f}" font-weight="500">{nome}</text>')
            ingombri.append((lx, ly, len(nome) * u * 3.4 * .8, "middle"))
    # onde: piccoli tratti nel mare, lontani dalla costa, dalla rotta e dalle scritte
    rnd = random.Random(3)
    punti_rotta = [(leg[i], leg[i + 1]) for leg in r["legs"] for i in range(0, len(leg), 2)]
    onde = []
    for _ in range(4000):
        if len(onde) >= 16:
            break
        p = (rnd.uniform(x0 + 4 * u, x0 + w - 8 * u), rnd.uniform(y0 + 9 * u, y0 + h - 4 * u))
        if any(_dentro(p, pl) for pl in poly):
            continue
        if min(_dist_seg(p, a, b) for pl in poly for a, b in zip(pl, pl[1:] + pl[:1])) < 6 * u:
            continue
        if min(_dist_seg(p, a, b) for a, b in zip(punti_rotta, punti_rotta[1:])) < 6 * u:
            continue
        if any(abs(p[1] - ty + u) < 4.5 * u and (
                (an == "start" and tx - 8 * u < p[0] < tx + lw + 3 * u) or
                (an == "end" and tx - lw - 8 * u < p[0] < tx + 3 * u) or
                (an == "middle" and abs(p[0] + 3 * u - tx) < lw / 2 + 5 * u)) for tx, ty, lw, an in ingombri):
            continue
        if any(math.hypot(p[0] - o[0], p[1] - o[1]) < 13 * u for o in onde):
            continue
        onde.append(p)
    tratti = "".join(
        f'<path d="M{x:.1f} {y:.1f} q{u:.2f} {-u * .8:.2f} {2 * u:.2f} 0 t{2 * u:.2f} 0 '
        f'M{x + 1.4 * u:.1f} {y + 1.3 * u:.1f} q{u:.2f} {-u * .8:.2f} {2 * u:.2f} 0 t{2 * u:.2f} 0" '
        f'fill="none" stroke="{INK}" stroke-width="{u * .26:.2f}" stroke-linecap="round"/>' for x, y in onde)
    return (f'<svg class="mappa" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">'
            f'<text x="{x0 + w / 2:.1f}" y="{y0 + 4.6 * u:.1f}" text-anchor="middle" font-size="{u * 2.9:.2f}" '
            f'letter-spacing="{u * .7:.2f}" fill="{INK}">{titolo.upper()}</text>'
            f'{terra}{rotte}{tratti}<g fill="{INK}" font-family="DM Mono" letter-spacing="{u * .35:.2f}">{"".join(segni)}</g></svg>')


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
TESTI = {
    "it": dict(
        conferma="Conferma di prenotazione", numero="N. [numero]",
        intro="Ciao [Nome], la tua giornata in mare è confermata. Qui sotto trovi tutto quello che ti serve.",
        campi=[("Ospite", "[Nome Cognome]"), ("Uscita", "Ischia, il giro dell’isola"), ("Data", "[giorno mese anno]"),
               ("Partenza", "09:00 · Marina di Forio, [pontile]"), ("Rientro", "16:00"),
               ("Ospiti", "[numero], fino a dieci"), ("Pranzo", "[a bordo / a terra]"),
               ("Prezzo", "€ [importo] · barca intera, IVA inclusa")],
        pagamenti="Pagamenti",
        pag=[("Acconto 30%", "€ [importo]", "ricevuto il [data]"),
             ("Saldo", "€ [importo]", "entro il [data], 24 ore prima della partenza")],
        meteo_t="Il meteo",
        meteo="Se il mare non lo permette, ti avvisiamo entro 24 ore prima della partenza, prima del saldo. "
              "Scegliamo insieme un’altra data, se c’è disponibilità, oppure ti rimborsiamo.",
        mappa="Il giro dell’isola", scrivici="Per qualsiasi cosa, scrivici",
    ),
    "en": dict(
        conferma="Booking confirmation", numero="No. [number]",
        intro="Hello [Name], your day at sea is confirmed. Below is everything you need.",
        campi=[("Guest", "[Name Surname]"), ("Trip", "Ischia, round the island"), ("Date", "[day month year]"),
               ("Departure", "09:00 · Marina di Forio, [pier]"), ("Return", "16:00"),
               ("Guests", "[number], up to ten"), ("Lunch", "[on board / ashore]"),
               ("Price", "€ [amount] · whole boat, VAT included")],
        pagamenti="Payments",
        pag=[("30% deposit", "€ [amount]", "received on [date]"),
             ("Balance", "€ [amount]", "by [date], 24 hours before departure")],
        meteo_t="The weather",
        meteo="If the sea doesn’t allow it, we let you know up to 24 hours before departure, before the balance. "
              "We choose another date together, if available, or we refund you.",
        mappa="Round the island", scrivici="For anything at all, write to us",
    ),
}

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
CARTA = {
    "it": dict(
        titolo="la carta del mare", sotto="Giornate private da Marina di Forio",
        prezzi="Prezzi per la barca intera, IVA inclusa", stagioni=("Bassa", "Media", "Alta"),
        legenda="Bassa: aprile, maggio, ottobre, novembre · Media: giugno, settembre · Alta: luglio, agosto",
        gruppi=[("Giornate intere", [
            ("I", "Ischia, il giro dell’isola", "09:00–16:00 · quattro bagni", (1500, 2000, 2300)),
            ("II", "Ischia e Procida", "due isole", (1700, 2200, 2500)),
            ("III", "Capri", "08:30–17:30 · i Faraglioni dal basso", (1950, 2600, 3000)),
            ("IV", "Amalfi e Positano", "08:30–17:30 · il fiordo di Furore", (2300, 3050, 3500)),
            ("V", "Ventotene", "in mare aperto fino alle isole Pontine", (2300, 3050, 3500))]),
            ("La sera", [
            ("VI", "Il tramonto", "18:30–21:30 · dietro Punta Imperatore", (400, 800, 1000)),
            ("VII", "Cena a Procida", "dalle 18:30 · alla Corricella all’imbrunire", (500, 900, 1100))])],
        pranzo=("Pranzo a bordo", "+ € 200 a barca"),
        transfer=("Transfer", "Napoli · Procida · Capri · Sorrento · Positano · Amalfi. Privati, nei due sensi, "
                              "bagagli a bordo. Giorno e notte, preventivo su richiesta su WhatsApp."),
        regole="Fino a dieci ospiti, un solo gruppo a bordo. Acconto 30% alla conferma, saldo 24 ore prima.",
        migliaia=".",
    ),
    "en": dict(
        titolo="the sea menu", sotto="Private days from Marina di Forio",
        prezzi="Prices for the whole boat, VAT included", stagioni=("Low", "Mid", "High"),
        legenda="Low: April, May, October, November · Mid: June, September · High: July, August",
        gruppi=[("Full days", [
            ("I", "Ischia, round the island", "09:00–16:00 · four swims", (1500, 2000, 2300)),
            ("II", "Ischia and Procida", "two islands", (1700, 2200, 2500)),
            ("III", "Capri", "08:30–17:30 · the Faraglioni from below", (1950, 2600, 3000)),
            ("IV", "Amalfi and Positano", "08:30–17:30 · the fjord of Furore", (2300, 3050, 3500)),
            ("V", "Ventotene", "open sea to the Pontine islands", (2300, 3050, 3500))]),
            ("Evenings", [
            ("VI", "The sunset", "18:30–21:30 · behind Punta Imperatore", (400, 800, 1000)),
            ("VII", "Dinner in Procida", "from 18:30 · into the Corricella at dusk", (500, 900, 1100))])],
        pranzo=("Lunch on board", "+ € 200 per boat"),
        transfer=("Transfers", "Naples · Procida · Capri · Sorrento · Positano · Amalfi. Private, both ways, "
                               "luggage on board. Day and night, quoted on request on WhatsApp."),
        regole="Up to ten guests, one party on board. 30% deposit to confirm, balance 24 hours before.",
        migliaia=",",
    ),
}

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
