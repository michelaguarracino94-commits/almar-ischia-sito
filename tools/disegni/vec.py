import potrace, numpy as np, cv2, random, math
def trace(mask, s=1.0, turd=6):
    bm=potrace.Bitmap(~(mask>0))
    p=bm.trace(turdsize=turd, alphamax=1.1, opticurve=True, opttolerance=0.4)
    out=[]
    f=lambda v: f"{v*s:.1f}".rstrip('0').rstrip('.')
    for c in p:
        sp=c.start_point; d=[f"M{f(sp.x)} {f(sp.y)}"]
        for seg in c.segments:
            if seg.is_corner: d.append(f"L{f(seg.c.x)} {f(seg.c.y)}L{f(seg.end_point.x)} {f(seg.end_point.y)}")
            else: d.append(f"C{f(seg.c1.x)} {f(seg.c1.y)} {f(seg.c2.x)} {f(seg.c2.y)} {f(seg.end_point.x)} {f(seg.end_point.y)}")
        d.append('Z'); out.append(''.join(d))
    return ''.join(out)
def sea(x0,x1,y0,y1,seed=1,rows=9,sw=2.2):
    r=random.Random(seed); paths=[]
    for i in range(rows):
        t=i/(rows-1); y=y0+(y1-y0)*(t**1.35)
        n=r.randint(2,4) if i<3 else r.randint(1,3)
        for _ in range(n):
            L=(x1-x0)*r.uniform(0.08,0.22)*(1-0.4*t); xs=r.uniform(x0,x1-L)
            amp=r.uniform(1.2,2.6)*(1+t); k=r.randint(2,4); seg=L/k
            d=f"M{xs:.1f} {y:.1f}"
            for j in range(k): d+=f"q{seg/2:.1f} {-amp if j%2==0 else amp:.1f} {seg:.1f} 0"
            paths.append(d)
    return f'<path d="{" ".join(paths)}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round"/>'
