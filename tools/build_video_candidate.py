"""Preview: Almar's own clips (from the Drive 'Video' folder, now in Wix Media), numbered, to choose where each goes."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import shell
from build_azzurro import apply
V = json.load(open(os.path.join(os.path.dirname(__file__), "video_wix.json")))
src = lambda wid: f"https://video.wixstatic.com/video/600071_{wid}/720p/mp4/file.mp4"
figs = "".join(f'<figure><video src="{src(w)}#t=1" muted loop playsinline controls preload="metadata"></video><figcaption><b>{n}</b> · {name}</figcaption></figure>'
               for n, (name, w) in enumerate(V, 1))
body = f"""<section class="phead"><h1>I vostri video</h1></section>
<section class="plede"><p>I {len(V)} video della cartella Drive, numerati. Accanto al numero c’è il nome del file. Dimmi quali numeri vanno nelle uscite e in quale.</p></section>
<section class="vcand"><div class="vc-grid">{figs}</div></section>
<style>
.vcand{{max-width:1360px;margin:0 auto;padding:40px var(--pad) 90px}}
.vc-grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}}
.vc-grid figure{{margin:0}}.vc-grid video{{width:100%;aspect-ratio:16/9;object-fit:cover;background:var(--sky)}}
.vc-grid figcaption{{margin-top:8px;font-size:14px;color:var(--muted)}}.vc-grid b{{color:var(--earth2);font-weight:500;font-size:18px}}
@media(max-width:800px){{.vc-grid{{grid-template-columns:1fr 1fr}}}}
</style>"""
h = apply("video.html", shell(1, "experiences", "I vostri video", "Anteprima: i video per le uscite.", body))
open(os.path.join(os.path.dirname(__file__), "..", "site", "anteprima", "azzurro", "video.html"), "w").write(h)
print(len(h))
