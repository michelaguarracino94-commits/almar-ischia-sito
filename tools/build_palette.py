"""Three more previews from the azzurro pages, one per palette (ardesia, cipria, acqua),
Colours plus the Venice-style layout (venezia.css): alternating white/sky sections, text cards resting on photos, a drawing in every section. The same step runs online."""
import os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "site", "anteprima", "azzurro")
PALETTES = ["ardesia", "cipria", "acqua"]
V = "1"
M = "https://static.wixstatic.com/media/600071_"
SIDES = ('<img class="hero-side l" src="' + M + 'e8e0658eea3441dbb8245157f6858364~mv2.jpg/v1/fill/w_700,h_1100,q_80/citara.jpg" alt="" aria-hidden="true">'
         '<img class="hero-side r" src="' + M + '6503c4bc7e79487f8f351cbbf72bc566~mv2.jpg/v1/fill/w_700,h_1100,q_80/cartaromana.jpg" alt="" aria-hidden="true">')
def apply(h, p):
    assert h.count("</head>") == 1
    h = h.replace("</head>", f'<link rel="stylesheet" href="/css/palette-{p}.css?v={V}">\n<link rel="stylesheet" href="/css/venezia.css?v={V}">\n</head>')
    h = h.replace('<div class="hero-logo">', SIDES + '\n<div class="hero-logo">', 1)
    h = h.replace('<div class="lbl-in">', '<div class="lbl-in"><i class="segno stella lbl-s" aria-hidden="true"></i>', 1)
    return h
if __name__ == "__main__":
    for p in PALETTES:
        dst = os.path.join(HERE, "..", "site", "anteprima", p)
        os.makedirs(dst, exist_ok=True)
        for f in sorted(x for x in glob.glob(os.path.join(SRC, "*.html")) if not x.endswith("video.html")):
            open(os.path.join(dst, os.path.basename(f)), "w").write(apply(open(f).read(), p))
        print(p, len(os.listdir(dst)), "pages")
