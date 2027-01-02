"""Biglietti e carta in rilievo: per ogni pezzo tre tavole, inchiostro (-c), rilievo (-h: grigio=piano, chiaro=su, scuro=giù), lamina (-f).
Uso: python3 rilievi.py <cartella>   Le stesse tavole, in millimetri, diventano i PDF per la tipografia (stampa.js)."""
import sys,os,json,subprocess
from comune import *
O=sys.argv[1]; P=[]; MM=30
WC,GIU,PARI='#F4F2EC','#3c3c3c','#808080'
def im(n,v,x,y,w,f=''): return f'<img src="file://{Q}/../logo/almar-{n}-{v}.svg" style="position:absolute;left:{x}mm;top:{y}mm;width:{w}mm;{f}">'
def ds(n,v,x,y,w,f=''): return f'<img src="file://{Q}/../disegni/{n}-{v}.svg" style="position:absolute;left:{x}mm;top:{y}mm;width:{w}mm;{f}">'
def half(cx,y,D,f): return f'<div style="position:absolute;left:{cx-D/2}mm;top:{y-D/2}mm;width:{D}mm;height:{D/2}mm;overflow:hidden"><img src="file://{Q}/../logo/almar-sole-blu.svg" style="display:block;width:{D}mm;{f}"></div>'
def box(x,y,w,h,c): return f'<div style="position:absolute;left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm;background:{c}"></div>'
def t(x,y,s,txt,c,f='Figtree',w=70,x_=''): return f'<div style="position:absolute;left:{x}mm;top:{y}mm;width:{w}mm;font:400 {s}mm/1.5 {f};color:{c};{x_}">{txt}</div>'
SU='filter:brightness(0) invert(1)'; DN='filter:brightness(0) invert(.24)'; OO='filter:brightness(0) invert(1)'
def pezzo(n,w,h,carta,ink,ril,lam=''):
    for k,bg,b in (('c',carta,ink),('h',PARI,ril),('f','#000',lam)): P.append((f'{n}-{k}',w,h,bg,b))
# 1 fronte bianco: sole e orizzonte a secco, scritta impressa col torchio
pezzo('fronte',85,55,WC, im('scritta','blu',31.5,40.6,22),
  half(42.5,33,43,SU)+box(0,33,85,.35,'#fff')+im('scritta','blu',31.5,40.6,22,DN))
# 2 retro: nome in calcografia (inchiostro che si sente sotto le dita)
nome='[NOME COGNOME]'
def ret(c,c2): return t(8,8.2,4.6,nome,c,'Marcellus',70,'letter-spacing:.02em')+t(8,15,2.5,'[Ruolo]',c2)+t(8,35.2,2.5,'+39 [numero WhatsApp]<br>[email]@[dominio]<br>@almar.ischia',c2)
pezzo('retro',85,55,WC, ret(BLU,BLU), ret('#e8e8e8','#b4b4b4')+im('sole','blu',64,34,13,SU))
# 3 blu: sole tono su tono, orizzonte e scritta in lamina ottone
pezzo('notte',85,55,'#15253C','', half(42.5,33,43,SU)+box(0,33,85,.45,GIU)+im('scritta','blu',31.5,40.6,22,DN), box(0,33,85,.45,'#fff')+im('scritta','blu',31.5,40.6,22,OO))
# 4 cartoncino lungo, per due righe a mano
pezzo('omaggio',210,99,WC, t(104,40,8.4,'BUON MARE',BLU,'Marcellus',90,'letter-spacing:.01em')+t(104.4,52.5,3.1,'Con gli omaggi di Almar. Marina di Forio, Ischia.',BLU,w=90),
  ds('conchiglia','blu',20,16,62,SU)+t(104,40,8.4,'BUON MARE',GIU,'Marcellus',90,'letter-spacing:.01em')+t(104.4,52.5,3.1,'Con gli omaggi di Almar. Marina di Forio, Ischia.','#555',w=90))
# 5 carta da lettera
le='[Nome dell’ospite],<br><br>domattina si parte da Marina di Forio, fra le 9 e le 10:30: l’ora la scegli tu.<br><br>L’aperitivo è compreso, il pranzo è alla boa. Se il mare cambia idea, te lo diciamo il giorno prima.<br><br>Porta il costume. Al resto pensiamo noi.'
pezzo('lettera',148,210,'#F7F6F2', im('scritta','blu',63,36,22)+t(24,70,4.2,le,BLU,w=98)+t(24,166,4.2,'Almar',BLU,w=98), im('sole','blu',66,17,16,SU)+im('scritta','blu',63,36,22,DN))
# 6 pelle: portabiglietti
pezzo('pelle',104,74,'#6E482E','', im('sole','blu',42,20,20,'filter:brightness(0) invert(.05)')+im('scritta','blu',39,46,26,'filter:brightness(0) invert(.05)'))
# 7 coperchio scatola: sole a rilievo, orizzonte in lamina
pezzo('coperchio',240,240,'#15253C','', half(120,128,120,SU)+box(0,128,240,.9,GIU)+im('scritta','blu',90,150,60,DN), box(0,128,240,.9,'#fff')+im('scritta','blu',90,150,60,OO))
# 8 copertina del libro
pezzo('libro',320,180,'#15253C','', half(160,104,150,SU)+box(0,104,320,.8,GIU)+im('scritta','blu',125,124,70,DN), box(0,104,320,.8,'#fff')+im('scritta','blu',125,124,70,OO))
# 9 sigillo
pezzo('sigillo',30,30,'#15253C','', im('sole','blu',5,5,20,SU))
css=FONT+'*{box-sizing:border-box}html,body{margin:0}div,img{max-width:none}'
js=[]
for n,w,h,bg,b in P:
    open(f'{O}/{n}.html','w').write(f'<meta charset=utf-8><style>{css}</style><div style="position:relative;overflow:hidden;width:{w}mm;height:{h}mm;background:{bg}">{b}</div>'); js.append([n,w,h])
k=96/25.4
open(f'{O}/ril.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [n,w,h] of "+json.dumps(js)+"){const px=Math.min(30,3300/w),s=px/"+str(k)+";const c=await b.newContext({viewport:{width:Math.round(w*"+str(k)+"),height:Math.round(h*"+str(k)+")},deviceScaleFactor:s});const p=await c.newPage();await p.goto('file://"+O+"/'+n+'.html');await p.waitForTimeout(150);await p.screenshot({path:'"+O+"/'+n+'.png'});await c.close()}await b.close()})()")
subprocess.run(['node',f'{O}/ril.js'],check=True)
for n,w,h,bg,b in P:     # spalle morbide del rilievo, come il controstampo sulla carta di cotone
    if n.endswith('-h'): subprocess.run(['convert',f'{O}/{n}.png','-colorspace','Gray','-blur','0x3.2','-depth','16',f'{O}/{n}.png'],check=True)
