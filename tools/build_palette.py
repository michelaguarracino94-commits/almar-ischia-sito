"""Three more previews from the azzurro pages, one per palette (ardesia, cipria, acqua),
Colours plus the Venice-style layout (venezia.css): alternating white/sky sections, text cards resting on photos, a drawing in every section. The same step runs online."""
import os, glob, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "site", "anteprima", "azzurro")
# 12 dicembre 2026: Michela keeps only acqua and navy; the other previews stay online as they are and are no longer rebuilt
PALETTES = ["acqua", "navy"]
V = "2"
V2 = "16"
V_ = "https://video.wixstatic.com/video/600071_"
def vid(i): return V_ + i + "/720p/mp4/file.mp4"
# opening video (video/apertura, HyperFrames, 15/12/2026): 14 s loop, Ischia - boat - Capri - boat - Positano - boat.
# Two files in Wix Media, served as uploaded (no Wix re-encoding): 1920x1080 for computers, 1080x1920 for phones held upright.
HERO_PC = V_ + "08201d86bbd94acdae5edd8af014644f/file"
HERO_TEL = V_ + "24c69c48836741f2aaff7b05f75358ba/file"
HERO_LABEL = {"it": "Il golfo dalla barca e dall’alto: Ischia, Capri, Positano e la Costiera", "en": "The Gulf from the boat and from above: Ischia, Capri, Positano and the Amalfi Coast"}
# 17/12/2026 (Lighthouse): the poster as a 1600 px WebP, 130 KB instead of 370 KB, and preloaded so it shows sooner on phones
HERO_POSTER = "https://static.wixstatic.com/media/600071_08201d86bbd94acdae5edd8af014644ff000.jpg/v1/fit/w_1600,h_1600,q_80/f.webp"
# the rotating title follows the shot on screen: [end of shot in seconds, word index in ROT] (0 = the Gulf of Naples)
HERO_JS = ('<script>(()=>{const r=document.querySelector(".rot"),v=document.querySelector(".hero-v");if(!v)return;'
           'if(matchMedia("(prefers-reduced-motion: reduce)").matches){v.removeAttribute("autoplay");v.pause();return}if(!r)return;'
           'const w=[...r.children],T=[[2.5,1],[4.5,0],[7,3],[9,0],[11.5,4],[99,0]];let k=-1;const f=()=>{const t=v.currentTime;let n=0;'
           'for(const[e,i]of T)if(t<e){n=i;break}if(n!==k){w.forEach((x,j)=>x.classList.toggle("on",j===n));k=n}requestAnimationFrame(f)};requestAnimationFrame(f)})();</script>')
HERO_IMG = re.compile(r'<img src="([^"]+)" alt="([^"]+)" fetchpriority="high">')
FONTS_OLD = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Jost:wght@300;400;500&display=swap">'
FONTS_NEW = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Figtree:wght@300..600&display=swap">'
             '\n<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=gambetta@400,500,401,501&display=swap">')
M_ = "https://static.wixstatic.com/media/600071_"
SWAPS = [  # photo fixes for the palette previews: no repeats on the same page, no low-resolution or vertical photos in wide bands
    (M_ + '1e09839c21c24aacb6ff6c811724af08~mv2.jpg" alt="il prendisole" fetchpriority', M_ + '8de8596c22e249acb96c30e1ce26ab89~mv2.jpeg" alt="Il timone sotto il tendalino" fetchpriority'),
    (M_ + '1e09839c21c24aacb6ff6c811724af08~mv2.jpg" alt="the sun pad" fetchpriority', M_ + '8de8596c22e249acb96c30e1ce26ab89~mv2.jpeg" alt="The helm under the canopy" fetchpriority'),
    (M_ + '557582cecb4a44388309e799884bf1c7~mv2.jpg" alt="La chiesa del Soccorso, Forio" fetchpriority', M_ + '0d5838a374234dc6a0ec09842c5f9e18~mv2.jpg" alt="La plancetta di poppa dell’Aprea 36, davanti il mare aperto" fetchpriority'),
    (M_ + '557582cecb4a44388309e799884bf1c7~mv2.jpg" alt="The Soccorso church, Forio" fetchpriority', M_ + '0d5838a374234dc6a0ec09842c5f9e18~mv2.jpg" alt="The stern bathing platform of the Aprea 36, open sea ahead" fetchpriority'),
    (M_ + '3388bed303fa416aafa6b4060a1e5069~mv2.jpg" alt="Amalfi" loading', M_ + 'd92c5eb306ad4883b9d58bb234516180~mv2.jpg" alt="Amalfi" loading'),  # vertical photos for the vertical cards
    (M_ + '44784a392bbf4ab897f13f7f06b7f471~mv2.jpg" alt="Positano" loading', M_ + '537e4c340eca4825b9718d64f55ac874~mv2.jpg" alt="Positano" loading'),
    (M_ + '537e4c340eca4825b9718d64f55ac874~mv2.jpg" alt="Positano" fetchpriority', M_ + '3388bed303fa416aafa6b4060a1e5069~mv2.jpg" alt="Amalfi" fetchpriority'),
    (M_ + '8c7c243211d5445080e2a785ff50b089~mv2.jpg" alt="Il Castello Aragonese, Ischia" loading="lazy" decoding="async"><figcaption', None),
]
SIZED = re.compile(r'(<img [^>]*?src="https://static\.wixstatic\.com/media/600071_[0-9a-f]{32}~mv2\.jpe?g)("[^>]*>)')
def sized(m):
    w = 2400 if "fetchpriority" in m.group(2) else 1400
    return m.group(1) + "/v1/fit/w_%d,h_%d,q_82/f.jpg" % (w, w) + m.group(2)
def photos(h, name):
    for a, b in SWAPS:
        if b and a in h: h = h.replace(a, b, 1)
    if name in ("esperienze.html", "experiences.html"):  # the castle is already on the destinations page
        alt = "Una casa sul mare, Ischia" if name == "esperienze.html" else "A house on the sea, Ischia"
        h = re.sub(r'600071_8c7c243211d5445080e2a785ff50b089~mv2\.jpg" alt="[^"]*"', '600071_142e72b574d848d2a743199d1c6c39cc~mv2.jpg" alt="' + alt + '"', h, count=1)
    h = re.sub(r'(poster="https://static\.wixstatic\.com/media/600071_[0-9a-f]{32}~mv2\.jpe?g)"', r'\1/v1/fit/w_1600,h_1600,q_80/f.jpg"', h)
    h = h.replace("uscita-azzurra.js?v=5", "uscita-azzurra.js?v=7")
    return SIZED.sub(sized, h)
# acqua and navy: fixes from the 12 December critique (no prices on the home page, one verb for booking)
FIXES = [
    (" · da 1.500 € a barca", ""), (" · from €1,500 per boat", ""),
    ("Pranzo a bordo 200 € a barca · a terra il conto è degli ospiti", "A bordo o a terra: i dettagli in ogni uscita"),
    ("Lunch on board €200 per boat · ashore the bill is the guests’", "On board or ashore: the details are on each outing"),
    (">Scegli la data<", ">Prenota questa giornata<"), (">Choose the date<", ">Book this day<"),
    ("Organizza la tua giornata", "Prenota una giornata"), ("Plan your day", "Book a day"),
    # 12 December text review (Michela's answers in the review doc)
    ("circa 18:00–21:00", "18:30–21:30"), ("about 18:00–21:00", "18:30–21:30"),
    (">Il lato ovest<", ">Il giro completo, due bagni<"), (">The west side<", ">The full round, two swims<"),
    ("il lato ovest dell’isola, due bagni", "il giro completo dell’isola, due bagni"),
    ("the west side of the island, two swims", "the full round of the island, two swims"),
    ("<div><dt>Lunghezza</dt><dd>[—]</dd></div><div><dt>Motori</dt><dd>[—]</dd></div><div><dt>Velocità di crociera</dt><dd>[—]</dd></div><div><dt>Bagno, doccia</dt><dd>[da confermare]</dd></div>",
     "<div><dt>Lunghezza</dt><dd>10,9 m (36 piedi)</dd></div>"),
    ("<div><dt>Length</dt><dd>[—]</dd></div><div><dt>Engines</dt><dd>[—]</dd></div><div><dt>Cruising speed</dt><dd>[—]</dd></div><div><dt>Toilet, shower</dt><dd>[to confirm]</dd></div>",
     "<div><dt>Length</dt><dd>10.9 m (36 ft)</dd></div>"),
    ('<p class="ph-note">[Due o tre righe su com’è passarci una giornata, scritte a partire dalla barca vera, non dalla scheda tecnica]</p>',
     '<p class="lead">Un gozzo sorrentino fatto per stare in mare tutto il giorno: l’ombra del tendalino sul pozzetto, il prendisole a prua e la plancetta per scendere in acqua direttamente da poppa.</p>'),
    ('<p class="ph-note">[Two or three lines on what a day on board is like, written from the real boat, not from a spec sheet]</p>',
     '<p class="lead">A Sorrento gozzo built for whole days at sea: shade under the canopy in the cockpit, the sun pad at the bow, and the bathing platform to slip into the water straight from the stern.</p>'),
    ('<div><p class="kick">For dreamers</p><p class="ph-note">[Cosa vuol dire “for dreamers” per Almar: un paragrafo, con parole tue]</p></div>', ""),
    ('<div><p class="kick">For dreamers</p><p class="ph-note">[What “for dreamers” means for Almar: one paragraph, in your words]</p></div>', ""),
    ("parla [lingue]", "parla italiano e inglese"), ("speaks [languages]", "speaks Italian and English"),
    ("[Lingue parlate a bordo: da confermare]", "Sì: a bordo si parla italiano e inglese."),
    ("[Languages spoken on board: to confirm]", "Yes: we speak Italian and English on board."),
    ('<p class="foot-word">Almar</p>', '<p class="foot-word">Almar</p>\n<p class="foot-sea">Can’t wait to <i>sea</i> you</p>'),
    ("/js/experience.js?v=2", "/js/experience-uscita.js?v=7"),
]
DRAW = {"about.html": "conchiglietta", "chi-siamo.html": "conchiglietta", "domande.html": "ostrica", "faq.html": "ostrica",
        "partner.html": "anemone", "partners.html": "anemone", "flotta.html": "salvagente", "fleet.html": "salvagente"}
WALL_JS = ('<script>document.querySelectorAll(".wall").forEach(w=>{const ps=[...w.querySelectorAll(":scope>.wp")],n=ps.length,'
           'per=innerWidth<700?2:(n==4?4:3);ps.forEach((p,k)=>{if(k%per==per-1&&k<n-1)p.after(Object.assign(document.createElement("i"),{className:"wall-br"}));'
           'const i=p.querySelector("img"),f=()=>{const r=i.naturalWidth/i.naturalHeight;p.style.flex=r.toFixed(3)+" 1 0";p.style.maxWidth=Math.round(r*(innerWidth<700?240:380))+"px"};'
           'i.complete&&i.naturalWidth?f():i.addEventListener("load",f)})})</script>')

# 12 December: the home boat mosaic shows only the outside of the boat (Almar's own shoot)
BOAT_OUT = [("m1", "600071_5c93f7542c5c4aa78c8d85bb2f39f8ba~mv2.jpg", "Il prendisole a prua e il tendalino", "The bow sun pad and the canopy"),
            ("m2", "600071_d0e570f02259452b97574cc94e7cc699~mv2.jpg", "Il tricolore a poppa e la scia", "The Italian flag at the stern and the wake"),
            ("m3", "600071_619adfc6cd55423baeca7241f4f59b0a~mv2.jpg", "La prua verso la costa", "The bow towards the coast"),
            ("m4", "600071_dcc8c13757f0451181bdab0a6b66ce40~mv2.jpg", "La fiancata con la scritta Fratelli Aprea", "The side with the Fratelli Aprea name"),
            ("m5", "600071_829aeea2bcc84096a19769e3077a2976~mv2.jpeg", "Il camminamento laterale", "The side deck")]
def boat_mosaic(lang):
    return '<div class="mosaic">' + "".join(
        '<img class="%s" src="https://static.wixstatic.com/media/%s/v1/fit/w_1400,h_1400,q_82/f.jpg" alt="%s" loading="lazy">' % (c, i, it if lang == "it" else en)
        for c, i, it, en in BOAT_OUT) + "</div>"

# 12 December, new direction: no prices, no calendar; a request form; Instagram in the footer; multi-day charter for partners;
# a rotating destination in the home title (inspired by sorrentoserenitycharter.com)
IG_SVG = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
          '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>')
ROT = {"it": ("Il Golfo di Napoli, dal mare", ["Il Golfo di Napoli", "Ischia", "Procida", "Capri", "la Costiera", "Ventotene"], "dal mare"),
       "en": ("The Gulf of Naples, from the sea", ["The Gulf of Naples", "Ischia", "Procida", "Capri", "the Amalfi Coast", "Ventotene"], "from the sea")}
ROT_JS = ""  # the title now follows the video: see HERO_JS
MULTI = {
    "it": '<section class="sec multi"><div class="wrap two-col"><div class="lh"><h2 class="h2">Più giorni, la barca resta con voi</h2></div><div class="rh">'
          '<p class="lead">La barca si può noleggiare anche per più giorni. Gli ospiti soggiornano in hotel nella destinazione che preferiscono, e la barca resta al porto, a loro piena disposizione per tutta la durata del soggiorno.</p>'
          '<p>Per date, destinazione e numero di ospiti scrivi alla linea partner: la proposta la costruiamo insieme.</p></div></div></section>',
    "en": '<section class="sec multi"><div class="wrap two-col"><div class="lh"><h2 class="h2">Several days, the boat stays with you</h2></div><div class="rh">'
          '<p class="lead">The boat can also be chartered for several days. Guests stay at a hotel in the destination of their choice, and the boat waits in port, entirely at their disposal for the whole stay.</p>'
          '<p>For dates, destination and number of guests, write to the partner line and we’ll put the proposal together with you.</p></div></div></section>'}
REQ = {"it": '<section class="cm-req" id="richiesta"><h2>Richiedi la tua giornata</h2><p class="cm-req-p">Scegli l’uscita della carta o scrivici cosa hai in mente, con la data e quanti siete. Ti rispondiamo noi per confermare.</p><div data-richiesta></div></section>',
       "en": '<section class="cm-req" id="richiesta"><h2>Request your day</h2><p class="cm-req-p">Pick an outing from the menu or tell us what you have in mind, with the date and how many you are. We reply to confirm.</p><div data-richiesta></div></section>'}

# 12 December, second round: Instagram profile preview on the home (drawings as highlight covers) and
# «Sempre a bordo» on the experiences page (what every outing includes)
IG_PH = ["600071_f19874adaf8d41bbb50abd360c13e9f4", "600071_5c93f7542c5c4aa78c8d85bb2f39f8ba", "600071_b168e3354b034906acdd7d9b87656453",
         "600071_d0e570f02259452b97574cc94e7cc699", "600071_557582cecb4a44388309e799884bf1c7", "600071_619adfc6cd55423baeca7241f4f59b0a"]
IG_HL = [("spirale", "Ischia", "Ischia", "ischia-round-the-island"), ("onde", "Procida", "Procida", "ischia-and-procida"),
         ("conchiglia", "Capri", "Capri", "capri"), ("limoni", "Costiera", "Amalfi", "amalfi-and-positano"),
         ("sole", "Tramonto", "Sunset", "the-sunset"), ("salvagente", "La barca", "The boat", None),
         ("telo", "A bordo", "On board", None), ("ostrica", "Domande", "FAQ", None)]
def igp(lang):
    it = lang == "it"
    pg = {"La barca": "flotta.html", "The boat": "fleet.html", "A bordo": "esperienze.html#a-bordo", "On board": "experiences.html#a-bordo",
          "Domande": "domande.html", "FAQ": "faq.html"}
    hl = "".join('<li><a href="%s"><span class="igp-ring"><i class="segno %s" aria-hidden="true"></i></span><span class="igp-hl-t">%s</span></a></li>' % (
        (("esperienza.html" if it else "experience.html") + "?slug=" + sl) if sl else pg[i if it else e], seg, i if it else e) for seg, i, e, sl in IG_HL)
    grid = "".join('<a href="https://www.instagram.com/almar.ischia/" class="igp-post" target="_blank" rel="noopener" aria-label="%s"><img src="https://static.wixstatic.com/media/%s~mv2.jpg/v1/fill/w_420,h_420,q_80/p.jpg" alt="" loading="lazy" decoding="async"></a>' % ("Almar su Instagram" if it else "Almar on Instagram", p) for p in IG_PH)
    return ('<section class="igp" aria-label="Instagram"><div class="igp-in">'
            '<p class="label igp-k">Instagram</p><h2 class="igp-h">%s</h2>'
            '<div class="igp-card"><div class="igp-head"><span class="igp-av"><i class="segno sole" aria-hidden="true"></i></span>'
            '<div class="igp-id"><p class="igp-handle">almar.ischia</p><p class="igp-name">Almar Ischia</p>'
            '<p class="igp-bio">Transfer &amp; sea experiences · Marina di Forio, Ischia<br>Can’t wait to <i>sea</i> you</p></div>'
            '<a class="btn btn-solid igp-follow" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener">%s</a></div>'
            '<ul class="igp-hl">%s</ul><div class="igp-grid">%s</div></div></div></section>') % (
            "Il diario di bordo" if it else "The logbook", "Segui" if it else "Follow", hl, grid)
ALWAYS = {
  "it": ("Sempre a bordo", "In ogni uscita, compreso nel prezzo.",
         [("barca", "Skipper ed equipaggio"), ("onde", "Carburante e ormeggi"), ("telo", "Teli mare per ogni ospite"), ("limone", "Acqua, bibite e ghiaccio"),
          ("uva", "Un aperitivo"), ("conchiglia", "Attrezzatura da snorkeling"), ("salvagente", "Assicurazione e diritti portuali")],
         "Il pranzo lo scegli tu: a bordo, a prezzo fisso, o in un ristorante lungo il percorso."),
  "en": ("Always on board", "On every outing, included in the price.",
         [("barca", "Skipper and crew"), ("onde", "Fuel and moorings"), ("telo", "Beach towels for every guest"), ("limone", "Water, soft drinks and ice"),
          ("uva", "An aperitivo"), ("conchiglia", "Snorkelling gear"), ("salvagente", "Insurance and harbour dues")],
         "Lunch is your choice: on board, at a fixed price, or at a restaurant on the route.")}
def always(lang):
    t, sub, items, note = ALWAYS[lang]
    return ('<section class="cm-always" id="a-bordo"><h2>%s</h2><p class="cm-req-p">%s</p><ul class="incl-band">%s</ul><p class="cm-always-n">%s</p></section>' % (
        t, sub, "".join('<li><i class="segno %s" aria-hidden="true"></i><span>%s</span></li>' % (a, b) for a, b in items), note))

# 12 December, footer: no site links; the Instagram address and the usual legal details instead
LEGAL = {"it": '<div class="foot-legal"><p>Marina di Forio, Ischia</p><p>[Ragione sociale] · Sede legale [indirizzo] · P. IVA [numero] · REA [numero]</p><p><a href="#">Privacy policy</a> · <a href="#">Cookie policy</a> · © Almar Ischia</p></div>',
         "en": '<div class="foot-legal"><p>Marina di Forio, Ischia</p><p>[Company name] · Registered office [address] · VAT no. [number] · REA [number]</p><p><a href="#">Privacy policy</a> · <a href="#">Cookie policy</a> · © Almar Ischia</p></div>'}
def footer_legal(h, lang):
    h = re.sub(r'<p class="foot-k">.*?</nav>\s*<p class="small">Marina di Forio, Ischia</p>', lambda m: LEGAL[lang], h, count=1, flags=re.S)
    return h.replace('</svg></a>\n', '</svg><span>@almar.ischia</span></a>\n', 1) if 'class="foot-ig"' in h else h

# 12 December, after the impeccable check: one weather sentence everywhere, boarding across the whole Gulf
W_IT = "Se il mare non lo permette, te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo."
W_EN = "If the sea doesn’t allow it, we tell you within 24 hours of departure, before the balance: we move the day to another date, subject to availability, or refund you."
ROUND3 = [
    ("Se il mare non lo permette te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, o ti rimborsiamo.", W_IT),
    ("Se il mare non lo permette te lo diciamo almeno 24 ore prima: scegliamo un’altra data o ti rimborsiamo.", W_IT),
    ("Se il meteo non permette l’uscita, ti avvisiamo entro le 24 ore prima della partenza, prima del saldo, e ripianifichiamo l’uscita, salvo disponibilità, oppure ti rimborsiamo.", W_IT),
    ("If the sea says no, we tell you within 24 hours of departure, before the balance: we pick another date, subject to availability, or refund you.", W_EN),
    ("If the sea says no, we tell you at least 24 hours ahead: we pick another date or refund you.", W_EN),
    ("If the weather doesn’t allow the trip, we let you know within 24 hours of departure, before you pay the balance, and either move the trip to another date, subject to availability, or refund you.", W_EN),
    ("Sì. Ogni uscita e ogni transfer parte da Marina di Forio o dal molo privato del tuo hotel, e ti riporta nello stesso punto.",
     "Sì. Ogni uscita e ogni transfer parte da Marina di Forio o dal molo del tuo hotel, e ti riporta nello stesso punto: a Ischia e in tutto il Golfo, da Procida a Capri, Sorrento, Positano e Amalfi. [Tempi e condizioni per gli hotel fuori Ischia, da confermare]"),
    ("Yes. Every trip and every transfer starts from Marina di Forio or from your hotel’s private jetty, and brings you back to the same place.",
     "Yes. Every trip and every transfer starts from Marina di Forio or from your hotel’s jetty, and brings you back to the same place: on Ischia and across the Gulf, from Procida to Capri, Sorrento, Positano and Amalfi. [Times and terms for hotels outside Ischia, to confirm]"),
    ("Andiamo a prendere gli ospiti al molo privato del tuo hotel o a Marina di Forio.", "Andiamo a prendere gli ospiti al molo del tuo hotel, a Ischia e in tutto il Golfo, o a Marina di Forio."),
    ("We pick guests up at your hotel’s private jetty or at Marina di Forio.", "We pick guests up at your hotel’s jetty, on Ischia and across the Gulf, or at Marina di Forio."),
    ("imbarco a Marina di Forio o al molo del tuo hotel", "imbarco a Marina di Forio o al molo del tuo hotel, anche nel Golfo"),
    ("boarding at Marina di Forio or your hotel’s jetty", "boarding at Marina di Forio or your hotel’s jetty, anywhere in the Gulf"),
    ('<p class="cm-always-n">Il pranzo lo scegli tu:', '<p class="cm-always-n">Imbarco a Marina di Forio o al molo del tuo hotel, a Ischia e in tutto il Golfo. Il pranzo lo scegli tu:'),
    ("<p>Sottocoperta una cabina con letto matrimoniale, la cucina e la dinette.", "<p>Fino a 10 ospiti, un solo gruppo alla volta. Sottocoperta una cabina con letto matrimoniale, la cucina e la dinette."),
    ("<p>Below deck, a cabin with a double berth, the galley and the dinette.", "<p>Up to 10 guests, one party at a time. Below deck, a cabin with a double berth, the galley and the dinette."),
    ("Skipper a bordo, un solo gruppo alla volta.</p>", "Skipper a bordo, un solo gruppo alla volta, fino a 10 persone.</p>"),
    ("Skipper on board, one group at a time.</p>", "Skipper on board, one group at a time, up to 10 people.</p>"),
    ('<p class="cm-always-n">Lunch is your choice:', '<p class="cm-always-n">Boarding at Marina di Forio or at your hotel’s jetty, on Ischia and across the Gulf. Lunch is your choice:'),
]
def new_direction(h, name):
    it = re.search(r'<html lang="it"', h) is not None
    lang = "it" if it else "en"
    h = h.replace('<span class="cm-t">200 a barca</span>', '<span class="cm-t">a prezzo fisso</span>').replace('<span class="cm-t">200 per boat</span>', '<span class="cm-t">at a fixed price</span>')
    h = h.replace("<p>Prezzi a barca, IVA inclusa, skipper a bordo. I prezzi indicati valgono ad aprile, maggio, ottobre e novembre; giugno e settembre, luglio e agosto costano di più.</p>", "<p>Prezzi per la barca intera, IVA inclusa, in bassa stagione: aprile, maggio, ottobre e novembre. Skipper a bordo, un solo gruppo alla volta.</p>")
    h = h.replace("<p>Prices per boat, VAT included, skipper on board. Prices shown are for April, May, October and November; June and September, July and August cost more.</p>", "<p>Prices are for the whole boat, VAT included, in low season: April, May, October and November. Skipper on board, one group at a time.</p>")
    h = h.replace("con orari e prezzi.", "con orari e percorsi.").replace("with times and prices.", "with times and routes.")
    h = h.replace("a bordo, a 200 € a barca,", "a bordo, a prezzo fisso,").replace("pranzo a bordo, a 200 € a barca,", "pranzo a bordo, a prezzo fisso,")
    h = h.replace("on board, at €200 per boat,", "on board, at a fixed price,").replace("lunch on board, at €200 per boat,", "lunch on board, at a fixed price,")
    h = re.sub(r'href="(esperienze|experiences)\.html"(\s*class="[^"]*")?>(\s*(?:Prenota|Book))', r'href="\1.html#richiesta"\2>\3', h)
    h = re.sub(r'(<a[^>]*?)href="(esperienze|experiences)\.html"([^>]*>\s*(?:Prenota|Book))', r'\1href="\2.html#richiesta"\3', h)
    if name in ("esperienze.html", "experiences.html"):
        h = h.replace('<section class="cm-fine">', always(lang) + "\n" + REQ[lang] + '\n<section class="cm-fine">', 1)
        h = h.replace('href="esperienza.html?slug=your-own-day">Prenota una giornata</a><span class="wa">', 'href="#richiesta">Prenota una giornata</a><span class="wa">')
        h = h.replace('href="experience.html?slug=your-own-day">Book a day</a><span class="wa">', 'href="#richiesta">Book a day</a><span class="wa">')
        h = h.replace("</body>", '<script type="module" src="/js/richiesta.js?v=3"></script>\n</body>', 1)
    if name in ("partner.html", "partners.html"):
        h = h.replace('<section class="sec tint">', MULTI[lang] + '<section class="sec tint">', 1)
    if name in ("it.html", "index.html"):
        full, words, tail = ROT[lang]
        old = re.search(r"<h1>[^<]*,<br><span class=\"script\">[^<]*</span></h1>", h)
        if old:
            rot = '<span class="rot" aria-hidden="true">' + "".join('<span%s>%s,</span>' % (' class="on"' if k == 0 else "", w) for k, w in enumerate(words)) + "</span>"
            h = h.replace(old.group(0), '<h1 aria-label="%s">%s<br><span class="script" aria-hidden="true">%s</span></h1>' % (full, rot, tail), 1)
            pass  # title script: HERO_JS
        h = h.replace('<footer class="foot">', igp(lang) + '\n<footer class="foot">', 1)
    h = h.replace('<p class="foot-sea">Can’t wait to <i>sea</i> you</p>', '<p class="foot-sea">Can’t wait to <i>sea</i> you</p>\n<a class="foot-ig" href="https://www.instagram.com/almar.ischia/" target="_blank" rel="noopener" aria-label="Instagram @almar.ischia">' + IG_SVG + "</a>", 1)
    h = footer_legal(h, lang)
    for x, y in ROUND3: h = h.replace(x, y)
    return h
COPY = json.load(open(os.path.join(HERE, "costiera_copy.json")))
def apply(h, p, name=""):
    assert h.count("</head>") == 1
    h = h.replace("</head>", f'<link rel="stylesheet" href="/css/palette-{p}.css?v={V}">\n<link rel="stylesheet" href="/css/venezia.css?v={V2}">\n<link rel="stylesheet" href="/css/caratteri.css?v=1">\n</head>')
    h = h.replace(FONTS_OLD, FONTS_NEW, 1)
    if '<div class="hero-logo">' in h:
        h = HERO_IMG.sub(lambda m: '<video class="hero-v" autoplay muted loop playsinline preload="auto" poster="' + HERO_POSTER + '" aria-label="' + HERO_LABEL["it" if '<html lang="it"' in h else "en"]
                         + '"><source media="(max-width:899px) and (orientation:portrait)" src="' + HERO_TEL + '" type="video/mp4"><source src="' + HERO_PC + '" type="video/mp4"></video>', h, count=1)
        h = h.replace('</section>', '</section>' + HERO_JS, 1)
        h = h.replace("</head>", '<link rel="preload" as="image" href="' + HERO_POSTER + '" fetchpriority="high">\n</head>', 1)
    if '<span aria-current="page">America’s Cup</span></nav><h1>' in h:
        h = h.replace('</nav><h1>', '</nav><i class="segno barca" aria-hidden="true"></i><h1>', 1)
    SP = '<i class="segno spirale deco deco-spirale" aria-hidden="true"></i>'
    if SP in h:  # spiral inside the card, in the empty corner beside the title
        h = h.replace(SP, '', 1).replace('<div class="split-txt">', '<div class="split-txt"><i class="segno spirale card-s" aria-hidden="true"></i>', 1)
    for a, b in COPY.get(name, []):  # draft copy for Michela's review (Amalfi Coast page)
        h = h.replace(a, b, 1)
    for a, b in FIXES:
        h = h.replace(a, b)
    h = re.sub(r'<span class="fav-p">[^<]*</span>', '', h)
    if name in ("it.html", "index.html"):
        h = re.sub(r'<div class="mosaic">.*?</div>', lambda m: boat_mosaic("it" if name == "it.html" else "en"), h, count=1, flags=re.S)
    if name in DRAW and '<section class="plede"><i class="segno' not in h:
        h = h.replace('<section class="plede">', '<section class="plede"><i class="segno ' + DRAW[name] + '" aria-hidden="true"></i>', 1)
    if 'class="wall"' in h:
        h = h.replace("</body>", WALL_JS + "\n</body>", 1)
    h = h.replace('<link rel="stylesheet" href="/css/caratteri.css?v=1">', '<link rel="stylesheet" href="/css/caratteri.css?v=1">\n<link rel="stylesheet" href="/css/rifinitura.css?v=14">', 1)
    h = h.replace('<div class="lbl-in">', '<div class="lbl-in"><i class="segno stella lbl-s" aria-hidden="true"></i>', 1)
    h = new_direction(h, name)
    for a, b in CTA:
        h = h.replace(a, b)
    return responsive(photos(h, name), name)
# 17/12/2026 (Lighthouse): the large photos get smaller WebP copies (srcset) and the width they really take on screen (sizes),
# measured on each page at 390, 900 and 1440 px wide and stored in image_sizes.json. The same rule runs on the live pages.
SIZES = json.load(open(os.path.join(HERE, "image_sizes.json")))
IMG_FIT = re.compile(r'(<img\b[^>]*?\ssrc=")(https://static\.wixstatic\.com/media/600071_([0-9a-f]{32})~mv2\.[a-z]+)/v1/fit/w_(\d+),h_(\d+),q_(\d+)/([\w-]+)\.jpe?g"(?![^>]*srcset)')
def responsive(h, name):
    def one(m):
        base, mid, w, q, fn = m.group(2), m.group(3), int(m.group(4)), m.group(6), m.group(7)
        sz = SIZES.get(name + "|" + mid)
        if not sz: return m.group(0)
        ws = [x for x in (480, 800, 1200, 1600, 2000) if x < w] + [w]
        # each copy is limited by width only (height up to 3×), so «480w» really is 480 px wide, portrait photos included
        srcset = ", ".join("%s/v1/fit/w_%d,h_%d,q_%s/%s.webp %dw" % (base, x, 3 * x, q, fn, x) for x in ws)
        return m.group(0) + ' srcset="%s" sizes="(max-width:600px) %dvw, (max-width:1100px) %dvw, %dvw"' % (srcset, sz[0], sz[1], sz[2])
    return IMG_FIT.sub(one, h)
# 16/12/2026: the site sends a request, it does not book: the buttons say so (it + en)
CTA = [(">Prenota una giornata<", ">Richiedi una giornata<"), (">Book a day<", ">Request a day<"),
       (">Prenota</a>", ">Richiedi</a>"), (">Book</a>", ">Request</a>"),
       (">Prenota questa giornata<", ">Richiedi questa giornata<"), (">Book this day<", ">Request this day<"),
       (">Prenota la tua giornata<", ">Richiedi la tua giornata<"), (">Book your day<", ">Request your day<")]
if __name__ == "__main__":
    for p in PALETTES:
        dst = os.path.join(HERE, "..", "site", "anteprima", p)
        os.makedirs(dst, exist_ok=True)
        for f in sorted(x for x in glob.glob(os.path.join(SRC, "*.html")) if not x.endswith("video.html")):
            open(os.path.join(dst, os.path.basename(f)), "w").write(apply(open(f).read(), p, os.path.basename(f)))
        print(p, len(os.listdir(dst)), "pages")
