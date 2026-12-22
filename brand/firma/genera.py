"""Firme email di Almar (22/12/2026): una per Valerio Pilato, comandante, e una per info@almarischia.com (l'equipaggio).
Tabelle e stili scritti dentro i tag, come vogliono Gmail, Apple Mail e Outlook; il logo è un'immagine su Wix Media
(logo-firma.png, rifatta con logo.js) perché nelle email i caratteri del sito non si caricano.
Colori dal blocco :root di site/css/orizzonte.css. Dati mancanti tra [parentesi quadre]. Uscita: firme.html"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
css = open(os.path.join(ROOT, "site", "css", "orizzonte.css")).read()
root = css[css.index(":root{"):css.index("}", css.index(":root{"))]
V = {k: v.strip() for k, v in re.findall(r"--([a-z0-9-]+):\s*([^;]+);", root)}
INK, STONE, ACC = V["ink"], V["stone"], V["acc-t"] if "acc-t" in V else V["acc"]
LOGO = "https://static.wixstatic.com/media/600071_e6cb70cb5bad44909898a46f9d92f897~mv2.png"
IG = "https://www.instagram.com/almar.ischia/"
TXT = f"font-family:Figtree,Helvetica,Arial,sans-serif;color:{INK}"
TITLE = f"font-family:Marcellus,Georgia,'Times New Roman',serif;color:{INK}"


def firma(nome, ruolo, righe):
    r = "".join(f'<tr><td style="{TXT};font-size:13px;line-height:20px;padding:0">{x}</td></tr>' for x in righe)
    return f"""<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse">
<tr>
<td style="padding:0 18px 0 0;vertical-align:middle"><a href="{IG}" style="text-decoration:none"><img src="{LOGO}" width="96" height="70" alt="Almar Ischia" style="display:block;border:0;width:96px;height:70px"></a></td>
<td style="padding:0 0 0 18px;border-left:1px solid {STONE};vertical-align:middle">
<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse">
<tr><td style="{TITLE};font-size:19px;line-height:24px;letter-spacing:.04em;padding:0">{nome}</td></tr>
<tr><td style="{TXT};font-size:10px;line-height:16px;letter-spacing:.18em;text-transform:uppercase;padding:2px 0 8px;color:{ACC}">{ruolo}</td></tr>
{r}
<tr><td style="{TITLE};font-size:13px;line-height:20px;padding:8px 0 0">Can&#8217;t wait to <span style="color:{ACC}">sea</span> you</td></tr>
</table>
</td>
</tr>
</table>"""


def link(href, testo):
    return f'<a href="{href}" style="color:{INK};text-decoration:none">{testo}</a>'


comuni = ["Marina di Forio, Ischia", f'Instagram {link(IG, "@almar.ischia")}']
VALERIO = firma("Valerio Pilato", "Comandante · Captain",
                ["[telefono] · WhatsApp", f'{link("mailto:[email di Valerio]", "[email di Valerio]")}'] + comuni)
EQUIPAGGIO = firma("Almar Ischia", "L&#8217;equipaggio · The crew",
                   [f'{link("mailto:info@almarischia.com", "info@almarischia.com")}', "[telefono] · WhatsApp"] + comuni)

PAGE = f"""<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>Firme email · Almar Ischia</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500&display=swap">
<style>body{{margin:0;padding:48px;background:#F6F6F4;font:15px/1.5 Figtree,sans-serif;color:{INK}}}
h1{{font:400 30px Marcellus,serif;margin:0 0 6px}} .k{{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8a6a35;margin:40px 0 12px}}
.box{{background:#fff;padding:32px 36px;border:1px solid {STONE};display:inline-block;min-width:520px}}
ol{{max-width:680px;padding-left:20px}} li{{margin:4px 0}}</style></head><body>
<h1>Firme email</h1><p>Per copiarle: seleziona la firma dentro il riquadro bianco, copia, e incollala nelle impostazioni della posta.</p>
<p class="k">1 · Valerio Pilato, comandante</p><div class="box" id="valerio">{VALERIO}</div>
<p class="k">2 · info@almarischia.com, l'equipaggio</p><div class="box" id="equipaggio">{EQUIPAGGIO}</div>
<p class="k">Come si mette in Gmail</p>
<ol><li>Apri questa pagina dal computer, seleziona con il mouse tutta la firma nel riquadro bianco e copia (Ctrl+C o Cmd+C).</li>
<li>In Gmail: rotellina in alto a destra → «Visualizza tutte le impostazioni» → scheda «Generali» → «Firma» → «Crea nuova».</li>
<li>Incolla nel riquadro della firma (Ctrl+V o Cmd+V) e in fondo alla pagina premi «Salva modifiche».</li>
<li>Su iPhone (app Mail): Impostazioni → App → Mail → Firma, e incolla lì.</li></ol>
</body></html>"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "firme.html"), "w").write(PAGE)
print("ok")
