#!/usr/bin/env python3
"""Anteprima «Orizzonte 2» (29/12/2026, Michela: «elevare» Orizzonte sul modello di hotelcasapavesi.it).

Genera site/anteprima/orizzonte-2/, in italiano e in inglese. Orizzonte resta com'è.
Testi e foto arrivano dagli stessi file di Orizzonte (build_orizzonte.py, orizzonte_uscite.py,
orizzonte_pagine.py): una correzione fatta lì vale anche qui, basta rilanciare questo script.
Qui ci sono solo l'impaginazione e le poche frasi nuove (N). Stili in site/css/orizzonte-2.css,
movimento in site/js/orizzonte-2.js.
"""
import html
import json
import os
import re

import build_orizzonte as B
import orizzonte_pagine as PG
import orizzonte_uscite as US
import orizzonte2_testi as TX  # regole di Michela del 29/12: prezzi, sbarco, orari, compreso
from orizzonte2_coppa import COPPA, UPDATED, SRC

# Il sole sta in un file solo (lo spazio del sito Wix è limitato a 20 MB)
SOLE_REF = '<svg class="sole" aria-hidden="true" focusable="false" viewBox="0 0 334 334"><use href="/img/sole.svg#s"/></svg>'
open(os.path.join(os.path.dirname(__file__), "..", "site", "img", "sole.svg"), "w").write(
    re.sub(r'<svg.*?>', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 334 334">', B.SOLE, count=1).replace("<path ", '<path id="s" ', 1) + "\n")

OUT = os.path.join(B.ROOT, "site", "anteprima", "orizzonte-2")
V = "16"    # stili
VJS = "17"  # script
SIZE = json.load(open(os.path.join(B.HERE, "foto_misure.json")))  # misure vere delle foto: mai ingrandite
IG = "https://www.instagram.com/almar.ischia/"

# Foto scelte il 29/12/2026 (Michela: «in alcune parti sono tagliate, altre sono foto brutte»).
# Fuori: foto sfocate e foto della barca con i palazzi della costa dietro. Sei scatti nuovi dello shooting
# (originali in brand/foto-barca/); le altre erano già nella libreria di Wix.
DIVANO, PASSA, PASSA_V, PLANCETTA, SCIA, POZZETTO = (
    "437b213bf91b4249afd5152bf9b556cd", "48ea22d3f0184035bc1b24d2227b83b2", "95592df59d154dd59d7ed4aedc51dadb",
    "1f18be92343c4604a705923c3a73cde0", "a65e1b71835245bca173de6efd366712", "94abbcbb3331424da3b4582b26cda2b8")
US.PH.update({
    # foto di Michela (30/12), già tagliata: sotto si leggeva l'insegna di un ristorante
    "4dcaf80bdc8b4839bc2e1421e0497e30": ("jpg", "La chiesa del Soccorso a Forio, al tramonto", "The Soccorso church in Forio, at sunset"),
    DIVANO: ("jpg", "Il divano di poppa e la scia", "The stern sofa and the wake"),
    PASSA: ("jpg", "Il passavanti, sul mare", "The side deck, over the sea"),
    PASSA_V: ("jpg", "Il passavanti e i riflessi del mare", "The side deck and the light on the sea"),
    PLANCETTA: ("jpg", "La plancetta bagno", "The bathing platform"),
    SCIA: ("jpg", "La plancetta e la scia", "The bathing platform and the wake"),
    POZZETTO: ("jpg", "Il pozzetto visto dall’alto", "The cockpit from above"),
    "f681c624f8304818afc80af6a4d31949": ("jpg", "La Corricella, Procida", "The Corricella, Procida"),
    "89fafc634b644b12ba4040448b3982d4": ("jpg", "La Costiera Amalfitana", "The Amalfi Coast"),
    "f22de2d0cb474ab98858fb522bc41a7f": ("jpg", "Sorrento, i pontili sotto le falesie", "Sorrento, the jetties below the cliffs"),
    "3f367857deeb44d0b8e48eee66c1b3ef": ("jpg", "Le falesie di Sorrento al tramonto", "The cliffs of Sorrento at sunset"),
    "41cbd116c99b4f1fb9c333bfbad25830": ("jpg", "Sorrento, un pontile sul mare", "Sorrento, a jetty on the sea"),
    "769577dc331c401d8c1e7efdeaa25f11": ("jpg", "Sorrento, il porticciolo", "Sorrento, the little harbour"),
    "ef4527307caa4e85b1d502f9da5361e7": ("jpg", "Il faro di Ventotene", "The Ventotene lighthouse"),
    "b4e845fea035488caaa0653fd82da248": ("jpg", "Capri, i Faraglioni dall’alto", "Capri, the Faraglioni from above"),
    "daddb528b5a94c509d0503526f1b348d": ("jpg", "La Corricella al tramonto", "The Corricella at sunset"),
    "537e4c340eca4825b9718d64f55ac874": ("jpg", "Positano dal mare", "Positano from the sea"),
    "ce60472679c248b2889079168bb81eec": ("jpg", "Sant’Angelo", "Sant’Angelo"),
    "557582cecb4a44388309e799884bf1c7": ("jpg", "La chiesa del Soccorso, Forio", "The Soccorso church, Forio"),
})
# Punto da tenere nell'inquadratura quando la foto viene tagliata (x, y da 0 a 1; se manca, il centro)
FOCUS = {
    "4dcaf80bdc8b4839bc2e1421e0497e30": (.5, .6),
    "8f142d1dfbd04bbc803ab701802b10ee": (.5, .2), "f681c624f8304818afc80af6a4d31949": (.5, .6),
    US.G["corricella"]: (.5, .63), US.G["reti"]: (.5, .65), "850812dd077e42309af45a6321c138a7": (.5, .8),
    "dcb00431503c4634ae7dbf2881be57d1": (.5, .4), US.G["forio"]: (.1, .5), US.G["far_mare"]: (.5, .75),
    "9973be9d5ede41e38066efc19fb54cb0": (.5, .4), US.G["castello"]: (.5, .25), US.G["sa_porto"]: (.5, .6),
    US.AC_VESUVIO: (.5, .76), US.AC_NAPOLI: (.3, .95),
}
# Foto larghe in apertura delle giornate (serve una foto orizzontale e grande)
HERO = {
    "ischia-round-the-island": "8f142d1dfbd04bbc803ab701802b10ee", "ischia-and-procida": "f681c624f8304818afc80af6a4d31949",
    "capri": US.G["far_alto"], "amalfi-and-positano": "850812dd077e42309af45a6321c138a7",
    "sorrento": "ab9970f22e1c45d785bcc3bda08a5b4a", "ventotene": "d641550de0364b57ac289f0ba57c8fee",
    "ischia-half-day": "dcb00431503c4634ae7dbf2881be57d1", "sant-angelo-and-ischia-ponte": "ce60472679c248b2889079168bb81eec",
    "the-sunset": "1051e4bfbfbf4c54b9a1319e8c9cdd49", "dinner-in-procida": US.G["corricella"],  # scelta da Michela, 29/12
    "americas-cup": US.AC_VESUVIO, "your-stay-at-sea": PASSA, "your-own-day": DIVANO, "transfer": SCIA,
}
# Foto verticali: la colonna che resta ferma mentre scorrono i testi
TALL = {
    "ischia-round-the-island": US.G["sa_mare"], "ischia-and-procida": US.G["reti"], "capri": US.G["far_mare"],
    "amalfi-and-positano": "9973be9d5ede41e38066efc19fb54cb0", "the-sunset": US.GOLD, "dinner-in-procida": US.G["reti"],
    "sorrento": "3f367857deeb44d0b8e48eee66c1b3ef", "ventotene": "ef4527307caa4e85b1d502f9da5361e7",
    "ischia-half-day": US.G["castello"], "sant-angelo-and-ischia-ponte": US.G["castello"], "transfer": US.G["miseno"],
}
# La fila di quattro foto verticali
STRIP = {
    "ischia-round-the-island": [US.G["castello"], US.G["boa"], US.BLUE, US.G["ponte"]],
    "ischia-and-procida": ["47d3ce4971174ca1ad6ca4d3fed6c3af", US.SNACK, "9a7e1ef578df4eadb418b7c269853fca", US.G["boa"]],
    "capri": [US.G["far_blu"], US.APE, "d63acceb66444a50bfe1fffad806ca21", "b4e845fea035488caaa0653fd82da248"],
    "amalfi-and-positano": ["89fafc634b644b12ba4040448b3982d4", US.G["costiera"], US.SNACK, "636aa4dc6f274e4581b12911e3dd338f"],
    "sorrento": ["f22de2d0cb474ab98858fb522bc41a7f", "41cbd116c99b4f1fb9c333bfbad25830", "5c93f7542c5c4aa78c8d85bb2f39f8ba", "769577dc331c401d8c1e7efdeaa25f11"],
    "ventotene": [PASSA_V, US.APE, "5c93f7542c5c4aa78c8d85bb2f39f8ba", US.SNACK],
    "ischia-half-day": [US.G["sa_mare"], US.SNACK, US.G["boa"], "f19874adaf8d41bbb50abd360c13e9f4"],
    "sant-angelo-and-ischia-ponte": [US.G["sa_mare"], "b413a6ac5b774fa6804cabf94e669b6d", US.G["ponte"], "f19874adaf8d41bbb50abd360c13e9f4"],
    "the-sunset": ["e8e0658eea3441dbb8245157f6858364", US.G["forio_porto"], US.APE, "557582cecb4a44388309e799884bf1c7"],
    "dinner-in-procida": ["daddb528b5a94c509d0503526f1b348d", US.G["reti"], US.GOLD, "9a7e1ef578df4eadb418b7c269853fca"],
    "your-own-day": [US.BLUE, PASSA_V, US.PASTA, US.G["boa"]],
    "your-stay-at-sea": [US.G["far_mare"], US.G["corricella"], US.SNACK, US.G["castello"]],
    "transfer": [US.G["corricella"], PASSA_V, "d63acceb66444a50bfe1fffad806ca21", "537e4c340eca4825b9718d64f55ac874"],
}
IG_PH = [PLANCETTA, "b168e3354b034906acdd7d9b87656453", "557582cecb4a44388309e799884bf1c7", PASSA_V, US.PASTA, "47d3ce4971174ca1ad6ca4d3fed6c3af"]
HOME_DAYS = ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "the-sunset", "dinner-in-procida"]
# I disegni di Almar abbinati alle uscite (abbinamenti approvati da Michela, 29/12)
SEGNI = {
    "ischia-round-the-island": "conchiglia", "ischia-and-procida": "stella2", "capri": "limoni", "amalfi-and-positano": "uva",
    "sorrento": "limone", "ventotene": "cavalluccio", "ischia-half-day": "infradito", "sant-angelo-and-ischia-ponte": "granchio",
    "the-sunset": "sole", "dinner-in-procida": "perla", "your-stay-at-sea": "telo", "americas-cup": "barca",
    "your-own-day": "fiore", "transfer": "barca",
}

N = {
    "it": dict(
        lang_name="English", close="Chiudi", nav=[("Le giornate", "esperienze.html"), ("La barca", "flotta.html"), ("Chi siamo", "chi-siamo.html"), ("Domande", "domande.html")],
        partner=("Concierge e partner", "partner.html"),
        intro_h="Local, by local.<br>Portiamo in mare i nostri ospiti come porteremmo gli amici.",
        intro_p="Almar nasce a Marina di Forio, sul lato ovest di Ischia. Andiamo nei posti che conosciamo da sempre, senza fretta.",
        boat_h="Fratelli Aprea, Sorrento 36",
        days_h="Un’isola, un golfo, una giornata alla volta",
        days_p="Scegli una giornata della carta e la data. Ci sono anche le mezze giornate, le uscite di sera e i transfer. Se hai in mente un percorso tuo, lo costruiamo insieme.",
        days_all="Tutte le giornate", fullday="Giornata intera", see="Vedi come funziona", see_tr="Chiedi un transfer", req_this="Richiedi",
        lunch_h="A pranzo, scegli tu",
        occ_h="Un compleanno, una proposta, una sorpresa",
        inc_h="Compreso in ogni uscita", inc_p="Imbarco a Marina di Forio o al pontile del tuo hotel, a Ischia e in tutto il Golfo.",
        c1=("Il tuo soggiorno in mare", "Resti qualche giorno? Ogni mattina la stessa barca e le stesse persone, ogni giorno un mare diverso.", "esperienza-your-stay-at-sea.html"),
        c2=("Transfer", "Da un punto all’altro del Golfo, anche senza passare da Forio. Giorno e notte, con i bagagli a bordo.", "esperienza-transfer.html"),
        carta_h="La carta del mare", from_="Dal mare", route="Il percorso", hours="Orari",
        choose="Il pranzo", know="Da sapere", incl="Compreso", others="Le altre giornate",
        howto="Come funziona la richiesta", on_deck="In coperta", below="Sottocoperta", numbers="La scheda"),
    "en": dict(
        lang_name="Italiano", close="Close", nav=[("Days at sea", "experiences.html"), ("The boat", "fleet.html"), ("About", "about.html"), ("Questions", "faq.html")],
        partner=("Concierge & partners", "partners.html"),
        intro_h="Local, by local.<br>We take our guests to sea the way we would take our friends.",
        intro_p="Almar was born in Marina di Forio, on the west side of Ischia. We go to the places we have always known, never in a hurry.",
        boat_h="Fratelli Aprea, Sorrento 36",
        days_h="One island, one gulf, one day at a time",
        days_p="Choose a day from the menu and a date. There are half days, evenings out and transfers too. If you have a route of your own in mind, we’ll put it together with you.",
        days_all="All the days", fullday="Full day", see="How it works", see_tr="Ask for a transfer", req_this="Request",
        lunch_h="Lunch, your way",
        occ_h="A birthday, a proposal, a surprise",
        inc_h="Included on every outing", inc_p="Boarding at Marina di Forio or at your hotel’s jetty, on Ischia and across the Gulf.",
        c1=("Your stay at sea", "Staying a few days? The same boat and the same people every morning, a different sea every day.", "experience-your-stay-at-sea.html"),
        c2=("Transfers", "From any point in the Gulf to any other, with no need to pass through Forio. Day and night, with your luggage on board.", "experience-transfer.html"),
        carta_h="The sea menu", from_="From the sea", route="The route", hours="Hours",
        choose="Lunch", know="Good to know", incl="Included", others="More days at sea",
        howto="How your request works", on_deck="On deck", below="Below deck", numbers="The details"),
}


def plain(s):
    return re.sub(r"</?i>", "", s)


def pic(mid, ratio, alt="", sizes="100vw", lazy=True, cls="", top=2400):
    """ratio = larghezza/altezza. La foto non viene mai chiesta più grande dell'originale."""
    W, H, ext = SIZE[mid]
    w = min(W, round(H * ratio), top)
    out = B.img(mid, w, round(w / ratio), ext=ext, alt=alt, sizes=sizes, lazy=lazy, cls=cls)
    if mid in FOCUS:
        x, y = FOCUS[mid]
        out = out.replace(",q_80/", ",fp_%.2f_%.2f,q_80/" % (x, y)).replace("<img ", '<img style="object-position:%d%% %d%%" ' % (x * 100, y * 100), 1)
    return out


def cap(mid, lang):
    return US.PH[mid][1 if lang == "it" else 2] if mid in US.PH else ""


def pre(t):
    return "esperienza-" if t["lang"] == "it" else "experience-"


def rq(slug, label, cls="lnk"):
    return '<button type="button" class="%s" data-rq="%s">%s</button>' % (cls, slug, label)


def head(t, title, desc, other, cls, preload=""):
    n = N[t["lang"]]
    nav = "".join('<a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if cls.split()[0] == "p-" + f.split(".")[0] else "", x) for x, f in n["nav"])
    ac = COPPA[t["lang"]]
    nav += '<a class="nav-ac" href="%s"%s>%s</a>' % (ac["file"], ' aria-current="page"' if cls.split()[0] == "p-coppa" else "", ac["nav"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="alternate" hreflang="{t['other_lang']}" href="{other}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/orizzonte-2.css?v={V}">{preload}
</head>
<body class="{cls}" data-lang="{t['lang']}">
<a class="skip" href="#main">{t['skip']}</a>
<header class="hd">
<a class="hd-logo" href="{t['file']}" aria-label="{t['home']}">{B.SOLE}<span>Almar</span><small>Ischia</small></a>
<nav class="hd-nav" id="nav" aria-label="Menu">{nav}<a class="only-m" href="{n['partner'][1]}">{n['partner'][0]}</a></nav>
<a class="hd-lang" href="{other}" lang="{t['other_lang']}" hreflang="{t['other_lang']}" aria-label="{n['lang_name']}">{t['other_label']}</a>
{rq("", t['req'], "hd-rq")}
<button type="button" class="burger" aria-expanded="false" aria-controls="nav" aria-label="{t['menu']}"></button>
</header>
<main id="main">
"""


def foot(t, slug=""):
    c, n = B.C[t["lang"]], N[t["lang"]]
    return f"""</main>
<footer class="ft">
<div class="ft-top"><p class="ft-sea">Can’t wait to sea you</p>{rq(slug, t['req_day'], "btn btn-light")}</div>
<div class="ft-mid">{B.logo(tag="div", cls="ft-logo")}</div>
<div class="ft-low"><p>Marina di Forio, Ischia<br><a href="{IG}" target="_blank" rel="noopener">Instagram @almar.ischia</a><br><span class="wa" data-wa>{t['wa']}</span></p>
<p class="ft-legal">{t['legal']}<br><a href="{COPPA[t['lang']]['file']}">{COPPA[t['lang']]['h1']}</a> · <a href="{n['partner'][1]}">{n['partner'][0]}</a> · Privacy policy · Cookie policy · © Almar Ischia</p></div>
</footer>
<dialog class="rq-dlg" id="rq-dlg" aria-labelledby="rq-h">
<div class="rq-dlg-top"><h2 id="rq-h">{plain(c['rq_h'])}</h2><button type="button" class="rq-x" aria-label="{n['close']}">×</button></div>
<div class="req-form" id="rq" data-slug="{slug}"></div>
</dialog>
<script type="module" src="/js/orizzonte-2.js?v={VJS}"></script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""


def cover(mid, h1, alt, sub=""):
    return f"""<section class="cv">
{pic(mid, 16 / 9, alt=alt, lazy=False)}
<div class="cv-t"><h1>{h1}</h1>{'<p>%s</p>' % sub if sub else ''}</div>
</section>
"""


def lead(h, p, link="", tag="h2"):
    ps = p if isinstance(p, list) else [p]
    return f"""<section class="ld wr"><div><{tag}>{h}</{tag}>{"".join('<p>%s</p>' % x for x in ps)}</div>{link}</section>
"""


def split(mid, alt, body, col, flip=False, ratio=1.1):
    return f"""<section class="sp sp-{col}{' sp-flip' if flip else ''}">
<figure data-rv>{pic(mid, ratio, alt=alt, sizes="(max-width:900px) 100vw, 60vw")}</figure>
<div class="sp-t">{body}</div>
</section>
"""


def lunch(body):
    """Il pranzo (Michela, 29/12): sezione essenziale, il suo disegno al posto della foto."""
    return ('<section class="ln2 wr"><img src="/img/pranzo.svg" alt="" width="541" height="494" loading="lazy">'
            '<div>%s</div></section>\n' % body)


def segno(name, cls=""):
    return '<i class="sg%s" style="--d:url(/img/segni/%s.svg)" aria-hidden="true"></i>' % (cls, name)


def strip(items, lang, label, cls="", ratio=1.25):
    return '<div class="st %s" tabindex="0" role="region" aria-label="%s">%s</div>\n' % (cls, label, "".join(
        '<figure>%s</figure>' % pic(m, ratio, alt=cap(m, lang), sizes="(max-width:900px) 78vw, 40vw", top=1400) for m in items))


def tile(t, slug):
    d, L = US.U[slug], US.LB[t["lang"]]
    x = d[t["lang"]]
    line = LINES[t["lang"]].get(slug, x["tag"])
    return ('<li><a href="%s%s.html">%s<h3>%s</h3><p>%s</p><p class="tl-m"><span>%s</span></p></a></li>'
            % (pre(t), slug, segno(SEGNI[slug]), x["name"], line,
               short_time(t, slug)))


def short_time(t, slug):
    sh, x = TX.SHORT[t["lang"]], US.U[slug][t["lang"]]
    return sh.get(slug) or sh.get(US.U[slug]["kind"]) or x["time"][0].upper() + x["time"][1:]


LINES = {}
for _k, _c in B.C.items():
    LINES[_k] = {}
    for _rows, _sl in ((_c["rows_full"], B.SLUGS_FULL), (_c["rows_half"], B.SLUGS_HALF), (_c["rows_multi"], ["your-stay-at-sea"]), (_c["rows_special"], ["americas-cup"])):
        for _r, _s in zip(_rows, _sl):
            LINES[_k][_s] = _r[1][0].upper() + _r[1][1:]
    LINES[_k].update(TX.LINE[_k])
    LINES[_k]["your-own-day"] = _c["own_p"][0].upper() + _c["own_p"][1:]
    LINES[_k]["transfer"] = _c["tr_p"][0].upper() + _c["tr_p"][1:]


def tiles(t, slugs, cls=""):
    return '<ul class="tl %s">%s</ul>\n' % (cls, "".join(tile(t, s) for s in slugs))


def included(t):
    c, n = B.C[t["lang"]], N[t["lang"]]
    return '<section class="inc wr"><div><h2>%s</h2><p>%s</p></div><ul>%s</ul></section>\n' % (
        n["inc_h"], n["inc_p"], "".join("<li>%s</li>" % x for x in c["al"]))


def faqs(items):
    return '<div class="fq">%s</div>' % "".join("<details><summary>%s</summary><p>%s</p></details>" % q for q in items)


def home(t):
    """Home breve (Michela, 29/12: «lo scorrimento della home è veramente troppo lungo, troppe informazioni»).
    Cosa è compreso, domande, percorsi e orari stanno nelle pagine interne."""
    lg, n, p = t["lang"], N[t["lang"]], pre(t)
    rot = "".join('<span%s>%s</span>' % (' class="on"' if i == 0 else "", w + " " + t["script"]) for i, w in enumerate(t["rot"]))
    rows, side = "", ""
    for i, s in enumerate(HOME_DAYS):
        rows += '<li><a href="%s%s.html" data-i="%d"><h3>%s</h3><p>%s</p></a></li>' % (p, s, i, US.U[s][lg]["name"], n["fullday"] if US.U[s]["kind"] == "full" else short_time(t, s))
        side += '<div class="dy-p%s">%s</div>' % (" on" if i == 0 else "", pic(HERO[s], 1.25, sizes="(max-width:900px) %s, 50vw" % ("100vw" if i == 0 else "1px"), top=1400))
    ln = US.lunch("ischia-round-the-island", lg)
    ig = "".join('<a href="%s" target="_blank" rel="noopener" aria-label="%s">%s</a>' % (IG, t["ig_post"], pic(m, 1, sizes="(max-width:900px) 32vw, 15vw", top=600)) for m in IG_PH)
    three = "".join('<li>%s<h2>%s</h2><p>%s</p><a class="lnk" href="%s">%s</a></li>' % x for x in (
        (segno("fiore"), n["occ_h"], t["occ_p"][0], t["occ_href"], t["occ_btn"]),
        (segno("telo"), n["c1"][0], n["c1"][1], n["c1"][2], n["see"]),
        (segno("barca"), n["c2"][0], n["c2"][1], n["c2"][2], n["see_tr"])))
    pre_ = '\n<link rel="preload" as="image" href="%s" fetchpriority="high">' % B.POSTER
    return head(t, t["title"], t["desc"], t["other"], "p-home over", pre_) + f"""<section class="hero">
<video class="hero-v" autoplay muted loop playsinline preload="auto" poster="{B.POSTER}" aria-label="{t['video_label']}"><source media="(max-width:899px) and (orientation:portrait)" src="{B.VIDEO_TEL}" type="video/mp4"><source src="{B.VIDEO_PC}" type="video/mp4"></video>
<div class="hero-logo" aria-hidden="true">{B.SOLE}<span>Almar</span><small>Ischia</small></div>
<div class="hero-b"><h1 aria-label="{t['rot'][0]} {t['script']}"><span class="rot" aria-hidden="true">{rot}</span></h1>{rq("", t['req_day'], "lnk")}</div>
</section>
<section class="in2 wr"><h2>{n['intro_h']}</h2><div><p>{n['intro_p']}</p><a class="lnk" href="{n['nav'][2][1]}">{n['nav'][2][0]}</a></div></section>
<section class="dy"><div class="dy-t"><h2>{n['days_h']}</h2><ul>{rows}</ul><a class="lnk" href="{t['days_href']}">{n['days_all']}</a></div><div class="dy-s" aria-hidden="true">{side}</div></section>
{lunch('<h2>%s</h2><p>%s</p><dl>%s</dl>' % (n['lunch_h'], t['s3lead'], "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (o[0], o[2]) for o in ln)))}{split("829aeea2bcc84096a19769e3077a2976", t['boat_alt'][4], '<h2>%s</h2><p>%s</p><a class="lnk" href="%s">%s</a>' % (n['boat_h'], t['s4p'], n['nav'][1][1], t['s4link']), "teak")}<section class="tre wr"><ul>{three}</ul></section>
<section class="ig"><div class="wr"><h2>{plain(t['ig_h'])}</h2><a class="lnk" href="{IG}" target="_blank" rel="noopener">@almar.ischia</a></div><div class="ig-r">{ig}</div></section>
""" + foot(t)


def carta(t):
    lg = t["lang"]
    c, n = B.C[lg], N[lg]
    def grp(i, h, slugs, note=""):
        return '<section class="gr wr" id="%s"><h2>%s</h2>%s%s</section>\n' % (i, plain(h), tiles(t, slugs), note)
    steps = "".join("<li><h3>%s</h3><p>%s</p></li>" % s for s in c["rq_steps"])
    pair = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (o[0], o[2]) for o in US.lunch("ischia-round-the-island", lg))
    # più giorni in evidenza (Michela, 30/12): tre mari diversi, uno accanto all'altro
    giorni = "".join('<figure data-rv>%s<figcaption>%s</figcaption></figure>' % (pic(m, .7, alt=cap(m, lg), sizes="(max-width:900px) 34vw, 24vw", top=900), w)
                     for m, w in ((US.G["castello"], "Ischia"), (US.G["corricella"], "Procida"), (US.G["far_mare"], "Capri")))
    return head(t, c["title"], c["desc"], c["other"], "p-%s over" % c["file"].split(".")[0]) + cover("0d5838a374234dc6a0ec09842c5f9e18", n["carta_h"], cap("0d5838a374234dc6a0ec09842c5f9e18", lg)) + \
        lead(plain(c["intro"]), c["prices"], tag="p") + grp("full", c["full"], B.SLUGS_FULL) + grp("half", c["half"], B.SLUGS_HALF) + \
        lunch("<h2>%s</h2><p>%s</p><dl>%s</dl>" % (n["lunch_h"], t["s3lead"], pair)) + \
        f"""<section class="mg" id="multi"><div class="mg-t"><h2>{n['c1'][0]}</h2><p>{n['c1'][1]}</p><a class="btn" href="{n['c1'][2]}">{n['see']}</a></div>{giorni}</section>
""" + \
        f"""<section class="two" id="extra"><div class="b-ink"><h2>{c['tr_h']}</h2><p class="two-l">{c['tr_route']}</p><p>{c['tr_p'][0].upper() + c['tr_p'][1:]}</p><a class="lnk" href="{c['tr_href']}">{c['tr_link']}</a></div>
<div class="b-teak"><h2>{c['own_h']}</h2><p class="two-l">{c['own_route']}</p><p>{c['own_p'][0].upper() + c['own_p'][1:]}</p><a class="lnk" href="{c['own_href']}">{c['own_link']}</a></div></section>
""" + included(t) + f"""<section class="hw wr" id="richiesta"><div><h2>{plain(c['rq_h'])}</h2><p>{c['rq_p']}</p>{rq("", t['req_day'], "btn")}</div><ol>{steps}</ol></section>
""" + foot(t)


def uscita(t, slug):
    lg = t["lang"]
    c, n, lb, d = B.C[lg], N[lg], US.LB[lg], US.U[slug]
    x, kind = d[lg], d["kind"]
    op = "experience-" if lg == "it" else "esperienza-"
    facts = [(n["hours"], x["time"][0].upper() + x["time"][1:])]
    if kind not in ("own", "multi", "special", "transfer"):
        facts.append((lb["board"], lb["boardV"]))
    facts += [(lb["guests"], lb["guestsV"])]
    ordinary = kind in ("full", "half", "evening")
    facts.append((lb["price"], x["price"] + ("<small>%s</small>" % lb["priceN"] if ordinary else "")))
    out = head(t, "%s · Almar Ischia" % x["name"], html.escape(TX.DESC[lg].get(slug, x["lede"]), quote=True), op + slug + ".html", "p-%s over" % c["file"].split(".")[0])
    out += cover(HERO[slug], x["name"], x["name"])
    btn = x.get("btn", t["req_day"] if kind == "own" else plain(lb["tr_h"]) if kind == "transfer" else plain(lb["rq_h"]))
    out += '<dl class="fc">%s</dl>\n' % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % f for f in facts)
    out += lead(x["lede"], x["body"], rq(slug, btn, "btn"), tag="p")
    gal = [m for m in US.GAL.get(slug, []) if m != HERO[slug]]
    tall = TALL.get(slug) or next((m for m in gal if SIZE[m][1] > SIZE[m][0]), US.SNACK)
    if x["route"] or x.get("stops"):
        txt = ("<h2>%s</h2><ol>%s</ol>" % (x["route_k"], "".join("<li>%s</li>" % r for r in x["route"])) if x["route"]
               else "<h2>%s</h2>%s" % (x["stops_h"], "".join("<p>%s</p>" % r for r in x["stops"])))
        out += (f'<section class="rt"><div class="rt-t">{txt}</div>'
                f'<div class="rt-p"><figure>{pic(tall, .8, alt=cap(tall, lg), sizes="(max-width:900px) 100vw, 50vw")}</figure></div></section>\n')
    if slug in STRIP:
        out += strip(STRIP[slug], lg, x["name"], "st-day", .8)
    ln = US.lunch(slug, lg)
    if ln:
        out += lunch("<h2>%s</h2><div class='ln2-d'>%s</div>" % (n["lunch_h"], "".join("<div><h3>%s</h3><p>%s</p><p class='sm'>%s</p></div>" % (o[0], o[1], o[2][0].upper() + o[2][1:]) for o in ln)))
    know = list(x["know"]) + ([TX.LAND[lg].get(slug) or TX.LAND[lg]["std" if ordinary else "gen"]] if kind not in ("own", "transfer") else []) + ([lb["ask"]] if kind != "transfer" else [])
    if ordinary:
        al = [a for a in c["al"][:-1] if ln or a != TX.WINE[lg]] + x.get("extra", []) + c["al"][-1:]
        out += ('<section class="nf wr"><div><h2>%s</h2><ul>%s</ul></div><div><h2>%s</h2><ul>%s</ul><h2>%s</h2><p>%s.</p></div></section>\n'
                % (n["incl"], "".join("<li>%s</li>" % a for a in al), n["know"], "".join("<li>%s</li>" % k for k in know), lb["no"], x["no"][0].upper() + x["no"][1:]))
    else:
        out += '<section class="nf nf-1 wr"><div><h2>%s</h2><ul>%s</ul></div></section>\n' % (n["know"], "".join("<li>%s</li>" % k for k in know))
    order = [s for s in US.ORDER if s != "americas-cup"]  # la Coppa ha la sua pagina nel menu, non è tra le uscite
    i = order.index(slug)
    oth = [order[(i + k) % len(order)] for k in (1, 2, 3)]
    out += '<section class="gr wr"><h2>%s</h2>%s</section>\n' % (n["others"], tiles(t, oth))
    return out + foot(t, slug)


def coppa(t):
    """America's Cup (Michela, 30/12): voce propria nel menu, testi per chi cerca «Coppa America Napoli 2027»."""
    lg = t["lang"]
    x, n = COPPA[lg], N[lg]
    og = B.img(US.AC_VESUVIO, 1200, 630, ext="jpg").split('src="')[1].split('"')[0]
    txt = lambda s: re.sub(r"<[^>]+>", "", s)
    offer = {"@type": "TouristTrip", "name": x["trip"], "description": x["desc"], "inLanguage": lg,
             "provider": {"@type": "TravelAgency", "name": "Almar Ischia", "sameAs": IG,
                          "address": {"@type": "PostalAddress", "addressLocality": "Forio", "addressRegion": "NA", "addressCountry": "IT"}},
             "subjectOf": {"@type": "WebPage", "name": x["title"], "dateModified": UPDATED["iso"]},
             "about": {"@type": "SportsEvent", "name": "38th America’s Cup", "startDate": "2027-05-22", "endDate": "2027-07-19", "url": SRC["venue"],
                       "location": {"@type": "Place", "name": "Napoli" if lg == "it" else "Naples",
                                    "address": {"@type": "PostalAddress", "addressLocality": "Napoli", "addressCountry": "IT"}}}}
    faq = {"@type": "FAQPage", "inLanguage": lg, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in x["q"] if "[" not in a]}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [offer, faq]}, ensure_ascii=False).replace("</", "<\\/")
    meta = (f'\n<meta property="og:type" content="website">\n<meta property="og:title" content="{x["title"]}">\n<meta property="og:description" content="{x["desc"]}">'
            f'\n<meta property="og:image" content="{og}">\n<meta name="twitter:card" content="summary_large_image">\n<script type="application/ld+json">{ld}</script>')
    ps = lambda a: "".join("<p>%s</p>" % q for q in a)
    dates = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % d for d in x["dates"])
    return head(t, x["title"], x["desc"], x["other"], "p-coppa over", meta) + cover(US.AC_VESUVIO, x["h1"], x["alt_top"], x["sub"]) + \
        '<dl class="fc">%s</dl>\n' % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % f for f in x["facts"]) + \
        lead(x["lede"], x["body"], rq("americas-cup", x["btn"], "btn"), tag="p") + \
        f"""<section class="rt ac-d"><div class="rt-t"><h2>{x['dates_h']}</h2><dl>{dates}</dl><p>{x['dates_p']}</p></div><div class="rt-p"><figure>{pic(US.AC_NAPOLI, .8, alt=x['alt'], sizes="(max-width:900px) 100vw, 50vw")}</figure></div></section>
<section class="two"><div class="b-ink"><h2>{x['sea_h']}</h2>{ps(x['sea'])}{rq("americas-cup", x['btn'])}</div>
<div class="b-teak"><h2>{x['land_h']}</h2>{ps(x['land'])}<a class="lnk" href="{x['land_href']}">{x['land_link']}</a></div></section>
<section class="in2 wr"><h2>{x['stay_h']}</h2><div>{ps(x['stay'])}<a class="lnk" href="{x['stay_href']}">{x['stay_link']}</a></div></section>
<section class="qa wr"><div><h2>{x['q_h']}</h2><p>{x['note']}</p></div>{faqs(x['q'])}</section>
""" + foot(t, "americas-cup")


def barca(t):
    lg = t["lang"]
    b, n = B.BT[lg], N[lg]
    li = 1 if lg == "it" else 2
    spec = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % s for s in b["spec"])
    def fig(m, r, s):
        return '<figure data-rv>%s<figcaption>%s</figcaption></figure>' % (pic(m[0], r, alt=m[li], sizes="(max-width:900px) 100vw, %s" % s), m[li])
    D, W = list(B.BT_DECK), B.BT_BELOW
    D[4] = (PLANCETTA,) + D[4][1:]
    return head(t, b["title"], b["desc"], b["other"], "p-%s over" % b["file"].split(".")[0]) + cover(POZZETTO, plain(b["h1"]), cap(POZZETTO, lg)) + \
        lead(b["intro"], b["lede"], rq("", t["req_day"], "btn"), tag="p") + \
        split("dcc8c13757f0451181bdab0a6b66ce40", t["boat_alt"][3], '<h2>%s</h2><dl>%s</dl>' % (n["numbers"], spec), "teak", ratio=1) + \
        f"""<section class="bt wr"><h2>{n['on_deck']}</h2><div class="bt-a">{fig(D[0], 1.5, "62vw")}{fig(D[4], .98, "36vw")}</div><div class="bt-b">{fig(D[1], 1.35, "32vw")}{fig(D[2], 1.35, "32vw")}{fig(D[3], 1.35, "32vw")}</div></section>
<section class="bt b-ink"><div class="wr"><h2>{n['below']}</h2><div class="bt-b">{fig(W[0], 1.35, "32vw")}{fig(W[1], 1.35, "32vw")}{fig(W[2], 1.35, "32vw")}</div></div></section>
""" + '<section class="gr wr"><h2>%s</h2>%s</section>\n' % (n["days_h"], tiles(t, ["ischia-round-the-island", "capri", "the-sunset"])) + foot(t)


def domande(t):
    b = PG.FAQ[t["lang"]]
    return head(t, b["title"], b["desc"], b["other"], "p-%s flat" % b["file"].split(".")[0]) + f"""<section class="qa qa-p wr"><div><h1>{plain(b['h1'])}</h1><p>{b['intro']}</p><p>{b['end']}</p>{rq("", t['req_day'], "btn")}</div>{faqs(b['q'])}</section>
""" + segno("onda", " sg-onda") + "\n" + foot(t)


def chi_siamo(t):
    b = PG.ABOUT[t["lang"]]
    crew = "".join('<li><p class="ph">%s</p><h3>%s</h3><p>%s</p></li>' % x for x in b["crew"])
    facts = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % x for x in b["facts"])
    return head(t, b["title"], b["desc"], b["other"], "p-%s over" % b["file"].split(".")[0]) + cover(US.G["forio"], plain(b["h1"]), b["alt_top"]) + \
        lead(b["intro"], b["story"], tag="p") + \
        split("4dcaf80bdc8b4839bc2e1421e0497e30", cap("4dcaf80bdc8b4839bc2e1421e0497e30", t["lang"]), "<h2>%s</h2><p>%s</p>" % (plain(b["h2"]), b["p"]), "ink sp-west", ratio=1.7) + \
        f"""<section class="cw wr"><h2>{plain(b['crew_h'])}</h2><ul>{crew}</ul><dl>{facts}</dl></section>
{segno("onda", " sg-onda")}
""" + foot(t)


def partner(t):
    b = PG.PARTNER[t["lang"]]
    steps = "".join("<li><h3>%s</h3><p>%s</p></li>" % s for s in b["steps"])
    desk = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % x for x in b["desk"])
    return head(t, b["title"], b["desc"], b["other"], "p-%s over" % b["file"].split(".")[0]) + cover("1e09839c21c24aacb6ff6c811724af08", plain(b["h1"]), t["boat_alt"][0]) + \
        lead(b["intro"], [], tag="p") + \
        f'<section class="hw hw-1 wr"><h2>{plain(b["steps_h"])}</h2><ol>{steps}</ol></section>\n' + \
        split(US.G["sa_porto"], cap(US.G["sa_porto"], t["lang"]), '<h2>%s</h2><p>%s</p><p>%s</p><a class="lnk" href="%s">%s</a>' % (plain(b["multi_h"]), b["multi"], b["multi2"], b["multi_href"], b["multi_link"]), "ink", ratio=1.05) + \
        f'<section class="cw wr"><h2>{plain(b["desk_h"])}</h2><dl>{desk}</dl></section>\n' + foot(t)


def main():
    os.makedirs(OUT, exist_ok=True)
    for lg, t in B.T.items():
        pages = {t["file"]: home(t), B.C[lg]["file"]: carta(t), B.BT[lg]["file"]: barca(t), PG.FAQ[lg]["file"]: domande(t),
                 PG.ABOUT[lg]["file"]: chi_siamo(t), PG.PARTNER[lg]["file"]: partner(t)}
        pages.update({pre(t) + s + ".html": uscita(t, s) for s in US.ORDER if s != "americas-cup"})
        pages[COPPA[lg]["file"]] = coppa(t)
        for f, h in pages.items():
            open(os.path.join(OUT, f), "w").write(h.replace(B.SOLE, SOLE_REF))
        print(lg, len(pages))


if __name__ == "__main__":
    main()
