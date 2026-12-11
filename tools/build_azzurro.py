"""The azzurro preview: every built page re-dressed by tools/azzurro_rules.json into anteprima/azzurro/.
The same rules run online (in the upload script), so the two copies always match."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "site", "anteprima")
DST = os.path.join(SRC, "azzurro")
RULES = json.load(open(os.path.join(HERE, "azzurro_rules.json")))
PAGES = sorted(f for f in os.listdir(SRC) if f.endswith(".html") and not f.startswith(("azzurro", "foto-", "menu-")))
def apply(name, h):
    for kind, a, b in RULES["all"] + RULES.get(name, []):
        if kind == "s":
            h = h.replace(a, b, 1) if a in ("<span>Almar</span>",) else h.replace(a, b)
        else:
            h = re.sub(a, b.replace("$1", r"\1").replace("$2", r"\2"), h)
    return h
if __name__ == "__main__":
    os.makedirs(DST, exist_ok=True)
    for p in PAGES:
        open(os.path.join(DST, p), "w").write(apply(p, open(os.path.join(SRC, p)).read()))
    print(len(PAGES), "pages")
    import build_carta_azzurro  # the sea menu has its own layout in azzurro
    build_carta_azzurro.main()
    import build_editoriale  # rails, full-screen menu, closing "Local, by local" block
    build_editoriale.main()
