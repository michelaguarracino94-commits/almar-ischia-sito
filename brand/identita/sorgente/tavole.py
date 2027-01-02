"""python3 tavole.py <cartella>  → scrive <cartella>/NN.html (17 tavole 1920×1080) da base.py; con pubblica.json scrive anche le versioni per la tela"""
import sys
from base import *
out=sys.argv[1]; A=[]
os.makedirs(Q+'/../motivi/campi',exist_ok=True)
def C(nome,file,Wd,H,sc,bg,*c):
    open(f'{Q}/../motivi/campi/{file}.svg','w').write(campo(nome,Wd,H,sc,bg,*c)); return f'motivi/campi/{file}.svg'
def tit(n,t,x=96,y=84,c=BLU,w=1100,s=64): return T(x,y,w,t,s,c)
def P(x,y,w,ps,s=23,c=BLU,gap=26): return F(x,y,w,''.join(f'<div style="margin-bottom:{gap}px">{p}</div>' for p in ps),s,c)
def num(n,c=BLU): return F(1724,1010,100,str(n),20,c,x_='text-align:right')
def tav(nome,bg,o): A.append((nome,bg,o))

# copertina
tav('Almar Ischia, identità di marca',BLU,SOLE('ottone',960,600,860)+R(0,600,1920,3,BIA)+L('scritta','bianco',646,694,628)
 +F(96,984,800,'Identità di marca',26,BIA)+F(1024,984,800,'Gennaio 2027',26,BIA,x_='text-align:right'))

# 1 logo
kx,kw=96,1130; k=kw/471; y0=330
tav('1 Logo',BIA,tit(1,'Il logo')+
 ''.join(R(0,y,1920,1,FOS) for y in (y0,y0+round(106*k),y0+round(178.5*k)))+
 L('primario','blu',kx,y0,kw)+R(1322,0,598,1080,PIE)+
 T(1386,y0-6,440,'Un sole disegnato a mano, una parola incisa.',44)+
 P(1386,506,440,['Il sole è il disegno di Almar: i raggi restano irregolari, ho solo pulito i contorni perché reggano in grande e in piccolo.','La parola è in Marcellus, un carattere che viene dalle iscrizioni romane. Le lettere sono spaziate a occhio, coppia per coppia: fra L e M il vuoto era troppo largo.','Ischia, in Figtree, resta piccola: dice dove siamo.'])+num(1))


# 2 varianti
g6=''
def cella(x,y,w,h,bg,n,v,lw,ratio,t,c):
    lh=lw*ratio; return R(x,y,w,h,bg)+L(n,v,round(x+(w-lw)/2),round(y+(h-lh)/2-14),lw)+F(x+28,y+h-54,w-56,t,20,c)
tav('2 Varianti del logo',BIA,
 cella(0,0,960,620,PIE,'primario','blu',520,215.3/471,'Primario. Sito, menu, targa.',BLU)+
 cella(960,0,960,310,BLU,'orizzontale','ottone',560,112/617,'Orizzontale. Testate e firma delle e-mail.',BIA)+
 cella(960,310,480,310,GOL,'scritta','bianco',330,70/471,'Solo scritta. Spazi stretti.',BIA)+
 cella(1440,310,480,310,TEAK,'sole','bianco',160,1,'Solo sole. Foto profilo.',BIA)+
 cella(0,620,640,460,BIA,'timbro','blu',250,1,'Timbro. Buste e ceralacca: è una proposta.',BLU)+
 cella(640,620,640,460,BLU,'orizzonte','ottone',340,172/334,'Orizzonte. Borse, scatole, biglietti.',BIA)+
 T(1344,668,500,'Le varianti del logo',44)+
 F(1344,740,490,'Intorno lascia sempre uno spazio libero alto quanto il sole.',23)+
 F(1344,836,490,'Misure minime in stampa: primario 20&nbsp;mm, orizzontale 25&nbsp;mm, scritta 15&nbsp;mm, sole 6&nbsp;mm. Sotto i 20&nbsp;mm la parola Ischia non si legge più: usa la scritta.',23)+num(2))

# 3 caratteri
tav('3 Caratteri',BIA,R(0,0,1120,1080,BLU)+T(86,40,1000,'Forio',380,BIA,lh=1.1)+
 T(96,520,960,'Aa Bb Cc Dd Ee Ff Gg Hh Ii Jj Kk Ll Mm Nn Oo Pp Qq Rr Ss Tt Uu Vv Ww Xx Yy Zz &amp; 0123456789',50,BIA,lh=1.35)+
 T(96,836,900,'Marcellus, per i titoli',44,BIA)+F(96,904,860,'Un solo peso, mai in corsivo, mai in grassetto. Per far risaltare una parola si cambia colore, non forma.',23,BIA)+
 F(1204,76,640,'Marina',170,lh=1.1)+
 F(1210,330,620,'Aa Bb Cc Dd Ee Ff Gg Hh Ii Jj Kk Ll Mm Nn Oo Pp Qq Rr Ss Tt Uu Vv Ww Xx Yy Zz &amp; 0123456789',34)+
 F(1210,590,600,'Partiamo da Marina di Forio fra le 9 e le 10:30. La giornata dura sette ore e l’aperitivo è sempre compreso.',28)+
 T(1210,836,600,'Figtree, per tutto il resto',44)+F(1210,904,600,'Testi, orari, numeri, pulsanti. Peso normale per leggere, medio per le voci importanti.',23)+num(3))

# 4 colori
cs=[('Bianco',BIA,'246 246 244',BLU,730,'Lo sfondo, sempre.'),('Blu notte',BLU,'19 35 58',BIA,360,'Testi, disegni, fondi pieni.'),('Pietra chiara',PIE,'231 230 225',BLU,240,'Riquadri e pause.'),('Blu Golfo',GOL,'61 90 128',BIA,190,'La parola in evidenza.'),('Acqua chiara',ACQ,'212 225 226',BLU,160,'Carta, interni.'),('Teak',TEAK,'122 82 54',BIA,130,'Un solo blocco per pagina.'),('Foschia',FOS,'169 189 198',BLU,110,'Linee, ombre.')]
x=0;o=''
for n,c,rgb,t,w,r in cs:
    o+=R(x,0,w,1080,c)
    if w>=190: o+=T(x+28 if x else 96,640,w-40,n,40 if w>300 else 32,t)+F(x+28 if x else 96,704,w-44,f'{c}<br>RGB {rgb}',20,t)+F(x+28 if x else 96,784,min(w-50,420),r,21,t)
    else: o+=f'<div style="position:absolute;left:{x+w/2-24}px;top:300px;height:640px;writing-mode:vertical-rl;transform:rotate(180deg);font-family:Marcellus,serif;font-size:34px;line-height:48px;color:{t}">{n}<span style="font-family:Figtree,sans-serif;font-size:20px">&nbsp;&nbsp;&nbsp;{c}&nbsp;&nbsp; {r}</span></div>'
    x+=w
o+=R(758,470,304,6,OTT)+F(758,492,310,'Ottone #A8834B, una goccia: il sole sul blu, un filo, un metallo.',21,BIA)
tav('4 Colori',BIA,o+tit(4,'I colori')+F(96,170,560,'Sono presi dalla barca e dal Golfo. La larghezza delle fasce dice quanto usarli: tanto bianco, poi blu notte, e degli altri poco.',23)+F(96,970,600,'Per la stampa il Pantone si sceglie in tipografia, sulla mazzetta e sulla carta vera.',20)+F(1840,1010,50,'4',20,BLU,x_='text-align:right'))

# 5 tono
def riga(y,it,en): return R(1010,y,814,1,FOS)+T(1010,y+22,814,it,38)+F(1010,y+74,814,en,22,GR)
tav('5 Tono e carattere',BIA,I('foto/fiancata.jpg',0,0,860,1080,'50% 70%')+tit(5,'Un gentiluomo italiano',1010,84,w=820)+
 F(1010,174,800,'Parla poco e con precisione. Dà del tu, chiama i posti per nome, scherza quando serve. Non alza la voce e non promette paradisi.',25)+
 riga(340,'Buon mare!','Il saluto. Non si traduce.')+riga(480,f'Can’t wait to {em("sea")} you','La battuta, solo in inglese.')+riga(620,'Il pranzo lo facciamo alla boa.','We have lunch moored at a buoy.')+
 riga(760,'Se il mare non va, te lo diciamo il giorno prima.','If the sea isn’t right, we tell you the day before.')+R(1010,900,814,1,FOS)+
 F(1010,926,720,'Da non scrivere: aggettivi a pioggia, punti esclamativi in fila, emoji, frasi che andrebbero bene per qualunque barca.',22)+num(5))

# 6 immagini
tav('6 Immagini',BIA,I('foto/divano-scia.jpg',0,0,1180,789)+I('foto/pranzo.jpg',1200,0,360,469,'50% 60%')+I('foto/porto.jpg',1580,0,340,469,'50% 60%')+I('foto/plancetta-acqua.jpg',1200,489,720,300,'50% 70%')+
 T(96,836,480,'Foto vere,<br>luce vera',56)+
 F(620,842,500,'La barca, l’acqua, le mani, il cibo. Sole pieno o ultima luce, dettagli da vicino. Niente filtri, niente cornici, niente immagini generate.',22)+
 F(1200,842,600,'Da scattare in primavera: un tuffo, gli ospiti di spalle, lo skipper di profilo, il brindisi al tramonto, l’arrivo al molo di un hotel.',22)+num(6))

# 7 tipografia applicata
tav('7 Tipografia applicata',BIA,
 T(96,76,1000,f'Una giornata<br>a {em("Ischia")}',150,lh=1.04)+
 F(100,436,420,'Si esce da Forio in mattinata e si fa il giro dell’isola. Ci si ferma alla boa, si fa il bagno, si pranza a bordo. Il rientro è nel pomeriggio, dopo sette ore.',25)+
 F(600,436,420,'We leave Forio in the morning and go around the island. We moor at a buoy, swim and have lunch on board. We are back in the afternoon, seven hours later.',25,GOL)+
 I('foto/porto.jpg',1120,0,800,1080,'50% 60%')+
 R(100,800,920,1,FOS)+F(100,826,200,'Titolo',21)+F(330,826,700,'Marcellus. Grande, due righe al massimo, interlinea stretta.',21)+
 F(100,870,200,'Testo',21)+F(330,870,700,'Figtree 25. Righe corte, interlinea 1,5.',21)+
 F(100,914,200,'Due lingue',21)+F(330,914,700,'Affiancate e dello stesso corpo. L’inglese in blu Golfo.',21)+
 F(100,958,200,'Proporzione',21)+F(330,958,700,'Il titolo è sei volte il testo.',21)+num(7,BIA))

# 8 illustrazioni
pos=[('granchio',90,290,330),('conchiglia',470,250,300),('barca',830,290,330),('limoni',1225,262,240),('stella',1535,285,285),
     ('ventaglio',110,690,290),('cavalluccio',480,620,160),('uva',690,640,260),('tortiglione',990,680,270),('perla',1290,665,235),('pranzo',1560,655,264)]
tav('8 Illustrazioni',BIA,tit(8,'I disegni')+F(960,92,860,'Undici disegni a penna, tutti con lo stesso segno: una linea sola, spessore che cambia, nessun riempimento. Con il sole fanno la famiglia di Almar.',23)+
 ''.join(D(n,'blu',x,y,w=w) for n,x,y,w in pos)+
 F(96,1010,1500,'Gelato, palma, bikini, infradito, telo e gli altri restano in archivio, per Instagram.',20)+num(8))

# 9 ceramiche
tav('9 Illustrazioni sulla ceramica',BIA,I('render/ceramiche.jpg',0,0,1920,850,'50% 55%')+T(96,892,640,'A tavola',64)+
 F(620,898,520,'Un disegno solo al centro del piatto. I raggi del sole diventano il bordo: il sole c’è anche quando non si vede.',23)+F(1200,898,520,'Blu notte per il servizio grande, blu Golfo per quello piccolo. Dipinti a mano, vengono bene anche storti.',23)+num(9))

# 10 motivi
w3=640
tav('10 Motivi',BIA,I(C('orizzonte','t10a',640,800,.679,BLU,OTT,BIA),0,0,640,800)+I(C('onda','t10b',640,800,.625,ACQ,GOL),640,0,640,800)+I(C('raccolta','t10c',640,800,.7407,BIA,BLU,OTT),1280,0,640,800)+
 ''.join(T(x,848,500,a,44)+F(x,912,500,b,23) for x,a,b in ((96,'Orizzonte','Il mezzo sole in fila. È il motivo principale.'),(704,'Onda','Una sola onda, ripetuta. Per gli interni e la carta.'),(1344,'Raccolta','Tutti i disegni insieme. Solo sui tessuti.')))+num(10))

# 11 motivi applicati
tav('11 Motivi applicati',PIE,I('render/tessuti.jpg',480,0,1440,1080,'60% 50%')+T(96,84,350,'Scatola, foulard, diario',50)+
 P(96,330,330,['Un motivo per oggetto, mai due insieme.','La scatola porta l’Orizzonte, il diario di bordo l’Onda.','Il foulard, da regalare a chi torna, ha la Raccolta intera, con un bordo blu Golfo e i soli in ottone.'],25)+F(96,1010,300,'11',20))


# 12 insegne
tav('12 Insegne',BIA,I('render/insegna.jpg',0,0,1180,664)+I('render/targa.jpg',1200,0,720,664,'60% 50%')+I('render/poppa.jpg',0,684,780,396,'50% 50%')+
 T(860,724,420,'Insegne',64)+F(860,812,420,'A bandiera sul molo, in ferro verniciato. Di notte si illumina il muro, non il disco.',23)+
 P(1344,736,480,['Targa in ottone, che col tempo scurisce.','A poppa, lettere in ottone sul mogano. Vale se la barca si chiamerà Almar: [nome della barca da confermare].'])+num(12))

# 13 borse
tav('13 Borse',BIA,I('render/borse.jpg',0,0,1920,930,'50% 0%')+T(96,964,420,'Borse e telo',56)+
 F(620,968,1060,'Tela di cotone pesante. Sulla bianca solo il disegno, sulla blu l’orizzonte. Il telo ha il motivo Orizzonte in blu Golfo.',23)+num(13))


# 14 stampati
tav('14 Stampati',ACQ,I('render/stampati.jpg',400,0,1520,855)+T(96,84,300,'Carta',64)+
 F(400,896,620,'Cartolina di benvenuto, menu di bordo, busta, biglietti, sottobicchieri, etichetta per il bagaglio in cuoio.',23)+F(1120,896,560,'Carta di cotone non patinata. Il teak compare una volta sola, sull’etichetta.',23)+num(14))


# 15 post
ps=sorted(f for f in os.listdir(Q+'/../social') if f.startswith('post'))
tav('15 Post',PIE,''.join(I('social/'+p,560+(i%3)*448,24+(i//3)*524,416,508) for i,p in enumerate(ps))+T(96,84,420,'I post',64)+
 P(96,190,390,['Una foto, poi una parola, poi una foto. Chi apre il profilo vede un ritmo, non un catalogo.','Sulle foto al massimo due parole. Il resto va nella didascalia, in italiano e in inglese.'],25)+
 F(96,900,390,'1080 × 1350, pronti da caricare.<br>@almar.ischia',20)+F(96,1010,90,'15',20))

# 16 storie
st=sorted(f for f in os.listdir(Q+'/../social') if f.startswith('storia'))
tav('16 Storie',PIE,''.join(I('social/'+p,28+i*378,28,350,622) for i,p in enumerate(st))+T(96,736,600,'Le storie',64)+
 F(620,746,520,'In alto e in basso resta vuoto: lì Instagram mette i suoi comandi.',25)+F(1200,746,560,'Sotto «Procida o Capri?» c’è il posto per il sondaggio. Le foto ferme si possono cambiare con un video girato a bordo.',25)+
 F(620,930,800,'1080 × 1920, pronte da caricare.',20)+num(16))

B='/_blob/'
mp=json.load(open(out+'/blob.json')) if os.path.exists(out+'/blob.json') else None
usati=set()
for i,(n,bg,o) in enumerate(A):
    usati|=set(re.findall(r'@@(.+?)@@',o))
    open(f'{out}/{i:02d}.html','w').write(locale(pagina(1920,1080,bg,o)).replace('<body','<body'))
    if mp:
        q=re.sub(r'@@(.+?)@@',lambda m:B+mp[m[1]],o); f='Main' if i==0 else f'tavola-{i:02d}'
        open(f'{out}/{f}.dc.html','w').write(f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><title>{n}</title><script src="./support.js"></script></head><body><x-dc><helmet><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Marcellus&display=swap"><style>body{{margin:0}}a{{color:{GOL}}}</style></helmet><div style="position:relative;width:1920px;height:1080px;overflow:hidden;background:{bg}">{q}</div></x-dc><script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1920,"height":1080}}}}'>class Component extends DCLogic {{ renderVals(){{ return {{}}; }} }}</script></body></html>''')
json.dump(dict(nomi=[a[0] for a in A],usati=sorted(usati)),open(out+'/elenco.json','w'),ensure_ascii=False)
