"""Three more previews from the azzurro pages, one per palette (ardesia, cipria, acqua),
Colours plus the Venice-style layout (venezia.css): alternating white/sky sections, text cards resting on photos, a drawing in every section. The same step runs online."""
import os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "site", "anteprima", "azzurro")
PALETTES = ["ardesia", "cipria", "acqua"]
V = "2"
V2 = "10"
V_ = "https://video.wixstatic.com/video/600071_"
def vid(i): return V_ + i + "/720p/mp4/file.mp4"
# boat clips from the Drive folder (numbers on anteprima/azzurro/video.html): 15, 13, 7, 12 in the centre; 11 left; 10 right
CENTRE = ["822543a2184949d8b04ef7e83958833b", "3c138e336c45498681b1ae01aeb95dee", "6fe7775adab741ccad05b719232bd6d6", "9922cfa0e3b1402884e1adb6dc64657e"]
SIDES = ('<video class="hero-side l" autoplay muted loop playsinline preload="auto" aria-hidden="true"><source src="' + vid("196c0279cbd3469da652a9525498aee0") + '" type="video/mp4"></video>'
         '<video class="hero-side r" autoplay muted loop playsinline preload="auto" aria-hidden="true"><source src="' + vid("74ae797cd12f4ca7ac1f2cce9150eee3") + '" type="video/mp4"></video>')
HERO_JS = ('<script>(()=>{const v=document.querySelector(".hero-v");if(!v)return;const all=[...document.querySelectorAll(".hero video")];'
           'if(matchMedia("(prefers-reduced-motion: reduce)").matches){all.forEach(x=>{x.removeAttribute("autoplay");x.pause()});return}'
           'const c=v.dataset.clips.split(" ");let i=0;v.addEventListener("ended",()=>{i=(i+1)%c.length;v.src=c[i];v.play().catch(()=>{})})})();</script>')
HERO_IMG = re.compile(r'<img src="([^"]+)" alt="([^"]+)" fetchpriority="high">')
FONTS_OLD = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Jost:wght@300;400;500&display=swap">'
FONTS_NEW = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Figtree:wght@300..600&display=swap">'
             '\n<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=gambetta@400,500,401,501&display=swap">')
def apply(h, p):
    assert h.count("</head>") == 1
    h = h.replace("</head>", f'<link rel="stylesheet" href="/css/palette-{p}.css?v={V}">\n<link rel="stylesheet" href="/css/venezia.css?v={V2}">\n<link rel="stylesheet" href="/css/caratteri.css?v=1">\n</head>')
    h = h.replace(FONTS_OLD, FONTS_NEW, 1)
    if '<div class="hero-logo">' in h:
        h = HERO_IMG.sub(lambda m: '<video class="hero-v" autoplay muted playsinline preload="auto" poster="' + m.group(1) + '" aria-label="' + m.group(2)
                         + '" data-clips="' + " ".join(vid(x) for x in CENTRE) + '"><source src="' + vid(CENTRE[0]) + '" type="video/mp4"></video>', h, count=1)
        h = h.replace('<div class="hero-logo">', SIDES + '\n<div class="hero-logo">', 1)
        h = h.replace('</section>', '</section>' + HERO_JS, 1)
    if '<span aria-current="page">America’s Cup</span></nav><h1>' in h:
        h = h.replace('</nav><h1>', '</nav><i class="segno barca" aria-hidden="true"></i><h1>', 1)
    SP = '<i class="segno spirale deco deco-spirale" aria-hidden="true"></i>'
    if SP in h:  # spiral inside the card, in the empty corner beside the title
        h = h.replace(SP, '', 1).replace('<div class="split-txt">', '<div class="split-txt"><i class="segno spirale card-s" aria-hidden="true"></i>', 1)
    h = h.replace('<div class="lbl-in">', '<div class="lbl-in"><i class="segno stella lbl-s" aria-hidden="true"></i>', 1)
    return h
if __name__ == "__main__":
    for p in PALETTES:
        dst = os.path.join(HERE, "..", "site", "anteprima", p)
        os.makedirs(dst, exist_ok=True)
        for f in sorted(x for x in glob.glob(os.path.join(SRC, "*.html")) if not x.endswith("video.html")):
            open(os.path.join(dst, os.path.basename(f)), "w").write(apply(open(f).read(), p))
        print(p, len(os.listdir(dst)), "pages")
