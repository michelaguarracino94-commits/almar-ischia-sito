"""Ricava site/img/pranzo.svg dal disegno di Michela (pip install potracer pillow numpy; si lancia da tools/)."""
from PIL import Image,ImageFilter
import numpy as np,potrace
im=Image.open('../brand/disegni/pranzo-originale.jpg').convert('L').crop((230,342,500,592))
S=6

def go(blur,th,out,K=1.5):
  g=np.array(im.resize((im.width*S,im.height*S),Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)))
  pl=potrace.Bitmap(Image.fromarray(((g>=th)*255).astype('uint8'))).trace(turdsize=120,alphamax=1.2,opttolerance=3)
  k=K*2/S;R=lambda p:(round(p.x*k),round(p.y*k));al=[];d=''
  for c in pl:
    cur=R(c.start_point);d+='M%d %d'%cur
    for s in c.segments:
      q=[s.c,s.end_point] if s.is_corner else [s.c1,s.c2,s.end_point]
      q=[R(p) for p in q];n=[v for p in q for v in (p[0]-cur[0],p[1]-cur[1])]
      if s.is_corner:n[2]-=n[0];n[3]-=n[1]
      d+=('l' if s.is_corner else 'c')+''.join((' ' if i and v>=0 else '')+str(v) for i,v in enumerate(n));cur=q[-1];al+=q
    d+='z'
  xs,ys=zip(*al);x0,y0=min(xs)-4,min(ys)-4;w,h=max(xs)+4-x0,max(ys)+4-y0
  open(out,'w').write(f'<!-- Disegno di Almar -->\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}"><path fill="#13233A" fill-rule="evenodd" d="{d}"/></svg>\n');print(out,len(d),w,h,len(pl))
go(6.5,121,'../site/img/pranzo.svg',1.1)
