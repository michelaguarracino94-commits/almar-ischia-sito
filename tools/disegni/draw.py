import cv2, numpy as np
def clean(mask, min_area):
    n,lab,st,_=cv2.connectedComponentsWithStats(mask,8)
    keep=np.zeros(n,bool); keep[1:]=st[1:,cv2.CC_STAT_AREA]>=min_area
    return np.where(keep[lab],255,0).astype(np.uint8)
def ink(path, horizon=None, scale=2, blur=10, th=232, hatch=(95,60), spacing=7, min_area=40, sky_cut=None):
    im=cv2.imread(path); im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    g=cv2.createCLAHE(2.0,(8,8)).apply(g)
    for _ in range(3): g=cv2.bilateralFilter(g,9,30,9)
    h,w=g.shape
    inv=255-g; b=cv2.GaussianBlur(inv,(0,0),blur*scale/2)
    sk=cv2.divide(g,255-b,scale=256)
    lines=np.where(sk<th,255,0).astype(np.uint8)
    lines=clean(lines,min_area*scale)
    # hatching for shadows
    yy,xx=np.mgrid[0:h,0:w]
    sp=spacing*scale
    d1=((xx+yy)%sp)<max(1,scale*1.1)
    d2=((xx-yy)%sp)<max(1,scale*1.1)
    gs=cv2.GaussianBlur(g,(0,0),3*scale)
    hat=np.zeros_like(g)
    hat[(gs<hatch[0])&d1]=255
    hat[(gs<hatch[1])&d2]=255
    out=cv2.bitwise_or(lines,hat)
    if horizon is not None:
        hy=int(horizon*h); out[hy:,:]=0
    if sky_cut is not None:
        out[:int(sky_cut*h),:]=0
    return out

def sky_mask(path, scale=2, horizon=None):
    im=cv2.imread(path); im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,S,V=cv2.split(hsv)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    mu=cv2.blur(g,(15,15)); sd=np.sqrt(np.maximum(cv2.blur(g*g,(15,15))-mu*mu,0))
    cand=(((H>=85)&(H<=135))|(S<40))&(V>110)&(sd<14)
    cand=cand.astype(np.uint8)*255
    h,w=cand.shape
    if horizon is not None: cand[int(horizon*h):,:]=0
    # keep components touching top edge
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,4)
    top=set(np.unique(lab[0,:]))-{0}
    sky=np.isin(lab,list(top)).astype(np.uint8)*255
    sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    return sky
def drawing(path, horizon, **kw):
    out=ink(path,horizon=horizon,**kw)
    sky=sky_mask(path,kw.get('scale',2),horizon)
    out[sky>0]=0
    return out
