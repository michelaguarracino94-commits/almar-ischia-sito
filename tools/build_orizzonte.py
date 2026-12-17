#!/usr/bin/env python3
"""Anteprima «Orizzonte» (direzione grafica scelta da Michela il 17/12/2026).

Genera la home in italiano e in inglese in site/anteprima/orizzonte/.
Gli stili sono in site/css/orizzonte.css; colori e caratteri stanno in variabili
(:root), così la stessa pagina si può mostrare anche con le direzioni Terracotta
e Pompei (site/css/orizzonte-terracotta.css, orizzonte-pompei.css, se servono).

Le altre pagine (uscite, barca, domande, partner) per ora restano quelle
dell'anteprima acqua: i collegamenti puntano lì.
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site", "anteprima", "orizzonte")
CSS_V = "1"

SOLE = open(os.path.join(ROOT, "site", "img", "segni", "sole.svg")).read().strip()
SOLE = SOLE.replace("<svg ", '<svg class="sole" aria-hidden="true" focusable="false" ', 1)

MEDIA = "https://static.wixstatic.com/media/600071_%s~mv2.%s"
VIDEO_PC = "https://video.wixstatic.com/video/600071_08201d86bbd94acdae5edd8af014644f/file"
VIDEO_TEL = "https://video.wixstatic.com/video/600071_24c69c48836741f2aaff7b05f75358ba/file"
POSTER = "https://static.wixstatic.com/media/600071_08201d86bbd94acdae5edd8af014644ff000.jpg/v1/fit/w_1600,h_1600,q_80/f.webp"


def img(mid, w, h=None, ext="jpg", cls="", alt="", sizes="100vw", lazy=True, mode="fill"):
    """Foto Wix con copie WebP per ogni schermo."""
    h = h or w
    base = MEDIA % (mid, ext)
    ws = [x for x in (480, 800, 1200, 1600, 2000) if x < w] + [w]
    src = lambda x: "%s/v1/%s/w_%d,h_%d,q_80/f.webp" % (base, mode, x, round(x * h / w))
    srcset = ", ".join("%s %dw" % (src(x), x) for x in ws)
    return '<img%s src="%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s decoding="async">' % (
        ' class="%s"' % cls if cls else "", src(w), srcset, sizes, w, h, html.escape(alt),
        ' loading="lazy"' if lazy else ' fetchpriority="high"')


def logo(tag="a", href="", cls="logo", label=""):
    a = ' href="%s" aria-label="%s"' % (href, label) if tag == "a" else ""
    return '<%s class="%s"%s>%s<span class="logo-w">Almar</span><span class="logo-i">Ischia</span></%s>' % (
        tag, cls, a, SOLE, tag)


T = {
    "it": dict(
        lang="it", file="it.html", other="index.html", other_lang="en", other_label="EN",
        title="Il Golfo di Napoli, dal mare · Almar Ischia",
        desc="Giornate private in barca da Marina di Forio, Ischia: il giro dell’isola, Capri, Procida, la Costiera Amalfitana, il tramonto.",
        skip="Vai al contenuto", menu="Menu", home="Almar Ischia, home",
        nav=[("Le giornate", "esperienze.html"), ("La barca", "flotta.html"), ("Domande", "domande.html"),
             ("Concierge e partner", "partner.html"), ("Chi siamo", "chi-siamo.html")],
        req="Richiedi", req_day="Richiedi una giornata", req_href="esperienze.html#richiesta",
        kicker="Da Marina di Forio · Ischia",
        rot=["Il Golfo di Napoli,", "Ischia,", "Capri,", "la Costiera,"], script="dal mare",
        video_label="Il golfo dalla barca e dall’alto: Ischia, Capri, Positano e la Costiera",
        intro="Un solo gruppo alla volta, fino a dieci ospiti, sul nostro Fratelli Aprea.",
        facts=[("Imbarco", "Da Marina di Forio o dal pontile del tuo hotel, in tutto il Golfo."),
               ("A bordo", "Skipper ed equipaggio di Ischia. Si parla italiano e inglese."),
               ("La richiesta", "Scegli la giornata e la data: ti rispondiamo noi per confermare.")],
        s1="Le giornate", s1h="Le più <i>amate</i>",
        days=[("esperienza-ischia-and-procida.html", "9a7e1ef578df4eadb418b7c269853fca", "Ischia e Procida", "due isole",
               "La costa di Ischia, poi Procida e i suoi porticcioli visti dal mare.", "Procida, la Corricella"),
              ("esperienza-capri.html", "d63acceb66444a50bfe1fffad806ca21", "Capri", "08:30–17:30",
               "I Faraglioni dal basso, tre ore sull’isola mentre ti aspettiamo alla boa.", "I Faraglioni dalla prua"),
              ("esperienza-amalfi-and-positano.html", "537e4c340eca4825b9718d64f55ac874", "Amalfi e Positano", "08:30–17:30",
               "I bagni lungo la costa e davanti ad Amalfi e Positano, il fiordo di Furore al ritorno.", "Positano dal mare"),
              ("esperienza-the-sunset.html", "e8e0658eea3441dbb8245157f6858364", "Il tramonto", "18:30–21:30",
               "Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore.", "La sera sulla costa di Ischia")],
        all_days="Tutte le giornate e i prezzi", days_href="esperienze.html", s2_href="esperienza-ischia-round-the-island.html",
        s2="L’isola", s2h="Il giro <i>dell’isola</i>",
        s2lead="Partiamo da Forio, sull’isola. Nessuna traversata all’alba: la prima ora è già nei posti per cui sei venuto.",
        s2p="Punta Imperatore e il suo faro. Sorgeto, dove l’acqua termale sgorga in mare. Sant’Angelo, l’antico borgo di pescatori. I Maronti, la spiaggia più lunga dell’isola. Il Castello Aragonese sul suo isolotto. L’ordine cambia con il vento: prima il mare, poi il programma.",
        s2meta="09:00–16:00 · quattro bagni", s2link="Richiedi questa giornata", s2alt="Sant’Angelo, Ischia",
        s3="Il pranzo", s3h="Il pranzo, <i>scegli tu</i>",
        s3lead="A bordo, alla boa: sempre pesce, con il pescato fresco del giorno. Oppure a terra, al tavolo che scegli tu, o che ti suggeriamo noi.",
        s3meta="A bordo o a terra: i dettagli in ogni uscita", s3alt="Limoni di Ischia",
        s4="La barca", s4h="Fratelli Aprea, <i>Sorrento 36</i>",
        s4p="Fino a 10 ospiti, un solo gruppo alla volta. Sottocoperta una cabina con letto matrimoniale, la cucina e la dinette. Sopra, il tendalino sul pozzetto, il prendisole a prua e la plancetta bagno con la scaletta a poppa.",
        s4link="La barca",
        boat_alt=["Il prendisole a prua e il tendalino", "Il tricolore a poppa e la scia", "La prua verso la costa",
                  "La fiancata con la scritta Fratelli Aprea", "Il camminamento laterale"],
        lbl_k="Da Marina di Forio", lbl_p="Ischia e il Golfo visti dal mare, con chi ci vive.",
        s5="Domande", s5h="Prima di <i>chiedere</i>",
        faq=[("Cibo e bevande sono compresi?",
              "Acqua, bibite, ghiaccio e un aperitivo ci sono sempre a bordo. In ogni giornata intera scegli tu come pranzare: a bordo, a prezzo fisso, oppure in un ristorante lungo il percorso, con il conto a carico degli ospiti."),
             ("Potete venirci a prendere in hotel?",
              "Sì. Ogni uscita e ogni transfer parte da Marina di Forio o dal molo del tuo hotel, e ti riporta nello stesso punto: a Ischia e in tutto il Golfo."),
             ("Cosa succede se il tempo è brutto?",
              "Se il mare non lo permette, te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo."),
             ("Il telo mare è compreso?", "Sì, uno per ogni ospite, in ogni giornata in barca."),
             ("L’equipaggio parla inglese?", "Sì: a bordo si parla italiano e inglese.")],
        all_faq="Tutte le domande", faq_href="domande.html",
        ig_k="Instagram", ig_h="Il diario <i>di bordo</i>", ig_follow="Segui", ig_post="Almar su Instagram",
        ig_bio="Transfer &amp; sea experiences · Marina di Forio, Ischia<br>Can’t wait to <i>sea</i> you",
        hl=[("Ischia", "esperienza-ischia-round-the-island.html"), ("Procida", "esperienza-ischia-and-procida.html"),
            ("Capri", "esperienza-capri.html"), ("Costiera", "esperienza-amalfi-and-positano.html"),
            ("Tramonto", "esperienza-the-sunset.html"), ("La barca", "flotta.html"), ("Domande", "domande.html")],
        wa="WhatsApp [numero]",
        legal="[Ragione sociale] · Sede legale [indirizzo] · P. IVA [numero] · REA [numero]",
        ig_label="Instagram @almar.ischia",
    ),
    "en": dict(
        lang="en", file="index.html", other="it.html", other_lang="it", other_label="IT",
        title="The Gulf of Naples, from the sea · Almar Ischia",
        desc="Private boat days from Marina di Forio, Ischia: round the island, Capri, Procida, the Amalfi Coast, the sunset.",
        skip="Skip to content", menu="Menu", home="Almar Ischia, home",
        nav=[("Days at sea", "experiences.html"), ("The boat", "fleet.html"), ("Questions", "faq.html"),
             ("Concierge & partners", "partners.html"), ("About", "about.html")],
        req="Request", req_day="Request a day", req_href="experiences.html#richiesta",
        kicker="From Marina di Forio · Ischia",
        rot=["The Gulf of Naples,", "Ischia,", "Capri,", "the Amalfi Coast,"], script="from the sea",
        video_label="The gulf from the boat and from above: Ischia, Capri, Positano and the Amalfi Coast",
        intro="One party at a time, up to ten guests, on our Fratelli Aprea.",
        facts=[("Boarding", "From Marina di Forio or your hotel’s jetty, anywhere in the Gulf."),
               ("On board", "Skipper and crew from Ischia. We speak Italian and English."),
               ("Your request", "Choose the day and the date: we reply to confirm.")],
        s1="Days at sea", s1h="The <i>favourites</i>",
        days=[("experience-ischia-and-procida.html", "9a7e1ef578df4eadb418b7c269853fca", "Ischia and Procida", "two islands",
               "The coast of Ischia, then Procida and its little harbours seen from the sea.", "Procida, the Corricella"),
              ("experience-capri.html", "d63acceb66444a50bfe1fffad806ca21", "Capri", "08:30–17:30",
               "The Faraglioni from below, three hours on the island while we wait for you offshore.", "The Faraglioni from the bow"),
              ("experience-amalfi-and-positano.html", "537e4c340eca4825b9718d64f55ac874", "Amalfi and Positano", "08:30–17:30",
               "Swims along the coast and off Amalfi and Positano, and the Furore fjord on the way back.", "Positano from the sea"),
              ("experience-the-sunset.html", "e8e0658eea3441dbb8245157f6858364", "The sunset", "18:30–21:30",
               "A cove to ourselves while the sun sets behind Punta Imperatore.", "Evening on the Ischia coast")],
        all_days="All the days and prices", days_href="experiences.html", s2_href="experience-ischia-round-the-island.html",
        s2="The island", s2h="Round <i>the island</i>",
        s2lead="We leave from Forio, on the island itself. No crossing before breakfast: the first hour of the day is already spent at the places you came for.",
        s2p="Punta Imperatore and its lighthouse. Sorgeto, where hot springs run into the sea. Sant’Angelo, the old fishing village. The Maronti, the island’s longest beach. The Castello Aragonese on its islet. The order changes with the wind: sea first, plan second.",
        s2meta="09:00–16:00 · four swims", s2link="Request this day", s2alt="Sant’Angelo, Ischia",
        s3="Lunch", s3h="Lunch, <i>your way</i>",
        s3lead="On board, moored offshore: always fish, with the fresh catch of the day. Or ashore, at the table you choose, or one we suggest.",
        s3meta="On board or ashore: the details are on each outing", s3alt="Lemons from Ischia",
        s4="The boat", s4h="Fratelli Aprea, <i>Sorrento 36</i>",
        s4p="Up to 10 guests, one party at a time. Below deck, a cabin with a double berth, the galley and the dinette. Above, the canopy over the cockpit, the sun pad on the bow and the bathing platform with its ladder at the stern.",
        s4link="The boat",
        boat_alt=["The sun pad on the bow and the canopy", "The tricolour at the stern and the wake", "The bow towards the coast",
                  "The hull with the Fratelli Aprea lettering", "The side deck"],
        lbl_k="From Marina di Forio", lbl_p="Ischia and the Gulf from the sea, with people who live here.",
        s5="Questions", s5h="Before <i>you ask</i>",
        faq=[("Are food and drinks included?",
              "Water, soft drinks, ice and an aperitivo are always on board. On every full day you choose how to have lunch: on board, at a fixed price, or at a restaurant on the route, where the bill is paid by guests."),
             ("Can you pick us up at our hotel?",
              "Yes. Every trip and every transfer starts from Marina di Forio or from your hotel’s jetty, and brings you back to the same place: on Ischia and across the Gulf."),
             ("What happens if the weather is bad?",
              "If the sea doesn’t allow it, we tell you within 24 hours of departure, before the balance: we move the day to another date, subject to availability, or refund you."),
             ("Are beach towels included?", "Yes, one for every guest, on every boat day."),
             ("Does the crew speak English?", "Yes: we speak Italian and English on board.")],
        all_faq="All questions", faq_href="faq.html",
        ig_k="Instagram", ig_h="The <i>logbook</i>", ig_follow="Follow", ig_post="Almar on Instagram",
        ig_bio="Transfer &amp; sea experiences · Marina di Forio, Ischia<br>Can’t wait to <i>sea</i> you",
        hl=[("Ischia", "experience-ischia-round-the-island.html"), ("Procida", "experience-ischia-and-procida.html"),
            ("Capri", "experience-capri.html"), ("Amalfi", "experience-amalfi-and-positano.html"),
            ("Sunset", "experience-the-sunset.html"), ("The boat", "fleet.html"), ("FAQ", "faq.html")],
        wa="WhatsApp [number]",
        legal="[Company name] · Registered office [address] · VAT no. [number] · REA [number]",
        ig_label="Instagram @almar.ischia",
    ),
}

OLD = "../acqua/"  # le pagine non ancora rifatte
BOAT = ["5c93f7542c5c4aa78c8d85bb2f39f8ba", "d0e570f02259452b97574cc94e7cc699", "619adfc6cd55423baeca7241f4f59b0a",
        "dcc8c13757f0451181bdab0a6b66ce40", ("829aeea2bcc84096a19769e3077a2976", "jpeg")]
LBL = ["557582cecb4a44388309e799884bf1c7", "e8e0658eea3441dbb8245157f6858364", "6503c4bc7e79487f8f351cbbf72bc566",
       "daddb528b5a94c509d0503526f1b348d", "f19874adaf8d41bbb50abd360c13e9f4", "636aa4dc6f274e4581b12911e3dd338f",
       "ce714eed02f944c786151b26fa0f57c5", "d63acceb66444a50bfe1fffad806ca21", "537e4c340eca4825b9718d64f55ac874",
       "9a7e1ef578df4eadb418b7c269853fca", "b168e3354b034906acdd7d9b87656453", "ad578374e2b842e292e7218db9fa09c0"]
IG = ["f19874adaf8d41bbb50abd360c13e9f4", "5c93f7542c5c4aa78c8d85bb2f39f8ba", "b168e3354b034906acdd7d9b87656453",
      "d0e570f02259452b97574cc94e7cc699", "557582cecb4a44388309e799884bf1c7", "619adfc6cd55423baeca7241f4f59b0a"]
IG_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>'

# Il titolo cambia quando cambia l'inquadratura del video (tempi in secondi):
# 0–2,5 Ischia · 2,5–4,5 barca · 4,5–7 Capri · 7–9 barca · 9–11,5 Positano · poi barca.
ROT_JS = """(()=>{const r=document.querySelector(".rot"),v=document.querySelector(".hero-v");if(!r||!v)return;if(matchMedia("(prefers-reduced-motion: reduce)").matches){v.removeAttribute("autoplay");v.pause();return}const w=[...r.children],T=[[2.5,1],[4.5,0],[7,2],[9,0],[11.5,3],[99,0]];let k=-1;const f=()=>{const t=v.currentTime;let n=0;for(const[e,i]of T)if(t<e){n=i;break}if(n!==k){w.forEach((x,j)=>x.classList.toggle("on",j===n));k=n}requestAnimationFrame(f)};requestAnimationFrame(f)})();"""
# Le foto si scoprono una volta sola quando entrano nello schermo.
REVEAL_JS = """(()=>{const q=document.querySelectorAll("[data-rv]");if(!q.length||!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches)return;const o=new IntersectionObserver(e=>{for(const x of e)if(x.isIntersecting){x.target.classList.add("in");o.unobserve(x.target)}},{threshold:.15,rootMargin:"0px 0px -8% 0px"});q.forEach(s=>{s.classList.add("rv");o.observe(s)});addEventListener("scroll",function f(){for(const s of q)if(!s.classList.contains("in")&&s.getBoundingClientRect().top<innerHeight){s.classList.add("in");o.unobserve(s)}},{passive:true})})();"""
NAV_JS = """(()=>{const d=document.querySelector("details.menu");if(!d)return;document.addEventListener("keydown",e=>{if(e.key==="Escape"&&d.open){d.open=false;d.querySelector("summary").focus()}});document.addEventListener("click",e=>{if(d.open&&!d.contains(e.target))d.open=false});const b=document.querySelector(".top"),h=document.querySelector(".hero");if(b&&h&&"IntersectionObserver" in window)new IntersectionObserver(([e])=>b.classList.toggle("solid",!e.isIntersecting),{rootMargin:"-80px 0px 0px 0px"}).observe(h)})();"""


def page(t):
    L = lambda f: OLD + f
    nav = "".join('<a href="%s">%s</a>' % (L(f), n) for n, f in t["nav"])
    rot = "".join('<span%s>%s</span>' % (' class="on"' if i == 0 else "", w) for i, w in enumerate(t["rot"]))
    facts = "".join('<div><p class="k">%s</p><p>%s</p></div>' % f for f in t["facts"])
    days = ""
    for i, (f, mid, name, time, line, alt) in enumerate(t["days"], 1):
        days += ('<li><a href="%s"><figure data-rv>%s</figure><p class="k">%02d · %s</p><h3>%s</h3><p>%s</p></a></li>'
                 % (L(f), img(mid, 900, 1125, alt=alt, sizes="(max-width:700px) 92vw, (max-width:1100px) 45vw, 23vw"), i, time, name, line))
    boat = ""
    for i, b in enumerate(BOAT):
        mid, ext = (b, "jpg") if isinstance(b, str) else b
        w, h = ((1400, 1050) if i == 0 else (900, 900))
        boat += '<figure class="b%d" data-rv>%s</figure>' % (i + 1, img(mid, w, h, ext=ext, alt=t["boat_alt"][i],
                                                                     sizes="(max-width:700px) 92vw, %s" % ("60vw" if i == 0 else "28vw")))
    lbl = "".join('<img src="%s" alt="" decoding="async">' % ((MEDIA % (m, "jpg")) + "/v1/fill/w_480,h_600,q_78/p.webp") for m in LBL * 2)
    faq = "".join('<details><summary>%s</summary><p>%s</p></details>' % q for q in t["faq"])
    hl = "".join('<li><a href="%s">%s<span>%s</span></a></li>' % (L(f), SOLE if n in ("Tramonto", "Sunset") else '<b>%s</b>' % n[0], n) for n, f in t["hl"])
    ig = "".join('<a href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener" aria-label="%s"><img src="%s" alt="" loading="lazy" decoding="async"></a>'
                 % (t["ig_post"], (MEDIA % (m, "jpg")) + "/v1/fill/w_480,h_480,q_80/p.webp") for m in IG)
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="alternate" hreflang="{t['other_lang']}" href="{t['other']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;1,6..96,400&family=Marcellus&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/orizzonte.css?v={CSS_V}">
<link rel="preload" as="image" href="{POSTER}" fetchpriority="high">
</head>
<body class="oz-home">
<a class="skip" href="#main">{t['skip']}</a>
<header class="top">
<details class="menu"><summary><span class="burger" aria-hidden="true"></span><span>{t['menu']}</span></summary><nav aria-label="Menu">{nav}</nav></details>
{logo(href=t['file'], label=t['home'])}
<nav class="top-r" aria-label="Principale">{"".join('<a class="hide-m" href="%s">%s</a>' % (L(f), n) for n, f in t['nav'][:3])}<a href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_label']}</a><a class="top-req" href="{L(t['req_href'])}">{t['req']}</a></nav>
</header>
<main id="main">
<section class="hero">
<div class="hero-media"><video class="hero-v" autoplay muted loop playsinline preload="auto" poster="{POSTER}" aria-label="{t['video_label']}"><source media="(max-width:899px) and (orientation:portrait)" src="{VIDEO_TEL}" type="video/mp4"><source src="{VIDEO_PC}" type="video/mp4"></video></div>
<div class="hero-txt">
<p class="k">{t['kicker']}</p>
<h1 aria-label="{t['rot'][0]} {t['script']}"><span class="rot" aria-hidden="true">{rot}</span> <i aria-hidden="true">{t['script']}</i></h1>
<a class="btn btn-light" href="{L(t['req_href'])}">{t['req_day']}</a>
</div>
</section>
<section class="intro wrap">
<p class="intro-t">{t['intro']}</p>
<div class="facts">{facts}</div>
</section>
<section class="days wrap">
<header class="sh"><p class="num">01</p><p class="k">{t['s1']}</p><h2>{t['s1h']}</h2></header>
<ul class="days-l">{days}</ul>
<p class="more"><a class="lnk" href="{L(t['days_href'])}">{t['all_days']}</a></p>
</section>
<section class="feat wrap">
<figure class="feat-img" data-rv>{img("f19874adaf8d41bbb50abd360c13e9f4", 1600, 1200, alt=t['s2alt'], sizes="(max-width:900px) 100vw, 58vw")}</figure>
<div class="feat-txt">
<p class="num">02</p><p class="k">{t['s2']}</p><h2>{t['s2h']}</h2>
<p class="lead">{t['s2lead']}</p>
<p>{t['s2p']}</p>
<p class="meta">{t['s2meta']}</p>
<a class="lnk" href="{L(t['s2_href'])}">{t['s2link']}</a>
</div>
</section>
<section class="feat feat-rev wrap">
<figure class="feat-img" data-rv>{img("b168e3354b034906acdd7d9b87656453", 1200, 1500, alt=t['s3alt'], sizes="(max-width:900px) 100vw, 42vw")}</figure>
<div class="feat-txt">
<p class="num">03</p><p class="k">{t['s3']}</p><h2>{t['s3h']}</h2>
<p class="lead">{t['s3lead']}</p>
<p class="meta">{t['s3meta']}</p>
</div>
</section>
<section class="boat wrap">
<header class="sh sh-split"><div><p class="num">04</p><p class="k">{t['s4']}</p><h2>{t['s4h']}</h2></div><div><p>{t['s4p']}</p><a class="lnk" href="{L(t['nav'][1][1])}">{t['s4link']}</a></div></header>
<div class="boat-g">{boat}</div>
</section>
</main>
<section class="lbl" aria-label="Local, by local">
<div class="lbl-ph" aria-hidden="true"><div class="lbl-row">{lbl}</div></div>
<div class="lbl-in"><p class="k">{t['lbl_k']}</p><p class="lbl-t">Local, <i>by local</i></p><p class="lbl-p">{t['lbl_p']}</p><a class="btn btn-light" href="{L(t['req_href'])}">{t['req_day']}</a></div>
</section>
<section class="faq wrap">
<header class="sh"><p class="num">05</p><p class="k">{t['s5']}</p><h2>{t['s5h']}</h2></header>
<div class="faq-l">{faq}</div>
<p class="more"><a class="lnk" href="{L(t['faq_href'])}">{t['all_faq']}</a></p>
</section>
<section class="igp wrap" aria-label="Instagram">
<header class="sh"><p class="num">06</p><p class="k">{t['ig_k']}</p><h2>{t['ig_h']}</h2></header>
<div class="igp-card">
<div class="igp-head"><span class="igp-av">{SOLE}</span><div><p class="igp-handle">almar.ischia</p><p class="igp-bio">{t['ig_bio']}</p></div><a class="btn btn-dark" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener">{t['ig_follow']}</a></div>
<ul class="igp-hl">{hl}</ul>
<div class="igp-grid">{ig}</div>
</div>
</section>
<footer class="foot">
{logo(tag="div", cls="logo logo-big")}
<p class="foot-sea">Can’t wait to <i>sea</i> you</p>
<p class="foot-acts"><a class="btn btn-light" href="{L(t['req_href'])}">{t['req_day']}</a><span class="wa">{t['wa']}</span></p>
<a class="foot-ig" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener" aria-label="{t['ig_label']}">{IG_ICON}<span>@almar.ischia</span></a>
<div class="foot-legal"><p>Marina di Forio, Ischia</p><p>{t['legal']}</p><p><a href="#">Privacy policy</a> · <a href="#">Cookie policy</a> · © Almar Ischia</p></div>
</footer>
<script>{NAV_JS}</script>
<script>{ROT_JS}</script>
<script>{REVEAL_JS}</script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for t in T.values():
        h = page(t)
        open(os.path.join(OUT, t["file"]), "w").write(h)
        print(t["file"], len(h))


if __name__ == "__main__":
    main()
