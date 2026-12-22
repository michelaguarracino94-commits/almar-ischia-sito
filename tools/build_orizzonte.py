#!/usr/bin/env python3
"""Anteprima «Orizzonte» (direzione grafica scelta da Michela il 17/12/2026).

Genera in site/anteprima/orizzonte/ la home e la carta delle giornate (con il modulo
di richiesta), in italiano e in inglese.
Gli stili sono in site/css/orizzonte.css; colori e caratteri stanno in variabili
(:root), così la stessa pagina si può mostrare anche con le direzioni Terracotta
e Pompei (site/css/orizzonte-terracotta.css, orizzonte-pompei.css, se servono).

Le altre pagine (singole uscite, barca, domande, partner) per ora restano quelle
dell'anteprima acqua: i collegamenti puntano lì. Le pagine già rifatte sono in LOCAL.
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site", "anteprima", "orizzonte")
CSS_V = "27"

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
        lang="it", file="it.html", car_prev="Giornate precedenti", car_next="Giornate successive", other="index.html", other_lang="en", other_label="EN",
        title="Il Golfo di Napoli, dal mare · Almar Ischia",
        desc="Giornate private in barca da Marina di Forio, Ischia: il giro dell’isola, Capri, Procida, la Costiera Amalfitana, il tramonto.",
        skip="Vai al contenuto", menu="Menu", home="Almar Ischia, home",
        nav=[("Le giornate", "esperienze.html"), ("La barca", "flotta.html"), ("Domande", "domande.html"),
             ("Concierge e partner", "partner.html"), ("Chi siamo", "chi-siamo.html")],
        req="Richiedi", req_day="Richiedi una giornata", req_href="esperienze.html#richiesta",
        kicker="Da Marina di Forio · Ischia",
        rot=["Il Golfo di Napoli,", "Ischia,", "Capri,", "la Costiera,"], script="dal mare",
        video_label="Il golfo dalla barca e dall’alto: Ischia, Capri, Positano e la Costiera",
        intro="Fino a dieci ospiti, sul nostro Fratelli Aprea.",
        sig="Il mare è tuo. Al resto pensiamo noi.",
        facts=[("Imbarco", "Da Marina di Forio o dal pontile del tuo hotel, in tutto il Golfo."),
               ("A bordo", "Skipper ed equipaggio di Ischia. Si parla italiano e inglese."),
               ("La richiesta", "Scegli la giornata e la data: ti rispondiamo noi per confermare.")],
        s1="Le giornate", s1h="Le più <i>amate</i>",
        days=[("esperienza-ischia-and-procida.html", "ce55e5c5c1c742e1adaab72b5b1cc446", "Ischia e Procida", "partenza circa alle 09:30 · circa 7 ore",
               "La costa di Ischia, poi Procida e i suoi porticcioli visti dal mare.", "Procida, la Corricella"),
              ("esperienza-capri.html", "eed51a3733b64412ab627d556926d21b", "Capri", "partenza circa alle 09:30 · circa 7 ore",
               "I Faraglioni dal basso, il tempo sull’isola mentre ti aspettiamo alla boa.", "I Faraglioni dalla prua"),
              ("esperienza-amalfi-and-positano.html", "6477a99c6d7a46529bc967e5981efe81", "Amalfi e Positano", "partenza circa alle 09:30 · circa 7 ore",
               "I bagni lungo la costa e davanti ad Amalfi e Positano, il fiordo di Furore al ritorno.", "Positano dal mare"),
              ("esperienza-the-sunset.html", "e8e0658eea3441dbb8245157f6858364", "Il tramonto", "18:00–21:30",
               "Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore.", "La sera sulla costa di Ischia")],
        all_days="Tutte le giornate e i prezzi", days_href="esperienze.html", s2_href="esperienza-ischia-round-the-island.html",
        s2="L’isola", s2h="Il giro <i>dell’isola</i>",
        s2lead="Partiamo da Forio, sull’isola. Nessuna traversata all’alba: la prima ora è già nei posti per cui sei venuto.",
        s2p="Punta Imperatore e il suo faro. Sorgeto, dove l’acqua termale sgorga in mare. Sant’Angelo, l’antico borgo di pescatori. I Maronti, la spiaggia più lunga dell’isola. Il Castello Aragonese sul suo isolotto. L’ordine cambia con il vento: prima il mare, poi il programma.",
        s2meta="partenza circa alle 09:30 · circa 7 ore", s2link="Richiedi questa giornata", s2alt="Sant’Angelo, Ischia",
        s3="Il pranzo", s3h="Il pranzo, <i>scegli tu</i>",
        s3lead="A bordo, alla boa, con il pescato del giorno, o con un menù diverso se preferisci. Oppure a terra: dicci cosa ti va e ti riserviamo il tavolo giusto, nel posto giusto.",
        s3best="<strong>A bordo, solo il meglio.</strong> Il Prosecco per brindare, i vini e gli stuzzichini del territorio, scelti uno per uno da produttori che conosciamo, tra Ischia e la Campania. E se c’è un vino che ami, o qualcosa che vorresti trovare a bordo al tuo arrivo, diccelo prima: faremo il possibile perché ti aspetti già in fresco.",
        s3meta="A bordo o a terra: i dettagli in ogni uscita", s3alt="Il pranzo a bordo",
        s4="La barca", s4h="Fratelli Aprea, <i>Sorrento 36</i>",
        s4p="Fino a dieci ospiti a bordo, con il nostro skipper. Sottocoperta una cabina con letto matrimoniale, la cucina e la dinette. Sopra, il tendalino sul pozzetto, il prendisole a prua e la plancetta bagno con la scaletta a poppa.",
        s4link="La barca",
        boat_alt=["Il prendisole a prua e il tendalino", "Il tricolore a poppa e la scia", "La prua verso la costa",
                  "La fiancata con la scritta Fratelli Aprea", "Il camminamento laterale"],
        occ_h="Un compleanno, una proposta, <i>una sorpresa.</i>",
        occ_p=["Raccontaci l’occasione e la prepariamo con te, nei dettagli: la torta, i fiori, un brindisi al tramonto, il fotografo a bordo, il tavolo al ristorante. Fiori e fotografo sono extra: te li indichiamo nella proposta, prima di confermare.",
               "E se c’è un’allergia, un’intolleranza o un bambino piccolo, diccelo prima: a bordo abbiamo i giubbotti di salvataggio anche per i più piccoli, e la giornata la organizziamo intorno a voi."],
        occ_btn="Raccontaci la tua occasione", occ_href="esperienza-your-own-day.html", occ_k="Ci pensiamo noi",
        lbl_k="Da Marina di Forio", lbl_p="Ischia e il Golfo visti dal mare, con chi ci vive.",
        s5="Domande", s5h="Prima di <i>chiedere</i>",
        faq=[("Cibo e bevande sono compresi?",
              "Acqua, bibite e ghiaccio ci sono sempre a bordo, con Prosecco, vini e stuzzichini del territorio. In ogni giornata intera scegli tu come pranzare: a bordo, a prezzo fisso, oppure in un ristorante lungo il percorso, con il conto a carico degli ospiti."),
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
        lang="en", file="index.html", car_prev="Previous days", car_next="Next days", other="it.html", other_lang="it", other_label="IT",
        title="The Gulf of Naples, from the sea · Almar Ischia",
        desc="Private boat days from Marina di Forio, Ischia: round the island, Capri, Procida, the Amalfi Coast, the sunset.",
        skip="Skip to content", menu="Menu", home="Almar Ischia, home",
        nav=[("Days at sea", "experiences.html"), ("The boat", "fleet.html"), ("Questions", "faq.html"),
             ("Concierge & partners", "partners.html"), ("About", "about.html")],
        req="Request", req_day="Request a day", req_href="experiences.html#richiesta",
        kicker="From Marina di Forio · Ischia",
        rot=["The Gulf of Naples,", "Ischia,", "Capri,", "the Amalfi Coast,"], script="from the sea",
        video_label="The Gulf from the boat and from above: Ischia, Capri, Positano and the Amalfi Coast",
        intro="Up to ten guests, on our Fratelli Aprea.",
        sig="The sea is yours. We take care of the rest.",
        facts=[("Boarding", "From Marina di Forio or your hotel’s jetty, anywhere in the Gulf."),
               ("On board", "Skipper and crew from Ischia. We speak Italian and English."),
               ("Your request", "Choose the day and the date: we reply to confirm.")],
        s1="Days at sea", s1h="The <i>favourites</i>",
        days=[("experience-ischia-and-procida.html", "ce55e5c5c1c742e1adaab72b5b1cc446", "Ischia and Procida", "out around 09:30 · about 7 hours",
               "The coast of Ischia, then Procida and its little harbours seen from the sea.", "Procida, the Corricella"),
              ("experience-capri.html", "eed51a3733b64412ab627d556926d21b", "Capri", "out around 09:30 · about 7 hours",
               "The Faraglioni from below, time on the island while we wait for you offshore.", "The Faraglioni from the bow"),
              ("experience-amalfi-and-positano.html", "6477a99c6d7a46529bc967e5981efe81", "Amalfi and Positano", "out around 09:30 · about 7 hours",
               "Swims along the coast and off Amalfi and Positano, and the Furore fjord on the way back.", "Positano from the sea"),
              ("experience-the-sunset.html", "e8e0658eea3441dbb8245157f6858364", "The sunset", "18:00–21:30",
               "A cove to ourselves while the sun sets behind Punta Imperatore.", "Evening on the Ischia coast")],
        all_days="All the days and prices", days_href="experiences.html", s2_href="experience-ischia-round-the-island.html",
        s2="The island", s2h="Round <i>the island</i>",
        s2lead="We leave from Forio, on the island itself. No crossing before breakfast: the first hour of the day is already spent at the places you came for.",
        s2p="Punta Imperatore and its lighthouse. Sorgeto, where hot springs run into the sea. Sant’Angelo, the old fishing village. The Maronti, the island’s longest beach. The Castello Aragonese on its islet. The order changes with the wind: sea first, plan second.",
        s2meta="out around 09:30 · about 7 hours", s2link="Request this day", s2alt="Sant’Angelo, Ischia",
        s3="Lunch", s3h="Lunch, <i>your way</i>",
        s3lead="On board, moored offshore, with the catch of the day, or a different menu if you prefer. Or ashore: tell us what you’re in the mood for and we’ll reserve the right table, in the right place.",
        s3best="<strong>On board, only the best.</strong> Prosecco to raise a glass, local wines and nibbles, each one chosen from producers we know, on Ischia and across Campania. And if there’s a wine you love, or something you’d like waiting for you when you step aboard, let us know beforehand: we’ll do our best to have it chilled and ready.",
        s3meta="On board or ashore: the details are on each outing", s3alt="Lunch on board",
        s4="The boat", s4h="Fratelli Aprea, <i>Sorrento 36</i>",
        s4p="Up to ten guests on board, with our skipper. Below deck, a cabin with a double berth, the galley and the dinette. Above, the canopy over the cockpit, the sun pad on the bow and the bathing platform with its ladder at the stern.",
        s4link="The boat",
        boat_alt=["The sun pad on the bow and the canopy", "The tricolour at the stern and the wake", "The bow towards the coast",
                  "The hull with the Fratelli Aprea lettering", "The side deck"],
        occ_h="A birthday, a proposal, <i>a surprise.</i>",
        occ_p=["Tell us about the occasion and we’ll plan it with you, down to the details: the cake, the flowers, a glass at sunset, a photographer on board, the table ashore. Flowers and photographer are extras: we’ll include them in your proposal, before you confirm.",
               "And if someone has an allergy, a dietary need or you’re travelling with a little one, let us know beforehand: we have life jackets for the youngest on board too, and we’ll shape the day around you."],
        occ_btn="Tell us about your occasion", occ_href="experience-your-own-day.html", occ_k="We take care of it",
        lbl_k="From Marina di Forio", lbl_p="Ischia and the Gulf from the sea, with people who live here.",
        s5="Questions", s5h="Before <i>you ask</i>",
        faq=[("Are food and drinks included?",
              "Water, soft drinks and ice are always on board, with Prosecco, local wines and nibbles. On every full day you choose how to have lunch: on board, at a fixed price, or at a restaurant on the route, where the bill is paid by guests."),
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
import orizzonte_uscite as US  # noqa: E402
import orizzonte_pagine as PG  # noqa: E402
LOCAL = {"it.html", "index.html", "esperienze.html", "experiences.html"}  # già in Orizzonte
LOCAL |= {"flotta.html", "fleet.html", "domande.html", "faq.html", "chi-siamo.html", "about.html", "partner.html", "partners.html"}
LOCAL |= {"esperienza-%s.html" % x for x in US.ORDER} | {"experience-%s.html" % x for x in US.ORDER}


def link(f):
    return f if f.split("#")[0] in LOCAL else OLD + f

BOAT = ["5c93f7542c5c4aa78c8d85bb2f39f8ba", "d0e570f02259452b97574cc94e7cc699", "619adfc6cd55423baeca7241f4f59b0a",
        "dcc8c13757f0451181bdab0a6b66ce40", ("829aeea2bcc84096a19769e3077a2976", "jpeg")]
LBL = ["d0f8b6abff0946f68d93afd683730c27", "ce55e5c5c1c742e1adaab72b5b1cc446", "c8caefd9f75e4e4e9b3a96e52d3c2526", "f3706b549d404e2d87bfceb7e2731196", "624cfe377abd4a899c2157c76b32fcd9", "557582cecb4a44388309e799884bf1c7", "e8e0658eea3441dbb8245157f6858364", "6503c4bc7e79487f8f351cbbf72bc566",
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
DLG_JS = """(()=>{const d=document.getElementById("rq-dlg");if(!d||!d.showModal)return;const o=e=>{e.preventDefault();d.showModal();document.body.classList.add("dlg-on")};document.querySelectorAll('a[href$="#richiesta"],.us-open').forEach(a=>a.addEventListener("click",o));if(location.hash==="#richiesta"){d.showModal();document.body.classList.add("dlg-on")}d.querySelector(".rq-x").addEventListener("click",()=>d.close());d.addEventListener("click",e=>{if(e.target===d)d.close()});d.addEventListener("close",()=>document.body.classList.remove("dlg-on"))})();"""
CAR_JS = """(()=>{const l=document.querySelector(".days-car");if(!l)return;const st=()=>{const c=l.querySelector("li");return c?c.getBoundingClientRect().width+26:300};document.querySelectorAll(".car-b").forEach(b=>b.addEventListener("click",()=>l.scrollBy({left:st()*+b.dataset.d,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})));const u=()=>{const[a,z]=document.querySelectorAll(".car-b");a.disabled=l.scrollLeft<4;z.disabled=l.scrollLeft+l.clientWidth>l.scrollWidth-4};l.addEventListener("scroll",u,{passive:true});u()})();"""
SHOW_JS = """(()=>{const sh=document.querySelector(".us-show");if(!sh)return;const im=[...sh.querySelectorAll("img")];const rm=matchMedia("(prefers-reduced-motion: reduce)").matches;let k=0,t=0;const go=n=>{n=(n+im.length)%im.length;if(n===k)return;im[k].classList.remove("on");im[n].loading="eager";im[n].classList.add("on");k=n};if(!rm&&im.length>1)setInterval(()=>{if(Date.now()-t>6000)go(k+1)},4500);const ol=document.querySelector(".us-route ol");if(!ol)return;const li=[...ol.children];ol.classList.add("js");const f=()=>{const y=innerHeight*.55;let a=-1;li.forEach((l,i)=>{const r=l.getBoundingClientRect();if(r.top<y)a=i});li.forEach((l,i)=>{l.classList.toggle("done",i<=a);l.classList.toggle("on",i===a)});const r0=ol.getBoundingClientRect();ol.style.setProperty("--p",Math.max(0,Math.min(1,(y-r0.top)/r0.height)));if(a>=0&&a!==ol._a){ol._a=a;t=Date.now();go(a+1)}};addEventListener("scroll",f,{passive:true});f()})();"""
GAL_JS = """(()=>{const rm=matchMedia("(prefers-reduced-motion: reduce)").matches;document.querySelectorAll(".gal").forEach(g=>{const im=[...g.querySelectorAll(".gal-main img")],b=[...g.querySelectorAll(".gal-t button")],cap=g.querySelector(".gal-cap");let k=0,t=0;const go=n=>{n=(n+im.length)%im.length;im[k].classList.remove("on");b[k].classList.remove("on");b[k].setAttribute("aria-pressed","false");k=n;im[k].classList.add("on");b[k].classList.add("on");b[k].setAttribute("aria-pressed","true");cap.textContent=b[k].dataset.c};b.forEach((x,i)=>{x.addEventListener("click",()=>{t=Date.now();go(i)});x.addEventListener("mouseenter",()=>{t=Date.now();go(i)})});if(!rm)setInterval(()=>{if(Date.now()-t>7000)go(k+1)},5000)})})();"""
NAV_JS = """(()=>{const d=document.querySelector("details.menu");if(!d)return;document.addEventListener("keydown",e=>{if(e.key==="Escape"&&d.open){d.open=false;d.querySelector("summary").focus()}});document.addEventListener("click",e=>{if(d.open&&!d.contains(e.target))d.open=false});const b=document.querySelector(".top"),h=document.querySelector(".hero");if(b&&h&&"IntersectionObserver" in window)new IntersectionObserver(([e])=>b.classList.toggle("solid",!e.isIntersecting),{rootMargin:"-80px 0px 0px 0px"}).observe(h)})();"""


def page(t):
    L = link
    nav = "".join('<a href="%s">%s</a>' % (L(f), n) for n, f in t["nav"])
    rot = "".join('<span%s>%s</span>' % (' class="on"' if i == 0 else "", w) for i, w in enumerate(t["rot"]))
    facts = "".join('<div><p class="k">%s</p><p>%s</p></div>' % f for f in t["facts"])
    # 18/12/2026: in home tutta la carta, in fila, con le frecce (Michela)
    known = {f: (mid, line, alt) for (f, mid, name, time, line, alt) in t["days"]}
    pre = "esperienza-" if t["lang"] == "it" else "experience-"
    days = ""
    for slug in US.ORDER:
        d = US.U[slug]; x = d[t["lang"]]; f = pre + slug + ".html"
        mid, ext = d["img"]
        line = x["tag"]
        alt = x["name"]
        if f in known:
            mid, line, alt = known[f]; ext = "jpg"
        meta = ("%02d · " % d["num"] if d["num"] else "") + US.LB[t["lang"]][d["kind"]]  # niente prezzi in home
        days += ('<li><a href="%s"><figure>%s</figure><p class="k">%s</p><h3>%s</h3><p>%s</p></a></li>'
                 % (L(f), img(mid, 900, 1125, ext=ext, alt=alt, sizes="(max-width:700px) 72vw, (max-width:1100px) 40vw, 22vw"), meta, x["name"], line))
    boat = ""
    for i, b in enumerate(BOAT):
        mid, ext = (b, "jpg") if isinstance(b, str) else b
        w, h = ((1400, 1050) if i == 0 else (900, 900))
        boat += '<figure class="b%d" data-rv>%s</figure>' % (i + 1, img(mid, w, h, ext=ext, alt=t["boat_alt"][i],
                                                                     sizes="(max-width:700px) 92vw, %s" % ("60vw" if i == 0 else "28vw")))
    lbl = "".join('<img src="%s" alt="" width="360" height="450" loading="lazy" decoding="async">' % ((MEDIA % (m, "jpg")) + "/v1/fill/w_360,h_450,q_70/p.webp") for m in LBL * 2)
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/orizzonte.css?v={CSS_V}">
<link rel="preload" as="image" href="{POSTER}" fetchpriority="high">
</head>
<body class="oz-home">
<a class="skip" href="#main">{t['skip']}</a>
<header class="top">
<details class="menu"><summary aria-label="{t['menu']}"><span class="burger" aria-hidden="true"></span><span>{t['menu']}</span></summary><nav aria-label="Menu">{nav}</nav></details>
{logo(href=t['file'], label=t['home'])}
<nav class="top-r" aria-label="Principale">{"".join('<a class="hide-m" href="%s">%s</a>' % (L(f), n) for n, f in t['nav'][:3])}<a href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_label']}</a><a class="top-req" href="{L(t['req_href'])}"><span class="rq-c" aria-hidden="true">→</span><span class="rq-s">{t['req']}</span><span class="rq-l">{t['req_day']}</span></a></nav>
</header>
<main id="main">
<section class="hero">
{logo(tag="div", cls="logo hero-mark")}
<div class="hero-media"><video class="hero-v" autoplay muted loop playsinline preload="auto" poster="{POSTER}" aria-label="{t['video_label']}"><source media="(max-width:899px) and (orientation:portrait)" src="{VIDEO_TEL}" type="video/mp4"><source src="{VIDEO_PC}" type="video/mp4"></video></div>
<div class="hero-txt">
<p class="k">{t['kicker']}</p>
<h1 aria-label="{t['rot'][0]} {t['script']}"><span class="rot" aria-hidden="true">{rot}</span> <i aria-hidden="true">{t['script']}</i></h1>
<p class="hero-sig">{t['sig']}</p>
<a class="btn btn-light" href="{L(t['req_href'])}">{t['req_day']}</a>
</div>
</section>
<section class="days wrap">
<header class="sh sh-row"><div><p class="num">01</p><p class="k">{t['s1']}</p><h2>{t['s1h']}</h2></div><div class="car-nav"><button type="button" class="car-b" data-d="-1" aria-label="{t['car_prev']}">←</button><button type="button" class="car-b" data-d="1" aria-label="{t['car_next']}">→</button></div></header>
<ul class="days-l days-car">{days}</ul>
<p class="more"><a class="lnk" href="{L(t['days_href'])}">{t['all_days']}</a></p>
</section>
<section class="feat feat-rev wrap">
<figure class="feat-img" data-rv>{img("f6d26f56606b417b962eb28d93b67ba9", 1080, 1350, alt=t['s3alt'], sizes="(max-width:900px) 100vw, 42vw")}</figure>
<div class="feat-txt">
<p class="num">02</p><p class="k">{t['s3']}</p><h2>{t['s3h']}</h2>
<p class="lead">{t['s3lead']}</p>
<p class="best">{t['s3best']}</p>
<p class="meta">{t['s3meta']}</p>
</div>
</section>
<section class="boat boat-row wrap">
<header class="sh sh-split"><div><p class="num">03</p><p class="k">{t['s4']}</p><h2>{t['s4h']}</h2></div><div><p>{t['s4p']}</p><a class="lnk" href="{L(t['nav'][1][1])}">{t['s4link']}</a></div></header>
<div class="boat-g" tabindex="0" role="region" aria-label="{t['s4link']}">{boat}</div>
</section>
</main>
<section class="lbl" aria-label="Local, by local">
<div class="lbl-ph" aria-hidden="true"><div class="lbl-row">{lbl}</div></div>
<div class="lbl-in"><p class="lbl-t">Local, <i>by local</i></p><p class="lbl-p">{t['lbl_p']}</p></div>
</section>
<section class="occ wrap" aria-labelledby="occ-h">
<div class="occ-h"><p class="num">04</p><p class="k">{t['occ_k']}</p><h2 id="occ-h">{t['occ_h']}</h2></div>
<div class="occ-p">{"".join('<p>%s</p>' % p for p in t['occ_p'])}<a class="btn btn-dark" href="{L(t['occ_href'])}">{t['occ_btn']}</a></div>
</section>
<section class="igp wrap" aria-label="Instagram">
<header class="sh igp-sh"><p class="num">05</p><h2>{t['ig_h']}</h2><a class="igp-at" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener">@almar.ischia</a></header>
<div class="igp-card">
<div class="igp-head"><span class="igp-av">{SOLE}</span><div><p class="igp-handle">almar.ischia</p><p class="igp-bio">{t['ig_bio']}</p></div><a class="btn btn-dark" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener">{t['ig_follow']}</a></div>
<ul class="igp-hl">{hl}</ul>
<div class="igp-grid">{ig}</div>
</div>
<div class="igp-row">{ig}</div>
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
<script>{CAR_JS}</script>
<script>{REVEAL_JS}</script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# La carta delle giornate e il modulo di richiesta (testi approvati, come online
# nell'anteprima acqua al 17/12/2026; lo sbarco si fa su richiesta, il porto è a parte: Michela, 17/12).
# Il modulo è /js/richiesta-anteprima.js, lo stesso di acqua e navy: qui cambia solo l'aspetto.
STRIP = [("eed51a3733b64412ab627d556926d21b", "I Faraglioni, Capri", "The Faraglioni, Capri"),
         ("ce55e5c5c1c742e1adaab72b5b1cc446", "La Corricella, Procida", "The Corricella, Procida"),
         ("9973be9d5ede41e38066efc19fb54cb0", "Positano", "Positano"),
         ("6477a99c6d7a46529bc967e5981efe81", "La Costiera, verso Positano", "The Amalfi Coast, towards Positano"),
         ("c8caefd9f75e4e4e9b3a96e52d3c2526", "Il porticciolo di Sant’Angelo", "The little harbour of Sant’Angelo"),
         ("f3706b549d404e2d87bfceb7e2731196", "Il Castello Aragonese", "The Castello Aragonese")]
SLUGS_FULL = ["ischia-round-the-island", "ischia-and-procida", "capri", "amalfi-and-positano", "sorrento", "ventotene"]
SLUGS_HALF = ["ischia-half-day", "sant-angelo-and-ischia-ponte", "the-sunset", "dinner-in-procida"]

C = {
    "it": dict(
        file="esperienze.html", other="experiences.html", pre="esperienza-",
        title="Le giornate in mare · Almar Ischia",
        desc="Tutte le giornate in barca private da Marina di Forio, con orari, percorsi e prezzi da bassa stagione.",
        k="Le giornate", h1="La carta <i>del mare</i>",
        intro="Le giornate che amiamo di più, sul nostro Fratelli Aprea, solo per te e i tuoi ospiti, fino a dieci. Considerale un punto di partenza: ognuna si adatta a te, ai tuoi orari, ai tuoi gusti, a chi viene con te.",
        jump=[("#full", "Giornate intere"), ("#half", "Mezze giornate e sera"), ("#multi", "Più giorni"), ("#special", "Uscita speciale"), ("#pair", "Il pranzo"), ("#extra", "Transfer e fuori carta"), ("#richiesta", "Richiedi")],
        full="Giornate intere", half="Mezze giornate <i>e sera</i>",
        rows_full=[("Ischia, il giro dell’isola", "Punta Imperatore · Sorgeto · Sant’Angelo · i Maronti · il Castello Aragonese", "partenza circa alle 09:30 · circa 7 ore", "da € 1.500"),
                   ("Ischia e Procida", "la costa di Ischia, poi Procida e i suoi porticcioli visti dal mare", "partenza circa alle 09:30 · circa 7 ore", "da € 1.700"),
                   ("Capri", "mare aperto all’andata e al ritorno, i Faraglioni dal basso, il tempo sull’isola mentre ti aspettiamo alla boa", "partenza circa alle 09:30 · circa 7 ore", "da € 1.950"),
                   ("Amalfi e Positano", "il Golfo alle prime luci, i bagni al largo di Positano e di Amalfi, il fiordo di Furore; lo sbarco, su richiesta", "partenza circa alle 09:30 · circa 7 ore", "da € 2.300"),
                   ("Sorrento", "attraverso il Golfo, il paese sulle falesie visto dal mare, poi il tempo a terra", "partenza circa alle 09:30 · circa 7 ore", "[prezzo]"),
                   ("Ventotene", "in mare aperto fino alle isole Pontine, e un porto romano scavato nella roccia", "partenza circa alle 09:30 · circa 7 ore", "da € 2.300")],
        rows_half=[("Ischia, mezza giornata", "il giro completo dell’isola, con meno soste", "09:30–13:00 o 13:30–17:00", "[prezzo]"),
                   ("Sant’Angelo e Ischia Ponte", "i mesi tranquilli: il giro dell’isola, un’ora a terra in ciascuno", "aprile, maggio, ottobre, novembre", "[prezzo]"),
                   ("Il tramonto", "una caletta tutta per noi mentre il sole scende dietro Punta Imperatore", "18:00–21:30", "da € 400"),
                   ("Cena a Procida", "alla Corricella all’imbrunire; restiamo alla boa mentre ceni", "dalle 18:30", "da € 500")],
        multi="Più giorni",
        special="Uscita speciale", rows_special=[("America’s Cup, Napoli 2027", "la Coppa nel Golfo di Napoli: le regate dal mare, con noi, o da terra con il transfer", "maggio–luglio 2027", "[tariffa]")],
        rows_multi=[("Il tuo soggiorno in mare", "quanti giorni vuoi della tua vacanza, ogni giorno un mare diverso, scelto insieme a te", "più giorni", "[prezzo]")],
        prices="Prezzi per la barca intera, IVA inclusa, in bassa stagione: aprile, maggio, ottobre e novembre. Skipper a bordo, fino a 10 ospiti. Lo sbarco si può sempre chiedere: il costo del porto è a parte.",
        pair_k="Con le giornate intere", pair_h="Il pranzo, <i>scegli tu</i>",
        pair=[("Pranzo a bordo, alla boa", "a prezzo fisso"),
              ("Pranzo a terra: scegli tu il ristorante, o te ne consigliamo uno noi e ti prenotiamo il tavolo", "il conto è vostro")],
        tr_h="Transfer", tr_route="Napoli · Procida · Capri · Sorrento · Positano · Amalfi",
        tr_p="privati, nei due sensi, bagagli a bordo · giorno e notte · preventivo su richiesta",
        tr_link="Chiedi un preventivo", tr_href="esperienza-transfer.html",
        own_h="Fuori carta", own_route="La tua giornata",
        own_p="un percorso solo tuo, una giornata più lunga, una festa da preparare, un’esigenza particolare: chiedi, ci pensiamo noi",
        own_link="Richiedi una giornata", own_href="esperienza-your-own-day.html",
        al_k="Sempre a bordo", al_h="Compreso <i>nel prezzo</i>", al_p="In ogni uscita.",
        al=["Skipper ed equipaggio", "Carburante e ormeggi", "Teli mare per ogni ospite", "Acqua, bibite e ghiaccio",
            "Prosecco, vini e stuzzichini del territorio, da produttori che conosciamo", "Il tuo vino preferito a bordo, su richiesta: l’eventuale supplemento te lo indichiamo prima", "Attrezzatura da snorkeling", "Assicurazione e diritti portuali"],
        al_n="Imbarco a Marina di Forio o al molo del tuo hotel, a Ischia e in tutto il Golfo. Il pranzo lo scegli tu: a bordo, a prezzo fisso, o in un ristorante lungo il percorso.",
        rq_k="La richiesta", rq_h="Richiedi <i>la tua giornata</i>",
        rq_p="Scegli una giornata della carta, oppure raccontaci la tua. Ci bastano la data, quanti siete e cosa vi farebbe piacere: se c’è qualcosa da festeggiare, un’allergia, un bambino piccolo a bordo. Ti rispondiamo noi, con una proposta su misura e la conferma.",
        rq_steps=[("La richiesta", "Scegli l’uscita, la data e quanti siete."), ("La risposta", "Ti scriviamo per confermare disponibilità e dettagli."),
                  ("La conferma", "Un acconto del 30% conferma la giornata, il saldo è 24 ore prima.")],
        view="Vedi la giornata",
    ),
    "en": dict(
        file="experiences.html", other="esperienze.html", pre="experience-",
        title="Days at sea · Almar Ischia",
        desc="All the private boat days from Marina di Forio, with times, routes and low-season prices.",
        k="Days at sea", h1="The sea <i>menu</i>",
        intro="The days we love most, on our Fratelli Aprea, just for you and your guests, up to ten. Think of them as a starting point: each one adapts to you, your timing, your tastes, the people with you.",
        jump=[("#full", "Full days"), ("#half", "Half days and evenings"), ("#multi", "Several days"), ("#special", "Special outing"), ("#pair", "Lunch"), ("#extra", "Transfers and off the menu"), ("#richiesta", "Request")],
        full="Full days", half="Half days <i>and evenings</i>",
        rows_full=[("Ischia, round the island", "Punta Imperatore · Sorgeto · Sant’Angelo · the Maronti · the Castello Aragonese", "out around 09:30 · about 7 hours", "from € 1,500"),
                   ("Ischia and Procida", "the coast of Ischia, then Procida and its little harbours seen from the water", "out around 09:30 · about 7 hours", "from € 1,700"),
                   ("Capri", "open sea both ways, the Faraglioni from below, time on the island while we wait offshore", "out around 09:30 · about 7 hours", "from € 1,950"),
                   ("Amalfi and Positano", "the Gulf at first light, swims off Positano and Amalfi, the fjord of Furore; going ashore on request", "out around 09:30 · about 7 hours", "from € 2,300"),
                   ("Sorrento", "across the Gulf, the town on its cliffs seen from the sea, then time ashore", "out around 09:30 · about 7 hours", "[price]"),
                   ("Ventotene", "open sea to the Pontine islands, and a Roman harbour cut into the rock", "out around 09:30 · about 7 hours", "from € 2,300")],
        rows_half=[("Ischia, half a day", "the full round of the island, with fewer stops", "09:30–13:00 or 13:30–17:00", "[price]"),
                   ("Sant’Angelo and Ischia Ponte", "the quiet months: round the island, an hour ashore at each", "April, May, October, November", "[price]"),
                   ("The sunset", "a cove to ourselves while the sun goes down behind Punta Imperatore", "18:00–21:30", "from € 400"),
                   ("Dinner in Procida", "into the Corricella at dusk; we wait offshore while you dine", "from 18:30", "from € 500")],
        multi="Several days",
        special="Special outing", rows_special=[("America’s Cup, Naples 2027", "the Cup in the Gulf of Naples: the races from the water with us, or from land with a transfer", "May–July 2027", "[rate]")],
        rows_multi=[("Your stay at sea", "as many days of your holiday as you like, a different sea each day, chosen with you", "several days", "[price]")],
        prices="Prices are for the whole boat, VAT included, in low season: April, May, October and November. Skipper on board, up to 10 guests. You can always ask to go ashore: the harbour fee is extra.",
        pair_k="With a full day", pair_h="Lunch, <i>your way</i>",
        pair=[("Lunch on board, moored offshore", "at a fixed price"),
              ("Lunch ashore: choose your own restaurant, or let us suggest one and book the table", "the bill is yours")],
        tr_h="Transfers", tr_route="Naples · Procida · Capri · Sorrento · Positano · Amalfi",
        tr_p="private, both ways, luggage on board · day and night · quoted on request",
        tr_link="Ask for a quote", tr_href="experience-transfer.html",
        own_h="Off the menu", own_route="Your own day",
        own_p="a route of your own, a longer day, a celebration to prepare, a particular need: just ask, we’ll take care of it",
        own_link="Plan your own day", own_href="experience-your-own-day.html",
        al_k="Always on board", al_h="Included <i>in the price</i>", al_p="On every outing.",
        al=["Skipper and crew", "Fuel and moorings", "Beach towels for every guest", "Water, soft drinks and ice",
            "Prosecco, local wines and nibbles from producers we know", "Your favourite wine on board, on request: any supplement is shown to you beforehand", "Snorkelling gear", "Insurance and harbour dues"],
        al_n="Boarding at Marina di Forio or at your hotel’s jetty, on Ischia and across the Gulf. Lunch is your choice: on board, at a fixed price, or at a restaurant on the route.",
        rq_k="Your request", rq_h="Request <i>your day</i>",
        rq_p="Pick a day from the menu, or tell us about yours. All we need is the date, how many of you there are and what you’d enjoy: something to celebrate, an allergy, a little one on board. We’ll reply with a tailored proposal and the confirmation.",
        rq_steps=[("The request", "Choose the outing, the date and how many of you there are."), ("The reply", "We write back to confirm availability and details."),
                  ("The confirmation", "A 30% deposit confirms the day, the balance is due 24 hours before.")],
        view="See the day",
    ),
}


def top_bar(t, file, other):
    """Testata delle pagine interne: sempre piena, la voce della pagina segnata."""
    L = link
    nav = "".join('<a href="%s"%s>%s</a>' % (L(f), ' aria-current="page"' if f == file else "", n) for n, f in t["nav"])
    right = "".join('<a class="hide-m" href="%s"%s>%s</a>' % (L(f), ' aria-current="page"' if f == file else "", n) for n, f in t["nav"][:3])
    return f"""<header class="top solid">
<details class="menu"><summary aria-label="{t['menu']}"><span class="burger" aria-hidden="true"></span><span>{t['menu']}</span></summary><nav aria-label="Menu">{nav}</nav></details>
{logo(href=t['file'], label=t['home'])}
<nav class="top-r" aria-label="Principale">{right}<a href="{other}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_label']}</a><a class="top-req" href="#richiesta"><span class="rq-c" aria-hidden="true">→</span><span class="rq-s">{t['req']}</span><span class="rq-l">{t['req_day']}</span></a></nav>
</header>"""


def footer(t):
    return f"""<footer class="foot">
{logo(tag="div", cls="logo logo-big")}
<p class="foot-sea">Can’t wait to <i>sea</i> you</p>
<p class="foot-acts"><a class="btn btn-light" href="{link(t['req_href'])}">{t['req_day']}</a><span class="wa">{t['wa']}</span></p>
<a class="foot-ig" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener" aria-label="{t['ig_label']}">{IG_ICON}<span>@almar.ischia</span></a>
<div class="foot-legal"><p>Marina di Forio, Ischia</p><p>{t['legal']}</p><p><a href="#">Privacy policy</a> · <a href="#">Cookie policy</a> · © Almar Ischia</p></div>
</footer>"""


def carta(t, c):
    L = link
    def rows(items, slugs, start):
        out = ""
        for i, ((name, line, meta, price), slug) in enumerate(zip(items, slugs), start):
            _m, _e = US.U[slug]["img"]
            _u = (MEDIA % (_m, _e)) + "/v1/fill/w_520,h_650,q_80/p.webp"
            out += ('<li><a href="%s" data-img="%s"><span class="cr-n">%02d</span><span class="cr-main"><span class="cr-h">%s</span><span class="cr-l">%s</span></span>'
                    '<span class="cr-m">%s</span><span class="cr-p">%s</span><span class="cr-go" aria-hidden="true">→</span></a></li>'
                    % (L(c["pre"] + slug + ".html"), _u, i, name, line, meta, price))
        return out
    lang = 1 if t["lang"] == "it" else 2
    strip = "".join('<figure data-rv>%s</figure>' % img(x[0], 600, 900, alt=x[lang], mode="fill",
                                                        sizes="(max-width:760px) 44vw, 16vw") for x in STRIP)
    jump = " ".join('<a href="%s">%s</a>' % j for j in c["jump"])
    pair = "".join('<li><span>%s</span><span class="cr-p">%s</span></li>' % x for x in c["pair"])
    al = "".join("<li>%s</li>" % x for x in c["al"])
    steps = "".join('<li><span class="num">%d</span><p class="k">%s</p><p>%s</p></li>' % (i, a, b) for i, (a, b) in enumerate(c["rq_steps"], 1))
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<link rel="alternate" hreflang="{t['other_lang']}" href="{c['other']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/orizzonte.css?v={CSS_V}">
</head>
<body class="oz-carta" data-lang="{t['lang']}">
<a class="skip" href="#main">{t['skip']}</a>
{top_bar(t, c['file'], c['other'])}
<main id="main">
<section class="ph wrap">
<p class="k">{c['k']}</p>
<h1>{c['h1']}</h1>
<p class="ph-intro">{c['intro']}</p>
<nav class="ph-jump" aria-label="{c['k']}">{jump}</nav>
</section>
<div class="strip wrap" tabindex="0" role="region" aria-label="{c['k']}">{strip}</div>
<section class="carta wrap" id="full">
<header class="sh"><p class="num">01</p><h2>{c['full']}</h2></header>
<ol class="cr">{rows(c['rows_full'], SLUGS_FULL, 1)}</ol>
</section>
<section class="carta wrap" id="half">
<header class="sh"><p class="num">02</p><h2>{c['half']}</h2></header>
<ol class="cr">{rows(c['rows_half'], SLUGS_HALF, 7)}</ol>
<p class="cr-note">{c['prices']}</p>
</section>
<section class="carta wrap" id="multi">
<header class="sh"><p class="num">03</p><h2>{c['multi']}</h2></header>
<ol class="cr">{rows(c['rows_multi'], ["your-stay-at-sea"], 11)}</ol>
</section>
<section class="carta wrap" id="special">
<header class="sh"><p class="num">04</p><h2>{c['special']}</h2></header>
<ol class="cr">{rows(c['rows_special'], ["americas-cup"], 12)}</ol>
</section>
<section class="extra" id="extra">
<div class="wrap extra-in">
<div><p class="k">{c['tr_h']}</p><h2>{c['tr_route']}</h2><p>{c['tr_p']}</p><a class="lnk" href="{L(c['tr_href'])}">{c['tr_link']}</a></div>
<div><p class="k">{c['own_h']}</p><h2>{c['own_route']}</h2><p>{c['own_p']}</p><a class="lnk" href="{L(c['own_href'])}">{c['own_link']}</a></div>
</div>
</section>
<section class="us-info us-c2 us-cards wrap" id="a-bordo">
<div id="pair" class="card card-b" data-rv><h2>{c['pair_h']}</h2>{"".join('<div class="us-o"><h3>%s</h3><p class="cr-p">%s</p></div>' % x for x in c['pair'])}</div>
<div class="card card-a" data-rv><h2>{c['al_h']}</h2><ul class="us-l">{al}</ul><p class="us-no">{c['al_n']}</p></div>
</section>
<section class="req req-card wrap" id="richiesta">
<div class="req-side">
<p class="num">04</p><p class="k">{c['rq_k']}</p><h2>{c['rq_h']}</h2>
<p class="lead">{c['rq_p']}</p>
</div>
<div class="req-r"><ol class="req-steps">{steps}</ol><button type="button" class="btn btn-dark us-open">{US.LB[t['lang']]['open_rq']}</button></div>
</section>
<dialog class="rq-dlg" id="rq-dlg" aria-labelledby="rq-dlg-h">
<div class="rq-dlg-top"><div><p class="k">{c['rq_k']}</p><h2 id="rq-dlg-h">{c['rq_h']}</h2></div><button type="button" class="rq-x" aria-label="{US.LB[t['lang']]['close']}">×</button></div>
<div class="req-form" data-richiesta></div>
</dialog>
</main>
{footer(t)}
<script>{NAV_JS}</script>
<script>{REVEAL_JS}</script>
<script type="module" src="/js/richiesta-orizzonte.js?v=1"></script>
<script>{DLG_JS}</script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Le pagine delle singole giornate (17/12/2026): testi in orizzonte_uscite.py.
# Il modulo è lo stesso della carta, con l'uscita già scelta; il transfer porta a WhatsApp.
def uscita(t, c, slug, nxt):
    d = US.U[slug]
    x = d[t["lang"]]
    lb = US.LB[t["lang"]]
    pre = c["pre"]
    other_pre = "experience-" if t["lang"] == "it" else "esperienza-"
    file, other = pre + slug + ".html", other_pre + slug + ".html"
    kicker = lb[d["kind"]] + (" · %02d" % d["num"] if d["num"] else "")
    lg0 = 1 if t["lang"] == "it" else 2
    def thumb(mid, ext, alt, lazy):
        w = min(US.NATIVE.get(mid, 900), 900)
        return '<figure>%s</figure>' % img(mid, w, round(w * 4 / 3), ext=ext, alt=alt, sizes="(max-width:760px) 40vw, 19vw", lazy=lazy)
    top = [thumb(d["img"][0], d["img"][1], x["name"], False)]
    for mid in US.GAL[slug][:3]:
        top.append(thumb(mid, US.PH[mid][0], US.PH[mid][lg0], False))
    if US.TOP_MOOD.get(slug):
        m = US.TOP_MOOD[slug]
        top.insert(2, thumb(m, "jpg", US.PH[m][lg0], False))
    pic = "".join(top)
    # 18/12/2026 (Michela: «troppe scritte senza foto, crea delle movimentazioni»): foto che cambiano accanto ai prezzi
    show_ids = [(d["img"][0], d["img"][1], x["name"])] + [(m, US.PH[m][0], US.PH[m][lg0]) for m in US.GAL[slug]]
    if US.TOP_MOOD.get(slug):
        m = US.TOP_MOOD[slug]; show_ids.insert(2, (m, "jpg", US.PH[m][lg0]))
    show = "".join(img(mid, 900, 675, ext=e, alt=a, cls="on" if i == 0 else "", sizes="(max-width:900px) 92vw, 30vw", lazy=i > 0)
                   for i, (mid, e, a) in enumerate(show_ids))
    body = "".join("<p>%s</p>" % b for b in x["body"])
    route = ""
    if x["route"]:
        route = '<div class="us-route"><p class="k">%s</p><ol>%s</ol></div>' % (
            x["route_k"], "".join("<li><span>%s</span></li>" % r for r in x["route"]))
    facts = ("<div><dt>%s</dt><dd>%s</dd></div>" % (lb["time"], x["time"]) +
             ("<div><dt>%s</dt><dd>%s</dd></div>" % (lb["board"], lb["boardV"]) if d["kind"] not in ("own", "multi", "special") else "") +
             "<div><dt>%s</dt><dd>%s</dd></div>" % (lb["guests"], lb["guestsV"]) +
             '<div class="us-price"><dt>%s</dt><dd>%s%s</dd></div>' % (
                 lb["price"], x["price"], ('<small>%s</small>' % lb["priceN"]) if d["kind"] not in ("own", "transfer", "multi", "special") else ""))
    lg = 1 if t["lang"] == "it" else 2
    def fig(mid, w, h, cls, sizes):
        e = US.PH[mid]
        return '<figure class="%s" data-rv>%s<figcaption>%s</figcaption></figure>' % (
            cls, img(mid, w, h, ext=e[0], alt=e[lg], sizes=sizes), e[lg])
    gal = ""
    if slug in US.MID_MOOD:
        a, b = US.MID_MOOD[slug]
        gal = '<section class="us-mood wrap">%s%s</section>' % (
            fig(a, min(US.NATIVE[a], 1000), round(min(US.NATIVE[a], 1000) * 5 / 4), "m1", "(max-width:760px) 100vw, 45vw"),
            fig(b, min(US.NATIVE[b], 1000), round(min(US.NATIVE[b], 1000) * 5 / 4), "m2", "(max-width:760px) 100vw, 35vw"))
    # 18/12/2026: pagina corta, come la scheda di una camera d'albergo: tutto il resto in tre colonne
    cols = []
    if d["kind"] not in ("own", "transfer", "multi", "special"):
        al = c["al"][:-1] + x.get("extra", []) + c["al"][-1:]
        cols.append('<div class="card card-a" data-rv><h2>%s</h2><ul class="us-l">%s</ul><p class="us-no"><strong>%s:</strong> %s.</p><p class="us-ask">%s</p></div>'
                    % (lb["incl_h"], "".join("<li>%s</li>" % a_ for a_ in al), lb["no"], x["no"], lb["ask"]))
    ln = US.lunch(slug, t["lang"])
    if ln:
        cols.append('<div class="card card-b" data-rv><h2>%s</h2>%s</div>' % (lb["lunch_h"], "".join(
            '<div class="us-o"><h3>%s</h3><p>%s</p><p class="cr-p">%s</p></div>' % o for o in ln)))
    know = list(x["know"]) + ([lb["land"]] if d["kind"] not in ("own", "transfer") else [])
    if d["kind"] in ("multi", "special"):
        know.append(lb["ask"])
    if know:
        cols.append('<div class="card card-c" data-rv><h2>%s</h2><ul class="us-l">%s</ul></div>' % (lb["know_k"], "".join("<li>%s</li>" % k for k in know)))
    sec = '<section class="us-info us-cards wrap us-c%d">%s</section>' % (len(cols), "".join(cols)) if cols else ""
    gal = ""
    if d["kind"] == "transfer":
        rq_h = lb["tr_h"]
    else:
        rq_h = lb["own_h"] if d["kind"] == "own" else lb["rq_h"]
    title = "%s · Almar Ischia" % x["name"]
    desc = html.escape(x["lede"], quote=True)
    t2 = dict(t, file=t["file"])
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
<link rel="stylesheet" href="/css/orizzonte.css?v={CSS_V}">
</head>
<body class="oz-carta oz-uscita" data-lang="{t['lang']}">
<a class="skip" href="#main">{t['skip']}</a>
{top_bar(t2, c['file'], other)}
<main id="main">
<nav class="us-crumb wrap" aria-label="{lb['crumb']}"><a href="{c['file']}">{lb['crumb']}</a><span aria-hidden="true">/</span><span>{x['name']}</span></nav>
<section class="us-head wrap">
<p class="k">{kicker}</p>
<h1>{x['name']}</h1>
<p class="us-tag">{x['tag']}</p>
</section>
<div class="us-pics wrap" tabindex="0" role="region" aria-label="{x['name']}">{pic}</div>
<section class="us-body wrap">
<div class="us-text">
<p class="lead">{x['lede']}</p>
{body}
{route}
</div>
<aside class="us-facts"><div class="us-show" aria-hidden="true">{show}</div><dl>{facts}</dl><a class="btn btn-dark" href="#richiesta">{x.get('btn', t['req'])}</a></aside>
</section>
{gal}
{sec}
<dialog class="rq-dlg" id="rq-dlg" aria-labelledby="rq-dlg-h">
<div class="rq-dlg-top"><div><p class="k">{lb['rq_k']}</p><h2 id="rq-dlg-h">{x['name']}</h2></div><button type="button" class="rq-x" aria-label="{lb['close']}">×</button></div>
<div class="req-form" id="rq"></div>
</dialog>
</main>
{footer(t)}
<script>{NAV_JS}</script>
<script>{REVEAL_JS}</script>
<script>{SHOW_JS}</script>
<script type="module">import {{ mountRequest }} from "/js/richiesta-orizzonte.js?v=1";mountRequest(document.getElementById("rq"), {{ slug: "{slug}", lang: "{t['lang']}" }});</script>
<script>{DLG_JS}</script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""



# ---------------------------------------------------------------------------
# La barca (17/12/2026): testi e foto come nell'anteprima acqua online.
BT_DECK = [("1e09839c21c24aacb6ff6c811724af08", "Il prendisole a prua", "The sun pad on the bow"),
           ("9531115dd5a74031b5275ef8986d158f", "Il pozzetto, visto da poppa", "The cockpit, seen from the stern"),
           ("8de8596c22e249acb96c30e1ce26ab89", "La plancia, al riparo del tendalino", "The helm, under the canopy", "jpeg"),
           ("1051e4bfbfbf4c54b9a1319e8c9cdd49", "Il divano a poppa", "The sofa at the stern"),
           ("0d5838a374234dc6a0ec09842c5f9e18", "La plancetta bagno", "The bathing platform"),
           ("b324076439ad4fae8d165e98ed737d18", "Fratelli Aprea, Sorrento 1890", "Fratelli Aprea, Sorrento 1890")]
BT_BELOW = [("d74167b9fb5d45aba20c1ef1f7c267fa", "La dinette", "The dinette"),
            ("a8422742df1a48198ce628a31addf2bf", "La cabina", "The cabin"),
            ("354e2e4be90b4382ada67c4aab894a26", "La cucina", "The galley")]
BT_HERO = "b05e219db1ea45c98ace220301675535"  # 21/12: foto ufficiale dello shooting (AMG04474), su richiesta di Michela
BT = {
    "it": dict(file="flotta.html", other="fleet.html", title="La barca · Almar Ischia",
               desc="Fratelli Aprea, Sorrento 36: la barca di Almar, fino a dieci ospiti, con lo skipper a bordo.",
               k="La barca", h1="Fratelli Aprea, <i>Sorrento 36</i>",
               intro="Un Fratelli Aprea costruito a Sorrento, tenuto con cura e sempre con il nostro skipper a bordo. Per un giorno è la tua barca, fino a dieci ospiti.",
               hero_alt="La prua del Fratelli Aprea Sorrento 36, con il Golfo davanti",
               lede="Un gozzo sorrentino fatto per stare in mare tutto il giorno: l’ombra del tendalino sul pozzetto, il prendisole a prua e la plancetta per scendere in acqua direttamente da poppa.",
               spec=[("Modello", "Fratelli Aprea Sorrento 36"), ("Lunghezza", "10,9 m (36 piedi)"), ("Ospiti", "Fino a 10"),
                     ("Equipaggio", "Sempre in mare con il nostro skipper a bordo"), ("A bordo si parla", "Italiano e inglese"),
                     ("In coperta", "Tendalino sul pozzetto, prendisole a prua, plancetta bagno con scaletta a poppa"),
                     ("Sottocoperta", "Cabina con letto matrimoniale, cucina con piano cottura, lavello e frigo, dinette")],
               deck="In <i>coperta</i>", below="<i>Sotto</i>coperta", deck_k="Il giorno", below_k="Al riparo",
               rq_p="Scegli la giornata e la data: ti rispondiamo noi per confermare.",
               line=["10,9 m, 36 piedi", "fino a 10 ospiti", "a bordo si parla italiano e inglese"],
               skip=("Lunghezza", "Ospiti", "A bordo si parla")),
    "en": dict(file="fleet.html", other="flotta.html", title="The boat · Almar Ischia",
               desc="Fratelli Aprea, Sorrento 36: Almar’s boat, up to ten guests, with the skipper on board.",
               k="The boat", h1="Fratelli Aprea, <i>Sorrento 36</i>",
               intro="A Fratelli Aprea built in Sorrento, kept with care and always with our skipper on board. For a day it is your boat, for up to ten guests.",
               hero_alt="The bow of the Fratelli Aprea Sorrento 36, with the Gulf ahead",
               lede="A Sorrento gozzo built for whole days at sea: shade under the canopy in the cockpit, the sun pad at the bow, and the bathing platform to slip into the water straight from the stern.",
               spec=[("Model", "Fratelli Aprea Sorrento 36"), ("Length", "10.9 m (36 ft)"), ("Guests", "Up to 10"),
                     ("Crew", "Always out with our skipper on board"), ("Spoken on board", "Italian and English"),
                     ("On deck", "Canopy over the cockpit, sun pad on the bow, bathing platform with ladder at the stern"),
                     ("Below deck", "Cabin with a double berth, galley with hob, sink and fridge, dinette")],
               deck="On <i>deck</i>", below="<i>Below</i> deck", deck_k="By day", below_k="In the shade",
               rq_p="Choose the day and the date: we write back to confirm.",
               line=["10.9 m, 36 feet", "up to 10 guests", "Italian and English spoken on board"],
               skip=("Length", "Guests", "Spoken on board")),
}


def gallery(items, lang, dark=False, title="", k="", rev=False):
    """Una foto grande che cambia da sola (o al passaggio del mouse sulle miniature) e le miniature con il nome."""
    lg = 1 if lang == "it" else 2
    main = "".join(img(x[0], 1400, 1050, ext=x[3] if len(x) > 3 else "jpg", alt=x[lg], cls="on" if i == 0 else "", sizes="(max-width:900px) 92vw, 58vw", lazy=True)
                   for i, x in enumerate(items))
    th = "".join('<li><button type="button" class="%s" data-c="%s" aria-pressed="%s">%s<span>%s</span></button></li>'
                 % ("on" if i == 0 else "", x[lg], "true" if i == 0 else "false",
                    img(x[0], 400, 300, ext=x[3] if len(x) > 3 else "jpg", alt="", sizes="160px"), x[lg]) for i, x in enumerate(items))
    return f"""<section class="gal{' gal-dark' if dark else ''}{' gal-rev' if rev else ''}"><div class="gal-in wrap">
<div class="gal-txt">{'<p class="k">%s</p>' % k if k else ''}<h2>{title}</h2><ul class="gal-t">{th}</ul></div>
<figure class="gal-main" data-rv><div class="gal-f">{main}</div><figcaption class="gal-cap">{items[0][lg]}</figcaption></figure>
</div></section>"""


def boat_gallery(lang, b):
    """Barca (21/12/2026, Michela): una sola foto grande; col mouse sulle miniature cambiano le foto, fuori e dentro la barca."""
    lg = 1 if lang == "it" else 2
    items = BT_DECK + BT_BELOW
    ext = lambda x: x[3] if len(x) > 3 else "jpg"
    main = "".join(img(x[0], 1400, 1050, ext=ext(x), alt=x[lg], cls="on" if i == 0 else "", sizes="(max-width:900px) 92vw, 62vw")
                   for i, x in enumerate(items))
    def thumbs(group, start):
        return "".join('<li><button type="button" class="%s" data-c="%s" aria-label="%s" aria-pressed="%s">%s</button></li>'
                       % ("on" if start + i == 0 else "", x[lg], x[lg], "true" if start + i == 0 else "false",
                          img(x[0], 400, 300, ext=ext(x), alt="", sizes="120px")) for i, x in enumerate(group))
    return f"""<section class="gal gal-one"><div class="gal-in wrap">
<div class="gal-txt"><h3 class="gal-g">{b['deck']}</h3><ul class="gal-t">{thumbs(BT_DECK, 0)}</ul>
<h3 class="gal-g">{b['below']}</h3><ul class="gal-t">{thumbs(BT_BELOW, len(BT_DECK))}</ul></div>
<figure class="gal-main" data-rv><div class="gal-f">{main}</div><figcaption class="gal-cap">{items[0][lg]}</figcaption></figure>
</div></section>"""


def facts_line(items):
    """Una sola riga di dati (19/12: i quattro riquadri con i numeri sapevano di modello già pronto)."""
    return '<p class="facts-line wrap">%s</p>' % "<span>·</span>".join(items)


def nums(items):
    return '<section class="nums wrap">%s</section>' % "".join(
        '<div class="card %s" data-rv><p class="nums-n">%s</p><p class="nums-l">%s</p></div>' % (cl, n, l)
        for cl, (n, l) in zip(("card-a", "card-b", "card-a", "card-c"), items))


def barca(t, c):
    b = BT[t["lang"]]
    lb = US.LB[t["lang"]]
    spec = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % x for x in b["spec"] if x[0] not in b["skip"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{b['title']}</title>
<meta name="description" content="{b['desc']}">
<link rel="alternate" hreflang="{t['other_lang']}" href="{b['other']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/orizzonte.css?v={CSS_V}">
</head>
<body class="oz-barca oz-bt" data-lang="{t['lang']}">
<a class="skip" href="#main">{t['skip']}</a>
{top_bar(t, b['file'], b['other'])}
<main id="main">
<section class="cover">
<div class="cover-ph">{img(BT_HERO, 2000, 1125, ext='jpeg', alt=b['hero_alt'], lazy=False, sizes="100vw")}</div>
<div class="cover-t wrap"><h1>{b['h1']}</h1></div>
</section>
{facts_line(b['line'])}
<section class="bt-intro wrap">
<div><p class="ph-intro">{b['intro']}</p><p class="lead-s">{b['lede']}</p></div>
<div class="card card-b" data-rv><dl class="spec">{spec}</dl><a class="btn btn-dark" href="#richiesta">{t['req']}</a></div>
</section>
{boat_gallery(t['lang'], b)}
<dialog class="rq-dlg" id="rq-dlg" aria-labelledby="rq-dlg-h">
<div class="rq-dlg-top"><div><p class="k">{c['rq_k']}</p><h2 id="rq-dlg-h">{c['rq_h']}</h2></div><button type="button" class="rq-x" aria-label="{lb['close']}">×</button></div>
<div class="req-form" data-richiesta></div>
</dialog>
</main>
{footer(t)}
<script>{NAV_JS}</script>
<script>{REVEAL_JS}</script>
<script>{GAL_JS}</script>
<script type="module" src="/js/richiesta-orizzonte.js?v=1"></script>
<script>{DLG_JS}</script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Domande, Chi siamo, Concierge e partner (18/12/2026): pagine corte, testi in orizzonte_pagine.py.
def shell(t, c, b, body_cls, content, ph=True):
    lb = US.LB[t["lang"]]
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{b['title']}</title>
<meta name="description" content="{b['desc']}">
<link rel="alternate" hreflang="{t['other_lang']}" href="{b['other']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/orizzonte.css?v={CSS_V}">
</head>
<body class="oz-barca {body_cls}" data-lang="{t['lang']}">
<a class="skip" href="#main">{t['skip']}</a>
{top_bar(t, b['file'], b['other'])}
<main id="main">
{('<section class="ph wrap"><p class="k">%s</p><h1>%s</h1><p class="ph-intro">%s</p></section>' % (b['k'], b['h1'], b['intro'])) if ph else ''}
{content}
</main>
<dialog class="rq-dlg" id="rq-dlg" aria-labelledby="rq-dlg-h">
<div class="rq-dlg-top"><div><p class="k">{c['rq_k']}</p><h2 id="rq-dlg-h">{c['rq_h']}</h2></div><button type="button" class="rq-x" aria-label="{lb['close']}">×</button></div>
<div class="req-form" data-richiesta></div>
</dialog>
{footer(t)}
<script>{NAV_JS}</script>
<script>{REVEAL_JS}</script>
<script type="module" src="/js/richiesta-orizzonte.js?v=1"></script>
<script>{DLG_JS}</script>
<script type="module" src="/js/contatti.js?v=1"></script>
</body>
</html>
"""


def domande(t, c):
    b = PG.FAQ[t["lang"]]
    q = "".join("<details><summary>%s</summary><p>%s</p></details>" % x for x in b["q"])
    content = f"""<section class="fq wrap">
<div class="fq-side"><p class="k">{b['k']}</p><h1>{b['h1']}</h1><p class="fq-intro">{b['intro']}</p>
<div class="card card-c"><p>{b['end']}</p><a class="btn btn-light" href="#richiesta">{t['req']}</a><p class="fq-wa">{t['wa']}</p></div></div>
<div class="fq-l">{q}</div>
</section>"""
    return shell(t, c, b, "oz-pg oz-fq", content, ph=False)


def chi_siamo(t, c):
    b = PG.ABOUT[t["lang"]]
    crew = "".join('<li class="card card-dk" data-rv><span class="crew-s">%s</span><p class="crew-ph">%s</p><h3>%s</h3><p>%s</p></li>' % (SOLE, *x) for x in b["crew"])
    facts = "".join('<div class="card %s" data-rv><p class="k">%s</p><p class="cs-v">%s</p></div>' % (cl, *x) for cl, x in zip(("card-a", "card-b"), b["facts"]))
    content = f"""<section class="cover cover-cs">
<div class="cover-ph">{img("1d846e54e7764a609853ecbffb07f698", 2000, 1125, alt=b['alt_top'], lazy=False, sizes="100vw")}</div>
<div class="cover-t wrap"><h1>{b['h1']}</h1><p class="cover-p">{b['intro']}</p></div>
</section>
<section class="cs-forio wrap">
<div class="cs-txt"><h2>{b['h2']}</h2><p class="lead-s">{b['p']}</p><p class="pg-note">{b['story']}</p></div>
<div class="cs-ph"><figure class="f1" data-rv>{img("d0f8b6abff0946f68d93afd683730c27", 1000, 1250, alt=b['alt'], sizes="(max-width:900px) 60vw, 26vw")}</figure>
<figure class="f2" data-rv>{img("92149af3d7b540d2913f3ef0f10f7b6d", 900, 900, alt=b['alt2'], sizes="(max-width:900px) 50vw, 20vw")}</figure></div>
</section>
<section class="cs-crew"><div class="wrap"><h2>{b['crew_h']}</h2><ul>{crew}</ul></div></section>
<section class="cs-facts wrap">{facts}</section>"""
    return shell(t, c, b, "oz-pg oz-cs", content, ph=False)


def partner(t, c):
    b = PG.PARTNER[t["lang"]]
    L = link
    steps = "".join('<div><p class="num">%s</p><h3>%s</h3><p>%s</p></div>' % (n, a, d) for n, (a, d) in zip(("I", "II", "III"), b["steps"]))
    desk = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % x for x in b["desk"])
    content = f"""<section class="pg-steps wrap"><h2>{b['steps_h']}</h2><div class="pg-3">{steps}</div></section>
<section class="extra pg-multi"><div class="wrap"><h2>{b['multi_h']}</h2><p class="lead">{b['multi']}</p><p>{b['multi2']}</p><a class="lnk" href="{L(b['multi_href'])}">{b['multi_link']}</a></div></section>
<section class="pg-desk wrap"><h2>{b['desk_h']}</h2><dl class="pg-dl">{desk}</dl></section>"""
    return shell(t, c, b, "oz-pg", content)

def main():
    os.makedirs(OUT, exist_ok=True)
    for t in T.values():
        h = page(t)
        open(os.path.join(OUT, t["file"]), "w").write(h)
        print(t["file"], len(h))
    for k, t in T.items():
        c = C[k]
        h = carta(t, c)
        open(os.path.join(OUT, c["file"]), "w").write(h)
        print(c["file"], len(h))
        for i, slug in enumerate(US.ORDER):
            nxt = US.ORDER[(i + 1) % len(US.ORDER)]
            h = uscita(t, c, slug, nxt)
            open(os.path.join(OUT, c["pre"] + slug + ".html"), "w").write(h)
        h = barca(t, c)
        open(os.path.join(OUT, BT[t["lang"]]["file"]), "w").write(h)
        print(BT[t["lang"]]["file"], len(h))
        for fn, data in ((domande, PG.FAQ), (chi_siamo, PG.ABOUT), (partner, PG.PARTNER)):
            h = fn(t, c)
            open(os.path.join(OUT, data[t["lang"]]["file"]), "w").write(h)
    varianti()


# Le stesse pagine con i colori delle direzioni scartate, su fondo bianco, da confrontare
# (Michela, 19/12/2026: «mettile online come anteprime separate»). Cambia solo il foglio dei colori.
VARIANTI = {"terracotta": "Terracotta", "pompei": "Pompei", "p1": "Palette 1", "p2": "Palette 2", "p3": "Palette 3", "p4": "Palette 4", "p5": "Palette 5", "p6": "Palette 6", "p7": "Palette 7", "p8": "Palette 8", "rosso": "Orizzonte con bottone rosso", "movimento": "Movimento"}
VARIANTI_JS = {"movimento"}  # 22/12: Michela, «metti le movimentazioni, strafare, poi riduciamo»


def varianti():
    link = '<link rel="stylesheet" href="/css/orizzonte.css?v=%s">' % CSS_V
    for k, nome in VARIANTI.items():
        out = OUT + "-" + k
        os.makedirs(out, exist_ok=True)
        extra = link + '\n<link rel="stylesheet" href="/css/orizzonte-%s.css?v=%s">' % (k, CSS_V)
        js = '<script src="/js/orizzonte-%s.js?v=%s" defer></script>\n</body>' % (k, CSS_V) if k in VARIANTI_JS else None
        for f in sorted(os.listdir(OUT)):
            if not f.endswith(".html"):
                continue
            h = open(os.path.join(OUT, f)).read()
            assert link in h, f
            h = h.replace(link, extra, 1)
            h = h.replace("<title>", "<title>[%s] " % nome, 1)
            if js:
                h = h.replace("</body>", js, 1)
            open(os.path.join(out, f), "w").write(h)
        print(out, "ok")


if __name__ == "__main__":
    main()
