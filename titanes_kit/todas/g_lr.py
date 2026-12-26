# Claude y las LR
from titan import *
BE=('#ffffff','#ffffff','#ffffff','#ffffff')
OJ=lambda a,b,d:(a,b,'#ffffff',d)
# ================= LIENZA, pintora
YE=('#ffe08a','#f0a830','#c07818','#6a3e0c'); LZP=R4('#f6d47a')
ficha('lienza',pelo=('#fff0b4','#f4cf6e','#d09a3a','#8a5c1c'),ojos=OJ('#ffb02a','#ffe89a','#7a3e0a'),fleco='recto',nuca='bob',manga=('larga',YE,BLA),brazo='lado',boca='sonrisa')
def _piv(p,w,g): piernas(p,'piel',None,'zapato',NE)
@pieza('lienza','piernas')
def _(p,w,g): piernas(p,'mallas',BLA,'zapato',NE)
@pieza('lienza','falda')
def _(p,w,g): falda(p,'plisada',NE,w)
@pieza('lienza','torso')
def _(p,w,g):
    m=torso(p,YE)
    for y in (97,105): q=p.poly([(58,y,c),(102,y,c),(102,y+4,c),(58,y+4,c)]); p.put(q,BLA[1],m); p.put(q&~sh(q,0,-1),BLA[2],m)
    cinto(p,YE,111.5,None,2.4)
@pieza('lienza','cuello')
def _(p,w,g): cuello(p,'alto',YE)
@pieza('lienza','detras2')
def _(p,w,g):
    for f in(-1,1):   # trencitas
        P=[(48,84),(42,94),(44,104),(38,112)]; P=[((x if f<0 else 160-x),y) for x,y in P]
        for a,b in zip(P,P[1:]):
            for u in(.1,.6): x,y=lerp(a,b,u); m=p.disc(x,y,6.4,5.4); p.vol(m,H['lienza']['pelo'],1)
        x,y=P[-1]; mech(p,[(x,y+2),(x-2,y+9),(x+1,y+15)],(7,6,.5),H['lienza']['pelo'],0); q=p.taper([(x-4,y+2),(x+4,y+2)],(3.4,3.4)); p.vol(q,RJ,1)
@pieza('lienza','mano2')
def _(p,w,g):   # libreta de dibujo
    with p.tf((22,110),-10):
        m=p.poly([(2,92,c),(34,92,c),(34,128,c),(2,128,c)]); p.vol(m,BLA,2); [p.vol(p.disc(x,92,1.7,2.6),NE,1) for x in range(5,34,6)]
        for P,col in(([(8,112),(14,102),(20,110),(28,100)],'#ff4a9a'),([(8,120),(18,116),(28,121)],'#2fb4d8'),([(10,104),(12,98)],'#ffb02a')): p.put(p.taper(P,(2.4,2.8,2.4)),col,ero(m,2))
    mano(p,24,118,SK1,6)
@pieza('lienza','tocado')
def _(p,w,g):   # boina
    m=p.poly([(52,36,c),(48,24),(58,10),(80,4),(102,9),(114,22),(112,34,c),(98,29),(82,27.6),(66,30)]); p.vol(m,YE,4); p.put(p.poly([(62,14),(78,8),(94,10),(80,12),(66,19)]),YE[0],m)
    q=p.taper([(52,34),(66,30),(82,27.6),(98,29),(112,33)],(4,4,4,4,4)); p.vol(q,('#d08a28','#a8641a','#7a4410','#4a2808'),1); q=p.taper([(80,6),(82,0),(86,-3)],(3.4,3,2.4)); p.vol(q,YE,1)
    for x,y,r,col in((64,17,3,'#ff4a9a'),(98,16,2.6,'#2fb4d8'),(90,21,1.8,'#7a4ae0')): p.put(p.disc(x,y,r,r*.8),col,m)
@pieza('lienza','cara1')
def _(p,w,g):   # manchas de pintura
    p.put(p.taper([(63,66),(69,68)],(2.2,1.6)),'#2fb4d8',p.fc); p.put(p.taper([(90,69),(95,66)],(1.6,2.4)),'#ff4a9a',p.fc)
def gota(p,x,y,L,w_,col,hi):
    m=p.taper([(x,y),(x+.5,y+L*.6),(x,y+L)],(w_*.5,w_*.7,w_)); m|=p.disc(x,y+L,w_*.62); p.part(m,col); p.put(m&~sh(m,1,0),hi); return m
@pieza('lienza','arma')
def _(p,w,g):   # brocha gigante cargada de pintura
    m=p.taper([(138,152),(138,120),(138,70)],(5,7,9)); p.vol(m,WD,2); p.put(p.line([(140,146),(140,78)]),WD[0],m)
    m=p.poly([(130,72,c),(146,72,c),(149,46,c),(127,46,c)]); p.vol(m,AG,2); [p.put(p.line([(129,y),(147,y)]),AG[3],m) for y in(66,52)]
    m=p.poly([(126,47,c),(150,47,c),(157,24),(152,4),(138,-22,c),(130,-4),(121,20)]); p.vol(m,('#8a6a5a','#5a4038','#3a2824','#1e1412'),3)
    q=p.poly([(121,26),(128,30),(134,22),(141,31),(148,24),(156,28),(154,6),(138,-22,c),(130,-4)]); p.put(q&m,'#ff4a9a'); p.put(q&m&~sh(m,2,2),'#ffb0d8'); p.put(q&m&~sh(m,-3,-1),'#b81e6a')
    y=math.sin(w)*2; gota(p,127,24,12+y,4,'#ff4a9a','#ffb0d8'); gota(p,150,25,7-y,3.4,'#ff4a9a','#ffb0d8')
@pieza('lienza','emblema')
def _(p,w,g):   # paleta gigante con montones de pintura
    with p.tf((80,40),-14):
        m=p.poly([(80,-66),(140,-58),(178,-14),(172,44),(132,66),(118,96),(80,112),(20,104),(-18,60),(-22,4),(16,-48)]); h=p.disc(28,76,13,17); p.vol(m&~h,WD,4); p.part(dil(h,1)&~h,WD[3],None); p.put(m&~h&~sh(m&~h,3,3),WD[0])
        for P in([(0,20),(40,-20),(90,-44)],[(20,40),(80,0),(150,-20)],[(60,96),(110,60),(150,36)]): p.put(p.line(P),WD[2],m&~h)
        for x,y,r,cc in((30,-28,17,'#ff4a9a'),(76,-44,16,'#ffb02a'),(122,-34,16,'#ffe95a'),(150,2,16,'#4ad070'),(144,38,14,'#2fb4d8'),(0,18,15,'#7a4ae0'),(-2,54,12,'#e8354a')):
            P=R4(cc); q=p.disc(x,y,r,r*.86); 
            for a in range(0,360,60): t=math.radians(a+x); q|=p.disc(x+math.cos(t)*r*.8,y+math.sin(t)*r*.7,r*.42)
            p.vol(q,P,3); p.put(p.disc(x-r*.35,y-r*.35,r*.24,r*.16),'#ffffff')
# ================= LUBU, alabarda
HN=('#6a6a80','#34343f','#1e1e28','#0c0c12'); RL=('#ff7a5a','#d42a2a','#96161e','#4e0a12')
ficha('lubu',pelo=HN,ojos=OJ('#ff2a2a','#ffb08a','#7a0c14'),fleco='partido',atras='puntas',boca='colmillo',pest=0,ang=2.6,manga=('metal',('#e0e4f0','#a4a8bc','#666a80','#2c2e3c'),GO),brazo='cadera')
@pieza('lubu','piernas')
def _(p,w,g): piernas(p,'pantalon',NE,'metal',('#c8c8d8','#8a8a9c','#565668','#26262f'))
@pieza('lubu','falda')
def _(p,w,g):
    for f in(-1,1):
        G=g2(f); m=p.poly(G([(79,106,c),(58,106,c),(46,118),(42,132,c),(60,136,c),(72,128)])); p.vol(m,RL,3); p.put(m&~ero(m,2)&(p.yy>112),GO[1]); 
        for k in(0,1): p.put(p.line(G([(56-k*3,114+k*7),(74-k*2,115+k*7)])),RL[3],m)
    m=p.poly([(70,106,c),(90,106,c),(92,136,c),(80,142,c),(68,136,c)]); p.vol(m,RL,2); p.put(m&~ero(m,2)&(p.yy>112),GO[1]); q=p.poly([(80,114,c),(86,122,c),(80,130,c),(74,122,c)]); p.vol(q,GO,1)
@pieza('lubu','torso')
def _(p,w,g):
    m=torso(p,('#e0e4f0','#a4a8bc','#666a80','#2c2e3c')); p.put(p.line([(80,92),(80,108)]),'#2c2e3c',m)
    for f in(-1,1): G=g2(f); q=p.poly(G([(64,95,c),(77,96,c),(77,104),(68,105)])); p.vol(q,GO,1); q=p.poly(G([(67,97.6,c),(75,98.4,c),(75,103),(69,103.4)])); p.put(q,RL[1])
    cinto(p,RL,110,GO,3.6); cuello(p,'alto',RL)
@pieza('lubu','frente')
def _(p,w,g):
    for f in(-1,1): hombrera(p,('#e0e4f0','#a4a8bc','#666a80','#2c2e3c'),f,'placa',52,96,1.15); G=g2(f); q=p.poly(G([(40,94,c),(52,86),(64,90,c),(52,92)])); p.vol(q,GO,1)
@pieza('lubu','tocado')
def _(p,w,g):   # corona de faisan: dos plumas larguisimas
    for f in(-1,1):
        G=gc(f); s=math.sin(w+f)*2; P=G([(76,18),(62,-14),(34,-22+s),(14,-2+s),(6,34+s)]); m=p.taper(P,(5,6,6,5,1)); p.vol(m,RL,2); Q=p.cur(P)
        for i in range(6,len(Q)-3,9): a,b=Q[i],Q[min(len(Q)-1,i+3)]; d=(b-a)/(np.linalg.norm(b-a)+1e-6); p.put(p.line([(a[0]-d[1]*3,a[1]+d[0]*3),(b[0],b[1]),(a[0]+d[1]*3,a[1]-d[0]*3)]),NE[2],m)
    m=p.poly([(68,24,c),(70,10,c),(76,15),(81.5,4,c),(87,15),(93,10,c),(95,24,c)]); p.vol(m,GO,2); q=p.disc(81.5,17,3.2); p.vol(q,RL,1); m=p.taper([(64,25),(81.5,21.6),(99,25)],(4,5,4)); p.vol(m,GO,1)
def media_luna(p,x,y,f,pal=AG): m=p.poly([(x,y-13,c),(x+f*15,y-21,c),(x+f*22,y-2),(x+f*15,y+19,c),(x,y+12,c),(x+f*8,y)]); p.vol(m,pal,2); p.put(m&~sh(m,-f*2,0)&(np.abs(p.xx-x)>12),'#ffffff'); return m
@pieza('lubu','arma')
def _(p,w,g):   # fangtian ji: punta de lanza y dos medias lunas
    m=p.taper([(138,166),(138,90),(138,-20)],(6.4,6.4,6.4)); p.vol(m,('#d86a5a','#8a1c1e','#5a1016','#30080c'),2)
    for y in(140,84,30): q=p.taper([(134,y),(142,y)],(5,5)); p.vol(q,GO,1)
    for f in(-1,1): media_luna(p,138+f*5,-20,f); q=p.taper([(138,-14),(138+f*9,-16)],(4,4)); p.vol(q,GO,1); 
    m=p.poly([(131,-26,c),(145,-26,c),(146,-44),(138,-72,c),(130,-44)]); p.vol(m,AG,2); p.put(p.line([(138,-64),(138,-28)]),AG[3],m); m=p.poly([(130,-30,c),(146,-30,c),(144,-20,c),(132,-20,c)]); p.vol(m,GO,1)
    for k in range(4): x=132+k*4; q=p.taper([(x,-8),(x-3+math.sin(w+k)*2,6),(x-2+math.sin(w+k)*3,18)],(4,5,1)); p.part(q,RL[1]); p.put(q&~sh(q,1,0),RL[0])
@pieza('lubu','emblema')
def _(p,w,g):   # cuatro estandartes de guerra en abanico
    for a in(-52,-22,22,52):
        with p.tf((80,96),a):
            m=p.taper([(80,96),(80,-78)],(5,5)); p.vol(m,('#d86a5a','#8a1c1e','#5a1016','#30080c'),1); q=p.poly([(75,-78,c),(80,-100,c),(85,-78,c)]); p.vol(q,GO,1); f=1 if a>0 else -1
            m=p.poly([(80,-74,c),(80+f*40,-70,c),(80+f*36,-46),(80+f*42,-16,c),(80+f*24,-26),(80,-14,c)]); p.vol(m,RL,3); p.put(m&~ero(m,3),GO[1]); p.put(m&~ero(m,1),GO[2]); q=p.disc(80+f*18,-46,9); p.put(q&~p.disc(80+f*18,-46,6),GO[1]); p.put(p.disc(80+f*18,-46,3),GO[1])
# ================= SOLENNE, sacerdotisa del sol
PS=('#ffffff','#dfe2f4','#a8aed4','#5e6496')
ficha('solenne',pelo=PS,ojos=OJ('#ffc22a','#fff0a0','#8a5a0a'),fleco='recto',atras='ondas',lados='ondas',L=88,manga=('ancha',BLA,GO),brazo='lado',boca='seria')
@pieza('solenne','piernas')
def _(p,w,g): piernas(p,'piel',None,'descalza',None)
@pieza('solenne','falda')
def _(p,w,g):
    falda(p,'larga',BLA,w,GO); m=p.poly([(72,108,c),(88,108,c),(92,140,c),(68,140,c)]); p.vol(m,BLA,2); p.put(m&~ero(m,2),GO[1]); p.put(p.line([(80,112),(80,136)]),GO[1]); 
    for y in(120,130): q=p.poly([(80,y-4,c),(84,y,c),(80,y+4,c),(76,y,c)]); p.vol(q,GO,1)
@pieza('solenne','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.taper(P,(4,4,4)),GO,1) for P in([(66,92),(74,102),(80,110)],[(94,92),(86,102),(80,110)])]; cinto(p,GO,110,None,2.8); q=p.disc(80,110,5); p.vol(q,GO,1); p.put(p.disc(80,110,2.4),'#fff8d0'); cuello(p,'alto',GO)
@pieza('solenne','mano2')
def _(p,w,g):   # flama de luz en la palma
    y=96+math.sin(w*2)*1.4; m=p.poly([(22,y-26,c),(30,y-12),(29,y),(22,y+5),(15,y),(14,y-12)]); p.part(m,'#ffb02a','#a85a0a'); p.put(ero(m,2)&(p.yy>y-14),'#ffe27a'); p.put(p.disc(22,y-3,3.4,4.4),'#ffffff')
@pieza('solenne','tocado')
def _(p,w,g):
    m=p.taper([(56,43),(66,34),(82,30),(98,34),(107,43)],(3,3.6,4,3.6,3)); p.vol(m,GO,1)
    for a in(-60,-30,0,30,60):
        with p.tf((82,30),a): q=p.poly([(79.4,24,c),(84.6,24,c),(82,10 if a==0 else 14,c)]); p.vol(q,GO,1)
    q=p.disc(82,28,6); p.vol(q,GO,1); q=p.disc(82,28,3.4); p.vol(q,('#ffffff','#ffd86a','#ff9a2a','#8a4a0a'),1)
def solecito(p,x,y,r,n=8,pal=GO,L=.62,rot=0):
    for i in range(n):
        with p.tf((x,y),rot+i*360/n): q=p.poly([(x-r*.34,y-r*.86,c),(x+r*.34,y-r*.86,c),(x,y-r*(1+L),c)]); p.vol(q,pal,1)
    m=p.disc(x,y,r); p.vol(m,pal,2); return m
@pieza('solenne','arma')
def _(p,w,g):   # baculo del sol
    m=p.taper([(138,152),(138,60),(138,6)],(6,6,5.4)); p.vol(m,WD,2); 
    for y in(130,80,30): q=p.taper([(133,y),(143,y)],(4,4)); p.vol(q,GO,1)
    q=p.poly([(130,8,c),(146,8,c),(142,-2,c),(134,-2,c)]); p.vol(q,GO,1); m=solecito(p,138,-20,15,8,GO,.7,math.sin(w)*4); q=p.disc(138,-20,9.6); p.vol(q,('#fff8c8','#ffc93a','#f0902a','#8a4a0a'),2); p.put(p.disc(134,-24,3,2),'#ffffff')
@pieza('solenne','emblema')
def _(p,w,g):   # disco solar con rayos rectos y ondulados
    cx,cy=80,48
    for i in range(16):
        with p.tf((cx,cy),i*22.5):
            if i%2: q=p.taper([(cx,cy-66),(cx+5,cy-80),(cx-4,cy-92),(cx+1,cy-106)],(11,9,6,.6))
            else: q=p.poly([(cx-9,cy-66,c),(cx+9,cy-66,c),(cx,cy-114,c)])
            p.vol(q,GO,2)
    m=p.disc(cx,cy,72); p.vol(m,GO,3); m=p.disc(cx,cy,64); p.part(m,'#fff6d8',GO[3]); a=(p.xx-cx)**2+(p.yy-cy)**2; p.put(m&(a>52**2),'#ffe08a'); p.put(m&(a>59**2),'#ffc23a')
    for i in range(24): t=math.radians(i*15); p.put(p.line([(cx+math.cos(t)*53,cy+math.sin(t)*53),(cx+math.cos(t)*58,cy+math.sin(t)*58)]),GO[2])
# ================= KAGURA, sombrilla de tormenta
KP=('#ffb884','#f2743a','#c04a20','#6e240e'); MRD=('#e88ad8','#b0489c','#762a70','#3c1240')
ficha('kagura',pelo=KP,ojos=OJ('#3aa8ff','#c0ecff','#123e7a'),fleco='recto',nuca='bobp',manga=('corta',RJ,GO),brazo='cadera',boca='sonrisa')
@pieza('kagura','piernas')
def _(p,w,g): piernas(p,'pantalon',NE,'zapato',NE)
@pieza('kagura','falda')
def _(p,w,g):
    m=p.poly([(61,104,c),(99,104,c),(104,120),(106,136,c),(88,138,c),(86,120,c),(82,138,c),(54,136,c),(56,120)]); p.vol(m,RJ,3); p.put(m&~sh(m,0,-3),GO[1]); p.put(m&~sh(m,0,-1),GO[3]); p.put(p.line([(86,120),(84,136)]),GO[1])
@pieza('kagura','torso')
def _(p,w,g):
    m=torso(p,RJ); cuello(p,'alto',RJ); p.ln([(80,95),(88,99),(97,99)],GO[1],None,(2.4,2.4,2.4)); [p.vol(p.disc(x,y,2),GO,1) for x,y in((82,96),(90,99.6))]
    for x,y in((70,103),(88,107)): p.put(p.disc(x,y,3)&~p.disc(x+1,y-1,2),GO[1],m)
@pieza('kagura','tocado')
def _(p,w,g):   # chonguitos con funda y cinta
    for f in(-1,1):
        X=56 if f<0 else 107; m=p.disc(X,28,11,10.4); p.vol(m,BLA,2); q=p.disc(X,28,7.4,7); p.vol(q,RJ,1); G=gc(f); s=math.sin(w*2+f)*1.5
        for P in([(X,34),(X-f*(-8),44),(X-f*(-10)+s,54)],[(X,34),(X-f*(-3),46),(X-f*(-4)+s,58)]): q=p.taper(P,(4,5,3.6)); p.vol(q,BLA,1)
def sombrilla(p,x,y,R,pal,rayas,n=8,ry=.62,palo=1,rot=0):
    """sombrilla abierta de lado: copa con gajos"""
    m=p.poly([(x-R,y,c)]+[(x-R+2*R*(i+.5)/n,y-3-R*.05) if i%1==0 and k else (x-R+2*R*(i+1)/n,y+R*.06,c) for i in range(n) for k in(1,0)][:-1]+[(x+R,y,c),(x+R*.86,y-R*ry*.62),(x+R*.45,y-R*ry*.94),(x,y-R*ry-2),(x-R*.45,y-R*ry*.94),(x-R*.86,y-R*ry*.62)]); p.vol(m,pal,3)
    for i in range(1,n): u=-1+2*i/n; p.put(p.line([(x,y-R*ry),(x+u*R*.7,y-R*ry*.62),(x+u*R,y)]),rayas,m)
    q=p.poly([(x-3,y-R*ry,c),(x+3,y-R*ry,c),(x,y-R*ry-11,c)]); p.vol(q,GO,1); return m
@pieza('kagura','arma')
def _(p,w,g):   # sombrilla cerrada como lanza, con chispas
    m=p.taper([(138,146),(138,100)],(5,5)); p.vol(m,NE,1); m=p.taper([(138,150),(132,156),(128,150)],(5,5,4)); p.vol(m,GO,1)
    m=p.poly([(131,98,c),(145,98,c),(151,70),(148,20),(140,-34,c),(136,-34,c),(128,20),(125,70)]); p.vol(m,MRD,3); [p.put(p.line([(138,-30),(138+d,30),(138+d*1.3,96)]),MRD[3],m) for d in(-6,1,7)]; q=p.taper([(126,74),(150,68)],(5,5)); p.vol(q,GO,1); q=p.poly([(135,-32,c),(141,-32,c),(138,-52,c)]); p.vol(q,AG,1)
@pieza('kagura','emblema')
def _(p,w,g):   # sombrilla gigante abierta detras
    sombrilla(p,80,44,112,MRD,'#3c1240',9,.82); m=p.taper([(80,44),(80,120)],(6,6)); p.vol(m,NE,1)
    pass

# ================= CLAUDE, capitana pirata con su monito
RUB=('#fff0a8','#f6c04a','#c8842a','#7a4814'); AZ=('#6a86d8','#2c4ba8','#1c3076','#0e1840'); NAV=('#5a6eb4','#2a3672','#1c2450','#0e1230')
ficha('claude',pelo=RUB,ojos=OJ('#ff9a1a','#ffe08a','#7a3a0a'),fleco='ladod',atras='rizos',manga=('larga',NAV,GO),brazo='cadera',boca='sonrisa',ang=2.2)
@pieza('claude','piernas')
def _(p,w,g): piernas(p,'piel',None,'botalta',BR,suela=('#d8a068','#a06a3a','#6e4222','#40240f'))
@pieza('claude','falda')
def _(p,w,g): saco(p,NAV,w,24,orla=GO); falda(p,'short',NE,w,y=108)
@pieza('claude','torso')
def _(p,w,g):
    torso(p,BLA); p.put(p.poly([(68,92,c),(92,92,c),(86,102),(80,104),(74,102)]),SK1[1]); p.put(p.line([(80,96),(80,103)]),SK1[2])
    for f in(-1,1): G=g2(f); m=p.poly(G([(59,91,c),(70,91,c),(72,102),(68,112,c),(60,112,c)])); p.vol(m,NAV,2); p.put(m&~sh(m,-f*2,0),GO[1])
    m=p.taper([(64,92),(82,104),(98,112)],(8,8,8)); p.vol(m,RJ,2); cinto(p,BR,111,GO,3.6); q=p.taper([(96,112),(102,124),(98,138)],(8,9,5)); p.vol(q,RJ,2)
@pieza('claude','frente')
def _(p,w,g):
    for f in(-1,1): hombrera(p,GO,f,'fleco',50,95)
@pieza('claude','tocado')
def _(p,w,g):   # pano azul con puntos y nudo
    m=p.poly([(53,42,c),(54,28),(64,15),(82,11),(99,16),(109,29),(110,42,c),(98,33),(82,29.6),(66,33)]); p.vol(m,AZ,3)
    for x,y in((60,30),(68,22),(77,24),(80,16),(90,22),(99,24),(104,33),(72,30),(88,15)): p.put(p.disc(x,y,1.3),'#ffffff',m)
    s=math.sin(w*2)*2
    for P in([(54,36),(40,30),(28,34+s)],[(54,38),(42,42),(32,52-s)]): q=p.taper(P,(5,9,3)); p.vol(q,AZ,1)
    q=p.disc(53,37,4.6); p.vol(q,AZ,1)
def monito(p,x,y,k=1,w=0,ban=1):
    M=('#c8875a','#9a5a32','#6a3a1e','#3a1e0e'); CC=('#ffe8cc','#f4cfa0','#d0a070','#8a5a34')
    with p.tf((0,0),0,(x,y),k):
        q=p.taper([(-8,14),(-20,16),(-24,6),(-17+math.sin(w)*2,0)],(3.6,3.4,3,2)); p.vol(q,M,1)
        m=p.disc(0,10,10,9); p.vol(m,M,2); q=p.disc(1,12,5.6,5); p.put(q,CC[1])
        for e in(-1,1): q=p.disc(e*12,-6,4.6); p.vol(q,M,1); p.put(p.disc(e*12,-6,2.2),CC[2])
        m=p.disc(0,-6,11,10); p.vol(m,M,2); q=p.poly([(-8,-6),(-5,-12),(0,-9),(5,-12),(8,-6),(6,1),(0,3),(-6,1)]); p.put(q,CC[1])
        for e in(-3.6,3.6): p.put(p.disc(e,-6,1.8,2.2),'#2a1408'); p.dot(e-.6,-7,'#ffffff')
        p.put(p.taper([(-3,-.6),(0,.8),(3,-.6)],(1,1.2,1)),'#5a2a14')
        if ban: q=p.taper([(4,14),(14,10),(17,1)],(3,5.4,2)); p.vol(q,('#fff6a8','#ffd83a','#d8a01a','#7a5208'),1); q=p.taper([(-8,8),(0,14),(6,12)],(4,4,4)); p.vol(q,M,1)
@pieza('claude','todo')
def _(p,w,g): pass
@pieza('claude','mano2_atras')
def _(p,w,g): pass
@pieza('claude','detras2')
def _(p,w,g): monito(p,30,74+math.sin(w)*1.4,1.15,w)
@pieza('claude','arma')
def _(p,w,g):   # trabuco gigante de chispa, apuntando al cielo
    with p.tf((138,111),-8):
        m=p.poly([(133,130,c),(144,128,c),(145,104),(142,92,c),(132,92,c),(131,110)]); p.vol(m,WD,2); q=p.disc(138,131,6.4,4.6); p.vol(q,GO,1)
        m=p.poly([(131,94,c),(145,94,c),(145,30,c),(131,30,c)]); p.vol(m,WD,2); m=p.poly([(132,82,c),(144,82,c),(144,4,c),(132,4,c)]); p.vol(m,AG,2)
        for y in(74,48,22): q=p.poly([(130,y,c),(146,y,c),(146,y+5,c),(130,y+5,c)]); p.vol(q,GO,1)
        m=p.poly([(132,6,c),(144,6,c),(153,-20,c),(123,-20,c)]); p.vol(m,GO,2); q=p.disc(138,-20,14.4,4); p.part(q,'#241a14',GO[3])
        q=p.taper([(145,92),(154,86),(151,78)],(4,5,2.4)); p.vol(q,AG,1); q=p.poly([(145,98,c),(156,98,c),(154,108),(146,110,c)]); p.part(q&~ero(q,2),GO[1])
@pieza('claude','emblema')
def _(p,w,g):   # timon gigante con espadas cruzadas y un barril de monedas
    cx,cy,R=80,44,74
    for f in(-1,1):
        with p.tf((cx,cy),f*46): m=p.taper([(cx,cy+70),(cx+f*3,cy-30),(cx,cy-118)],(9,11,1)); p.vol(m,AG,2); q=p.disc(cx,cy+72,13,8); p.vol(q,GO,2); q=p.taper([(cx,cy+78),(cx,cy+96)],(6,6)); p.vol(q,BR,1)
    for i in range(8):
        with p.tf((cx,cy),i*45+22.5): q=p.taper([(cx,cy-20),(cx,cy-R)],(7,7)); p.vol(q,WD,2); q=p.taper([(cx,cy-R-6),(cx,cy-R-16),(cx,cy-R-30)],(7,11,7)); p.vol(q,WD,2); q=p.disc(cx,cy-R-31,4.4); p.vol(q,GO,1)
    a=p.disc(cx,cy,R+4)&~p.disc(cx,cy,R-12); p.vol(a,WD,3); b=p.disc(cx,cy,R-2)&~p.disc(cx,cy,R-6); p.part(b,GO[1],GO[3]); m=p.disc(cx,cy,22); p.vol(m,GO,2)
# ================= ATENA, lanza y casco
MO=('#c08ae0','#8a54b0','#5c3480','#2e1846'); AZA=('#8ac4ff','#3a86e0','#2458a8','#122c5c')
ficha('atena',pelo=MO,ojos=OJ('#4ac0ff','#d0f4ff','#164a8a'),fleco='recto',atras='medio',manga=('nada',None,None),brazo='lado',boca='seria')
@pieza('atena','piernas')
def _(p,w,g): piernas(p,'piel',None,'sandalia',GO)
@pieza('atena','detras')
def _(p,w,g): capa(p,AZA,w,1.05,138,GO)
@pieza('atena','falda')
def _(p,w,g):
    falda(p,'plisada',BLA,w,GO,y=114)
    for x in(62,71,80,89,98): m=p.poly([(x-4.4,108,c),(x+4.4,108,c),(x+4,121),(x,125),(x-4,121)]); p.vol(m,GO,1)
@pieza('atena','torso')
def _(p,w,g):
    m=torso(p,GO); p.put(p.line([(80,99),(80,109)]),GO[3],m); [p.put(p.taper([(80-f*3,103),(80-f*12,101)],(1.6,1)),GO[2],m) for f in(-1,1)]; p.vol(p.taper([(62,92),(72,98),(80,99.6),(88,98),(98,92)],(4,4,4,4,4)),AZA,1); q=p.disc(80,99,4.4); p.vol(q,GO,1); p.put(p.disc(80,99,2),AZA[1]); cinto(p,AZA,111,GO,2.8)
@pieza('atena','frente')
def _(p,w,g): [hombrera(p,GO,f,'placa',53,95) for f in(-1,1)]
@pieza('atena','mano2')
def _(p,w,g):   # egida: escudo redondo con lechuza
    x,y=20,112; m=p.disc(x,y,25,26); p.vol(m,GO,3); q=p.disc(x,y,19,20); p.vol(q,AZA,2)
    m=p.poly([(x-9,y-9,c),(x-7,y-14,c),(x,y-10),(x+7,y-14,c),(x+9,y-9,c),(x+9,y+7),(x,y+14),(x-9,y+7)]); p.vol(m,GO,1); [p.vol(p.disc(x+e,y-4,4),BLA,1) for e in(-4.4,4.4)]; [p.put(p.disc(x+e,y-4,1.6),'#17121a') for e in(-4.4,4.4)]; p.put(p.poly([(x-1.8,y-1,c),(x+1.8,y-1,c),(x,y+3,c)]),'#a8641a')
@pieza('atena','cab_atras')
def _(p,w,g):   # penacho blanco
    s=math.sin(w)*2; m=p.taper([(94,-12),(74,-16),(54,-4),(42,18),(38+s,44),(32+s,58)],(8,20,24,22,16,2)); p.vol(m,BLA,3); Q=p.cur([(90,-10),(72,-8),(54,8),(44,30),(38+s,50)])
    for i in range(6,len(Q)-4,9): a=Q[i]; p.put(p.line([(a[0],a[1]),(a[0]-8,a[1]-9)]),BLA[2],m); p.put(p.line([(a[0],a[1]),(a[0]+7,a[1]+4)]),BLA[2],m)
@pieza('atena','tocado')
def _(p,w,g):   # casco corintio levantado
    m=p.poly([(53,44,c),(52,30),(60,14),(78,6),(96,9),(108,22),(112,38,c),(104,42),(94,35),(82,38,c),(70,35),(60,42)]); p.vol(m,GO,4); p.put(p.poly([(62,18),(76,10),(92,11),(78,14),(66,23)]),GO[0],m)
    for x in(72,93): q=p.poly([(x-6,28),(x,24),(x+6,28),(x,31)]); p.part(q,'#3a2010',GO[3])
    q=p.taper([(78,38),(80,26),(74,8)],(6,5,4)); p.vol(q,GO,1); q=p.disc(82,33,3); p.vol(q,AZA,1)
@pieza('atena','arma')
def _(p,w,g):   # lanza de la sabiduria
    m=p.taper([(138,160),(138,60),(138,-24)],(6,6,6)); p.vol(m,('#ffe8a0','#d8a03a','#9a6820','#5a3a10'),2)
    for y in(140,96,30): q=p.taper([(133.6,y),(142.4,y)],(5,5)); p.vol(q,AZA,1)
    m=p.poly([(130,-24,c),(146,-24,c),(151,-44),(138,-86,c),(125,-44)]); p.vol(m,AG,3); p.put(p.line([(138,-78),(138,-28)]),AG[3],m); q=p.disc(138,-46,3.6); p.vol(q,AZA,1)
    for f in(-1,1): q=p.taper([(138,-22),(138+f*12,-28),(138+f*17,-40)],(6,6,1)); p.vol(q,GO,1)
@pieza('atena','emblema')
def _(p,w,g):   # lechuza dorada con las alas abiertas
    P2=('#fff2c8','#e8bc5a','#b0803a','#5e3e18')
    for f in(-1,1):
        G=g2(f)
        for i in range(7):
            a=-8-i*15; r=math.radians(a); L=112-abs(i-2)*7; x0,y0=60,26; q=p.taper(G([(x0,y0+i*4),(x0+math.cos(math.pi+r)*-0-math.cos(r)*L*.55,y0+i*4+math.sin(r)*L*.5-14),(x0-math.cos(r)*L,y0+i*7+math.sin(-r)*0-60+i*22)]),(16,20,4)); p.vol(q,P2 if i%2 else GO,2)
        q=p.taper(G([(64,20),(40,4),(10,-14)]),(24,22,8)); p.vol(q,GO,3)
    m=p.poly([(52,-46,c),(62,-34),(80,-38),(98,-34),(108,-46,c),(112,-14),(106,30),(80,50),(54,30),(48,-14)]); p.vol(m,GO,4)
    for x in(66,94): q=p.disc(x,-14,14); p.vol(q,BLA,2); q=p.disc(x,-14,8.6); p.vol(q,AZA,2); p.put(p.disc(x,-14,4.6),'#ffffff')
    q=p.poly([(75,-6,c),(85,-6,c),(80,8,c)]); p.vol(q,('#ffd08a','#e8842a','#a8561a','#5a2a0a'),1)
# ================= DAKOTA, vaquera
CFE=('#c87a4a','#94502c','#643420','#381a10'); JE=('#8ab4e8','#4a78b8','#30528a','#182c50')
ficha('dakota',pelo=CFE,ojos=OJ('#ffb43a','#fff0b0','#7a3a0a'),fleco='partido',atras='medio',manga=('larga',RJ,None),brazo='cadera',boca='sonrisa',ang=2.)
@pieza('dakota','piernas')
def _(p,w,g):
    piernas(p,'pantalon',JE,'botin',BR)
    for x in(66,94): q=p.taper([(x-9,130),(x+9,130)],(5,5)); p.vol(q,('#d8e8ff','#a8c8f0','#7a9ac8','#304a78'),1)
@pieza('dakota','falda')
def _(p,w,g):
    m=p.poly([(60,106,c),(100,106,c),(105,118),(105,126,c),(55,126,c),(55,118)]); p.vol(m,JE,2)
    for f in(-1,1):   # chaparreras con flecos
        G=g2(f); m=p.poly(G([(64,108,c),(52,112),(48,134,c),(60,138,c),(70,132,c),(70,114)])); p.vol(m,BR,2); [p.put(p.taper(G([(50+k*.2,116+k*5),(43+math.sin(w+k)*1,120+k*5)]),(2.2,1)),BR[1]) for k in range(4)]
@pieza('dakota','torso')
def _(p,w,g):
    m=torso(p,RJ)
    for x in(66,74,86,94): p.put(p.line([(x,92),(x,111)]),'#ffb0a0',m)
    for y in(98,105): p.put(p.line([(60,y),(100,y)]),'#ffb0a0',m); p.put(p.line([(60,y+2),(100,y+2)]),RJ[2],m)
    cinto(p,BR,111,GO,3.8); q=p.disc(80,111,6,4.6); p.vol(q,GO,1); cuello(p,'camisa',RJ); m=p.poly([(66,91,c),(94,91,c),(80,106,c)]); p.vol(m,('#ffd08a','#f09a3a','#b8641e','#6a340e'),1); [p.put(p.disc(x,y,1),'#ffffff',m) for x,y in((74,94),(80,99),(86,94))]
@pieza('dakota','tocado')
def _(p,w,g):   # sombrero vaquero
    m=p.poly([(36,24,c),(30,14),(40,16),(58,24),(82,28),(106,24),(124,15),(134,12),(128,24,c),(110,36),(82,41),(54,36)]); p.vol(m,BR,3); p.put(p.line([(38,22),(60,32),(82,35),(106,31),(126,20)]),BR[3],m)
    m=p.poly([(60,29,c),(60,8),(68,-6),(78,-1),(82,3),(88,-2),(97,-7),(104,8),(105,28,c),(82,33)]); p.vol(m,BR,4); p.put(p.poly([(66,2),(72,-2),(76,4),(70,10)]),BR[0],m); q=p.taper([(60,24),(82,29.6),(105,23)],(6,6.6,6)); p.vol(q,RJ,1); estrella(p,82,27,6,GO)
@pieza('dakota','mano2_atras')
def _(p,w,g): pass
def lazo(p,x,y,rx,ry,col=('#ffe6a8','#dcb060','#a87a34','#5e4014'),rot=0,g=5):
    with p.tf((x,y),rot):
        a=p.disc(x,y,rx,ry)&~p.disc(x,y,rx-g,ry-g); p.vol(a,col,1); n=int(rx/2.6)
        for i in range(n): t=TAU*i/n; p.put(p.line([(x+math.cos(t)*(rx-g),y+math.sin(t)*(ry-g)),(x+math.cos(t+.1)*rx,y+math.sin(t+.1)*ry)]),col[3],a)
@pieza('dakota','arma')
def _(p,w,g):   # revolver gigante de plata
    with p.tf((138,111),-14):
        m=p.poly([(131,106,c),(145,102,c),(150,126),(146,136,c),(134,136,c),(136,122)]); p.vol(m,WD,2); q=p.disc(141,120,3); p.vol(q,GO,1)
        m=p.poly([(130,104,c),(147,104,c),(148,64,c),(131,64,c)]); p.vol(m,AG,2); q=p.poly([(126,96,c),(149,96,c),(149,72,c),(126,72,c)]); p.vol(q,AG,3); [p.put(p.line([(x,74),(x,94)]),AG[3],q) for x in(132,138,144)]
        m=p.poly([(133,66,c),(145,66,c),(145,-24,c),(133,-24,c)]); p.vol(m,AG,2); p.put(p.line([(141,62),(141,-20)]),'#ffffff',m); q=p.poly([(130,-22,c),(148,-22,c),(148,-32,c),(130,-32,c)]); p.vol(q,AG,1); p.put(p.disc(139,-31,4,1.6),'#17121a'); q=p.poly([(145,-22,c),(151,-20,c),(145,-10,c)]); p.vol(q,GO,1)
        q=p.taper([(147,102),(156,98),(154,90)],(4,5,2)); p.vol(q,AG,1)
@pieza('dakota','emblema')
def _(p,w,g):   # craneo de toro con cuernos y el lazo girando
    lazo(p,80,40,112,92,rot=0,g=8); HU=('#fffaea','#eedcb0','#bd9a62','#70522c')
    for f in(-1,1): G=g2(f); q=p.taper(G([(56,0),(20,-10),(-14,-38),(-14,-78),(4,-96)]),(24,24,20,12,1)); p.vol(q,HU,3); q=p.taper(G([(58,2),(40,-2)]),(26,26)); p.vol(q,BR,2)
    m=p.poly([(50,-22,c),(110,-22,c),(114,2),(104,28),(98,64),(80,76),(62,64),(56,28),(46,2)]); p.vol(m,HU,4); [p.part(p.poly(g2(f)([(56,8,c),(72,14,c),(68,26),(58,22)])),'#4a2c14',HU[3]) for f in(-1,1)]; estrella(p,80,-4,12,RJ)
# ================= HIEDRA, driada
VP=('#e0f4b4','#a8d078','#74a04c','#3e5e28'); VO=('#7ac05a','#3f7a34','#2a5626','#142e14'); MAD=('#c09468','#8a5e3a','#5e3c24','#341e10')
ficha('hiedra',pelo=VP,ojos=OJ('#6ae83a','#e4ffb0','#1e5a14'),fleco='lado',atras='ondas',lados='ondas',L=86,manga=('nada',None,None),brazo='lado',boca='colmillo')
@pieza('hiedra','piernas')
def _(p,w,g): piernas(p,'piel',None,'bota',BR,suela=VO)
@pieza('hiedra','falda')
def _(p,w,g):
    falda(p,'picos',VO,w)
    for i,(x,y,a) in enumerate(((58,112,110),(68,113,98),(80,113,90),(92,113,82),(102,112,70))): hoja(p,x,y,18,a+math.sin(w+i)*3,VO,.44)
@pieza('hiedra','torso')
def _(p,w,g): torso(p,VO); cuello(p,'tubo',VO,SK1); [p.ln([(72,100),(76+k*0,110)],VO[3]) for k in(0,)]; [p.ln([(76,101+k*3),(84,103+k*3)],MAD[0]) for k in range(3)]; cinto(p,BR,111,GO,2.8); p.ln([(70,92),(80,97),(90,92)],MAD[1],None,(1.6,1.6,1.6)); flor(p,80,97,4,BLA)
@pieza('hiedra','tocado')
def _(p,w,g):   # cornamenta de ramas con hojas y flores
    for f in(-1,1):
        G=gc(f)
        for P,ww in(([(66,26),(54,10),(50,-10),(40,-26)],(8,7,5,2)),([(53,6),(40,2),(30,-10)],(5,4,1.4)),([(50,-8),(58,-20),(56,-32)],(5,4,1.4))): q=p.taper(G(P),ww); p.vol(q,MAD,1)
        for x,y,a in((40,-26,200),(30,-10,190),(56,-32,-80),(44,0,150)): x,y=G([(x,y)])[0]; hoja(p,x,y,12,a if f<0 else 180-a,VO)
    for x,y,r in((62,28,6),(72,23,6.4),(101,30,5.4),(92,24,5)): flor(p,x,y,r,BLA)
@pieza('hiedra','mano2')
def _(p,w,g):   # enredadera viva
    P=[(22,112),(8,104),(4,88),(14,76),(8+math.sin(w)*3,60)]; q=p.taper(P,(6,6,5,4,1)); p.vol(q,VO,1); [hoja(p,x,y,10,a) for x,y,a in((6,100,200),(6,86,160),(13,76,-30),(9,66,190))]; mano(p,22,110,SK1,6)
@pieza('hiedra','arma')
def _(p,w,g):   # baston de rama con hoja gigante
    m=p.taper([(136,152),(140,110),(136,64),(141,20),(136,-4)],(8,8,8,9,7)); p.vol(m,MAD,2); [p.put(p.line(P),MAD[3],m) for P in([(138,140),(141,112),(138,84)],[(138,54),(140,30)])]
    q=p.taper([(139,34),(152,24),(156,10)],(6,5,2)); p.vol(q,MAD,1); hoja(p,155,12,18,-60); q=p.taper([(138,60),(126,50),(124,40)],(5,4,1.6)); p.vol(q,MAD,1); hoja(p,125,42,14,-120)
    hoja(p,136,0,44,-74,('#d4f89a','#78cc4a','#3f8a34','#1e4a20'),.5); hoja(p,136,2,28,-150,('#d4f89a','#78cc4a','#3f8a34','#1e4a20'),.5); flor(p,136,2,8,('#ffd8ea','#ff8ab8','#d05088','#7a1e4a'))
@pieza('hiedra','emblema')
def _(p,w,g):   # arbol antiguo que abre sus ramas
    m=p.poly([(48,130,c),(54,60),(40,20),(52,16),(64,34),(80,20),(98,34),(110,14),(122,20),(106,62),(114,130,c)]); p.vol(m,MAD,5); [p.put(p.line(P),MAD[3],m) for P in([(66,120),(68,70),(60,36)],[(94,120),(92,70),(100,38)],[(80,110),(80,46)])]
    for f in(-1,1):
        G=g2(f)
        for P,ww in(([(48,24),(22,6),(4,-24),(-20,-36)],(16,13,9,3)),([(24,8),(-4,10),(-28,26)],(10,8,2)),([(10,-14),(18,-40),(14,-62)],(9,7,2))): q=p.taper(G(P),ww); p.vol(q,MAD,2)
        for i,(x,y,r) in enumerate(((-20,-40,24),(12,-64,26),(-32,22,20),(-2,-10,22),(44,-74,26),(70,-84,22))):
            x,y=G([(x,y)])[0]; al=np.zeros_like(p.a)
            for k in range(7): t=k*TAU/7+i; al|=p.disc(x+math.cos(t)*r*.62,y+math.sin(t)*r*.5,r*.48)
            al|=p.disc(x,y,r*.7); p.vol(al,VP if i%2 else ('#b8e87a','#6ab048','#3f7a34','#1e4420'),4)
            if i%2==0: flor(p,x-4,y-4,6,('#ffffff','#ffe4f0','#e8a8c8','#8a4a6a'))
# ================= ARAMIS, mosquetera
AM=('#6a8ae8','#2c4cb0','#1c327a','#0e1a44'); CAO=('#d8844a','#a04c26','#6e2e16','#3a160a')
ficha('aramis',pelo=CAO,ojos=OJ('#3a7aff','#c4dcff','#122a7a'),fleco='partido',atras='rizos',manga=('larga',BLA,GO),brazo='cadera',boca='sonrisa')
@pieza('aramis','piernas')
def _(p,w,g): piernas(p,'pantalon',BR,'botalta',BR,suela=('#d8a068','#a06a3a','#6e4222','#40240f'))
@pieza('aramis','detras')
def _(p,w,g): capa(p,AM,w,.96,136,GO)
@pieza('aramis','falda')
def _(p,w,g): m=p.poly([(61,106,c),(99,106,c),(106,126,c),(90,124,c),(80,134,c),(70,124,c),(54,126,c)]); p.vol(m,AM,3); p.put(m&~ero(m,3)&(p.yy>110),GO[1]); p.put(m&~ero(m,1)&(p.yy>110),GO[3]); p.put(p.line([(80,110),(80,130)]),GO[1],m)
@pieza('aramis','torso')
def _(p,w,g): m=torso(p,AM); p.put(p.line([(80,92),(80,111)]),GO[1],m); p.put(p.line([(81,92),(81,111)]),GO[2],m); q=p.poly([(86,94,c),(91,94,c),(91,97,c),(94,97,c),(94,101,c),(91,101,c),(91,106,c),(86,106,c),(86,101,c),(83,101,c),(83,97,c),(86,97,c)]); p.vol(q,GO,1); cinto(p,BR,111,GO,3.6); m=p.poly([(64,90,c),(96,90,c),(98,96),(90,98,c),(84,95,c),(80,100,c),(76,95,c),(70,98,c),(62,96)]); p.vol(m,BLA,1)
@pieza('aramis','tocado')
def _(p,w,g):   # sombrero de ala ancha con pluma
    s=math.sin(w)*2
    m=p.poly([(34,34,c),(40,18),(62,18),(82,24),(104,14),(124,10),(130,22,c),(116,34),(96,38),(82,40),(60,38)]); p.vol(m,AM,3); m=p.poly([(58,26,c),(60,6),(74,-1),(94,0),(104,8),(106,24,c),(82,31)]); p.vol(m,AM,4); q=p.taper([(58,23),(82,28),(106,21)],(5,5.4,5)); p.vol(q,GO,1)
    P=[(68,18),(52,0),(34,-6),(18,4+s),(10,20+s)]; m=p.taper(P,(8,20,22,18,3)); p.vol(m,BLA,3); Q=p.cur(P); p.put(p.line([tuple(a) for a in Q[::12]]),BLA[3],m); [p.put(p.line([tuple(Q[i]),(Q[i][0]-6,Q[i][1]+9)]),BLA[2],m) for i in range(12,len(Q)-6,12)]
def ropera(p,L=1.,pal=GO):
    q=p.taper([(138,124),(138,100)],(5,5)); p.vol(q,BR,1); q=p.disc(138,127,4.6); p.vol(q,pal,1); m=p.taper([(138,100),(138,30),(138,-44*L)],(6.4,5,1)); p.vol(m,AG,1); p.put(p.line([(139,96),(139,-30*L)]),'#ffffff',m)
    q=p.taper([(122,102),(138,98),(154,102)],(3.4,5,3.4)); p.vol(q,pal,1); m=p.poly([(126,100,c),(150,100,c),(148,90),(138,86,c),(128,90)]); p.vol(m,pal,2); q=p.taper([(146,100),(152,112),(141,124)],(3.4,3.4,3.4)); p.vol(q,pal,1); q=p.disc(138,92,2.8); p.vol(q,AM,1)
@pieza('aramis','arma')
def _(p,w,g): ropera(p,1.3)
@pieza('aramis','emblema')
def _(p,w,g):   # cruz flordelisada con cuatro espadas
    cx,cy=80,38
    for a in(45,135,225,315):
        with p.tf((cx,cy),a): m=p.taper([(cx,cy-30),(cx,cy-126)],(8,1)); p.vol(m,AG,2); q=p.taper([(cx-14,cy-44),(cx+14,cy-44)],(6,6)); p.vol(q,GO,1)
    m=p.disc(cx,cy,72); p.vol(m,AM,4); a=m&~p.disc(cx,cy,64); p.put(a,GO[1]); p.put(a&~sh(a,2,2),GO[0]); p.put(a&~sh(a,-2,-2),GO[2])
    for a in range(0,360,90):
        with p.tf((cx,cy),a): m=p.poly([(cx-5,cy,c),(cx+5,cy,c),(cx+7,cy-26),(cx+20,cy-40),(cx+12,cy-44),(cx,cy-60,c),(cx-12,cy-44),(cx-20,cy-40),(cx-7,cy-26)]); p.vol(m,GO,2)
    q=p.disc(cx,cy,9); p.vol(q,GO,2)
# ================= SAKURA, kimono y sombrilla
PN=('#5a586e','#2a2836','#181622','#08070e'); RS=('#ffd8e6','#ff9ab8','#dc5e88','#7e2448')
ficha('sakura',pelo=PN,ojos=OJ('#ff5a9a','#ffd8ec','#7a1444'),fleco='recto',lados='lisos',L=86,manga=('ancha',RS,RJ),brazo='pecho',brazo_z='frente',boca='seria',ang=2.)
@pieza('sakura','piernas')
def _(p,w,g): piernas(p,'medias',BLA,'sandalia',RJ)
def florecitas(p,m,L,r=3.4,pal=BLA):
    for x,y in L:
        for i in range(5): a=math.radians(i*72-90); p.put(p.disc(x+math.cos(a)*r*.6,y+math.sin(a)*r*.6,r*.46),pal[1],m)
        p.put(p.disc(x,y,r*.3),'#f2bd45',m)
@pieza('sakura','falda')
def _(p,w,g): m=falda(p,'recta',RS,w,RJ); florecitas(p,m,((66,120),(82,126),(97,118),(70,134),(94,134)),4.4)
@pieza('sakura','torso')
def _(p,w,g): m=torso(p,RS); florecitas(p,m,((66,99),(94,101)),3.4); cuello(p,'kimono',BLA); m=p.poly([(58,103,c),(102,103,c),(103,116,c),(57,116,c)]); p.vol(m,RJ,2); q=p.poly([(57,107.6,c),(103,107.6,c),(103,111,c),(57,111,c)]); p.vol(q,GO,1)
@pieza('sakura','tocado')
def _(p,w,g):
    chongo(p,PN,72,10,15); chongo(p,PN,60,20,9)
    for P in([(70,16),(98,-4),(112,-14)],[(72,20),(102,6),(118,0)]): q=p.taper(P,(3,3,2)); p.vol(q,GO,1)
    for x,y in((112,-14),(118,0)): q=p.disc(x,y,3.4); p.vol(q,RJ,1)
    flor(p,84,18,10,RS); flor(p,97,25,6,('#ffffff','#ffe4ee','#f0a8c4','#8a4060')); s=math.sin(w*2)*1.4
    for k in range(3): q=p.taper([(92+k*3,28),(93+k*3+s,38+k*2)],(1.6,1.6)); p.part(q,RS[1]); p.vol(p.disc(93+k*3+s,40+k*2,2),RS,1)
@pieza('sakura','arma')
def _(p,w,g):   # sombrilla de papel abierta al hombro
    with p.tf((138,111),16):
        m=p.taper([(138,140),(138,20)],(5,5)); p.vol(m,WD,1); sombrilla(p,138,22,54,('#ffb4c4','#f0607e','#b83458','#5e1230'),'#ffe4ec',9,.56)
        for i in range(8): x=138-54+108*(i+.5)/8; p.put(p.disc(x,14,1.4),'#ffffff')
@pieza('sakura','emblema')
def _(p,w,g):   # cerezo en flor con luna
    m=p.disc(80,36,76); p.vol(m,('#fffaf0','#fff0e0','#f0d4d0','#b08a98'),4); [p.put(p.disc(x,y,r),'#f4dcd8',m) for x,y,r in((50,10,10),(110,30,14),(70,70,9),(96,-10,7))]
    TR=('#8a5e50','#5a3830','#3a221e','#1e100e')
    for f in(-1,1):
        G=g2(f); q=p.taper(G([(70,130),(34,90),(4,50),(-14,4),(8,-40)]),(16,16,13,9,3)); p.vol(q,TR,2); q=p.taper(G([(0,44),(-26,30),(-38,6)]),(9,7,2)); p.vol(q,TR,1)
        for i,(x,y,r) in enumerate(((10,-44,24),(-18,-8,24),(-38,10,20),(-24,46,22),(40,-58,20),(12,92,16))):
            x,y=G([(x,y)])[0]; al=p.disc(x,y,r*.7)
            for k in range(8): t=k*TAU/8+i; al|=p.disc(x+math.cos(t)*r*.62,y+math.sin(t)*r*.52,r*.44)
            p.vol(al,RS if i%2 else ('#ffe8f0','#ffb8d0','#e888ac','#8a3a5e'),3); flor(p,x-3,y-2,6.4,BLA); flor(p,x+r*.4,y+r*.3,4.6,('#ffffff','#ffd0e0','#e890b0','#8a3a5e'))
# ================= PIXIE, hada
VM=('#d4fce0','#86e6b0','#4ab888','#1f6a54'); VH=('#dcf8a0','#a0d85a','#68a43a','#34601e')
ficha('pixie',pelo=VM,ojos=OJ('#3af0a0','#e0fff0','#0e6a4a'),fleco='lado',atras='rizos',manga=('globo',VH,None),brazo='lado',boca='sonrisa',flota=10)
@pieza('pixie','piernas')
def _(p,w,g):
    for x,a in((68,8),(92,-10)):
        with p.tf((x,116),a+math.sin(w)*3): m=p.poly([(x-7,114,c),(x+7,114,c),(x+5,134,c),(x-5,134,c)]); p.vol(m,SK1,2); m=p.poly([(x-7,132,c),(x+7,132,c),(x+8,142),(x+2,152,c),(x-6,144)]); p.vol(m,VO,2); q=p.poly([(x-9,132,c),(x-3,128,c),(x,133,c),(x+4,128,c),(x+9,132,c),(x+6,137),(x-6,137)]); p.vol(q,VH,1)
@pieza('pixie','falda')
def _(p,w,g):
    for i,(x,a) in enumerate(((52,122),(108,58),(62,108),(98,72),(80,90))): hoja(p,80+(x-80)*.7,106,30,a+math.sin(w+i)*3,VH,.5)
@pieza('pixie','torso')
def _(p,w,g): m=torso(p,VH); [p.put(p.line(P),VH[3],m) for P in([(80,96),(80,111)],[(80,102),(70,97)],[(80,102),(90,97)])]; cuello(p,'tubo',VH); cinto(p,VM,111,GO,2.4)
@pieza('pixie','tocado')
def _(p,w,g):   # corona de flores
    for x,y in((58,34),(66,28),(75,24.6),(85,24),(95,26.6),(104,33)): hoja(p,x,y,9,-120+(x-58)*1.4); hoja(p,x,y,8,-30+(x-58)*.8)
    for x,y,r,P in((62,29,8,BLA),(75,23,6,RS),(86,21.6,7,('#fff2b4','#ffd23a','#d89a1a','#7a500a')),(97,25.6,6,BLA),(105,33,5,RS)): flor(p,x,y,r,P)
@pieza('pixie','arma')
def _(p,w,g):   # varita con estrella gigante
    m=p.taper([(138,140),(138,40)],(6,5)); p.vol(m,WD,2); [p.put(p.line([(136,y),(141,y-6)]),WD[0],m) for y in(130,90,64)]; q=p.taper([(138,60),(130,48),(134,38)],(3,3,1.4)); p.vol(q,VO,1); hoja(p,132,46,12,-150)
    estrella(p,138,10,31,('#fff8c0','#ffd23a','#e09a1a','#7a500a'),.5); p.put(p.disc(131,2,5,4),'#ffffff')
    for x,y,k in((166,-24,4),(112,-22,3),(172,20,3),(106,26,2)): brillo(p,x,y+math.sin(w+x)*2,k,'#fff6b0')
@pieza('pixie','emblema')
def _(p,w,g):   # alas de hada gigantes
    AL=('#ffffff','#c4f4ec','#8ad8e0','#3a8aa0')
    for f in(-1,1):
        G=g2(f)
        for P,cc in(([(74,60,c),(40,10),(10,-54),(-34,-74),(-52,-34),(-30,24),(20,64)],AL),([(74,66,c),(28,70),(-14,92),(-18,122),(18,132),(56,104)],('#ffffff','#d8f8d0','#a0dca8','#4a9a74'))):
            m=p.poly(G(P)); p.vol(m,cc,4); q=ero(m,6); p.put(q&~ero(q,1),cc[0]); cx,cy=P[0][:2]
            for x,y in cen(P)[2:-1]: p.put(p.line(G([(cx,cy),lerp((cx,cy),(x,y),.5),lerp((cx,cy),(x,y),.86)])),cc[2],m)
            for x,y in cen(P)[2:5]: X=lerp((cx,cy),(x,y),.74); X=G([X])[0]; p.put(p.disc(X[0],X[1],7),cc[0]); p.put(p.disc(X[0],X[1],4),'#ffe27a')
# ================= NIEVES, bailarina de hielo
PG=('#ffffff','#dcdcec','#a8a8c4','#5e5e86'); HI=('#ffffff','#bfe4ff','#7ab6ec','#2f6ab0')
ficha('patina',pelo=PG,ojos=OJ('#5ac8ff','#eafaff','#1a5a9a'),fleco='picos',atras='coletasr',lados='cortos',manga=('globo',HI,None,None),brazo='lado',boca='seria')
@pieza('patina','piernas')
def _(p,w,g):
    piernas(p,'medias',BLA,'patin',BLA,suela=HI)
    for x in(66,94): q=p.poly([(x-14,143.6,c),(x+15,143.6,c),(x+18,141),(x+16,146.6,c),(x-14,146.6,c)]); p.vol(q,AG,1); [p.put(p.caja(x+e,140,x+e+2,144),AG[2]) for e in(-6,6)]
@pieza('patina','falda')
def _(p,w,g): falda(p,'tutu',('#ffffff','#e4f2ff','#a8ccf0','#4a7ab8'),w)
@pieza('patina','torso')
def _(p,w,g): m=torso(p,HI); cuello(p,'escote',BLA); [p.ln([(74,103+k*3),(86,104+k*3)],BLA[0]) for k in(0,1)]; estrella(p,80,101,5,HI,.3,6)
@pieza('patina','detras2')
def _(p,w,g): pass
@pieza('patina','tocado')
def _(p,w,g):
    for f in(-1,1): X=50 if f<0 else 113; moño(p,X,38,1.15,HI)
    for a in(-34,-17,0,17,34):   # tiara de hielo
        with p.tf((82,60),a): q=p.poly([(79,24,c),(85,24,c),(84,16),(82,8 if a==0 else 13,c),(80,16)]); p.vol(q,HI,1)
def copo(p,x,y,r,pal,ol=OL,gr=1.,rot=0):
    al=np.zeros_like(p.a)
    for i in range(6):
        with p.tf((x,y),rot+i*60):
            al|=p.taper([(x,y),(x,y-r)],(r*.13*gr,r*.1*gr))
            for u,L in((.42,.24),(.7,.2)):
                for f in(-1,1): al|=p.taper([(x,y-r*u),(x+f*r*L,y-r*(u+L*.8))],(r*.1*gr,r*.08*gr))
    al|=p.disc(x,y,r*.16); p.vol(al,pal,max(1,int(r/30)),ol); return al
@pieza('patina','arma')
def _(p,w,g):   # cetro de hielo con copo
    m=p.taper([(138,146),(138,40)],(5,5)); p.vol(m,HI,2); 
    for k,(y,f) in enumerate(((120,1),(92,-1),(66,1))): q=p.poly([(138,y,c),(138+f*9,y-9,c),(138,y-7,c)]); p.vol(q,HI,1)
    copo(p,138,8,36,HI,gr=1.3); q=p.disc(138,8,6); p.vol(q,('#ffffff','#5ac8ff','#2a8ae0','#123e8a'),1)
@pieza('patina','emblema')
def _(p,w,g): copo(p,80,40,124,HI,gr=1.15,rot=0); copo(p,80,40,70,('#ffffff','#e8f6ff','#a8d4f8','#3f7cc0'),gr=1.2,rot=30)
# ================= VICTORIA, detective
GB=('#f4e2bc','#d2b27e','#a08250','#5c4826'); GS=('#8a8a90','#56565e','#383840','#1a1a20')
ficha('lupa',pelo=PN,ojos=OJ('#ffcf3a','#fff6c8','#7a5a0a'),fleco='ladod',nuca='bob',manga=('larga',GB,GB),brazo='cadera',boca='seria',pest=0,ang=2.2)
@pieza('lupa','piernas')
def _(p,w,g): piernas(p,'pantalon',NE,'zapato',NE)
@pieza('lupa','falda')
def _(p,w,g): saco(p,GB,w,30)
@pieza('lupa','torso')
def _(p,w,g):
    m=torso(p,GB); p.put(p.poly([(72,91,c),(88,91,c),(80,107,c)]),BLA[1]); q=p.poly([(77.4,94,c),(82.6,94,c),(83,102),(80,108,c),(77,102)]); p.vol(q,RJ,1)
    for f in(-1,1): G=g2(f); q=p.poly(G([(70,89,c),(60,93),(63,101,c),(70,99,c),(79,109,c)])); p.vol(q,GB,1)
    cinto(p,BR,111,AG,3.2); [p.vol(p.disc(x,105,1.6),BR,1) for x in(67,93)]
@pieza('lupa','tocado')
def _(p,w,g):   # sombrero gris de detective
    m=p.poly([(38,37,c),(50,27),(82,27),(112,26),(126,34,c),(112,39),(82,42),(54,41)]); p.vol(m,GS,3); m=p.poly([(56,31,c),(58,8),(66,-2),(78,3),(84,4),(98,-3),(106,8),(108,30,c),(82,34)]); p.vol(m,GS,4); q=p.taper([(56,26),(82,30.4),(108,25)],(6.4,7,6.4)); p.vol(q,NE,1); p.put(p.poly([(64,4),(70,0),(76,6),(70,14)]),GS[0],m)
@pieza('lupa','arma')
def _(p,w,g):   # lupa gigante
    m=p.taper([(138,152),(138,70)],(9,9)); p.vol(m,NE,2); [p.vol(p.taper([(133,y),(143,y)],(5,5)),GO,1) for y in(148,72)]
    a=p.disc(138,30,40); p.vol(a,NE,3); q=p.disc(138,30,32); p.part(q,'#8ad4f8',NE[3]); p.put(q&~p.disc(144,36,30),'#c8f0ff'); p.put(p.taper([(120,38),(124,18),(140,8)],(6,7,4)),'#ffffff',q); p.put(p.taper([(144,52),(156,40)],(4,4)),'#e0f8ff',q); b=p.disc(138,30,37)&~p.disc(138,30,34.6); p.put(b,GO[1])
    e=p.poly([(118,30),(138,18),(158,30),(138,42)]); p.put(e&~ero(e,2),'#2a6a9a'); p.put(p.disc(138,30,7),'#ffcf3a'); p.put(p.disc(138,30,3.4),'#17121a')
@pieza('lupa','emblema')
def _(p,w,g):   # tablero de pistas con hilo rojo
    with p.tf((80,40),-3):
        m=p.caja(-28,-58,188,96); p.vol(m,BR,4); q=p.caja(-20,-50,180,88); p.part(q,'#c89a68',BR[3]); rr=np.random.RandomState(4)
        for _ in range(130): x,y=rr.randint(-18,178),rr.randint(-48,86); p.dot(x,y,'#a87a4a')
        N=[(8,-26),(60,-34),(118,-28),(156,6),(20,30),(92,4),(142,58),(6,70),(66,66)]
        for i,(x,y) in enumerate(N):
            with p.tf((x,y),(-7,5,-4,6,4,-5,3,-3,6)[i]):
                if i%3==2: q=p.caja(x-14,y-10,x+14,y+12); p.vol(q,('#fff6b0','#ffe36a','#d8b03a','#8a6a14'),1); [p.put(p.line([(x-9,y-4+k*5),(x+8-k*4,y-4+k*5)]),'#8a6a14') for k in range(3)]
                else: q=p.caja(x-15,y-15,x+15,y+17); p.vol(q,BLA,1); q=p.caja(x-11,y-11,x+11,y+7); p.put(q,('#5a6a8a','#8a5a6a','#5a8a6a')[i%3]); p.put(p.disc(x,y-1,5)&q,'#2a2a38'); p.put(p.disc(x,y+8,8,7)&q,'#2a2a38')
        for a,b in((0,5),(5,2),(5,4),(1,5),(5,3),(3,6),(6,8),(4,7),(8,5)): p.put(p.taper([N[a],N[b]],(2,2)),'#e02a3a')
        for x,y in N: q=p.disc(x,y-12,3.4); p.vol(q,RJ,1)
# ================= HELENA, espartana
CO=('#ffd898','#d8943e','#9a6022','#54300e'); CAP=('#e8505a','#b01e30','#761020','#3c0610')
ficha('hoplita',pelo=PN,ojos=OJ('#ff7a2a','#ffe0a0','#7a2408'),fleco='ladod',atras='cola',manga=('nada',None,None,None),brazo='lado',boca='dientes',pest=0,ang=2.4)
@pieza('hoplita','piernas')
def _(p,w,g): piernas(p,'piel',None,'sandalia',BR); [p.vol(p.poly([(x-7,126,c),(x+7,126,c),(x+6.4,139,c),(x-6.4,139,c)]),CO,1) for x in(66,94)]
@pieza('hoplita','detras')
def _(p,w,g): capa(p,CAP,w,1.1,138)
@pieza('hoplita','falda')
def _(p,w,g):
    for x in(57,66,75,85,94,103): m=p.poly([(x-5,106,c),(x+5,106,c),(x+5.4+(x-80)*.05,124,c),(x-5.4+(x-80)*.05,124,c)]); p.vol(m,BR,2); q=p.disc(x+(x-80)*.04,119,2); p.vol(q,GO,1)
@pieza('hoplita','torso')
def _(p,w,g): m=torso(p,CO); [p.put(p.line(P),CO[3],m) for P in([(80,96),(80,109)],[(66,99),(73,103),(80,100)],[(94,99),(87,103),(80,100)],[(72,108),(80,106),(88,108)])]; cinto(p,BR,111,GO,2.8); q=p.taper([(62,92),(80,96),(98,92)],(6,6,6)); p.vol(q,CAP,1)
@pieza('hoplita','mano2')
def _(p,w,g):   # escudo con lambda
    x,y=16,108; m=p.disc(x,y,31,32); p.vol(m,CO,3); q=p.disc(x,y,24,25); p.vol(q,('#ffe2a8','#e0a04a','#a86c28','#54300e'),2); q=p.poly([(x-3,y-17,c),(x+3,y-17,c),(x+15,y+15,c),(x+8,y+15,c),(x,y-5,c),(x-8,y+15,c),(x-15,y+15,c)]); p.vol(q,CAP,1)
@pieza('hoplita','cab_atras')
def _(p,w,g): pass
@pieza('hoplita','tocado')
def _(p,w,g):   # casco con cresta roja
    s=math.sin(w)*1.5; P=[(104,20),(100,-8),(80,-22),(58,-12),(46,10),(40,32+s)]; m=p.taper(P,(10,19,22,21,17,6)); p.vol(m,CAP,3); Q=p.cur(P); [p.put(p.line([tuple(lerp((82,30),Q[i],.72)),tuple(lerp((82,30),Q[i],1.2))]),CAP[3],m) for i in range(8,len(Q)-4,7)]
    m=p.poly([(53,46,c),(50,30),(58,13),(78,5),(98,10),(110,24),(113,46,c),(108,62,c),(102,58),(101,42),(92,36),(82,40,c),(72,36),(62,43)]); p.vol(m,CO,4); p.put(p.poly([(62,17),(76,9),(92,11),(78,14),(66,22)]),CO[0],m); q=p.taper([(60,38),(72,32),(82,36),(92,32),(103,38)],(3,3,3.6,3,3)); p.vol(q,GO,1)
@pieza('hoplita','arma')
def _(p,w,g):
    m=p.taper([(138,164),(138,-20)],(7,7)); p.vol(m,WD,2); [p.vol(p.taper([(133,y),(143,y)],(6,6)),BR,1) for y in(132,86,60,20)]; m=p.poly([(133,-20,c),(143,-20,c),(152,-36),(144,-46),(138,-84,c),(132,-46),(124,-36)]); p.vol(m,AG,3); p.put(p.line([(138,-76),(138,-24)]),AG[3],m)
    s=math.sin(w)*3
    for k in(0,1): q=p.taper([(138,-14),(146+k*4,0),(143+k*6+s,18-k*6)],(5,6,1)); p.vol(q,CAP,1)
@pieza('hoplita','emblema')
def _(p,w,g):   # falange: seis lanzas y escudos detras
    for a in(-60,-38,-14,14,38,60):
        with p.tf((80,110),a): m=p.taper([(80,110),(80,-70)],(6,6)); p.vol(m,WD,2); m=p.poly([(75,-70,c),(85,-70,c),(91,-82),(80,-112,c),(69,-82)]); p.vol(m,AG,2)
    for x,y,r in((0,44,36),(160,44,36),(38,16,34),(122,16,34),(80,2,36)): m=p.disc(x,y,r); p.vol(m,CO,4); q=p.disc(x,y,r-8); p.vol(q,CAP,3); q=p.poly([(x-3,y-15,c),(x+3,y-15,c),(x+14,y+13,c),(x+7,y+13,c),(x,y-4,c),(x-7,y+13,c),(x-14,y+13,c)]); p.vol(q,GO,1)
if __name__=='__main__':
    hoja_fotos(sys.argv[1].split(',') if len(sys.argv)>1 else list(H),'/tmp/v/g.png',int(sys.argv[2]) if len(sys.argv)>2 else 4,int(sys.argv[3]) if len(sys.argv)>3 else 1,w=.6)
