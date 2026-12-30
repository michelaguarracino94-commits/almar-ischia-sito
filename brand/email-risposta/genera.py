"""Email di risposta automatica a una richiesta (30/12/2026): inglese, italiano e bilingue.
Tabelle e stili dentro i tag, come vogliono Gmail, Apple Mail e Outlook. Logo e titolo sono immagini (immagini.js),
perché nelle email i caratteri del sito non si caricano; hanno il testo alternativo se le immagini sono bloccate.
Colori: palette di Orizzonte 2. Uso: python3 genera.py [indirizzo delle immagini]"""
import os, sys
QUI = os.path.dirname(os.path.abspath(__file__))
IMG = (sys.argv[1] if len(sys.argv) > 1 else ".").rstrip("/")
INK, BG, STONE, GOLFO = "#13233A", "#F6F6F4", "#DADAD5", "#3D5A80"
IG = "https://www.instagram.com/almar.ischia/"
SER = "font-family:Marcellus,Georgia,'Times New Roman',serif"
SAN = "font-family:Figtree,Helvetica,Arial,sans-serif"
T = {
    "en": dict(sub="We have your request", pre="Our team is working on it and will reply as soon as possible.",
               h="Thank you, we have your request.",
               p=["Our team is working on it and will reply as soon as possible, with availability and all the details.",
                  "If you would like to add something in the meantime, simply reply to this email."],
               s="The Almar team"),
    "it": dict(sub="Abbiamo ricevuto la tua richiesta", pre="Il nostro team è al lavoro per risponderti il prima possibile.",
               h="Grazie, abbiamo ricevuto la tua richiesta.",
               p=["Il nostro team è al lavoro per risponderti il prima possibile, con la disponibilità e tutti i dettagli.",
                  "Se nel frattempo vuoi aggiungere qualcosa, rispondi pure a questa email."],
               s="Il team di Almar"),
}
LEGAL = {"en": "[Company name] &middot; [Registered office] &middot; VAT no. [number]",
         "it": "[Ragione sociale] &middot; [Sede legale] &middot; P. IVA [numero]"}


def blocco(l, primo=True):
    t = T[l]
    riga = "" if primo else f'<tr><td style="padding:0 48px" class="px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid {STONE};font-size:0;line-height:0">&nbsp;</td></tr></table></td></tr>\n'
    ps = "".join(f'<p style="{SAN};font-size:16px;line-height:26px;color:{INK};margin:0 0 14px">{x}</p>' for x in t["p"])
    return riga + f"""<tr><td lang="{l}" class="px" style="padding:40px 48px 34px">
<h1 style="{SER};font-weight:400;font-size:25px;line-height:33px;color:{INK};margin:0 0 16px">{t['h']}</h1>
{ps}<p style="{SER};font-size:17px;line-height:26px;color:{INK};margin:22px 0 0">{t['s']}</p>
</td></tr>
"""


def email(lingue):
    a = T[lingue[0]]
    sub = " · ".join(T[l]["sub"] for l in lingue)
    leg = "<br>".join(LEGAL[l] for l in lingue[-1:])
    return f"""<!DOCTYPE html>
<html lang="{lingue[0]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{sub}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Marcellus&family=Figtree:wght@400;500&display=swap');
@media (max-width:620px){{.px{{padding-left:26px!important;padding-right:26px!important}}.full{{width:100%!important}}}}
</style>
</head>
<body style="margin:0;padding:0;background:{BG}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">{a['pre']}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{BG}" style="background:{BG}">
<tr><td align="center">
<table role="presentation" class="full" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px">
<tr><td align="center" style="padding:30px 0 26px"><img src="{IMG}/logo.png" width="124" alt="Almar Ischia" style="display:block;border:0;width:124px;height:auto;{SER};font-size:22px;color:{INK}"></td></tr>
<tr><td bgcolor="{GOLFO}" style="background:{GOLFO}"><img src="{IMG}/apertura.jpg" width="600" alt="Can&#8217;t wait to sea you on board" style="display:block;border:0;width:100%;max-width:600px;height:auto;{SER};font-size:30px;line-height:40px;color:#FAFAF8;text-align:center"></td></tr>
{''.join(blocco(l, i == 0) for i, l in enumerate(lingue))}<tr><td bgcolor="{INK}" class="px" style="background:{INK};padding:28px 48px 30px">
<p style="{SAN};font-size:14px;line-height:23px;color:#FAFAF8;margin:0">Marina di Forio, Ischia<br><a href="{IG}" style="color:#FAFAF8;text-decoration:underline">Instagram @almar.ischia</a></p>
<p style="{SAN};font-size:12px;line-height:19px;color:#A9BDC6;margin:16px 0 0">{leg}</p>
</td></tr>
</table>
</td></tr>
</table>
</body>
</html>
"""


for nome, l in (("risposta-bilingue", ["en", "it"]), ("risposta-inglese", ["en"]), ("risposta-italiano", ["it"])):
    open(os.path.join(QUI, nome + ".html"), "w", encoding="utf-8").write(email(l))
