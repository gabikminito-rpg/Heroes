# Las SR y las R
from g_ssr import *
SR0=len(H)
# ================= YUZU, gamer gatuna
TEL=('#a0f4ec','#38bcc0','#208490','#0c424c')
ficha('yuzu',pelo=TEL,ojos=OJ('#2ae8d0','#e4fffa','#0a6a62'),fleco='recto',nuca='bob',manga=('larga',CHN,TEL),brazo='pecho',brazo_z='frente',boca='sonrisa')
pzs('yuzu',piernas=lambda p,w,g:piernas(p,'mallas',NE,'tenis',CHN,suela=TEL),falda=lambda p,w,g:falda(p,'plisada',CHN,w,TEL))
def huellita(p,x,y,k,col): p.put(p.disc(x,y+k*.3,k*.62,k*.52),col); [p.put(p.disc(x+a*k,y+b*k,k*.26,k*.32),col) for a,b in((-.72,-.2),(-.26,-.68),(.26,-.68),(.72,-.2))]
@pieza('yuzu','torso')
def _(p,w,g): torso(p,CHN); huellita(p,80,102,5,TEL[1]); [p.vol(p.taper([(X,93),(X,103)],(2,2)),BLA,1) for X in(73,87)]
def control(p,x,y,k,pal=CHN,lz=TEL):
    with p.tf((0,0),0,(x,y),k):
        m=p.poly([(-30,-14),(-14,-17),(14,-17),(30,-14),(38,8),(34,22),(24,20),(14,9),(-14,9),(-24,20),(-34,22),(-38,8)]); p.vol(m,pal,max(1,round(k*2)))
        q=p.poly([(-23,-9,c),(-18,-9,c),(-18,-4,c),(-13,-4,c),(-13,1,c),(-18,1,c),(-18,6,c),(-23,6,c),(-23,1,c),(-28,1,c),(-28,-4,c),(-23,-4,c)]); p.vol(q,BLA,1); [p.vol(p.disc(20+a*6,-1.5+b*6,3),R4(cc),1) for a,b,cc in((0,-1,'#ffd23a'),(1,0,'#ff4a5a'),(0,1,'#4ad070'),(-1,0,'#4a9aff'))]; [p.vol(p.disc(f*8.6,5,4.6),NE,1) for f in(-1,1)]; q=p.caja(-5,-11,5,-7); p.put(q,lz[1])
pzs('yuzu',mano2=lambda p,w,g:(control(p,58,116,.5),mano(p,66,119,SK1,5.6)))
@pieza('yuzu','tocado')
def _(p,w,g):   # gorro con orejas y audifonos
    for f in(-1,1): m=p.poly(gc(f)([(54,28,c),(50,-6,c),(78,12,c)])); p.vol(m,CHN,3); p.put(p.poly(gc(f)([(57,20,c),(54,3,c),(68,12,c)])),TEL[1])
    m=p.poly([(52,40,c),(52,24),(64,10),(82,6),(100,10),(112,24),(113,40,c),(98,33),(82,30.6),(66,33)]); p.vol(m,CHN,4); q=p.taper([(53,38),(66,31.6),(82,29),(98,31.6),(112,38)],(6,)*5); p.vol(q,TEL,1); huellita(p,82,19,5,TEL[1])
@pieza('yuzu','arma')
def _(p,w,g):   # espada pixelada de videojuego
    u=5; pz=[(0,k) for k in range(-3,3)]
    def b(i,j,P2): q=p.caja(138+i*u-u/2,111+j*u-u/2,138+i*u+u/2,111+j*u+u/2); return q
    al=np.zeros_like(p.a); mg=np.zeros_like(p.a); fi=np.zeros_like(p.a)
    for j in range(-1,5): mg|=b(0,j,0)
    for i in range(-3,4): fi|=b(i,-3,0)|b(i,-2,0)
    fi|=b(-4,-4,0)|b(4,-4,0)|b(0,5,0)
    for j in range(-27,-3):
        r=1 if j<-24 else 2
        if j==-27: r=0
        for i in range(-r,r+1): al|=b(i,j,0)
    p.vol(al,TEL,3); p.put(p.caja(136,-20,140,94)&ero(al,1),'#ffffff'); p.vol(mg,CHN,1); p.vol(fi,GO,2); q=b(0,-3,0)|b(0,-2,0); p.vol(q,RJ,1)
pzs('yuzu',emblema=lambda p,w,g:(control(p,80,20,3.6),[ (p.vol(p.caja(x-7,y-7+math.sin(w+x)*3,x+7,y+7+math.sin(w+x)*3),R4(cc),2)) for x,y,cc in((-30,-74,'#ff4a9a'),(190,-74,'#ffd23a'),(20,-98,'#4ad070'),(140,-98,'#4a9aff'))]))
# ================= TAMA, tormenta de te
ficha('tama',pelo=LL,ojos=OJ('#a05aff','#f0e0ff','#3a0e7a'),fleco='recto',nuca='bobp',manga=('larga',BRU,MO2),brazo='lado',boca='sonrisa')
pzs('tama',piernas=lambda p,w,g:piernas(p,'mallas',NE,'botin',BRU,suela=MO2),falda=lambda p,w,g:falda(p,'plisada',MO2,w,BLA),tocado=lambda p,w,g:(chongos(p,LL,55,15,14,MO2),rayo(p,[(86,12),(77,22),(86,24),(78,35)],5),))
@pieza('tama','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.poly(g2(f)([(74,91,c),(58,91,c),(58,112,c),(70,112,c),(72,101)])),BRU,2) for f in(-1,1)]; rayo(p,[(82,94),(77,101),(82,102),(78,109)],3); cinto(p,MO2,112,AG,3)
def taza(p,x,y,k,pal,liq,w=0,asa=1,plato=1,vapor=1):
    with p.tf((0,0),0,(x,y),k):
        if plato: q=p.disc(0,22,30,6); p.vol(q,pal,1)
        a=p.disc(asa*23,2,10,10)&~p.disc(asa*23,2,5.4,5.4); p.vol(a,pal,1); m=p.poly([(-22,-12,c),(22,-12,c),(20,8),(10,21,c),(-10,21,c),(-20,8)]); p.vol(m,pal,max(1,round(k*2.4))); q=p.disc(0,-12,22,5.6); p.vol(q,pal,1); q=p.disc(0,-11.6,18.6,4); p.put(q,liq[1]); p.put(q&~sh(q,0,-1),liq[0])
        if vapor:
            for d in(-9,1,11): s=math.sin(w*2+d)*2; p.put(p.taper([(d,-20),(d+3+s,-28),(d-2-s,-36),(d+2,-44)],(1,3,3,.6)),'#ffffff')
@pieza('tama','mano2')
def _(p,w,g): taza(p,18,96,.72,BLA,MO2,w,-1,1); rayo(p,[(10,72),(18,64),(12,60),(22,48)],2.4)
@pieza('tama','arma')
def _(p,w,g):   # cuchara pararrayos
    m=p.taper([(138,152),(138,34)],(5,6)); p.vol(m,AG,1); m=p.disc(138,8,20,27); p.vol(m,AG,3); q=p.disc(138,8,14,20); p.vol(q,('#d8d0f0','#9a8ac8','#6a5a98','#3a2c5e'),2); q=p.poly([(143,-14,c),(127,10,c),(137,10,c),(131,30,c),(150,3,c),(140,3,c),(149,-14,c)]); p.part(q,RAY[1],RAY[3]); [rayo(p,P,3) for P in([(160,2),(170,-8),(164,-14),(178,-26)],[(118,0),(110,-12),(118,-18),(108,-32)])]
@pieza('tama','emblema')
def _(p,w,g):   # taza gigante con nube de tormenta
    al=np.zeros_like(p.a)
    for x,y,r in((-20,-56,30),(20,-76,34),(70,-88,38),(120,-78,34),(164,-60,32),(196,-44,20),(-50,-44,18),(80,-60,40)): al|=p.disc(x,y,r)
    al&=p.yy<-30; 
    for P in([(10,-34),(-10,-4),(12,0),(-8,34)],[(150,-34),(172,-6),(150,0),(174,30)],[(80,-34),(64,-14),(86,-10),(70,14)]): rayo(p,P,9)
    p.vol(al,('#c8b8f0','#8a74c8','#5a4694','#2a1c54'),5); taza(p,80,72,3.4,BLA,('#ffd89a','#d8923a','#9a5e1a','#5a320a'),w,1,1,0); q=p.poly([(88,48,c),(62,84,c),(78,84,c),(70,116,c),(102,74,c),(84,74,c),(98,48,c)]); p.vol(q,MO2,2)
# ================= MIKA, estrella
MKP=('#ffc890','#ff8a34','#cc5a14','#6c2806'); SUD=('#a4e8a0','#4cae5a','#2c7a40','#12401e')
ficha('mika',pelo=MKP,ojos=OJ('#2ab85a','#dcffd8','#0a4a1e'),fleco='ladod',nuca='bob',manga=('larga',SUD,None),brazo='cadera',boca='sonrisa')
pzs('mika',piernas=lambda p,w,g:piernas(p,'pantalon',JE,'tenis',BLA,suela=NJ),falda=lambda p,w,g:falda(p,'tubo',SUD,w))
@pieza('mika','torso')
def _(p,w,g): torso(p,SUD); m=p.taper([(62,92),(70,96),(80,98),(90,96),(98,92)],(7,8,9,8,7)); p.vol(m,SUD,2); m=p.taper([(94,92),(80,103),(62,114)],(5,5,5)); p.vol(m,BR,1); estrella(p,84,107,6,IMP)
@pieza('mika','frente')
def _(p,w,g): m=p.poly([(48,112,c),(68,112,c),(67,130,c),(49,130,c)]); p.vol(m,BR,2); q=p.poly([(47,111,c),(69,111,c),(67,120),(49,120)]); p.vol(q,BR,1); estrella(p,58,119,4,IMP)
pzs('mika',tocado=lambda p,w,g:(estrella(p,102,28,12,IMP,.5),estrella(p,66,26,7,IMP,.5),))
@pieza('mika','arma')
def _(p,w,g):   # estrella gigante arrojadiza en baston
    m=p.taper([(138,152),(138,44)],(6,6)); p.vol(m,BR,1); q=p.taper([(133,48),(143,48)],(6,6)); p.vol(q,SUD,1)
    with p.tf((138,10),math.sin(w)*6): estrella(p,138,10,40,IMP,.52); estrella(p,138,10,22,('#ffffff','#fff2a0','#ffd23a','#a06a0a'),.52,5,0,None)
    s=math.sin(w*2)*3
    for k,cc in enumerate((RJ,NJ,IMP)): q=p.taper([(142,46),(156+k*2,58+k*5),(150+k*4+s,74+k*7)],(5,6,1)); p.vol(q,cc,1)
@pieza('mika','emblema')
def _(p,w,g):   # estrella fugaz gigante con arcoiris
    for k,cc in enumerate(('#ff5a6a','#ff9a2a','#ffe04a','#5ad86a','#4ab0ff','#9a6aff')):
        P=[(96,-6),(150,20+k*2),(196,64+k*7),(214+k*2-12,140)]; q=p.taper([(a-k*9,b+k*8) for a,b in P],(12,)*4); p.part(q,cc)
    estrella(p,64,10,96,('#fffbd0','#ffd83a','#e8a01a','#7a500a'),.5); estrella(p,64,10,62,('#ffffff','#fff0a0','#ffd83a','#e8a01a'),.5,5,0,None); [estrella(p,x,y+math.sin(w+x)*3,r,IMP,.46) for x,y,r in((-42,-50,14),(170,-60,16),(-40,90,11),(140,-98,10))]
# ================= VALERIA, bombera
BOM=('#6a78a8','#333f6a','#1e2746','#0c1020'); FIB=('#fbff9a','#e4ec3a','#a8b01a','#4e5408')
ficha('brasa',pelo=PN,ojos=OJ('#ff7a1a','#ffeaa8','#7a2204'),fleco='picos',nuca='bobr',manga=('larga',BOM,FIB,NE),brazo='cadera',boca='dientes',pest=0,ang=2.3)
pzs('brasa',piernas=lambda p,w,g:(piernas(p,'pantalon',BOM,'bota',NE,suela=FIB),[p.vol(p.taper([(x-9,125),(x+9,125)],(3.6,3.6)),FIB,1) for x in(66,94)]))
@pieza('brasa','falda')
def _(p,w,g): m=p.poly([(60,104,c),(100,104,c),(104,120,c),(56,120,c)]); p.vol(m,BOM,2); q=p.poly([(56,113,c),(104,113,c),(104,117.6,c),(56,117.6,c)]); p.put(q&m,FIB[1])
@pieza('brasa','torso')
def _(p,w,g): m=torso(p,BOM); q=p.poly([(56,99,c),(104,99,c),(104,104,c),(56,104,c)]); p.put(q&ero(m,1),FIB[1]); p.put(p.poly([(56,101,c),(104,101,c),(104,102,c),(56,102,c)])&ero(m,1),'#ffffff'); p.ln([(80,92),(80,111)],BOM[3]); cuello(p,'alto',BOM); cinto(p,NE,111,GO,3.6)
@pieza('brasa','tocado')
def _(p,w,g):   # casco de bombera
    m=p.poly([(40,40,c),(48,33),(82,31),(116,33),(130,46,c),(108,40),(82,37),(58,40)]); p.vol(m,RJ,2); m=p.poly([(54,34,c),(56,12),(70,0),(84,-3),(98,1),(110,14),(111,34,c),(82,32)]); p.vol(m,RJ,4); [p.vol(p.taper(P,(4,5,4)),RJ,1) for P in([(83,32),(84,14),(84,-4)],)]; m=p.poly([(72,31,c),(70,10),(82,3,c),(94,10),(92,31,c),(82,36)]); p.vol(m,GO,2); q=p.taper([(82,30),(78,22),(83,11)],(9,8,1)); p.part(q,'#ff7a1a','#7a2204'); p.put(p.taper([(82,29),(82,20)],(4,1)),'#ffe45a')
@pieza('brasa','arma')
def _(p,w,g):   # hacha gigante
    m=p.taper([(138,158),(138,-6)],(8,8)); p.vol(m,WD,2); [p.vol(p.taper([(132,y),(144,y)],(6,6)),NE,1) for y in(150,104,124)]
    m=p.poly([(130,2,c),(146,2,c),(170,-14),(182,-26,c),(188,10),(182,46,c),(168,34),(146,24,c),(130,24,c)]); p.vol(m,RJ,3); q=p.poly([(174,-20),(182,-26,c),(188,10),(182,46,c),(174,40),(179,10)]); p.vol(q,AG,1); q=p.poly([(132,4,c),(118,12,c),(112,13,c),(118,16,c),(132,22,c)]); p.vol(q,AG,1); q=p.disc(138,13,5); p.vol(q,GO,1)
@pieza('brasa','emblema')
def _(p,w,g):   # llamarada con escalera y mangueras
    for i,(x,h_,r) in enumerate(((-44,110,30),(0,160,40),(44,200,44),(84,236,46),(124,200,44),(166,164,40),(206,112,30))):
        s=math.sin(w*2+i)*5; q=p.taper([(x,146),(x-6,146-h_*.4),(x+8+s,146-h_*.75),(x+s*1.6,146-h_)],(r*1.6,r*1.5,r*.8,1)); p.vol(q,('#ffb04a','#ff6a1a','#d03a0a','#6a1604'),4)
    for i,(x,h_,r) in enumerate(((-20,80,22),(24,120,28),(64,150,32),(104,150,32),(144,116,28),(186,80,22))):
        s=math.sin(w*2+i+1)*4; q=p.taper([(x,146),(x+4,146-h_*.5),(x-4+s,146-h_)],(r*1.6,r*1.2,1)); p.put(q,'#ffd23a'); q=p.taper([(x,146),(x+3,146-h_*.36),(x-2+s*.6,146-h_*.62)],(r,r*.7,1)); p.put(q,'#fff6b0')
    with p.tf((80,130),24):
        for f in(-1,1): q=p.taper([(80+f*17,150),(80+f*17,-116)],(8,8)); p.vol(q,AG,2)
        for y in range(-104,146,24): q=p.taper([(63,y),(97,y)],(6,6)); p.vol(q,AG,1)
# ================= FLORA, jardinera
PAJ=('#ffe8a0','#e0b85a','#a8802e','#5c4212')
ficha('flora',pelo=CAO2,ojos=OJ('#5ad84a','#ecffd8','#1a5a12'),fleco='recto',atras=None,manga=('globo',VO,None),brazo='lado',boca='sonrisa')
def trenzas(p,pal,laz,P0=((50,76),(38,92),(40,110),(34,124)),r=9.4):
    for f in(-1,1):
        P=p.cur(g2(f)(list(P0))); n=max(1,len(P)//6)
        for i in range(0,len(P),n): m=p.disc(P[i][0],P[i][1],r-i/len(P)*3,r*.84-i/len(P)*2); p.vol(m,pal,1)
        x,y=P[-1]; mech(p,[(x,y+2),(x,y+15)],(9,.5),pal,0); q=p.taper([(x-5,y),(x+5,y)],(5,5)); p.vol(q,laz,1)
pzs('flora',detras2=lambda p,w,g:trenzas(p,CAO2,VO),piernas=lambda p,w,g:piernas(p,'medias',BLA,'bota',BR))
@pieza('flora','falda')
def _(p,w,g): falda(p,'larga',VO,w,BLA); m=p.poly([(66,107,c),(94,107,c),(102,134),(80,139),(58,134)]); p.vol(m,BLA,2); flor(p,80,124,7,IMP); [flor(p,x,y,3.4,RS) for x,y in((68,130),(92,130))]
@pieza('flora','torso')
def _(p,w,g): torso(p,VO); m=p.poly([(70,93,c),(90,93,c),(91,111,c),(69,111,c)]); p.vol(m,BLA,1); cuello(p,'redondo',BLA); cinto(p,BLA,111,None,3); flor(p,80,101,4,RS)
def somb_paja(p,cinta,k=1.,pal=PAJ):
    m=p.poly([(28,37,c),(42,24),(82,20),(122,23),(136,35,c),(118,42),(82,43),(46,43)]); p.vol(m,pal,3); [p.put(p.line(P),pal[2],m) for P in([(34,35),(58,30),(82,28),(110,30),(130,34)],[(40,39),(82,37),(124,39)])]; m=p.poly([(56,31,c),(58,10),(70,-1),(82,-3),(96,0),(106,11),(108,30,c),(82,35)]); p.vol(m,pal,4); [p.put(p.line([(58,y),(82,y-4),(106,y)]),pal[2],m) for y in(8,15)]; q=p.taper([(57,26),(82,31),(107,25)],(8,8.4,8)); p.vol(q,cinta,1)
pzs('flora',tocado=lambda p,w,g:(somb_paja(p,VO),flor(p,62,26,9,RS),flor(p,74,30,6,IMP),hoja(p,54,30,11,200)))
@pieza('flora','mano2')
def _(p,w,g):   # regadera
    m=p.poly([(6,92,c),(34,92,c),(37,122,c),(3,122,c)]); p.vol(m,('#d0ecff','#5ab0f0','#2e78c0','#103a6e'),2); q=p.taper([(4,116),(-12,100),(-20,86)],(6,5,5)); p.vol(q,('#d0ecff','#5ab0f0','#2e78c0','#103a6e'),1); q=p.poly([(-30,86,c),(-14,78,c),(-12,84,c),(-28,92,c)]); p.vol(q,('#d0ecff','#5ab0f0','#2e78c0','#103a6e'),1); a=p.disc(20,90,15,12)&~p.disc(20,90,10.4,8)&(p.yy<92); p.vol(a,('#d0ecff','#5ab0f0','#2e78c0','#103a6e'),1); mano(p,22,80,SK1,5.6); flor(p,20,108,6,BLA)
pzs('flora',brazo=([(56,99),(41,96),(30,88)],(24,82)))
@pieza('flora','arma')
def _(p,w,g):   # pala gigante florida
    m=p.taper([(138,20),(138,160)],(7,7)); p.vol(m,WD,2); 
    m=p.poly([(122,-10,c),(154,-10,c),(156,-42),(138,-74,c),(120,-42)]); p.vol(m,AG,3); p.put(p.line([(138,-60),(138,-14)]),AG[3],m); q=p.poly([(131,-12,c),(145,-12,c),(143,22,c),(133,22,c)]); p.vol(q,AG,1); q=p.taper([(133,40),(145,64),(132,92),(144,130)],(3,3.4,3.4,3)); p.vol(q,VO,1); [flor(p,x,y,r,P2) for x,y,r,P2 in((144,62,7,RS),(132,92,6,IMP))]; hoja(p,133,42,12,-150); q=p.poly([(126,-44),(134,-60),(142,-52),(150,-46),(148,-34),(136,-38),(127,-32)]); p.vol(q,BR,1)
@pieza('flora','emblema')
def _(p,w,g):   # flores gigantes
    for x0,x,y,r,P2,cn in((20,-26,-20,48,RS,GO),(140,186,-20,48,('#c8d8ff','#6a8af0','#3a56b8','#162a6a'),GO),(80,80,-66,56,IMP,('#c88a5a','#8a5228','#5e3414','#301a08')),(40,-44,72,36,('#ffffff','#fff0f4','#e0c0d0','#8a6a7a'),GO),(120,206,72,36,('#ffffff','#fff0f4','#e0c0d0','#8a6a7a'),GO)):
        q=p.taper([(x0,146),((x0+x)/2,(146+y)/2+10),(x,y)],(10,9,8)); p.vol(q,VO,2); hoja(p,(x0+x)/2,(146+y)/2+20,34,-150 if x<80 else -30)
        flor(p,x,y+math.sin(w+x)*2,r,P2,8 if r>40 else 6,cn)
# ================= LOLA, payasita
ficha('confeti',pelo=MKP,ojos=OJ('#c05aff','#fbe4ff','#4a0a7a'),fleco='rizado',nuca='bobr',manga=('globo',RJ,BLA,None),mangaf=('globo',IMP,BLA,None),brazo='lado',boca='sonrisa')
pzs('confeti',piernas=lambda p,w,g:piernas(p,'bombacho',IMP,'zapato',MO2,x2=(66,94)))
@pieza('confeti','falda')
def _(p,w,g):
    m=p.poly([(61,105,c),(80,105,c),(80,128,c),(56,130),(50,118)]); p.vol(m,RJ,2); m=p.poly([(99,105,c),(80,105,c),(80,128,c),(104,130),(110,118)]); p.vol(m,IMP,2); [p.vol(p.disc(x,y,3),P2,1) for x,y,P2 in((64,118,IMP),(95,119,RJ))]
@pieza('confeti','torso')
def _(p,w,g): m=torso(p,RJ); p.put(m&(p.xx>80),IMP[1]); p.put(m&(p.xx>80)&~sh(m,-2,-1),IMP[2]); [p.vol(p.disc(80,y,3.4),MO2,1) for y in(101,109)]
@pieza('confeti','frente')
def _(p,w,g):
    al=np.zeros_like(p.a)
    for i in range(8): t=i/7; al|=p.disc(56+t*48,92+math.sin(t*math.pi)*7,7.6)
    p.vol(al,BLA,2); [p.put(p.line([(60+k*7,90),(59+k*7,98)]),BLA[3],al) for k in range(7)]
@pieza('confeti','tocado')
def _(p,w,g):
    al=p.disc(48,30,15)|p.disc(40,24,10)|p.disc(44,40,10)|p.disc(56,22,10); p.vol(al,MKP,3); al=p.disc(116,30,15)|p.disc(124,24,10)|p.disc(120,40,10)|p.disc(108,22,10); p.vol(al,MKP,3)
    m=p.poly([(60,30,c),(66,0),(84,-38,c),(98,-2),(104,28,c),(82,32)]); p.vol(m,MO2,4); q=p.taper([(60,28),(82,32),(104,27)],(8,8.4,8)); p.vol(q,IMP,1); [p.vol(p.disc(x,y,4),P2,1) for x,y,P2 in((76,8,IMP),(90,14,RJ),(84,-12,BLA))]; q=p.disc(84,-40,8); p.vol(q,IMP,2)
pzs('confeti',cara1=lambda p,w,g:(p.vol(p.disc(80.6,69,4,3.6),RJ,1),[p.put(p.poly([(x,54,c),(x-2.6,49,c),(x+2.6,49,c)]),'#ff4a9a',p.fc) for x in()]))
def globo(p,x,y,r,pal,x1,y1):
    p.put(p.line([(x,y+r),((x+x1)/2+3,(y+y1)/2),(x1,y1)]),'#ffffff'); m=p.disc(x,y,r,r*1.12); m|=p.poly([(x-3,y+r*1.05,c),(x+3,y+r*1.05,c),(x+4,y+r*1.28,c),(x-4,y+r*1.28,c)]); p.vol(m,pal,max(1,round(r/8))); p.put(p.taper([(x-r*.5,y-r*.2),(x-r*.3,y-r*.6)],(r*.24,r*.16)),'#ffffff')
@pieza('confeti','mano2')
def _(p,w,g):   # pelotas de malabar
    for i,P2 in enumerate((RJ,IMP,('#d0ecff','#5ab0f0','#2e78c0','#103a6e'))): t=w+i*TAU/3; q=p.disc(16+math.cos(t)*14,80+math.sin(t)*16,7); p.vol(q,P2,1); p.put(p.disc(14+math.cos(t)*14,78+math.sin(t)*16,1.6),'#ffffff')
@pieza('confeti','arma')
def _(p,w,g):   # martillo de juguete gigante
    m=p.taper([(138,156),(138,20)],(8,8)); p.vol(m,('#ffffff','#ff5aa8','#c8307a','#661038'),2); [p.put(p.poly([(130,y,c),(146,y-8,c),(146,y-2,c),(130,y+6,c)]),'#ffffff',ero(m,1) if 0 else m) for y in range(34,154,16)]
    m=p.poly([(100,-24,c),(176,-24,c),(176,22,c),(100,22,c)]); p.vol(m,IMP,4); [p.vol(p.poly([(x,-28,c),(x+12,-28,c),(x+12,26,c),(x,26,c)]),RJ,2) for x in(94,170)]; [p.put(p.line([(x,-22),(x,20)]),IMP[3],m) for x in(116,126,150,160)]; estrella(p,138,-1,14,MO2)
@pieza('confeti','emblema')
def _(p,w,g):   # globos gigantes
    for x,y,r,P2 in((-34,-24,34,RJ),(194,-24,34,('#d0ecff','#5ab0f0','#2e78c0','#103a6e')),(10,-70,36,IMP),(150,-70,36,SUD),(80,-92,40,MO2),(-50,50,28,ROS),(210,50,28,NJ)): globo(p,x,y+math.sin(w+x)*3,r,P2,80,140)
    rr=np.random.RandomState(5)
    for _ in range(26): x,y=rr.randint(-60,220),rr.randint(-110,120); p.put(p.caja(x,y,x+4,y+3),SAL[rr.randint(0,6)])
# ================= SOFIA, florista de girasoles
GIR=('#fff2a0','#ffc81a','#e08a0a','#7a4404'); CEN=('#b87a4a','#7a4824','#4e2a12','#281406'); VMN=('#dcfff0','#92e0c0','#58b094','#205c4c')
def girasol(p,x,y,r,rot=0,ol=OL):
    al=np.zeros_like(p.a); D=[]; n=12 if r>12 else 9
    for j in(1,0):
        for i in range(n):
            a=rot+i*360/n+(j*180/n)
            with p.tf((x,y),a): D.append((p.poly([(x-r*.19,y-r*.42),(x,y-r,c),(x+r*.19,y-r*.42)]),j))
    for d,j in D: al|=d
    p.part(al,GIR[1],ol)
    for d,j in D: p.put(d&~ero(d,1),GIR[2]); 
    q=p.disc(x,y,r*.46); p.vol(q,CEN,max(1,round(r/12))); 
    if r>16: [p.put(p.disc(x+math.cos(k*2.4)*r*.055*math.sqrt(k)*1.4,y+math.sin(k*2.4)*r*.055*math.sqrt(k)*1.4,max(1,r*.035)),CEN[0] if k%2 else CEN[3]) for k in range(26)]
ficha('girasol',pelo=CAO2,ojos=OJ('#ffc21a','#fffbd0','#7a4a04'),fleco='recto',atras='ondas',manga=('globo',VMN,None),brazo='lado',boca='sonrisa')
pzs('girasol',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',BR))
@pieza('girasol','falda')
def _(p,w,g): falda(p,'larga',VMN,w,BLA); m=p.poly([(68,107,c),(92,107,c),(100,134),(80,139),(60,134)]); p.vol(m,BLA,2); girasol(p,80,124,8)
@pieza('girasol','torso')
def _(p,w,g): torso(p,VMN); m=p.poly([(70,93,c),(90,93,c),(91,111,c),(69,111,c)]); p.vol(m,BLA,1); cuello(p,'redondo',BLA); cinto(p,BLA,111,None,3); moño(p,80,99,.8,GIR,1)
pzs('girasol',tocado=lambda p,w,g:(p.vol(p.taper([(56,38),(68,30),(82,28),(96,30),(108,38)],(5,)*5),VMN,1),girasol(p,104,30,16),girasol(p,62,30,10)))
@pieza('girasol','mano2')
def _(p,w,g):   # ramo
    m=p.poly([(4,86,c),(40,86,c),(28,126,c),(16,126,c)]); p.vol(m,('#ffffff','#f4e4c8','#d0b48a','#8a6a42'),2); [hoja(p,20,90,24,a) for a in(-160,-120,-60,-20)]; [girasol(p,x,y+math.sin(w+x),r) for x,y,r in((6,76,13),(34,76,13),(20,64,14))]; q=p.taper([(12,112),(32,112)],(5,5)); p.vol(q,GIR,1); mano(p,22,112,SK1,6)
@pieza('girasol','arma')
def _(p,w,g): m=p.taper([(138,156),(141,90),(138,20)],(7,7,8)); p.vol(m,VO,2); hoja(p,140,84,26,-20); hoja(p,139,66,24,-160); hoja(p,138,120,20,-150); girasol(p,138,6,42,math.sin(w)*6)
pzs('girasol',emblema=lambda p,w,g:([(p.vol(p.taper([(80+(x-80)*.4,146),((80+x)/2,60),(x,y)],(9,8,7)),VO,2),hoja(p,(x+80)/2,80,30,-150 if x<80 else -30),girasol(p,x,y,r,math.sin(w+x)*4)) for x,y,r in((-40,30,52),(200,30,52),(6,-56,56),(154,-56,56))],girasol(p,80,-30,86,math.sin(w)*3)))
# ================= LUCIA, enfermera
ficha('curita',pelo=CAO2,ojos=OJ('#ff5a6a','#ffe4e4','#7a0c1a'),fleco='recto',atras='cola',manga=('corta',BLA,RJ),brazo='lado',boca='sonrisa')
pzs('curita',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',RJ),falda=lambda p,w,g:falda(p,'plisada',BLA,w,RJ))
@pieza('curita','torso')
def _(p,w,g): torso(p,BLA); cuello(p,'camisa',RJ); botones(p,((80,101),(80,107)),RJ,1.6); cinto(p,RJ,111.6,None,3); cruz(p,90,102,3,RJ[1])
@pieza('curita','tocado')
def _(p,w,g):   # cofia
    m=p.poly([(56,33,c),(54,12,c),(66,4),(82,1),(98,4),(110,12,c),(108,33,c),(82,28)]); p.vol(m,BLA,3); q=p.taper([(56,30),(82,25),(108,30)],(3,3,3)); p.put(q,RJ[1],ero(m,1)); q=p.caja(78,7,86,23)|p.caja(74,11,90,19); p.vol(q,RJ,1)
@pieza('curita','mano2')
def _(p,w,g):   # botiquin
    q=p.disc(20,94,11,9)&~p.disc(20,94,7,5.4)&(p.yy<95); p.vol(q,NE,1); m=p.poly([(-6,94,c),(46,94,c),(48,126,c),(-8,126,c)]); p.vol(m,RJ,3); q=p.disc(20,110,11.6); p.vol(q,BLA,1); cruz(p,20,110,8,RJ[1]); [p.vol(p.caja(x,99,x+6,104),GO,1) for x in(-2,36)]; mano(p,22,88,SK1,5.6)
pzs('curita',brazo=([(56,99),(41,96),(30,92)],(24,88)))
def curita_(p,x,y,k,rot):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot): m=p.poly([(-24,-9),(-30,0),(-24,9),(24,9),(30,0),(24,-9)]); p.vol(m,('#ffe8d0','#f6c49a','#d09664','#8a5630'),max(1,round(k))); q=p.poly([(-9,-9,c),(9,-9,c),(9,9,c),(-9,9,c)]); p.vol(q,('#fff4e4','#fadcbc','#deb488','#8a5630'),1); [p.put(p.disc(a,b,1.2),'#b87a4a') for a,b in((-18,-4),(-18,4),(18,-4),(18,4),(-13,0),(13,0))]
@pieza('curita','arma')
def _(p,w,g):   # termometro gigante en baston
    m=p.taper([(138,152),(138,-30)],(16,15)); p.vol(m,('#ffffff','#eef6ff','#b8d0e8','#56708c'),3); q=p.disc(138,136,15); p.vol(q,('#ffffff','#eef6ff','#b8d0e8','#56708c'),2); q=p.disc(138,136,10); p.vol(q,RJ,2); s=math.sin(w)*6; q=p.taper([(138,134),(138,20+s)],(6,6)); p.put(q,RJ[1]); p.put(q&~sh(q,2,0),RJ[0]); [p.put(p.line([(142,y),(146,y)]),'#56708c') for y in range(-20,100,10)]; q=p.disc(138,-34,10,8); p.vol(q,RJ,1)
@pieza('curita','emblema')
def _(p,w,g):   # cruz gigante con curitas y latido
    m=p.poly([(44,-98,c),(116,-98,c),(116,-34,c),(180,-34,c),(180,38,c),(116,38,c),(116,104,c),(44,104,c),(44,38,c),(-20,38,c),(-20,-34,c),(44,-34,c)]); p.vol(m,RJ,7); q=ero(m,6); p.put(q&~ero(q,2),'#ffffff'); P=[(-20,2),(30,2),(44,-22),(58,34),(78,-50),(96,30),(110,2),(180,2)]
    for a,b in zip(P,P[1:]): p.put(p.taper([a,b],(6,6)),'#ffffff')
    [curita_(p,x,y+math.sin(w+x)*2,1.1,a) for x,y,a in((-34,-70,-40),(194,-70,40),(-40,80,30),(200,80,-30))]
# ================= MARGARITA, panadera
PAN=('#ffe0a0','#e8a44a','#b06a22','#643408')
ficha('hogaza',pelo=CAO2,ojos=OJ('#ffa03a','#fff0c8','#7a3a04'),fleco='recto',atras=None,manga=('globo',BLA,RJ),brazo='lado',boca='sonrisa')
def pan(p,x,y,k,rot=0):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot): m=p.disc(0,0,24,13); p.vol(m,PAN,max(1,round(k*2.4))); [p.put(p.taper([(d-5,-6),(d+3,5)],(3.4,3)),'#fff0cc',m) for d in(-13,-2,9)]
pzs('hogaza',detras2=lambda p,w,g:[(mech(p,g2(f)([(50,72),(38,88),(42,104),(34,120)]),(20,20,15,.6),CAO2),p.vol(p.taper(g2(f)([(48,76),(36,80)]),(6,6)),RJ,1)) for f in(-1,1)],piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',BR))
@pieza('hogaza','falda')
def _(p,w,g):
    falda(p,'corta',BR,w); m=p.poly([(66,107,c),(94,107,c),(102,128),(80,136),(58,128)]); p.vol(m,BLA,2); q=ero(m,2)
    for i in range(-3,4): p.put(p.caja(80+i*8-2,100,80+i*8+2,140)&q,'#ff9a9a'); p.put(p.caja(50,112+i*8-2,110,112+i*8+2)&q,'#ff9a9a')
    for i in range(-3,4):
        for j in range(-3,4): p.put(p.caja(80+i*8-2,112+j*8-2,80+i*8+2,112+j*8+2)&q,RJ[1])
@pieza('hogaza','torso')
def _(p,w,g): torso(p,BLA); m=p.poly([(70,93,c),(90,93,c),(91,111,c),(69,111,c)]); p.vol(m,RJ,1); cuello(p,'redondo',BLA); cinto(p,RJ,111,None,3); pan(p,80,102,.3)
pzs('hogaza',tocado=lambda p,w,g:(gorro_chef(p,BLA,82,12,.98),p.vol(p.taper([(59,26),(82,29),(105,26)],(4,4,4)),RJ,1),pan(p,82,24,.4,-6)))
@pieza('hogaza','mano2')
def _(p,w,g):   # canasta de pan
    [p.vol(p.taper([(x,92),(x+d,62)],(9,8)),PAN,2) for x,d in((10,-6),(20,1),(30,7))]; m=p.poly([(-4,88,c),(44,88,c),(38,118,c),(2,118,c)]); p.vol(m,WD,2); [p.put(p.line([(-2+k*0,y),(42,y)]),WD[3],m) for k,y in enumerate((96,103,110))]; [p.put(p.line([(x,89),(x+(20-x)*.12,117)]),WD[3],m) for x in(4,12,20,28,36)]; mano(p,22,106,SK1,6)
@pieza('hogaza','arma')
def _(p,w,g):   # rodillo gigante
    m=p.taper([(138,152),(138,108)],(8,8)); p.vol(m,BR,2); m=p.taper([(138,-34),(138,-52)],(8,9)); p.vol(m,BR,2); m=p.poly([(120,92,c),(156,92,c),(158,30),(156,-32,c),(120,-32,c),(118,30)]); p.vol(m,WD,4); [p.put(p.line([(x,-26),(x+1,30),(x,86)]),WD[2],m) for x in(128,138,148)]; q=p.taper([(138,108),(138,94)],(11,11)); p.vol(q,BR,1)
@pieza('hogaza','emblema')
def _(p,w,g):   # horno de piedra gigante
    PI=('#ffd8b8','#d08a64','#9a5a3e','#4e2a1c'); m=p.poly([(-50,146,c),(-52,60),(-30,-20),(30,-66),(80,-74),(130,-66),(190,-20),(212,60),(210,146,c)]); p.vol(m,PI,7)
    for j,y in enumerate(range(-60,146,20)):
        p.put(p.line([(-60,y),(220,y)]),PI[3],m); [p.put(p.line([(x+(j%2)*18,y),(x+(j%2)*18,y+20)]),PI[3],m) for x in range(-56,220,36)]
    q=p.poly([(8,146,c),(6,60),(30,16),(80,2),(130,16),(154,60),(152,146,c)]); p.vol(q,BR,4); q=p.poly([(20,146,c),(18,64),(38,28),(80,16),(122,28),(142,64),(140,146,c)]); p.part(q,'#3a1408')
    for x,h_ in((36,60),(58,86),(80,104),(102,86),(124,60)): s=math.sin(w*2+x)*4; a=p.taper([(x,146),(x+s*.5,146-h_*.5),(x+s,146-h_)],(24,18,1)); p.put(a&q,'#ff7a1a'); a=p.taper([(x,146),(x+s*.5,146-h_*.6)],(13,1)); p.put(a&q,'#ffe45a')
    m=p.poly([(126,-58,c),(166,-40,c),(166,-104,c),(126,-104,c)]); p.vol(m,PI,4); q=p.poly([(120,-104,c),(172,-104,c),(172,-114,c),(120,-114,c)]); p.vol(q,BR,2); pan(p,-10,-62,1.3,-24); pan(p,40,-94,1.2,-8)
# ================= NEREA, pescadora
ficha('anzuelo',pelo=TEL,ojos=OJ('#2ac8ff','#e0fbff','#0a4a7a'),fleco='recto',atras=None,manga=('larga',IMP,None),brazo='cadera',boca='sonrisa')
@pieza('anzuelo','detras2')
def _(p,w,g):
    P=p.cur([(104,74),(120,90),(118,110),(126,126)]); n=max(1,len(P)//6)
    for i in range(0,len(P),n): m=p.disc(P[i][0],P[i][1],9.4-i/len(P)*3,8-i/len(P)*2); p.vol(m,TEL,1)
    x,y=P[-1]; mech(p,[(x,y+2),(x+2,y+14)],(9,.5),TEL,0); q=p.taper([(x-5,y),(x+5,y)],(5,5)); p.vol(q,RJ,1)
pzs('anzuelo',piernas=lambda p,w,g:piernas(p,'piel',None,'botalta',IMP),falda=lambda p,w,g:(saco(p,IMP,w,20),falda(p,'short',JE,w,y=108)))
@pieza('anzuelo','torso')
def _(p,w,g): m=torso(p,BLA); [p.put(p.caja(56,y,104,y+3),NAV[1],m) for y in(95,102,109)]; [p.vol(p.poly(g2(f)([(73,91,c),(58,91,c),(58,112,c),(69,112,c),(71,101)])),IMP,2) for f in(-1,1)]
pzs('anzuelo',tocado=lambda p,w,g:(somb_paja(p,NAV),pez(p,66,26,.42,('#ffd0a0','#ff8a2a','#c85a10','#6a2a06'))))
def pez(p,x,y,k,pal,rot=0,w=0,f=1):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot,(0,0),(f,1)):
        s=math.sin(w*2)*3; q=p.poly([(18,0,c),(36,-14+s,c),(31,0),(36,14+s,c)]); p.vol(q,pal,max(1,round(k*2))); q=p.poly([(-6,-11,c),(4,-24,c),(14,-8,c)]); p.vol(q,pal,1); m=p.poly([(-26,0),(-14,-13),(6,-14),(22,-2),(22,3),(6,14),(-14,13)]); p.vol(m,pal,max(1,round(k*3)))
        for j in range(3): a=p.disc(-2+j*7,0,6)&~p.disc(-4+j*7,0,6); p.put(a,pal[2],ero(m,2))
        p.put(p.disc(-15,-4,3.6),'#ffffff'); p.put(p.disc(-16,-4,1.8),'#17121a'); p.put(p.line([(-24,4),(-18,5)]),pal[3]); q=p.poly([(-2,3,c),(8,12,c),(-2,11,c)]); p.vol(q,pal,1)
@pieza('anzuelo','arma')
def _(p,w,g):   # cana gigante
    m=p.taper([(136,156),(138,90),(148,10),(168,-60)],(8,7,5,2)); p.vol(m,WD,2); q=p.taper([(136,154),(137,120)],(10,10)); p.vol(q,NAV,2); q=p.disc(148,96,11); p.vol(q,AG,2); q=p.disc(148,96,5); p.vol(q,NAV,1); q=p.taper([(148,96),(160,90)],(3,3)); p.vol(q,GO,1); s=math.sin(w)*3; p.put(p.line([(168,-60),(184+s*.4,-20),(182+s,26)]),'#ffffff'); X=182+s
    q=p.disc(X,24,6); p.vol(q,RJ,1); p.put(p.caja(X-6,24,X+6,31)&p.disc(X,24,5),'#ffffff'); a=p.taper([(X,32),(X,54),(X-7,62),(X-14,56),(X-14,50)],(3.4,3.6,3.6,3.4,1)); p.vol(a,AG,1)
@pieza('anzuelo','emblema')
def _(p,w,g):   # pez gigante saltando sobre el agua
    pez(p,80,-14,4.1,('#c8f4ff','#4ab8e8','#2a7ab8','#0e3460'),18,w); 
    for x0,k,P2 in((0,0,OLA_),(18,1,('#e8ffff','#3ab0e4','#1e74b8','#0c3468'))):
        P=[(-74,150,c)]+[(-74+i*22,96+k*22+math.sin(i*1.3+w*2+k)*9) for i in range(15)]+[(234,150,c)]; m=p.poly(P); p.vol(m,P2,4)
    for x,y,r in((-30,60,8),(-46,30,5),(190,60,8),(206,24,6),(-14,84,5),(176,88,5)): q=p.disc(x,y+math.sin(w*2+x)*3,r); p.vol(q,OLA_,1)
# ================= MOKA, barista
CAF=('#c08a64','#7a4a2e','#4e2c1a','#28140a')
ficha('moka',pelo=('#8a6450','#4e3228','#32201a','#170c0a'),ojos=OJ('#d88a4a','#fff0dc','#5a2a08'),fleco='recto',atras=None,manga=('larga',BLA,CAF),brazo='lado',boca='sonrisa')
pzs('moka',detras2=lambda p,w,g:[(mech(p,g2(f)([(50,70),(36,88),(40,108),(30,130)]),(22,22,17,.6),H['moka']['pelo']),p.vol(p.taper(g2(f)([(47,76),(35,80)]),(6,6)),RP,1)) for f in(-1,1)],piernas=lambda p,w,g:piernas(p,'pantalon',NE,'zapato',CAF))
@pieza('moka','falda')
def _(p,w,g): m=p.poly([(60,105,c),(100,105,c),(105,130),(80,135),(55,130)]); p.vol(m,CAF,3); corazon(p,80,120,1.1,RP)
@pieza('moka','torso')
def _(p,w,g): torso(p,BLA); m=p.poly([(68,94,c),(92,94,c),(94,111,c),(66,111,c)]); p.vol(m,CAF,1); [p.vol(p.taper(g2(f)([(69,95),(66,90)]),(4,4)),CAF,1) for f in(-1,1)]; cinto(p,CAF,111,None,3); cuello(p,'camisa',BLA); moño(p,80,94,.7,RP,0)
@pieza('moka','tocado')
def _(p,w,g): m=p.taper([(54,41),(66,32),(82,29),(98,32),(111,41)],(8,)*5); p.vol(m,CAF,1); [p.vol(p.disc(x,y,4,5),('#d8a478','#9a6440','#6a3e22','#2e1808'),1) for x,y in((70,29),(82,27),(94,29))]; [p.put(p.line([(x-1,y-3),(x+1,y+3)]),'#2e1808') for x,y in((70,29),(82,27),(94,29))]
@pieza('moka','mano2')
def _(p,w,g): taza(p,18,92,.86,RP,CAF,w,-1,0); corazon(p,18,95,.7,BLA)
@pieza('moka','arma')
def _(p,w,g):   # barra de chocolate gigante mordida
    m=p.poly([(118,-46,c),(128,-52),(138,-44),(150,-54),(158,-46,c),(158,132,c),(118,132,c)]); p.vol(m,CAF,3)
    for i in range(2):
        for j in range(6): q=p.caja(122+i*18,-34+j*20,136+i*18,-18+j*20); p.vol(q,('#d8a478','#8a5636','#5e3620','#28140a'),1,None); p.put(q&~sh(q,1,1),'#c08a64')
    q=p.poly([(114,62,c),(124,56,c),(134,64,c),(146,56,c),(162,64,c),(162,136,c),(114,136,c)]); p.vol(q,GO,2); q=p.poly([(114,76,c),(162,76,c),(162,136,c),(114,136,c)]); p.vol(q,RP,3); corazon(p,138,92,1.1,BLA)
pzs('moka',emblema=lambda p,w,g:(taza(p,80,46,4.2,('#ffffff','#fbeee0','#dcbfa4','#7a5a42'),CAF,w,1,1,0),corazon(p,80,66,4.6,CAF),[p.put(p.taper([(x,-14),(x+10+math.sin(w+x)*4,-40),(x-8-math.sin(w+x)*4,-68),(x+4,-104)],(5,11,10,1)),'#ffffff') for x in(44,80,116)],[ (p.vol(p.taper([(x-8,y+8),(x+8,y-8)],(20,20)),CAF,3),p.put(p.taper([(x-10,y+6),(x,y+2),(x+10,y-6)],(2.4,2.4,2.4)),CAF[3])) for x,y in((-44,-30),(206,-44),(-30,-74),(190,-90))]))
# ================= CLARA, fotografa
ficha('clic',pelo=CAS,ojos=OJ('#4ac8ff','#eafaff','#0e4a7a'),fleco='rizado',nuca='bobr',manga=('larga',CR,CR),brazo='pecho',brazo_z='frente',boca='sonrisa')
def camara(p,x,y,k,pal=NE,w=0):
    with p.tf((0,0),0,(x,y),k):
        q=p.poly([(-12,-16,c),(-8,-25,c),(10,-25,c),(14,-16,c)]); p.vol(q,AG,max(1,round(k))); q=p.caja(18,-20,27,-15); p.vol(q,RJ,1); m=p.poly([(-32,-15,c),(-28,-18,c),(28,-18,c),(32,-15,c),(32,18,c),(28,21,c),(-28,21,c),(-32,18,c)]); p.vol(m,pal,max(1,round(k*2))); q=p.poly([(-32,-8,c),(32,-8,c),(32,8,c),(-32,8,c)]); p.vol(q&m,BR,1)
        q=p.disc(0,2,18); p.vol(q,AG,max(1,round(k*1.6))); q=p.disc(0,2,14); p.vol(q,NE,1); q=p.disc(0,2,10.6); p.part(q,'#2a5ac8','#0a1a4a'); p.put(p.disc(0,2,6.4),'#4a9aff'); p.put(p.disc(0,2,3),'#0a1a4a'); p.put(p.taper([(-7,-2),(-3,-6)],(3,2)),'#ffffff'); q=p.caja(-26,-15,-18,-10); p.part(q,'#ffe27a','#5a4a1a')
pzs('clic',piernas=lambda p,w,g:piernas(p,'mallas',BR,'zapato',BR),falda=lambda p,w,g:falda(p,'plisada',CAO2,w),mano2=lambda p,w,g:(camara(p,60,112,.5),mano(p,67,119,SK1,5.6)))
@pieza('clic','torso')
def _(p,w,g): torso(p,CR); cuello(p,'alto',CR); [p.put(p.line([(x,96),(x,110)]),CR[2]) for x in(66,73,87,94)]; m=p.taper([(66,92),(80,102),(98,112)],(4,4,4)); p.vol(m,BR,1)
pzs('clic',tocado=lambda p,w,g:(lambda m:(p.vol(m,IMP,4),p.vol(p.taper([(52,34),(66,30),(82,27.6),(98,29),(112,33)],(4,)*5),IMP,1),p.vol(p.taper([(82,5),(84,-4)],(4,3)),IMP,1),camara(p,98,20,.32)))(p.poly([(51,35,c),(46,20),(60,6),(84,2),(108,10),(120,24),(114,36,c),(98,29),(82,27.6),(66,30)])))
@pieza('clic','arma')
def _(p,w,g):   # tripie con flash gigante
    m=p.taper([(138,120),(138,20)],(6,6)); p.vol(m,NE,1); [p.vol(p.taper([(138,112),(138+f*18,164)],(5,4)),NE,1) for f in(-1,0,1)]; q=p.taper([(131,60),(145,60)],(6,6)); p.vol(q,AG,1); m=p.poly([(112,-30,c),(164,-30,c),(152,14,c),(124,14,c)]); p.vol(m,NE,3); q=p.poly([(116,-30,c),(160,-30,c),(156,-38,c),(120,-38,c)]); p.part(q,'#ffffff',AG[3]); s=2+math.sin(w*3)*2
    for a in(-60,-30,0,30,60):
        with p.tf((138,-20),a): p.put(p.taper([(138,-50),(138,-62-s)],(4,1)),'#fff2a0')
@pieza('clic','emblema')
def _(p,w,g):   # camara gigante con fotos
    for i,(x,y,a,cc) in enumerate(((-36,-66,-18,'#ff9ac4'),(198,-66,18,'#8ad4ff'),(-52,56,14,'#a4e8a0'),(212,56,-14,'#ffe27a'))):
        with p.tf((0,0),0,(x,y+math.sin(w+i)*3),1.2),p.tf((0,0),a): m=p.poly([(-20,-24,c),(20,-24,c),(20,24,c),(-20,24,c)]); p.vol(m,BLA,1); q=p.caja(-16,-20,16,12); p.part(q,cc,BLA[3]); (corazon(p,0,-4,1,RJ) if i%2 else estrella(p,0,-4,10,IMP))
    camara(p,80,22,3.5,NE,w)
# ================= AMELIA, costurera
LIL=('#f4e0ff','#c8a0ec','#9468c0','#4c2e6c')
ficha('aguja',pelo=MEN,ojos=OJ('#c86aff','#fbeaff','#4a1278'),fleco='lado',atras='cola',manga=('globo',LIL,BLA,None),brazo='lado',boca='seria')
def cinta_m(p,P,g): 
    m=p.taper(P,(g,)*len(P)); p.vol(m,IMP,1); Q=p.cur(P)
    for i in range(3,len(Q)-2,5): a,b=Q[i],Q[i+1]; d=(b-a)/(np.linalg.norm(b-a)+1e-6); p.put(p.line([(a[0]-d[1]*g*.5,a[1]+d[0]*g*.5),(a[0],a[1])]),IMP[3],m)
pzs('aguja',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',MO2),falda=lambda p,w,g:(falda(p,'larga',LIL,w,BLA),[p.vol(p.disc(x,y,3),P2,1) for x,y,P2 in((60,130,RJ),(80,135,TEL),(100,130,IMP))]))
@pieza('aguja','torso')
def _(p,w,g): torso(p,LIL); cuello(p,'redondo',BLA); cinto(p,BLA,111,None,3)
pzs('aguja',frente=lambda p,w,g:(cinta_m(p,[(66,91),(62,104),(64,122)],5),cinta_m(p,[(94,91),(99,106),(96,126)],5),cinta_m(p,[(66,91),(80,97),(94,91)],5)))
@pieza('aguja','tocado')
def _(p,w,g):   # alfiletero
    m=p.poly([(56,34,c),(52,18),(64,4),(82,-1),(100,4),(112,18),(108,33,c),(82,29)]); p.vol(m,RJ,4); [p.put(p.line([(82,0),(x,31)]),RJ[3],m) for x in(66,82,98)]
    for x,y,x1,y1,cc in((68,10,58,-10,'#4ac0ff'),(80,4,78,-20,'#ffd23a'),(92,6,102,-14,'#ff7ab8'),(102,14,118,0,'#8ae06a')): p.vol(p.taper([(x,y),(x1,y1)],(2,2)),AG,1); q=p.disc(x1,y1,4.4); p.vol(q,R4(cc),1)
    q=p.taper([(57,33),(82,28),(108,33)],(5,5,5)); p.vol(q,VO,1)
def carrete(p,x,y,k,pal,rot=0):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot): m=p.poly([(-15,-17,c),(15,-17,c),(18,0),(15,17,c),(-15,17,c),(-18,0)]); p.vol(m,pal,max(1,round(k*2))); [p.put(p.line([(-17,yy),(17,yy+3)]),pal[3],m) for yy in range(-14,16,5)]; [p.vol(p.poly([(-20,yy-3,c),(20,yy-3,c),(20,yy+3,c),(-20,yy+3,c)]),WD,1) for yy in(-19,19)]
pzs('aguja',mano2=lambda p,w,g:(carrete(p,20,94,.8,RJ),mano(p,22,111,SK1,6)))
@pieza('aguja','arma')
def _(p,w,g):   # aguja gigante con hilo rojo
    m=p.poly([(134,150,c),(142,150,c),(146,-10),(143,-42),(138,-52,c),(133,-42),(130,-10)]); 
    m=p.poly([(130,-40),(138,-52),(146,-40),(146,-8),(143,60),(138,164,c),(133,60),(130,-8)]); h=p.disc(138,-26,3.6,13); p.vol(m&~h,AG,3); s=math.sin(w)*4; q=p.taper([(138,-26),(158,-40),(178,-20+s),(164,10),(182,40-s),(166,72)],(4,4,4,4,4,2)); p.vol(q,RJ,1)
@pieza('aguja','emblema')
def _(p,w,g):   # tijeras gigantes con carretes y botones
    for f in(-1,1):
        with p.tf((80,40),f*26): m=p.poly([(80-f*2,50,c),(80+f*12,40),(80+f*12,-60),(80-f*2,-118,c)]); p.vol(m,AG,3); a=p.disc(80-f*4,96,24,30)&~p.disc(80-f*4,96,14,20); p.vol(a,LIL,3); q=p.taper([(80,42),(80-f*2,70)],(13,11)); p.vol(q,LIL,2)
    q=p.disc(80,40,8); p.vol(q,GO,2); [carrete(p,x,y+math.sin(w+x)*2,1.7,P2,a) for x,y,P2,a in((-40,-30,TEL,-16),(200,-30,IMP,16),(-46,72,RJ,10),(206,72,VO,-10))]
    for x,y,cc in((-4,-88,'#ff7ab8'),(164,-88,'#4ac0ff')): q=p.disc(x,y,15); p.vol(q,R4(cc),2); [p.put(p.disc(x+a,y+b,2.2),'#17121a') for a in(-4,4) for b in(-4,4)]
# ================= RENATA, mecanica
ficha('chispa',pelo=PN,ojos=OJ('#ffa01a','#fff4c0','#7a3204'),fleco='mechudo',nuca='bob',manga=('nada',None,None,GS),brazo='cadera',boca='dientes',pest=0,ang=2.2)
pzs('chispa',piernas=lambda p,w,g:piernas(p,'pantalon',GS,'bota',NE,suela=NJ),falda=lambda p,w,g:(lambda m:(p.vol(m,GS,2),[p.vol(p.caja(x,106,x+9,117),BR,1) for x in(58,93)],p.vol(p.taper([(62,106),(61,118)],(3,3)),AG,1)))(p.poly([(60,105,c),(100,105,c),(103,122,c),(57,122,c)])))
@pieza('chispa','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.poly(g2(f)([(75,91,c),(58,91,c),(58,112,c),(72,112,c)])),NJ,2) for f in(-1,1)]; [p.vol(p.poly(g2(f)([(75,99,c),(58,99,c),(58,103,c),(74,103,c)])),FIB,1) for f in(-1,1)]; cinto(p,BR,111,AG,4)
@pieza('chispa','tocado')
def _(p,w,g):   # careta de soldar levantada
    m=p.poly([(54,32,c),(50,8),(60,-8),(82,-14),(104,-8),(114,8),(110,32,c),(96,24),(82,22),(68,24)]); p.vol(m,GS,4); q=p.poly([(62,14,c),(64,-2,c),(100,-2,c),(102,14,c)]); p.vol(q,NE,2); q=p.poly([(66,11,c),(68,1,c),(96,1,c),(98,11,c)]); p.part(q,'#ff9a1a','#5a2404'); p.put(p.taper([(71,8),(80,3)],(3,2)),'#fff0b0'); q=p.taper([(52,40),(66,33),(82,30),(98,33),(112,40)],(5,)*5); p.vol(q,BR,1); [p.vol(p.disc(X,38,5),AG,1) for X in(52,112)]
def llavei(p,x,y,k,rot,pal=AG):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot): m=p.taper([(0,-20),(0,60)],(11,11))|p.disc(0,-30,19)|p.disc(0,66,15); m&=~p.poly([(-7,-60,c),(7,-60,c),(7,-32,c),(0,-26,c),(-7,-32,c)]); m&=~p.disc(0,66,7); p.vol(m,pal,max(1,round(k*2.4)))
@pieza('chispa','arma')
def _(p,w,g): llavei(p,138,30,1.5,0); s=math.sin(w*3)*2; q=p.taper([(138,120),(138,96)],(17,17)); p.vol(q,NJ,2); [rayo(p,P,2.6) for P in([(124,-26),(112,-34),(116,-44),(104,-52)],[(152,-26),(164,-36),(160,-46),(174,-54-s)])]
@pieza('chispa','emblema')
def _(p,w,g):   # engrane gigante con llaves cruzadas y chispas
    llavei(p,80,20,2.5,-46,AG); llavei(p,80,20,2.5,46,AG); engrane(p,80,20,88,NJ,12,w/TAU*30,.5); 
    for i in range(14): t=i*TAU/14+.2; r0=98; r1=116+(i*5%4)*9+math.sin(w*4+i)*4; p.put(p.taper([(80+math.cos(t)*r0,20+math.sin(t)*r0),(80+math.cos(t)*r1,20+math.sin(t)*r1)],(4,1)),'#fff2a0' if i%2 else '#ffb02a')
# ================= PALOMA, mariposas
MAR=('#ffd8f8','#e08af0','#a84ac8','#4a1660'); AZM=('#d8f0ff','#6ab4ff','#2f72d8','#0e2a6a')
ficha('mariposa',pelo=MEN,ojos=OJ('#5a9aff','#eaf4ff','#1a2e8a'),fleco='recto',atras=None,manga=('globo',CR,AZM,None),brazo='lado',boca='sonrisa')
pzs('mariposa',detras2=lambda p,w,g:trenzas(p,MEN,AZM,((50,76),(36,94),(38,114),(30,132)),10),piernas=lambda p,w,g:piernas(p,'medias',BLA,'sandalia',BR),falda=lambda p,w,g:(falda(p,'corta',CR,w,AZM),moño(p,66,122,.6,AZM,0),moño(p,94,122,.6,AZM,0)))
@pieza('mariposa','torso')
def _(p,w,g): torso(p,CR); cuello(p,'redondo',AZM); moño(p,80,98,.9,AZM,1); cinto(p,AZM,111,None,3)
def maripo(p,x,y,k,pal,w=0,rot=0,det=1):
    ab=.72+.28*abs(math.cos(w*2+x))
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot):
        for f in(-1,1):
            F=lambda P:[(q[0]*f*ab,)+tuple(q[1:]) for q in P]
            for P in([(2,2,c),(10,14),(26,24),(34,14),(24,2)],[(2,-2,c),(10,-24),(32,-34),(44,-22),(36,-4),(16,4)]):
                m=p.poly(F(P)); p.vol(m,pal,max(1,round(k*1.6))); q=ero(m,max(1,round(k*2.4)))
                if det: p.put(m&~q&~(m&~ero(m,1)),pal[3])
                if det: X=F([(sum(a[0] for a in P[1:])/(len(P)-1),sum(a[1] for a in P[1:])/(len(P)-1))])[0]; p.put(p.disc(X[0],X[1],5*ab,5),'#ffffff'); p.put(p.disc(X[0],X[1],2.4*ab,2.4),pal[2])
        q=p.taper([(0,-12),(0,0),(0,18)],(4,5,2)); p.vol(q,NE,1); [p.put(p.line([(0,-12),(f*7,-24)]),NE[1]) for f in(-1,1)]
pzs('mariposa',tocado=lambda p,w,g:(somb_paja(p,AZM),maripo(p,64,24,.46,MAR,w,-14)))
@pieza('mariposa','arma')
def _(p,w,g):   # red gigante
    m=p.taper([(138,156),(138,40)],(6,6)); p.vol(m,WD,2); a=p.disc(138,4,36,34); s=math.sin(w)*4; b=p.poly([(104,0),(172,0),(178,30),(190,56+s),(176,66+s),(150,44),(116,30)]); r=(a|b)
    for i in range(-20,40): p.put(p.line([(100+i*7,-40),(60+i*7,80)]),'#e4ecff',r); p.put(p.line([(60+i*7,-40),(100+i*7,80)]),'#e4ecff',r)
    q=a&~p.disc(138,4,31,29); p.vol(q,GO,2); maripo(p,150,18+s,.5,AZM,w,20)
pzs('mariposa',emblema=lambda p,w,g:(maripo(p,80,44,3.5,AZM,.9,0),[maripo(p,x,y+math.sin(w+x)*4,.75,P2,w,a) for x,y,P2,a in((-36,-86,MAR,-14),(196,-86,GIR,14),(-64,40,GIR,-24),(224,40,MAR,24))]))
# ================= PIP, pantallas
HOL=('#f4ffff','#8adcff','#3a9ae8','#0e3a78')
ficha('pip',pelo=PG,ojos=OJ('#8ab4d8','#f0f8ff','#24406a'),fleco='lado',nuca='bob',lados='cortos',manga=('larga',CHN,NJ),brazo='lado',boca='seria')
pzs('pip',piernas=lambda p,w,g:piernas(p,'pantalon',NE,'tenis',NJ,suela=BLA),falda=lambda p,w,g:falda(p,'tubo',NE,w))
@pieza('pip','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.poly(g2(f)([(77,91,c),(58,91,c),(58,112,c),(76,112,c)])),CHN,2) for f in(-1,1)]; [p.vol(p.poly(g2(f)([(77,97,c),(58,97,c),(58,102,c),(77,102,c)])),NJ,1) for f in(-1,1)]; cuello(p,'alto',CHN); huellita(p,80,107,3,NJ[1])
@pieza('pip','detras2')
def _(p,w,g):
    P=p.cur([(108,72),(120,88),(116,104),(122,118)]); n=max(1,len(P)//6)
    for i in range(0,len(P),n): m=p.disc(P[i][0],P[i][1],8.4-i/len(P)*3,7-i/len(P)*2); p.vol(m,PG,1)
    x,y=P[-1]; q=p.taper([(x-5,y),(x+5,y)],(4,4)); p.vol(q,NJ,1); mech(p,[(x,y+3),(x,y+13)],(8,.5),PG,0)
@pieza('pip','tocado')
def _(p,w,g):   # diadema con microfono y visor
    m=p.taper([(50,50),(54,26),(68,14),(82,11),(96,14),(110,26),(113,50)],(6,)*7); p.vol(m,CHN,2); [(p.vol(p.disc(X,52,8,11),CHN,2),p.vol(p.disc(X,52,4.4,6),NJ,1)) for X in(50,113)]; q=p.taper([(52,60),(58,72),(68,75)],(3,3,3)); p.vol(q,CHN,1); q=p.disc(70,75,3.4); p.vol(q,NJ,1)
def pantalla(p,x,y,k,t=0,rot=0,cc=HOL):
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),rot):
        m=p.poly([(-26,-19,c),(26,-19,c),(26,19,c),(-26,19,c)]); p.vol(m,CHN,max(1,round(k*1.4))); q=p.poly([(-23,-16,c),(23,-16,c),(23,16,c),(-23,16,c)]); p.part(q,cc[2],cc[3]); p.put(p.caja(-22,-15,22,-11),cc[1])
        if t==0: [p.put(p.caja(-18+i*8,12-h_,-13+i*8,12),(cc[0],NJ[1])[i%2]) for i,h_ in enumerate((8,14,6,18,11))]
        elif t==1: 
            P=[(-20,6),(-12,-2),(-4,4),(4,-8),(12,0),(20,-6)]; [p.put(p.taper([a,b],(2.4,2.4)),NJ[1]) for a,b in zip(P,P[1:])]; [p.put(p.disc(a,b,2),'#ffffff') for a,b in P]
        elif t==2: [p.put(p.caja(-19,-7+i*5,(-3,9,2,15)[i],-5+i*5),(cc[0],NJ[1])[i%2]) for i in range(4)]
        else: a=p.disc(0,2,11)&~p.disc(0,2,6); p.put(a,cc[0]); p.put(a&(p.xx>x*0+p.xx.min()-1)&p.poly([(0,2,c),(0,-14,c),(16,-14,c),(16,8,c)]),NJ[1])
pzs('pip',mano2=lambda p,w,g:(pantalla(p,18,100,.72,1,-8),mano(p,24,114,SK1,6)))
@pieza('pip','arma')
def _(p,w,g):   # stylus gigante
    m=p.poly([(131,140,c),(145,140,c),(146,-10,c),(130,-10,c)]); p.vol(m,CHN,3); q=p.poly([(130,-10,c),(146,-10,c),(138,-44,c)]); p.vol(q,AG,2); q=p.poly([(134.6,-30,c),(141.4,-30,c),(138,-46,c)]); p.part(q,HOL[1],HOL[3]); [p.vol(p.poly([(129,y,c),(147,y,c),(147,y+6,c),(129,y+6,c)]),NJ,1) for y in(0,66,134)]; q=p.disc(138,30,4); p.part(q,HOL[1],HOL[3]); r=9+math.sin(w*3)*2; a=p.disc(138,-54,r)&~p.disc(138,-54,r-2.4); p.put(a,HOL[1])
pzs('pip',emblema=lambda p,w,g:([ (p.put(p.taper([(80,30),(x,y)],(2.4,2.4)),HOL[1])) for x,y in((-34,-46),(194,-46),(-44,50),(204,50),(80,-86))],[pantalla(p,x,y+math.sin(w+x)*3,k,t,a) for x,y,k,t,a in((-34,-46,1.5,0,-6),(194,-46,1.5,1,6),(-44,50,1.4,2,5),(204,50,1.4,3,-5),(80,-66,2.,2,0))],pantalla(p,80,30,2.7,3)))
# ================= NORI, martillo gamer
CHI=('#ffd4ec','#ff86c0','#d84a8c','#701a46')
ficha('nori',pelo=CHI,ojos=OJ('#ff3ab0','#ffe4f6','#7a0a4e'),fleco='picos',atras='coletas',manga=('larga',CHN,CHI),brazo='cadera',boca='dientes')
pzs('nori',piernas=lambda p,w,g:piernas(p,'mallas',NE,'tenis',CHI,suela=BLA),falda=lambda p,w,g:falda(p,'plisada',CHN,w,CHI),tocado=lambda p,w,g:([moño(p,X,36,1.2,NE) for X in(50,113)],corazon(p,96,30,.8,RJ)))
@pieza('nori','torso')
def _(p,w,g): torso(p,CHN); m=p.taper([(62,92),(70,96),(80,98),(90,96),(98,92)],(6,8,8,8,6)); p.vol(m,CHN,2); corazon(p,80,106,.8,CHI); [p.vol(p.taper([(X,96),(X,104)],(2,2)),BLA,1) for X in(72,88)]
@pieza('nori','arma')
def _(p,w,g):   # martillo enorme
    m=p.taper([(138,156),(138,10)],(8,8)); p.vol(m,NE,2); [p.vol(p.taper([(132,y),(144,y)],(5,5)),CHI,1) for y in(150,126,96)]; m=p.poly([(98,-38,c),(178,-38,c),(178,22,c),(98,22,c)]); p.vol(m,CHI,4); [p.vol(p.poly([(x,-44,c),(x+14,-44,c),(x+14,28,c),(x,28,c)]),NE,3) for x in(90,172)]; q=p.disc(138,-8,20); p.vol(q,BLA,2); corazon(p,138,-7,1.7,RJ)
@pieza('nori','emblema')
def _(p,w,g):   # maquinita arcade gigante
    m=p.poly([(-16,146,c),(-16,40,c),(-34,24,c),(-34,-86,c),(-20,-108,c),(180,-108,c),(194,-86,c),(194,24,c),(176,40,c),(176,146,c)]); p.vol(m,CHI,6); q=p.poly([(-20,-76,c),(180,-76,c),(180,-100,c),(-20,-100,c)]); p.vol(q,NE,2); [p.put(p.disc(x,-88,4),cc) for x,cc in zip(range(-6,180,22),SAL*2)]
    q=p.poly([(-20,-66,c),(180,-66,c),(180,20,c),(-20,20,c)]); p.part(q,'#1a1438',CHI[3]); 
    for j in range(8):
        for i in range(10 if 0 else 11):
            if i<11 and '10000000001|11000000011|11111111111|11011111011|11011111011|11111011111|01110101110|00111111100'.split('|')[j][i]=='1':
                for ox,cc in((0,'#5af0a0'),(100,'#ff5ac0')): p.put(p.caja(-3+ox+i*6.6,-50+j*6.6,3.8+ox+i*6.6,-43.2+j*6.6),cc)
    q=p.poly([(-30,30,c),(190,30,c),(180,52,c),(-20,52,c)]); p.vol(q,NE,2); [p.vol(p.disc(x,40,6,4),R4(cc),1) for x,cc in((130,'#ff4a5a'),(150,'#ffd23a'),(170,'#4ad070'))]; q=p.taper([(10,40),(10,18)],(5,5)); p.vol(q,AG,1); q=p.disc(10,14,8); p.vol(q,RJ,2)
# ================= KIKO, arquera del lazo
MARI=('#5a6eb4','#2a3672','#1c2450','#0e1230')
ficha('kiko',pelo=CAO2,ojos=OJ('#ff5a5a','#ffe8dc','#7a0e14'),fleco='recto',atras='liso',lados='lisos',L=88,manga=('larga',BLA,NAV),brazo='lado',boca='sonrisa')
pzs('kiko',piernas=lambda p,w,g:piernas(p,'medias',NE,'zapato',BR),falda=lambda p,w,g:falda(p,'plisada',NAV,w,BLA),tocado=lambda p,w,g:(moño(p,82,14,2.9,RJ,1)))
@pieza('kiko','torso')
def _(p,w,g): torso(p,BLA); m=p.poly([(62,90,c),(98,90,c),(100,101,c),(88,100,c),(80,107,c),(72,100,c),(60,101,c)]); p.vol(m,NAV,1); q=ero(m,2); p.put(q&~ero(q,1),'#ffffff'); p.put(p.poly([(74,91,c),(86,91,c),(80,100,c)]),SK1[1]); moño(p,80,103,.9,RJ,1)
@pieza('kiko','arma')
def _(p,w,g):   # arco con mono gigante
    m=p.taper([(126,178),(156,156),(158,130),(138,111),(158,92),(156,66),(126,44)],(3,8,9,8,9,8,3)); p.vol(m,RJ,2); p.put(p.line([(127,176),(108,110),(127,46)]),'#ffffff'); moño(p,142,111,1.3,RP,1); m=p.taper([(104,111),(182,111)],(3.4,3.4)); p.vol(m,WD,1); corazon_f=p.poly([(180,111,c),(186,100),(198,104),(204,111,c),(198,118),(186,122)]); p.vol(corazon_f,RP,1); [p.vol(p.poly([(104,111,c),(96,111+f*8,c),(108,111+f*8,c),(116,111,c)]),BLA,1) for f in(-1,1)]
pzs('kiko',emblema=lambda p,w,g:(moño(p,80,6,10.5,RJ,1),[corazon(p,x,y+math.sin(w+x)*3,k,RP) for x,y,k in((-50,80,1.8),(210,80,1.8),(-30,-92,1.4),(190,-92,1.4))]))
if __name__=='__main__':
    L=list(H)[SR0:]; hoja_fotos(sys.argv[1].split(',') if len(sys.argv)>1 else L,'/tmp/v/g.png',int(sys.argv[2]) if len(sys.argv)>2 else 4,int(sys.argv[3]) if len(sys.argv)>3 else 1,w=.6)
# arcos y cañones de brazo: ya apuntan al frente, no giran al disparar
for _k in('flecha','apolonia','kiko','nova','cromo'): H[_k]['ap']=0
