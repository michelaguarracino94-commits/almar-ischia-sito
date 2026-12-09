# Builds every inner page of the "Golfo accennato" design, in English and Italian, into site/anteprima/.
# Only real content is used; anything still missing stays as a [placeholder in square brackets].
# Internal links are relative, so the same files work under /anteprima/ and, once approved, at the root.
import os, re
OUT = os.path.join(os.path.dirname(__file__), "..", "site", "anteprima")
M = "https://static.wixstatic.com/media/600071_"
P = {
 "sa": "d11d0ff45f0a489a855cbd57091ef05d~mv2.jpg", "pr": "773b9d27570d455d9427e138182e0282~mv2.jpg",
 "ca": "ab686b83b7f5433f8c888082783a00ed~mv2.jpeg", "po": "850812dd077e42309af45a6321c138a7~mv2.jpg",
 "ma": "dcb00431503c4634ae7dbf2881be57d1~mv2.jpg", "cs": "8f142d1dfbd04bbc803ab701802b10ee~mv2.jpg",
 "ip": "b413a6ac5b774fa6804cabf94e669b6d~mv2.jpg", "he": "8de8596c22e249acb96c30e1ce26ab89~mv2.jpeg",
 "su": "1e09839c21c24aacb6ff6c811724af08~mv2.jpg", "pl": "0d5838a374234dc6a0ec09842c5f9e18~mv2.jpg",
 "ck": "b3e9ac7652ca4b8587feb1edbd7d95f3~mv2.jpg", "so": "1051e4bfbfbf4c54b9a1319e8c9cdd49~mv2.jpg",
 "bt": "bd0fac23be01497fac62a3b4d9263abd~mv2.jpg", "di": "d74167b9fb5d45aba20c1ef1f7c267fa~mv2.jpg",
 "cb": "a8422742df1a48198ce628a31addf2bf~mv2.jpg", "ga": "354e2e4be90b4382ada67c4aab894a26~mv2.jpg",
 "tg": "18de9cce040d455cb776c57b50831c76~mv2.jpg", "p2": "44784a392bbf4ab897f13f7f06b7f471~mv2.jpg",
 "am": "9cbabd07e14f429cab6394fd259934b8~mv2.jpg",
}
NAMES = {  # file name per language
 "home": ("index.html", "it.html"), "experiences": ("experiences.html", "esperienze.html"),
 "experience": ("experience.html", "esperienza.html"), "fleet": ("fleet.html", "flotta.html"),
 "about": ("about.html", "chi-siamo.html"), "journal": ("journal.html", "diario.html"),
 "amalfi": ("amalfi-coast.html", "costiera-amalfitana.html"), "faq": ("faq.html", "domande.html"),
 "partners": ("partners.html", "partner.html"), "ischia": ("ischia.html", "isola-d-ischia.html"),
 "cup": ("americas-cup.html", "coppa-america.html"),
}
CSSV, JSV = "3", "1"

def img(k, alt, cls="", lazy=True):
    return f'<img src="{M}{P[k]}" alt="{alt}"{" loading=\"lazy\"" if lazy else ""} decoding="async"{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>'

def link(page, i, q=""):
    return NAMES[page][i] + q

def xp(slug, i):  # link to the booking page of one trip
    return link("experience", i, "?slug=" + slug)

NAV = [  # (page key, EN label, IT label)
    ("experiences", "Experiences", "Le uscite"), ("fleet", "The boat", "La barca"), ("journal", "Destinations", "Destinazioni"),
    ("ischia", "Ischia", "Ischia"), ("amalfi", "The Amalfi Coast", "La Costiera Amalfitana"), ("cup", "America’s Cup", "America’s Cup"),
    ("about", "About", "Chi siamo"), ("faq", "Questions", "Domande"), ("partners", "Concierge &amp; partners", "Concierge e partner")]

def shell(i, page, title, desc, body, extra_js=""):
    lang = ("en", "it")[i]
    T = lambda en, it: (en, it)[i]
    cur = lambda k: ' aria-current="page"' if k == page else ""
    nav = "".join(f'<a href="{link(k, i)}"{cur(k)}>{(en, it)[i]}</a>' for k, en, it in NAV)
    other = NAMES[page][1 - i]
    foot = "".join(f'<a href="{link(k, i)}">{(en, it)[i]}</a>' for k, en, it in NAV)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title} · Almar Ischia</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f4f1ec">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital@0;1&family=Host+Grotesk:wght@300;400;500&display=swap">
<link rel="stylesheet" href="/css/sabbia.css?v={CSSV}">
</head>
<body class="p-{page}">
<a class="skip" href="#main">{T("Skip to content", "Vai al contenuto")}</a>
<header class="bar">
<div class="bar-l"><details class="nav"><summary>Menu</summary><nav aria-label="{T("Main", "Principale")}">{nav}</nav></details><a href="{other}" lang="{("it", "en")[i]}" hreflang="{("it", "en")[i]}">{T("IT", "EN")}</a></div>
<a class="logo" href="{link("home", i)}" aria-label="Almar Ischia, home"><span>Almar</span><small>Ischia</small></a>
<div class="bar-r"><a class="hide-s" href="{link("fleet", i)}"{cur("fleet")}>{T("The boat", "La barca")}</a><a class="btn" href="{link("experiences", i)}">{T("Book", "Prenota")}</a></div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
<p class="foot-word">Almar</p>
<nav aria-label="{T("Footer", "Piè di pagina")}">{foot}</nav>
<p class="small">Marina di Forio, Ischia</p>
</footer><script>(()=>{{const d=document.querySelector("details.nav");if(!d)return;document.addEventListener("keydown",e=>{{if(e.key==="Escape"&&d.open){{d.open=false;d.querySelector("summary").focus()}}}});document.addEventListener("click",e=>{{if(d.open&&!d.contains(e.target))d.open=false}})}})();</script>{extra_js}
</body>
</html>
"""

def crumb(i, items):
    home = f'<a href="{link("home", i)}">Home</a>'
    parts = [home] + [f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>' for t, h in items]
    return '<nav class="crumb small" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"

def intro(i, crumbs, kicker, title, lede, photos, extra=""):
    """A photograph across the page with the title on it, or, with no photograph, the title centred on sand."""
    if photos:
        k, cap = photos[0]
        head = (f'<section class="phero"><img src="{M}{P[k]}" alt="{cap}" fetchpriority="high">'
                f'<div class="in">{crumb(i, crumbs)}<h1>{title}</h1></div></section>')
    else:
        head = f'<section class="phead">{crumb(i, crumbs)}<h1>{title}</h1></section>'
    return head + (f'<section class="plede"><p>{lede}</p></section>' if lede else "")

def two(kicker, h2, paras, cls=""):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    return f'<section class="sec two {cls}"><div class="wrap"><div class="lh"><p class="kick">{kicker}</p><h2 class="h2">{h2}</h2></div><div class="rh prose">{ps}</div></div></section>'

def ledger(rows, cls=""):
    return f'<dl class="ledger {cls}">' + "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + "</dl>"

def onmenu(i, items, h2=None):
    """The trips of the sea menu that go to this place, as lines of the printed card."""
    rows = "".join(f'<li><a href="{xp(s, i)}"><span class="dn">{n}</span><span class="dt">{t}</span></a></li>' for s, n, t in items)
    h2 = h2 or ("On the menu", "In carta")[i]
    return (f'<section class="sec onmenu"><div class="minicard"><p class="kick">{("The sea menu", "La carta del mare")[i]}</p>'
            f'<h2 class="h2">{h2}</h2><ul>{rows}</ul>'
            f'<a class="more" href="{link("experiences", i)}">{("The whole menu", "Tutta la carta")[i]}</a></div></section>')

def qa(items, h2, kicker=""):
    d = "".join(f'<details><summary>{q}</summary><div class="ans">{a}</div></details>' for q, a in items)
    return f'<section class="sec qa"><div class="wrap narrow">{"<p class=kick>" + kicker + "</p>" if kicker else ""}<h2 class="h2">{h2}</h2>{d}</div></section>'

def wall(cards, h2, kicker, note=""):
    figs = "".join(f'<figure class="wp">{img(k, cap)}<figcaption>{cap}</figcaption></figure>' for k, cap in cards)
    return f'<section class="sec wallsec"><div class="wrap"><div class="lh"><p class="kick">{kicker}</p><h2 class="h2">{h2}</h2>{note}</div><div class="wall">{figs}</div></div></section>'

def cta(i, h2, p, btn_href=None, btn=None, wa=True):
    b = f'<a class="btn light" href="{btn_href}">{btn}</a>' if btn else ""
    w = f'<a class="more light" href="#" data-wa>{("Write to us on WhatsApp", "Scrivici su WhatsApp")[i]}</a>' if wa else ""
    return f'<section class="sec closing"><div class="wrap"><h2 class="h2">{h2}</h2><p>{p}</p><div class="acts">{b}{w}</div></div></section>'

# ------------------------------------------------------------------ pages
def fleet(i):
    T = lambda en, it: (en, it)[i]
    rows = [
        (T("Model", "Modello"), "Fratelli Aprea Sorrento 36"),
        (T("Guests", "Ospiti"), T("Up to 10", "Fino a 10")),
        (T("Crew", "Equipaggio"), T("Always out with our skipper on board", "Sempre in mare con il nostro skipper a bordo")),
        (T("Below deck", "Sottocoperta"), T("Cabin with a double berth, galley with hob, sink and fridge, dinette", "Cabina con letto matrimoniale, cucina con piano cottura, lavello e frigo, dinette")),
        (T("On deck", "In coperta"), T("Canopy over the cockpit, sun pad on the bow, bathing platform with ladder at the stern", "Tendalino sul pozzetto, prendisole a prua, plancetta bagno con scaletta a poppa")),
        (T("Length", "Lunghezza"), "[—]"), (T("Engines", "Motori"), "[—]"),
        (T("Cruising speed", "Velocità di crociera"), "[—]"),
        (T("Toilet, shower", "Bagno, doccia"), T("[to confirm]", "[da confermare]")),
    ]
    body = intro(i, [(T("The boat", "La barca"), None)], T("One boat, one party on board", "Una barca, un solo gruppo a bordo"),
                 T("Fratelli Aprea, <i>Sorrento 36</i>", "Fratelli Aprea, <i>Sorrento 36</i>"),
                 T("Built by the Fratelli Aprea yard in Sorrento and always out with our skipper on board. One party at a time, up to ten guests.",
                   "Costruita dal cantiere Fratelli Aprea a Sorrento, sempre in mare con il nostro skipper a bordo. Un solo gruppo alla volta, fino a dieci ospiti."),
                 [("su", T("the sun pad", "il prendisole")), ("he", T("the helm", "il timone")), ("pl", T("the platform", "la plancetta"))])
    body += (f'<section class="sec spec"><div class="wrap two-col"><div class="lh"><p class="kick">{T("On board", "A bordo")}</p>'
             f'<h2 class="h2">{T("The boat, <i>line by line</i>", "La barca, <i>riga per riga</i>")}</h2>'
             f'<p class="ph-note">{T("[Two or three lines on what a day on board is like, written from the real boat, not from a spec sheet]", "[Due o tre righe su com’è passarci una giornata, scritte a partire dalla barca vera, non dalla scheda tecnica]")}</p></div>'
             f'<div class="rh">{ledger(rows)}</div></div></section>')
    body += wall([("su", T("The sun pad on the bow", "Il prendisole a prua")), ("ck", T("The cockpit, under the canopy", "Il pozzetto, sotto il tendalino")),
                  ("so", T("The sofa at the stern", "Il divano a poppa")), ("pl", T("The bathing platform", "La plancetta bagno")),
                  ("bt", "Fratelli Aprea, Sorrento 36")], T("On <i>deck</i>", "In <i>coperta</i>"), T("Up top", "Sopra"))
    body += wall([("di", T("The dinette", "La dinette")), ("cb", T("The cabin", "La cabina")), ("ga", T("The galley", "La cucina")),
                  ("tg", T("Table and galley", "Il tavolo e la cucina"))], T("Below <i>deck</i>", "<i>Sotto</i>coperta"), T("Below", "Sotto"))
    body += cta(i, T("Choose your day <i>on board</i>", "Scegli la tua giornata <i>a bordo</i>"),
                T("Every trip on the sea menu is sailed on this boat.", "Ogni uscita della carta del mare si fa con questa barca."),
                link("experiences", i), T("The sea menu", "La carta del mare"))
    return shell(i, "fleet", T("The boat", "La barca"), T("The Fratelli Aprea Sorrento 36 of Almar Ischia: up to ten guests, always with our skipper.", "Il Fratelli Aprea Sorrento 36 di Almar Ischia: fino a dieci ospiti, sempre con il nostro skipper."), body)

def journal(i):
    T = lambda en, it: (en, it)[i]
    D = [
        ("ischia", "cs", T("The Castello Aragonese, Ischia", "Il Castello Aragonese, Ischia"), "Ischia", T("our island", "la nostra isola"),
         [("ischia-round-the-island", T("Round the island", "Il giro dell’isola")), ("ischia-half-day", T("Half day", "Mezza giornata")),
          ("sant-angelo-and-ischia-ponte", T("Sant’Angelo and Ischia Ponte", "Sant’Angelo e Ischia Ponte")), ("the-sunset", T("The sunset", "Il tramonto"))]),
        ("amalfi", "po", T("Positano from the water", "Positano dal mare"), T("The Amalfi Coast", "La Costiera Amalfitana"), T("across the gulf", "attraverso il Golfo"),
         [("amalfi-and-positano", T("Amalfi and Positano", "Amalfi e Positano"))]),
        (None, "ca", T("The Faraglioni off Capri", "I Faraglioni di Capri"), "Capri", T("three hours ashore", "tre ore a terra"),
         [("capri", "Capri")]),
        (None, "pr", T("Marina Corricella, Procida", "Marina Corricella, Procida"), "Procida", T("the island next door", "l’isola accanto"),
         [("ischia-and-procida", T("Ischia and Procida", "Ischia e Procida")), ("dinner-in-procida", T("Dinner in Procida", "Cena a Procida"))]),
    ]
    cards = ""
    for page, k, alt, name, hand, trips in D:
        t = " · ".join(f'<a href="{xp(s, i)}">{n}</a>' for s, n in trips)
        pic = f'<div class="pic">{img(k, alt)}<span class="hand">{hand}</span></div>'
        head = f'<a class="dest-link" href="{link(page, i)}">{pic}<span class="h3">{name}</span></a>' if page else f'<div class="dest-link">{pic}<span class="h3">{name}</span></div>'
        cards += f'<article class="dest-card">{head}<p class="small"><span class="kick">{T("On the menu", "In carta")}</span> {t}</p></article>'
    body = intro(i, [(T("Destinations", "Destinazioni"), None)], T("The Gulf of Naples", "Il Golfo di Napoli"),
                 T("Destinations, <i>from the sea</i>", "Destinazioni, <i>dal mare</i>"),
                 T("The places on our routes, one at a time, and the trip on the menu that takes you there.",
                   "I luoghi dei nostri percorsi, uno alla volta, e l’uscita della carta che ti ci porta."),
                 [], '<svg class="intro-gulf" id="gulf-intro" aria-hidden="true"></svg>')
    body += f'<section class="sec"><div class="wrap"><div class="dest-grid">{cards}</div></div></section>'
    return shell(i, "journal", T("Destinations", "Destinazioni"), T("Ischia, Procida, Capri and the Amalfi Coast seen from the sea, with the trip that takes you there.", "Ischia, Procida, Capri e la Costiera Amalfitana visti dal mare, con l’uscita che ti ci porta."), body)

def ischia(i):
    T = lambda en, it: (en, it)[i]
    stops = [
        ("I", T("Forio · the Soccorso", "Forio · il Soccorso"), T("home port", "il nostro porto"), T("Our home port. The white church of the Soccorso stands on the point above the harbour.", "Il nostro porto. La chiesa bianca del Soccorso sulla punta sopra il porto."), None),
        ("II", "Punta Imperatore", T("west", "ovest"), T("The western cape and its lighthouse. The sun goes down behind it.", "Il capo a ovest, con il faro. Il sole tramonta lì dietro."), None),
        ("III", "Sorgeto", T("south-west", "sud-ovest"), T("A small volcanic bay just behind Sant’Angelo, where hot springs run straight into the sea and bathing is warm at the shoreline.", "Una piccola baia vulcanica subito dietro Sant’Angelo, dove l’acqua termale sgorga direttamente in mare e il bagno è caldo già a riva."), None),
        ("IV", "Sant’Angelo", T("south", "sud"), T("The old fishing village on the south coast: whitewashed houses, a small piazza and marina, a mostly pedestrian centre, and a tufa islet joined to the shore by a strip of sand. Long lunches of fresh fish on the waterfront.", "L’antico borgo di pescatori della costa sud: case bianche, piazzetta e porticciolo, un centro quasi pedonale e un isolotto di tufo unito alla riva da una lingua di sabbia. Lunghi pranzi di pesce fresco sul lungomare."), "sa"),
        ("V", T("The Maronti", "I Maronti"), T("south", "sud"), T("The island’s longest beach, golden sand below the cliffs of the south side, with seaside restaurants and natural thermal springs.", "La spiaggia più lunga dell’isola, sabbia dorata sotto le falesie del lato sud, con ristoranti sul mare e sorgenti termali naturali."), "ma"),
        ("VI", T("The Castello Aragonese and Ischia Ponte", "Il Castello Aragonese e Ischia Ponte"), T("east", "est"), T("A medieval fortress on a rocky islet, joined to Ischia Ponte by a stone bridge. Settled since antiquity, it has been a royal residence, a monastery and a refuge from pirates, and looks over the whole Gulf of Naples.", "Una fortezza medievale su un isolotto roccioso, unita a Ischia Ponte da un ponte in pietra. Abitata fin dall’antichità, è stata residenza reale, monastero e rifugio dai pirati, e guarda tutto il golfo di Napoli."), "ip"),
        ("VII", T("Cartaromana and the Sant’Anna rocks", "Cartaromana e gli scogli di Sant’Anna"), T("east", "est"), T("The bay below the castle, with the Sant’Anna rocks just offshore.", "La baia sotto il castello, con gli scogli di Sant’Anna poco al largo."), None),
        ("VIII", T("Lacco Ameno · the Fungo", "Lacco Ameno · il Fungo"), T("north", "nord"), T("A mushroom-shaped tufa rock standing in the water off the seafront.", "Lo scoglio di tufo a forma di fungo, in acqua davanti al lungomare."), None),
        ("IX", "San Montano", T("north-west", "nord-ovest"), T("A sheltered bay between Lacco Ameno and Forio, the last stop before home.", "Una baia riparata tra Lacco Ameno e Forio, l’ultima sosta prima di rientrare."), None),
    ]
    li = "".join(f'<li><span class="num">{n}</span><div><h3 class="h3">{name} <small>{side}</small></h3><p>{txt}</p></div>{("<figure class=thumb>" + img(k, name) + "</figure>") if k else ""}</li>' for n, name, side, txt, k in stops)
    body = intro(i, [(T("Destinations", "Destinazioni"), link("journal", i)), ("Ischia", None)], T("Our island", "La nostra isola"),
                 T("The island, <i>from the water</i>", "L’isola, <i>vista dal mare</i>"),
                 T("Home water. The spots we know best, in the order a day round the island meets them: anticlockwise from Forio.",
                   "Il nostro mare. Gli spot che conosciamo meglio, nell’ordine in cui li incontra un giro dell’isola: in senso antiorario, da Forio."),
                 [("ip", "Ischia Ponte"), ("cs", T("the Castello", "il Castello")), ("sa", "Sant’Angelo")])
    body += two(T("Why Ischia", "Perché Ischia"), T("The quiet side <i>of the bay</i>", "Il lato tranquillo <i>del golfo</i>"), [
        T("Ischia is where the people of the bay go for a calm day: fewer boats than off Capri or the Amalfi Coast, clear water, and small harbours where lunch is still a long one. Some of the restaurants along the coast have thermal springs of their own.",
          "Ischia è dove chi vive nel golfo viene a passare una giornata di calma: meno barche che davanti a Capri o in Costiera, acqua limpida e porticcioli dove il pranzo dura ancora a lungo. Alcuni ristoranti lungo la costa hanno anche sorgenti termali proprie."),
        T(f'We leave from Forio, on the island itself. No crossing before breakfast: the first hour of the day is already spent at the places you came for. A day pairs well with <a href="{xp("ischia-and-procida", i)}">Procida</a>.',
          f'Partiamo da Forio, sull’isola. Nessuna traversata all’alba: la prima ora è già nei posti per cui sei venuto. Una giornata si abbina bene a <a href="{xp("ischia-and-procida", i)}">Procida</a>.'),
        T('In 2022, Travel + Leisure readers voted Ischia the World’s Best Island in the World’s Best Awards. <a href="https://www.prnewswire.com/news-releases/travel--leisure-announces-its-2022-worlds-best-awards-revealing-the-top-cities-islands-hotels-cruise-lines-airlines--more-301584878.html" rel="noopener">Source</a>',
          'Nel 2022 i lettori di Travel + Leisure hanno votato Ischia miglior isola del mondo nei World’s Best Awards. <a href="https://www.prnewswire.com/news-releases/travel--leisure-announces-its-2022-worlds-best-awards-revealing-the-top-cities-islands-hotels-cruise-lines-airlines--more-301584878.html" rel="noopener">Fonte</a>')])
    body += (f'<section class="sec stops-sec"><div class="wrap two-col"><div class="lh"><h2 class="h2">{T("Nine stops, anticlockwise", "Nove tappe, in senso antiorario")}</h2>'
             f'<p>{T("The order changes with the wind. Sea first, plan second.", "L’ordine cambia con il vento. Prima il mare, poi il programma.")}</p></div>'
             f'<ol class="stops">{li}</ol></div></section>')
    body += two(T("Good to know", "Da sapere"), T("Dolphins, lunch <i>and the sea</i>", "Delfini, pranzo <i>e mare</i>"), [
        T("The deep water north of the island, above the Cuma canyon, is a feeding ground for dolphins and other cetaceans. Meeting them is a matter of luck and sea conditions, never a promise, and we keep a respectful distance.",
          "Le acque profonde a nord dell’isola, sopra il canyon di Cuma, sono un’area di pesca per delfini e altri cetacei. Incontrarli dipende dalla fortuna e dalle condizioni del mare, non è mai una promessa, e manteniamo una distanza rispettosa."),
        T("Lunch stops at Sant’Angelo or the Maronti are planned around the route and the restaurants’ availability. Tell us what you prefer when you book.",
          "Le soste a pranzo a Sant’Angelo o ai Maronti si organizzano in base al percorso e alla disponibilità dei ristoranti. Dicci le tue preferenze quando prenoti.")], "tint")
    body += onmenu(i, [("ischia-round-the-island", T("Ischia, round the island", "Ischia, il giro dell’isola"), T("Full day", "Giornata intera")),
                       ("ischia-half-day", T("Ischia, half a day", "Ischia, mezza giornata"), T("The west side", "Il lato ovest")),
                       ("sant-angelo-and-ischia-ponte", T("Sant’Angelo and Ischia Ponte", "Sant’Angelo e Ischia Ponte"), T("Low season", "Bassa stagione")),
                       ("the-sunset", T("The sunset", "Il tramonto"), T("Behind Punta Imperatore", "Dietro Punta Imperatore"))],
                   T("Ischia <i>by boat</i>", "Ischia <i>in barca</i>"))
    return shell(i, "ischia", "Ischia", T("Ischia from the sea: the stops of a day round the island, anticlockwise from Forio.", "Ischia dal mare: le tappe del giro dell’isola, in senso antiorario da Forio."), body)

def amalfi(i):
    T = lambda en, it: (en, it)[i]
    stops = [("p2", T("At anchor", "Alla boa"), "Positano", T("[Two lines on Positano seen from the boat, to write]", "[Due righe su Positano vista dalla barca, da scrivere]")),
             ("am", T("Ashore, for lunch on land", "A terra, per pranzare sulla terraferma"), "Amalfi", T("[Two lines, to write]", "[Due righe, da scrivere]")),
             (None, T("On the way back", "Sulla via del ritorno"), T("The Furore fjord", "Il fiordo di Furore"), T("[Two lines, to write]", "[Due righe, da scrivere]"))]
    cards = "".join(f'<article class="leg-card">{("<figure class=wp>" + img(k, n) + "</figure>") if k else "<div class=wp-empty>" + T("[Photo]", "[Foto]") + "</div>"}<p class="kick">{w}</p><h3 class="h3">{n}</h3><p class="ph-note">{t}</p></article>' for k, w, n, t in stops)
    body = intro(i, [(T("Destinations", "Destinazioni"), link("journal", i)), (T("The Amalfi Coast", "La Costiera Amalfitana"), None)],
                 T("From Forio, across the gulf", "Da Forio, attraverso il Golfo"), T("The Amalfi Coast, <i>from the water</i>", "La Costiera Amalfitana, <i>dal mare</i>"),
                 T("[Two or three lines on why the coast is worth the crossing, in Almar’s voice]", "[Due o tre righe su perché la costiera vale la traversata, con la voce di Almar]"),
                 [("po", "Positano"), ("am", "Amalfi"), ("p2", T("from the water", "dal mare"))])
    body += (f'<section class="sec"><div class="wrap"><div class="lh"><h2 class="h2">{T("The stops of a typical day", "Le tappe di una giornata tipo")}</h2>'
             f'<p class="small">{T("The order follows the sea.", "L’ordine lo decide il mare.")}</p></div><div class="legs">{cards}</div></div></section>')
    body += onmenu(i, [("amalfi-and-positano", T("Amalfi and Positano", "Amalfi e Positano"), T("08:30–17:30 · ashore at Positano or Amalfi · boarding at Marina di Forio or your hotel’s jetty", "08:30–17:30 · a terra a Positano o Amalfi · imbarco a Marina di Forio o al molo del tuo hotel"))])
    body += qa([(T("What if the sea is rough on the day?", "E se quel giorno il mare è mosso?"), T("If the weather doesn’t allow the trip, we let you know within 24 hours of departure, before you pay the balance, and either move the trip to another date, subject to availability, or refund you.", "Se il meteo non permette l’uscita, ti avvisiamo entro le 24 ore prima della partenza, prima del saldo, e ripianifichiamo l’uscita, salvo disponibilità, oppure ti rimborsiamo.")),
                (T("And lunch?", "E il pranzo?"), T("You choose: lunch on board, at €200 per boat, or a stop at a restaurant on the route, where the bill is paid by guests. You pick the table, or we suggest one.", "Scegli tu: pranzo a bordo, a 200 € a barca, oppure una sosta in un ristorante lungo il percorso, con il conto a carico degli ospiti. Il tavolo lo scegli tu, o te lo suggeriamo noi.")),
                (T("Can we change the route?", "Si può cambiare il percorso?"), T("Where to land is yours to choose. [Other detours: how they work and whether they cost extra, to confirm]", "Dove sbarcare lo scegli tu. [Altre deviazioni: come funzionano e se hanno un costo, da confermare]"))],
               T("Questions about <i>this trip</i>", "Domande su <i>questa uscita</i>"))
    return shell(i, "amalfi", T("The Amalfi Coast", "La Costiera Amalfitana"), T("The Amalfi Coast by private boat from Ischia: Positano, Amalfi and the Furore fjord.", "La Costiera Amalfitana in barca privata da Ischia: Positano, Amalfi e il fiordo di Furore."), body)

def cup(i):
    T = lambda en, it: (en, it)[i]
    cal = [(T("22–23 May 2027", "22–23 maggio 2027"), T("Louis Vuitton Cup · opening fleet races", "Louis Vuitton Cup · regate di flotta d’apertura")),
           (T("26 May – 11 June", "26 maggio – 11 giugno"), T("Louis Vuitton Cup · three round robins, the challengers race each other", "Louis Vuitton Cup · tre round robin tra gli sfidanti")),
           (T("16–20 June", "16–20 giugno"), T("Louis Vuitton Cup · semifinals", "Louis Vuitton Cup · semifinali")),
           (T("From 26 June", "Dal 26 giugno"), T("Louis Vuitton Cup · final, first to seven wins", "Louis Vuitton Cup · finale, vince chi arriva a sette")),
           (T("From 10 July", "Dal 10 luglio"), T("The America’s Cup Match · Emirates Team New Zealand against the winning challenger, first to seven", "L’America’s Cup Match · Emirates Team New Zealand contro lo sfidante vincitore, vince chi arriva a sette"))]
    ways = [(T("From the water", "Dal mare"), T("A race day aboard the Aprea, from Marina di Forio or your hotel’s jetty to the spectator area and back. [Day rate and crossing time, to confirm]", "Una giornata di regata a bordo dell’Aprea, da Marina di Forio o dal molo del tuo hotel fino all’area spettatori, e ritorno. [Tariffa e tempi di traversata, da confermare]")),
            (T("From land", "Da terra"), T("A private transfer to Naples and back, to follow the races from the waterfront and the Race Village.", "Un transfer privato per Napoli e ritorno, per seguire le regate dal lungomare e dal Race Village.")),
            (T("Stay on Ischia", "Soggiorno a Ischia"), T("On request we also arrange your hotel on Ischia and the transfers, so the island is your base for the Cup.", "Su richiesta organizziamo anche l’hotel a Ischia e i transfer, così l’isola diventa la tua base per la Coppa."))]
    w = "".join(f'<article class="way"><span class="num">{n}</span><h3 class="h3">{a}</h3><p>{b}</p></article>' for n, (a, b) in zip(["I", "II", "III"], ways))
    body = intro(i, [("America’s Cup", None)], T("Naples 2027", "Napoli 2027"), "America’s Cup, <i>Napoli 2027</i>",
                 T("For the first time the America’s Cup is sailed in Italy: the 38th edition, in the Gulf of Naples, from May to July 2027. From Forio, the race course is just across the gulf.",
                   "Per la prima volta l’America’s Cup si corre in Italia: la 38ª edizione, nel Golfo di Napoli, da maggio a luglio 2027. Da Forio, il campo di regata è dall’altra parte del Golfo."),
                 [], '<svg class="intro-gulf" id="gulf-intro" aria-hidden="true"></svg>')
    body += two(T("The event", "L’evento"), T("The oldest trophy <i>in international sport</i>", "Il trofeo più antico <i>dello sport internazionale</i>"), [
        T("The boats are AC75s: foiling monohulls that lift out of the water on their foils. The challengers first race each other in the Louis Vuitton Cup; the winner then meets the holder, Emirates Team New Zealand, in the Match.",
          "Le barche sono AC75: monoscafi che volano sull’acqua sui foil. Prima gli sfidanti si affrontano nella Louis Vuitton Cup; chi vince sfida il detentore, Emirates Team New Zealand, nel Match."),
        T("The challengers come from Great Britain, Italy with Luna Rossa, France, Switzerland with Alinghi, the United States and Australia. The races are sailed off the Naples waterfront, below Vesuvius.",
          "Gli sfidanti arrivano da Gran Bretagna, Italia con Luna Rossa, Francia, Svizzera con Alinghi, Stati Uniti e Australia. Si regata davanti al lungomare di Napoli, sotto il Vesuvio.")])
    body += (f'<section class="sec tint"><div class="wrap two-col"><div class="lh"><p class="kick">{T("Calendar", "Calendario")}</p><h2 class="h2">{T("The <i>dates</i>", "Le <i>date</i>")}</h2>'
             f'<p class="small">{T("The last race days depend on results and weather. Official calendar on americascup.com.", "Gli ultimi giorni di regata dipendono dai risultati e dal meteo. Calendario ufficiale su americascup.com.")}</p></div>'
             f'<div class="rh">{ledger(cal, "dates")}</div></div></section>')
    body += (f'<section class="sec"><div class="wrap"><div class="lh"><p class="kick">{T("With us", "Con noi")}</p><h2 class="h2">{T("Watch it <i>with us</i>", "Guardala <i>con noi</i>")}</h2>'
             f'<p class="lede-s">{T("Tell us which day you’d like and how many of you. We plan the rest around the race programme.", "Dicci che giorno vorresti e quanti siete. Il resto lo organizziamo intorno al programma delle regate.")}</p></div>'
             f'<div class="ways">{w}</div><p class="small fine-note">{T("At the September 2026 preliminary regattas in Naples, boats watching from the water had to register in advance with the organisers’ Watch on Water system and keep to the spectator zones. [2027 rules, to confirm]", "Alle regate preliminari di settembre 2026 a Napoli, le barche che seguivano dal mare dovevano registrarsi prima con il sistema Watch on Water degli organizzatori e restare nelle zone riservate agli spettatori. [Regole 2027, da confermare]")}</p></div></section>')
    body += cta(i, T("Plan your <i>race day</i>", "Organizza la tua <i>giornata di regata</i>"), T("WhatsApp [number]", "WhatsApp [numero]"))
    return shell(i, "cup", "America’s Cup", T("The 38th America’s Cup in the Gulf of Naples, 2027: watch it from the water or from land, with Almar from Ischia.", "La 38ª America’s Cup nel Golfo di Napoli, 2027: guardala dal mare o da terra, con Almar da Ischia."), body)

def about(i):
    T = lambda en, it: (en, it)[i]
    body = intro(i, [(T("About", "Chi siamo"), None)], "Marina di Forio · Ischia", T("Local, <i>by local</i>", "Local, <i>by local</i>"),
                 T("Almar is a boat company based in Marina di Forio, on the west side of Ischia.", "Almar è una società di barche con base a Marina di Forio, sul lato ovest di Ischia."),
                 [("su", "Forio"), ("pl", T("the platform", "la plancetta")), ("he", T("the helm", "il timone"))])
    body += two(T("Why Forio", "Perché Forio"), T("Forio <i>faces west</i>", "Forio <i>guarda a ovest</i>"), [
        T("The sunset happens on this side of the island, and so does the quiet stretch of coast the full day is built around.", "Il tramonto si vede da questo lato dell’isola, e da qui parte anche il tratto di costa tranquillo su cui è costruita la giornata intera."),
        T('<span class="ph-note">[Who is behind Almar, why boats, why Forio: two short paragraphs, written together]</span>', '<span class="ph-note">[Chi c’è dietro Almar, perché le barche, perché Forio: due paragrafi brevi, da scrivere insieme]</span>')])
    crew = [(T("[Portrait · skipper at the helm]", "[Ritratto · lo skipper al timone]"), T("[Skipper’s name]", "[Nome dello skipper]"), T("Skipper · speaks [languages]", "Skipper · parla [lingue]")),
            (T("[Portrait · crew]", "[Ritratto · equipaggio]"), T("[Name]", "[Nome]"), T("[Role] · speaks [languages]", "[Ruolo] · parla [lingue]"))]
    c = "".join(f'<figure class="crew"><div class="wp-empty">{a}</div><figcaption><span class="h3">{b}</span><span class="small">{d}</span></figcaption></figure>' for a, b, d in crew)
    body += f'<section class="sec tint"><div class="wrap"><div class="lh"><p class="kick">{T("On board", "A bordo")}</p><h2 class="h2">{T("Who you’ll <i>sail with</i>", "Con chi <i>navighi</i>")}</h2></div><div class="crew-row">{c}</div></div></section>'
    body += (f'<section class="sec"><div class="wrap facts3">'
             f'<div><p class="kick">For dreamers</p><p class="ph-note">{T("[What “for dreamers” means for Almar: one paragraph, in your words]", "[Cosa vuol dire “for dreamers” per Almar: un paragrafo, con parole tue]")}</p></div>'
             f'<div><p class="kick">{T("Licences and insurance", "Licenze e assicurazioni")}</p><p class="ph-note">{T("[Authorisations for hire and passenger transport, insurance cover, to confirm]", "[Autorizzazioni per noleggio e trasporto passeggeri, coperture assicurative, da confermare]")}</p></div>'
             f'<div><p class="kick">{T("Where to find us", "Dove trovarci")}</p><p>Marina di Forio, Ischia · <span class="ph-note">{T("[pier or berth, to confirm]", "[pontile o posto barca, da confermare]")}</span></p></div></div></section>')
    return shell(i, "about", T("About", "Chi siamo"), T("Almar is a boat company based in Marina di Forio, on the west side of Ischia.", "Almar è una società di barche con base a Marina di Forio, sul lato ovest di Ischia."), body)

def faq(i):
    T = lambda en, it: (en, it)[i]
    E = link("experiences", i)
    items = [
        (T("How long does it last?", "Quanto dura?"), T(f"It depends on the trip: 3 hours for the sunset, 3½ for the half day, 7 for the full day around Ischia, 9 for Capri and for Amalfi and Positano. [Ischia and Procida, Sorrento: to confirm] Every time is on the <a href=\"{E}\">sea menu</a>.", f"Dipende dall’uscita: 3 ore il tramonto, 3 ore e mezza la mezza giornata, 7 ore la giornata intera intorno a Ischia, 9 ore Capri e Amalfi e Positano. [Ischia e Procida, Sorrento: da confermare] Tutti gli orari sono nella <a href=\"{E}\">carta del mare</a>.")),
        (T("How many swim stops?", "Quante soste bagno si fanno?"), T("Four on the full day, two on the half day. [Other trips: to confirm]", "Quattro nella giornata intera, due nella mezza giornata. [Altre uscite: da confermare]")),
        (T("Are food and drinks included?", "Cibo e bevande sono compresi?"), T("Water, soft drinks, ice and an aperitivo are always on board. On every full day you choose how to have lunch: on board, at €200 per boat, or at a restaurant on the route, where the bill is paid by guests. Lunch on board is always fish, with the fresh catch of the day; there is also a small wine cellar on board for whatever guests ask for.", "Acqua, bibite, ghiaccio e un aperitivo ci sono sempre a bordo. In ogni giornata intera scegli tu come pranzare: a bordo, a 200 € a barca, oppure in un ristorante lungo il percorso, con il conto a carico degli ospiti. Il pranzo a bordo è sempre a base di pesce, con il pescato fresco del giorno; a bordo c’è anche una cantinetta per le richieste degli ospiti.")),
        (T("Can you pick us up at our hotel?", "Potete venirci a prendere in hotel?"), T("Yes. Every trip and every transfer starts from Marina di Forio or from your hotel’s private jetty, and brings you back to the same place.", "Sì. Ogni uscita e ogni transfer parte da Marina di Forio o dal molo privato del tuo hotel, e ti riporta nello stesso punto.")),
        (T("What happens if the weather is bad?", "Cosa succede se il tempo è brutto?"), T("If the weather doesn’t allow the trip, we let you know within 24 hours of departure, before you pay the balance, and either move the trip to another date, subject to availability, or refund you.", "Se il meteo non permette l’uscita, ti avvisiamo entro le 24 ore prima della partenza, prima del saldo, e ripianifichiamo l’uscita, salvo disponibilità, oppure ti rimborsiamo.")),
        (T("How do I pay?", "Come si paga?"), T("30% deposit when the booking is confirmed, the balance 24 hours before departure.", "Acconto del 30% alla conferma della prenotazione, saldo 24 ore prima della partenza.")),
        (T("Are beach towels included?", "Il telo mare è compreso?"), T("Yes, one for every guest, on every boat day.", "Sì, uno per ogni ospite, in ogni giornata in barca.")),
        (T("Can we change the route?", "Si può fare una deviazione dal percorso?"), T(f"[Detours on request: how they work and whether they cost extra, to confirm]. For a different day altogether, there is <a href=\"{xp('your-own-day', i)}\">Your own day</a>.", f"[Deviazioni su richiesta: come funzionano e se hanno un costo, da confermare]. Per una giornata del tutto diversa c’è <a href=\"{xp('your-own-day', i)}\">La tua giornata</a>.")),
        (T("Does the crew speak English?", "L’equipaggio parla inglese?"), T("[Languages spoken on board: to confirm]", "[Lingue parlate a bordo: da confermare]")),
    ]
    body = intro(i, [(T("Questions", "Domande"), None)], T("Before you ask", "Prima di chiedere"), T("Before <i>you ask</i>", "Prima <i>di chiedere</i>"),
                 T("Not here? Write to us and the skipper answers.", "Non trovi la risposta? Scrivici e ti risponde lo skipper."), [])
    body += qa(items, T("Questions <i>and answers</i>", "Domande <i>e risposte</i>"))
    body += cta(i, T("Still a <i>question?</i>", "Ancora una <i>domanda?</i>"), T("WhatsApp [number]", "WhatsApp [numero]"))
    return shell(i, "faq", T("Questions", "Domande"), T("How long a day lasts, lunch, pick-up from your hotel, weather and payment.", "Quanto dura una giornata, il pranzo, l’imbarco in hotel, il meteo e i pagamenti."), body)

def partners(i):
    T = lambda en, it: (en, it)[i]
    steps = [(T("Message the partner line", "Scrivi alla linea partner"), T("Date, number of guests and the trip from the menu, or what they have in mind. We pick guests up at your hotel’s private jetty or at Marina di Forio.", "Data, numero di ospiti e l’uscita della carta, oppure cosa hanno in mente. Andiamo a prendere gli ospiti al molo privato del tuo hotel o a Marina di Forio.")),
             (T("We confirm availability and price", "Confermiamo disponibilità e prezzo"), T("[How fast we reply, to confirm]", "[In quanto tempo rispondiamo, da confermare]")),
             (T("The guest is booked", "L’ospite è prenotato"), T("[Payment and confirmation: who pays, how, what the guest receives, to confirm]", "[Pagamento e conferma: chi paga, come, cosa riceve l’ospite, da confermare]"))]
    s = "".join(f'<article class="way"><span class="num">{n}</span><h3 class="h3">{a}</h3><p>{b}</p></article>' for n, (a, b) in zip(["I", "II", "III"], steps))
    rows = [(T("The menu, to print", "La carta da stampare"), T("Every trip with times, what’s included and prices, on one sheet for the concierge desk. [PDF, EN · IT, once prices are confirmed]", "Tutte le uscite con orari, cosa è incluso e prezzi, su un solo foglio per il banco del concierge. [PDF, EN · IT, quando i prezzi saranno confermati]")),
            (T("Terms for partners", "Condizioni per i partner"), T("[Commission or net rates, invoicing, to confirm]", "[Commissione o tariffe nette, fatturazione, da confermare]")),
            (T("Also bookable on", "Prenotabile anche su"), T("[GetYourGuide · Viator, links once the listings are live]", "[GetYourGuide · Viator, link quando le schede saranno online]")),
            (T("Partner line", "Linea partner"), T("WhatsApp [number] · [partners@ email on the domain]", "WhatsApp [numero] · [email partner sul dominio]"))]
    body = intro(i, [(T("Concierge &amp; partners", "Concierge e partner"), None)], T("For hotels and concierges", "Per hotel e concierge"),
                 T("For concierges <i>and partners</i>", "Per concierge <i>e partner</i>"),
                 T("Booking a day on the water for a guest? Here is how it works with us.", "Prenoti una giornata in mare per un ospite? Ecco come funziona con noi."), [])
    body += f'<section class="sec"><div class="wrap"><div class="lh"><p class="kick">{T("Booking for a guest", "Prenotare per un ospite")}</p><h2 class="h2">{T("Three <i>steps</i>", "Tre <i>passaggi</i>")}</h2></div><div class="ways">{s}</div></div></section>'
    body += f'<section class="sec tint"><div class="wrap two-col"><div class="lh"><p class="kick">{T("For the desk", "Per il banco")}</p><h2 class="h2">{T("Terms <i>and materials</i>", "Condizioni <i>e materiali</i>")}</h2></div><div class="rh">{ledger(rows)}</div></div></section>'
    body += cta(i, T("Write to the <i>partner line</i>", "Scrivi alla <i>linea partner</i>"), T("WhatsApp [number]", "WhatsApp [numero]"), link("experiences", i), T("The sea menu", "La carta del mare"))
    return shell(i, "partners", T("Concierge &amp; partners", "Concierge e partner"), T("How hotels and concierges book a private boat day with Almar for their guests.", "Come hotel e concierge prenotano con Almar una giornata in barca per i loro ospiti."), body)

def experience(i):
    T = lambda en, it: (en, it)[i]
    body = (f'<div class="xpage">{crumb(i, [(T("Experiences", "Esperienze"), link("experiences", i)), ("<span id=crumbname>…</span>", None)])}'
            f'<figure class="xp-pc"><img id="band" class="xp-band" src="{M}{P["pl"]}" alt="{T("The bathing platform of the Aprea 36", "La plancetta bagno dell’Aprea 36")}"></figure>'
            f'<div class="xp" id="xp"><p class="state">{T("Loading the trip…", "Carico l’uscita…")}</p></div></div>')
    return shell(i, "experience", T("Experience", "Esperienza"), T("A private boat day from Marina di Forio, Ischia.", "Una giornata in barca privata da Marina di Forio, Ischia."),
                 body, '\n<script type="module" src="/js/experience.js?v=2"></script>')


def home(i):
    T = lambda en, it: (en, it)[i]
    X = lambda slug: xp(slug, i)
    def day(slug, h, p, k, alt, cap):
        return (f'<a class="day" href="{X(slug)}"><h3>{h}</h3><p>{p}</p>'
                f'<figure>{img(k, alt)}<figcaption>{cap}</figcaption></figure></a>')
    days = "".join([
        day("capri", "Capri", T("Open sea, the Faraglioni from below, three hours on the island while we wait offshore.", "Mare aperto, i Faraglioni dal basso, tre ore sull’isola mentre ti aspettiamo alla boa."), "ca", T("The Faraglioni off Capri", "I Faraglioni di Capri"), "Capri"),
        day("ischia-and-procida", "Procida", T("The coast of Ischia, then Procida’s little harbours from the water. In the evening, dinner at the Corricella.", "La costa di Ischia, poi i porticcioli di Procida visti dal mare. La sera, la cena alla Corricella."), "pr", "Marina Corricella, Procida", "Procida"),
        day("amalfi-and-positano", T("The Amalfi Coast", "La Costiera"), T("Moored off Positano, Amalfi ashore, the fjord of Furore on the way back.", "Positano alla boa, Amalfi a terra, il fiordo di Furore al ritorno."), "po", T("Positano from the water", "Positano dal mare"), T("Amalfi Coast", "Costiera")),
        day("the-sunset", T("The sunset", "Il tramonto"), T("A cove, while the sun goes down behind Punta Imperatore. About three hours.", "Una caletta, mentre il sole scende dietro Punta Imperatore. Circa tre ore."), "su", T("The sun pad on the bow of the Aprea 36", "Il prendisole a prua dell’Aprea 36"), T("Sunset", "Tramonto")),
    ])
    mosaic = "".join(f'<img class="m{n}" src="{M}{P[k]}" alt="{a}" loading="lazy">' for n, (k, a) in enumerate([
        ("he", T("The helm under the canopy", "Il timone sotto il tendalino")), ("ck", T("The cockpit under the canopy", "Il pozzetto sotto il tendalino")),
        ("so", T("The sofa at the stern", "Il divano a poppa")), ("cb", T("The cabin", "La cabina")), ("di", T("The dinette", "La dinette"))], 1))
    body = f"""<section class="hero">
<img src="{M}{P["pl"]}" alt="{T("The stern bathing platform of the Aprea 36, open sea ahead", "La plancetta di poppa dell’Aprea 36, davanti il mare aperto")}" fetchpriority="high">
<h1>{T("The Gulf of Naples,<br>from the sea", "Il Golfo di Napoli,<br>dal mare")}</h1>
<p class="where">Marina di Forio · Ischia</p>
</section>
<section class="intro">
<h2>{T("From Forio,<br>the west side of Ischia", "Da Forio,<br>il lato ovest di Ischia")}</h2>
<p>{T("Almar is a boat company based in Marina di Forio. Private days on a Fratelli Aprea, with our skipper on board: one party at a time, up to ten guests.", "Almar è una società di barche con base a Marina di Forio. Giornate private su un Fratelli Aprea, con il nostro skipper a bordo: un solo gruppo alla volta, fino a dieci ospiti.")}</p>
<p>{T("Forio faces west. The sunset happens on this side of the island, and so does the quiet stretch of coast the full day is built around.", "Forio guarda a ovest. Il tramonto si vede da questo lato dell’isola, e da qui parte il tratto di costa tranquillo su cui è costruita la giornata intera.")}</p>
<p class="word" aria-hidden="true">Almar</p>
</section>
<section class="split">
<div class="split-txt">
<h2>{T("Round<br>the island", "Il giro<br>dell’isola")}</h2>
<p class="lead">{T("We leave from Forio, on the island itself. No crossing before breakfast: the first hour of the day is already spent at the places you came for.", "Partiamo da Forio, sull’isola. Nessuna traversata all’alba: la prima ora è già nei posti per cui sei venuto.")}</p>
<p>{T("Punta Imperatore and its lighthouse. Sorgeto, where hot springs run into the sea. Sant’Angelo, the old fishing village. The Maronti, the island’s longest beach. The Castello Aragonese on its islet. The order changes with the wind: sea first, plan second.", "Punta Imperatore e il suo faro. Sorgeto, dove l’acqua termale sgorga in mare. Sant’Angelo, l’antico borgo di pescatori. I Maronti, la spiaggia più lunga dell’isola. Il Castello Aragonese sul suo isolotto. L’ordine cambia con il vento: prima il mare, poi il programma.")}</p>
<p class="meta">{T("09:00–16:00 · four swims · from €1,500 per boat", "09:00–16:00 · quattro bagni · da 1.500 € a barca")}</p>
<a class="link" href="{X("ischia-round-the-island")}">{T("Choose the date", "Scegli la data")}</a>
</div>
<figure class="split-img">{img("sa", T("Sant’Angelo from the water", "Sant’Angelo visto dal mare"))}</figure>
</section>
<section class="days">
<h2>{T("The other days", "Le altre giornate")}</h2>
<div class="days-row">{days}</div>
<a class="link center" href="{link("experiences", i)}">{T("All the days and prices", "Tutte le uscite e i prezzi")}</a>
</section>
<section class="split rev lunch">
<figure class="split-img">{img("tg", T("The table and galley below deck", "Il tavolo e la cucina sottocoperta"))}</figure>
<div class="split-txt">
<h2>{T("Lunch,<br>your way", "Il pranzo,<br>scegli tu")}</h2>
<p class="lead">{T("On board, at anchor: always fish, with the fresh catch of the day. Or ashore, at the table you choose, or one we suggest.", "A bordo, alla boa: sempre pesce, con il pescato fresco del giorno. Oppure a terra, al tavolo che scegli tu, o che ti suggeriamo noi.")}</p>
<p class="meta">{T("Lunch on board €200 per boat · ashore the bill is the guests’", "Pranzo a bordo 200 € a barca · a terra il conto è degli ospiti")}</p>
</div>
</section>
<section class="boat">
<div class="boat-head">
<h2>Fratelli Aprea,<br>Sorrento 36</h2>
<p>{T("Below deck, a cabin with a double berth, the galley and the dinette. Above, the canopy over the cockpit, the sun pad on the bow and the bathing platform with its ladder at the stern.", "Sottocoperta una cabina con letto matrimoniale, la cucina e la dinette. Sopra, il tendalino sul pozzetto, il prendisole a prua e la plancetta bagno con la scaletta a poppa.")}</p>
<a class="link" href="{link("fleet", i)}">{T("The boat", "La barca")}</a>
</div>
<div class="mosaic">{mosaic}</div>
</section>
<section class="close">
<h2>{T("Before you book", "Prima di prenotare")}</h2>
<p>{T("A 30% deposit confirms the day, the balance is due 24 hours before. If the sea says no, we tell you within 24 hours of departure, before the balance: we pick another date, subject to availability, or refund you.", "Un acconto del 30% conferma la giornata, il saldo è 24 ore prima. Se il mare non lo permette te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, o ti rimborsiamo.")}</p>
<div class="close-acts"><a class="btn" href="{link("experiences", i)}">{T("Book a day", "Prenota una giornata")}</a><span class="wa">WhatsApp {T("[number]", "[numero]")}</span></div>
</section>"""
    return shell(i, "home", T("The Gulf of Naples, from the sea", "Il Golfo di Napoli, dal mare"),
                 T("Private boat days from Marina di Forio, Ischia: round the island, Capri, Procida, the Amalfi Coast, the sunset.", "Giornate private in barca da Marina di Forio, Ischia: il giro dell’isola, Capri, Procida, la Costiera Amalfitana, il tramonto."), body)

def experiences(i):
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    import build_carta
    T = lambda en, it: (en, it)[i]
    return shell(i, "experiences", T("The sea menu", "La carta del mare"), T("Every private boat day from Marina di Forio, with times and prices.", "Tutte le giornate in barca private da Marina di Forio, con orari e prezzi."),
                 build_carta.menu_body(i), '\n<script type="module" src="/js/carta-menu.js?v=4"></script>')

RENAME = {"The boat, line by line": "On board", "La barca, riga per riga": "A bordo",
          "Who you’ll sail with": "On board", "Con chi navighi": "A bordo",
          "Three steps": "Booking for a guest", "Tre passaggi": "Prenotare per un ospite",
          "Terms and materials": "For the concierge desk", "Condizioni e materiali": "Per il banco del concierge"}

def clean(html, key):
    """House rules that keep the pages from reading as generated: no small label above a heading,
    no reflex italic in section headings, no closing band that repeats the footer's call to action,
    and no numbers on options that are not a sequence."""
    html = re.sub(r'<p class="kick">[^<]*</p>(<h2 class="h2">)', r"\1", html)
    html = re.sub(r'(<h2 class="h2">)(.*?)(</h2>)', lambda m: m[1] + re.sub(r"</?i>", "", m[2]) + m[3], html)
    html = re.sub(r'(<h1[^>]*>)(.*?)(</h1>)', lambda m: m[1] + re.sub(r"</?i>", "", m[2]) + m[3], html)
    for a, b in RENAME.items():
        html = html.replace(f'<h2 class="h2">{a}</h2>', f'<h2 class="h2">{b}</h2>')
    html = re.sub(r'<section class="sec closing">.*?</section>\n?', "", html, flags=re.S)
    if key == "cup":
        html = re.sub(r'<span class="num">[IVX]+</span>(<h3 class="h3">)', r"\1", html)
    if key == "faq":
        html = html.replace('<h2 class="h2">Questions and answers</h2>', "").replace('<h2 class="h2">Domande e risposte</h2>', "")
    return html

PAGES = {"home": home, "experiences": experiences, "fleet": fleet, "journal": journal, "ischia": ischia, "amalfi": amalfi, "cup": cup, "about": about,
         "faq": faq, "partners": partners, "experience": experience}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for key, fn in PAGES.items():
        for i in (0, 1):
            html = clean(fn(i), key)
            html = re.sub(r"<p class=kick>", '<p class="kick">', html)
            open(os.path.join(OUT, NAMES[key][i]), "w").write(html)
    print("ok", len(PAGES) * 2)
