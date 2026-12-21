"""Brand board Orizzonte (21/12/2026): logo, colori, caratteri e i materiali stampati e social
nello stile del sito: biglietti, cartoline, post Instagram, menu di bordo con gli extra, teli mare.
Legge i colori dal blocco :root di site/css/orizzonte.css. Uscita: brand/orizzonte/board.html
(+ board.png e board.pdf con render.js). Dati mancanti tra [parentesi quadre]: niente di inventato."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
css = open(os.path.join(ROOT, "site", "css", "orizzonte.css")).read()
root = css[css.index(":root{"):css.index("}", css.index(":root{"))]
V = {k: v.strip() for k, v in re.findall(r"--([a-z0-9-]+):\s*([^;]+);", root)}
INK, BG, PAPER, STONE, STONE_L, ACC = V["ink"], V["bg"], V["paper"], V["stone"], V["stone-light"], V["acc"]
SOLE = re.sub(r"<\?xml[^>]*>", "", open(os.path.join(ROOT, "site", "img", "segni", "sole.svg")).read())
MM = 4  # 1 mm = 4 px nella tavola


def ph(mid, w, h, ext="jpg"):
    return f"https://static.wixstatic.com/media/600071_{mid}~mv2.{ext}/v1/fill/w_{w},h_{h},q_82/f.jpg"


def sole(size, color):
    return f'<span class="sole" style="width:{size}px;height:{size}px;color:{color}">{SOLE}</span>'


def logo(size=1.0, color=INK, sun=None, row=False):
    sun = sun or color
    if row:
        return (f'<div class="lg-row" style="color:{color};font-size:{34*size}px">{sole(46*size, sun)}'
                f'<span class="lg-w">Almar</span><span class="lg-i" style="font-size:{10*size}px">Ischia</span></div>')
    return (f'<div class="lg" style="color:{color}">{sole(64*size, sun)}'
            f'<span class="lg-w" style="font-size:{40*size}px">Almar</span>'
            f'<span class="lg-i" style="font-size:{10.5*size}px">Ischia</span></div>')


# Foto ufficiali già su Wix (shooting della barca e foto dei luoghi con permessi)
F = dict(capri=("ab686b83b7f5433f8c888082783a00ed", "jpeg"), procida=("773b9d27570d455d9427e138182e0282", "jpg"),
         positano=("850812dd077e42309af45a6321c138a7", "jpg"), forio=("92149af3d7b540d2913f3ef0f10f7b6d", "jpg"),
         prua=("b05e219db1ea45c98ace220301675535", "jpeg"), prendisole=("1e09839c21c24aacb6ff6c811724af08", "jpg"),
         pasta=("f6d26f56606b417b962eb28d93b67ba9", "jpg"), scia=("43647a4de23240c3b017f296c236158b", "jpg"),
         fiancata=("dcc8c13757f0451181bdab0a6b66ce40", "jpg"))


def foto(key, w, h):
    mid, ext = F[key]
    return ph(mid, w * 2, h * 2, ext)


# ---------- 1. Logo
LOGHI = f"""
<div class="tile" style="background:{PAPER}">{logo(1.25)}<p class="cap">Primario</p></div>
<div class="tile" style="background:{INK}">{logo(1.25, BG, ACC)}<p class="cap on">Primario su blu notte · sole in ottone</p></div>
<div class="tile" style="background:{STONE_L}">{logo(1, INK, row=True)}<p class="cap">Secondario, in riga</p></div>
<div class="tile" style="background:{PAPER}"><div class="sing" style="background:{INK}">{sole(84, ACC)}</div><p class="cap">Logo singolo · profilo Instagram e icona del sito</p></div>"""

# ---------- 2. Colori e caratteri
COL = [("Blu notte", INK, BG, "testi, fondi scuri"), ("Bianco", BG, INK, "fondo di tutto"),
       ("Bianco pieno", PAPER, INK, "carta, schede"), ("Pietra", STONE, INK, "linee, bordi"),
       ("Pietra chiara", STONE_L, INK, "fondi di secondo piano"), ("Ottone", ACC, INK, "solo dettagli")]
COLORI = "".join(f'<div class="sw"><div class="chip" style="background:{h};color:{t}"><b>{n}</b><code>{h}</code></div><span>{r}</span></div>'
                 for n, h, t, r in COL)
CARATTERI = f"""
<div class="ty"><p class="ty-k">Titoli · Marcellus, mai in corsivo</p><p class="ty-a">Il Golfo di Napoli, <span style="color:rgba(19,35,58,.55)">dal mare</span></p></div>
<div class="ty"><p class="ty-k">Testi · Figtree</p><p class="ty-b">Un solo bottone pieno per sezione, foto vere di Almar e del Golfo, testi in italiano e in inglese.</p></div>"""

# ---------- 3. Biglietti da visita 85 × 55 mm
bw, bh = 85 * 6, 55 * 6
BIGLIETTI = f"""
<div class="pc" style="width:{bw}px;height:{bh}px;background:{INK}">{logo(1.3, BG, ACC)}</div>
<div class="pc bv-r" style="width:{bw}px;height:{bh}px;background:{PAPER}">
  <div><p class="bv-n">[Nome Cognome]</p><p class="bv-ru">[Ruolo]</p></div>
  <div class="bv-c"><p>[telefono] · WhatsApp</p><p>[email]</p><p>Instagram @almar.ischia</p><p>Marina di Forio, Ischia</p></div>
  <div class="bv-s">{sole(30, ACC)}</div>
</div>
<div class="pc" style="width:{bw}px;height:{bh}px;background:url('{foto('prua', bw, bh)}') center/cover"></div>"""

# ---------- 4. Cartoline 148 × 105 mm
cw, ch = 148 * 2.7, 105 * 2.7
cw, ch = int(cw), int(ch)
CART_F = [("capri", "Capri", "i Faraglioni dal mare"), ("procida", "Procida", "la Corricella"),
          ("positano", "Positano", "dal mare, come va vista"), ("forio", "Forio", "la nostra Ischia")]
CARTOLINE = "".join(
    f'<div class="pc cf" style="width:{cw}px;height:{ch}px;background:url(\'{foto(k, cw, ch)}\') center/cover">'
    f'<p class="cf-t">{t}<span>{s}</span></p><p class="cf-l">Almar · Ischia</p></div>' for k, t, s in CART_F)
CARTOLINE += f"""
<div class="pc cr" style="width:{cw}px;height:{ch}px;background:{PAPER}">
  <div class="cr-l"><p class="cr-h">Can’t wait to <span style="color:{ACC}">sea</span> you</p><p class="cr-p">Capri, i Faraglioni dal mare · Capri, the Faraglioni from the sea</p><div class="cr-m">{sole(26, INK)}<span>almar.ischia</span></div></div>
  <div class="cr-r"><div class="cr-fb"></div><i></i><i></i><i></i></div>
</div>"""

# ---------- 5. Post Instagram 1080 × 1350 (mostrati a 300 × 375)
pw, phh = 300, 375
POST = [
    f'<div class="pc ig" style="background:url(\'{foto("prua", pw, phh)}\') center/cover"><p class="ig-t on">Il Golfo di Napoli,<br>dal mare</p><p class="ig-s on">The Gulf of Naples, from the sea</p></div>',
    f'<div class="pc ig ig-c" style="background:{INK}">{sole(44, ACC)}<p class="ig-q">Il mare è tuo.<br>Al resto pensiamo noi.</p><p class="ig-s on">The sea is yours. We take care of the rest.</p></div>',
    f'<div class="pc ig ig-split" style="background:{PAPER}"><div class="ig-ph" style="background:url(\'{foto("capri", pw, 230)}\') center/cover"></div><div class="ig-tx"><p class="ig-k">Capri</p><p class="ig-n">Partenza circa alle 09:30, circa 7 ore. Il tempo sull’isola mentre ti aspettiamo alla boa.</p></div></div>',
    f'<div class="pc ig" style="background:url(\'{foto("fiancata", pw, phh)}\') center/cover"><p class="ig-b">Fratelli Aprea Sorrento 36<span>fino a 10 ospiti · up to 10 guests</span></p></div>',
    f'<div class="pc ig ig-c" style="background:{STONE_L}"><p class="ig-k2">Un compleanno,<br>una proposta,<br>una sorpresa</p><p class="ig-n c">Raccontaci la tua occasione: al resto pensiamo noi.</p></div>',
    f'<div class="pc ig ig-c" style="background:{INK}">{logo(1.05, BG, ACC)}<p class="ig-s on" style="margin-top:26px">Can’t wait to sea you</p></div>',
]
POSTS = "".join(f'<div style="width:{pw}px;height:{phh}px">{p}</div>' for p in POST)

# ---------- 6. Menu di bordo con gli extra · A5 148 × 210 mm (mostrato a 3,4 px/mm)
mw, mh = int(148 * 3.4), int(210 * 3.4)
INCL = {"it": ["Acqua, bibite e ghiaccio", "Prosecco, vini e stuzzichini del territorio", "Teli mare per ogni ospite", "Attrezzatura da snorkeling"],
        "en": ["Water, soft drinks and ice", "Prosecco, local wines and nibbles", "Beach towels for every guest", "Snorkelling gear"]}
EXTRA = {"it": [("Il pranzo a bordo", "con il pescato fresco del giorno, o un menù diverso se preferisci", "prezzo fisso [€]"),
                ("Il tuo vino preferito", "dicci quale: lo troviamo noi", "[supplemento]"),
                ("Una torta, un brindisi", "per un compleanno o una sorpresa", "[€]"),
                ("Il tavolo a terra", "ti consigliamo il ristorante e prenotiamo noi", "—"),
                ("Lo sbarco", "quando vuoi scendere in porto", "porto a parte"),
                ("Il transfer", "da e per il tuo hotel, giorno e notte", "su WhatsApp")],
         "en": [("Lunch on board", "with the fresh catch of the day, or a different menu if you prefer", "fixed price [€]"),
                ("Your favourite wine", "tell us which one: we’ll find it", "[supplement]"),
                ("A cake, a glass to celebrate", "for a birthday or a surprise", "[€]"),
                ("A table ashore", "we suggest the restaurant and book it", "—"),
                ("Going ashore", "whenever you want to step into a harbour", "harbour fee extra"),
                ("Transfers", "to and from your hotel, day and night", "on WhatsApp")]}
MT = {"it": ("A bordo", "Compreso", "Su richiesta", "Chiedi allo skipper: per gli extra a bordo bastano poche ore di preavviso. [da confermare]"),
      "en": ("On board", "Included", "On request", "Ask the skipper: extras on board need a few hours’ notice. [to confirm]")}


def menu(l):
    t = MT[l]
    inc = "".join(f"<li>{x}</li>" for x in INCL[l])
    ex = "".join(f'<li><b>{a}</b><span>{b}</span><em>{c}</em></li>' for a, b, c in EXTRA[l])
    return (f'<div class="pc mn" style="width:{mw}px;height:{mh}px;background:{PAPER}">'
            f'<div class="mn-top">{sole(30, ACC)}<p class="mn-h">{t[0]}</p></div>'
            f'<p class="mn-k">{t[1]}</p><ul class="mn-i">{inc}</ul>'
            f'<p class="mn-k">{t[2]}</p><ul class="mn-e">{ex}</ul>'
            f'<p class="mn-n">{t[3]}</p><p class="mn-f">Almar · Ischia</p></div>')


MENU = menu("it") + menu("en")

# ---------- 7. Teli mare 90 × 180 cm (mostrati a 1,9 px/cm)
tw, th = int(90 * 2.6), int(180 * 2.6)
TELI = f"""
<div class="pc telo" style="width:{tw}px;height:{th}px;background:{INK}">
  <div class="telo-b" style="border-color:{ACC}"></div><div class="telo-l">{logo(.9, BG, ACC)}</div></div>
<div class="pc telo" style="width:{tw}px;height:{th}px;background:repeating-linear-gradient(90deg,{INK} 0 26px,{PAPER} 26px 52px)">
  <div class="telo-tag" style="background:{PAPER}">{sole(26, INK)}<span>Almar</span></div></div>
<div class="pc telo" style="width:{tw}px;height:{th}px;background:{STONE_L}">
  <div class="telo-fr" style="background:{INK}"></div><div class="telo-l2">{logo(.8, INK, ACC)}</div><div class="telo-fr b" style="background:{INK}"></div></div>"""


def sez(n, t, sub, body, cls=""):
    return f'<section class="sz"><header><span class="num">{n:02d}</span><h2>{t}</h2><p>{sub}</p></header><div class="row {cls}">{body}</div></section>'


html = f"""<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>Almar · Orizzonte · Brand board</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500;600&display=block">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:2400px;background:{BG};color:{INK};font:400 18px/1.5 Figtree,sans-serif;padding:90px 110px 120px}}
.sole{{display:inline-block}}.sole svg{{width:100%;height:100%;display:block}}.sole svg *{{stroke:currentColor}}.sole svg [fill]:not([fill=none]){{fill:currentColor}}
.lg{{display:flex;flex-direction:column;align-items:center;gap:6px}}
.lg-w{{font-family:Marcellus;text-transform:uppercase;letter-spacing:.2em;padding-left:.2em;line-height:1;margin-top:8px}}
.lg-i{{font:500 1em Figtree;text-transform:uppercase;letter-spacing:.5em;padding-left:.5em}}
.lg-row{{display:flex;align-items:center;gap:.45em}}.lg-row .lg-w{{margin:0}}.lg-row .lg-i{{margin-left:.6em;opacity:.8}}
.top{{display:flex;justify-content:space-between;align-items:end;border-bottom:1px solid {INK};padding-bottom:36px;margin-bottom:70px}}
.top h1{{font:400 92px/1 Marcellus}}.top p{{font-size:20px;max-width:640px;text-align:right;opacity:.75}}
.sz{{margin-bottom:96px}}.sz header{{display:grid;grid-template-columns:70px 560px 1fr;align-items:baseline;gap:20px;margin-bottom:34px;border-top:1px solid rgba(19,35,58,.16);padding-top:26px}}
.num{{font:400 22px Marcellus;color:#83632F}}.sz h2{{font:400 48px/1.1 Marcellus}}.sz header p{{opacity:.7;max-width:900px}}
.row{{display:flex;flex-wrap:wrap;gap:34px;align-items:flex-start}}
.tile{{width:505px;height:340px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;border:1px solid rgba(19,35,58,.1)}}
.cap{{position:absolute;bottom:16px;left:20px;font-size:14px;opacity:.65}}.cap.on{{color:{BG}}}
.sing{{width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center}}
.sw{{width:330px}}.chip{{height:200px;padding:20px;display:flex;flex-direction:column;justify-content:flex-end;border:1px solid rgba(19,35,58,.1)}}
.chip b{{font:400 26px Marcellus}}.chip code{{font:500 15px Figtree;opacity:.8}}.sw span{{display:block;font-size:15px;opacity:.7;margin-top:8px}}
.ty{{width:1070px;background:{PAPER};padding:36px 40px;border:1px solid rgba(19,35,58,.1)}}.ty-k{{font-size:14px;opacity:.6;margin-bottom:12px}}
.ty-a{{font:400 64px/1.1 Marcellus}}.ty-b{{font-size:26px;line-height:1.45}}
.pc{{position:relative;overflow:hidden;box-shadow:0 1px 0 rgba(19,35,58,.12),0 18px 40px -24px rgba(19,35,58,.45);display:flex;align-items:center;justify-content:center}}
.bv-r{{flex-direction:column;align-items:flex-start;justify-content:space-between;padding:30px 32px}}
.bv-n{{font:400 34px/1.1 Marcellus}}.bv-ru{{font-size:16px;opacity:.65;margin-top:4px}}
.bv-c p{{font-size:16px;line-height:1.6}}.bv-s{{position:absolute;right:20px;top:20px}}
.cf{{align-items:flex-end;justify-content:flex-start;padding:20px 22px}}.cf::before{{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(11,22,38,.55),rgba(11,22,38,0) 50%)}}
.cf-t{{position:relative;font:400 40px/1 Marcellus;color:{BG}}}.cf-t span{{display:block;font:400 14px Figtree;margin-top:8px;opacity:.9}}
.cf-l{{position:absolute;top:16px;right:18px;font:500 11px Figtree;letter-spacing:.3em;text-transform:uppercase;color:{BG}}}
.cr{{align-items:stretch;justify-content:stretch;padding:22px}}.cr-l{{flex:1;display:flex;flex-direction:column;justify-content:space-between;padding-right:20px;border-right:1px solid rgba(19,35,58,.2)}}
.cr-h{{font:400 28px/1.15 Marcellus}}.cr-p{{font-size:11.5px;opacity:.65}}.cr-m{{display:flex;align-items:center;gap:10px;font-size:12px}}
.cr-r{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:26px;padding-left:20px;position:relative}}.cr-r i{{display:block;border-bottom:1px solid rgba(19,35,58,.35)}}
.cr-fb{{position:absolute;top:0;right:0;width:62px;height:76px;border:1px dashed rgba(19,35,58,.4)}}
.ig{{width:300px;height:375px;flex-direction:column;align-items:flex-start;justify-content:flex-end;padding:24px;text-align:left}}
.ig-c{{align-items:center;justify-content:center;text-align:center;gap:16px}}
.ig::before{{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(11,22,38,.5),rgba(11,22,38,0) 55%);pointer-events:none}}
.ig-c::before,.ig-split::before{{display:none}}
.ig-t{{position:relative;font:400 30px/1.1 Marcellus}}.on{{color:{BG}}}.ig-s{{position:relative;font-size:12.5px;margin-top:8px;opacity:.9}}
.ig-q{{font:400 27px/1.2 Marcellus;color:{BG}}}
.ig-split{{padding:0;justify-content:flex-start}}.ig-ph{{width:100%;height:230px}}.ig-tx{{padding:18px 20px}}
.ig-k{{font:400 30px Marcellus}}.ig-n{{font-size:13.5px;line-height:1.5;margin-top:6px;opacity:.85}}.ig-n.c{{max-width:220px}}
.ig-k2{{font:400 30px/1.15 Marcellus}}
.ig-b{{position:relative;font:400 22px/1.2 Marcellus;color:{BG}}}.ig-b span{{display:block;font:400 12.5px Figtree;margin-top:6px}}
.mn{{flex-direction:column;align-items:stretch;justify-content:flex-start;padding:34px 34px 26px}}
.mn-top{{display:flex;flex-direction:column;align-items:center;gap:8px;padding-bottom:16px;border-bottom:1px solid {INK};margin-bottom:6px}}
.mn-h{{font:400 34px Marcellus}}.mn-k{{font:500 11px Figtree;letter-spacing:.24em;text-transform:uppercase;color:#83632F;margin:14px 0 6px}}
.mn-i{{list-style:none;font-size:15px;line-height:1.75}}
.mn-e{{list-style:none}}.mn-e li{{display:grid;grid-template-columns:1fr auto;column-gap:12px;padding:6px 0;border-bottom:1px solid rgba(19,35,58,.14)}}
.mn-e b{{font:400 17px Marcellus}}.mn-e span{{grid-column:1;font-size:12px;opacity:.7}}.mn-e em{{grid-column:2;grid-row:1/3;align-self:center;font:500 12px Figtree;font-style:normal;text-align:right}}
.mn-n{{font-size:11.5px;opacity:.7;margin-top:auto}}.mn-f{{font:500 10px Figtree;letter-spacing:.3em;text-transform:uppercase;text-align:center;margin-top:12px}}
.telo{{border-radius:2px}}.telo-b{{position:absolute;inset:14px;border:1.5px solid}}.telo-l{{position:absolute;bottom:60px;left:0;right:0;display:flex;justify-content:center}}
.telo-tag{{position:absolute;bottom:40px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:8px;padding:8px 14px;font:400 15px Marcellus;letter-spacing:.2em;text-transform:uppercase}}
.telo-fr{{position:absolute;left:0;right:0;top:34px;height:16px}}.telo-fr.b{{top:auto;bottom:34px}}.telo-l2{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.lbl{{font-size:14px;opacity:.65;margin-top:12px}}.grp{{display:flex;flex-direction:column}}
.note{{margin-top:24px;font-size:15px;opacity:.7;max-width:1500px}}
</style></head><body>
<div class="top">{logo(1.1)}<div><h1>Brand board</h1></div><p>Direzione Orizzonte · 21 dicembre 2026. Blu notte, bianco, pietra e un filo d’ottone; Marcellus e Figtree; il sole disegnato a mano di sempre.</p></div>
{sez(1, "Il logo", "Il sole disegnato a mano sopra ALMAR in Marcellus, ISCHIA piccolo in Figtree. Su fondo scuro il sole diventa ottone.", LOGHI)}
{sez(2, "Colori e caratteri", "Gli stessi del sito: il fondo resta bianco, il colore lo portano le foto del mare. L’ottone solo nei dettagli.", COLORI + CARATTERI)}
{sez(3, "Biglietti da visita", "85 × 55 mm. Fronte blu notte con il logo, retro bianco con i contatti; in alternativa un fronte con la foto della prua.", BIGLIETTI)}
{sez(4, "Cartoline", "148 × 105 mm, da lasciare agli ospiti. Foto a tutta pagina con il nome del posto; retro bianco da scrivere e spedire.", CARTOLINE)}
{sez(5, "Post Instagram", "1080 × 1350. Si alternano foto a tutta pagina, frasi su blu notte e schede con foto e testo.", POSTS)}
{sez(6, "Menu di bordo, con gli extra", "A5 · una facciata in italiano e una in inglese. Cosa è compreso e cosa si può chiedere: i prezzi mancanti restano tra parentesi.", MENU)}
{sez(7, "Teli mare", "90 × 180 cm, in spugna. Tre proposte: blu notte con il filetto ottone, righe blu e bianche con l’etichetta, pietra con due fasce.", TELI)}
</body></html>"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "board.html"), "w").write(html)
print("ok")
