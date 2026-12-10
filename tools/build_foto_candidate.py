"""Preview: candidate destination photos (Unsplash License) next to the photo in use today."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import shell, M, P
os.chdir(os.path.join(os.path.dirname(__file__), "..", "site"))
U = "https://images.unsplash.com/photo-"
Q = "?auto=format&fit=crop&w=900&q=75"
C = [  # destination, key of today's photo, [(number, unsplash id, author)]
    ("Procida, la Corricella", "pr", [(1, "1786125800935-6db298816e09", "Chris Weiher"), (2, "1627300190235-032453024295", "Nataliya Melnychuk")]),
    ("Capri, i Faraglioni", "ca", [(3, "1779986515019-be9735870af3", "Nicholas Martinelli"), (4, "1793485506126-bc41dcb74f38", "Giorgio Scavalli Veccia")]),
    ("Positano", "po", [(5, "1782053491999-85c02ee9ef60", "Rafael Peier")]),
    ("Amalfi", "am", [(6, "1784902750385-559d1d4bdc36", "Michael Hamments"), (7, "1792574604184-967148d487b3", "Louis Davis")]),
    ("Ischia, il Castello Aragonese", "cs", [(8, "1786366065218-fc26a9a2cab8", "Nataliya Melnychuk"), (9, "1792574578854-4fa7553ecdd2", "Louis Davis")]),
    ("Ischia, Sant’Angelo", "sa", [(10, "1787129083129-a1bea706dbc6", "Elly Ch.")]),
]
rows = ""
for name, k, cands in C:
    figs = f'<figure class="fc-now"><img src="{M}{P[k]}" alt="{name}, foto attuale" loading="lazy"><figcaption>Oggi</figcaption></figure>'
    figs += "".join(f'<figure><img src="{U}{i}{Q}" alt="{name}, proposta {n}" loading="lazy"><figcaption><b>{n}</b> · foto di {a}</figcaption></figure>' for n, i, a in cands)
    rows += f'<section class="fcand"><h2>{name}</h2><div class="fc-row">{figs}</div></section>'
body = f"""<section class="phead"><h1>Foto delle destinazioni</h1></section>
<section class="plede"><p>A sinistra la foto di oggi, poi le proposte numerate. Dimmi i numeri che scegli.</p></section>
{rows}
<style>
.fcand{{max-width:1360px;margin:0 auto;padding:40px var(--pad) 30px;border-top:1px solid var(--line)}}
.fcand h2{{font-size:clamp(24px,2.4vw,34px);color:var(--earth);margin-bottom:22px}}
.fc-row{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}
.fc-row figure{{margin:0}}.fc-row img{{width:100%;aspect-ratio:4/3;object-fit:cover;background:var(--sand2)}}
.fc-row figcaption{{margin-top:8px;font-size:14px;color:var(--muted)}}.fc-row b{{color:var(--earth2);font-weight:500;font-size:17px}}
.fc-now img{{filter:saturate(.85)}}
@media(max-width:800px){{.fc-row{{grid-template-columns:1fr 1fr}}}}
</style>
<p class="small" style="text-align:center;margin:40px auto 80px;color:var(--muted)">Tutte le proposte sono su Unsplash con licenza gratuita, anche per uso commerciale.</p>"""
open("anteprima/foto-candidate.html", "w").write(shell(1, "journal", "Foto delle destinazioni", "Anteprima: foto proposte per le destinazioni.", body))
print("ok")
