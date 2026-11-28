"""Rebuild site/js/maps-data.js: coastlines of the Gulf and the sea route of every trip.

Run from the repository root:  python3 tools/build_maps.py
Needs: pip install shapely numpy  (the coastline data is downloaded the first time into tools/.cache)

Coastlines: GSHHG full resolution (from the basemap-data-hires package), simplified.
Routes: shortest paths through water, kept ~300 m clear of the coast, between the
places listed in ROUTES. Edit ROUTES / C / NAME below, run, then publish site/.
"""
import heapq, json, math, os, subprocess, sys, zipfile, glob
import numpy as np
from shapely.geometry import Point, LineString, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, ".cache")
OUT = os.path.join(HERE, "..", "site", "js", "maps-data.js")

# --- coastline data ----------------------------------------------------------
def coast_files():
    os.makedirs(CACHE, exist_ok=True)
    dat, meta = os.path.join(CACHE, "gshhs_f.dat"), os.path.join(CACHE, "gshhsmeta_f.dat")
    if not (os.path.exists(dat) and os.path.exists(meta)):
        subprocess.check_call([sys.executable, "-m", "pip", "download", "--no-deps", "basemap-data-hires", "-d", CACHE])
        whl = glob.glob(os.path.join(CACHE, "basemap_data_hires-*.whl"))[0]
        z = zipfile.ZipFile(whl)
        for n in ("gshhs_f.dat", "gshhsmeta_f.dat"):
            open(os.path.join(CACHE, n), "wb").write(z.read("mpl_toolkits/basemap_data/" + n))
    return dat, meta

def load_land():
    LON0, LON1, LAT0, LAT1 = 13.33, 14.75, 40.45, 41.0
    B = box(LON0, LAT0, LON1, LAT1)
    dat, meta = coast_files()
    f = open(dat, "rb"); polys = []
    for line in open(meta):
        p = line.split()
        lev, la0, la1, off, nb = int(p[0]), float(p[3]), float(p[4]), int(p[5]), int(p[6])
        if lev != 1 or la1 < LAT0 or la0 > LAT1: continue
        f.seek(off); a = np.frombuffer(f.read(nb), dtype="<f4").reshape(-1, 2).astype(float)
        a[:, 0] = np.where(a[:, 0] > 180, a[:, 0] - 360, a[:, 0])
        m = (a[:, 0] > LON0 - .1) & (a[:, 0] < LON1 + .1) & (a[:, 1] > LAT0 - .1) & (a[:, 1] < LAT1 + .1)
        if not m.any(): continue
        g = Polygon(a).buffer(0).intersection(B)
        if not g.is_empty: polys.append(g)
    return unary_union(polys)

land = load_land()
LAT_REF = 40.75; CX = math.cos(math.radians(LAT_REF)); S = 2000
LONM, LATM = 13.33, 41.0
def P(lon, lat): return ((lon - LONM) * CX * S, (LATM - lat) * S)

# --- sea graph ---------------------------------------------------------------
CLEAR = 0.0035
buf = land.buffer(CLEAR, join_style=2).simplify(0.0006)
nav = land.buffer(CLEAR * 0.55)
nodes = []
for g in getattr(buf, "geoms", [buf]):
    for x, y in list(g.exterior.coords)[:-1]:
        if 13.33 < x < 14.75 and 40.45 < y < 41.0: nodes.append((x, y))
def free(a, b): return not LineString([a, b]).intersects(nav)
def dist(a, b): return math.hypot((a[0] - b[0]) * CX, a[1] - b[1])

def route(a, b):
    if free(a, b): return [a, b]
    pts = nodes + [a, b]; ia, ib = len(pts) - 2, len(pts) - 1
    adj = {}
    def nb(i):
        if i not in adj:
            adj[i] = [(j, dist(pts[i], q)) for j, q in enumerate(pts) if j != i and dist(pts[i], q) < 0.35 and free(pts[i], q)]
        return adj[i]
    D = {ia: 0}; prev = {}; pq = [(0, 0, ia)]
    while pq:
        _, d, i = heapq.heappop(pq)
        if i == ib: break
        if d > D.get(i, 1e9): continue
        for j, w in nb(i):
            nd = d + w
            if nd < D.get(j, 1e9): D[j] = nd; prev[j] = i; heapq.heappush(pq, (nd + dist(pts[j], b), nd, j))
    path = [ib]
    while path[-1] != ia: path.append(prev[path[-1]])
    path = [pts[i] for i in reversed(path)]
    out = [path[0]]; k = 0
    while k < len(path) - 1:                      # string pulling
        j = len(path) - 1
        while j > k + 1 and not free(path[k], path[j]): j -= 1
        out.append(path[j]); k = j
    return out

# --- places (lon, lat on the coast) and names [EN, IT] ----------------------
C = {
 "forio": (13.8570, 40.7387), "imperatore": (13.8531, 40.7119), "sorgeto": (13.8775, 40.6979), "santangelo": (13.8954, 40.6966),
 "maronti": (13.9120, 40.6987), "cartaromana": (13.9613, 40.7241), "castello": (13.9634, 40.7304), "ischiaporto": (13.9450, 40.7462),
 "fungo": (13.8869, 40.7559), "sanmontano": (13.8772, 40.7582), "chiaiolella": (14.0055, 40.7475), "corricella": (14.0300, 40.7604),
 "faraglioni": (14.2587, 40.5424), "marinagrande": (14.2400, 40.5571), "sorrento": (14.3750, 40.6296), "positano": (14.4854, 40.6266),
 "amalfi": (14.6030, 40.6329), "furore": (14.5480, 40.6137), "beverello": (14.2549, 40.8371), "mergellina": (14.2205, 40.8267),
 "ventotene": (13.4333, 40.8013), "ischiaponte": (13.9634, 40.7304),
}
NAME = {
 "forio": ("Forio", "Forio"), "imperatore": ("Punta Imperatore", "Punta Imperatore"), "sorgeto": ("Sorgeto", "Sorgeto"), "santangelo": ("Sant’Angelo", "Sant’Angelo"),
 "maronti": ("Maronti", "Maronti"), "cartaromana": ("Cartaromana", "Cartaromana"), "castello": ("Castello Aragonese", "Castello Aragonese"), "ischiaporto": ("Ischia Porto", "Ischia Porto"),
 "fungo": ("Lacco Ameno", "Lacco Ameno"), "sanmontano": ("San Montano", "San Montano"), "chiaiolella": ("Chiaiolella", "Chiaiolella"), "corricella": ("Corricella", "Corricella"),
 "faraglioni": ("Faraglioni", "Faraglioni"), "marinagrande": ("Marina Grande", "Marina Grande"), "sorrento": ("Sorrento", "Sorrento"), "positano": ("Positano", "Positano"),
 "amalfi": ("Amalfi", "Amalfi"), "furore": ("Furore fjord", "Fiordo di Furore"), "beverello": ("Molo Beverello", "Molo Beverello"), "mergellina": ("Mergellina", "Mergellina"),
 "ventotene": ("Ventotene", "Ventotene"), "ischiaponte": ("Ischia Ponte", "Ischia Ponte"),
}
# Route of each trip (Bookings slug). Prefix  ~ = way back (drawn lighter),  * = passed on the way (small dot, not a numbered stop).
ROUTES = {
 "ischia-round-the-island": ["forio", "*imperatore", "*sorgeto", "*santangelo", "*maronti", "*cartaromana", "*castello", "*ischiaporto", "*fungo", "*sanmontano", "forio"],
 "ischia-half-day": ["forio", "*imperatore", "*sorgeto", "~forio"],
 "the-sunset": ["forio", "*imperatore", "~forio"],
 "sant-angelo-and-ischia-ponte": ["forio", "*imperatore", "santangelo", "*maronti", "ischiaponte", "*ischiaporto", "*fungo", "forio"],
 "ischia-and-procida": ["forio", "*sanmontano", "*fungo", "*ischiaporto", "*chiaiolella", "*corricella", "~forio"],
 "dinner-in-procida": ["forio", "corricella", "~forio"],
 "capri": ["forio", "*faraglioni", "marinagrande", "~forio"],
 "amalfi-and-positano": ["forio", "positano", "amalfi", "~*furore", "~forio"],
 "sorrento": ["forio", "sorrento", "~forio"],
 "ventotene": ["forio", "ventotene", "~forio"],
 "transfer-naples": ["forio", "*mergellina", "beverello"],
 "transfer-procida": ["forio", "corricella"],
 "transfer-capri": ["forio", "marinagrande"],
 "transfer-sorrento": ["forio", "sorrento"],
 "transfer-positano": ["forio", "positano"],
 "transfer-amalfi": ["forio", "amalfi"],
}
LABELS = [("ISCHIA", 13.905, 40.727), ("PROCIDA", 14.018, 40.757), ("CAPRI", 14.232, 40.549),
          ("NAPOLI", 14.25, 40.86), ("SORRENTO", 14.40, 40.64), ("VENTOTENE", 13.42, 40.81), ("VESUVIO", 14.43, 40.82)]

def sea_try(c, r):
    best = None
    for k in range(48):
        a = 2 * math.pi * k / 48
        q = (c[0] + r * math.cos(a) / CX, c[1] + r * math.sin(a))
        if nav.contains(Point(q)): continue
        d = land.distance(Point(q))
        if best is None or d > best[0]: best = (d, q, a)
    return (best[1], best[2]) if best else None
def sea_of(c, r=0.0045):
    for rr in (r, r * 1.5, r * 2, r * 3, r * 4):
        b = sea_try(c, rr)
        if b: return b
    raise SystemExit("no sea near %s" % (c,))
SEA, DIR = {}, {}
for k, c in C.items(): SEA[k], DIR[k] = sea_of(c)

def smooth(pts, n=8):  # same Catmull-Rom as site/js/map.js, to check the drawn line
    if len(pts) < 3: return pts
    Q = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        for t in [j / n for j in range(n)]:
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in range(2)))
    out.append(pts[-1]); return out

data = {"routes": {}}; problems = []
for slug, seq in ROUTES.items():
    keys = [s.lstrip("~*") for s in seq]
    via = {s.lstrip("~*") for s in seq if "*" in s}
    legs = []
    for i in range(len(keys) - 1):
        path = route(SEA[keys[i]], SEA[keys[i + 1]])
        if LineString(smooth(path)).intersects(land): problems.append(slug)
        legs.append({"ret": seq[i + 1].startswith("~"), "ctrl": path})
    seen = []
    for k in keys:
        if k not in seen: seen.append(k)
    allpts = [p for l in legs for p in smooth(l["ctrl"])] + [C[k] for k in seen]
    xs = [p[0] for p in allpts]; ys = [p[1] for p in allpts]
    x0, y0 = P(min(xs), max(ys)); x1, y1 = P(max(xs), min(ys))
    w, h = x1 - x0, y1 - y0; pad = max(w, h) * 0.16 + 22
    if w < 260: x0 -= (260 - w) / 2; w = 260
    vb = [x0 - pad, y0 - pad, w + 2 * pad, h + 2 * pad]
    if vb[2] < vb[3] * 1.35: d = vb[3] * 1.35 - vb[2]; vb[0] -= d / 2; vb[2] += d
    elif vb[3] < vb[2] / 2.2: d = vb[2] / 2.2 - vb[3]; vb[1] -= d / 2; vb[3] += d
    flat = lambda pts: [v for p in pts for v in (round(P(*p)[0]), round(P(*p)[1]))]
    data["routes"][slug] = {
        "vb": [round(v) for v in vb],
        "legs": [flat(l["ctrl"]) for l in legs if not l["ret"]],
        "back": [flat(l["ctrl"]) for l in legs if l["ret"]],
        "stops": [[round(P(*C[k])[0]), round(P(*C[k])[1]), k, round(math.degrees(DIR[k])), 0 if j == 0 else (2 if k in via else 1)] for j, k in enumerate(seen)],
    }

def ring(coords):
    out = []; last = None
    for x, y in (P(*c) for c in coords):
        t = (round(x), round(y))
        if t != last: out.append(t); last = t
    return "M" + " ".join(f"{x} {y}" for x, y in out) + "Z"
parts = []
for g in getattr(land, "geoms", [land]):
    s = g.simplify(0.00045 if g.area < 0.01 else 0.0016)
    if s.is_empty or s.area < 2e-6: continue
    parts.append(ring(s.exterior.coords))
data["land"] = "".join(parts)
data["labels"] = [[n, round(P(lo, la)[0]), round(P(lo, la)[1])] for n, lo, la in LABELS]
data["names"] = NAME

with open(OUT, "w", encoding="utf-8") as f:
    f.write("// Coastlines (GSHHG full resolution, simplified) and the route of each trip, in map units.\n"
            "// Built with tools/build_maps.py: routes follow the sea and stay clear of the coast.\n"
            "export const MAPS = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("written", OUT, "| routes touching land:", problems or "none")
