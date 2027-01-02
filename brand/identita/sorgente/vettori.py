"""Almar · disegni con i contorni puliti e logo in tracciati.
Legge i disegni originali (SEGNI), li ammorbidisce senza cambiarne la forma e scrive:
  ../disegni/*.svg   ../logo/*.svg   segni.json (tracciati per gli altri script)
Uso: python3 vettori.py <cartella site/img dei disegni originali>"""
import sys,re,json,math,os
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
SRC=sys.argv[1]; Q=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(Q,'..')
COL=dict(blu='#13233A',bianco='#F6F6F4',ottone='#A8834B',teak='#7A5236',golfo='#3D5A80',foschia='#A9BDC6')

def rdp(P,e):
    if len(P)<3: return P
    a,b=P[0],P[-1]; d=b-a; n=np.hypot(*d) or 1e-9
    k=np.abs((P[:,0]-a[0])*d[1]-(P[:,1]-a[1])*d[0])/n if n>1e-6 else np.hypot(*(P-a).T)
    i=int(k.argmax())
    return np.vstack([rdp(P[:i+1],e)[:-1],rdp(P[i:],e)]) if k[i]>e else np.array([a,b])
def smooth(poly,size,sig):
    P=np.array(poly,float)
    if np.allclose(P[0],P[-1]): P=P[:-1]
    if len(P)<3: return None
    C=np.vstack([P,P[:1]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))]; L=s[-1]
    st=size/420; n=max(12,int(L/st)); t=np.linspace(0,L,n,endpoint=False)
    X=np.c_[np.interp(t,s,C[:,0]),np.interp(t,s,C[:,1])]
    sg=min(sig*size/100,L/26)/(L/n); k=int(sg*3)+1; w=np.exp(-.5*(np.arange(-k,k+1)/max(sg,.01))**2); w/=w.sum()
    Y=sum(w[j+k]*np.roll(X,-j,axis=0) for j in range(-k,k+1))
    h=len(Y)//2; Y=np.vstack([rdp(np.vstack([Y[:h+1]]),size/2600)[:-1],rdp(np.vstack([Y[h:],Y[:1]]),size/2600)[:-1]])
    M=(Y+np.roll(Y,-1,axis=0))/2; f=lambda p:f'{p[0]:.2f} {p[1]:.2f}'
    return 'M'+f(M[-1])+''.join(f'Q{f(Y[i])} {f(M[i])}' for i in range(len(Y)))+'Z'
segni={}
d=os.path.join(SRC,'segni')
for fn in sorted(os.listdir(d)):
    t=open(os.path.join(d,fn)).read(); vb=[float(x) for x in re.search(r'viewBox="([^"]+)"',t)[1].split()]
    out=[]
    for sub in re.findall(r'M([^MZ]+)Z',re.search(r' d="([^"]+)"',t)[1]):
        v=[float(x) for x in re.findall(r'-?[\d.]+',sub)]; p=smooth(list(zip(v[::2],v[1::2])),max(vb[2:]),.62)
        if p: out.append(p)
    segni[fn[:-4]]=dict(w=vb[2],h=vb[3],x=0,y=0,d=''.join(out))
t=open(os.path.join(SRC,'pranzo.svg')).read(); vb=[float(x) for x in re.search(r'viewBox="([^"]+)"',t)[1].split()]
g=re.search(r'<g[^>]*transform="([^"]+)"',t)
segni['pranzo']=dict(w=vb[2],h=vb[3],x=vb[0],y=vb[1],d=re.search(r' d="([^"]+)"',t)[1],t=g[1] if g else '')
os.makedirs(f'{OUT}/disegni',exist_ok=True)
def segno(n,c):
    s=segni[n]; tr=f' transform="{s["t"]}"' if s.get('t') else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{s["x"]:g} {s["y"]:g} {s["w"]:g} {s["h"]:g}"><path fill="{c}" fill-rule="evenodd"{tr} d="{s["d"]}"/></svg>'
for n in segni:
    for c in ('blu','bianco'): open(f'{OUT}/disegni/{n}-{c}.svg','w').write(segno(n,COL[c]))

# ── logo ──
M=TTFont(f'{OUT}/font/Marcellus-400.ttf'); F=TTFont(f'{OUT}/font/Figtree-500.ttf')
def testo(font,s,size,track,kern=None):
    """tracciato di una scritta con linea di base in 0; torna (d, larghezza, altezza maiuscole)"""
    gs=font.getGlyphSet(); cm=font.getBestCmap(); k=size/font['head'].unitsPerEm; x=0; d=''; first=None; last=0
    for i,ch in enumerate(s):
        g=gs[cm[ord(ch)]]; b=BoundsPen(gs); g.draw(b)
        if b.bounds:
            if first is None: first=b.bounds[0]*k; x=-first
            p=SVGPathPen(gs,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); g.draw(TransformPen(p,(k,0,0,-k,x,0))); d+=p.getCommands(); last=x+b.bounds[2]*k
        x+=g.width*k+track*size+(kern or {}).get(s[i:i+2],0)*size
    return d,last,font['OS/2'].sCapHeight*k
SP=dict(AL=0,LM=0,MA=0,AR=.004)      # correzione ottica a mano, lettera per lettera
SOLE=segni['sole']
def sole(cx,cy,D,c):
    k=D/334; return f'<path fill="{c}" fill-rule="evenodd" transform="translate({cx-D/2:.2f} {cy-D/2:.2f}) scale({k:.4f})" d="{SOLE["d"]}"/>'
def T(d,x,y,c): return f'<path fill="{c}" transform="translate({x:.2f} {y:.2f})" d="{d}"/>'
TR=.018     # spaziatura della scritta: quella di «Orizzonte», il sito
def primario(a,b):
    # proporzioni dell'apertura del sito: sole 1,12 volte il corpo, ISCHIA un quinto
    d,w,h=testo(M,'ALMAR',100,TR,SP); e,we,he=testo(F,'ISCHIA',19.5,.42)
    D=110; y1=D+25+h; y2=y1+25+he
    return w,y2,sole(w/2,D/2,D,b)+T(d,0,y1,a)+T(e,(w-we)/2,y2,a)
def riga(a,b):
    d,w,h=testo(M,'ALMAR',100,TR,SP); e,we,he=testo(F,'ISCHIA',19.5,.42); D=112; x=D+26
    return x+w,D,sole(D/2,D/2,D,b)+T(d,x,h+5,a)+T(e,x+2,D-5,a)
def scritta(a,b):
    d,w,h=testo(M,'ALMAR',100,TR,SP); return w,h,T(d,0,h,a)
def solo(a,b): return 200,200,sole(100,100,200,b)
def arco(font,s,size,track,cx,cy,r,a0,c,inside=False):
    gs=font.getGlyphSet(); cm=font.getBestCmap(); k=size/font['head'].unitsPerEm
    W=[gs[cm[ord(ch)]].width*k+track*size for ch in s]; tot=sum(W); o=''; x=-tot/2
    for ch,w in zip(s,W):
        g=gs[cm[ord(ch)]]; m=x+(w-track*size)/2; th=a0+(m/r)*(-1 if inside else 1)
        p=SVGPathPen(gs,lambda v:f'{v:.2f}'); g.draw(TransformPen(p,(k,0,0,-k,-g.width*k/2,0)))
        px,py=cx+r*math.sin(th),cy-r*math.cos(th); rot=math.degrees(th)+(180 if inside else 0)
        o+=f'<path fill="{c}" transform="translate({px:.2f} {py:.2f}) rotate({rot:.2f})" d="{p.getCommands()}"/>' if p.getCommands() else ''; x+=w
    return o
def timbro(a,b):
    R=150; o=f'<circle cx="{R}" cy="{R}" r="{R-2}" fill="none" stroke="{a}" stroke-width="2.4"/><circle cx="{R}" cy="{R}" r="86" fill="none" stroke="{a}" stroke-width="1.4"/>'
    o+=arco(M,'ALMAR',50,.16,R,R,101,0,a)+arco(F,'MARINA DI FORIO · ISCHIA',15.5,.2,R,R,119.5,math.pi,a,True)+sole(R,R,126,b)
    return 2*R,2*R,o
def mezzo(a,b):
    # il sole a metà sull'orizzonte: il segno grafico che torna su tutto
    return 334,172,f'<clipPath id="h"><path d="M0 0H334V167H0Z"/></clipPath><g clip-path="url(#h)">{sole(167,167,334,b)}</g>'
L=dict(primario=primario,orizzontale=riga,scritta=scritta,sole=solo,timbro=timbro,orizzonte=mezzo)
V=dict(blu=('#13233A','#13233A'),bianco=('#F6F6F4','#F6F6F4'),ottone=('#F6F6F4','#A8834B'))   # ottone = bianco col sole ottone, su fondi scuri
logo={}
for n,f in L.items():
    for v,(a,b) in V.items():
        w,h,o=f(a,b); s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}">{o}</svg>'
        open(f'{OUT}/logo/almar-{n}-{v}.svg','w').write(s); logo[n]=[round(w,1),round(h,1)]
# solo ottone, per incisioni e targhe
for n in ('scritta','sole','primario'):
    w,h,o=L[n]('#A8834B','#A8834B'); open(f'{OUT}/logo/almar-{n}-tuttottone.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}">{o}</svg>')
json.dump(dict(segni=segni,logo=logo),open(f'{Q}/segni.json','w'))
print(logo,{n:len(s['d']) for n,s in segni.items()})
