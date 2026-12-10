"""Preview of the 'azzurro' direction: the built home pages re-dressed (cobalt, signs, sun logo)."""
import re, os
os.chdir(os.path.join(os.path.dirname(__file__), "..", "site", "anteprima"))
FONTS = "family=Libre+Caslon+Display&"
SIGNS = ["onde", "conchiglia", "limone", "sole"]  # Ischia e Procida, Capri, Amalfi (lemons), sunset
for src, dst, other, i in (("it.html", "azzurro-it.html", "azzurro-en.html", 1), ("index.html", "azzurro-en.html", "azzurro-it.html", 0)):
    h = open(src).read()
    h = h.replace(FONTS, "family=Marcellus&family=Pinyon+Script&" + FONTS)
    h = re.sub(r'(<link rel="stylesheet" href="/css/sabbia.css\?v=\d+">)', r'\1\n<link rel="stylesheet" href="/css/azzurro.css?v=1">', h)
    h = h.replace('<a class="logo" href="it.html"', f'<a class="logo" href="{dst}"').replace('<a class="logo" href="index.html"', f'<a class="logo" href="{dst}"')
    h = h.replace('<span>Almar</span>', '<i class="segno sole" aria-hidden="true"></i><span>Almar</span>', 1)
    h = re.sub(r'<a href="(index|it)\.html" lang="(en|it)" hreflang', f'<a href="{other}" lang="\\2" hreflang', h)
    h = h.replace("<br>dal mare</h1>", '<br><span class="script">dal mare</span></h1>').replace("<br>from the sea</h1>", '<br><span class="script">from the sea</span></h1>')
    h = h.replace('<section class="intro">\n<h2>', '<section class="intro">\n<i class="segno sole" aria-hidden="true"></i>\n<h2>')
    for n in SIGNS:
        h = re.sub(r'<span class="fav-r">[IV]+</span>', f'<i class="segno {n}" aria-hidden="true"></i>', h, count=1)
    h = h.replace('<p class="foot-word">', '<i class="segno sole" aria-hidden="true"></i>\n<p class="foot-word">')
    h = h.replace("<title>", "<title>Azzurro · ", 1)
    open(dst, "w").write(h)
    print(dst, len(h))
