import cv2, numpy as np, random, sys, json
from draw import clean, sky_mask
from vec import trace
def prep(path, scale):
    im=cv2.imread(path); im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    g=cv2.createCLAHE(2.0,(8,8)).apply(g)
    for _ in range(3): g=cv2.bilateralFilter(g,9,30,9)
    return g
def hatch_segments(mask, angle_deg, spacing, step=1.0, min_len=6, jitter=0.0, seed=0):
    r=random.Random(seed); h,w=mask.shape; a=np.deg2rad(angle_deg)
    dx,dy=np.cos(a),np.sin(a); nx,ny=-dy,dx
    diag=np.hypot(w,h); segs=[]
    cx,cy=w/2,h/2
    for off in np.arange(-diag/2,diag/2,spacing):
        ts=np.arange(-diag/2,diag/2,step)
        xs=cx+nx*off+dx*ts; ys=cy+ny*off+dy*ts
        ok=(xs>=0)&(xs<w-1)&(ys>=0)&(ys<h-1)
        v=np.zeros_like(ts,bool); v[ok]=mask[ys[ok].astype(int),xs[ok].astype(int)]>0
        i=0; n=len(v)
        while i<n:
            if v[i]:
                j=i
                while j<n and v[j]: j+=1
                if (j-i)*step>=min_len: segs.append((xs[i],ys[i],xs[j-1],ys[j-1]))
                i=j
            else: i+=1
    return segs
def build(name, path, horizon, scale=2, blur=14, th=222, t1=85, t2=50, spacing=6, angle=-35, min_area=40, sea_rows=11, seed=1, width=1000, extra_mask=None, horizon_line=True, crop_top=0.0):
    g=prep(path,scale); h,w=g.shape
    inv=255-g; b=cv2.GaussianBlur(inv,(0,0),blur*scale/2)
    sk=cv2.divide(g,255-b,scale=256)
    lines=np.where(sk<th,255,0).astype(np.uint8); lines=clean(lines,min_area*scale)
    sky=sky_mask(path,scale,horizon)
    hy=int(horizon*h)
    keep=np.ones((h,w),np.uint8)*255; keep[sky>0]=0; keep[hy:,:]=0
    if extra_mask: keep=extra_mask(keep)
    lines[keep==0]=0
    gs=cv2.GaussianBlur(g,(0,0),3*scale)
    m1=((gs<t1)&(keep>0)).astype(np.uint8); m2=((gs<t2)&(keep>0)).astype(np.uint8)
    s=width/w; H=hy*s
    outline=trace(lines,s=s,turd=10)
    f=lambda v: f"{v*s:.1f}"
    h1=hatch_segments(m1,angle,spacing*scale,min_len=4*scale,seed=seed)
    h2=hatch_segments(m2,angle+70,spacing*scale,min_len=4*scale,seed=seed+1)
    hd=' '.join(f"M{f(a)} {f(b)}L{f(c)} {f(d)}" for a,b,c,d in h1+h2)
    # sea
    r=random.Random(seed); sp=[]
    for i in range(sea_rows or 0):
        t=i/(sea_rows-1); y=H+6+t**1.6*120
        for _ in range(r.randint(2,5) if i<4 else r.randint(1,3)):
            L=width*r.uniform(0.05,0.16)*(1-0.3*t); xs=r.uniform(0,width-L); k=r.randint(2,5); sg=L/k; amp=r.uniform(1.5,3.2)
            d=f"M{xs:.1f} {y+r.uniform(-2,2):.1f}"
            for j in range(k): d+=f"q{sg/2:.1f} {-amp if j%2==0 else amp:.1f} {sg:.1f} 0"
            sp.append(d)
    VB=H+132
    body=(f'<path d="{outline}" fill="currentColor"/>'
          f'<path d="{hd}" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/>'
          +(f'<path d="M0 {H:.1f}H{width}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>' if horizon_line else '')
          +(f'<path d="{" ".join(sp)}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>' if sea_rows else ''))
    if not sea_rows: VB=H
    y0=crop_top*h*s
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0:.0f} {width} {VB-y0:.0f}" fill="none" color="#23406B">{body}</svg>'
    open(name+'.svg','w').write(svg); return len(svg)
