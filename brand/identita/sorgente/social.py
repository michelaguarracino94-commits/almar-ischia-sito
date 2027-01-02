"""python3 social.py <cartella-lavoro>  → ../social/*.jpg (post 1080×1350, storie 1080×1920)"""
import sys,subprocess
from base import *
w=sys.argv[1]; P={}
# ── post
P['post-1-buon-mare']=(1350,BLU,I('foto/passavanti-verticale.jpg',0,0,1080,1350,'50% 30%')+T(80,84,900,'Buon mare!',132,BIA))
P['post-2-sea-you']=(1350,BIA,D('barca','blu',80,110,w=430)+T(80,720,920,f'Can’t wait<br>to {em("sea")} you',150,BLU,lh=1.05)+F(80,1120,800,'Ci vediamo alla Marina di Forio.',38)+R(0,1254,1080,2,BLU))
P['post-3-alla-boa']=(1350,BIA,I('foto/pranzo.jpg',0,0,1080,1060,'50% 62%')+T(80,1112,700,'A tavola, alla boa',76)+F(80,1216,800,'Lunch on board, moored at a buoy.',36))
P['post-4-tramonto']=(1350,BLU,SOLE('ottone',540,690,760)+R(0,690,1080,3,BIA)+T(80,790,920,'Dalle 19 alle 22',118,BIA,x_='text-align:center')+F(80,950,920,'Il tramonto, dal mare.<br>Sunset, from the water. 7 to 10 pm.',38,BIA,x_='text-align:center'))
P['post-5-aprea']=(1350,BIA,I('foto/fiancata.jpg',0,0,1080,1350,'60% 60%'))
P['post-6-rotte']=(1350,BIA,T(80,86,920,'<br>'.join(['Ischia','Procida','Capri','Amalfi','Positano',em('Ventotene')]),150,BLU,lh=1.16)+R(0,1180,1080,2,BLU)+F(80,1222,920,'Un giorno intero, sette ore. &nbsp;A full day, seven hours.',36))
# ── storie: liberi 250 px in alto e 340 in basso, dove Instagram mette i suoi comandi
P['storia-1-benvenuto']=(1920,BLU,T(80,290,920,'Benvenuti<br>a bordo',150,BIA)+F(80,650,800,'Welcome aboard.',44,BIA)+I('foto/passavanti-verticale.jpg',0,780,1080,1140,'50% 62%'))
P['storia-2-partenza']=(1920,BLU,SOLE('ottone',540,900,820)+R(0,900,1080,3,BIA)+T(60,1000,960,'Si parte fra le 9<br>e le 10:30',124,BIA,x_='text-align:center')+F(60,1310,960,'Dalla Marina di Forio.<br>We leave between 9 and 10:30 am.',44,BIA,x_='text-align:center'))
P['storia-3-forio']=(1920,BIA,I('foto/baia.jpg',0,0,1080,1240,'50% 40%')+T(80,1290,920,'Si decide insieme<br>dove fermarsi',100)+F(80,1534,920,'We choose the stops together.',42))
P['storia-4-sondaggio']=(1920,ACQ,D('conchiglia','blu',80,280,w=470)+T(80,800,920,'Procida<br>o Capri?',190,BLU,lh=1.04)+F(80,1230,880,'Procida or Capri?',44))
P['storia-5-in-borsa']=(1920,BIA,T(80,280,920,'In borsa',150)+F(80,458,800,'What to pack',44)+''.join(R(80,y,920,2,PIE2)+D(d,'blu',100+(200-a)/2,y+40,w=a)+T(390,y+62,620,t,70)+F(390,y+150,600,e,40) for y,d,a,t,e in ((590,'bikini',200,'Il costume','Swimwear'),(890,'infradito',190,'Le infradito','Flip-flops'),(1190,'sole',190,'La crema solare','Sunscreen'))))
for n,(h,bg,o) in P.items():
    open(f'{w}/{n}.html','w').write(locale(pagina(1080,h,bg,o)))
    subprocess.run(['node',Q+'/foto.js',f'{w}/{n}.html',f'{w}/{n}.png','1080',str(h),'1'],check=True)
    subprocess.run(['convert',f'{w}/{n}.png','-quality','90',f'{Q}/../social/{n}.jpg'],check=True)
