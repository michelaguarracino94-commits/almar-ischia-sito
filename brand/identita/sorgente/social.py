"""python3 social.py <cartella-lavoro>  → ../social/*.jpg (post 1080×1350, storie 1080×1920)"""
import sys,subprocess
from base import *
w=sys.argv[1]; P={}
# ── post
U='text-transform:uppercase;'; CE=U+'text-align:center;'
P['post-1-buon-mare']=(1350,BLU,I('foto/passavanti-verticale.jpg',0,0,1080,1350,'50% 30%')+T(80,84,920,'Buon mare',92,BIA,x_=U))
P['post-2-sea-you']=(1350,BIA,T(80,500,920,f'Can’t wait<br>to {em("sea")} you',104,BLU,lh=1.1,x_=CE)+D('barca','blu',450,190,w=180)+F(80,800,920,'Ci vediamo alla Marina di Forio.',34,x_='text-align:center')+L('scritta','blu',440,1190,200))
P['post-3-alla-boa']=(1350,BIA,I('foto/pranzo.jpg',0,0,1080,1110,'50% 62%')+T(80,1158,920,'A tavola, alla boa',50,x_=U)+F(80,1224,920,'Lunch on board, moored at a buoy.',32,GOL))
P['post-4-tramonto']=(1350,BLU,SOLE('ottone',540,690,620)+R(0,690,1080,2,BIA)+T(80,790,920,'Dalle 19 alle 22',74,BIA,x_=CE)+F(80,900,920,'Il tramonto, dal mare.<br>Sunset, from the water. 7 to 10 pm.',34,BIA,x_='text-align:center'))
P['post-5-aprea']=(1350,BIA,I('foto/fiancata.jpg',0,0,1080,1350,'60% 60%'))
P['post-6-rotte']=(1350,BIA,T(80,84,920,'Dove si va',74,x_=U)+''.join(R(80,250+i*150,920,2,FOS)+T(80,250+i*150+50,600,n,50,x_=U)+F(500,250+i*150+54,500,t,32,x_='text-align:right') for i,(n,t) in enumerate((('Ischia','il giro dell’isola'),('Procida','con Ischia'),('Capri','i Faraglioni'),('Amalfi','e Positano'),('Ventotene','l’isola di tufo'))))+R(80,1000,920,2,FOS)+F(80,1040,920,'Un giorno intero, sette ore.<br>A full day, seven hours.',34)+L('sole','blu',880,1150,120))
# ── storie: liberi 250 px in alto e 340 in basso, dove Instagram mette i suoi comandi
P['storia-1-benvenuto']=(1920,BLU,L('sole','ottone',480,270,120)+T(80,450,920,'Benvenuti a bordo',80,BIA,x_=CE)+F(80,570,920,'Welcome aboard.',40,BIA,x_='text-align:center')+I('foto/passavanti-verticale.jpg',0,720,1080,1200,'50% 62%'))
P['storia-2-partenza']=(1920,BLU,SOLE('ottone',540,900,640)+R(0,900,1080,2,BIA)+T(60,1000,960,'Si parte fra le 9<br>e le 10:30',82,BIA,lh=1.16,x_=CE)+F(60,1230,960,'Dalla Marina di Forio.<br>We leave between 9 and 10:30 am.',40,BIA,x_='text-align:center'))
P['storia-3-forio']=(1920,BIA,I('foto/baia.jpg',0,0,1080,1240,'50% 40%')+T(80,1300,920,'Si decide insieme<br>dove fermarsi',68,lh=1.16,x_=U)+F(80,1488,920,'We choose the stops together.',38,GOL))
P['storia-4-sondaggio']=(1920,ACQ,D('conchiglia','blu',410,330,w=260)+T(80,790,920,'Procida<br>o Capri?',120,BLU,lh=1.1,x_=CE)+F(80,1080,920,'Procida or Capri?',40,x_='text-align:center'))
P['storia-5-in-borsa']=(1920,BIA,T(80,290,920,'In borsa',80,x_=U)+F(80,400,800,'What to pack',38,GOL)+''.join(R(80,y,920,2,FOS)+D(d,'blu',80+(170-a)/2,y+40,w=a)+T(350,y+72,650,t,50,x_=U)+F(350,y+140,600,e,34,GOL) for y,d,a,t,e in ((560,'bikini',160,'Il costume','Swimwear'),(840,'infradito',150,'Le infradito','Flip-flops'),(1120,'sole',150,'La crema solare','Sunscreen')))+R(80,1400,920,2,FOS))
for n,(h,bg,o) in P.items():
    open(f'{w}/{n}.html','w').write(locale(pagina(1080,h,bg,o)))
    subprocess.run(['node',Q+'/foto.js',f'{w}/{n}.html',f'{w}/{n}.png','1080',str(h),'1'],check=True)
    subprocess.run(['convert',f'{w}/{n}.png','-quality','90',f'{Q}/../social/{n}.jpg'],check=True)
