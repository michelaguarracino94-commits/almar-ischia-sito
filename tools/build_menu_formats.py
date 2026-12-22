"""Preview: three photo-free formats for the home page's short menu of favourite days (IT)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import shell, xp

i = 1
D = [  # slug, name, line, time, price  (from build_carta.py)
    ("ischia-and-procida", "Ischia e Procida", "la costa di Ischia, poi i porticcioli di Procida visti dal mare", "due isole", "1.700"),
    ("capri", "Capri", "i Faraglioni dal basso, tre ore sull’isola mentre ti aspettiamo alla boa", "08:30–17:30", "1.950"),
    ("amalfi-and-positano", "Amalfi e Positano", "Positano alla boa, Amalfi a terra, il fiordo di Furore al ritorno", "08:30–17:30", "2.300"),
    ("the-sunset", "Il tramonto", "una caletta tutta per noi mentre il sole scende dietro Punta Imperatore", "circa 18:00–21:00", "400"),
]
R = ["I", "II", "III", "IV"]
H = "Le più amate"
ALL = '<a class="link center" href="esperienze.html">Tutta la carta e i prezzi</a>'

a = "".join(f'<li><a href="{xp(s,i)}"><span class="fa-n">{n}</span><span class="fa-dots" aria-hidden="true"></span><span class="fa-p">da {p} €</span><span class="fa-l">{l}</span></a></li>' for s, n, l, t, p in D)
b = "".join(f'<li><a href="{xp(s,i)}"><span class="fb-r">{r}</span><span class="fb-n">{n}</span><span class="fb-t">{t}</span><span class="fb-p">da {p} € a barca</span></a></li>' for r, (s, n, l, t, p) in zip(R, D))
c = "".join(f'<li><a href="{xp(s,i)}"><span class="fc-n">{n}</span><span class="fc-l">{l}</span><span class="fc-m">{t}<br>da {p} €</span></a></li>' for s, n, l, t, p in D)

def tag(x, name, note):
    return f'<div class="ft"><p><b>Formato {x}</b> · {name}</p><p>{note}</p></div>'

body = f"""<section class="phead"><h1>Il menu in prima pagina</h1></section>
<section class="plede"><p>Tre formati, senza foto, per la sezione che oggi si chiama «Le altre giornate». Scegline uno.</p></section>
{tag("A", "La carta", "Come la carta di un ristorante: nome, puntini, prezzo, una riga in corsivo sotto.")}
<section class="fmt fa"><h2>{H}</h2><ul>{a}</ul>{ALL}</section>
{tag("B", "L’indice", "Una sola riga di quattro colonne divise da filetti: la più corta delle tre.")}
<section class="fmt fb"><h2>{H}</h2><ul>{b}</ul>{ALL}</section>
{tag("C", "L’elenco", "Righe intere separate da filetti: il nome grande a sinistra, i dati a destra, come un sommario di rivista.")}
<section class="fmt fc tint"><h2>{H}</h2><ul>{c}</ul>{ALL}</section>
<style>
.ft{{max-width:1360px;margin:70px auto 0;padding:14px var(--pad);border-top:1px dashed var(--line);font:400 13px/1.5 var(--sans);color:var(--muted)}}.ft p{{margin:0}}.ft b{{color:var(--earth2);font-weight:500}}
.fmt{{padding:clamp(70px,9vw,120px) var(--pad)}}.fmt>h2{{color:var(--earth);text-align:center;font-size:clamp(34px,4.2vw,62px);margin-bottom:clamp(36px,4.5vw,60px)}}
.fmt ul{{list-style:none;margin:0 auto;padding:0}}.fmt li a{{text-decoration:none;color:inherit;display:grid}}
.fmt li a:hover .fa-n,.fmt li a:hover .fb-n,.fmt li a:hover .fc-n{{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:6px}}
.fmt .link.center{{margin-top:clamp(40px,5vw,60px)}}
.tint{{background:var(--sand2)}}
.fa ul{{max-width:760px}}.fa li+li{{margin-top:30px}}
.fa li a{{grid-template-columns:auto 1fr auto;align-items:baseline;column-gap:14px}}
.fa-n{{font:400 clamp(22px,2.2vw,30px)/1.15 var(--disp);text-transform:uppercase;color:var(--earth2)}}
.fa-dots{{border-bottom:1px dotted #a98d76;transform:translateY(-6px)}}
.fa-p{{font:400 18px/1 var(--serif);color:var(--earth2);white-space:nowrap}}
.fa-l{{grid-column:1/-1;margin-top:6px;font:italic 400 17px/1.5 var(--serif);color:var(--muted)}}
.fb ul{{max-width:1240px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-left:1px solid var(--line)}}
.fb li{{border-right:1px solid var(--line)}}.fb li a{{padding:6px clamp(16px,2vw,32px) 10px;text-align:center;justify-items:center;height:100%;grid-template-rows:auto 1fr auto auto;align-items:center}}
.fb-r{{font:italic 400 16px/1 var(--serif);color:var(--earth)}}
.fb-n{{margin:16px 0 14px;font:400 clamp(22px,2vw,30px)/1.1 var(--disp);text-transform:uppercase;color:var(--earth2);text-wrap:balance}}
.fb-t{{font-size:15px;color:var(--muted)}}.fb-p{{font:400 16px/1.4 var(--serif);color:var(--earth2);margin-top:2px}}
.fc ul{{max-width:1240px;border-bottom:1px solid #cdbfae}}.fc li{{border-top:1px solid #cdbfae}}
.fc li a{{grid-template-columns:minmax(0,1.15fr) minmax(0,1.3fr) minmax(0,.6fr);gap:clamp(18px,3vw,48px);align-items:center;padding:clamp(22px,2.6vw,34px) 0}}
.fc-n{{font:400 clamp(30px,3.6vw,54px)/1 var(--disp);text-transform:uppercase;color:var(--earth2)}}
.fc-l{{font:italic 400 18px/1.5 var(--serif);color:var(--ink)}}.fc-m{{text-align:right;font-size:15px;line-height:1.6;color:var(--muted)}}
@media(max-width:800px){{
.fb ul{{grid-template-columns:repeat(2,minmax(0,1fr));border-left:0}}.fb li{{border-right:0;border-top:1px solid var(--line)}}.fb li:nth-child(odd){{border-right:1px solid var(--line)}}.fb li a{{padding:22px 10px}}
.fc li a{{grid-template-columns:1fr auto;row-gap:8px}}.fc-l{{grid-column:1/-1;grid-row:2}}.fc-m{{grid-row:1;grid-column:2}}
.fa li a{{column-gap:10px}}
}}
</style>"""

html = shell(i, "home", "Tre formati per il menu", "Anteprima: tre formati del menu in prima pagina.", body)
open(os.path.join("anteprima", "menu-formati.html"), "w").write(html)
print("ok")
