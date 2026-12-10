"""Third preview: the azzurro pages, same layouts and drawings, in the sand colours.
Copies anteprima/azzurro/*.html into anteprima/sabbia-forme/ adding one stylesheet; the same step runs online."""
import os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "site", "anteprima", "azzurro")
DST = os.path.join(HERE, "..", "site", "anteprima", "sabbia-forme")
A = '<link rel="stylesheet" href="/css/azzurro.css?v=7">'
B = A + '\n<link rel="stylesheet" href="/css/sabbia-colori.css?v=2">'
def apply(h):
    assert h.count(A) == 1
    return h.replace(A, B)
if __name__ == "__main__":
    os.makedirs(DST, exist_ok=True)
    for f in sorted(x for x in glob.glob(os.path.join(SRC, "*.html")) if not x.endswith("video.html")):
        open(os.path.join(DST, os.path.basename(f)), "w").write(apply(open(f).read()))
    print(len(os.listdir(DST)), "pages")
