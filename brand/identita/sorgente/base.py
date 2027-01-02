"""mattoni comuni a post, storie e tavole: testo, foto, riquadri, linea dell'orizzonte"""
from comune import *
import re
W='#FFFFFF'; PIE2='#DADAD5'; GR='#4A5566'
def T(x,y,w,t,s,c=BLU,f='M',lh=None,x_=''):
    lh=lh or (1.12 if f=='M' else 1.5); fam="Marcellus,serif" if f=='M' else "Figtree,sans-serif"
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-family:{fam};font-weight:400;font-size:{s}px;line-height:{lh};color:{c};{x_}">{t}</div>'
def F(*a,**k): k['f']='F'; return T(*a,**k)
def I(p,x,y,w,h,pos='50% 50%',fit='cover',x_=''):
    return f'<img src="@@{p}@@" alt="" style="position:absolute;display:block;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:{fit};object-position:{pos};{x_}">'
def L(n,v,x,y,w,x_=''):
    return f'<img src="@@logo/almar-{n}-{v}.svg@@" alt="Almar Ischia" style="position:absolute;display:block;left:{x}px;top:{y}px;width:{w}px;height:auto;{x_}">'
def D(n,v,x,y,w=None,h=None,x_=''):
    d=f'width:{w}px;height:auto' if w else f'height:{h}px;width:auto'
    return f'<img src="@@disegni/{n}-{v}.svg@@" alt="" style="position:absolute;display:block;left:{x}px;top:{y}px;{d};{x_}">'
def R(x,y,w,h,c,x_=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};{x_}"></div>'
def SOLE(v,cx,y,Ø):
    """mezzo sole posato sulla linea y"""
    return f'<div style="position:absolute;left:{cx-Ø/2}px;top:{y-Ø/2}px;width:{Ø}px;height:{Ø/2}px;overflow:hidden"><img src="@@logo/almar-sole-{v}.svg@@" alt="" style="display:block;width:{Ø}px;height:{Ø}px"></div>'
def em(t,c=GOL): return f'<span style="color:{c}">{t}</span>'
def locale(h): return re.sub(r'@@(.+?)@@',lambda m:'file://'+os.path.abspath(f'{Q}/../{m[1]}'),h)
def pagina(w,h,bg,o): return f'<!doctype html><meta charset="utf-8"><style>{FONT}body{{margin:0}}</style><div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;background:{bg}">{o}</div>'
