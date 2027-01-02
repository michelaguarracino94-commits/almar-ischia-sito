import json,os
Q=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(Q+'/segni.json')); SG=J['segni']
BLU,BIA,PIE,TEAK,GOL,FOS,ACQ,OTT='#13233A','#F6F6F4','#E7E6E1','#7A5236','#3D5A80','#A9BDC6','#D4E1E2','#A8834B'
def g(n,cx,cy,dim,c,rot=0):
    """disegno centrato in cx,cy, lato maggiore = dim"""
    s=SG[n]; k=dim/max(s['w'],s['h'])
    return f'<path fill="{c}" fill-rule="evenodd" transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({k:.4f}) translate({-s["x"]-s["w"]/2:.1f} {-s["y"]-s["h"]/2:.1f})" d="{s["d"]}"/>'
_n=[0]
def mezzo(cx,y,D,c):
    """mezzo sole appoggiato alla linea y"""
    _n[0]+=1; i=f'mz{_n[0]}'
    return f'<clipPath id="{i}"><rect x="{cx-D}" y="{y-D}" width="{2*D}" height="{D}"/></clipPath><g clip-path="url(#{i})">{g("sole",cx,y,D,c)}</g>'
def svg(w,h,o,bg=None,vb=None):
    r=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{r}{o}</svg>'
# ── i tre motivi: modulo che si ripete ──
def m_orizzonte(c,l=None):
    l=l or c; o=''
    for r in range(2):
        y=150+r*170; o+=f'<path d="M0 {y}H400" stroke="{l}" stroke-width="3.2"/>'
        for x in ((100,300) if r==0 else (0,200,400)): o+=mezzo(x,y-1,190,c)
    return 400,340,o
def m_onda(c):
    o=''
    for r in range(4):
        for x in range(-1,3): o+=g('onda',x*220+110+(110 if r%2 else 0),45+r*80,188,c)
    return 440,320,o
def m_raccolta(c,sun=None):
    N=[['granchio','limoni','stella','conchiglia'],['ventaglio','barca','uva','perla'],['cavalluccio','sole','tortiglione','limoni'],['conchiglia','stella2','granchio','anemone']]
    D=dict(granchio=142,limoni=140,stella=124,conchiglia=142,ventaglio=120,barca=146,uva=134,perla=124,cavalluccio=146,sole=128,tortiglione=132,stella2=116,anemone=112)
    R=[[-8,6,12,0],[-10,0,8,10],[6,0,-14,70],[84,-16,150,9]]; o=''
    for r in range(4):
        for k in range(4):
            n=N[r][k]; x=k*200+100+(100 if r%2 else 0); y=r*180+90
            for dx in (0,-800): 
                if dx and x+110<800: continue
                o+=g(n,x+dx,y,D[n],sun if (sun and n=='sole') else c,R[r][k])
    return 800,720,o
MOT=dict(orizzonte=m_orizzonte,onda=m_onda,raccolta=m_raccolta)
def campo(nome,W,H,scala,bg,*col):
    """un'area W×H riempita col motivo"""
    w,h,o=MOT[nome](*col); i=f'p{nome}{_n[0]}'; _n[0]+=1
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="{bg}"/><defs><pattern id="{i}" width="{w}" height="{h}" patternUnits="userSpaceOnUse" patternTransform="scale({scala})">{o}</pattern></defs><rect width="100%" height="100%" fill="url(#{i})"/></svg>'
FONT=''.join(f'@font-face{{font-family:{f};font-weight:{w};src:url(file://{Q}/../font/{f}-{w}.ttf)}}' for f,w in (('Marcellus',400),('Figtree',400),('Figtree',500),('Figtree',600)))
def logo(n,v): 
    s=open(f'{Q}/../logo/almar-{n}-{v}.svg').read(); return s
def lg(n,v,st): return f'<img src="file://{Q}/../logo/almar-{n}-{v}.svg" style="{st}">'
def dis(n,v,st): return f'<img src="file://{Q}/../disegni/{n}-{v}.svg" style="{st}">'
