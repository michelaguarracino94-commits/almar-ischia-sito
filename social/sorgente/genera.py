# Crea tavola.html: tutti i post e le storie del lancio Instagram, in inglese e in italiano.
# Poi render.js fotografa ogni riquadro in PNG.  Uso: python3 genera.py && node render.js
import pathlib

HERE = pathlib.Path(__file__).parent


def L(en, it):
    """Testo nelle due lingue: il CSS mostra solo quella scelta."""
    return f'<span data-l="en">{en}</span><span data-l="it">{it}</span>'


def segno(nome, cls=""):
    return f'<i class="segno {cls}" style="--m:url(segni/{nome}.svg)"></i>'


def logo(cls=""):
    return f'<div class="logo {cls}">{segno("sole")}<b>Almar</b><small>Ischia</small></div>'


def handle(cls=""):
    return f'<div class="handle {cls}">@almar.ischia</div>'


def foto(nome, pos="center"):
    return f'<img class="bg" src="foto/{nome}.jpg" style="object-position:{pos}">'


def etichetta(nome_segno, testo, n=None):
    num = f'<span class="n">{n}</span>' if n else ""
    return f'<div class="strip">{segno(nome_segno)}<p>{testo}</p>{num}</div>'


F = []  # (id, tipo, classi, html)


def post(id, cls, html):
    F.append((id, "post", cls, html))


def story(id, cls, html):
    F.append((id, "story", cls, html))


# ---------------------------------------------------------------- POST

# 01 · il marchio
post("p01-marchio", "navy center", f"""
  {logo("xl")}
  <p class="it-script sky mt60">Local, by local.</p>
  <p class="caps foot">{L("Marina di Forio · Season 2027", "Marina di Forio · Stagione 2027")}</p>
""")

# 02 · la barca (carosello)
post("p02-barca-1", "photo", f"""
  {foto("04497-targa", "50% 40%")}
  <div class="veil"></div>
  <div class="top-l caps light">{L("The boat", "La barca")}</div>
  <div class="bottom light">
    <h1>{L("One boat,", "Una barca,")}</h1>
    <p class="it-script">{L("one party at a time.", "un gruppo alla volta.")}</p>
  </div>
""")

def riga(k, v):
    return f'<div class="row"><dt class="caps">{k}</dt><dd>{v}</dd></div>'

post("p02-barca-2", "sand pad", f"""
  {segno("barca", "earth big-r")}
  <p class="caps earth">{L("The boat", "La barca")}</p>
  <h2 class="mt20">Fratelli Aprea,<br>Sorrento 36</h2>
  <p class="it-script earth mt20 w80">{L("A Sorrento gozzo built for whole days at sea.", "Un gozzo sorrentino fatto per stare in mare tutto il giorno.")}</p>
  <dl class="specs">
    {riga(L("Length", "Lunghezza"), L("10.9 m (36 ft)", "10,9 m (36 piedi)"))}
    {riga(L("Guests", "Ospiti"), L("Up to 10, one party at a time", "Fino a 10, un solo gruppo alla volta"))}
    {riga(L("Crew", "Equipaggio"), L("Always our skipper on board", "Sempre il nostro skipper a bordo"))}
    {riga(L("On deck", "In coperta"), L("Canopy over the cockpit, sun pad at the bow, bathing platform with ladder at the stern", "Tendalino sul pozzetto, prendisole a prua, plancetta bagno con scaletta a poppa"))}
    {riga(L("Below deck", "Sottocoperta"), L("Cabin with a double berth, galley, dinette", "Cabina con letto matrimoniale, cucina, dinette"))}
  </dl>
""")

post("p02-barca-3", "photo", f"""{foto("04451-timoneria", "40% 50%")}
  {etichetta("onda", L("The cockpit, under the canopy", "Il pozzetto, sotto il tendalino"), "3/6")}""")
post("p02-barca-4", "photo", f"""{foto("04433-poppa-scia", "30% 50%")}
  {etichetta("salvagente", L("The sofa at the stern, and the bathing platform", "Il divano a poppa e la plancetta bagno"), "4/6")}""")
post("p02-barca-5", "photo", f"""{foto("04640-dinette", "50% 60%")}
  {etichetta("conchiglia", L("Below deck: the dinette", "Sottocoperta: la dinette"), "5/6")}""")
post("p02-barca-6", "photo", f"""{foto("04582-cabina", "40% 30%")}
  {etichetta("stella", L("The cabin, with its double berth", "La cabina, con il letto matrimoniale"), "6/6")}""")

# 03 · il tramonto
post("p03-tramonto", "earth pad", f"""
  <p class="caps sky">{L("The sunset", "Il tramonto")}</p>
  <h1 class="mt20">{L("Forio faces<br>west", "Forio guarda<br>a ovest")}</h1>
  <p class="body w85 mt40">{L("A cove to ourselves while the sun goes down behind Punta Imperatore, then home in the dark.",
                               "Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore, poi il rientro con il buio.")}</p>
  <p class="caps sky mt40">{L("18:30–21:30 · from € 400", "18:30–21:30 · da € 400")}</p>
  <div class="sunset">{segno("sole", "sun")}<div class="sea">{segno("onda")}{segno("onda")}{segno("onda")}</div></div>
""")

# 04 · foto pura: la plancetta
post("p04-plancetta", "photo", foto("04548-plancetta", "45% 50%"))

# 05 · il giro dell'isola (carosello)
post("p05-giro-1", "sand pad", f"""
  <p class="caps earth">{L("Full day", "Giornata intera")}</p>
  <h1 class="mt20 s130">{L("Round the island", "Il giro dell’isola")}</h1>
  <p class="it-script earth">{L("from Forio, anticlockwise", "da Forio, in senso antiorario")}</p>
  <div class="map" data-map="ischia-round-the-island"></div>
  <p class="caps earth center-t">{L("09:00–16:00 · four swims · from € 1,500", "09:00–16:00 · quattro bagni · da € 1.500")}</p>
  {handle("abs-b earth center-t")}
""")

def tappa(n, nome, txt):
    return f'<li><span class="num">{n}</span><div><h3>{nome}</h3><p>{txt}</p></div></li>'

post("p05-giro-2", "navy pad", f"""
  <p class="caps sky">{L("The stops", "Le tappe")}</p>
  <ol class="stops">
    {tappa(1, "Punta Imperatore", L("and its lighthouse", "e il suo faro"))}
    {tappa(2, "Sorgeto", L("where hot springs run into the sea", "dove l’acqua termale sgorga in mare"))}
    {tappa(3, "Sant’Angelo", L("the old fishing village", "l’antico borgo di pescatori"))}
    {tappa(4, L("The Maronti", "I Maronti"), L("the island’s longest beach", "la spiaggia più lunga dell’isola"))}
    {tappa(5, "Castello Aragonese", L("on its islet", "sul suo isolotto"))}
  </ol>
  <p class="it-script sky s52 abs-b">{L("The order changes with the wind: sea first, plan second.", "L’ordine cambia con il vento: prima il mare, poi il programma.")}</p>
""")

post("p05-giro-3", "sky pad", f"""
  {segno("conchiglia", "earth deco-a")}{segno("stella2", "earth deco-b")}
  <p class="caps earth">{L("Why Forio", "Perché Forio")}</p>
  <h1 class="mt20 navy-t">{L("No crossing<br>before<br>breakfast", "Nessuna<br>traversata<br>all’alba")}</h1>
  <p class="body w80 mt40 navy-t">{L("We leave from Forio, on the island itself. The first hour of the day is already spent at the places you came for.",
                                    "Partiamo da Forio, sull’isola. La prima ora della giornata è già nei posti per cui sei venuto.")}</p>
  {handle("abs-b navy-t")}
""")

# 06 · il pranzo
post("p06-pranzo", "sand pad", f"""
  {segno("limoni", "earth deco-c")}{segno("ostrica", "earth deco-d")}{segno("uva", "earth deco-e")}
  <p class="caps earth">{L("On full days", "Nelle giornate intere")}</p>
  <h1 class="mt20">{L("Lunch,", "Il pranzo,")}</h1>
  <p class="it-script earth s96">{L("your way.", "scegli tu.")}</p>
  <div class="two mt60">
    <div><p class="caps earth">{L("On board", "A bordo")}</p>
      <p class="body">{L("Moored offshore. Always fish, with the fresh catch of the day.", "Alla boa. Sempre pesce, con il pescato fresco del giorno.")}</p></div>
    <div><p class="caps earth">{L("Ashore", "A terra")}</p>
      <p class="body">{L("At the table you choose, or one we suggest.", "Al tavolo che scegli tu, o che ti suggeriamo noi.")}</p></div>
  </div>
""")

# 07 · sempre a bordo
def incl(s, t):
    return f'<li>{segno(s)}<span>{t}</span></li>'

INCLUSO = [
    ("barca", L("Skipper and crew", "Skipper ed equipaggio")),
    ("onda", L("Fuel and moorings", "Carburante e ormeggi")),
    ("telo", L("Beach towels for every guest", "Teli mare per ogni ospite")),
    ("limone", L("Water, soft drinks and ice", "Acqua, bibite e ghiaccio")),
    ("uva", L("An aperitivo", "Un aperitivo")),
    ("cavalluccio", L("Snorkelling gear", "Attrezzatura da snorkeling")),
    ("salvagente", L("Insurance and harbour dues", "Assicurazione e diritti portuali")),
]

post("p07-incluso", "white pad", f"""
  <p class="caps earth">{L("On every outing", "In ogni uscita")}</p>
  <h1 class="mt20 s130">{L("Always on board", "Sempre a bordo")}</h1>
  <p class="it-script earth">{L("included in the price", "compreso nel prezzo")}</p>
  <ul class="incl uno mt40">{''.join(incl(s, t) for s, t in INCLUSO)}</ul>
""")

# 08 · la carta del mare (carosello)
post("p08-carta-1", "photo", f"""
  {foto("04529-tendalino", "50% 45%")}
  <div class="veil"></div>
  <div class="top-l caps light">{L("Private days from Marina di Forio", "Giornate private da Marina di Forio")}</div>
  <div class="bottom light">
    <h1>{L("The sea menu", "La carta<br>del mare")}</h1>
    <p class="it-script">{L("up to ten guests, one party on board.", "fino a dieci ospiti, un solo gruppo a bordo.")}</p>
  </div>
""")

def voce(num, nome, sotto, prezzo):
    return (f'<li><span class="rn">{num}</span><div class="nm"><h3>{nome}</h3><p>{sotto}</p></div>'
            f'<span class="pr"><small>{L("from", "da")}</small> {prezzo}</span></li>')

NOTA_PREZZI = L("Prices for the whole boat, VAT included, in low season: April, May, October and November.",
                "Prezzi per la barca intera, IVA inclusa, in bassa stagione: aprile, maggio, ottobre e novembre.")

post("p08-carta-2", "sand pad", f"""
  <p class="caps earth">{L("The sea menu", "La carta del mare")}</p>
  <h2 class="mt20">{L("Full days", "Giornate intere")}</h2>
  <ul class="menu">
    {voce("I", L("Ischia, round the island", "Ischia, il giro dell’isola"), L("09:00–16:00 · four swims", "09:00–16:00 · quattro bagni"), L("€ 1,500", "€ 1.500"))}
    {voce("II", L("Ischia and Procida", "Ischia e Procida"), L("two islands", "due isole"), L("€ 1,700", "€ 1.700"))}
    {voce("III", "Capri", L("08:30–17:30 · the Faraglioni from below", "08:30–17:30 · i Faraglioni dal basso"), L("€ 1,950", "€ 1.950"))}
    {voce("IV", L("Amalfi and Positano", "Amalfi e Positano"), L("08:30–17:30 · the fjord of Furore", "08:30–17:30 · il fiordo di Furore"), L("€ 2,300", "€ 2.300"))}
    {voce("V", "Ventotene", L("open sea to the Pontine islands", "in mare aperto fino alle isole Pontine"), L("€ 2,300", "€ 2.300"))}
  </ul>
  <p class="note abs-b">{NOTA_PREZZI}</p>
""")

post("p08-carta-3", "sand pad", f"""
  <p class="caps earth">{L("The sea menu", "La carta del mare")}</p>
  <h2 class="mt20">{L("Evenings", "La sera")}</h2>
  <ul class="menu">
    {voce("VI", L("The sunset", "Il tramonto"), L("18:30–21:30 · behind Punta Imperatore", "18:30–21:30 · dietro Punta Imperatore"), "€ 400")}
    {voce("VII", L("Dinner in Procida", "Cena a Procida"), L("from 18:30 · into the Corricella at dusk", "dalle 18:30 · alla Corricella all’imbrunire"), "€ 500")}
  </ul>
  <h2 class="mt60">Transfer</h2>
  <p class="body mt20">Napoli · Procida · Capri · Sorrento · Positano · Amalfi</p>
  <p class="body earth">{L("Private, both ways, luggage on board. Day and night, quoted on request on WhatsApp.",
                           "Privati, nei due sensi, bagagli a bordo. Giorno e notte, preventivo su richiesta su WhatsApp.")}</p>
  <p class="note abs-b">{NOTA_PREZZI}</p>
""")

# 09 · prima di prenotare
post("p09-prenotare", "navy pad", f"""
  {segno("salvagente", "sky deco-f")}
  <p class="caps sky">{L("Before you book", "Prima di prenotare")}</p>
  <h1 class="mt20">{L("Deposit<br>and weather", "Acconto<br>e meteo")}</h1>
  <div class="two-v mt60">
    <div><p class="big-n">30%</p>
      <p class="body">{L("A 30% deposit confirms the day. The balance is due 24 hours before.",
                         "Un acconto del 30% conferma la giornata. Il saldo è 24 ore prima.")}</p></div>
    <div><p class="big-n">24h</p>
      <p class="body">{L("If the sea doesn’t allow it, we tell you within 24 hours of departure, before the balance: we move the day to another date, subject to availability, or refund you.",
                         "Se il mare non lo permette, te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo.")}</p></div>
  </div>
""")

# ---------------------------------------------------------------- STORIE

story("s1-1-ciao", "navy center", f"""
  {logo("xl")}
  <p class="it-script sky mt60 s80">Can’t wait to <em>sea</em> you</p>
""")
story("s1-2-ciao", "photo", f"""
  {foto("04491-falchetta", "60% 50%")}
  <div class="veil-top"></div>
  <div class="top-block light">
    <h1 class="s150">{L("Hello from<br>Marina di Forio", "Ciao da<br>Marina di Forio")}</h1>
    <p class="it-script">{L("on the west side of Ischia.", "sul lato ovest di Ischia.")}</p>
  </div>
""")
story("s1-3-ciao", "sand center", f"""
  {segno("barca", "earth huge")}
  <h1 class="mt60 s150">{L("One boat.<br>One party<br>at a time.", "Una barca.<br>Un gruppo<br>alla volta.")}</h1>
  <p class="it-script earth mt40">{L("Up to ten guests, always with our skipper.", "Fino a dieci ospiti, sempre con il nostro skipper.")}</p>
""")
story("s1-4-ciao", "navy center", f"""
  <p class="caps sky">{L("Season 2027", "Stagione 2027")}</p>
  <h1 class="mt20 s150">{L("Where would<br>you go first?", "Dove andresti<br>per prima?")}</h1>
  <div class="sticker-space"></div>
  {handle("sky")}
""")

story("s2-1-barca", "photo", f"""{foto("04497-targa", "50% 50%")}
  {etichetta("barca", L("Fratelli Aprea, Sorrento 36 · 10.9 m", "Fratelli Aprea, Sorrento 36 · 10,9 m"))}""")
story("s2-2-barca", "photo", f"""{foto("04433-poppa-scia", "18% 50%")}
  {etichetta("salvagente", L("The bathing platform, at the stern", "La plancetta bagno, a poppa"))}""")
story("s2-3-barca", "photo", f"""{foto("04640-dinette", "50% 50%")}
  {etichetta("conchiglia", L("Below deck: cabin, galley, dinette", "Sottocoperta: cabina, cucina, dinette"))}""")

story("s3-1-uscite", "sand pad", f"""
  <p class="caps earth">{L("Full day", "Giornata intera")}</p>
  <h1 class="mt20 s150">{L("Round<br>the island", "Il giro<br>dell’isola")}</h1>
  <div class="map tall" data-map="ischia-round-the-island"></div>
  <p class="caps earth center-t">{L("09:00–16:00 · four swims · from € 1,500", "09:00–16:00 · quattro bagni · da € 1.500")}</p>
""")
story("s3-2-uscite", "earth pad alto", f"""
  <p class="caps sky">{L("The sunset", "Il tramonto")}</p>
  <h1 class="mt20 s150">{L("Forio faces<br>west", "Forio guarda<br>a ovest")}</h1>
  <p class="body w85 mt40">{L("A cove to ourselves while the sun goes down behind Punta Imperatore.",
                               "Una caletta tutta per noi mentre il sole scende dietro Punta Imperatore.")}</p>
  <p class="caps sky mt40">{L("18:30–21:30 · from € 400", "18:30–21:30 · da € 400")}</p>
  <div class="sunset tall">{segno("sole", "sun")}<div class="sea">{segno("onda")}{segno("onda")}{segno("onda")}</div></div>
""")
story("s3-3-uscite", "navy pad", f"""
  {segno("onda", "sky wave-big")}
  <p class="caps sky">{L("Transfers", "Transfer")}</p>
  <h1 class="mt20 s150">{L("Across<br>the Gulf", "In tutto<br>il Golfo")}</h1>
  <ul class="dest mt60"><li>Napoli</li><li>Procida</li><li>Capri</li><li>Sorrento</li><li>Positano</li><li>Amalfi</li></ul>
  <p class="body mt60">{L("Private, both ways, luggage on board.", "Privati, nei due sensi, bagagli a bordo.")}</p>
  <p class="it-script sky">{L("Day and night, quoted on request on WhatsApp.", "Giorno e notte, preventivo su richiesta su WhatsApp.")}</p>
""")

story("s4-1-info", "white pad", f"""
  <p class="caps earth">{L("On every outing", "In ogni uscita")}</p>
  <h1 class="mt20 s150">{L("Always<br>on board", "Sempre<br>a bordo")}</h1>
  <ul class="incl one mt60">{''.join(incl(s, t) for s, t in INCLUSO)}</ul>
""")
story("s4-2-info", "navy pad", f"""
  <p class="caps sky">{L("Before you book", "Prima di prenotare")}</p>
  <h1 class="mt20 s150">{L("Deposit<br>and weather", "Acconto<br>e meteo")}</h1>
  <p class="big-n mt60">30%</p>
  <p class="body">{L("A 30% deposit confirms the day. The balance is due 24 hours before.",
                     "Un acconto del 30% conferma la giornata. Il saldo è 24 ore prima.")}</p>
  <p class="big-n mt60">24h</p>
  <p class="body">{L("If the sea doesn’t allow it, we tell you within 24 hours of departure, before the balance: we move the day to another date, subject to availability, or refund you.",
                     "Se il mare non lo permette, te lo diciamo entro le 24 ore prima della partenza, prima del saldo: scegliamo un’altra data, salvo disponibilità, oppure ti rimborsiamo.")}</p>
""")

# copertine dei momenti in evidenza: solo il disegno, il nome si scrive su Instagram
for nome in ["sole", "barca", "onde", "limoni", "onda", "salvagente"]:
    story(f"cover-{nome}", "navy center cover", segno(nome, "cov"))

# ---------------------------------------------------------------- PAGINA

frames = "\n".join(
    f'<section class="f {tipo} {cls}" id="{id}">{html}</section>' for id, tipo, cls, html in F
)
(HERE / "tavola.html").write_text(f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Almar · Instagram</title>
<link rel="stylesheet" href="caratteri/fonts.css"><link rel="stylesheet" href="stile.css">
</head><body data-lang="en">
{frames}
<script type="module">
import {{ routeMap }} from "./js/map.js";
const lang = new URLSearchParams(location.search).get("lang") || "en";
document.body.dataset.lang = lang;
for (const el of document.querySelectorAll("[data-map]")) {{
  el.innerHTML = routeMap(el.dataset.map, lang, 1.3)
    .replaceAll("Jost, sans-serif", "Figtree, sans-serif")
    .replaceAll("Cormorant Garamond, Georgia, serif", "Newsreader, Georgia, serif");
}}
document.fonts.ready.then(() => document.body.classList.add("ready"));
</script>
</body></html>""")
print(len(F), "riquadri")
