# Parti in comune tra le prove di brand: i disegni del sito in vettoriale e la mappa disegnata a tratto
# delle uscite (costa, rotta tratteggiata, tappe, onde), dai dati delle mappe del sito.
import json, math, pathlib, random, re

ROOT = pathlib.Path(__file__).parent.parent
SEGNI = ROOT / "social" / "sorgente" / "segni"
MAPS = json.loads(re.search(r"export const MAPS = (\{.*\});?\s*$",
                            (ROOT / "social" / "sorgente" / "js" / "maps-data.js").read_text(), re.S).group(1))

def _segno(nome):
    src = (SEGNI / f"{nome}.svg").read_text()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", src, flags=re.S)
    return vb, inner


def segno_in(nome, cx, cy, size, rot=0):
    """Un disegno centrato in (cx, cy), lato maggiore = size, nelle unità dell'svg che lo contiene."""
    vb, inner = _segno(nome)
    s = size / max(vb[2], vb[3])
    return (f'<g transform="translate({cx:.2f} {cy:.2f}) rotate({rot:.1f}) scale({s:.4f}) '
            f'translate({-(vb[0] + vb[2] / 2):.1f} {-(vb[1] + vb[3] / 2):.1f})">{inner}</g>')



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


def mappa(rotta, lingua, titolo, vb=None, etichette=None, ink="#3D5A80"):
    """La rotta del sito ridisegnata a tratto: costa, percorso tratteggiato, tappe, onde nel mare."""
    r = MAPS["routes"][rotta]
    x0, y0, w, h = vb or r["vb"]
    pad = w * .04
    x0, y0, w, h = x0 - pad, y0 - pad * 2.2, w + 2 * pad, h + pad * 3.2
    u = w / 100          # unità di misura: 1/100 della larghezza
    poly = _poligoni()
    terra = f'<path d="{MAPS["land"]}" fill="none" stroke="{ink}" stroke-width="{u * .32:.2f}" stroke-linejoin="round"/>'
    rotte = "".join(
        f'<polyline points="{" ".join(map(str, leg))}" fill="none" stroke="{ink}" stroke-width="{u * .3:.2f}" '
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
            segni.append(f'<circle cx="{x}" cy="{y}" r="{u * 1.1:.2f}" fill="{ink}"/>')
            nome = "Marina di Forio"
        else:
            segni.append(f'<circle cx="{x}" cy="{y}" r="{u * .55:.2f}" fill="{ink}"/>')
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
        f'fill="none" stroke="{ink}" stroke-width="{u * .26:.2f}" stroke-linecap="round"/>' for x, y in onde)
    return (f'<svg class="mappa" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">'
            f'<text x="{x0 + w / 2:.1f}" y="{y0 + 4.6 * u:.1f}" text-anchor="middle" font-size="{u * 2.9:.2f}" '
            f'letter-spacing="{u * .7:.2f}" fill="{ink}">{titolo.upper()}</text>'
            f'{terra}{rotte}{tratti}<g fill="{ink}" font-family="DM Mono" letter-spacing="{u * .35:.2f}">{"".join(segni)}</g></svg>')




# ---------------------------------------------------------------- testi
# I dati che mancano restano tra parentesi quadre.
CONTATTI = ["WhatsApp +39 [numero]", "[email]@[dominio]", "[dominio del sito]", "@almar.ischia"]

# conferma di prenotazione: l'esempio è il giro dell'isola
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

# la carta delle uscite: prezzi per la barca intera, IVA inclusa, nelle tre stagioni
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
