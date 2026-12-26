# Las SSR
from g_ur import *
SSR0=len(H)
# ================= SORA, cristales y agujero negro
AZS=('#a8e0ff','#4a9ae8','#2a68b4','#10346a'); HOO=('#6a78b0','#343e70','#20284e','#0e1228'); CRI=('#f4ffff','#8ae8ff','#3aa8e8','#12507e')
ficha('sora',pelo=AZS,ojos=OJ('#4ad0ff','#e8fbff','#0e4a8a'),fleco='lado',atras='cola',manga=('larga',HOO,YE),brazo='pecho',brazo_z='frente',boca='seria')
def cristal(p,x,y,L,a,pal=CRI,an=.3):
    with p.tf((x,y),a): m=p.poly([(x-L*an*.6,y,c),(x-L*an,y-L*.6,c),(x-L*.04,y-L,c),(x+L*an,y-L*.56,c),(x+L*an*.6,y,c)],.2); p.vol(m,pal,max(1,round(L/16))); p.put(p.poly([(x-L*an*.6,y,c),(x-L*an,y-L*.6,c),(x-L*.04,y-L,c),(x-L*.1,y-L*.5,c),(x-L*.06,y,c)],.2)&ero(m,1),pal[0]); p.put(p.line([(x-L*.05,y-L*.9),(x-L*.1,y-L*.5),(x,y)]),pal[2],m)
pzs('sora',piernas=lambda p,w,g:piernas(p,'mallas',NE,'tenis',BLA,suela=AZS),falda=lambda p,w,g:falda(p,'tubo',HOO,w,YE))
@pieza('sora','torso')
def _(p,w,g): torso(p,HOO); p.ln([(80,94),(80,111)],HOO[3]); [p.vol(p.taper([(X,93),(X-1,104)],(2,2)),YE,1) for X in(74,87)]; m=p.taper([(62,92),(70,96),(80,98),(90,96),(98,92)],(6,8,8,8,6)); p.vol(m,HOO,2); cristal(p,80,111,9,0)
@pieza('sora','mano2')
def _(p,w,g): m=p.poly([(56,98,c),(74,100,c),(72,124,c),(54,122,c)]); p.vol(m,NE,1); q=p.poly([(58,101,c),(72,103,c),(70,119,c),(56,118,c)]); p.part(q,'#4ad0ff','#12507e'); p.put(p.line([(60,106),(68,107)]),'#ffffff'); mano(p,64,121,SK1,6)
@pieza('sora','tocado')
def _(p,w,g): q=p.taper([(56,14),(66,22)],(9,9)); p.vol(q,YE,1); [cristal(p,x,y,L,a) for x,y,L,a in((72,28,14,-24),(82,26,20,0),(93,28,14,24))]
@pieza('sora','arma')
def _(p,w,g):   # lanza de cristal con orbe oscuro
    m=p.taper([(138,152),(138,40)],(6,6)); p.vol(m,HOO,2); [cristal(p,138,40,L,a) for L,a in((44,-38),(44,38),(30,-76),(30,76))]; cristal(p,138,40,70,0); q=p.disc(138,36,10); p.vol(q,('#8a5ad8','#2a1050','#160830','#ffffff'),2); p.put(p.disc(138,36,4),'#000000')
@pieza('sora','emblema')
def _(p,w,g):   # agujero negro con disco y cristales flotando
    with p.tf((80,26),-14):
        for rx,ry,cc in((138,44,('#8a4ae0','#4a1e98')),(120,36,('#d86aff','#8a2ad0')),(100,28,('#ffc8ff','#e07aff'))): a=p.disc(80,26,rx,ry); p.part(a,cc[0],cc[1])
    m=p.disc(80,26,62); p.part(m,'#ffd8ff','#8a2ad0'); m=p.disc(80,26,57); p.put(m,'#e07aff'); m=p.disc(80,26,53); p.put(m,'#0a0416'); p.put(p.disc(80,26,53)&~p.disc(83,29,51),'#3a1470')
    with p.tf((80,26),-14): b=p.poly([(-90,28,c),(250,28,c),(250,80,c),(-90,80,c)]); [p.put(p.disc(80,26,rx,ry)&b,cc) for rx,ry,cc in((138,44,'#8a4ae0'),(120,36,'#d86aff'),(100,28,'#ffc8ff'))]; a=p.disc(80,26,138,44)&b; p.put(a&~ero(a,1),'#4a1e98')
    for x,y,L,a in((-44,-30,34,-20),(-20,-72,44,-8),(30,-92,30,6),(130,-92,34,10),(182,-66,46,16),(206,-20,30,30),(-30,112,28,-30),(196,110,28,24)): cristal(p,x,y+math.sin(w+x)*3,L,a)
# ================= RIN, guitarra
RIH=('#ff9a7a','#e03a34','#a01c28','#540a16'); CHN=('#6a6a78','#343440','#1e1e28','#0a0a10')
ficha('rin',pelo=RIH,ojos=OJ('#ff2a3a','#ffd4c4','#6a0614'),fleco='picos',atras='cola',manga=('larga',CHN,RJ),brazo='cadera',boca='dientes',ang=2.4)
pzs('rin',piernas=lambda p,w,g:piernas(p,'piel',None,'tenis',RJ,suela=BLA),falda=lambda p,w,g:falda(p,'short',NE,w,y=108))
@pieza('rin','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.poly(g2(f)([(74,91,c),(60,91,c),(58,112,c),(70,112,c),(72,102)])),CHN,2) for f in(-1,1)]; [p.vol(p.taper(g2(f)([(72,92),(68,111)]),(2.6,2.6)),RJ,1) for f in(-1,1)]; rayo(p,[(82,95),(77,101),(82,102),(78,109)],3); cinto(p,NE,112,GO,3)
@pieza('rin','tocado')
def _(p,w,g):   # audifonos gigantes
    m=p.taper([(48,50),(50,24),(66,9),(82,5),(98,9),(113,24),(115,50)],(7,8,8,8,8,8,7)); p.vol(m,CHN,2); p.ln([(52,28),(66,12),(82,8),(98,12),(111,28)],RJ[1],None,(2,2,2,2,2))
    for X in(49,114): q=p.disc(X,54,11,15); p.vol(q,CHN,3); q=p.disc(X,54,6.4,9); p.vol(q,RJ,2); rayo(p,[(X+2,48),(X-3,54),(X+2,55),(X-1,61)],2.4,RAY,None)
@pieza('rin','arma')
def _(p,w,g):   # guitarra electrica en rayo
    with p.tf((138,111),10):
        m=p.taper([(138,90),(138,-20)],(8,7)); p.vol(m,WD,2); [p.put(p.line([(134,y),(142,y)]),AG[1]) for y in range(-12,84,9)]; q=p.poly([(130,-20,c),(146,-20,c),(154,-46,c),(140,-38,c),(126,-50,c)]); p.vol(q,CHN,2); [p.vol(p.disc(x,y,2.4),GO,1) for x,y in((127,-32),(128,-42),(150,-30),(152,-40))]
        m=p.poly([(130,74,c),(108,92,c),(126,104,c),(106,132,c),(136,150,c),(146,140,c),(168,150,c),(160,118,c),(172,96,c),(148,96,c),(146,74,c)]); p.vol(m,RJ,4); q=p.poly([(132,84,c),(146,84,c),(150,128,c),(130,128,c)]); p.vol(q,BLA,1); [p.vol(p.poly([(131,y,c),(147,y,c),(147,y+5,c),(131,y+5,c)]),NE,1) for y in(94,108)]; q=p.taper([(131,122),(149,122)],(4,4)); p.vol(q,AG,1); [p.put(p.line([(135+e*2,-18),(135+e*2,121)]),'#ffffff') for e in range(4)]
@pieza('rin','emblema')
def _(p,w,g):   # torre de bocinas con rayos y luces
    s=abs(math.sin(w*2))*2
    for f in(-1,1):
        G=g2(f)
        for y0,y1 in((-84,16),(20,140)):
            m=p.poly(G([(-52,y0,c),(38,y0,c),(38,y1,c),(-52,y1,c)])); p.vol(m,CHN,4); cy=(y0+y1)/2
            for r,P2 in((36,AG),(31,NE),(20+s,RJ),(8,NE)): q=p.disc(*G([(-7,cy+6)])[0],r); p.vol(q,P2,2)
            q=p.disc(*G([(-7,y0+10)])[0],7); p.vol(q,NE,1); q=p.disc(*G([(24,y0+10)])[0],4); p.part(q,'#ff3a4a','#54101a')
    for P in([(80,-110),(60,-70),(86,-64),(58,-20)],[(100,-100),(118,-66),(94,-56),(112,-14)]): rayo(p,P,7)
# ================= AURELIA, paladina
PLA=('#ffffff','#d4dcec','#94a2c4','#3e4870')
ficha('aurelia',pelo=CAS,ojos=OJ('#3a90ff','#dceeff','#0e2e7a'),fleco='partido',atras='ondas',manga=('metal',PLA,GO),brazo='lado',boca='seria')
pzs('aurelia',piernas=lambda p,w,g:piernas(p,'pantalon',NE,'metal',PLA),detras=lambda p,w,g:capa(p,AZA,w,1.1,138,GO),frente=lambda p,w,g:[hombrera(p,PLA,f,'placa',51,95,1.2) for f in(-1,1)])
@pieza('aurelia','falda')
def _(p,w,g):
    for f in(-1,1): m=p.poly(g2(f)([(68,105,c),(54,108),(46,126,c),(60,132,c),(70,120)])); p.vol(m,PLA,2)
    m=p.poly([(70,106,c),(90,106,c),(91,134,c),(80,140,c),(69,134,c)]); p.vol(m,AZA,2); q=p.poly([(77,112,c),(83,112,c),(83,118,c),(88,118,c),(88,123,c),(83,123,c),(83,132,c),(77,132,c),(77,123,c),(72,123,c),(72,118,c),(77,118,c)]); p.vol(q,GO,1)
@pieza('aurelia','torso')
def _(p,w,g): m=torso(p,PLA); [p.put(p.line(P),PLA[3],m) for P in([(80,94),(80,110)],[(64,98),(72,104),(80,101)],[(96,98),(88,104),(80,101)])]; cuello(p,'alto',PLA); cinto(p,BR,111,GO,3.6); q=p.disc(80,98,4); p.vol(q,AZA,1)
@pieza('aurelia','mano2')
def _(p,w,g):   # escudo azul con cruz
    x,y=16,106; m=p.poly([(x-27,y-28,c),(x,y-34),(x+27,y-28,c),(x+26,y+6),(x,y+38,c),(x-26,y+6)]); p.vol(m,GO,3); q=ero(m,5); p.vol(q,AZA,3); r=p.poly([(x-4,y-26,c),(x+4,y-26,c),(x+4,y-10,c),(x+18,y-10,c),(x+18,y-2,c),(x+4,y-2,c),(x+4,y+24,c),(x-4,y+24,c),(x-4,y-2,c),(x-18,y-2,c),(x-18,y-10,c),(x-4,y-10,c)]); p.vol(r&dil(q,0),BLA,1)
@pieza('aurelia','tocado')
def _(p,w,g):   # tiara alada
    m=p.taper([(54,40),(68,31),(82,28.6),(96,31),(110,40)],(5,6,7,6,5)); p.vol(m,PLA,1); q=p.poly([(76,30,c),(82,12,c),(88,30,c),(82,36,c)]); p.vol(q,GO,1); p.put(p.disc(82,26,2.6),AZA[1])
    for f in(-1,1):
        for k in range(3): q=p.taper(gc(f)([(55,40-k*4),(44-k*2,28-k*6),(42+k*4,10-k*6)]),(7,7,1)); p.vol(q,PLA,1)
@pieza('aurelia','arma')
def _(p,w,g):   # espada sagrada
    m=p.poly([(129,94,c),(147,94,c),(146,-24),(138,-54,c),(130,-24)]); p.vol(m,PLA,3); q=p.poly([(135,92,c),(141,92,c),(140,-20),(138,-34,c),(136,-20)]); p.vol(q,GO,1)
    for f in(-1,1): q=p.taper([(138,97),(138+f*14,94),(138+f*24,84)],(8,8,2)); p.vol(q,GO,2)
    q=p.disc(138,97,6); p.vol(q,AZA,1); q=p.taper([(138,104),(138,126)],(6,6)); p.vol(q,AZA,1); q=p.disc(138,130,5.4); p.vol(q,GO,1)
@pieza('aurelia','emblema')
def _(p,w,g):   # espada gigante clavada con estandartes y alas
    for f in(-1,1):
        G=g2(f)
        for i in range(6): q=p.taper(G([(66,20+i*13),(18-i*3,-40+i*22),(-46+i*6,-92+i*36)]),(20,22,3)); p.vol(q,BLA if i%2==0 else PLA,3)
    m=p.poly([(64,-30,c),(96,-30,c),(96,140,c),(64,140,c)]); p.vol(m,PLA,5); q=p.poly([(75,-28,c),(85,-28,c),(85,140,c),(75,140,c)]); p.vol(q,GO,2)
    q=p.taper([(18,-26),(40,-36),(80,-38),(120,-36),(142,-26)],(10,14,18,14,10)); p.vol(q,GO,3); q=p.taper([(80,-46),(80,-92)],(12,12)); p.vol(q,AZA,2); q=p.disc(80,-100,13); p.vol(q,GO,3); q=p.disc(80,-38,10); p.vol(q,AZA,2)
# ================= ROXY, boxeadora
ficha('roxy',pelo=PN,ojos=OJ('#ff5a2a','#ffe4b0','#7a1604'),fleco='picos',atras='colaluenga',manga=('nada',None,None),brazo='lado',boca='dientes',pest=0,ang=2.6)
pzs('roxy',piernas=lambda p,w,g:piernas(p,'piel',None,'botin',RJ,suela=BLA))
@pieza('roxy','falda')
def _(p,w,g): falda(p,'short',RJ,w,y=109); q=p.poly([(59,104,c),(101,104,c),(102,113,c),(58,113,c)]); p.vol(q,GO,2); q=p.disc(80,108.6,7,5.6); p.vol(q,GO,2); estrella(p,80,108.6,4,RJ)
@pieza('roxy','torso')
def _(p,w,g): m=torso(p,SK1); q=p.poly([(64,91,c),(96,91,c),(98,101),(80,103.6),(62,101)]); p.vol(q,BLA,2); [p.vol(p.taper([(X,90),(X,95)],(4,4)),BLA,1) for X in(68,92)]
pzs('roxy',tocado=lambda p,w,g:(p.vol(p.taper([(58,12),(68,20)],(8,8)),RJ,1),p.vol(p.taper([(54,40),(66,32),(82,29),(98,32),(111,40)],(6,6,6,6,6)),RJ,1)))
def guantebox(p,x,y,k,pal=RJ,f=1):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),0,(0,0),(f,1)):
        q=p.poly([(-10,8,c),(11,8,c),(10,22,c),(-9,22,c)]); p.vol(q,BLA,2); p.put(p.caja(-9,12,10,15),pal[1]); m=p.poly([(-15,-4),(-10,-17),(5,-19),(16,-10),(17,4),(10,12),(-10,12),(-16,6)]); p.vol(m,pal,4); q=p.poly([(-15,-4),(-20,0),(-17,8),(-6,8),(-4,0),(-9,-5)]); p.vol(q,pal,2); p.put(p.taper([(2,-14),(10,-9)],(3,2)),'#ffffff',m)
pzs('roxy',arma2=lambda p,w,g:guantebox(p,144,104,1.7),mano2=lambda p,w,g:guantebox(p,14,104,1.5,RJ,-1))
@pieza('roxy','emblema')
def _(p,w,g):   # ring: postes, cuerdas y campana
    for f in(-1,1):
        X=80+f*128; m=p.poly([(X-9,-50,c),(X+9,-50,c),(X+9,146,c),(X-9,146,c)]); p.vol(m,(RJ if f<0 else AZA),3); q=p.disc(X,-54,12,8); p.vol(q,GO,2)
    for y,P2 in((-26,RJ),(18,BLA),(62,AZA),(106,RJ)): q=p.taper([(-44,y),(80,y+9),(204,y)],(7,7,7)); p.vol(q,P2,1); [p.vol(p.poly([(80+f*118,y-9,c),(80+f*106,y-7,c),(80+f*106,y+9,c),(80+f*118,y+9,c)]),NE,1) for f in(-1,1)]
    m=p.poly([(44,-46,c),(116,-46,c),(120,-60),(80,-104),(40,-60)]); p.vol(m,GO,5); q=p.disc(80,-44,11,8); p.vol(q,GO,2); q=p.disc(80,-106,7); p.vol(q,GO,1); 
# ================= LUMINA, luz
LUZ=('#fffff0','#ffe88a','#f0b83a','#8a5a10')
ficha('lumina',pelo=ORO,ojos=OJ('#ffd83a','#fffff0','#8a5a04'),fleco='recto',atras='liso',lados='lisos',L=90,manga=('metal',BLA,GO),brazo='lado',boca='seria')
pzs('lumina',piernas=lambda p,w,g:piernas(p,'medias',BLA,'metal',BLA),falda=lambda p,w,g:(falda(p,'corta',BLA,w,GO),[p.vol(p.poly(g2(f)([(66,106,c),(54,108),(47,124,c),(58,129,c),(68,120)])),GO,2) for f in(-1,1)]))
@pieza('lumina','torso')
def _(p,w,g): torso(p,BLA); m=p.poly([(62,92,c),(98,92,c),(92,104),(80,110,c),(68,104)]); p.vol(m,GO,2); solecito(p,80,100,5,8); cuello(p,'alto',BLA); cinto(p,GO,112,None,3)
pzs('lumina',frente=lambda p,w,g:[hombrera(p,GO,f,'placa',51,95,1.15) for f in(-1,1)])
@pieza('lumina','mano2')
def _(p,w,g):   # escudo radiante
    x,y=16,106
    for i in range(12):
        with p.tf((x,y),i*30): q=p.poly([(x-6,y-24,c),(x,y-40 if i%2==0 else y-33,c),(x+6,y-24,c)]); p.vol(q,LUZ,1)
    m=p.disc(x,y,27); p.vol(m,GO,3); q=p.disc(x,y,21); p.vol(q,BLA,2); solecito(p,x,y,11,8)
@pieza('lumina','tocado')
def _(p,w,g): m=p.taper([(54,40),(68,31),(82,28.6),(96,31),(110,40)],(5,6,7,6,5)); p.vol(m,GO,1); [p.vol(p.poly([(82+a*.62-4,33-abs(a)*-.1,c),(82+a,6+abs(a)*.5,c),(82+a*.62+4,33-abs(a)*-.1,c)]),LUZ,1) for a in(-36,-19,0,19,36)]; q=p.disc(82,29,4.6); p.vol(q,BLA,1)
@pieza('lumina','arma')
def _(p,w,g):   # maza del sol
    m=p.taper([(138,152),(138,40)],(7,7)); p.vol(m,BLA,2); [p.vol(p.taper([(133,y),(143,y)],(5,5)),GO,1) for y in(146,120,92,60)]
    for i in range(10):
        with p.tf((138,14),i*36): q=p.poly([(132,-6,c),(138,-28,c),(144,-6,c)]); p.vol(q,GO,1)
    m=p.disc(138,14,24); p.vol(m,GO,4); q=p.disc(138,14,14); p.vol(q,LUZ,2); p.put(p.disc(133,9,4),'#ffffff')
@pieza('lumina','emblema')
def _(p,w,g):   # halo de vitral con rayos
    cx,cy=80,30
    for i in range(24):
        with p.tf((cx,cy),i*15): L=136 if i%2==0 else 116; q=p.poly([(cx-5,cy-84,c),(cx,cy-L,c),(cx+5,cy-84,c)]); p.vol(q,GO if i%2==0 else LUZ,1)
    m=p.disc(cx,cy,90); p.vol(m,GO,4); VC=('#ffd0e4','#c8e8ff','#fff0b0','#d8ffd0')
    for i in range(12):
        a=math.radians(i*30); b=math.radians(i*30+30); q=p.poly([(cx+math.cos(a+.03)*44,cy+math.sin(a+.03)*44,c),(cx+math.cos(a+.03)*80,cy+math.sin(a+.03)*80,c),(cx+math.cos((a+b)/2)*84,cy+math.sin((a+b)/2)*84),(cx+math.cos(b-.03)*80,cy+math.sin(b-.03)*80,c),(cx+math.cos(b-.03)*44,cy+math.sin(b-.03)*44,c)]); p.part(q,VC[i%4],GO[3]); p.put(q&~sh(q,2,2),'#ffffff')
    m=p.disc(cx,cy,40); p.vol(m,GO,3); q=p.disc(cx,cy,33); p.vol(q,LUZ,3)
# ================= CRONIA, tiempo
MOR=('#9a7ad8','#5a3e9c','#3a2670','#1a1038')
ficha('cronia',pelo=PB,ojos=OJ('#b07aff','#f4e8ff','#3a127a'),fleco='recto',atras='ondas',lados='ondas',L=88,manga=('ancha',MOR,GO),brazo='lado',boca='seria')
pzs('cronia',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',GO),falda=lambda p,w,g:(falda(p,'larga',MOR,w,GO),[engrane(p,x,y,r) for x,y,r in((58,130,8),(76,138,5),(100,128,9))]))
def engrane(p,x,y,r,pal=GO,n=8,rot=0,hue=.36,ol=OL):
    al=p.disc(x,y,r*.8)
    for i in range(n): 
        with p.tf((x,y),rot+i*360/n): al|=p.poly([(x-r*.2,y-r*.6,c),(x-r*.15,y-r,c),(x+r*.15,y-r,c),(x+r*.2,y-r*.6,c)])
    h=p.disc(x,y,r*hue); p.vol(al&~h,pal,max(1,round(r/12)),ol)
def esfera(p,cx,cy,r,w=0,pal=GO,fo=CR,h=-60,m_=40):
    m=p.disc(cx,cy,r); p.vol(m,pal,max(1,round(r/14))); q=p.disc(cx,cy,r*.84); p.vol(q,fo,max(1,round(r/20)))
    for i in range(12): a=math.radians(i*30); p.put(p.taper([(cx+math.cos(a)*r*.76,cy+math.sin(a)*r*.76),(cx+math.cos(a)*r*(.6 if i%3==0 else .68),cy+math.sin(a)*r*(.6 if i%3==0 else .68))],(max(1,r*.05),)*2),NE[1])
    for a,L,g_ in((h,.42,.07),(m_,.62,.05)): t=math.radians(a-90); p.put(p.taper([(cx,cy),(cx+math.cos(t)*r*L,cy+math.sin(t)*r*L)],(max(1.4,r*g_),max(1,r*g_*.6))),NE[1])
    q=p.disc(cx,cy,max(1.6,r*.07)); p.put(q,pal[1])
@pieza('cronia','torso')
def _(p,w,g): torso(p,MOR); cuello(p,'v',GO); cinto(p,GO,111,None,3.4); esfera(p,80,102,6)
@pieza('cronia','tocado')
def _(p,w,g): engrane(p,104,32,14,GO,8,w/TAU*45); q=p.disc(104,32,5); p.vol(q,MOR,1); m=p.taper([(56,38),(68,30),(82,28),(94,30)],(3.4,3.4,3.4,3)); p.vol(m,GO,1); q=p.poly([(77,28,c),(82,20,c),(87,28,c),(82,35,c)]); p.vol(q,MOR,1)
@pieza('cronia','arma')
def _(p,w,g):   # baculo de reloj de arena
    m=p.taper([(138,152),(138,46)],(6,6)); p.vol(m,GO,1); [p.vol(p.poly([(116,y,c),(160,y,c),(158,y+8,c),(118,y+8,c)]),GO,1) for y in(-34,40)]
    m=p.poly([(121,-26,c),(155,-26,c),(153,-10),(142,7),(153,24),(155,40,c),(121,40,c),(123,24),(134,7),(123,-10)]); p.vol(m,('#ffffff','#e4f2ff','#a8c4e4','#4a5a8a'),2); q=p.poly([(125,-12,c),(151,-12,c),(140,6),(138,8,c),(136,6)]); p.put(q&ero(m,1),'#ffb83a'); q=p.poly([(124,39,c),(152,39,c),(148,28),(138,20,c),(128,28)]); p.put(q&ero(m,1),'#ffb83a'); p.put(p.line([(138,6),(138,24)]),'#ffb83a'); [p.vol(p.taper([(x,-26),(x,40)],(3.4,3.4)),GO,1) for x in(119,157)]; p.put(p.taper([(127,-20),(130,-10)],(2,2)),'#ffffff')
pzs('cronia',emblema=lambda p,w,g:([engrane(p,x,y,r,P,n,w/TAU*360/n*s) for x,y,r,P,n,s in((-34,64,34,AG,10,1),(196,58,38,BR,11,-1),(176,-50,28,AG,9,1),(-16,-46,26,BR,9,-1))],esfera(p,80,24,94,w,GO,CR,-48,24)))
# ================= MINERVA, el libro
CAO2=('#c89068','#8a5636','#5c361e','#301a0e'); PUR=('#c89aff','#7a44c0','#4e2888','#241044')
ficha('tomo',pelo=CAO2,ojos=OJ('#c07aff','#f4e4ff','#3e107a'),fleco='recto',lados='cortos',manga=('ancha',PUR,GO),brazo='lado',boca='sonrisa')
pzs('tomo',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',NE),falda=lambda p,w,g:falda(p,'larga',PUR,w,GO))
@pieza('tomo','torso')
def _(p,w,g): torso(p,PUR); p.vol(p.poly([(74,92,c),(86,92,c),(84,111,c),(76,111,c)]),BLA,1); moño(p,80,96,.7,GO,1); cinto(p,GO,111,None,3)
@pieza('tomo','cara1')
def _(p,w,g):   # lentes redondos
    for x in(71,90): a=p.disc(x,62,9.4)&~p.disc(x,62,7.6); p.put(a,GO[1]); p.put(a&~sh(a,1,1),GO[0])
    p.put(p.taper([(80,61),(81.4,60.4)],(1.8,1.8)),GO[1]); p.put(p.line([(99,61),(106,59)]),GO[2])
pzs('tomo',tocado=lambda p,w,g:(chongo(p,CAO2,82,12,16),p.vol(p.taper([(62,2),(104,24)],(4,4)),WD,1),estrella(p,60,1,8,GO),p.vol(p.taper([(70,24),(82,26),(94,24)],(3.4,3.4,3.4)),GO,1)))
def libro(p,x,y,k,pal=PUR,w=0,ren=3):
    """libro abierto visto de frente"""
    with p.tf((0,0),0,(x,y),k):
        m=p.poly([(0,14,c),(-14,8),(-40,12,c),(-42,-22,c),(-14,-26),(0,-20,c),(14,-26),(42,-22,c),(40,12,c),(14,8)]); p.vol(m,pal,2)
        for f in(-1,1):
            q=p.poly(g2_(0,f)([(0,9,c),(14,3),(37,7,c),(38,-22,c),(14,-28),(0,-21,c)])); p.vol(q,CR,1)
            for i in range(ren): p.put(p.line(g2_(0,f)([(6,-14+i*7),(18,-19+i*7),(33,-16+i*7)])),CR[3],ero(q,1))
@pieza('tomo','mano2')
def _(p,w,g): y=80+math.sin(w)*2; libro(p,18,y,.72); [brillo(p,x,y2+math.sin(w*2+x)*2,3,cc) for x,y2,cc in((2,54,'#ffe27a'),(22,46,'#d8a8ff'),(38,56,'#ffe27a'))]
@pieza('tomo','arma')
def _(p,w,g):   # pluma gigante
    m=p.taper([(136,146),(139,100),(140,20)],(1.4,4,4)); p.vol(m,GO,1); q=p.poly([(133,150,c),(139,150,c),(141,134,c),(131,134,c)]); 
    m=p.poly([(139,88),(156,60),(162,10),(154,-40),(142,-64,c),(128,-34),(120,10),(126,58)]); p.vol(m,BLA,4); p.put(p.line([(139,86),(141,20),(143,-54)]),PUR[1],m); [p.put(p.line([(140,y),(140+f*19,y-13)]),BLA[3],m) for y in range(-20,80,14) for f in(-1,1)]; q=m&(p.yy<-20); p.put(q,PUR[1]); p.put(q&~sh(q,3,3),PUR[0]); p.put(p.line([(141,-20),(143,-54)]),GO[1],m)
@pieza('tomo','emblema')
def _(p,w,g):   # libro gigante abierto con paginas volando
    libro(p,80,78,3.1,PUR,w,0)
    for f in(-1,1):
        X=80+f*62; q=p.disc(X,42,26); p.put(q&~ero(q,2),PUR[1]); 
        if f<0: estrella(p,X,42,18,GO)
        else: m=p.disc(X,42,17)&~p.disc(X+9,37,14); p.vol(m,GO,2)
        [p.put(p.caja(X-30,y,X+30,y+2),CR[3]) for y in(76,83,90)]
    for i,(x,y,a) in enumerate(((-34,-52,-20),(24,-86,12),(86,-104,-8),(150,-78,20),(196,-40,-16))):
        with p.tf((0,0),0,(x,y+math.sin(w+i)*4),1),p.tf((0,0),a): q=p.poly([(-13,-17,c),(13,-17,c),(13,17,c),(-13,17,c)]); p.vol(q,CR,1); [p.put(p.caja(-8,-10+k*6,8-(k%2)*4,-9+k*6),CR[3]) for k in range(4)]
# ================= VESPER, cazadora de vampiros
VIN=('#d85a5a','#8a1e2e','#5c101e','#2c060e')
ficha('vesper',pelo=PG,ojos=OJ('#ff2a3a','#ffc8c0','#5a0410'),fleco='partido',atras='liso',manga=('larga',VIN,GO),brazo='cadera',boca='colmillo',ang=2.4)
pzs('vesper',piernas=lambda p,w,g:piernas(p,'pantalon',NE,'botalta',NE),falda=lambda p,w,g:saco(p,VIN,w,32,None,GO))
@pieza('vesper','torso')
def _(p,w,g): torso(p,NE); [p.vol(p.poly(g2(f)([(74,90,c),(58,91,c),(58,112,c),(72,112,c)])),VIN,2) for f in(-1,1)]; m=p.taper([(62,94),(80,104),(98,112)],(6,6,6)); p.vol(m,BR,1); [p.vol(p.taper([(66+k*9,92+k*5),(64+k*9,100+k*5)],(3.4,3.4)),AG,1) for k in range(4)]; cinto(p,BR,112,GO,3.4); q=p.poly([(78.6,92,c),(81.4,92,c),(81.4,95,c),(84,95,c),(84,98,c),(81.4,98,c),(81.4,103,c),(78.6,103,c),(78.6,98,c),(76,98,c),(76,95,c),(78.6,95,c)]); p.vol(q,GO,1)
@pieza('vesper','mano2')
def _(p,w,g):   # ristra de ajos
    for i,(x,y) in enumerate(((44,124),(36,130),(50,132),(42,138))): q=p.poly([(x,y-8,c),(x+6,y),(x+4,y+5),(x-4,y+5),(x-6,y)]); p.vol(q,BLA,1)
@pieza('vesper','tocado')
def _(p,w,g):   # sombrero de ala muy ancha
    m=p.poly([(24,34,c),(44,22),(82,24),(120,20),(142,30,c),(118,40),(82,42),(46,42)]); p.vol(m,NE,3); m=p.poly([(56,30,c),(59,4),(70,-6),(82,-3),(94,-7),(105,4),(108,29,c),(82,34)]); p.vol(m,NE,4); q=p.taper([(56,25),(82,30),(108,24)],(8,8.4,8)); p.vol(q,RJ,2); q=p.poly([(79,14,c),(85,14,c),(85,21,c),(92,21,c),(92,27,c),(85,27,c),(85,40,c),(79,40,c),(79,27,c),(72,27,c),(72,21,c),(79,21,c)]); p.vol(q,GO,1)
@pieza('vesper','arma')
def _(p,w,g):   # ballesta gigante
    m=p.poly([(132,144,c),(146,140,c),(144,96),(143,10,c),(133,10,c),(132,96)]); p.vol(m,WD,2); q=p.taer if 0 else p.taper([(94,58),(114,26),(138,14),(162,26),(182,58)],(4,8,10,8,4)); p.vol(q,NE,2); [p.put(p.line([(138,72),(X,58)]),'#ffffff') for X in(94,182)]; m=p.taper([(138,80),(138,-20)],(4,4)); p.vol(m,AG,1); q=p.poly([(129,-16,c),(138,-48,c),(147,-16,c),(138,-21,c)]); p.vol(q,AG,1); q=p.disc(138,30,5); p.vol(q,GO,1); [p.vol(p.poly([(138,74,c),(138+f*9,82,c),(138+f*9,90,c),(138,84,c)]),RJ,1) for f in(-1,1)]
@pieza('vesper','emblema')
def _(p,w,g):   # luna roja, cruz gigante y murcielagos
    m=p.disc(80,14,100); p.vol(m,('#ff9a8a','#e0404a','#a81e30','#5a0a18'),7); [p.put(p.disc(x,y,r),'#c02c3c',m) for x,y,r in((20,-20,14),(140,30,18),(40,60,11),(116,-50,10))]
    m=p.poly([(66,-96,c),(94,-96,c),(92,-44,c),(150,-46,c),(150,-18,c),(92,-20,c),(94,140,c),(66,140,c),(68,-20,c),(10,-18,c),(10,-46,c),(68,-44,c)]); p.vol(m,NE,4); q=ero(m,5); p.put(q&~ero(q,2),GO[1]); q=p.disc(80,-32,9); p.vol(q,RJ,2)
    for x,y,k in((-30,-60,1.3),(190,-66,1.4),(-48,20,1.1),(208,24,1.2)): murci(p,x,y+math.sin(w+x)*3,k,w)
# ================= ESTELA, astronoma
NOC=('#5a78d0','#24388a','#182660','#0a1230')
ficha('estela',pelo=LL,ojos=OJ('#8a9aff','#f0f4ff','#1e1e7a'),fleco='recto',atras='ondas',lados='ondas',L=90,manga=('ancha',NOC,GO),brazo='lado',boca='sonrisa')
def estrellitas(p,m,n=16,s=3,col='#fff4b8'):
    r=np.random.RandomState(s); ys,xs=np.nonzero(m)
    if len(xs)==0: return
    for i in r.randint(0,len(xs),n): x,y=xs[i]-p.ox,ys[i]-p.oy; p.a.flat[0]=p.a.flat[0]; q=np.zeros_like(m); q[ys[i],xs[i]]=True; p.put(q,col,m)
@pieza('estela','falda')
def _(p,w,g): m=falda(p,'larga',NOC,w,GO); [brillo(p,x,y,2,'#fff4b8') for x,y in((58,128),(76,136),(98,130),(86,122))]; [p.dot(x,y,'#ffffff') for x,y in((66,122),(70,134),(92,138),(106,136),(50,138))]
pzs('estela',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',NOC),torso=lambda p,w,g:(torso(p,NOC),cuello(p,'escote',GO),cinto(p,GO,111,None,3),estrella(p,80,104,5,GO)))
@pieza('estela','tocado')
def _(p,w,g): m=p.taper([(56,38),(68,30),(82,27.6),(96,30),(108,38)],(3.4,)*5); p.vol(m,GO,1); [estrella(p,x,y,r,GO) for x,y,r in((60,30,8),(82,20,12),(104,30,8))]; m=p.disc(104,46,8)&~p.disc(108,43,6.4); p.vol(m,GO,1)
pzs('estela',mano2=lambda p,w,g:(lambda y:(estrella(p,18,y,17,('#fffbd0','#ffe06a','#e0a02a','#7a500e'),.46),brillo(p,2,y-14,3,'#ffffff'),brillo(p,36,y+10,2,'#ffffff')))(84+math.sin(w)*2.4))
@pieza('estela','arma')
def _(p,w,g):   # telescopio gigante
    with p.tf((138,111),-10):
        for (y0,y1,r,P2) in((140,104,7,GO),(106,56,10,NOC),(60,-6,14,NOC),(-2,-30,18,GO)): m=p.poly([(138-r,y0,c),(138+r,y0,c),(138+r+1,y1,c),(138-r-1,y1,c)]); p.vol(m,P2,2); q=p.taper([(138-r-1,y1+3),(138+r+1,y1+3)],(5,5)); p.vol(q,GO,1)
        [brillo(p,x,y,2,'#fff4b8') for x,y in((134,20),(144,40),(138,80),(142,0))]; q=p.disc(138,-32,20,7); p.vol(q,GO,1); q=p.disc(138,-33,15,4.6); p.part(q,'#8ad4f8',GO[3]); p.put(p.taper([(130,-33),(138,-34)],(2,2)),'#ffffff')
@pieza('estela','emblema')
def _(p,w,g):   # luna gigante con constelacion
    m=p.disc(80,16,100)&~p.disc(112,-6,84); p.vol(m,('#fffbe0','#ffe9a0','#e4b84a','#7a5a18'),7); [p.put(p.disc(x,y,r),'#e4c468',m) for x,y,r in((2,20,10),(18,64,8),(8,-22,6),(48,96,8))]
    N=[(62,-60),(104,-84),(146,-58),(132,-20),(176,-6),(206,-44),(188,44),(150,30)]
    for a,b in zip(N,N[1:]): p.put(p.taper([a,b],(2,2)),'#a8c0ff')
    for i,(x,y) in enumerate(N): estrella(p,x,y,(12,16,11,9,14,10,13,10)[i],('#ffffff','#fff0a8','#ffc84a','#8a5a10'),.44,5 if i%2 else 4)
# ================= ALBA, farera
IMP=('#fff6a0','#ffd22a','#d89a14','#785006')
ficha('faro',pelo=('#8af0e4','#2cb4b4','#1a7c88','#0a3e4c'),ojos=OJ('#ffd83a','#fffbd0','#8a5a04'),fleco='recto',nuca='bobr',manga=('larga',IMP,None),brazo='cadera',boca='sonrisa')
pzs('faro',piernas=lambda p,w,g:piernas(p,'medias',BLA,'botalta',NAV),falda=lambda p,w,g:saco(p,IMP,w,26))
@pieza('faro','torso')
def _(p,w,g): torso(p,IMP); p.ln([(80,96),(80,112)],IMP[3]); botones(p,((75,101),(75,108)),NAV,1.8)
@pieza('faro','frente')
def _(p,w,g):   # bufanda a rayas
    m=p.taper([(62,93),(80,98),(98,93)],(9,10,9)); p.vol(m,RJ,2); [p.put(p.poly([(x,84,c),(x+6,84,c),(x+6,106,c),(x,106,c)]),BLA[1],ero(m,1)) for x in(66,78,90)]; s=math.sin(w)*2; m=p.taper([(92,97),(98,110),(96+s,126)],(9,10,10)); p.vol(m,RJ,2); [p.put(p.caja(84,y,112,y+4),BLA[1],ero(m,1)) for y in(104,113,122)]
@pieza('faro','tocado')
def _(p,w,g):   # gorro impermeable con ancla
    m=p.poly([(44,42,c),(50,30),(58,10),(82,1),(106,10),(114,30),(122,44,c),(108,37),(82,33),(58,36)]); p.vol(m,IMP,4); p.put(p.line([(52,36),(66,30),(82,28.6),(98,31),(112,37)]),IMP[3],m); ancla_(p,82,17,.42,GO); 
@pieza('faro','arma')
def _(p,w,g):   # linterna gigante de faro
    m=p.taper([(138,152),(138,74)],(6,6)); p.vol(m,WD,2); q=p.taper([(138,76),(120,66),(120,40)],(4,4,4))|p.taper([(138,76),(156,66),(156,40)],(4,4,4)); 
    m=p.poly([(118,60,c),(158,60,c),(154,70,c),(122,70,c)]); p.vol(m,NAV,2); m=p.poly([(122,60,c),(154,60,c),(154,8,c),(122,8,c)]); p.vol(m,('#ffffff','#fff2a0','#ffd23a','#7a500a'),3); r=5+math.sin(w*3); q=p.disc(138,36,r+7,r+10); p.put(q,'#ffffff'); [p.vol(p.taper([(x,60),(x,8)],(3,3)),NAV,1) for x in(122,138,154)]; m=p.poly([(114,10,c),(162,10,c),(152,-6),(138,-16,c),(124,-6)]); p.vol(m,RJ,3); q=p.disc(138,-19,5); p.vol(q,GO,1)
@pieza('faro','emblema')
def _(p,w,g):   # faro gigante con haces de luz
    for f in(-1,1): m=p.poly(g2(f)([(66,-66,c),(-90,-112,c),(-96,-30,c),(66,-48,c)])); p.put(m,'#fff2a0'); q=p.poly(g2(f)([(66,-62,c),(-90,-92,c),(-94,-50,c),(66,-52,c)])); p.put(q,'#fffbdc')
    for i in range(5): y0=140-i*34; y1=y0-34; h=lambda y:30+(y+36)*.16; m=p.poly([(80-h(y0),y0,c),(80+h(y0),y0,c),(80+h(y1),y1,c),(80-h(y1),y1,c)]); p.vol(m,RJ if i%2==0 else BLA,4)
    q=p.poly([(40,-30,c),(120,-30,c),(116,-38,c),(44,-38,c)]); p.vol(q,NAV,2); m=p.poly([(56,-38,c),(104,-38,c),(104,-78,c),(56,-78,c)]); p.vol(m,('#ffffff','#fff2a0','#ffd23a','#7a500a'),3); p.put(p.disc(80,-58,12,14),'#ffffff'); [p.vol(p.taper([(x,-38),(x,-78)],(3,3)),NAV,1) for x in(56,72,88,104)]; m=p.poly([(46,-78,c),(114,-78,c),(100,-98),(80,-112,c),(60,-98)]); p.vol(m,RJ,4); q=p.disc(80,-114,6); p.vol(q,GO,1)
# ================= AKEMI, dojo
ficha('dojo',pelo=PN,ojos=OJ('#ff7a2a','#ffe8b4','#7a2404'),fleco='recto',atras='colaluenga',manga=('ancha',BLA,None),brazo='pecho',brazo_z='frente',boca='seria',ang=2.4)
pzs('dojo',piernas=lambda p,w,g:piernas(p,'bombacho',BLA,'descalza',None))
@pieza('dojo','falda')
def _(p,w,g): m=p.poly([(60,106,c),(100,106,c),(106,124,c),(84,126,c),(80,114,c),(76,126,c),(54,124,c)]); p.vol(m,BLA,2)
@pieza('dojo','torso')
def _(p,w,g): torso(p,BLA); cuello(p,'kimono',BLA); cinto(p,NE,109,None,5.6); q=p.disc(80,109,4.4); p.vol(q,NE,1); s=math.sin(w)*2; [p.vol(p.taper([(80,110),(80+f*7,120),(80+f*9+s,131)],(5,5,4.4)),NE,1) for f in(-1,1)]; [p.put(p.disc(80+f*9+s*.9,128,1.6),GO[1]) for f in(-1,1)]
@pieza('dojo','tocado')
def _(p,w,g): m=p.taper([(54,41),(66,33),(82,30),(98,33),(111,41)],(7,)*5); p.vol(m,BLA,1); q=p.disc(82,30,4); p.put(q,RJ[1]); s=math.sin(w*2)*2; [p.vol(p.taper(P,(5,5,3.4)),BLA,1) for P in([(54,42),(42,50),(32,48+s)],[(54,44),(46,58),(38,62-s)])]; q=p.taper([(58,14),(68,21)],(7,7)); p.vol(q,RJ,1)
@pieza('dojo','arma')
def _(p,w,g):   # nunchaku gigante
    m=p.taper([(138,146),(138,62)],(10,10)); p.vol(m,WD,3); [p.vol(p.taer if 0 else p.taper([(132,y),(144,y)],(6,6)),P2,1) for y,P2 in((144,GO),(100,RJ),(64,GO))]
    P=p.cur([(138,60),(142,30),(130,6),(108,-10)]); n=6
    for i in range(n+1): a=P[int(i*(len(P)-1)/n)]; q=p.disc(a[0],a[1],5,5)&~p.disc(a[0],a[1],2,2); p.vol(q,AG,1)
    m=p.taper([(106,-12),(60,-54)],(10,10)); p.vol(m,WD,3); [p.vol(p.taper([(106-46*u-4,-12-42*u+4),(106-46*u+4,-12-42*u-4)],(6,6)),P2,1) for u,P2 in((.02,GO),(.5,RJ),(.98,GO))]
@pieza('dojo','emblema')
def _(p,w,g):   # sol naciente con torii
    q=p.disc(80,10,92); p.vol(q,('#ff8a6a','#e8443a','#b82a2c','#6a0e14'),7)
    for x,y,k in((-34,40,1.),(186,52,1.1),(150,-40,.8)):
        al=np.zeros_like(p.a)
        for d,r in((-26,10),(-10,15),(10,17),(27,11)): al|=p.disc(x+d*k,y-r*.4*k,r*k)
        al&=p.yy<y+4; p.vol(al,BLA,2)
    TO=('#ff8a5a','#d83a24','#962012','#4a0c08')
    for f in(-1,1): q=p.poly(g2(f)([(-26,146,c),(-8,146,c),(-4,-60,c),(-18,-60,c)])); p.vol(q,TO,3); q=p.poly(g2(f)([(-30,146,c),(-4,146,c),(-5,128,c),(-28,128,c)])); p.vol(q,NE,2)
    q=p.poly([(-30,-26,c),(190,-26,c),(190,-12,c),(-30,-12,c)]); p.vol(q,TO,2); q=p.poly([(-58,-84,c),(80,-70),(218,-84,c),(210,-60,c),(80,-52),(-50,-60,c)]); p.vol(q,TO,3); q=p.poly([(-60,-92,c),(80,-78),(220,-92,c),(218,-82,c),(80,-68),(-58,-82,c)]); p.vol(q,NE,2); q=p.poly([(66,-50,c),(94,-50,c),(94,-14,c),(66,-14,c)]); p.vol(q,GO,2)
# ================= PAOLA, disco
MOP=('#d8a0f8','#9a50d0','#6a3098','#321250'); ROS=('#ffc0e0','#ff5aa8','#c8307a','#661038')
ficha('disco',pelo=MOP,ojos=OJ('#ff4ad0','#ffe0fa','#7a0a62'),fleco='recto',nuca='bob',manga=('larga',ROS,BLA),brazo='lado',boca='sonrisa')
@pieza('disco','piernas')
def _(p,w,g):
    piernas(p,'piel',None,'patin',BLA,suela=ROS)
    for x in(66,94): [p.vol(p.disc(x+e,143.6,3.4),ROS,1) for e in(-6,8)]; p.vol(p.taper([(x-9,130),(x+8,130)],(4,4)),ROS,1)
@pieza('disco','falda')
def _(p,w,g): m=falda(p,'short',BLA,w,y=108); [p.put(p.caja(x,104,x+4,140),ROS[1],m) for x in(56,66,76,88,98)]
@pieza('disco','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.poly(g2(f)([(73,91,c),(58,91,c),(58,112,c),(69,112,c),(71,101)])),ROS,2) for f in(-1,1)]; cinto(p,GO,112,None,3); estrella(p,80,102,5,GO)
@pieza('disco','tocado')
def _(p,w,g): chongos(p,MOP,56,14,13,ROS); m=p.taper([(56,37),(68,30),(82,28),(96,30),(108,37)],(4.4,)*5); p.vol(m,ROS,1); [p.vol(p.poly([(82+f*11+math.cos(math.radians(a))*10,18+math.sin(math.radians(a))*8.6) for a in range(0,360,45)]),NE,1) or None for f in()]; [ (p.vol(p.disc(82+f*12,20,11,9),GO,1),p.part(p.disc(82+f*12,20,8,6.4),'#ff5aa8',GO[3]),p.put(p.taper([(82+f*12-4,18),(82+f*12,15)],(2,2)),'#ffffff')) for f in(-1,1)]
def bola_disco(p,x,y,r,w=0):
    m=p.disc(x,y,r); p.part(m,'#a8b4d8',OL); C_=('#ffffff','#d8e4ff','#a8b8e8','#7a88c0','#ff9ad8','#8ae0ff','#ffe27a','#c89aff')
    n=max(5,int(r/5)); rr=np.random.RandomState(int(w*3)+7)
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            u,v=(i+.5)/n,(j+.5)/n
            if abs(v)>=1: continue
            hx=math.sqrt(max(0,1-v*v)); xx=x+math.sin(u*math.pi/2)*hx*r; yy=y+math.sin(v*math.pi/2)*r; x2=x+math.sin((i+1.5)/n*math.pi/2)*hx*r; y2=y+math.sin((j+1.5)/n*math.pi/2)*r; k=rr.randint(0,9)
            cc=C_[k-1] if k>4 and k<9 else C_[min(3,max(0,int(1.6+u*1.2+v*1.2+rr.rand())))]
            p.put(p.poly([(xx+.6,yy+.6,c),(x2-.4,yy+.6,c),(x2-.4,y2-.4,c),(xx+.6,y2-.4,c)]),cc,ero(m,1))
@pieza('disco','arma2')
def _(p,w,g): q=p.taper([(139,100),(140,74)],(2,2)); p.vol(q,AG,1); bola_disco(p,141,52+math.sin(w)*1.5,26,w)
@pieza('disco','emblema')
def _(p,w,g):   # bola de disco gigante con reflectores
    for i,(a,cc,cd) in enumerate(((-64,'#ff5aa8','#ffb0d8'),(-32,'#8a5aff','#c8b0ff'),(32,'#2cc8e8','#a8f0ff'),(64,'#ffd23a','#fff0a8'))):
        with p.tf((80,120),a): m=p.poly([(74,110,c),(86,110,c),(110,-110,c),(50,-110,c)]); p.part(m,cc,None); q=p.poly([(77,110,c),(83,110,c),(96,-110,c),(64,-110,c)]); p.put(q,cd)
    q=p.taper([(80,-40),(80,-120)],(5,5)); p.vol(q,AG,1); q=p.poly([(68,-52,c),(92,-52,c),(88,-66,c),(72,-66,c)]); p.vol(q,AG,2); bola_disco(p,80,16,72,w)
# ================= NADIA, plasma
NEO=('#ffe0a0','#ff9a1a','#d05e0a','#662404'); PLS=('#ffffff','#8affea','#20c8c0','#06505a')
ficha('cromo',pelo=PG,ojos=OJ('#ff9a1a','#fff0c0','#7a3204'),fleco='picos',atras='cola',manga=('metal',CHN,NEO),brazo='cadera',boca='seria',ang=2.3)
@pieza('cromo','piernas')
def _(p,w,g): piernas(p,'pantalon',CHN,'metal',CHN,suela=NEO); [p.put(p.taper([(x,116),(x+1,126)],(1.6,1.6)),NEO[1]) for x in(66,94)]
@pieza('cromo','torso')
def _(p,w,g): m=torso(p,CHN); [p.ln(P,NEO[1],m,(2,2,2)) for P in([(66,93),(74,102),(74,111)],[(94,93),(86,102),(86,111)])]; q=p.disc(80,100,4.6); p.vol(q,NEO,1); cuello(p,'alto',CHN); cinto(p,NEO,111.6,None,2.6)
pzs('cromo',falda=lambda p,w,g:falda(p,'tubo',CHN,w,NEO))
@pieza('cromo','tocado')
def _(p,w,g):   # visor levantado
    m=p.poly([(52,42,c),(54,24),(68,17),(96,17),(110,24),(113,42,c),(98,37),(82,35.6),(66,37)]); p.vol(m,CHN,2); q=p.poly([(58,35,c),(60,25),(82,20.6),(104,25),(107,35,c),(94,31),(82,30),(70,31)]); p.part(q,NEO[1],NEO[3]); p.put(q&~sh(q,0,3),NEO[0]); p.put(p.taper([(66,29),(76,25)],(2.4,2)),'#ffffff'); [p.vol(p.disc(X,42,6,8),CHN,1) for X in(50,113)]
@pieza('cromo','arma2')
def _(p,w,g):   # canon de plasma
    with p.tf((138,111),0):
        m=p.poly([(110,96,c),(150,92,c),(152,118,c),(128,122,c),(112,116,c)]); p.vol(m,CHN,3); q=p.poly([(118,99,c),(146,96,c),(146,101,c),(118,104,c)]); p.part(q,NEO[1],NEO[3]); m=p.poly([(150,95,c),(178,97,c),(178,113,c),(150,116,c)]); p.vol(m,AG,2); [p.vol(p.poly([(x,92,c),(x+5,92,c),(x+5,118,c),(x,118,c)]),CHN,1) for x in(156,166)]; q=p.disc(181,105,9+math.sin(w*3)); p.part(q,PLS[1],PLS[3]); p.put(p.disc(181,105,5),'#ffffff'); q=p.poly([(124,94,c),(136,93,c),(138,78,c),(126,78,c)]); p.vol(q,CHN,1); q=p.disc(132,76,6,4); p.part(q,PLS[1],PLS[3])
def dron(p,x,y,k,w=0):
    with p.tf((0,0),0,(x,y),k):
        for f in(-1,1): q=p.taper([(0,0),(f*28,-8)],(5,4)); p.vol(q,CHN,1); q=p.taper([(f*28-14*abs(math.cos(w*5+f)),-15),(f*28+14*abs(math.cos(w*5+f)),-15)],(3,3)); p.vol(q,AG,1); q=p.taper([(f*28,-14),(f*28,-6)],(5,6)); p.vol(q,NEO,1)
        m=p.disc(0,0,16,13); p.vol(m,CHN,3); q=p.disc(0,1,8); p.vol(q,NEO,1); p.put(p.disc(0,1,4),'#ffffff'); q=p.poly([(-4,12,c),(4,12,c),(3,22,c),(-3,22,c)]); p.vol(q,AG,1)
@pieza('cromo','emblema')
def _(p,w,g):   # reactor gigante y drones
    cx,cy=80,30
    for i in range(3):
        with p.tf((cx,cy),i*120+30): m=p.poly([(cx-22,cy-60,c),(cx+22,cy-60,c),(cx+30,cy-112,c),(cx-30,cy-112,c)]); p.vol(m,CHN,4); q=p.poly([(cx-14,cy-76,c),(cx+14,cy-76,c),(cx+17,cy-100,c),(cx-17,cy-100,c)]); p.part(q,NEO[1],NEO[3]); [p.put(p.caja(cx-20,cy-84-k*8,cx+20,cy-82-k*8),NEO[3]) for k in(0,1)]
    m=p.disc(cx,cy,76); p.vol(m,CHN,5); m=p.disc(cx,cy,62); p.vol(m,AG,3); m=p.disc(cx,cy,54); p.part(m,NE[1]); a=p.disc(cx,cy,48)&~p.disc(cx,cy,42); p.put(a,PLS[2]); m=p.disc(cx,cy,34); p.part(m,PLS[1],PLS[3]); p.put(p.disc(cx,cy,20),'#ffffff')
    [dron(p,x,y+math.sin(w*2+x)*3,1.05,w) for x,y in((-40,-46),(200,-46),(-46,70),(206,70))]
# ================= ARCANA, tarot
PO=('#8a5aa8','#4e2a6e','#341a4c','#180a26')
ficha('arcana',pelo=PO,ojos=OJ('#d05aff','#fbe4ff','#4a0a7a'),fleco='partido',atras='ondas',lados='ondas',L=92,manga=('ancha',MOR,GO),brazo='lado',boca='colmillo',ang=2.2)
def carta(p,x,y,k,rot,s=0,dorso=0):
    """carta de tarot: s 0 sol, 1 luna, 2 estrella, 3 ojo, 4 corona"""
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot):
        m=p.poly([(-15,-25,c),(15,-25,c),(15,25,c),(-15,25,c)]); p.vol(m,GO,1); q=p.poly([(-12,-22,c),(12,-22,c),(12,22,c),(-12,22,c)]); p.part(q,MOR[1] if not dorso else MOR[2],GO[3]); p.put(q&~ero(q,2 if k>1 else 1),MOR[0])
        if s==0: solecito(p,0,0,6,8)
        elif s==1: a=p.disc(0,0,9)&~p.disc(4,-2,7.4); p.vol(a,GO,1)
        elif s==2: estrella(p,0,0,10,GO)
        elif s==3: a=p.poly([(-10,0,c),(0,-7),(10,0,c),(0,7)]); p.vol(a,BLA,1); p.put(p.disc(0,0,3.6),'#d05aff'); p.put(p.disc(0,0,1.8),'#17121a')
        else: a=p.poly([(-9,7,c),(-10,-6,c),(-4,0),(0,-9,c),(4,0),(10,-6,c),(9,7,c)]); p.vol(a,GO,1)
        for f in(-1,1): p.put(p.disc(0,f*17,1.8),GO[1])
pzs('arcana',piernas=lambda p,w,g:piernas(p,'medias',NE,'zapato',MOR),falda=lambda p,w,g:falda(p,'larga',MOR,w,GO))
@pieza('arcana','torso')
def _(p,w,g): torso(p,MOR); cuello(p,'v',GO); cinto(p,GO,111,None,3); q=p.poly([(66,107,c),(94,107,c),(80,122,c)]); p.vol(q,GO,1); q=p.disc(80,112,3.6); p.vol(q,('#f0c8ff','#b84af0','#7a1eb0','#3a0a5a'),1)
@pieza('arcana','tocado')
def _(p,w,g): m=p.taper([(54,40),(68,31),(82,29),(96,31),(110,40)],(4,)*5); p.vol(m,GO,1); a=p.disc(82,16,13)&~p.disc(82,10,10.4); p.vol(a,GO,1); q=p.disc(82,17,4); p.vol(q,('#f0c8ff','#b84af0','#7a1eb0','#3a0a5a'),1); [p.vol(p.disc(x,y,2.4),GO,1) for x,y in((64,35),(100,35),(72,32),(92,32))]; [p.put(p.line([(X,y) for y in(44,54,62)]),GO[1]) for X in(56,110)]
pzs('arcana',mano2=lambda p,w,g:([carta(p,18+i*13,82+abs(i)*4+math.sin(w+i)*2,.62,i*18,(1,0,2)[i+1]) for i in(-1,1,0)],mano(p,22,111,SK1,6)))
@pieza('arcana','arma')
def _(p,w,g):   # bola de cristal en baculo
    m=p.taper([(138,152),(138,40)],(6,6)); p.vol(m,GO,1); [p.vol(p.taper([(138,44),(138+f*18,34),(138+f*24,10)],(7,7,2)),GO,1) for f in(-1,1)]; q=p.disc(138,8,24); p.vol(q,('#fbe4ff','#b86af0','#6a28a8','#2a0a4e'),4); p.put(p.taper([(122,4),(126,-6),(136,-12)],(4,4,2)),'#ffffff'); a=p.disc(140,12,10)&~p.disc(145,9,9); p.put(a,'#ffe27a'); [brillo(p,x,y,2,'#ffffff') for x,y in((132,20),(150,-2))]
pzs('arcana',emblema=lambda p,w,g:([carta(p,80+math.sin(math.radians(a))*150,118-math.cos(math.radians(a))*156,1.5,a,i%5) for i,a in enumerate((-72,-48,-24,24,48,72))],carta(p,80,-44,2.1,0,3)))
# ================= DIANA, arquera de estepa
PIE=('#c8946a','#8a5a38','#5c3a22','#301c10'); TUR=('#a0ecdc','#3aa898','#22766e','#0c3c3a')
ficha('flecha',pelo=PN,ojos=OJ('#4ae0a8','#e4fff0','#0c5a3e'),fleco='partido',atras=None,manga=('larga',TUR,PIE),brazo='lado',boca='seria',ang=2.2)
@pieza('flecha','detras2')
def _(p,w,g):
    for f in(-1,1):
        P=p.cur(g2(f)([(50,74),(40,94),(42,114),(34,130)])); n=max(1,len(P)//7)
        for i in range(0,len(P),n): m=p.disc(P[i][0],P[i][1],8.4-i/len(P)*3,7-i/len(P)*2); p.vol(m,PN,1)
        x,y=P[-1]; q=p.taper([(x-5,y),(x+5,y)],(5,5)); p.vol(q,GO,1); mech(p,[(x,y+3),(x,y+13)],(8,.5),PN,0)
    q=p.poly([(108,70,c),(124,60,c),(116,124,c),(102,124,c)]); p.vol(q,BR,2); [p.vol(p.taper([(112+k*4,66-k*2),(116+k*5,46-k*2)],(3,5)),P2,1) for k,P2 in enumerate((BLA,NJ,BLA))]
pzs('flecha',piernas=lambda p,w,g:piernas(p,'pantalon',BR,'bota',PIE),falda=lambda p,w,g:falda(p,'corta',TUR,w,PIE))
@pieza('flecha','torso')
def _(p,w,g): torso(p,TUR); m=p.taper([(94,92),(80,102),(66,111)],(6,6,6)); p.vol(m,PIE,1); m=p.poly([(58,104,c),(102,104,c),(102,113,c),(58,113,c)]); p.vol(m,NJ,2); q=p.disc(80,108.6,4); p.vol(q,GO,1); cuello(p,'alto',PIE)
@pieza('flecha','tocado')
def _(p,w,g):   # gorro de piel con punta roja
    m=p.poly([(58,32,c),(64,8),(80,-14,c),(98,8),(106,31,c),(82,30)]); p.vol(m,TUR,3); q=p.poly([(72,2,c),(80,-20,c),(90,2,c),(81,6)]); p.vol(q,RJ,2); q=p.disc(80,-22,4); p.vol(q,GO,1); al=np.zeros_like(p.a)
    for i in range(12): t=i/11; al|=p.disc(52+t*60,38-math.sin(t*math.pi)*9,8.4)
    p.vol(al,PIE,2)
    for f in(-1,1): m=p.poly(gc(f)([(48,40,c),(60,40,c),(58,64),(50,70),(44,58)])); p.vol(m,PIE,2)
@pieza('flecha','arma')
def _(p,w,g):   # arco compuesto gigante
    m=p.taper([(128,178),(152,160),(160,132),(138,111),(160,88),(154,44),(126,18),(118,24)],(3,8,9,8,9,9,6,3)); p.vol(m,WD,2); [p.vol(p.taper([(x-4,y),(x+4,y)],(6,6)),P2,1) for x,y,P2 in((158,138,TUR),(158,84,TUR),(138,111,RJ))]; p.put(p.line([(129,176),(104,110),(119,24)]),'#ffffff')
    m=p.taper([(100,109),(184,107)],(3.4,3.4)); p.vol(m,WD,1); q=p.poly([(180,98,c),(202,107,c),(180,116,c),(184,107,c)]); p.vol(q,AG,1); [p.vol(p.poly([(100,109,c),(92,109+f*8,c),(104,109+f*8,c),(112,109,c)]),NJ,1) for f in(-1,1)]
@pieza('flecha','emblema')
def _(p,w,g):   # diana gigante con flechas y aguila
    cx,cy=80,26
    for r,P2 in((104,WD),(94,BLA),(76,TUR),(58,BLA),(40,RJ),(20,GO)): m=p.disc(cx,cy,r); p.vol(m,P2,4 if r>90 else 2)
    for x,y,a in((40,-34,-24),(128,-20,20),(20,56,-60),(146,66,64)):
        with p.tf((x,y),a): q=p.taper([(x,y),(x,y-62)],(5,5)); p.vol(q,WD,1); [p.vol(p.poly([(x,y-46,c),(x+f*10,y-58,c),(x+f*10,y-74,c),(x,y-62,c)]),NJ if f<0 else RJ,1) for f in(-1,1)]
# ================= AGATA, relojera
LAT=('#ffe0a0','#d09a4a','#946424','#4e3210')
ficha('reloja',pelo=MEN,ojos=OJ('#ffb42a','#fff4c0','#7a3e04'),fleco='recto',nuca='bobp',manga=('larga',CR,BR,BR),brazo='lado',boca='sonrisa')
pzs('reloja',piernas=lambda p,w,g:piernas(p,'medias',CR,'bota',BR),falda=lambda p,w,g:(falda(p,'corta',TUR,w,LAT),engrane(p,66,124,7,LAT),engrane(p,98,120,5,LAT)))
@pieza('reloja','torso')
def _(p,w,g): torso(p,CR); [p.vol(p.poly(g2(f)([(74,92,c),(62,91,c),(60,112,c),(78,112,c),(75,103)])),BR,2) for f in(-1,1)]; botones(p,((74,106),(86,106)),LAT); cinto(p,BR,112,LAT,3); moño(p,80,96,.7,TUR,0)
@pieza('reloja','tocado')
def _(p,w,g):   # gafas de laton y engranes
    m=p.taper([(53,40),(66,31),(82,28.6),(98,31),(111,40)],(6,)*5); p.vol(m,BR,1)
    for x in(70,95): q=p.disc(x,26,12.4,11.6); p.vol(q,LAT,2); q=p.disc(x,26,8.4,7.8); p.vol(q,('#e4fbff','#6ad4e8','#2a90b4','#0e3e54'),1); p.put(p.taper([(x-4,25),(x,21)],(2.4,2)),'#ffffff')
    q=p.taper([(80,27),(85,27)],(5,5)); p.vol(q,LAT,1); engrane(p,108,26,11,LAT,8,w/TAU*45); engrane(p,118,38,7,AG,8,-w/TAU*45)
@pieza('reloja','mano2')
def _(p,w,g): s=math.sin(w*2)*8; 
@pieza('reloja','mano2')
def _(p,w,g):   # reloj de bolsillo
    with p.tf((22,110),math.sin(w*2)*8):
        P=[(22,106),(24,92),(20,80)]
        p.vol(p.taper([(22,112),(21,122)],(2.6,2.6)),LAT,1); esfera(p,20,136 if 0 else 134,13,w,LAT,BLA,-50,60)
    mano(p,22,110,BR,6)
@pieza('reloja','arma')
def _(p,w,g):   # llave de cuerda gigante
    m=p.taper([(138,152),(138,20)],(9,9)); p.vol(m,LAT,3); [p.vol(p.taper([(132,y),(144,y)],(5,5)),BR,1) for y in(146,120,90,56)]
    for f in(-1,1): a=p.disc(138+f*21,-2,21,19)&~p.disc(138+f*21,-2,10,8.6); p.vol(a,LAT,3)
    q=p.disc(138,0,9); p.vol(q,LAT,2); q=p.disc(138,0,4); p.vol(q,TUR,1)
pzs('reloja',emblema=lambda p,w,g:[engrane(p,x,y,r,P,n,w/TAU*360/n*(1 if k>0 else -1),.34) for x,y,r,P,n,k in((80,10,92,LAT,14,3),(-36,84,48,BR,11,-6),(200,80,52,AG,12,-6),(-26,-54,34,AG,10,8),(190,-50,38,TUR,10,8))])
# ================= FRIDA, pintora
BOI=('#c08af0','#8246c0','#582c8a','#2a1246')
ficha('paleta',pelo=CAS,ojos=OJ('#3a9aff','#e0f0ff','#0e2e8a'),fleco='recto',atras='ondas',manga=('larga',CR,None),brazo='lado',boca='sonrisa')
SAL=('#ff4a9a','#2fb4d8','#ffd23a','#4ad070','#ff8a2a','#8a5aff')
pzs('paleta',piernas=lambda p,w,g:piernas(p,'pantalon',JE,'zapato',BR))
@pieza('paleta','falda')
def _(p,w,g): m=falda(p,'corta',CR,w); [p.put(p.disc(x,y,r,r*.8),cc,m) for (x,y,r),cc in zip(((60,122,4),(72,116,3),(84,126,4.4),(98,118,3.4),(106,126,3),(78,130,2.4)),SAL)]
@pieza('paleta','torso')
def _(p,w,g): m=torso(p,CR); [p.put(p.disc(x,y,r),cc,m) for (x,y,r),cc in zip(((66,100,3),(76,106,2.4),(92,98,3.4),(88,108,2)),SAL[2:])]; moño(p,80,95,.9,BOI,1); 
@pieza('paleta','tocado')
def _(p,w,g):   # boina morada caida
    m=p.poly([(50,34,c),(52,18),(68,6),(94,2),(118,12),(128,28),(118,40),(108,32,c),(82,28),(64,31)]); p.vol(m,BOI,4); q=p.taper([(52,34),(66,30),(82,27.6),(98,29),(110,33)],(4,)*5); p.vol(q,BOI,1); q=p.taper([(94,4),(97,-6)],(4,3)); p.vol(q,BOI,1); [p.put(p.disc(x,y,r),cc,m) for x,y,r,cc in((74,16,3,SAL[1]),(100,14,4,SAL[2]),(116,26,3,SAL[0]))]
pzs('paleta',cara1=lambda p,w,g:(p.put(p.taper([(63,67),(68,66)],(2.4,2)),SAL[3],p.fc),p.put(p.disc(94,68,2),SAL[1],p.fc)))
@pieza('paleta','mano2')
def _(p,w,g):   # paleta
    with p.tf((20,106),-12): m=p.poly([(20,84),(42,88),(48,106),(34,116),(26,124),(4,122),(-10,108),(-4,90)]); h=p.disc(30,112,4); p.vol(m&~h,WD,2); [p.vol(p.disc(x,y,4.4),R4(cc),1) for (x,y),cc in zip(((4,96),(15,90),(28,92),(38,100),(2,108),(14,114)),SAL)]
    mano(p,24,114,SK1,6)
@pieza('paleta','arma')
def _(p,w,g):   # pincel gigante con pintura azul
    m=p.taper([(138,160),(138,110),(138,60)],(2,6,8)); p.vol(m,BOI,2); m=p.poly([(131,62,c),(145,62,c),(148,34,c),(128,34,c)]); p.vol(m,GO,2); [p.put(p.line([(129,y),(147,y)]),GO[3],m) for y in(54,42)]; m=p.poly([(128,35,c),(148,35,c),(158,10),(150,-16),(136,-44,c),(126,-14),(120,10)]); p.vol(m,('#d8f4ff','#2f9aef','#1a62b8','#0a2c62'),3); [p.put(p.line(P),'#1a62b8',m) for P in([(134,30),(130,4),(134,-24)],[(142,30),(146,4),(140,-22)])]; s=math.sin(w)*3; gota(p,126,14,18+s,5,'#2f9aef','#d8f4ff'); gota(p,154,12,10-s,4,'#2f9aef','#d8f4ff')
@pieza('paleta','emblema')
def _(p,w,g):   # lienzo gigante con un paisaje de noche estrellada propio
    for f in(-1,1): q=p.taper([(80+f*40,-100),(80+f*104,150)],(10,10)); p.vol(q,WD,2)
    m=p.poly([(-46,-84,c),(206,-84,c),(206,100,c),(-46,100,c)]); p.vol(m,GO,5); q=p.poly([(-36,-74,c),(196,-74,c),(196,90,c),(-36,90,c)]); p.part(q,'#ff9a5a',GO[3])
    for y,cc in((-74,'#5a3ab0'),(-44,'#9a4ac0'),(-18,'#e05a9a'),(6,'#ff8a5a')): p.put(p.caja(-36,y,196,y+30)&q,cc)
    a=p.disc(130,30,26); p.put(a&q,'#ffe27a'); p.put(p.disc(130,30,20)&q,'#fff6c0'); p.put(p.poly([(-36,60,c),(0,30),(40,52),(90,34),(140,56),(196,38,c),(196,90,c),(-36,90,c)])&q,'#3a2a7a'); p.put(p.poly([(-36,74,c),(30,62),(90,74),(150,62),(196,72,c),(196,90,c),(-36,90,c)])&q,'#241a54'); [brillo(p,x,y,3,'#ffffff') for x,y in((-16,-60),(20,-48),(60,-64),(164,-58),(180,-30),(0,-26))]
    for x,y,cc in((-46,-60,SAL[0]),(206,-20,SAL[1]),(40,-84,SAL[2]),(-46,50,SAL[3]),(206,64,SAL[4])): b=p.disc(x,y,12); b|=p.disc(x+7,y+8,6)|p.disc(x-8,y+5,7); p.vol(b,R4(cc),2); gota(p,x,y+8,14+math.sin(w+x)*3,6,cc,'#ffffff')
# ================= CORAL, sirena
CORA=('#ffc0b0','#ff7a70','#d04a50','#7a1c2a'); COLA=('#a8fff0','#2cc4b8','#168c98','#084a5a')
ficha('coral',pelo=('#a0f4e8','#2ca8a8','#187478','#0a3c42'),ojos=OJ('#ff7a6a','#ffe8dc','#8a1e2a'),fleco='lado',atras='ondas',lados='ondas',L=94,manga=('nada',None,GO),brazo='lado',boca='seria')
@pieza('coral','piernas')
def _(p,w,g):   # cola de sirena
    s=math.sin(w)*3
    for f in(-1,1): m=p.poly([(96+s,138,c),(96+s+f*16,128),(96+s+f*34,126,c),(96+s+f*28,140),(96+s+f*10,146)]); p.vol(m,CORA,2); p.put(p.line([(97+s,138),(96+s+f*28,130)]),CORA[3],m)
    m=p.taper([(80,108),(78,124),(86+s*.5,136),(98+s,138)],(38,34,22,9)); p.vol(m,COLA,4)
    for j in range(5):
        for i in range(6): x=62+i*7+(j%2)*3.5; y=112+j*5; a=p.disc(x,y,3.6); p.put(a&~sh(a,0,-1),COLA[2],ero(m,2))
@pieza('coral','falda')
def _(p,w,g): m=p.taper([(60,109),(72,113),(80,111),(88,113),(100,109)],(6,)*5); p.vol(m,GO,1); q=p.disc(80,112,4); p.vol(q,CORA,1)
@pieza('coral','torso')
def _(p,w,g):
    m=torso(p,SK1); p.put(p.disc(80,107,1),SK1[3])
    for f in(-1,1): q=p.poly(g2(f)([(79,102,c),(62,100),(60,93),(68,90),(78,93)])); p.vol(q,CORA,1); [p.put(p.line(g2(f)([(77,101),(x,92)])),CORA[3],q) for x in(64,69,74)]
    q=p.taper([(66,90),(80,95),(94,90)],(2.6,)*3); p.vol(q,BLA,1)
@pieza('coral','tocado')
def _(p,w,g):   # corona de coral y conchas
    for a,L in((-40,20),(-20,28),(0,34),(20,28),(40,20)):
        with p.tf((82,60),a): m=p.taper([(82,34),(82,32-L)],(6,3))|p.taper([(82,30-L*.4),(75,24-L*.7)],(4,2.4))|p.taper([(82,30-L*.5),(89,22-L*.7)],(4,2.4)); p.vol(m,CORA,1)
    m=p.taper([(54,41),(66,33),(82,30),(98,33),(111,41)],(6,)*5); p.vol(m,GO,1); q=p.disc(82,29,6); p.vol(q,PER,1); [p.vol(p.disc(x,y,3.4),PER,1) for x,y in((64,34),(101,34))]
@pieza('coral','arma')
def _(p,w,g):   # tridente
    m=p.taper([(138,160),(138,14)],(6,6)); p.vol(m,GO,2); [p.vol(p.taper([(133,y),(143,y)],(5,5)),CORA,1) for y in(140,92,40)]
    for f in(-1,1): q=p.taper([(138,18),(138+f*20,10),(138+f*22,-20)],(7,7,6)); p.vol(q,GO,2); q=p.poly([(138+f*22-7,-16,c),(138+f*22+7,-16,c),(138+f*24,-46,c)]); p.vol(q,GO,1)
    m=p.taper([(138,18),(138,-26)],(7,7)); p.vol(m,GO,1); q=p.poly([(128,-22,c),(148,-22,c),(138,-64,c)]); p.vol(q,GO,2); q=p.disc(138,14,7); p.vol(q,PER,2)
@pieza('coral','emblema')
def _(p,w,g):   # arrecife con burbujas y caballitos
    for f in(-1,1):
        G=g2(f)
        for P,ww,P2 in(([(40,150),(20,90),(-6,40),(-10,-10),(6,-52)],(22,18,14,12,6),CORA),([(6,60),(-34,40),(-52,4),(-50,-32)],(14,12,10,5),CORA),([(-2,20),(24,-10),(30,-50),(20,-78)],(12,11,9,4),CORA),([(20,96),(-24,96),(-58,76),(-72,46)],(14,13,11,6),('#e4b8ff','#a85ad8','#74349c','#381450')),([(-52,8),(-72,-6),(-78,-26)],(8,7,3),CORA),([(30,-46),(46,-66),(44,-88)],(8,7,3),CORA)): q=p.taper(G(P),ww); p.vol(q,P2,3)
        x,y=G([(-56,120)])[0]; m=p.disc(x,y,26,20); p.vol(m,('#fff0b0','#ffd06a','#d8982a','#7a4e10'),3); [p.put(p.line([(x,y+16),(x+math.cos(math.radians(a))*25,y+math.sin(math.radians(a))*20)]),'#b8781c',m) for a in(-150,-120,-90,-60,-30)]
    for x,y,r in((60,-96,9),(104,-110,6),(84,-70,12),(-20,-70,8),(184,-74,10),(150,-104,5)): y+=math.sin(w+x)*3; q=p.disc(x,y,r); p.part(q,'#a8ecff','#3a8ab4'); p.put(ero(q,2),'#d8f8ff'); p.put(p.disc(x-r*.3,y-r*.3,r*.26),'#ffffff')
# ================= CIRCA, circo
FRA=('#ff8a72','#d42a38','#981a2a','#500a16')
ficha('circa',pelo=CAS,ojos=OJ('#ff5a3a','#ffe8a8','#7a1404'),fleco='rizado',atras='rizos',manga=('larga',FRA,GO,BLA),brazo='cadera',boca='sonrisa',ang=2.2)
pzs('circa',piernas=lambda p,w,g:piernas(p,'mallas',NE,'botalta',NE,suela=GO))
@pieza('circa','falda')
def _(p,w,g): [p.vol(p.poly(g2(f)([(66,104,c),(56,106),(44,134,c),(54,138,c),(66,122)])),FRA,2) for f in(-1,1)]; falda(p,'short',NE,w,y=108)
@pieza('circa','torso')
def _(p,w,g): torso(p,FRA); q=p.poly([(72,91,c),(88,91,c),(86,112,c),(74,112,c)]); p.vol(q,BLA,1); [p.vol(p.taper([(66,y),(94,y)],(2.4,2.4)),GO,1) for y in(98,104)]; cinto(p,GO,111.5,None,3); moño(p,80,93,1,RJ,0)
pzs('circa',frente=lambda p,w,g:[hombrera(p,GO,f,'fleco',50,95,1.05) for f in(-1,1)])
@pieza('circa','tocado')
def _(p,w,g):   # sombrero de copa
    with p.tf((82,34),8): m=p.poly([(44,33,c),(56,25),(82,24),(110,25),(122,33,c),(108,39),(82,41),(56,39)]); p.vol(m,FRA,2); m=p.poly([(60,29,c),(56,-16,c),(108,-16,c),(104,29,c),(82,32)]); p.vol(m,FRA,4); q=p.disc(82,-16,26,6); p.vol(q,FRA,1); q=p.taper([(60,23),(82,27),(104,23)],(8,8,8)); p.vol(q,GO,2); estrella(p,82,6,12,GO)
@pieza('circa','arma')
def _(p,w,g):   # latigo
    q=p.taper([(138,128),(138,92)],(8,8)); p.vol(q,BR,2); [p.vol(p.taper([(133,y),(143,y)],(5,5)),GO,1) for y in(128,92)]; s=math.sin(w)*4; m=p.taper([(138,90),(146,50),(176,20+s),(186,-20),(158,-46),(128,-30+s),(136,-4),(160,-8)],(7,6.4,6,5.4,5,4,3,1)); p.vol(m,('#c87a4a','#8a4424','#5a2612','#2c1006'),1)
@pieza('circa','emblema')
def _(p,w,g):   # carpa y aro de fuego
    for i in range(9): x0=-70+i*300/9; x1=x0+300/9; m=p.poly([(80+(x0-80)*.16,-86,c),(80+(x1-80)*.16,-86,c),(x1,40),(x1,146,c),(x0,146,c),(x0,40)]); p.vol(m,FRA if i%2==0 else CR,3)
    for i in range(9): x=-70+(i+.5)*300/9; q=p.disc(x,42,17,13); p.vol(q,CR if i%2==0 else FRA,2)
    q=p.poly([(66,-80,c),(94,-80,c),(88,-96,c),(72,-96,c)]); p.vol(q,GO,2); q=p.taper([(80,-94),(80,-120)],(4,4)); p.vol(q,GO,1); s=math.sin(w)*3; q=p.poly([(82,-120,c),(118,-112+s,c),(82,-102,c)]); p.vol(q,RJ,1)
    R=74; cx,cy=80,36
    for i in range(26): t=i*TAU/26; k=(i*7%5)*3+math.sin(w*3+i)*3; q=p.taper([(cx+math.cos(t)*(R-4),cy+math.sin(t)*(R-4)),(cx+math.cos(t+.05)*(R+12),cy+math.sin(t+.05)*(R+12)),(cx+math.cos(t+.12)*(R+20+k),cy+math.sin(t+.12)*(R+20+k)-4)],(15,11,1)); p.part(q,'#ff8a1a','#a02a06'); p.put(p.taper([(cx+math.cos(t)*R,cy+math.sin(t)*R),(cx+math.cos(t+.08)*(R+12),cy+math.sin(t+.08)*(R+12))],(8,2)),'#ffe45a')
    a=p.disc(cx,cy,R+4)&~p.disc(cx,cy,R-6); p.vol(a,GO,2)
if __name__=='__main__':
    L=list(H)[SSR0:]; hoja_fotos(sys.argv[1].split(',') if len(sys.argv)>1 else L,'/tmp/v/g.png',int(sys.argv[2]) if len(sys.argv)>2 else 4,int(sys.argv[3]) if len(sys.argv)>3 else 1,w=.6)
