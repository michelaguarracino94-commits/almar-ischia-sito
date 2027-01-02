"""python3 tavole.py <cartella>  → scrive <cartella>/NN.html (17 tavole 1920×1080) da base.py; con pubblica.json scrive anche le versioni per la tela"""
import sys
from base import *
out=sys.argv[1]; A=[]
os.makedirs(Q+'/../motivi/campi',exist_ok=True)
def C(nome,file,Wd,H,sc,bg,*c):
    open(f'{Q}/../motivi/campi/{file}.svg','w').write(campo(nome,Wd,H,sc,bg,*c)); return f'motivi/campi/{file}.svg'
U='text-transform:uppercase;'
RIF='Foto di riferimento, da rifare a bordo.'
def tit(t,x=96,y=84,c=BLU,w=1100,s=50): return T(x,y,w,t,s,c,x_=U,lh=1.16)
def modo(t,x=96,y=150,c=GOL,w=760): return F(x,y,w,t,25,c)      # la maniera del gentiluomo, una frase per tavola
def P(x,y,w,ps,s=23,c=BLU,gap=22): return F(x,y,w,''.join(f'<div style="margin-bottom:{gap}px">{p}</div>' for p in ps),s,c)
def num(n,c=BLU): return F(1724,1010,100,str(n),20,c,x_='text-align:right')
def elenco(x,y,w,righe,c=BLU,l=FOS,h=58,s=26,s2=21,w2=.56):
    """l'elenco a filo sottile del sito: nome a sinistra, nota a destra"""
    o=''
    for i,(n,t) in enumerate(righe): o+=R(x,y+i*h,w,1,l)+T(x,y+i*h+(h-s*1.12)/2,w*(1-w2),n,s,c,x_=U)+F(x+w*(1-w2),y+i*h+(h-s2*1.5)/2,w*w2,t,s2,c,x_='text-align:right')
    return o+R(x,y+len(righe)*h,w,1,l)
def tav(nome,bg,o): A.append((nome,bg,o))

# copertina
tav('Almar Ischia, identità di marca','#15253C',I('render/libro.jpg',0,0,1920,1080)+F(96,984,800,'Identità di marca. Un gentiluomo italiano, per mare.',24,BIA)+F(1024,984,800,'Gennaio 2027',24,BIA,x_='text-align:right'))

# 1 logo
tav('1 Logo',BIA,I('render/macro.jpg',900,0,1020,1080,'46% 50%')+tit('Il logo')+modo('Si presenta con il nome, una volta sola.')+
 L('primario','blu',250,330,400)+
 P(96,800,640,['Il sole è il disegno di Almar, con i suoi raggi irregolari. La parola è in Marcellus, il carattere dei titoli del sito, raccolta come nell’apertura di «Orizzonte». Ischia resta piccola: dice dove siamo.'])+num(1))

# 2 varianti
def cella(x,y,w,h,bg,n,v,lw,ratio,t,c):
    lh=lw*ratio; return R(x,y,w,h,bg)+L(n,v,round(x+(w-lw)/2),round(y+(h-lh)/2-16),lw)+F(x+26,y+h-50,w-50,t,20,c)
tav('2 Varianti del logo',BIA,I('foto/riferimento-giacca.jpg',0,0,600,1080,'60% 40%')+
 cella(600,0,660,400,PIE,'primario','blu',290,243.7/353.6,'Primario: sito, menu, targa',BLU)+cella(1260,0,660,400,BLU,'orizzontale','ottone',400,112/491.6,'Orizzontale: testate, firma e-mail',BIA)+
 cella(600,400,440,370,TEAK,'sole','bianco',130,1,'Sole: foto profilo',BIA)+cella(1040,400,440,370,ACQ,'scritta','blu',230,70/353.6,'Scritta: spazi stretti',BLU)+cella(1480,400,440,370,BLU,'orizzonte','ottone',230,172/334,'Orizzonte: biglietti, borse',BIA)+
 tit('Le varianti',664,826)+modo('Un abito per ogni occasione, lo stesso uomo dentro.',664,892,w=520)+
 F(1244,832,580,'Intorno, uno spazio libero alto quanto il sole. In stampa: primario da 20&nbsp;mm, scritta da 15&nbsp;mm, sole da 6&nbsp;mm. Sotto i 20&nbsp;mm la parola Ischia non si legge: usa la scritta.',21)+F(664,1010,600,RIF,18)+num(2))

# 3 caratteri
tav('3 Caratteri',BIA,R(0,0,1060,1080,BLU)+tit('I caratteri',c=BIA)+modo('Scrive come parla: chiaro, senza svolazzi.',c=FOS)+
 T(90,300,960,'FORIO',286,BIA,lh=1)+T(96,640,880,'ABCDEFGHIJKLM<br>NOPQRSTUVWXYZ<br>0123456789',52,BIA,lh=1.34)+
 F(96,940,860,'Marcellus, per i titoli. Sempre in maiuscolo, spazi naturali, un solo peso, mai in corsivo.',23,BIA)+
 F(1154,84,660,'Marina',132,lh=1.1)+F(1160,262,640,'Aa Bb Cc Dd Ee Ff Gg Hh Ii Jj Kk Ll Mm Nn Oo Pp Qq Rr Ss Tt Uu Vv Ww Xx Yy Zz 0123456789',29)+F(1160,420,640,'Figtree, per tutto il resto: testi, orari, numeri. Peso normale, medio solo per la voce che conta.',23)+
 elenco(1160,600,664,[('Titolo di pagina','Marcellus 62'),('Titolo di sezione','Marcellus 29'),('Nome in elenco','Marcellus 21'),('Testo','Figtree 17, interlinea 1,55')],h=66)+F(1160,892,640,'Sono le misure del sito, in punti schermo. Su carta si dividono per due.',20)+num(3))

# 4 colori
cs=[(56,'Bianco','#F6F6F4',BLU),(476,'Blu notte','#13233A',BIA),(906,'Pietra','#E7E6E1',BLU),(1116,'Blu Golfo','#3D5A80',BIA),(1374,'Acqua','#D4E1E2',BLU),(1552,'Foschia','#A9BDC6',BLU),(1738,'Teak','#7A5236',BIA)]
tav('4 Colori',PIE,I('render/campionario.jpg',0,0,1920,1080)+''.join(F(x,676,190,f'{n}<br>{c}',18,t) for x,n,c,t in cs)+F(1836,262,84,'Ottone<br>#A8834B',16)+
 tit('I colori',96,924)+modo('Il suo guardaroba.',96,988)+
 F(620,926,540,'Lino bianco e lana blu, quasi sempre. La larghezza delle stoffe dice quanto usare ogni colore.',22)+F(1244,926,480,'Il teak è una cintura: una per pagina. L’ottone è un gemello: piccolo, sul blu.',22)+num(4))

# 5 tono
def riga(y,a,it,en): return R(900,y,924,1,FOS)+F(900,y+20,200,a,21,GR)+T(1110,y+17,714,it,26,x_=U)+F(1110,y+58,714,en,21,GR)
tav('5 Tono e carattere',BIA,I('foto/riferimento-camicia.jpg',0,0,800,1080,'50% 46%')+tit('Un gentiluomo italiano',900,84,w=920)+
 F(900,160,860,'È di Forio e chiama le baie per nome. Arriva prima, parla poco, dà del tu. Porta gli ospiti in barca come porterebbe gli amici: il resto si capisce da come apparecchia.',25)+
 riga(350,'Saluta','Buon mare!','Resta in italiano, sempre.')+riga(456,'Invita',f'Can’t wait to {em("sea")} you','La battuta, solo in inglese.')+riga(562,'Apparecchia','Il pranzo lo facciamo alla boa','We have lunch moored at a buoy.')+
 riga(668,'Avvisa','Se il mare non va, te lo diciamo prima','If the sea isn’t right, we tell you beforehand.')+riga(774,'Si congeda','A domani, se vuoi','See you tomorrow, if you like.')+R(900,880,924,1,FOS)+
 F(900,906,780,'Non grida, non mette in fila aggettivi, non usa emoji e non dice mai quanto è elegante.',23)+F(900,1010,600,RIF,18)+num(5))

# 6 immagini
tav('6 Immagini',BIA,I('foto/divano-scia.jpg',0,0,1180,789)+I('foto/riferimento-sguardo.jpg',1186,0,734,489,'60% 50%')+I('foto/pranzo.jpg',1186,495,364,294,'50% 66%')+I('foto/plancetta-acqua.jpg',1556,495,364,294,'50% 70%')+
 tit('Le immagini',96,836)+modo('Guarda prima di parlare.',96,902)+
 F(620,838,520,'La barca vuota e pronta, l’acqua, le mani, la tavola. Lui si vede di spalle o di profilo, mai in posa: guarda il mare, non noi.',22)+
 F(1186,838,560,'Sole pieno o ultima luce. Niente filtri, cornici o immagini generate. Lino, cotone, legno: nessuna marca in vista.',22)+F(1186,1010,520,'L’uomo di spalle è una foto di riferimento, da rifare a bordo.',18)+num(6))

# 7 tipografia applicata
tav('7 Tipografia applicata',BIA,I('foto/porto.jpg',0,0,900,1080,'50% 60%')+
 T(996,84,860,'Una giornata<br>a Ischia',92,lh=1.06,x_=U)+
 F(1000,318,396,'Si esce da Forio in mattinata e si fa il giro dell’isola. Ci si ferma alla boa, si fa il bagno, si pranza a bordo.',23)+F(1428,318,396,'We leave Forio in the morning and go around the island. We moor at a buoy, swim and have lunch on board.',23,GOL)+
 elenco(1000,560,824,[('Partenza','fra le 9 e le 10:30'),('Durata','sette ore'),('A bordo','fino a dieci ospiti'),('Aperitivo','compreso')],h=62)+
 f'<div style="position:absolute;left:1000px;top:862px;font-family:Marcellus,serif;font-size:25px;line-height:1.1;text-transform:uppercase;padding-bottom:8px;border-bottom:1px solid {BLU}">Chiedi una data</div>'+
 F(1000,956,700,'Come sul sito: titolo raccolto, due lingue affiancate, elenco a filo sottile, collegamento sottolineato.',21)+num(7))

# 8 illustrazioni
pos=[('granchio',110,330,270),('conchiglia',470,300,250),('barca',810,320,290),('limoni',1190,330,225),('stella',1530,310,270),
     ('ventaglio',120,690,255),('cavalluccio',470,660,145),('uva',700,680,225),('tortiglione',990,700,250),('perla',1300,690,215),('pranzo',1560,680,240)]
tav('8 Illustrazioni',BIA,tit('I disegni')+modo('Il suo taccuino.')+F(1000,90,824,'Undici disegni a penna della famiglia Almar: una linea sola, che si ingrossa e si assottiglia. Nessun riempimento. Su una pagina ne basta uno, piccolo.',23)+
 ''.join(D(n,'blu',x,y,w=w) for n,x,y,w in pos)+F(96,1010,1500,'Gelato, palma, bikini, infradito e gli altri restano in archivio, per Instagram.',20)+num(8))

# 9 ceramiche
tav('9 Illustrazioni sulla ceramica',BIA,I('render/ceramiche.jpg',0,0,1920,850,'50% 55%')+tit('Sulla ceramica',96,892)+modo('Apparecchia anche per un caffè.',96,958)+
 F(760,896,480,'Un disegno solo al centro del piatto. I raggi del sole diventano il bordo.',23)+F(1300,896,440,'Blu notte per il servizio grande, blu Golfo per quello piccolo. Dipinti a mano.',23)+num(9))

# 10 motivi
tav('10 Motivi',BIA,I(C('orizzonte','t10a',640,800,.679,BLU,OTT,BIA),0,0,640,800)+I(C('onda','t10b',640,800,.625,ACQ,GOL),640,0,640,800)+I(C('raccolta','t10c',640,800,.7407,BIA,BLU,OTT),1280,0,640,800)+
 ''.join(T(x,838,500,a,34,x_=U)+F(x,890,470,b,22) for x,a,b in ((96,'Orizzonte','Il mezzo sole in fila. È il motivo principale.'),(704,'Onda','Una sola onda, ripetuta. Per carta e interni.'),(1344,'Raccolta','Tutti i disegni insieme. Solo sui tessuti.')))+F(96,1006,1500,'I motivi sono fodere: si vedono quando si apre la giacca, la busta, la scatola.',24,GOL)+num(10))

# 11 motivi applicati
tav('11 Motivi applicati',BIA,I('render/guardaroba.jpg',0,0,1220,820,'40% 50%')+I('render/tessuti.jpg',1226,0,694,820,'34% 50%')+tit('I motivi, addosso',96,862,w=620)+modo('Un dettaglio solo, e lo nota chi deve.',96,928,w=560)+
 F(760,866,460,'La pochette porta la Raccolta. I gemelli sono due soli in ottone. Il portabiglietti in cuoio ha il logo impresso a secco.',22)+F(1300,866,500,'Foulard con bordo blu Golfo, da regalare a chi torna. Scatola con il sole in rilievo.',22)+num(11))

# 12 insegne
tav('12 Insegne',BIA,I('render/insegna.jpg',0,0,1180,664)+I('render/targa.jpg',1186,0,734,664,'60% 50%')+I('render/poppa.jpg',0,670,780,410,'50% 50%')+
 tit('Le insegne',860,724)+modo('La porta di casa, sul molo.',860,790,w=420)+F(860,846,420,'Disco in ferro verniciato, filo in ottone. Di notte si illumina il muro, non l’insegna.',22)+
 P(1344,730,480,['Targa in ottone inciso, che col tempo scurisce.','A poppa, lettere in ottone sul mogano. Vale se la barca si chiamerà Almar: [nome della barca].'],22)+num(12))

# 13 borse
tav('13 Borse',BIA,I('render/borse.jpg',356,0,1564,880)+tit('Le borse',96,84,w=250)+modo('Viaggia leggero.',96,150,w=240)+
 F(360,920,560,'Tela di cotone pesante. Sulla bianca un disegno, sulla blu l’orizzonte.',23)+F(1100,920,480,'Il telo è bianco, con il motivo solo sull’orlo.',23)+num(13))

# 14 biglietti e corrispondenza
tav('14 Biglietti in rilievo',BIA,I('render/biglietti.jpg',0,0,1340,1080,'33% 50%')+tit('I biglietti',1410,84,w=420)+modo('Si riconosce dalla stretta di mano.',1410,150,w=420)+
 P(1410,246,414,['Il sole sale dalla carta: si sente con il pollice prima ancora di leggere.'],24)+
 elenco(1410,372,414,[('Formato','85 × 55 mm'),('Carta','cotone, 600 g'),('Sole','rilievo a secco'),('Scritta','impressa, blu notte'),('Nome','inchiostro in rilievo'),('Bordo','blu notte')],h=54,s=22,s2=20,w2=.62)+
 P(1410,740,414,['La versione blu ha l’orizzonte e il bordo in lamina ottone. È quella da dare di persona, a pochi.','Il file per la tipografia è pronto, con rilievo e lamina su strati separati.'],22)+num(14))
tav('14 Corrispondenza',BIA,I('render/lettera.jpg',0,0,1290,790,'45% 50%')+I('render/stampati.jpg',1296,0,624,790,'40% 50%')+tit('La corrispondenza',96,836,w=620)+modo('Scrive ancora a mano, quando conta.',96,902,w=560)+
 F(760,840,420,'Carta da lettere, cartoncino con la conchiglia in rilievo, busta chiusa con ceralacca blu.',22)+F(1244,840,540,'A bordo: benvenuto, menu, sottobicchieri, etichetta in cuoio per il bagaglio. Il teak compare una volta sola.',22)+num(14))

# 15 post
ps=sorted(f for f in os.listdir(Q+'/../social') if f.startswith('post'))
tav('15 Post',PIE,''.join(I('social/'+p,560+(i%3)*448,24+(i//3)*524,416,508) for i,p in enumerate(ps))+tit('I post',w=420)+modo('Racconta poco, e bene.',w=400)+
 P(96,250,390,['Una foto, una parola, una foto. Sulle immagini due o tre parole al massimo: il resto va nella didascalia, in italiano e in inglese.'],23)+
 F(96,900,390,'1080 × 1350, pronti da caricare.<br>@almar.ischia',20)+F(96,1010,90,'15',20))

# 16 storie
st=sorted(f for f in os.listdir(Q+'/../social') if f.startswith('storia'))
tav('16 Storie',PIE,''.join(I('social/'+p,28+i*378,28,350,622) for i,p in enumerate(st))+tit('Le storie',96,736)+modo('Saluta quando arrivi.',96,802,w=440)+
 F(620,742,520,'In alto e in basso resta vuoto: lì Instagram mette i suoi comandi.',23)+F(1200,742,560,'Sotto «Procida o Capri?» c’è il posto per il sondaggio. Le foto ferme si possono cambiare con un video girato a bordo.',23)+
 F(620,1010,800,'1080 × 1920, pronte da caricare.',20)+num(16))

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
