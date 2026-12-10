"""Draws the footer pattern: original hand-drawn sea motifs, one tile, ivory line on transparent."""
import math, random, os
random.seed(7)
def wob(pts, j=1.1):
    return [(x + random.uniform(-j, j), y + random.uniform(-j, j)) for x, y in pts]
def path(pts, close=False):
    pts = wob(pts)
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d += f" Q{x0:.1f} {y0:.1f} {(x0+x1)/2:.1f} {(y0+y1)/2:.1f}"
    d += f" L{pts[-1][0]:.1f} {pts[-1][1]:.1f}" + (" Z" if close else "")
    return f'<path d="{d}"/>'
def circle(cx, cy, r, n=28, a0=0):
    return [(cx + r*math.cos(a0+2*math.pi*k/n), cy + r*math.sin(a0+2*math.pi*k/n)) for k in range(n+1)]

def stella():  # starfish
    pts = []
    for k in range(11):
        a = -math.pi/2 + k*math.pi/5
        r = 46 if k % 2 == 0 else 17
        pts.append((50 + r*math.cos(a), 50 + r*math.sin(a)))
    out = [path(pts, True)]
    for k in range(5):
        a = -math.pi/2 + k*2*math.pi/5
        out += [f'<circle cx="{50+r*math.cos(a):.1f}" cy="{50+r*math.sin(a):.1f}" r="1.6" class="f"/>' for r in (14, 22, 30)]
    return out
def riccio():  # sea urchin shell, from above
    out = [path(circle(50, 50, 44), True), path(circle(50, 50, 8, 14), True)]
    for k in range(10):
        a = k*2*math.pi/10
        out += [f'<circle cx="{50+r*math.cos(a):.1f}" cy="{50+r*math.sin(a):.1f}" r="1.4" class="f"/>' for r in (16, 24, 32, 39)]
    return out
def ventaglio():  # scallop shell
    top = [(50 + 44*math.cos(a), 62 - 44*math.sin(a)) for a in [math.pi*k/16 for k in range(17)]]
    out = [path([(50, 92)] + top + [(50, 92)])]
    for k in range(1, 8):
        a = math.pi*k/8
        out.append(path([(50, 90), (50 + 42*math.cos(a), 63 - 42*math.sin(a))]))
    out.append(path([(36, 92), (42, 84), (58, 84), (64, 92)]))
    return out
def pesce():
    body = [(10, 50), (25, 36), (48, 32), (70, 40), (80, 50), (70, 60), (48, 68), (25, 64), (10, 50)]
    out = [path(body, True), path([(80, 50), (95, 36), (91, 50), (95, 64), (80, 50)], True)]
    out += [path([(x, 38), (x - 4, 50), (x, 62)]) for x in (34, 46, 58)]
    out.append('<circle cx="20" cy="47" r="2" class="f"/>')
    return out
def ombrellone():
    canopy = [(8, 40), (20, 22), (50, 12), (80, 22), (92, 40)]
    edge = []
    for k in range(7):
        x0 = 8 + k*12
        edge += [(x0, 40), (x0 + 6, 46), (x0 + 12, 40)]
    out = [path(canopy), path(edge), path([(50, 12), (50, 96)]), path([(50, 13), (36, 40)]), path([(50, 13), (64, 40)])]
    return out
def calice():  # glass with a lemon slice
    out = [path([(18, 18), (82, 18), (54, 52), (46, 52), (18, 18)], True), path([(50, 52), (50, 86)]),
           path([(30, 90), (50, 86), (70, 90)]), path([(28, 30), (72, 30)])]
    out.append(path([(70, 18), (74, 8), (86, 6), (92, 14), (86, 22)]))
    return out
def limone():  # half slice
    arc = [(50 + 42*math.cos(a), 40 + 42*math.sin(a)) for a in [math.pi*k/16 for k in range(17)]]
    inner = [(50 + 34*math.cos(a), 40 + 34*math.sin(a)) for a in [math.pi*k/16 for k in range(17)]]
    out = [path([(8, 40)] + arc[::-1][::-1] + [(8, 40)]), path(inner)]
    for k in range(1, 6):
        a = math.pi*k/6
        out.append(path([(50, 42), (50 + 32*math.cos(a), 40 + 32*math.sin(a))]))
    out.append(path([(8, 40), (92, 40)]))
    return out
def corallo():
    out = [path([(50, 96), (50, 60), (36, 40), (30, 18)]), path([(50, 60), (66, 42), (70, 16)]),
           path([(36, 40), (20, 32), (14, 14)]), path([(66, 42), (84, 34), (88, 18)]),
           path([(50, 72), (30, 66), (20, 54)]), path([(50, 76), (72, 70), (82, 58)]), path([(42, 50), (46, 26)])]
    return out

motifs = [stella, riccio, ventaglio, pesce, ombrellone, calice, limone, corallo]
# scatter on a 480 tile, 3 columns x 3 rows minus one, rotations
spots = [(20, 20, -12), (180, 10, 8), (330, 40, -4), (90, 170, 16), (260, 180, -10), (368, 196, 6), (10, 330, 4), (170, 330, -14), (330, 350, 10)]
g = []
for (x, y, r), m in zip(spots, motifs + [stella]):
    g.append(f'<g transform="translate({x} {y}) rotate({r} 50 50) scale(.9)">{"".join(m())}</g>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 480" width="480" height="480">'
       '<style>path{fill:none;stroke:#f8f4ea;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}.f{fill:#f8f4ea;stroke:none}</style>'
       f'<g opacity=".15">{"".join(g)}</g></svg>')
open(os.path.join(os.path.dirname(__file__), "..", "site", "img", "segni", "fondale.svg"), "w").write(svg)
print(len(svg))
