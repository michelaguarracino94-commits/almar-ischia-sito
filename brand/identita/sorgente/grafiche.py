"""Le grafiche stampate sugli oggetti dei rendering, e i file dei motivi. Uso: python3 grafiche.py <cartella uscita>"""
import sys,os,subprocess,json
from comune import *
O=sys.argv[1]; P=[]
os.makedirs(Q+'/../motivi',exist_ok=True)
for n,c in (('orizzonte',(BLU,)),('onda',(BLU,)),('raccolta',(BLU,))):
    w,h,o=MOT[n](*c); open(f'{Q}/../motivi/{n}-blu.svg','w').write(svg(w,h,o))
    w,h,o=MOT[n](BIA); open(f'{Q}/../motivi/{n}-bianco.svg','w').write(svg(w,h,o))
def add(n,w,h,body,bg=None,fg=BLU): P.append((n,w,h,f'<div id="{n}" style="position:relative;overflow:hidden;width:{w}px;height:{h}px;{f"background:{bg};" if bg else ""}color:{fg};font-family:Figtree">{body}</div>'))
ab='position:absolute;'; cen='position:absolute;left:50%;transform:translateX(-50%);'
def riga(y,c,w=5,x='0'): return f'<div style="{ab}left:{x};right:{x};top:{y}px;height:{w}px;background:{c}"></div>'
def half(W,y,D,c): return f'<svg style="{ab}left:0;top:0" width="{W}" height="{y+2}">{mezzo(W/2,y,D,c)}</svg>'
def mar(s,st): return f'<div style="font-family:Marcellus;{st}">{s}</div>'
# insegna tonda a bandiera
add('insegna',1400,1400,f'<div style="{ab}inset:52px;border:5px solid {BIA};border-radius:50%"></div>'+lg('primario','ottone',cen+'top:440px;width:720px'),BLU)
# targa
# borse
add('borsa1',1600,1700,dis('conchiglia','blu',cen+'top:360px;height:830px')+lg('scritta','blu',cen+'top:1330px;width:430px'),'#F1F0EC')
add('borsa2',1600,1700,half(1600,980,1180,OTT)+riga(980,BIA,7)+lg('scritta','bianco',cen+'top:1090px;width:600px')+f'<div style="{cen}top:1290px;font:500 34px Figtree;letter-spacing:.2em;color:{BIA};white-space:nowrap">MARINA DI FORIO</div>',BLU)
add('sacchetto',1200,1500,campo('orizzonte',1200,1500,.78,BLU,OTT,BIA)+f'<div style="{ab}left:0;right:0;top:470px;height:560px;background:{BLU}"></div>'+lg('primario','ottone',cen+'top:580px;width:660px'),BLU)
# biglietto da visita 85x55
add('bv1',1700,1100,half(1700,720,900,OTT)+riga(720,BIA,6)+lg('scritta','bianco',cen+'top:825px;width:520px'),BLU)
add('bv2',1700,1100,mar('[Nome Cognome]',ab+'left:130px;top:120px;font-size:112px;line-height:1')+f'<div style="{ab}left:130px;top:262px;font-size:50px">[Ruolo]</div><div style="{ab}left:130px;bottom:120px;font-size:50px;line-height:1.5">+39 [numero WhatsApp]<br>[email]@[dominio]<br>@almar.ischia</div>'+lg('sole','blu',ab+'right:120px;bottom:125px;width:230px'),'#fff')
# carta di benvenuto A5
add('benvenuto',1480,2100,lg('orizzontale','blu',ab+'left:150px;top:150px;width:520px')+dis('barca','blu',ab+'left:140px;top:560px;width:640px')+mar('BENVENUTO<br>A BORDO',ab+'left:150px;top:1230px;font-size:150px;line-height:1.02')+f'<div style="{ab}left:150px;right:190px;top:1650px;font-size:50px;line-height:1.5">L’aperitivo lo offriamo noi. Per il resto della giornata basta chiedere: la rotta, le soste, il pranzo.</div>','#fff')
# menu della cantinetta / tavola
add('tavola',1100,2100,half(1100,620,700,OTT)+riga(620,BIA,5)+mar('A TAVOLA,<br>ALLA BOA',cen+f'top:730px;font-size:118px;line-height:1.06;text-align:center;white-space:nowrap;color:{BIA}')+dis('pranzo','bianco',cen+'top:1120px;width:640px')+lg('scritta','bianco',cen+'bottom:240px;width:300px'),BLU)
# busta: esterno e interno
add('busta',2200,1100,lg('timbro','blu',ab+'left:130px;top:120px;width:330px')+f'<div style="{ab}right:170px;bottom:170px;width:900px;font-size:56px;line-height:1.5">[Nome dell’ospite]<br>[Hotel o indirizzo]<br>Ischia</div>','#FBFBF9')
add('bustaint',2200,1100,campo('onda',2200,1100,1.05,GOL,BIA),GOL)
# sottobicchieri, etichetta
def tondo(n,inn,bg,bordo): add(n,1000,1000,f'<div style="{ab}inset:46px;border:9px solid {bordo};border-radius:50%"></div>'+inn,bg)
tondo('sb1',dis('granchio','blu',cen+'top:250px;height:500px'),'#fff',BLU)
tondo('sb2',lg('primario','ottone',cen+'top:300px;width:490px'),BLU,OTT)
tondo('sb3',dis('limoni','bianco',cen+'top:235px;height:530px'),GOL,BIA)
add('etichetta',700,1300,f'<div style="{ab}inset:0;background:{TEAK}"></div>'+f'<div style="{cen}top:90px;width:80px;height:80px;border-radius:50%;background:{PIE}"></div>'+lg('sole','bianco',cen+'top:330px;width:380px')+lg('scritta','bianco',cen+'top:850px;width:440px')+f'<div style="{cen}bottom:170px;font:500 36px Figtree;color:#fff;white-space:nowrap">Cabina [nome]</div>',TEAK)
# ceramiche
def piatto(n,inn,c=BLU): add(n,1800,1800,f'<svg style="{ab}inset:0" width="1800" height="1800">{inn}</svg>','#FAFAF8')
import math,random
random.seed(7)
def raggi(R1,R2,n,c,w=26):
    o=''
    for i in range(n):
        a=2*math.pi*i/n+random.uniform(-.012,.012); r1=R1+random.uniform(-9,9); r2=(R2 if i%2==0 else R2-55)+random.uniform(-10,10)
        bx=random.uniform(-7,7); x1,y1=900+r1*math.sin(a),900-r1*math.cos(a); x2,y2=900+r2*math.sin(a),900-r2*math.cos(a)
        o+=f'<path d="M{x1:.0f} {y1:.0f}Q{(x1+x2)/2+bx:.0f} {(y1+y2)/2+bx:.0f} {x2:.0f} {y2:.0f}" stroke="{c}" stroke-width="{w+random.uniform(-4,4):.1f}" stroke-linecap="round" fill="none"/>'
    return o
piatto('piatto1',raggi(660,850,44,BLU)+g('granchio',900,900,760,BLU,-6))
piatto('piatto2',raggi(660,850,44,GOL)+g('limoni',900,900,740,GOL,4))
piatto('piatto3',g('ventaglio',900,915,820,BLU)+raggi(770,850,60,BLU,18))
add('tazza',3000,900,f'<svg width="3000" height="900">{"".join(mezzo(x,610,560,BLU) for x in (375,1125,1875,2625))}<path d="M0 614H3000" stroke="{BLU}" stroke-width="14"/></svg>','#FAFAF8')
# tessuti e scatole
add('foulard',2400,2400,campo('raccolta',2400,2400,1.5,BIA,BLU,OTT)+f'<div style="{ab}inset:0;border:110px solid {GOL}"></div><div style="{ab}inset:140px;border:10px solid {GOL}"></div>',BIA)
add('scatola',1600,1600,campo('orizzonte',1600,1600,1.0,BLU,BIA),BLU)
add('scatolalato',1600,500,campo('orizzonte',1600,500,1.0,BLU,BIA),BLU)
add('quaderno',1400,2000,campo('onda',1400,2000,1.15,ACQ,GOL)+f'<div style="{cen}top:700px;width:640px;height:420px;background:{ACQ}"></div>'+mar('DIARIO<br>DI BORDO',cen+f'top:800px;font-size:104px;line-height:1.05;text-align:center;color:{BLU};white-space:nowrap'),ACQ)
add('telo',1400,2740,f'<svg width="1400" height="2740"><rect y="2020" width="1400" height="14" fill="{GOL}"/>'+''.join(mezzo(x,2420,330,GOL) for x in range(-50,1500,250))+f'<rect y="2420" width="1400" height="12" fill="{GOL}"/><rect y="2480" width="1400" height="14" fill="{GOL}"/></svg>','#F4F4F1')
add('pochette',1800,1800,campo('raccolta',1800,1800,1.25,BIA,GOL)+f'<div style="{ab}inset:0;border:70px solid {BLU}"></div>',BIA)
for k,c in (('c',TEAK),('h','#808080'),('f','#000')): add('cuoio-'+k,300,1700,'',c)
css=FONT+'*{box-sizing:border-box}body{margin:0}svg{display:block}'
js=[]
for n,w,h,b in P:
    open(f'{O}/{n}.html','w').write(f'<meta charset=utf-8><style>{css}</style>{b}'); js.append([n,w,h])
open(f'{O}/r.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [n,w,h] of "+json.dumps(js)+"){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://"+O+"/'+n+'.html');await p.waitForTimeout(250);await p.screenshot({path:'"+O+"/'+n+'.png'});await p.close()}await b.close()})()")
subprocess.run(['node',f'{O}/r.js'],check=True)
