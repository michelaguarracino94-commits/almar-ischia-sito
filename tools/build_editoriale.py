"""Editorial layer for the azzurro preview (and so for sabbia-forme, copied from it).

Adds, on every page: the Cormorant Garamond + Jost fonts, editoriale.css, the right rail
("Plan your day"), the outings under "The outings" in the full-screen menu, the closing
"Local, by local" block before the footer, and a label over the footer links.
Runs after build_azzurro.py has written site/anteprima/azzurro/, before build_sabbia_forme.py.
"""
import os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "site", "anteprima", "azzurro")

OUTINGS = [
    ("ischia-round-the-island", "Ischia, round the island", "Ischia, il giro dell’isola"),
    ("ischia-and-procida", "Ischia and Procida", "Ischia e Procida"),
    ("capri", "Capri", "Capri"),
    ("amalfi-and-positano", "Amalfi and Positano", "Amalfi e Positano"),
    ("sorrento", "Sorrento", "Sorrento"),
    ("ventotene", "Ventotene", "Ventotene"),
    ("ischia-half-day", "Ischia, half a day", "Ischia, mezza giornata"),
    ("sant-angelo-and-ischia-ponte", "Sant’Angelo and Ischia Ponte", "Sant’Angelo e Ischia Ponte"),
    ("the-sunset", "The sunset", "Il tramonto"),
    ("dinner-in-procida", "Dinner in Procida", "Cena a Procida"),
]

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500'
         '&family=Jost:wght@300;400;500&display=swap">')
CSS_AFTER = re.compile(r'(<link rel="stylesheet" href="/css/azzurro\.css\?v=\d+">)')
EDIT = '<link rel="stylesheet" href="/css/editoriale.css?v=10">'


def apply(h, name):
    it = '<html lang="it">' in h
    T = lambda en, itx: itx if it else en
    exp = "esperienza.html" if it else "experience.html"
    carta = "esperienze.html" if it else "experiences.html"
    outing_page = name in ("esperienza.html", "experience.html")

    h, n = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?[^"]*">', FONTS, h, count=1)
    assert n == 1, name
    h, n = CSS_AFTER.subn(r'\1\n' + EDIT, h, count=1)
    assert n == 1, name

    cta = "#book" if outing_page else carta
    rail = (f'<a class="rail-r" href="{cta}"><span class="rail-c" aria-hidden="true">→</span>'
            f'<span class="rail-t">{T("Plan your day", "Organizza la tua giornata")}</span></a>')
    h = h.replace("</header>", "</header>\n" + rail, 1)

    main_nav = '<nav aria-label="Principale">' if it else '<nav aria-label="Main">'
    i = h.index(main_nav)
    j = h.index("</a>", i) + 4  # after the first link (the outings)
    sub = "".join(f'<a href="{exp}?slug={s}">{T(en, itx)}</a>' for s, en, itx in OUTINGS)
    h = h[:j] + f'<span class="nav-sub">{sub}</span>' + h[j:]
    k = h.index("</nav>", j)
    h = h[:k] + '<p class="nav-tag">Local, <i>by local</i> · Marina di Forio</p>' + h[k:]

    M = "https://static.wixstatic.com/media/600071_"
    r1 = ["557582cecb4a44388309e799884bf1c7", "e8e0658eea3441dbb8245157f6858364", "6503c4bc7e79487f8f351cbbf72bc566",
          "daddb528b5a94c509d0503526f1b348d", "f19874adaf8d41bbb50abd360c13e9f4", "636aa4dc6f274e4581b12911e3dd338f"]
    r2 = ["ce714eed02f944c786151b26fa0f57c5", "d63acceb66444a50bfe1fffad806ca21", "537e4c340eca4825b9718d64f55ac874",
          "9a7e1ef578df4eadb418b7c269853fca", "b168e3354b034906acdd7d9b87656453", "ad578374e2b842e292e7218db9fa09c0"]
    row = lambda ids: "".join(f'<img src="{M}{x}~mv2.jpg/v1/fill/w_480,h_600,q_80/p.jpg" alt="" loading="lazy" decoding="async">' for x in ids * 2)
    close = (f'<section class="lbl"><div class="lbl-ph" aria-hidden="true"><div class="lbl-row">{row(r1 + r2)}</div></div><div class="lbl-in">'
             f'<p class="lbl-k">{T("From Marina di Forio", "Da Marina di Forio")}</p>'
             f'<h2 class="lbl-t">Local, <i>by local</i></h2>'
             f'<p class="lbl-p">{T("Ischia and the Gulf from the sea, with people who live here.", "Ischia e il Golfo visti dal mare, con chi ci vive.")}</p>'
             f'<a class="lbl-b" href="{cta}">{T("Plan your day", "Organizza la tua giornata")} <span aria-hidden="true">→</span></a></div></section>\n')
    h = h.replace('<footer class="foot">', close + '<footer class="foot">', 1)
    foot_nav = '<nav aria-label="Piè di pagina">' if it else '<nav aria-label="Footer">'
    assert foot_nav in h, name
    h = h.replace(foot_nav, f'<p class="foot-k">{T("Explore the site", "Naviga sul sito")}</p>' + foot_nav, 1)
    if name in ("index.html", "it.html"):
        logo = ('<div class="hero-logo"><i class="segno sole" aria-hidden="true"></i>'
                '<span>Almar</span><small>Ischia</small></div>')
        h = re.sub(r'(<section class="hero">\n<img [^>]*>)', lambda m: m.group(1) + "\n" + logo, h, count=1)
        assert 'class="hero-logo"' in h, name
        # the favourites take the place of the intro, which goes
        intro = re.search(r'<section class="intro">.*?</section>\n?', h, re.S)
        fav = re.search(r'<section class="fav">.*?</section>\n?', h, re.S)
        assert intro and fav and intro.start() < fav.start(), name
        h = h[:intro.start()] + fav.group(0) + h[intro.end():fav.start()] + h[fav.end():]
        for sec, sign in (('<section class="split">', "spirale"), ('<section class="boat">', "onda"), ('<section class="close">', "cavalluccio")):
            assert sec in h, (name, sec)
            h = h.replace(sec, sec + f'<i class="segno {sign} deco deco-{sign}" aria-hidden="true"></i>', 1)
    # chapters rise in when they come into view (photos settle, text slides over them)
    js = ('<script>(()=>{const q=document.querySelectorAll(".split,.fav,.boat,.close,.lbl,.xa-foto");if(!q.length||!("IntersectionObserver" in window)||'
          'matchMedia("(prefers-reduced-motion: reduce)").matches)return;const o=new IntersectionObserver(e=>{for(const x of e)if(x.isIntersecting){'
          'x.target.classList.remove("wait");o.unobserve(x.target)}},{threshold:.2});q.forEach(s=>{s.classList.add("wait");o.observe(s)})})();</script>')
    h = h.replace("</body>", js + "\n</body>", 1)
    return h


def main():
    n = 0
    for f in sorted(glob.glob(os.path.join(DIR, "*.html"))):
        name = os.path.basename(f)
        if name == "video.html":
            continue
        h = apply(open(f).read(), name)
        open(f, "w").write(h)
        n += 1
    print(n, "pages with the editorial layer")


if __name__ == "__main__":
    main()
