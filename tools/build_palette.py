"""Three more previews from the azzurro pages, one per palette (ardesia, cipria, acqua),
ardesia also gets the framed text boxes over photos and patterns (cornice.css); cipria and acqua only change colours. The same step runs online."""
import os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "site", "anteprima", "azzurro")
PALETTES = ["ardesia", "cipria", "acqua"]
V = "1"
def apply(h, p):
    assert h.count("</head>") == 1
    if p != "ardesia":  # cipria and acqua: colours only
        return h.replace("</head>", f'<link rel="stylesheet" href="/css/palette-{p}.css?v={V}">\n</head>')
    h = h.replace("</head>", f'<link rel="stylesheet" href="/css/palette-{p}.css?v={V}">\n<link rel="stylesheet" href="/css/cornice.css?v={V}">\n</head>')
    h = re.sub(r'(<section class="close">.*?</section>)', r'<div class="close-wrap">\1</div>', h, flags=re.S)
    return h
if __name__ == "__main__":
    for p in PALETTES:
        dst = os.path.join(HERE, "..", "site", "anteprima", p)
        os.makedirs(dst, exist_ok=True)
        for f in sorted(x for x in glob.glob(os.path.join(SRC, "*.html")) if not x.endswith("video.html")):
            open(os.path.join(dst, os.path.basename(f)), "w").write(apply(open(f).read(), p))
        print(p, len(os.listdir(dst)), "pages")
