"""Anteprima «Landing mare» (22/12/2026): una pagina sola, staccata da Orizzonte, ispirata alla landing di
Marittimo Milano Marittima che Michela ha indicato (titoli in maiuscolo geometrico, una riga scritta a mano,
schede piene con i disegni, foto a gruppi e inclinate, la fascia a righe con la foto ovale), ma con la palette
marina 6 (blu profondo, rosso, azzurro) e il fondo bianco. Testi: solo quelli già approvati, da
build_orizzonte.py e orizzonte_uscite.py. Stili: site/css/landing-mare.css. Uscita: site/anteprima/landing-mare/
(it.html e index.html). I bottoni «Richiedi» aprono il modulo dell'anteprima Orizzonte."""
import os, re, html
import build_orizzonte as B
import orizzonte_uscite as U

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "anteprima", "landing-mare")
V = "1"


def segno(name):
    s = open(os.path.join(ROOT, "site", "img", "segni", name + ".svg")).read()
    return re.sub(r"<\?xml[^>]*>", "", s).replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1)


def img(mid, ext, w, h, alt="", cls="", lazy=True):
    return B.img(mid, w, h, ext, cls=cls, alt=alt, sizes="(max-width:760px) 100vw, 50vw", lazy=lazy)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


PH = dict(prua=("b05e219db1ea45c98ace220301675535", "jpeg"), prendisole=("1e09839c21c24aacb6ff6c811724af08", "jpg"),
          pasta=("f6d26f56606b417b962eb28d93b67ba9", "jpg"), fiancata=("dcc8c13757f0451181bdab0a6b66ce40", "jpg"),
          forio=("92149af3d7b540d2913f3ef0f10f7b6d", "jpg"), procida=("773b9d27570d455d9427e138182e0282", "jpg"),
          capri=("ab686b83b7f5433f8c888082783a00ed", "jpeg"), scia=("43647a4de23240c3b017f296c236158b", "jpg"))

L = {
    "it": dict(file="it.html", other="index.html", other_label="EN", pre="esperienza-", req="Richiedi",
               req_href="../orizzonte/esperienze.html#richiesta", place="Marina di Forio · Ischia",
               hero_a="Il Golfo di Napoli", hero_s="dal mare",
               st_h="Il mare è tuo.", st_s="Al resto pensiamo noi.", st_btn="Richiedi la tua giornata",
               st_alt=["Il prendisole a prua", "Il pranzo a bordo", "La fiancata con la scritta Fratelli Aprea"],
               lbl_h="Local, by local", lbl_btn="Chi siamo", lbl_href="../orizzonte/chi-siamo.html",
               lbl_alt=["Forio", "Procida, la Corricella", "Capri, i Faraglioni"],
               days_h="Le giornate", days_s="in barca", days_p="Scegli la giornata e la data: ti rispondiamo noi per confermare.",
               prev="Giornate precedenti", next="Giornate successive", all="Tutte le giornate", all_href="../orizzonte/esperienze.html",
               boat_h="La barca", boat_btn="Scopri la barca", boat_href="../orizzonte/flotta.html", boat_alt="La scia della barca",
               cards_h="A bordo", cards_p="I dettagli che fanno la giornata: quelli che ti aspetti e quelli che non dimentichi.",
               cards=[("limoni", "Il pranzo"), ("uva", "Prosecco e vini"), ("stella", "Le occasioni"), ("salvagente", "Intorno a voi"), ("barca", "L’imbarco")],
               pasta_alt="Il pranzo a bordo",
               tk_k="La richiesta", tk_s="come funziona",
               close_a="Can’t wait to", close_s="sea you", legal="[Ragione sociale] · Sede legale [indirizzo] · P. IVA [numero] · REA [numero]",
               privacy="Privacy policy · Cookie policy", skip="Vai al contenuto", lang="it",
               title="Il Golfo di Napoli, dal mare · Almar Ischia [Landing mare]"),
    "en": dict(file="index.html", other="it.html", other_label="IT", pre="experience-", req="Request",
               req_href="../orizzonte/experiences.html#richiesta", place="Marina di Forio · Ischia",
               hero_a="The Gulf of Naples", hero_s="from the sea",
               st_h="The sea is yours.", st_s="We take care of the rest.", st_btn="Request your day",
               st_alt=["The sun pad on the bow", "Lunch on board", "The hull with the Fratelli Aprea lettering"],
               lbl_h="Local, by local", lbl_btn="About us", lbl_href="../orizzonte/about.html",
               lbl_alt=["Forio", "Procida, the Corricella", "Capri, the Faraglioni"],
               days_h="Days", days_s="at sea", days_p="Choose the day and the date: we reply to confirm.",
               prev="Previous days", next="Next days", all="All the days", all_href="../orizzonte/experiences.html",
               boat_h="The boat", boat_btn="See the boat", boat_href="../orizzonte/fleet.html", boat_alt="The boat’s wake",
               cards_h="On board", cards_p="The details that make the day: the ones you expect and the ones you don’t forget.",
               cards=[("limoni", "Lunch"), ("uva", "Prosecco and wines"), ("stella", "Special occasions"), ("salvagente", "Around you"), ("barca", "Boarding")],
               pasta_alt="Lunch on board",
               tk_k="Your request", tk_s="how it works",
               close_a="Can’t wait to", close_s="sea you", legal="[Company name] · Registered office [address] · VAT [number] · REA [number]",
               privacy="Privacy policy · Cookie policy", skip="Skip to content", lang="en",
               title="The Gulf of Naples, from the sea · Almar Ischia [Landing mare]"),
}


def page(lang):
    t, l = B.T[lang], L[lang]
    other = lambda p: p if lang == "it" else {"chi-siamo.html": "about.html"}.get(p, p)
    best = strip_tags(t["s3best"]).split(". ")
    best_short = best[1] + "." if len(best) > 1 else best[0]
    occ = strip_tags(t["occ_h"])
    texts = [t["s3lead"], best_short, occ + " " + t["occ_p"][0].split(":")[0] + ".", t["occ_p"][1], t["facts"][0][1]]
    cards = "".join(
        f'<li class="card"><span class="ico">{segno(ic)}</span><div><h3>{name}</h3><p>{txt}</p></div></li>'
        for (ic, name), txt in zip(l["cards"], texts))
    cards = cards.replace('</li><li class="card"><span class="ico">' + segno("stella"),
                          f'</li><li class="card card-ph">{img(*PH["pasta"], 900, 420, l["pasta_alt"])}</li><li class="card"><span class="ico">' + segno("stella"), 1)
    days = []
    for slug in U.ORDER:
        if slug in ("transfer", "your-stay-at-sea", "your-own-day", "americas-cup"):
            continue
        d = U.U[slug]
        mid, ext = d["img"]
        x = d[lang]
        days.append(f'<li><a href="../orizzonte/{l["pre"]}{slug}.html">{img(mid, ext, 640, 800, x["name"])}'
                    f'<h3>{x["name"]}</h3><p>{x["tag"]}</p></a>'
                    f'<a class="btn btn-s" href="../orizzonte/{l["pre"]}{slug}.html#richiesta">{l["req"]}</a></li>')
    stack = "".join(f'<figure>{img(*PH[k], 900, 300, a)}</figure>' for k, a in zip(("prendisole", "pasta", "fiancata"), l["st_alt"]))
    coll = "".join(f'<figure class="c{i}">{img(*PH[k], 600, 760, a)}</figure>' for i, (k, a) in enumerate(zip(("forio", "procida", "capri"), l["lbl_alt"])))
    steps = "".join(f'<li><h3>{k}</h3><p>{v}</p></li>' for k, v in t["facts"])
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{l['title']}</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&family=Marcellus&family=Sacramento&display=swap">
<link rel="stylesheet" href="/css/landing-mare.css?v={V}">
</head><body>
<a class="skip" href="#main">{l['skip']}</a>
<header class="top">
  {B.logo(href=l['file'], label='Almar Ischia')}
  <p class="place">{l['place']}</p>
  <nav class="top-r"><a class="lang" href="{l['other']}">{l['other_label']}</a><a class="btn" href="{l['req_href']}">{l['req']}</a></nav>
</header>
<main id="main">
<section class="hero">{img(*PH['prua'], 2000, 1200, t['video_label'] if 'video_label' in t else '', lazy=False)}
  <div class="hero-t"><h1>{l['hero_a']}<span class="scr">{l['hero_s']}</span></h1><p>{t['intro']}</p></div></section>

<section class="st wrap"><div class="stack">{stack}</div>
  <div class="st-t"><h2>{l['st_h']}</h2><p class="lead">{t['facts'][1][1]}</p><p class="scr big">{l['st_s']}</p>
  <a class="btn" href="{l['req_href']}">{l['st_btn']}</a></div></section>

<section class="lbl"><div class="wrap lbl-in">
  <div class="lbl-t"><p class="k">{t['lbl_k']}</p><h2>{l['lbl_h']}</h2></div>
  <div class="coll"><span class="sun" aria-hidden="true">{B.SOLE}</span>{coll}</div>
  <div class="lbl-p"><p>{t['lbl_p']}</p><a class="btn" href="{l['lbl_href']}">{l['lbl_btn']}</a></div></div></section>

<section class="days" aria-labelledby="days-h"><div class="wrap">
  <h2 id="days-h" class="mix">{l['days_h']} <span class="scr">{l['days_s']}</span></h2><p class="sub">{l['days_p']}</p></div>
  <div class="car-w"><ul class="car" id="car">{''.join(days)}</ul>
  <button class="arr arr-p" type="button" aria-controls="car" aria-label="{l['prev']}">&#8592;</button>
  <button class="arr arr-n" type="button" aria-controls="car" aria-label="{l['next']}">&#8594;</button></div>
  <p class="wrap c"><a class="link" href="{l['all_href']}">{l['all']}</a></p></section>

<section class="riga"><div class="stripes">{img(*PH['scia'], 700, 900, l['boat_alt'], cls='oval')}</div>
  <div class="riga-t"><h2>{l['boat_h']}</h2><p class="scr">{strip_tags(t['s4h'])}</p><p>{t['s4p']}</p>
  <a class="btn btn-s" href="{l['boat_href']}">{l['boat_btn']}</a></div></section>

<section class="bordo wrap"><header class="bordo-h"><h2>{l['cards_h']}</h2><p>{l['cards_p']}</p></header>
  <ul class="cards">{cards}</ul></section>

<section class="tk-w"><div class="tk"><p class="tk-k">{l['tk_k']}</p><p class="scr tk-s">{l['tk_s']}</p>
  <ol>{steps}</ol><a class="btn" href="{l['req_href']}">{t['req_day']}</a></div></section>

<section class="close wrap"><h2>{l['close_a']}</h2><p class="scr huge">{l['close_s']}</p>
  <a class="btn btn-s" href="{l['req_href']}">{t['req_day']}</a></section>
</main>
<footer class="foot"><p>{l['place']} · <a href="https://www.instagram.com/almar.ischia/">@almar.ischia</a></p>
<p>{l['legal']}</p><p>{l['privacy']}</p></footer>
<script>(()=>{{const c=document.getElementById('car');document.querySelectorAll('.arr').forEach(b=>b.addEventListener('click',()=>{{const w=c.querySelector('li').getBoundingClientRect().width+24;c.scrollBy({{left:b.classList.contains('arr-n')?w:-w,behavior:'smooth'}})}}))}})();</script>
</body></html>"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for lang in ("it", "en"):
        open(os.path.join(OUT, L[lang]["file"]), "w").write(page(lang))
    print(OUT, "ok")


if __name__ == "__main__":
    main()
