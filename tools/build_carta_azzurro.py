"""The sea menu in the azzurro look: two staggered columns, Almar's drawings between the outings,
large drawings crossing the section edges, a navy band for transfers and your own day."""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import shell, M, P
from build_carta import I, L, price
from build_azzurro import apply
OUT = os.path.join(os.path.dirname(__file__), "..", "site", "anteprima", "azzurro")
SIGN = {"ischia-round-the-island": "spirale", "ischia-and-procida": "onde", "capri": "conchiglia", "amalfi-and-positano": "limoni",
        "sorrento": "ventaglio", "ventotene": "cavalluccio", "ischia-half-day": "onda", "sant-angelo-and-ischia-ponte": "stella",
        "the-sunset": "sole", "dinner-in-procida": "perla"}
def seg(n, cls=""):
    return f'<i class="segno {n}{" " + cls if cls else ""}" aria-hidden="true"></i>'
def body(i):
    lang = ("en", "it")[i]; l = L[lang]
    exp = ("experience.html", "esperienza.html")[i]
    cols = {}
    for key, items in I:
        lis = ""
        for slug, ph, en, it in items:
            n, line, time, pv = (en, it)[i]
            lis += (f'<li><a class="cm-it" href="{exp}?slug={slug}">{seg(SIGN[slug])}<span class="cm-n">{n}</span>'
                    f'<span class="cm-l">{line}</span><span class="cm-t">{time}{" · " if time else ""}{price(pv, l, i)}</span></a></li>')
        cols[key] = f'<section class="cm-course" id="{key}"><h2>{l[key]}</h2><ul>{lis}</ul></section>'
    pair = (f'<section class="cm-course cm-pair" id="pair"><h2>{l["pair"]}</h2><ul>' +
            "".join(f'<li><span class="cm-n sm">{a}</span><span class="cm-t">{b}</span></li>' for a, b in l["pairs"]) + "</ul></section>")
    nav = " · ".join(f'<a href="#{k}">{l[k]}</a>' for k in ("full", "half", "pair")) + f' · <a href="#band">{l["tr"]}</a>'
    fine = "".join(f"<p>{x}</p>" for x in l["fine"])
    T = lambda en, it: (en, it)[i]
    strip = "".join(f'<img src="{M}{P[k]}" alt="{a}" loading="lazy" decoding="async">' for k, a in [
        ("fa", T("The Faraglioni, Capri", "I Faraglioni, Capri")), ("pd", T("Marina Corricella, Procida", "Marina Corricella, Procida")),
        ("ps", "Positano"), ("as", "Amalfi"), ("cs", T("The Castello Aragonese, Ischia", "Il Castello Aragonese, Ischia")),
        ("vt", T("Santo Stefano, off Ventotene", "Santo Stefano, davanti a Ventotene"))])
    return f"""<section class="cm-head">
<h1>{l["h"]}</h1>
<p class="cm-intro">{l["intro"]}</p>
<nav class="cm-nav" aria-label="{("Menu sections", "Sezioni della carta")[i]}">{nav}</nav>
<div class="cm-strip">{strip}</div>
</section>
<section class="cm">
{seg("sole", "cm-big cm-big-sun")}
<div class="cm-cols"><div class="cm-col">{cols["full"]}</div><div class="cm-col cm-col-b">{cols["half"]}{pair}</div></div>
{seg("cavalluccio", "cm-big cm-big-sea")}
</section>
<section class="cm-band" id="band">
<div class="cm-band-in">
<div><h2>{l["tr"]}</h2><p class="cm-route">{l["trl"]}</p><p>{l["trn"]}</p><a class="link" href="{exp}?slug=transfer-naples">{("Ask for a quote", "Chiedi un preventivo")[i]}</a></div>
<div><h2>{l["off"]}</h2><p class="cm-route">{l["offn"]}</p><p>{l["offl"]} · {l["offp"]}</p><a class="link" href="{l["bookh"]}">{l["book"]}</a></div>
</div>
</section>
<section class="cm-fine">
<p class="sign">Almar · Marina di Forio, Ischia</p>{fine}
<div class="close-acts"><a class="btn" href="{l["bookh"]}">{l["book"]}</a><span class="wa">WhatsApp {("[number]", "[numero]")[i]}</span></div>
</section>"""
def main():
    for i, name in ((0, "experiences.html"), (1, "esperienze.html")):
        l = L[("en", "it")[i]]
        desc = ("Every private boat day from Marina di Forio, with times and prices.", "Tutte le giornate in barca private da Marina di Forio, con orari e prezzi.")[i]
        h = shell(i, "experiences", l["h"], desc, body(i))
        h = apply(name, h)
        h = h.replace('<body class="p-experiences">', '<body class="p-experiences p-cm">')
        open(os.path.join(OUT, name), "w").write(h)
        print(name, len(h))

if __name__ == "__main__":
    main()
