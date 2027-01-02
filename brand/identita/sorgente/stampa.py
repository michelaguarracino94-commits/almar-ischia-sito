"""python3 stampa.py <cartella-lavoro>  → ../stampa/almar-biglietti-tipografia.pdf: una pagina per lavorazione, tutto vettoriale, 85×55 + 3 mm di abbondanza"""
import sys,os,re,subprocess
from comune import *
w=sys.argv[1]; out=os.path.abspath(Q+'/../stampa'); os.makedirs(out,exist_ok=True)
def nero(n): return re.sub(r'#[0-9A-Fa-f]{6}','#000',open(f'{Q}/../logo/almar-{n}-blu.svg').read())
def im(n,x,y,W,clip=None): 
    st=f'position:absolute;left:{x}mm;top:{y}mm;width:{W}mm;'+(f'height:{clip}mm;overflow:hidden;' if clip else '')
    return f'<div style="{st}">{nero(n).replace("<svg ",f"<svg style=\"display:block;width:{W}mm\" ",1)}</div>'
def box(x,y,a,b): return f'<div style="position:absolute;left:{x}mm;top:{y}mm;width:{a}mm;height:{b}mm;background:#000"></div>'
def t(x,y,s,c,f='Figtree'): return f'<div style="position:absolute;left:{x}mm;top:{y}mm;font:400 {s}mm/1.5 {f};white-space:nowrap">{c}</div>'
SOLE_=im('orizzonte',21,11.5,43); ORI=box(-3,33,91,.35); SCR=im('scritta',31.5,40.6,22)
RET=t(8,8.2,4.6,'[NOME COGNOME]','Marcellus')+t(8,15,2.5,'[Ruolo]')+t(8,35.2,2.5,'+39 [numero WhatsApp]<br>[email]@[dominio]<br>@almar.ischia')
L=[('Bianco, fronte. Rilievo a secco, con controstampo: sole e orizzonte. Altezza 0,4 mm',SOLE_+ORI),('Bianco, fronte. Impressione tipografica, blu notte #13233A: scritta',SCR),
('Bianco, retro. Inchiostro in rilievo (calcografia o termorilievo), blu notte #13233A: testi',RET),('Bianco, retro. Rilievo a secco, con controstampo: sole 13 mm',im('sole',64,34,13)),
('Blu, fronte. Rilievo a secco tono su tono: sole',SOLE_),('Blu, fronte. Lamina a caldo ottone opaco: orizzonte 0,45 mm e scritta',box(-3,33,91,.45)+SCR)]
cr=''.join(f'<div style="position:absolute;background:#000;left:{x}mm;top:{y}mm;width:{a}mm;height:{b}mm"></div>' for x,y,a,b in [(-8,0,4,.1),(-8,55,4,.1),(89,0,4,.1),(89,55,4,.1),(0,-8,.1,4),(85,-8,.1,4),(0,59,.1,4),(85,59,.1,4)])
h=f'<meta charset=utf-8><style>{FONT}@page{{size:130mm 105mm;margin:0}}body{{margin:0;color:#000}}.p{{position:relative;width:130mm;height:105mm;overflow:hidden;break-after:page}}.p:last-child{{break-after:auto}}</style>'
def pag(tx,c): return f'<div class=p><div style="position:absolute;left:10mm;top:6mm;width:110mm;font:400 2.9mm/1.45 Figtree">{tx}</div><div style="position:absolute;left:22.5mm;top:28mm;width:85mm;height:55mm">{cr}<div style="position:absolute;left:-3mm;top:-3mm;width:91mm;height:61mm;overflow:hidden"><div style="position:absolute;left:3mm;top:3mm;width:85mm;height:55mm">{c}</div></div></div></div>'
h+='<div class=p><div style="position:absolute;left:10mm;top:10mm;width:108mm;font:400 3.1mm/1.55 Figtree"><div style="font:400 6mm/1.2 Marcellus;margin-bottom:4mm">BIGLIETTI ALMAR, FILE PER LA TIPOGRAFIA</div>Formato finito 85 × 55 mm, abbondanza 3 mm. Ogni pagina è una lavorazione, in nero pieno al 100%.<br><br>Versione bianca: carta di cotone avorio chiaro, circa 600 g, bordo tinto blu notte.<br>Versione blu: carta tinta in pasta blu notte, circa 600 g, bordo in lamina ottone.<br><br>Peso della carta, altezza del rilievo e Pantone si confermano in tipografia, su una prova vera. I testi fra parentesi quadre sono da completare prima della stampa.</div></div>'
h+=''.join(pag(a,b) for a,b in L)
open(f'{w}/stampa.html','w').write(h)
open(f'{w}/st.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://"+w+"/stampa.html');await p.waitForTimeout(300);await p.pdf({path:'"+out+"/almar-biglietti-tipografia.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()")
subprocess.run(['node',f'{w}/st.js'],check=True)
