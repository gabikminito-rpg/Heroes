# Las UR
from g_lr import *
if __name__!='__main__': pass
UR0=len(H)
def pzs(id,**k): H[id].update(k)
# ================= THORDIS, puños de trueno
PR=('#ff9a5a','#d8401e','#96240f','#4e1006'); RAY=('#ffffff','#ffe45a','#f0a41a','#7a4a08')
def rayo(p,P,g=5,pal=RAY,ol=OL):
    """rayo en zigzag por puntos"""
    m=np.zeros_like(p.a); n=len(P)
    for i,(a,b) in enumerate(zip(P,P[1:])): m|=p.taper([a,b],(g*(1-i/n*.8),g*(1-(i+1)/n*.8)))
    p.part(m,pal[1],ol); p.put(ero(m,1),pal[0]); return m
ficha('thordis',pelo=PR,ojos=OJ('#ff8a1a','#ffe6a0','#7a1e08'),fleco='lado',atras='puntas',manga=('nada',None,BR),brazo='lado',boca='dientes',pest=0,ang=2.6)
pzs('thordis',piernas=lambda p,w,g:piernas(p,'piel',None,'sandalia',BR),falda=lambda p,w,g:falda(p,'corta',BLA,w,GO))
@pieza('thordis','torso')
def _(p,w,g): torso(p,BLA); m=p.taper([(60,96),(74,103),(92,111)],(9,9,9)); p.vol(m,('#ffe8a0','#e0a83a','#a06c1e','#5c3a10'),2); cuello(p,'tubo',BLA); cinto(p,BR,111,GO,4); q=p.disc(66,94,4); p.vol(q,GO,1)
def guante(p,x,y,k=1.,pal=BR,ray=1):
    with p.tf((0,0),0,(x,y),k):
        m=p.poly([(-12,-9),(0,-14),(12,-10),(15,2),(10,12),(-8,12),(-15,3)]); p.vol(m,pal,3)
        for i in range(4): q=p.disc(-10.5+i*7,-6,4.2,5); p.vol(q,pal,1)
        q=p.taper([(-13,5),(-3,3),(3,6)],(6,6,5)); p.vol(q,pal,1); q=p.poly([(-11,11,c),(11,11,c),(9,19,c),(-9,19,c)]); p.vol(q,GO,1)
        if ray: q=p.poly([(2,-3,c),(-5,3,c),(0,3,c),(-3,9,c),(6,1,c),(1,1,c),(5,-3,c)]); p.part(q,RAY[1],GO[3])
@pieza('thordis','arma2')
def _(p,w,g): guante(p,140,108,1.35,('#d88a5a','#9a4e2a','#643018','#34160a')); [rayo(p,P,3.4) for P in([(158,98),(168,92),(164,84),(178,74)],[(128,92),(122,80),(130,74),(124,60)])]
@pieza('thordis','mano2')
def _(p,w,g): guante(p,20,108,1.2,('#d88a5a','#9a4e2a','#643018','#34160a')); rayo(p,[(8,96),(-4,92),(0,82),(-14,74)],3.2)
@pieza('thordis','tocado')
def _(p,w,g):   # diadema con alitas
    m=p.taper([(55,39),(68,31),(82,29),(96,31),(110,39)],(4.6,5,5.4,5,4.6)); p.vol(m,GO,1); q=p.disc(82,29,4.4); p.vol(q,RAY,1)
    for f in(-1,1):
        G=gc(f)
        for k in range(3): q=p.taper(G([(54,38-k*5),(40-k,26-k*8),(30+k*4,8-k*9)]),(8,8,1)); p.vol(q,BLA,1)
@pieza('thordis','emblema')
def _(p,w,g):   # aro de tambores de trueno
    cx,cy,R=80,38,82; a=p.disc(cx,cy,R)&~p.disc(cx,cy,R-8); p.vol(a,GO,2)
    for i in range(8):
        t=math.radians(i*45+22.5); x,y=cx+math.cos(t)*R,cy+math.sin(t)*R; q=p.disc(x,y,20); p.vol(q,('#d88a5a','#9a4e2a','#643018','#34160a'),3); q=p.disc(x,y,14.6); p.vol(q,CR,2)
        q=p.poly([(x+3,y-10,c),(x-7,y+1,c),(x-1,y+1,c),(x-3,y+10,c),(x+7,y-2,c),(x+1,y-2,c),(x+5,y-10,c)]); p.part(q,'#f0a41a','#7a4a08')
    for a in(-68,-24,24,68,112,-112): r=math.radians(a-90); P=[(cx+math.cos(r+d)*k,cy+math.sin(r+d)*k) for k,d in((96,0),(112,.09),(116,-.06),(138,.03))]; rayo(p,P,6)
# ================= ZENOBIA, balanza de la justicia
PB=('#ffffff','#ece8f2','#b8b2cc','#6a6488')
ficha('zenobia',pelo=PB,ojos=OJ('#ffc02a','#fff4c0','#7a4a08'),fleco='partido',atras='cola',manga=('nada',None,GO),brazo='lado',boca='seria')
pzs('zenobia',piernas=lambda p,w,g:piernas(p,'piel',None,'sandalia',GO),falda=lambda p,w,g:falda(p,'larga',BLA,w,GO))
@pieza('zenobia','torso')
def _(p,w,g): torso(p,BLA); [p.vol(p.taper(P,(4,4,4)),GO,1) for P in([(66,92),(74,101),(84,111)],)]; cinto(p,GO,111,None,4); q=p.disc(80,111,4.6); p.vol(q,GO,1); cuello(p,'tubo',GO)
def laurel(p,pal=GO,n=6):
    for f in(-1,1):
        for i in range(n): t=i/(n-1); x,y=lerp((55,42),(78,28),t); y-=math.sin(t*math.pi)*4; X=x if f<0 else 163.5-x; hoja(p,X,y,12,(-150+t*70) if f<0 else (-30-t*70),pal,.36)
@pieza('zenobia','tocado')
def _(p,w,g): m=p.taper([(54,42),(66,33),(82,30),(98,33),(110,42)],(3,3,3,3,3)); p.vol(m,GO,1); laurel(p); q=p.disc(82,28,4); p.vol(q,RJ,1)
def balanza(p,cx,cy,L,w,k=1.,rot=None):
    r=math.sin(w)*4 if rot is None else rot
    with p.tf((cx,cy),r): m=p.taper([(cx-L,cy+3),(cx,cy-4*k),(cx+L,cy+3)],(5*k,8*k,5*k)); p.vol(m,GO,1)
    for f in(-1,1):
        a=math.radians(r); x=cx+f*L*math.cos(a); y=cy+3+f*L*math.sin(a); R=15*k
        for e in(-1,0,1): p.put(p.line([(x,y),(x+e*R,y+24*k)]),GO[2])
        m=p.poly([(x-R-2,y+24*k,c),(x+R+2,y+24*k,c),(x+R*.6,y+34*k),(x,y+37*k),(x-R*.6,y+34*k)]); p.vol(m,GO,2)
    q=p.disc(cx,cy-4*k,6*k); p.vol(q,GO,1)
@pieza('zenobia','arma')
def _(p,w,g):   # espada de la justicia
    m=p.poly([(131,96,c),(145,96,c),(145,-20),(138,-44,c),(131,-20)]); p.vol(m,AG,3); p.put(p.line([(138,-34),(138,92)]),AG[3],m); p.put(p.line([(139,-34),(139,92)]),'#ffffff',m)
    q=p.taper([(120,100),(138,97),(156,100)],(6,8,6)); p.vol(q,GO,2); [p.vol(p.disc(x,101,4.4),GO,1) for x in(120,156)]; q=p.taper([(138,102),(138,122)],(5,5)); p.vol(q,BR,1); q=p.disc(138,125,5); p.vol(q,GO,1); q=p.disc(138,97,3.4); p.vol(q,RJ,1)
@pieza('zenobia','mano2')
def _(p,w,g): balanza(p,18,82,20,w,.8); q=p.taper([(18,80),(20,108)],(4,4)); p.vol(q,GO,1); mano(p,22,110,SK1,6)
@pieza('zenobia','emblema')
def _(p,w,g):   # balanza gigante
    cx=80; m=p.taper([(cx,130),(cx,40),(cx,-60)],(18,12,10)); p.vol(m,GO,3); balanza(p,cx,-52,104,w,2.3); q=p.poly([(cx-9,-66,c),(cx+9,-66,c),(cx+5,-80),(cx,-98,c),(cx-5,-80)]); p.vol(q,GO,2)
    for f in(-1,1):
        for i in range(5): a=20+i*22; r=math.radians(a); x,y=cx+f*math.sin(r)*60,40-math.cos(r)*60; hoja(p,x,y,26,-90+f*(a+20),GO,.36)
# ================= CIPRIA, rosas y conchas
PCI=('#fff4c4','#f6d280','#d4a04a','#8a5e22'); RO=('#ffd0dc','#f0688e','#bc3460','#64142e'); PER=('#ffffff','#fff0ea','#f0c8c4','#a87a80')
ficha('cipria',pelo=PCI,ojos=OJ('#ff3a6a','#ffd0dc','#7a0c2e'),fleco='lado',atras='ondas',lados='ondas',L=88,manga=('nada',None,GO),brazo='lado',boca='sonrisa')
def rosa(p,x,y,r,pal=RO):
    m=p.disc(x,y,r)
    for k in range(5): a=math.radians(k*72-90); m|=p.disc(x+math.cos(a)*r*.6,y+math.sin(a)*r*.6,r*.6)
    p.vol(m,pal,max(1,round(r/7))); q=p.disc(x,y,r*.62); p.put(q&~ero(q,1),pal[3]); p.put(q&~sh(q,1,1),pal[0]); q=p.disc(x,y,r*.3); p.put(q,pal[2]); p.put(q&~ero(q,1),pal[3])
pzs('cipria',piernas=lambda p,w,g:piernas(p,'piel',None,'descalza',None),falda=lambda p,w,g:(falda(p,'larga',PER,w,GO),[rosa(p,x,y,4.4) for x,y in((58,128),(102,130),(80,134))]))
@pieza('cipria','torso')
def _(p,w,g): torso(p,PER); cuello(p,'tubo',GO); cinto(p,GO,111,None,3.2); rosa(p,80,98,5.6)
@pieza('cipria','tocado')
def _(p,w,g):
    for x,y,a in((52,40,200),(60,26,-140),(108,30,-30),(112,42,10)): hoja(p,x,y,12,a)
    rosa(p,58,34,9); rosa(p,70,24,8,PER); rosa(p,82,20,9.4); rosa(p,95,24,8,PER); rosa(p,106,34,9)
@pieza('cipria','arma')
def _(p,w,g):   # cetro de concha y perla
    m=p.taper([(138,152),(138,30)],(5.6,5.6)); p.vol(m,GO,1)
    for y,f in((130,1),(100,-1),(72,1),(52,-1)): hoja(p,138+f*2,y,13,-30 if f>0 else -150)
    P=[(138,34,c)]+[(138+math.cos(math.radians(a))*34,16+math.sin(math.radians(a))*34) for a in range(200,341,20)]; m=p.poly(P); 
    for a in range(200,341,20): m|=p.disc(138+math.cos(math.radians(a))*31,16+math.sin(math.radians(a))*31,6.4)
    p.vol(m,RO,2); [p.put(p.line([(138,32),(138+math.cos(math.radians(a))*34,16+math.sin(math.radians(a))*34)]),RO[3],m) for a in range(210,331,20)]; q=p.disc(138,28,9); p.vol(q,PER,2); p.put(p.disc(135,25,2.4),'#ffffff')
@pieza('cipria','emblema')
def _(p,w,g):   # concha gigante con rosas
    cx,cy,R=80,110,150; P=[(cx-16,cy+14,c)]+[(cx+math.cos(math.radians(a))*R,cy+math.sin(math.radians(a))*R*.98) for a in range(196,345,12)]+[(cx+16,cy+14,c)]; m=p.poly(P)
    for a in range(196,345,12): m|=p.disc(cx+math.cos(math.radians(a))*(R-4),cy+math.sin(math.radians(a))*(R-4)*.98,16)
    p.vol(m,('#fff0f2','#ffc8d4','#e894ac','#94405e'),6)
    for a in range(202,340,12): p.put(p.taper([(cx,cy+8),(cx+math.cos(math.radians(a))*(R-8),cy+math.sin(math.radians(a))*(R-8))],(1,2.6)),'#c86a88',m)
    b=m&p.disc(cx,cy,104)&~p.disc(cx,cy,98); p.put(b,'#ffe4ea')
    for x,y,r in((-28,96,16),(-10,112,13),(188,96,16),(170,112,13)): rosa(p,x,y,r); 
    for x,y in((-46,60),(206,60),(-8,-2),(168,-2)): q=p.disc(x,y,8); p.vol(q,PER,2); p.put(p.disc(x-2.6,y-2.6,2),'#ffffff')
# ================= APOLONIA, sol y musica
AP=('#fff0a4','#f4c040','#c4882a','#744a12'); TUN=('#ffffff','#fff6e4','#e4cfa8','#9a7e50')
ficha('apolonia',pelo=AP,ojos=OJ('#ffb81a','#fffad0','#8a4a04'),fleco='rizado',nuca='bobr',lados='rizo',L=78,manga=('nada',None,GO),brazo='lado',boca='sonrisa')
pzs('apolonia',piernas=lambda p,w,g:piernas(p,'piel',None,'sandalia',GO),falda=lambda p,w,g:falda(p,'plisada',TUN,w,GO),tocado=lambda p,w,g:(laurel(p),solecito(p,82,22,9,8)))
@pieza('apolonia','torso')
def _(p,w,g): torso(p,TUN); p.vol(p.taper([(62,92),(76,102),(94,111)],(7,7,7)),GO,2); cuello(p,'tubo',TUN); cinto(p,GO,111,RJ,3)
def lira(p,x,y,k,pal=GO,cu='#ffffff'):
    with p.tf((0,0),0,(x,y),k):
        for f in(-1,1): m=p.taper([(f*3,28),(f*20,20),(f*22,-2),(f*13,-18),(f*20,-34),(f*28,-32)],(7,8,8,6,5,2)); p.vol(m,pal,2)
        for d in(-9,-4.5,0,4.5,9): p.put(p.line([(d,-19),(d*.8,24)]),cu)
        m=p.taper([(-18,-20),(18,-20)],(5,5)); p.vol(m,pal,1); m=p.disc(0,26,11,7); p.vol(m,pal,2); q=p.disc(0,26,3.4); p.vol(q,RJ,1)
@pieza('apolonia','mano2')
def _(p,w,g): lira(p,16,92,.86); mano(p,22,111,SK1,6)
@pieza('apolonia','arma')
def _(p,w,g):   # arco de sol
    m=p.taper([(136,176),(158,150),(152,122),(138,111),(152,98),(158,66),(136,38)],(2,7,8,7,8,7,2)); p.vol(m,GO,2); p.put(p.line([(136,176),(128,108),(136,38)]),'#fff8d0'); solecito(p,146,110,9,8)
    m=p.taper([(108,108),(176,108)],(3,3)); p.part(m,'#ffd83a',GO[3]); q=p.poly([(174,100,c),(192,108,c),(174,116,c),(178,108,c)]); p.vol(q,('#ffffff','#fff0a0','#ffb83a','#a05a0a'),1)
@pieza('apolonia','emblema')
def _(p,w,g):   # sol radiante con cara de laurel
    cx,cy=80,36
    for i in range(16):
        with p.tf((cx,cy),i*22.5): L=134 if i%2==0 else 112; q=p.poly([(cx-13,cy-60,c),(cx-9,cy-86),(cx+(6 if i%2 else 0),cy-100),(cx,cy-L,c),(cx+9,cy-86),(cx+13,cy-60,c)]); p.vol(q,('#fff4a0','#ffb82a','#e07a14','#7a3a06') if i%2==0 else ('#ffe09a','#ff8a2a','#c8540e','#6e2404'),2)
    m=p.disc(cx,cy,70); p.vol(m,('#ffc890','#ff8a3a','#d85a1a','#7a2806'),5); q=p.disc(cx,cy,56); p.put(q&~ero(q,2),'#ffd83a')
    for f in(-1,1):
        for i in range(7): r=math.radians(20+i*21); hoja(p,cx+f*math.sin(r)*55,cy+math.cos(r)*55,22,90-f*(20+i*21)-f*60,GO,.36)
# ================= ADAMA, puños del bosque
AD=('#fff2b0','#f0cc68','#c0923a','#74501a')
ficha('adama',pelo=AD,ojos=OJ('#a8c83a','#f0ffb0','#3e5210'),fleco='mechudo',nuca='bobp',manga=('nada',None,BLA),brazo='lado',boca='dientes',pest=0,ang=2.3)
pzs('adama',piernas=lambda p,w,g:(piernas(p,'piel',None,'descalza',None),[p.vol(p.taper([(x-8,134+k*3),(x+8,133+k*3)],(3.4,3.4)),BLA,1) for x in(66,94) for k in(0,1)]))
@pieza('adama','falda')
def _(p,w,g):
    m=p.poly([(62,106,c),(98,106,c),(101,116),(80,124),(59,116)]); p.vol(m,SK1,1)
    for i,(x,a) in enumerate(((58,118),(66,106),(74,96),(82,88),(90,80),(98,68),(104,58))): hoja(p,x,109,19,a+math.sin(w+i)*4,VO if i%2 else ('#c8f08a','#6cbc46','#3c8232','#1e4a20'),.44)
@pieza('adama','torso')
def _(p,w,g):
    m=torso(p,SK1); p.put(p.taper([(80,104),(80,107)],(1.4,1.4)),SK1[3]); [p.vol(p.poly(g2(f)([(78,96,c),(66,92,c),(60,98),(66,105),(76,103)])),VO,1) for f in(-1,1)]; [hoja(p,X,98,11,a) for X,a in((78,170),(82,10))]; p.ln([(66,93),(72,89)],BR[1]); cinto(p,BR,110,None,2.6)
@pieza('adama','tocado')
def _(p,w,g): hoja(p,92,24,26,-58); hoja(p,90,26,18,-20); q=p.taper([(84,30),(91,25)],(3,3)); p.vol(q,VO,1)
def punotronco(p,x,y,k,f=1):
    with p.tf((0,0),0,(x,y),k):
        m=p.poly([(-15,-10),(-2,-16),(13,-12),(17,2),(12,14),(-9,15),(-17,4)]); p.vol(m,MAD,3)
        for i in range(4): q=p.disc(-11.5+i*8,-8,5,6); p.vol(q,MAD,1); p.put(p.disc(-11.5+i*8,-8,2.4,3)&~p.disc(-11.5+i*8,-8,1.2,1.7),MAD[3])
        q=p.taper([(-15,6),(-4,4),(4,8)],(7,7,6)); p.vol(q,MAD,1); q=p.poly([(-12,13,c),(12,13,c),(10,24,c),(-10,24,c)]); p.vol(q,MAD,1)
        [hoja(p,a,b,11,r) for a,b,r in((-14,16,150),(12,17,20),(2,20,80))]
pzs('adama',arma2=lambda p,w,g:punotronco(p,142,106,1.5),mano2=lambda p,w,g:punotronco(p,16,106,1.32))
@pieza('adama','emblema')
def _(p,w,g):   # arbol de la vida
    m=p.poly([(30,135,c),(58,110),(62,60),(56,20),(104,20),(98,60),(102,110),(130,135,c)]); p.vol(m,MAD,5); q=p.disc(80,84,10,13); p.part(q,MAD[3]); p.put(p.disc(80,84,6,9),'#ffe27a')
    for i,(x,y,r) in enumerate(((-24,36,34),(184,36,34),(-6,-14,40),(166,-14,40),(38,-50,42),(122,-50,42),(80,-74,38),(80,-10,56))):
        al=p.disc(x,y,r*.76)
        for k in range(9): t=k*TAU/9+i; al|=p.disc(x+math.cos(t)*r*.66,y+math.sin(t)*r*.56,r*.42)
        p.vol(al,('#c8f08a','#6cbc46','#3c8232','#1e4a20') if i%2 else ('#a8dc6a','#52a03c','#2c6a2a','#163c18'),5)
    for x,y in((-30,30),(8,-30),(50,-70),(112,-60),(160,-24),(190,40),(30,-10),(134,-4)): q=p.disc(x,y,7); p.vol(q,RJ,2); p.put(p.disc(x-2.4,y-2.4,1.6),'#ffffff'); hoja(p,x+1,y-6,8,-40)
# ================= SUSANOA, katana de tormenta
IN=('#8a82e0','#4a42a0','#2e2870','#14103a'); KIN=('#5a68b0','#28326c','#181f48','#0a0d24')
ficha('susanoa',pelo=IN,ojos=OJ('#ff3040','#ffc4b4','#6a0814'),fleco='picos',atras='colaluenga',manga=('ancha',KIN,None),brazo='cadera',boca='colmillo',pest=0,ang=2.5)
pzs('susanoa',piernas=lambda p,w,g:piernas(p,'medias',BLA,'sandalia',NE),falda=lambda p,w,g:falda(p,'hakama',KIN,w))
@pieza('susanoa','torso')
def _(p,w,g): torso(p,KIN); cuello(p,'kimono',BLA); m=p.poly([(58,104,c),(102,104,c),(103,114,c),(57,114,c)]); p.vol(m,RJ,2); q=p.taper([(66,109),(94,109)],(3,3)); p.vol(q,GO,1); q=p.taper([(56,118),(26,128),(4,132)],(6,6,5)); p.vol(q,NE,1); q=p.taper([(56,118),(50,120)],(8,8)); p.vol(q,GO,1)
@pieza('susanoa','tocado')
def _(p,w,g):   # cordon rojo y blanco, flor blanca
    for k in range(4): x,y=lerp((52,14),(66,8),k/3); q=p.disc(x,y,4.4); p.vol(q,RJ if k%2 else BLA,1)
    s=math.sin(w)*2
    for d in(0,6): P=[(56,14),(46-d,28),(40-d+s,46)]; q=p.taper(P,(2.6,2.6,2.6)); p.vol(q,RJ,1); q=p.disc(40-d+s,48,3); p.vol(q,GO,1)
    flor(p,64,14,10,BLA); 
    for f in(-1,1): q=p.taper(gc(f)([(66,28),(56,12),(58,-8)]),(8,7,1)); p.vol(q,GO,1)
def katana(p,L=1.,pal=AG,mg=RJ):
    m=p.taper([(136,98),(140,40),(150,-40*L)],(9,8,1.5)); p.vol(m,pal,2); Q=p.cur([(134,98),(138,40),(147,-34*L)]); p.put(p.line([tuple(a) for a in Q[::8]]),'#ffffff',m)
    q=p.taper([(128,99),(146,100)],(6,6)); p.vol(q,GO,1); q=p.taper([(137,102),(136,132)],(7,6)); p.vol(q,mg,1); [p.put(p.poly([(134,y,c),(137,y-2.6,c),(140,y,c),(137,y+2.6,c)]),'#ffffff') for y in(107,114,121,128)]
@pieza('susanoa','arma')
def _(p,w,g): katana(p,1.15,('#ffffff','#b8d8ff','#6a9ae0','#1e3a7a')); rayo(p,[(142,60),(154,50),(146,36),(162,24)],3,('#ffffff','#8ad0ff','#3a8ae0','#123a7a')); rayo(p,[(143,14),(132,4),(142,-8),(134,-22)],3,('#ffffff','#8ad0ff','#3a8ae0','#123a7a'))
@pieza('susanoa','emblema')
def _(p,w,g):   # dragon de tormenta enroscado
    DR=('#8ab8ff','#3a68d8','#223f94','#0e1c4a'); s=math.sin(w)*2
    P=[(150,120),(196,84),(186,20),(120,-34),(40,-42),(-24,0),(-34,60),(2,100)]; m=p.taper(P,(12,26,32,34,34,32,26,4)); p.vol(m,DR,5); Q=p.cur(P)
    for i in range(10,len(Q)-12,9):
        a,b=Q[i],Q[i+2]; d=(b-a)/(np.linalg.norm(b-a)+1e-6); n=np.array((d[1],-d[0])); r=15; q=p.poly([(a[0]+n[0]*r-d[0]*7,a[1]+n[1]*r-d[1]*7,c),(a[0]+n[0]*(r+13),a[1]+n[1]*(r+13),c),(a[0]+n[0]*r+d[0]*7,a[1]+n[1]*r+d[1]*7,c)]); p.vol(q,GO,1); p.put(p.line([tuple(a-n*13),tuple(a-n*4)]),DR[3],m)
    with p.tf((0,0),0,(150,-20+s)):   # cabeza
        for f in((0,0),(16,4)): q=p.taper([(20+f[0],-20),(24+f[0],-42),(44+f[0],-58)],(8,7,1)); p.vol(q,GO,1)
        m=p.poly([(-24,-6),(-6,-26),(24,-26),(42,-10),(70,0),(76,12),(62,18),(34,16),(20,30),(-10,28)]); p.vol(m,DR,4); q=p.poly([(22,18),(60,22),(66,30),(40,36),(16,32)]); p.vol(q,DR,2); [p.part(p.poly([(x,15,c),(x+7,15,c),(x+3,25,c)]),'#ffffff') for x in(34,46,58)]
        q=p.disc(26,-6,6.4,5); p.part(q,'#ff3040'); p.put(p.disc(27,-6,2.4),'#ffffff'); q=p.taper([(66,2),(84,-6),(96,8+s)],(3,3,1)); p.vol(q,GO,1); [p.vol(p.taper([(-10,y),(-30,y+4),(-44,y-4+s)],(8,7,1)),BLA,1) for y in(-8,6,18)]
# ================= DULCE, repostera
ME=('#d8fff0','#8aeccb','#4cb898','#1e6a58'); RP=('#ffe0ec','#ffa6c4','#e06c98','#8a2e54'); CHO=('#c08a64','#80502e','#54321a','#2c180c')
ficha('merengue',pelo=ME,ojos=OJ('#ff7ab0','#ffe4f0','#8a1e54'),fleco='recto',atras='coletas',manga=('globo',RP,BLA,None),brazo='lado',boca='sonrisa')
pzs('merengue',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',RP))
@pieza('merengue','falda')
def _(p,w,g): falda(p,'corta',RP,w,BLA); m=p.poly([(68,107,c),(92,107,c),(98,122),(90,130),(80,132),(70,130),(62,122)]); p.vol(m,BLA,2); corazon(p,80,120,.8,RP)
@pieza('merengue','torso')
def _(p,w,g): torso(p,RP); m=p.poly([(70,93,c),(90,93,c),(91,111,c),(69,111,c)]); p.vol(m,BLA,1); cuello(p,'redondo',BLA); moño(p,80,98,.9,RP,1); cinto(p,BLA,111,None,3)
def gorro_chef(p,pal=BLA,x=80,y=10,k=1.):
    with p.tf((0,0),0,(x,y),k):
        m=p.disc(0,-10,20,15)|p.disc(-20,-2,14,12)|p.disc(20,-2,14,12)|p.disc(-9,-16,13,11)|p.disc(10,-17,13,11); p.vol(m,pal,4); [p.put(p.line(P),pal[2],m) for P in([(-12,8),(-14,-6)],[(0,8),(0,-8)],[(12,8),(14,-6)])]; q=p.poly([(-25,6,c),(25,6,c),(24,18,c),(-24,18,c)]); p.vol(q,pal,2)
@pieza('merengue','tocado')
def _(p,w,g): chongos(p,ME,52,30,11,RP); gorro_chef(p,BLA,82,10,1.05); q=p.taper([(58,25),(82,28),(106,25)],(4,4,4)); p.vol(q,RP,1); fresa(p,82,24,6)
def fresa(p,x,y,r):
    m=p.poly([(x-r,y-r*.5),(x,y-r*.9),(x+r,y-r*.5),(x+r*.6,y+r*.6),(x,y+r*1.2),(x-r*.6,y+r*.6)]); p.vol(m,RJ,max(1,round(r/6))); [p.dot(x+a*r,y+b*r,'#ffe27a') for a,b in((-.4,0),(.4,0),(0,.4),(0,-.3))]; [p.vol(p.poly([(x,y-r*.6,c),(x+math.cos(math.radians(a))*r*.9,y-r*.6+math.sin(math.radians(a))*r*.7,c),(x+2,y-r*.4,c)]),VO,1) for a in(200,270,340)]
@pieza('merengue','mano2')
def _(p,w,g):   # rebanada de pastel
    m=p.poly([(0,84,c),(40,90,c),(40,110,c),(0,104,c)]); p.vol(m,('#fff4d0','#ffdf9a','#e0ac5a','#94642a'),2); q=p.poly([(0,92,c),(40,98,c),(40,102,c),(0,96,c)]); p.put(q,RJ[1]); q=p.poly([(-2,80),(8,74),(34,80),(42,88),(40,94),(32,91),(24,95),(16,88),(8,92),(0,87)]); p.vol(q,RP,2); fresa(p,18,72,8); mano(p,24,112,SK1,6)
@pieza('merengue','arma')
def _(p,w,g):   # cuchara gigante con merengue
    m=p.taper([(138,152),(138,40)],(7,8)); p.vol(m,WD,2); m=p.disc(138,14,24,32); p.vol(m,WD,3); q=p.disc(138,14,18,26); p.vol(q,('#a06a3a','#6e4222','#4a2a14','#2a160a'),2)
    q=p.poly([(118,18),(122,-6),(130,-20),(136,-38),(142,-44,c),(143,-30),(152,-16),(158,0),(158,20),(138,28)]); p.vol(q,BLA,3); [p.put(p.line(P),BLA[3],q) for P in([(122,6),(138,12),(155,2)],[(128,-12),(140,-6),(150,-14)])]; [p.put(p.taper([(x,y),(x+3,y+2)],(2,2)),cc,q) for x,y,cc in((130,2,'#ff7ab0'),(146,8,'#4ac0ff'),(138,-22,'#ffd23a'),(127,17,'#8ae06a'),(149,-6,'#c08aff'))]
@pieza('merengue','emblema')
def _(p,w,g):   # pastel gigante de tres pisos
    for (x0,x1,y0,y1,P2,P3) in((-30,190,54,130,CHO,RP),(2,158,-8,58,RP,BLA),(32,128,-62,-4,('#fff4d0','#ffdf9a','#e0ac5a','#94642a'),RP)):
        m=p.poly([(x0,y0+8,c),(x0+8,y0,c),(x1-8,y0,c),(x1,y0+8,c),(x1,y1,c),(x0,y1,c)]); p.vol(m,P2,4); n=int((x1-x0)/22); q=p.poly([(x0-4,y0+8,c),(x0+6,y0-6,c),(x1-6,y0-6,c),(x1+4,y0+8,c),(x1+4,y0+12,c),(x0-4,y0+12,c)])
        for i in range(n): x=x0+(i+.5)*(x1-x0)/n; q|=p.taper([(x,y0+8),(x,y0+16+(i%3)*7)],(16,12))
        p.vol(q,P3,2); [fresa(p,x0+(i+.5)*(x1-x0)/6,y0-12,8) if i%2==0 else p.vol(p.disc(x0+(i+.5)*(x1-x0)/6,y0-9,8),BLA,2) for i in range(6)]
    for x in(56,80,104): q=p.taper([(x,-94),(x,-72)],(6,6)); p.vol(q,('#ffffff','#8ad4ff','#4a9ae0','#1e4a8a'),1); s=math.sin(w*2+x)*1.5; q=p.taper([(x,-96),(x+s,-104),(x+s*1.6,-114)],(6,8,1)); p.part(q,'#ff9a2a','#a03a0a'); p.put(p.taper([(x,-98),(x+s,-106)],(3,2)),'#fff0a0')
# ================= COSMO, astronauta
LL=('#f0dcff','#c8a4f0','#9270c8','#4c3478'); NJ=('#ffd0a0','#ff8a2a','#c85a10','#6a2a06'); TRA=('#ffffff','#f0f2f8','#c0c6d8','#747c98')
ficha('cosmo',pelo=LL,ojos=OJ('#b06aff','#f0dcff','#3e147a'),fleco='recto',nuca='bob',manga=('larga',TRA,NJ,NJ),brazo='lado',boca='sonrisa')
@pieza('cosmo','piernas')
def _(p,w,g): piernas(p,'pantalon',TRA,'bota',NJ); [p.vol(p.taper([(x-9,122),(x+9,122)],(4.6,4.6)),NJ,1) for x in(66,94)]
pzs('cosmo',detras=lambda p,w,g:[(p.vol(p.poly([(X-9,88,c),(X+9,88,c),(X+10,122,c),(X-10,122,c)]),AG,2),p.vol(p.poly([(X-7,122,c),(X+7,122,c),(X+10,130,c),(X-10,130,c)]),NJ,1)) for X in(54,106)])
@pieza('cosmo','torso')
def _(p,w,g):
    torso(p,TRA); m=p.poly([(68,97,c),(92,97,c),(92,109,c),(68,109,c)]); p.vol(m,AG,1); [p.put(p.disc(x,101,1.8),cc) for x,cc in((73,'#ff4a5a'),(80,'#ffd23a'),(87,'#4ad070'))]; p.put(p.caja(71,105,89,107),'#2fb4d8'); cinto(p,NJ,112,GO,3); m=p.poly([(62,88,c),(98,88,c),(100,95,c),(60,95,c)]); p.vol(m,NJ,1)
@pieza('cosmo','tocado')
def _(p,w,g):   # casco de cristal con aro
    m=p.disc(82,46,45,46); a=m&~p.disc(82,49,37,36); p.vol(a,TRA,4); q=p.disc(82,49,37,36); p.put(q&~p.disc(82,49,35,34),NJ[1]); p.put(p.taper([(54,34),(60,22),(72,15)],(4,5,2)),'#ffffff',q); p.put(p.taper([(108,64),(112,56)],(3,2)),'#ffffff',q)
    for f in(-1,1): q=p.disc(82+f*43,50,8,11); p.vol(q,NJ,2); q=p.disc(82+f*46,50,4,6); p.vol(q,TRA,1)
    q=p.taper([(82,4),(82,-10)],(4,3)); p.vol(q,AG,1); q=p.disc(82,-13,5); p.vol(q,('#ffffff','#ff5a6a','#c8283e','#6a0a1a'),1)
@pieza('cosmo','arma')
def _(p,w,g):   # pistola de rayos gigante
    with p.tf((138,111),-10):
        m=p.poly([(131,108,c),(145,104,c),(148,130,c),(135,133,c)]); p.vol(m,NJ,2); m=p.poly([(127,104,c),(150,104,c),(152,60),(146,44,c),(131,44,c),(125,60)]); p.vol(m,TRA,3); q=p.disc(139,74,8,12); p.vol(q,('#e0ffff','#4ad8f0','#2090c0','#0e3e6a'),2)
        for k,y in enumerate((38,24,10)): q=p.taper([(127+k*2.4,y),(150-k*2.4,y)],(7,7)); p.vol(q,NJ,1); q=p.taper([(138.6,y-4),(138.6,y-10)],(7,7)); p.vol(q,TRA,1)
        q=p.disc(138.6,-10,9); p.vol(q,('#e0ffff','#4ad8f0','#2090c0','#0e3e6a'),2); q=p.taper([(152,84),(162,70),(158,54)],(5,6,3)); p.vol(q,NJ,1)
def planeta(p,x,y,r,pal,an=None,rot=-18,cr=1):
    if an:
        with p.tf((x,y),rot): a=p.disc(x,y,r*1.75,r*.46)&~p.disc(x,y,r*1.36,r*.27); p.vol(a,an,1)
    m=p.disc(x,y,r); p.vol(m,pal,max(2,round(r/9)))
    if cr: [p.put(p.disc(x+a*r,y+b*r,k*r,k*r*.8),pal[2],m) for a,b,k in((-.4,-.3,.2),(.3,.2,.26),(-.2,.5,.14),(.5,-.4,.12))]
    if an:
        with p.tf((x,y),rot): a=(p.disc(x,y,r*1.75,r*.46)&~p.disc(x,y,r*1.36,r*.27)); 
        with p.tf((x,y),rot): b=p.poly([(x-r*2,y,c),(x+r*2,y,c),(x+r*2,y+r,c),(x-r*2,y+r,c)])
        p.vol(a&b,an,1)
@pieza('cosmo','emblema')
def _(p,w,g):   # planeta gigante con anillo, luna y cohete
    planeta(p,80,24,78,('#d8b4ff','#8a5ad8','#5a38a0','#24124e'),('#fff0c0','#f2b85a','#b87a2a','#5e380e'),-16); planeta(p,-36,-40,17,('#ffffff','#d8dce8','#a0a8c0','#50586e'))
    with p.tf((190,-34),38):
        for f in(-1,1): q=p.poly([(190+f*9,-24,c),(190+f*24,-6,c),(190+f*20,4,c),(190+f*8,-8,c)]); p.vol(q,NJ,1)
        q=p.taper([(190,-6),(190,8),(190+math.sin(w*3)*2,24)],(14,12,1)); p.part(q,'#ffb02a','#a03a0a'); p.put(p.taper([(190,-6),(190,10)],(7,2)),'#fff6b0'); m=p.poly([(178,-8,c),(202,-8,c),(204,-36),(190,-72,c),(176,-36)]); p.vol(m,TRA,2); q=p.poly([(181,-48),(190,-72,c),(199,-48),(190,-46)]); p.vol(q,NJ,1); q=p.disc(190,-32,6); p.vol(q,('#e0ffff','#4ad8f0','#2090c0','#0e3e6a'),1)
# ================= MORGANA, bruja
TE=('#4ab8c4','#1f6a80','#12465a','#06202e'); BRU=('#5e5478','#2c2540','#1a1528','#0a0812'); PUM=('#ffce7a','#ff942a','#c85e12','#662a06')
ficha('morgana',pelo=TE,ojos=OJ('#ffa02a','#fff0b0','#7a3204'),fleco='lado',atras='ondas',lados='ondas',L=86,manga=('ancha',BRU,PUM),brazo='lado',boca='colmillo',ang=2.2)
pzs('morgana',piernas=lambda p,w,g:piernas(p,'medias',NE,'botin',BRU),falda=lambda p,w,g:falda(p,'picos',BRU,w,PUM))
@pieza('morgana','torso')
def _(p,w,g): torso(p,BRU); [(p.ln([(74,96+k*4),(86,98+k*4)],PUM[1]),p.ln([(86,96+k*4),(74,98+k*4)],PUM[1])) for k in range(3)]; cuello(p,'tubo',PUM); cinto(p,PUM,111,GO,3)
@pieza('morgana','tocado')
def _(p,w,g):   # sombrero de bruja torcido
    s=math.sin(w)*2
    m=p.poly([(32,36,c),(48,24),(82,26),(116,22),(134,33,c),(116,40),(82,42),(50,42)]); p.vol(m,BRU,3); p.put(p.line([(38,36),(60,39),(82,40),(108,38),(128,33)]),PUM[1],m)
    m=p.poly([(56,31,c),(62,8),(74,-20),(60+s,-42),(36+s,-44,c),(62+s,-56),(88,-40),(98,-12),(108,30,c),(82,34)]); p.vol(m,BRU,4); [p.put(p.line(P),BRU[3],m) for P in([(74,-20),(84,-16),(94,-22)],[(68,-4),(78,0),(88,-4)])]
    q=p.taper([(57,26),(82,31),(107,25)],(8,8.4,8)); p.vol(q,PUM,2); m=p.poly([(75,22,c),(89,22,c),(89,36,c),(75,36,c)]); p.vol(m&~ero(m,3),GO,1); q=p.taper([(36+s,-42),(33+s,-32)],(1.6,1.6)); p.vol(q,GO,1); estrella(p,33+s,-27,7,GO)
@pieza('morgana','arma')
def _(p,w,g):   # escoba gigante
    m=p.taper([(136,168),(139,120),(137,60),(139,34)],(6,7,7,7)); p.vol(m,WD,2); q=p.poly([(130,38,c),(147,38,c),(158,10),(154,-24),(160,-42,c),(149,-34,c),(144,-50,c),(137,-36,c),(130,-50,c),(126,-34,c),(116,-42,c),(121,-20),(119,8)]); p.vol(q,('#ffe08a','#e0a83a','#a8701c','#5c380c'),4); [p.put(p.line(P),'#5c380c',q) for P in([(134,34),(128,4),(124,-30)],[(139,34),(138,0),(137,-32)],[(144,34),(150,2),(152,-28)])]; q=p.taper([(128,34),(149,34)],(7,7)); p.vol(q,PUM,1)
@pieza('morgana','emblema')
def _(p,w,g):   # luna menguante con caldero burbujeante
    m=p.disc(80,20,96)&~p.disc(116,2,78); p.vol(m,('#fff8d0','#ffdf7a','#e0aa3a','#7a5210'),6); [p.put(p.disc(x,y,r),'#e0aa3a',m) for x,y,r in((10,20,9),(24,66,7),(20,-20,6),(60,98,8))]
    m=p.poly([(118,66,c),(202,66,c),(212,92),(198,122),(160,132),(122,122),(108,92)]); p.vol(m,NE,5); q=p.disc(160,66,46,10); p.vol(q,NE,2); q=p.disc(160,65,38,7); p.part(q,'#6ae83a','#1e5a14'); s=math.sin(w*2)*2
    for x,y,r in((138,58+s,9),(158,50-s,12),(180,58+s,8),(150,34-s,6),(172,30+s,8),(162,12-s,5)): q=p.disc(x,y,r); p.part(q,'#8af05a','#1e5a14'); p.put(p.disc(x-r*.3,y-r*.3,r*.3),'#ffffff')
    for x,y,f in((-20,-70,1),(40,-96,-1)): murci(p,x,y,1.1,w,NE)
def murci(p,x,y,k,w=0,pal=NE,oj='#ff3040'):
    s=math.sin(w*2+x)*4
    with p.tf((0,0),0,(x,y),k):
        for f in(-1,1): m=p.poly([(f*3,-3,c),(f*14,-14-s),(f*32,-12-s,c),(f*28,2),(f*22,-2,c),(f*18,7),(f*12,1,c),(f*6,8),(f*2,5,c)]); p.vol(m,pal,1)
        m=p.disc(0,1,7,8); p.vol(m,pal,1); [p.vol(p.poly([(f*2,-5,c),(f*6,-12,c),(f*7,-3,c)]),pal,1) for f in(-1,1)]; [p.put(p.disc(f*2.6,0,1.4),oj) for f in(-1,1)]
# ================= NOVA, mecha
CEL=('#e4f6ff','#a4d4f4','#6aa4d4','#2c5a88'); RM=('#ffe0ee','#ff9ac4','#e0609a','#8a2456'); CIA=('#ffffff','#5af0ff','#1ab0e0','#0a4a78')
ficha('nova',pelo=CEL,ojos=OJ('#ff5ab0','#ffe0f4','#8a1458'),fleco='recto',nuca='bob',manga=('metal',TRA,RM),brazo='cadera',boca='sonrisa')
pzs('nova',piernas=lambda p,w,g:piernas(p,'mallas',RM,'metal',TRA,suela=RM))
@pieza('nova','falda')
def _(p,w,g):
    m=p.poly([(62,106,c),(98,106,c),(100,118),(80,126,c),(60,118)]); p.vol(m,NE,1)
    for f in(-1,1): m=p.poly(g2(f)([(66,105,c),(52,108),(44,126,c),(58,131,c),(68,120)])); p.vol(m,TRA,2); q=p.poly(g2(f)([(49,122,c),(60,126,c),(58,131,c),(44,126,c)])); p.vol(q,RM,1)
@pieza('nova','torso')
def _(p,w,g): torso(p,TRA); m=p.poly([(62,92,c),(98,92,c),(94,104),(80,110,c),(66,104)]); p.vol(m,RM,2); q=p.disc(80,100,5.4); p.vol(q,TRA,1); q=p.disc(80,100,3.6); p.part(q,CIA[1],CIA[3]); p.dot(79,99,'#ffffff'); cinto(p,NE,112,CIA,3); cuello(p,'alto',TRA)
pzs('nova',frente=lambda p,w,g:[(hombrera(p,TRA,f,'placa',50,95,1.25),p.vol(p.poly(g2(f)([(42,92,c),(40,82,c),(50,88,c)])),RM,1)) for f in(-1,1)])
@pieza('nova','tocado')
def _(p,w,g):
    s=math.sin(w*2)*2
    for f in(-1,1):
        X=52 if f<0 else 112; q=p.disc(X,46,9,12); p.vol(q,TRA,2); q=p.disc(X,46,5,7); p.vol(q,CIA,1); G=gc(f); q=p.taper(G([(52,36),(44,16),(48+s,-2)]),(3,2.6,2)); p.vol(q,AG,1); X2=G([(48+s,-6)])[0]; q=p.disc(X2[0],X2[1],9)
        for k in range(8): t=k*TAU/8; q|=p.disc(X2[0]+math.cos(t)*7,X2[1]+math.sin(t)*7,4)
        p.vol(q,RM,2)
    m=p.taper([(56,38),(68,30),(82,28),(96,30),(108,38)],(4,5,5,5,4)); p.vol(m,TRA,1); q=p.poly([(77,28,c),(87,28,c),(82,18,c)]); p.vol(q,CIA,1)
@pieza('nova','arma2')
def _(p,w,g):   # canon de brazo
    with p.tf((138,111),0):
        m=p.poly([(118,92,c),(150,90,c),(160,96),(160,122),(150,128,c),(118,126,c)]); p.vol(m,TRA,4); q=p.poly([(124,98,c),(146,96,c),(146,103,c),(124,105,c)]); p.vol(q,RM,1); q=p.disc(161,109,8,16); p.vol(q,NE,2); q=p.disc(163,109,5,11); p.part(q,CIA[1],CIA[3]); p.put(p.disc(163,107,2.4,5),'#ffffff'); [p.put(p.line([(x,112),(x,122)]),TRA[3]) for x in(128,134,140)]
@pieza('nova','emblema')
def _(p,w,g):   # alas mecanicas con propulsores
    for f in(-1,1):
        G=g2(f)
        for i,(a,b) in enumerate((((40,-50),(4,-104)),((26,-26),(-34,-70)),((18,2),(-54,-22)),((22,30),(-52,26)),((30,54),(-34,68)))):
            m=p.poly(G([(62,40+i*6,c),(a[0],a[1],c),(b[0],b[1],c),(b[0]+8,b[1]+22,c),(a[0]+6,a[1]+26),(62,56+i*6,c)])); p.vol(m,TRA if i%2==0 else RM,3); q=p.taper(G([(b[0]+5,b[1]+10),(a[0]+4,a[1]+12)]),(3,3)); p.part(q,CIA[1],CIA[3])
        q=p.disc(*G([(52,58)])[0],20,22); p.vol(q,TRA,4); q=p.disc(*G([(52,58)])[0],11,12); p.vol(q,CIA,2); x,y=G([(40,92)])[0]; q=p.poly([(x-12,y-14,c),(x+12,y-14,c),(x+15,y+8,c),(x-15,y+8,c)]); p.vol(q,NE,2); s=math.sin(w*3)*4; q=p.taper([(x,y+8),(x,y+26),(x,y+44+s)],(24,16,1)); p.part(q,CIA[1],CIA[3]); p.put(p.taper([(x,y+8),(x,y+30)],(11,2)),'#ffffff')
# ================= MEI, abanicos
HF=('#ff9a7a','#d8303a','#981a2a','#4e0a16')
ficha('mei',pelo=PN,ojos=OJ('#ffa42a','#fff0b8','#8a2a04'),fleco='recto',atras='liso',manga=('ancha',HF,GO),brazo='lado',boca='sonrisa')
pzs('mei',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',HF),falda=lambda p,w,g:falda(p,'recta',HF,w,GO))
@pieza('mei','torso')
def _(p,w,g): torso(p,HF); cuello(p,'kimono',GO); m=p.poly([(58,104,c),(102,104,c),(103,114,c),(57,114,c)]); p.vol(m,GO,2); m=p.taper([(80,112),(78,126),(80,140)],(6,7,6)); p.vol(m,BLA,1); q=p.disc(80,109,4); p.vol(q,HF,1)
def abanico(p,x,y,R,rot,pal=HF,bor=GO,n=7,ab=150):
    a0=-90-ab/2; f=lambda a,r:(x+math.cos(math.radians(a))*r,y+math.sin(math.radians(a))*r)
    with p.tf((x,y),rot):
        P=[(x,y,c)]+[f(a0+ab*i/12,R)+((c,) if i in(0,12) else ()) for i in range(13)]; m=p.poly(P); p.vol(m,pal,max(2,round(R/22))); b=m&~p.disc(x,y,R*.86); p.put(ero(b,1),bor[1]); b=m&p.disc(x,y,R*.42); p.put(b&~ero(b,1),bor[1]); p.put(b,mz(pal[2],pal[3],.3))
        for i in range(n+1): p.put(p.line([(x,y),f(a0+ab*i/n,R)]),pal[3],m)
        for i in range(n): q=p.disc(*f(a0+ab*(i+.5)/n,R*.66),R*.075); p.put(q,bor[1],m)
        q=p.disc(x,y,max(3,R*.09)); p.vol(q,bor,1)
@pieza('mei','tocado')
def _(p,w,g):
    chongos(p,PN,56,14,13)
    for f in(-1,1): X=56 if f<0 else 107; q=p.disc(X,14,6); p.vol(q,GO,1); q=p.disc(X,14,2.6); p.vol(q,HF,1); s=math.sin(w*2+f)*1.5; q=p.taper([(X+f*-0+f*8,22),(X+f*10+s,36),(X+f*10+s,46)],(2.4,2.4,2.4)); p.vol(q,GO,1); q=p.disc(X+f*10+s,48,3); p.vol(q,HF,1)
    flor(p,82,22,8,RS)
pzs('mei',arma=lambda p,w,g:abanico(p,146,114,56,30),mano2=lambda p,w,g:(abanico(p,20,106,50,-22),mano(p,22,110,SK1,6)))
pzs('mei',emblema=lambda p,w,g:([abanico(p,80,96,L,r,P,GO,8,ab) for L,r,P,ab in((168,-62,('#ffd0a0','#f08a3a','#b8561e','#5e2406'),74),(168,62,('#ffd0a0','#f08a3a','#b8561e','#5e2406'),74),(176,0,HF,84))],[flor(p,x,y,11,RS) for x,y in((-50,70),(210,70))]))
# ================= CARMIN, reina de corazones
ficha('carmin',pelo=PN,ojos=OJ('#ff2a4a','#ffd0d4','#6a0416'),fleco='partido',atras='coletasr',manga=('globo',RJ,GO,BLA),brazo='lado',boca='sonrisa',ang=2.4)
pzs('carmin',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',RJ))
@pieza('carmin','falda')
def _(p,w,g):
    m=falda(p,'larga',RJ,w,GO); [p.put(p.poly([(80+a*.7,107,c),(80+(a+9)*.7,107,c),(80+(a+9)*2,146,c),(80+a*2,146,c)]),BLA[1],ero(m,2)) for a in(-24,-4.5,15)]
    for x,y in((58,126),(80,130),(102,126)): corazon(p,x,y,.8,RJ if x==80 else BLA)
@pieza('carmin','torso')
def _(p,w,g): torso(p,RJ); q=p.poly([(72,92,c),(88,92,c),(84,111,c),(76,111,c)]); p.vol(q,BLA,1); corazon(p,80,100,.7,RJ); cinto(p,GO,111,None,3); 
@pieza('carmin','cuello')
def _(p,w,g): [p.vol(p.poly(g2(f)([(72,95,c),(56,90,c),(44,74,c),(58,78),(70,86)])),BLA,2) for f in(-1,1)]
@pieza('carmin','tocado')
def _(p,w,g):
    chongos(p,PN,56,16,12,RJ); m=p.poly([(62,28,c),(60,2,c),(70,12),(82,-10,c),(94,12),(104,2,c),(102,28,c),(82,32)]); p.vol(m,GO,3); corazon(p,82,18,.8,RJ); [p.vol(p.disc(x,y,3.4),BLA,1) for x,y in((60,1),(82,-12),(104,1))]
@pieza('carmin','arma')
def _(p,w,g):   # cetro de corazon
    m=p.taper([(138,156),(138,34)],(6,6)); p.vol(m,GO,2); [p.vol(p.taper([(133,y),(143,y)],(5,5)),RJ,1) for y in(140,80,44)]; corazon(p,138,8,4.2,RJ); corazon(p,138,6,2.2,('#ffe0e6','#ff8a9a','#e04a5e','#8a1428')); m=p.poly([(128,-18,c),(126,-34,c),(133,-28),(138,-40,c),(143,-28),(150,-34,c),(148,-18,c)]); p.vol(m,GO,1)
def naipe(p,x,y,k,rot,s='c',n='A'):
    with p.tf((0,0),0,(x,y),k), p.tf((0,0),rot):
        m=p.poly([(-15,-21,c),(15,-21,c),(17,-19,c),(17,19,c),(15,21,c),(-15,21,c),(-17,19,c),(-17,-19,c)]); p.vol(m,BLA,1); cc=RJ if s in'cd' else NE
        if s=='c': corazon(p,0,0,1.1,cc)
        elif s=='d': q=p.poly([(0,-11,c),(8,0,c),(0,11,c),(-8,0,c)]); p.vol(q,cc,1)
        elif s=='p': q=p.disc(-4.6,2,5)|p.disc(4.6,2,5)|p.poly([(-8.6,1,c),(0,-11,c),(8.6,1,c)])|p.poly([(-4,11,c),(4,11,c),(0,2,c)]); p.vol(q,cc,1)
        else: q=p.disc(-5,2,4.8)|p.disc(5,2,4.8)|p.disc(0,-6,4.8)|p.poly([(-4,11,c),(4,11,c),(0,0,c)]); p.vol(q,cc,1)
        for f in(-1,1): p.put(p.caja(f*12-1.6,f*16-2.4,f*12+1.6,f*16+2.4),cc[1])
pzs('carmin',mano2=lambda p,w,g:([naipe(p,16+i*5,92-abs(i)*-1,.74,i*16-4,'cpd'[i+1]) for i in(-1,0,1)],mano(p,22,111,SK1,6)))
@pieza('carmin','emblema')
def _(p,w,g):   # abanico de naipes gigantes
    for i,s in enumerate('ptdcptd'):
        a=-66+i*22
        with p.tf((80,130),a): naipe(p,80,-26,2.6,0,s)
# ================= MIEL, apicultora
ABJ=('#fff0a0','#f8c02a','#c8861a','#6a3e08'); PEI=('#ffc890','#e8843a','#b05a1e','#5c2a0a')
ficha('miel',pelo=PEI,ojos=OJ('#ffc02a','#fff6c0','#8a4a04'),fleco='recto',atras=None,lados='cortos',manga=('larga',CR,CR,CR),brazo='lado',boca='sonrisa')
pzs('miel',piernas=lambda p,w,g:piernas(p,'pantalon',ABJ,'bota',BR))
@pieza('miel','detras2')
def _(p,w,g):   # trenza gruesa
    P=p.cur([(52,70),(34,88),(32,108),(22,126)]) 
    for i in range(0,len(P),max(1,len(P)//6)): m=p.disc(P[i][0],P[i][1],10-i/len(P)*4,8-i/len(P)*3); p.vol(m,PEI,2)
    x,y=P[-1]; mech(p,[(x,y),(x-4,y+10),(x,y+18)],(9,8,.5),PEI,0); q=p.taper([(x-5,y),(x+5,y)],(4,4)); p.vol(q,RJ,1)
@pieza('miel','torso')
def _(p,w,g): torso(p,CR); m=p.poly([(66,98,c),(94,98,c),(98,112,c),(62,112,c)]); p.vol(m,ABJ,2); [p.vol(p.taper([(68 if f<0 else 92,99),(64 if f<0 else 96,91)],(5,5)),ABJ,1) for f in(-1,1)]; botones(p,((69,100),(91,100))); hexa(p,80,105,4.4,('#fff0a0','#ffb02a','#c87a10','#6a3a04')); cuello(p,'camisa',CR)
def hexa(p,x,y,r,pal,s=1,ol=OL,rot=0): m=p.poly([(x+math.cos(math.radians(a+rot))*r,y+math.sin(math.radians(a+rot))*r,c) for a in range(30,390,60)],.25); p.vol(m,pal,s,ol); return m
@pieza('miel','tocado')
def _(p,w,g):   # sombrero de apicultora con velo recogido
    m=p.poly([(30,36,c),(44,22),(82,18),(120,20),(134,33,c),(118,42),(82,44),(46,44)]); p.vol(m,CR,3); m=p.poly([(56,30,c),(58,8),(82,-2),(106,8),(108,28,c),(82,34)]); p.vol(m,CR,4); q=p.taper([(57,26),(82,31),(107,25)],(7,7.6,7)); p.vol(q,ABJ,1); abeja(p,82,26,.62,w)
    for f in(-1,1):
        m=p.poly(gc(f)([(36,38,c),(48,42),(46,60),(38,76),(28,72),(30,54)])); q=m&((p.xx.astype(int)+p.yy.astype(int))%3!=0); p.part(m,'#efe4c4',CR[3]); p.put(m&~q,'#c8b48a')
def abeja(p,x,y,k,w=0,f=1):
    s=math.sin(w*6+x)*3
    with p.tf((0,0),0,(x,y),k),p.tf((0,0),0,(0,0),(f,1)):
        for a in(-6,3): q=p.disc(a,-13-s*.4,6,9); p.vol(q,('#ffffff','#e0f4ff','#a8cce8','#5a86aa'),1)
        m=p.disc(0,0,15,11); p.vol(m,ABJ,2); [p.put(p.taper([(d,-12),(d+1,12)],(4,4)),'#3a2408',m) for d in(-8,0)]; q=p.poly([(-14,-3,c),(-22,0,c),(-14,3,c)]); p.vol(q,NE,1); p.put(p.disc(8,-2,2.2,2.8),'#17121a'); p.dot(7,-3,'#ffffff'); [p.put(p.line([(9,-8),(13+e*4,-16)]),'#3a2408') for e in(0,1)]
@pieza('miel','mano2')
def _(p,w,g): 
    m=p.poly([(-6,78,c),(40,78,c),(40,116,c),(-6,116,c)]); p.vol(m,WD,2); q=p.poly([(-1,83,c),(35,83,c),(35,111,c),(-1,111,c)]); p.part(q,'#ffb02a',WD[3])
    for i in range(5):
        for j in range(4): x=3+i*8+(j%2)*4; y=87+j*7; h=p.poly([(x+math.cos(math.radians(a))*4.4,y+math.sin(math.radians(a))*4.4,c) for a in range(30,390,60)],.25)&q; p.put(h&~ero(h,1),'#c87a10')
    abeja(p,40,76+math.sin(w*2)*2,.5,w); mano(p,24,116,CR,6)
@pieza('miel','arma')
def _(p,w,g):   # cucharon de miel gigante
    m=p.taper([(138,156),(138,40)],(7,7)); p.vol(m,WD,2)
    for i,r in enumerate((13,18,21,22,20,16,10)): q=p.disc(138,42-i*9,r,6); p.vol(q,WD if i%2==0 else ('#ffe08a','#ffb02a','#d87a10','#6a3a04'),1)
    y=math.sin(w)*3; gota(p,126,24,24+y,6,'#ffb02a','#fff0a0'); gota(p,150,26,14-y,5,'#ffb02a','#fff0a0'); abeja(p,166,-18+y,.7,w,-1)
@pieza('miel','emblema')
def _(p,w,g):   # panal gigante con abejas
    for i,(q_,r_) in enumerate([(q,r) for q in range(-3,4) for r in range(-3,4) if abs(q+r)<=3 and (q,r) not in((-3,0),(3,0),(-3,3),(3,-3))]):
        x=80+(q_+r_*.5)*43; y=26+r_*37; hexa(p,x,y,23.6,('#fff0a0','#ffb02a','#d8821a','#7a4408') if i%3 else ('#ffe08a','#f09a1a','#b8660e','#6a3804'),4); q=p.poly([(x+math.cos(math.radians(a))*14,y+math.sin(math.radians(a))*14,c) for a in range(30,390,60)],.25); p.put(q,'#e88c14' if i%3 else '#ffd25a'); p.put(q&~sh(q,-1,-2),'#a85e0a' if i%3 else '#fff4b0')
    for x,y,f in((-56,-20,1),(214,-6,-1),(-40,74,1),(204,70,-1)): abeja(p,x,y+math.sin(w+x)*3,1.15,w,f)
# ================= MELODIA, violinista
MEN=('#d4fff0','#84e0c0','#46ac90','#1c5e4e'); MO2=('#c8a0f0','#8a54c0','#5c3488','#2c1648'); VIO=('#ffb87a','#d06a2a','#943e14','#4e1c06')
ficha('melodia',pelo=MEN,ojos=OJ('#b45aff','#f0dcff','#4a147a'),fleco='recto',atras='liso',lados='lisos',L=88,manga=('corta',MO2,GO),brazo='lado',boca='seria')
pzs('melodia',piernas=lambda p,w,g:piernas(p,'medias',BLA,'zapato',MO2),falda=lambda p,w,g:falda(p,'larga',MO2,w,GO))
@pieza('melodia','torso')
def _(p,w,g): torso(p,MO2); cuello(p,'escote',GO); cinto(p,GO,111,None,3); nota(p,80,104,.5,BLA)
def nota(p,x,y,k,pal=NE,t=1):
    """corchea doble (t=1) o sencilla"""
    with p.tf((0,0),0,(x,y),k):
        m=p.disc(-9,12,6.4,5)|p.taper([(-4,12),(-4,-14)],(3,3))
        if t: m|=p.disc(9,8,6.4,5)|p.taper([(14,8),(14,-18)],(3,3))|p.poly([(-5.4,-16,c),(15.4,-20,c),(15.4,-12,c),(-5.4,-8,c)])
        else: m|=p.taper([(-4,-14),(4,-8),(6,2)],(4,5,1))
        p.vol(m,pal,1)
@pieza('melodia','tocado')
def _(p,w,g): flor(p,104,30,10,BLA); flor(p,95,24,6,('#ffffff','#f0dcff','#c0a0e0','#6a4a8a')); hoja(p,111,34,12,30); m=p.taper([(56,36),(68,29),(82,27),(96,29)],(3,3,3,3)); p.vol(m,GO,1); nota(p,70,22,.46,GO,0)
@pieza('melodia','mano2')
def _(p,w,g):   # violin
    with p.tf((20,104),-24):
        m=p.taper([(20,92),(20,52)],(5,5)); p.vol(m,NE,1); q=p.taper([(20,54),(16,46),(22,44)],(5,5,4)); p.vol(q,VIO,1); [p.vol(p.disc(20+f*6,52,2),NE,1) for f in(-1,1)]
        m=p.poly([(20,82),(32,84),(34,94),(28,101),(36,110),(36,122),(20,128),(4,122),(4,110),(12,101),(6,94),(8,84)]); p.vol(m,VIO,3); [p.put(p.line(g2_(20,f)([(26,100),(28,106),(26,112)])),VIO[3],m) for f in(-1,1)]; q=p.taper([(14,112),(26,112)],(2,2)); p.vol(q,CR,1); [p.put(p.line([(18+e*2,56),(18+e*2,118)]),'#ffffff') for e in range(3)]
    mano(p,22,110,SK1,6)
def g2_(X,f): return lambda P:[(q[0] if f>0 else 2*X-q[0],)+tuple(q[1:]) for q in P]
@pieza('melodia','arma')
def _(p,w,g):   # arco de violin gigante
    m=p.taper([(142,150),(148,60),(142,-40)],(5,5,4)); p.vol(m,VIO,1); m=p.taper([(136,140),(136,-34)],(3,3)); p.part(m,'#fff8e8',CR[3]); q=p.poly([(133,142,c),(146,142,c),(145,130,c),(133,130,c)]); p.vol(q,NE,1); q=p.taper([(142,-40),(135,-38)],(5,5)); p.vol(q,GO,1); nota(p,162,-8+math.sin(w)*3,.8,MO2)
@pieza('melodia','emblema')
def _(p,w,g):   # pentagrama en espiral con clave y notas
    for k in range(5): P=[(-60,30-k*13),(-10,-4-k*13),(50,20-k*13),(110,36-k*13),(170,4-k*13),(224,24-k*13)]; q=p.taper(P,(3,3,3,3,3,3)); p.vol(q,GO,1)
    P=[(84,70),(66,66),(68,46),(92,42),(108,62),(92,88),(56,84),(44,46),(72,8),(104,-34),(102,-78),(84,-90),(74,-66),(84,0),(98,96),(86,118),(66,112),(70,98)]; m=p.taper(P,(5,7,8,9,11,12,13,13,14,13,11,9,8,7,7,8,8,7)); p.vol(m,MO2,3)
    for x,y,k,P2,t in((-34,-4,1.5,NE,1),(-4,-66,1.2,MO2,0),(150,-44,1.6,NE,1),(196,-10,1.3,MO2,0),(18,62,1.1,MO2,0),(178,60,1.2,NE,1)): nota(p,x,y+math.sin(w+x)*3,k,P2,t)
# ================= MARINA, capitana
ficha('ancla',pelo=PG,ojos=OJ('#2a8aff','#d4ecff','#0e2e7a'),fleco='ladod',nuca='bob',manga=('larga',NAV,GO,BLA),brazo='cadera',boca='dientes',pest=0,ang=2.2)
pzs('ancla',piernas=lambda p,w,g:piernas(p,'pantalon',BLA,'botalta',NE),falda=lambda p,w,g:saco(p,NAV,w,24,None,GO))
@pieza('ancla','torso')
def _(p,w,g): torso(p,NAV); p.vol(p.poly([(74,92,c),(86,92,c),(84,111,c),(76,111,c)]),BLA,1); [p.vol(p.poly(g2(f)([(73,91,c),(63,94),(66,102,c),(76,111,c)])),NAV,1) for f in(-1,1)]; botones(p,((70,104),(90,104),(71,109),(89,109))); cinto(p,BLA,112,GO,3); m=p.taper([(94,92),(84,102),(74,111)],(3,3,3)); p.vol(m,GO,1); ancla_(p,80,99,.32,GO)
pzs('ancla',frente=lambda p,w,g:[hombrera(p,GO,f,'fleco',50,95,1.1) for f in(-1,1)])
def ancla_(p,x,y,k,pal,ol=OL):
    with p.tf((0,0),0,(x,y),k):
        a=p.disc(0,-24,8)&~p.disc(0,-24,3.6); m=a|p.taper([(0,-18),(0,20)],(7,8))|p.taper([(-13,-10),(13,-10)],(6,6)); P=[(-24,6),(-18,18),(0,25),(18,18),(24,6)]; m|=p.taper(P,(5,7,9,7,5)); 
        for f in(-1,1): m|=p.poly([(f*16,10,c),(f*27,-3,c),(f*31,14,c)])
        p.vol(m,pal,max(1,round(2*k)),ol)
@pieza('ancla','tocado')
def _(p,w,g):   # gorra de capitana
    m=p.poly([(46,24),(52,6),(82,-2),(112,6),(118,24),(108,33,c),(82,30),(56,33,c)]); p.vol(m,BLA,4); m=p.poly([(55,29,c),(82,26),(109,29,c),(109,38,c),(82,35),(55,38,c)]); p.vol(m,NAV,2); q=p.taper([(56,37),(82,34),(108,37)],(2.4,2.4,2.4)); p.put(q,GO[1]); m=p.poly([(56,37,c),(82,34),(106,37,c),(100,45),(82,47),(62,45)]); p.vol(m,NE,2); ancla_(p,82,18,.44,GO)
@pieza('ancla','arma')
def _(p,w,g):   # catalejo gigante
    with p.tf((138,111),-14):
        for (y0,y1,r,P2) in((128,96,8,NE),(98,56,10,GO),(60,14,13,NAV),(18,-18,16,GO)): m=p.poly([(138-r,y0,c),(138+r,y0,c),(138+r+1,y1,c),(138-r-1,y1,c)]); p.vol(m,P2,2); q=p.taper([(138-r-1,y1+3),(138+r+1,y1+3)],(5,5)); p.vol(q,GO,1)
        q=p.disc(138,-20,18,6); p.vol(q,GO,1); q=p.disc(138,-21,13,3.8); p.part(q,'#8ad4f8',GO[3]); p.put(p.taper([(130,-21),(138,-22)],(2,2)),'#ffffff')
@pieza('ancla','emblema')
def _(p,w,g):   # ancla gigante con cadena
    ancla_(p,80,36,3.6,('#c8d4ec','#7a8cb4','#4a5a84','#1e2848')); P=p.cur([(80,-72),(130,-90),(180,-54),(150,0),(196,40),(170,96)]) 
    for i in range(0,len(P)-2,max(1,len(P)//17)):
        a,b=P[i],P[i+2]; an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); 
        with p.tf((a[0],a[1]),an): q=p.disc(a[0],a[1],10,6)&~p.disc(a[0],a[1],5.6,2); p.vol(q,GO,1)
# ================= DANIELA, futbolista
CAM=('#ff9a8a','#e0343c','#a01c2c','#560a16')
ficha('chilena',pelo=PN,ojos=OJ('#ff5a2a','#ffe0b0','#7a1604'),fleco='picos',atras='cola',manga=('corta',CAM,BLA),brazo='cadera',boca='dientes',pest=0,ang=2.2)
def balon(p,x,y,r,rot=0):
    m=p.disc(x,y,r); p.vol(m,BLA,max(1,round(r/7)))
    with p.tf((x,y),rot):
        q=p.poly([(x+math.cos(math.radians(a))*r*.34,y+math.sin(math.radians(a))*r*.34,c) for a in range(-90,270,72)]); p.put(q,NE[1],m)
        for a in range(-90,270,72): t=math.radians(a); p.put(p.line([(x+math.cos(t)*r*.34,y+math.sin(t)*r*.34),(x+math.cos(t)*r*.72,y+math.sin(t)*r*.72)]),NE[2],m); q=p.poly([(x+math.cos(t+d)*r*e,y+math.sin(t+d)*r*e,c) for d,e in((0,.68),(.32,.84),(.24,1.1),(-.24,1.1),(-.32,.84))]); p.put(q,NE[1],m)
@pieza('chilena','piernas')
def _(p,w,g): piernas(p,'piel',None,'tenis',NE,suela=RJ); [p.vol(p.poly([(x-8,126,c),(x+8,126,c),(x+8,137,c),(x-8,137,c)]),CAM,1) or None for x in()]; [p.vol(p.poly([(x-8,125,c),(x+8,125,c),(x+8,136,c),(x-8,136,c)]),CAM,1) for x in(66,94)]
pzs('chilena',falda=lambda p,w,g:falda(p,'short',BLA,w,y=108))
@pieza('chilena','torso')
def _(p,w,g): m=torso(p,BLA); [p.put(p.caja(x,90,x+6,114),CAM[1],m) for x in(58,70,82,94)]; [p.put(p.caja(x+4,90,x+6,114),CAM[2],m) for x in(58,70,82,94)]; cuello(p,'v',CAM); q=p.poly([(74,98,c),(86,98,c),(84,110,c),(76,110,c)]); p.put(p.poly([(76,99,c),(80,97,c),(80,109,c)]),NE[1]); p.put(p.poly([(80,98,c),(84,98,c),(84,101,c),(81,109,c),(80,106,c)]),NE[1])
@pieza('chilena','tocado')
def _(p,w,g): m=p.taper([(54,42),(66,33),(82,30),(98,33),(111,42)],(8,8,8,8,8)); p.vol(m,CAM,1); s=math.sin(w*2)*2; [p.vol(p.taper(P,(5,6,4)),CAM,1) for P in([(54,42),(42,48),(34,46+s)],[(54,44),(46,56),(38,60-s)])]
pzs('chilena',arma2=lambda p,w,g:balon(p,140,80+math.sin(w)*1.5,25,w*8),FA=1)
@pieza('chilena','emblema')
def _(p,w,g):   # porteria con red y trofeo
    m=p.poly([(-50,140,c),(-50,-60,c),(210,-60,c),(210,140,c)]); 
    for i in range(-40,41):
        p.put(p.line([(80+i*13-100,-60),(80+i*13+100,140)]),'#c8d0e8',m); p.put(p.line([(80+i*13+100,-60),(80+i*13-100,140)]),'#c8d0e8',m)
    q=p.taper([(-50,146),(-50,-62),],(9,9))|p.taper([(-50,-62),(210,-62)],(9,9))|p.taper([(210,-62),(210,146)],(9,9)); p.vol(q,BLA,2)
    with p.tf((0,0),0,(80,-70),1.):
        for f in(-1,1): q=p.taper([(f*22,-34),(f*40,-36),(f*36,-12),(f*18,-6)],(5,5,5,4)); p.vol(q,GO,1)
        q=p.poly([(-25,-42,c),(25,-42,c),(21,-14),(8,2),(8,14,c),(-8,14,c),(-8,2),(-21,-14)]); p.vol(q,GO,4); estrella(p,0,-22,10,RJ)
# ================= KIARA, surfista
CAS=('#d8a070','#9a5e36','#6a3a1e','#361a0c'); TEA=('#a8f8ec','#2cc4b8','#168c8c','#084a50'); OLA_=('#e8ffff','#5ad4f4','#2a94d8','#0e3e80')
ficha('ola',piel=SK2,pelo=CAS,ojos=OJ('#20d0e0','#e0ffff','#0a4a6a'),fleco='ladod',atras='ondas',manga=('nada',None,None),brazo='cadera',boca='sonrisa')
pzs('ola',piernas=lambda p,w,g:piernas(p,'piel',None,'sandalia',WD,S_=SK2),falda=lambda p,w,g:falda(p,'short',NJ,w,y=108))
@pieza('ola','torso')
def _(p,w,g): m=torso(p,SK2); q=p.poly([(60,94,c),(100,94,c),(99,105),(80,107),(61,105)]); p.vol(q,TEA,2); florecitas(p,q,((68,99),(80,102),(92,99)),3); cuello(p,'redondo',GO,SK2); cinto(p,NJ,111,None,3); p.put(p.disc(80,109,1.2),SK2[3])
@pieza('ola','cuello')
def _(p,w,g): [flor(p,x,y,3.6,P) for x,y,P in((66,93,RS),(72,97,BLA),(80,99,('#fff2b4','#ffd23a','#d89a1a','#7a500a')),(88,97,BLA),(94,93,RS))]
@pieza('ola','tocado')
def _(p,w,g): flor(p,104,34,12,('#ffffff','#fff0e0','#ffc89a','#b06a3a'),cen=NJ); hoja(p,112,42,12,40)
@pieza('ola','arma')
def _(p,w,g):   # tabla de surf gigante
    with p.tf((138,111),4):
        m=p.poly([(138,166),(122,140),(118,80),(122,10),(138,-46,c),(154,10),(158,80),(154,140)]); p.vol(m,('#fff6d8','#ffe08a','#e0a84a','#7a5018'),3); q=p.poly([(138,166),(131,140),(130,60),(134,-10),(138,-46,c),(142,-10),(146,60),(145,140)]); p.put(q&ero(m,2),TEA[1]); p.put(p.line([(138,158),(138,-36)]),TEA[3],m); [p.put(p.poly([(110,y,c),(166,y-10,c),(166,y-2,c),(110,y+8,c)]),NJ[1],ero(m,2)) for y in(30,118)]; flor(p,138,8,9,RS)
@pieza('ola','emblema')
def _(p,w,g):   # ola gigante con sol
    q=p.disc(150,-24,40); p.vol(q,('#fff4b0','#ffb83a','#f07a1a','#8a3a06'),4)
    m=p.poly([(-74,150,c),(-70,90),(-40,20),(10,-40),(70,-64),(120,-48),(136,-14),(120,10),(98,8),(104,-8),(88,-18),(64,-4),(56,30),(80,66),(140,84),(220,92),(236,150,c)]); p.vol(m,OLA_,6)
    for P in([(-50,130),(-24,50),(30,-20),(84,-44)],[(-30,140),(-4,66),(36,6),(72,-22)],[(-6,144),(16,84),(36,40)],[(60,130),(110,108),(210,112)]): p.put(p.taper(P,(5,5,4,2) if len(P)==4 else (5,4,2)),OLA_[0],m)
    al=np.zeros_like(p.a)
    Q=p.cur([(-66,70),(-46,20),(-12,-22),(30,-54),(76,-68),(116,-52),(136,-20),(126,8),(104,14)])
    for i in range(0,len(Q),max(1,len(Q)//26)): al|=p.disc(Q[i][0],Q[i][1]+math.sin(w+i)*1.5,8+(i*7%5))
    p.vol(al,BLA,3); [p.vol(p.disc(x,y+math.sin(w+x)*3,r),BLA,1) for x,y,r in((150,4,5),(140,26,4),(118,32,5),(-80,30,4),(-60,-8,5))]
# ================= TALA, chamana
PON=('#ff9a7a','#d8402e','#9a2420','#4e0e0e'); TQ=('#a8fff0','#2cc8b8','#16888a','#084448')
ficha('tala',piel=SK3,pelo=PN,ojos=OJ('#3ae0c0','#e4fff4','#0a5a4a'),fleco='partido',atras='liso',lados='lisos',L=92,manga=('nada',None,BR),brazo='lado',boca='seria')
pzs('tala',piernas=lambda p,w,g:piernas(p,'piel',None,'sandalia',BR,S_=SK3),falda=lambda p,w,g:falda(p,'recta',CR,w,PON))
def greca(p,m,y,x0,x1,col,k=5):
    x=x0; i=0
    while x<x1: p.put(p.poly([(x,y+k,c),(x+k,y,c),(x+k*2,y+k,c)]),col,m); x+=k*2
@pieza('tala','torso')
def _(p,w,g): torso(p,PON)
@pieza('tala','frente')
def _(p,w,g):   # poncho con grecas
    m=p.poly([(66,89,c),(94,89,c),(112,104),(118,114,c),(98,120),(80,131,c),(62,120),(42,114,c),(48,104)]); p.vol(m,PON,3); a=ero(m,3); p.put(m&~ero(m,2)&(p.yy>104),CR[1]); 
    for d,cc in((7,NE[1]),(10,CR[1]),(13,TQ[1])): q=ero(m,d)&~ero(m,d+2); p.put(q&(p.yy>98),cc)
    q=p.taper([(68,90),(80,95),(92,90)],(4,5,4)); p.vol(q,TQ,1); q=p.disc(80,98,5); p.vol(q,GO,1); p.put(p.disc(80,98,2.2),TQ[1]); [p.vol(p.taper([(x,y),(x,y+6)],(2.6,2)),PON if i%2 else CR,1) for i,(x,y) in enumerate(((48,116),(58,121),(69,127),(91,127),(102,121),(112,116)))]
@pieza('tala','tocado')
def _(p,w,g):   # banda con plumas
    for i,(a,L,P2) in enumerate(((-34,30,BLA),(-17,38,PON),(0,44,BLA),(17,38,TQ),(34,30,BLA))):
        with p.tf((82,60),a): q=p.poly([(82,34,c),(75,20),(77,34-L*.8),(82,30-L,c),(87,34-L*.8),(89,20)]); p.vol(q,P2,2); p.put(p.line([(82,32),(82,34-L)]),P2[3],q); p.put(p.poly([(76,38-L,c),(88,38-L,c),(82,26-L,c)]),NE[1],ero(q,1))
    m=p.taper([(54,41),(66,33),(82,30),(98,33),(111,41)],(8,8,8.4,8,8)); p.vol(m,CR,1); [p.put(p.poly([(x-3.4,y,c),(x,y-3.4,c),(x+3.4,y,c),(x,y+3.4,c)]),cc) for x,y,cc in((62,36,PON[1]),(72,32,TQ[1]),(82,30.4,PON[1]),(92,32,TQ[1]),(102,36,PON[1]))]
@pieza('tala','arma')
def _(p,w,g):   # baston tallado con aguila
    m=p.taper([(138,156),(138,20)],(8,9)); p.vol(m,WD,2); [p.vol(p.taper([(133,y),(143,y)],(6,6)),P2,1) for y,P2 in((144,PON),(92,TQ),(60,PON),(30,GO))]
    for f in(-1,1): q=p.poly(g2_(138,f)([(140,8,c),(150,-6),(168,-26),(174,-14,c),(168,-8,c),(172,2,c),(162,4,c),(164,12,c),(148,18)])); p.vol(q,WD,2)
    m=p.poly([(128,22,c),(126,-10),(138,-28),(150,-10),(148,22,c)]); p.vol(m,WD,3); [p.part(p.disc(138+f*5,-8,3.4),'#ffd83a',WD[3]) for f in(-1,1)]; q=p.poly([(134,-4,c),(142,-4,c),(138,8,c)]); p.vol(q,GO,1); s=math.sin(w)*2; [p.vol(p.poly([(X,34,c),(X-4,42),(X-2+s,56,c),(X+3,42)]),P2,1) for X,P2 in((130,BLA),(146,PON))]
@pieza('tala','emblema')
def _(p,w,g):   # totem gigante con alas
    for f in(-1,1):
        G=g2(f)
        for i in range(6): P2=(PON,CR,TQ)[i%3]; q=p.poly(G([(44,-36+i*9,c),(-10,-62+i*17),(-62+i*7,-60+i*27,c),(-40+i*7,-34+i*24),(44,-20+i*11,c)])); p.vol(q,P2,2)
    for y0,y1,P2 in((-108,-34,PON),(-34,38,TQ),(38,134,WD)): m=p.poly([(36,y0+4,c),(42,y0,c),(118,y0,c),(124,y0+4,c),(124,y1,c),(36,y1,c)]); p.vol(m,P2,4)
    for x in(60,100): q=p.disc(x,-80,11); p.vol(q,CR,2); q=p.disc(x,-80,5.6); p.part(q,NE[1])
    q=p.poly([(66,-72,c),(94,-72,c),(80,-44,c)]); p.vol(q,GO,3)
    for x in(58,102): q=p.poly([(x-10,-8,c),(x+10,-12 if x<80 else -4,c),(x+10,2,c),(x-10,4,c)]); p.vol(q,CR,1); p.put(p.disc(x,-3,3.6),NE[1])
    q=p.poly([(50,12,c),(110,12,c),(106,30,c),(54,30,c)]); p.part(q,'#4e0e0e'); [p.put(p.poly([(x,13,c),(x+9,13,c),(x+4.5,22,c)]),'#ffffff') for x in(54,68,82,96)]
# ================= CAMILA, veterinaria con gatito
MNT=('#d8fff0','#7adcc0','#46a890','#1c5e50'); GAT=('#ffd0a0','#f09a4a','#c0682a','#6a3210')
ficha('bigotes',pelo=PN,ojos=OJ('#4ad8a0','#e0fff0','#0e5a3e'),fleco='recto',atras=None,manga=('larga',BLA,None),brazo='pecho',brazo_z='frente',boca='sonrisa')
@pieza('bigotes','detras2')
def _(p,w,g):
    for f in(-1,1):
        P=p.cur(g2(f)([(50,76),(38,92),(38,110),(32,122)])); 
        for i in range(0,len(P),max(1,len(P)//6)): m=p.disc(P[i][0],P[i][1],8.6-i/len(P)*3,7-i/len(P)*2); p.vol(m,PN,1)
        x,y=P[-1]; mech(p,[(x,y),(x-f*-3,y+8),(x,y+15)],(8,7,.5),PN,0); q=p.taper([(x-5,y),(x+5,y)],(4,4)); p.vol(q,RP,1)
pzs('bigotes',piernas=lambda p,w,g:piernas(p,'pantalon',MNT,'tenis',BLA,suela=RP),falda=lambda p,w,g:saco(p,BLA,w,26))
@pieza('bigotes','torso')
def _(p,w,g): torso(p,BLA); p.vol(p.poly([(72,92,c),(88,92,c),(87,111,c),(73,111,c)]),MNT,1); [p.vol(p.poly(g2(f)([(72,90,c),(62,93),(66,101,c),(74,110,c)])),BLA,1) for f in(-1,1)]; q=p.taper([(70,92),(72,104),(80,108),(88,104),(90,92)],(2.4,2.4,2.4,2.4,2.4)); p.vol(q,NE,1); q=p.disc(80,110,3.6); p.vol(q,AG,1)
def gato(p,x,y,k,pal=GAT,w=0,cuerpo=1,oj=None):
    with p.tf((0,0),0,(x,y),k):
        if cuerpo:
            q=p.taper([(10,24),(24,20),(26+math.sin(w)*2,4),(20,-2)],(6,6,5,3)); p.vol(q,pal,1); m=p.disc(0,18,13,13); p.vol(m,pal,2); q=p.disc(0,20,7,8); p.put(q,pal[0]); [p.vol(p.disc(f*7,29,5,3.6),pal,1) for f in(-1,1)]
        for f in(-1,1): m=p.poly([(f*4,-10,c),(f*15,-19,c),(f*15,-2,c)]); p.vol(m,pal,1); p.put(p.poly([(f*8,-9,c),(f*13,-14,c),(f*13,-5,c)]),RS[1])
        m=p.disc(0,0,16,13); p.vol(m,pal,3); [p.put(p.taper([(d,-12),(d*.7,-7)],(2.6,1.4)),pal[3],m) for d in(-5,0,5)]; [p.put(p.line([(f*10,y2),(f*20,y2-1+e)]),pal[3]) for f in(-1,1) for e,y2 in((0,3),(2,6))]
        for f in(-1,1): p.put(p.disc(f*6,-1,3,3.8),oj or '#2a1408'); p.dot(f*6-1,-2.4,'#ffffff')
        p.put(p.poly([(-1.8,3,c),(1.8,3,c),(0,5,c)]),RS[2]); p.put(p.line([(-4,7),(0,5.6),(4,7)]),pal[3])
@pieza('bigotes','mano2')
def _(p,w,g): gato(p,56,104+math.sin(w)*.8,.85,GAT,w); mano(p,66,117,SK1,6)
@pieza('bigotes','tocado')
def _(p,w,g):
    for f in(-1,1): m=p.poly(gc(f)([(54,34,c),(50,4,c),(76,20,c)])); p.vol(m,PN,2); p.put(p.poly(gc(f)([(57,28,c),(55,13,c),(68,21,c)])),RS[1])
    q=p.taper([(55,38),(68,30),(82,27.6),(96,30),(109,38)],(4,4,4,4,4)); p.vol(q,RP,1); q=p.disc(82,27,7); p.vol(q,BLA,1); cruz(p,82,27,4.4,RJ[1])
@pieza('bigotes','arma')
def _(p,w,g):   # jeringa gigante
    m=p.taper([(138,152),(138,96)],(5,5)); p.vol(m,AG,1); q=p.taer if 0 else p.taper([(126,152),(150,152)],(6,6)); p.vol(q,MNT,1); q=p.taper([(122,98),(154,98)],(6,6)); p.vol(q,MNT,1)
    m=p.poly([(126,96,c),(150,96,c),(150,14,c),(143,4,c),(133,4,c),(126,14,c)]); p.vol(m,('#ffffff','#dcf0ff','#a0c4e0','#4a6a8a'),2); s=math.sin(w)*3; q=p.poly([(129,88,c),(147,88,c),(147,36+s,c),(129,36-s,c)]); p.put(q,'#ff6aa8'); p.put(q&~sh(q,3,0),'#ffc0dc'); [p.put(p.line([(142,y),(149,y)]),AG[3]) for y in range(20,90,9)]; q=p.poly([(133,5,c),(143,5,c),(141,-6,c),(135,-6,c)]); p.vol(q,MNT,1); q=p.taper([(138,-6),(138,-44)],(3.4,1)); p.vol(q,AG,1); gota(p,138,-60+s,6,3.6,'#ff6aa8','#ffd0e4')
@pieza('bigotes','emblema')
def _(p,w,g):   # gato gigante detras
    for f in(-1,1): m=p.poly(g2(f)([(66,-46,c),(-6,-96,c),(-14,-2,c)])); p.vol(m,GAT,6); p.put(p.poly(g2(f)([(44,-42,c),(6,-72,c),(2,-20,c)])),RS[1]); m=p.poly(g2(f)([(-8,140,c),(-30,110),(-22,70),(0,40),(40,60),(40,140,c)])); p.vol(m,GAT,6)
    m=p.disc(80,24,98,82); p.vol(m,GAT,8); [p.put(p.taper([(80+d,-58),(80+d*.7,-26)],(11,4)),GAT[2],m) for d in(-28,0,28)]; [p.put(p.taper([(80+f*98,y),(80+f*66,y+3)],(9,2)),GAT[2],m) for f in(-1,1) for y in(18,42)]
    for f in(-1,1): q=p.disc(80+f*64,2,15,18); p.part(q,'#4ad8a0',NE[3]); p.put(p.disc(80+f*64,2,5,15),'#17121a'); p.put(p.disc(80+f*64-6,-7,4),'#ffffff'); [p.put(p.taper([(80+f*70,40+e*9),(80+f*140,30+e*16)],(3,1)),'#fff4e0') for e in(0,1,2)]; q=p.disc(80+f*96,112,24,18); p.vol(q,GAT,4); [p.put(p.line([(80+f*96+d,106),(80+f*96+d,122)]),GAT[3],q) for d in(-8,2)]
# ================= MELISA, reina abeja
ORO=('#fff0a0','#f6c23a','#c4841e','#6e420c')
ficha('zumbi',pelo=ORO,ojos=OJ('#ffa81a','#fff4b0','#7a3a04'),fleco='rizado',atras='coletasr',manga=('globo',NE,ABJ),brazo='cadera',boca='sonrisa',flota=8)
@pieza('zumbi','piernas')
def _(p,w,g):
    for x,a in((68,6),(92,-8)):
        with p.tf((x,116),a+math.sin(w)*3): m=p.poly([(x-7,114,c),(x+7,114,c),(x+5,134,c),(x-5,134,c)]); p.vol(m,NE,2); m=p.poly([(x-7,132,c),(x+7,132,c),(x+8,142),(x+1,151,c),(x-7,143)]); p.vol(m,ABJ,2)
@pieza('zumbi','falda')
def _(p,w,g):
    m=p.poly([(62,105,c),(98,105,c),(116,120),(110,134),(80,141),(50,134),(44,120)]); p.vol(m,ABJ,3)
    for y in(113,125,136): p.put(p.taper([(40,y-2),(80,y+4),(120,y-2)],(5.4,5.4,5.4)),NE[1],m)
@pieza('zumbi','torso')
def _(p,w,g): torso(p,NE); corazon(p,80,104,.7,ABJ)
@pieza('zumbi','frente')
def _(p,w,g):   # cuello de peluche
    al=np.zeros_like(p.a)
    for i in range(9): t=i/8; x,y=60+t*40,92+math.sin(t*math.pi)*6; al|=p.disc(x,y,7)
    p.vol(al,BLA,2)
@pieza('zumbi','tocado')
def _(p,w,g):
    s=math.sin(w*2)*2
    for f in(-1,1): P=gc(f)([(72,20),(60,-4),(46+s,-18)]); q=p.taper(P,(3,2.6,2.4)); p.vol(q,NE,1); q=p.disc(P[-1][0],P[-1][1],6); p.vol(q,ABJ,1)
    m=p.poly([(64,30,c),(61,8,c),(71,17),(82,0,c),(93,17),(103,8,c),(100,30,c),(82,33)]); p.vol(m,GO,2); hexa(p,82,20,5,('#ffd08a','#ff8a2a','#c8540e','#6a2404')); [p.vol(p.disc(x,y,3),('#ffd08a','#ff8a2a','#c8540e','#6a2404'),1) for x,y in((61,7),(82,-1),(103,7))]
@pieza('zumbi','arma')
def _(p,w,g):   # cetro de miel con panal
    m=p.taper([(138,152),(138,40)],(6,6)); p.vol(m,GO,1); [p.vol(p.taper([(133,y),(143,y)],(6,6)),NE,1) for y in(140,96,56)]
    for a in range(0,360,60): r=math.radians(a); hexa(p,138+math.cos(r)*19,10+math.sin(r)*19,11.6,('#ffe08a','#f6a81a','#c06e0e','#6a3804'),2)
    hexa(p,138,10,12,('#fff6c0','#ffd23a','#e0941a','#6a3804'),2); y=math.sin(w)*3; gota(p,128,30,16+y,5,'#ffb02a','#fff0a0'); gota(p,150,28,10-y,4,'#ffb02a','#fff0a0')
@pieza('zumbi','emblema')
def _(p,w,g):   # alas de abeja y colmena
    AB=('#ffffff','#e8f4ff','#b4d4ec','#5a86aa'); s=math.sin(w)*3
    for f in(-1,1):
        G=g2(f)
        for P in([(70,70,c),(30,50),(-34,-2+s),(-62,-56+s),(-40,-86+s),(4,-60),(56,20)],[(70,78,c),(26,74),(-36,66),(-62,88-s),(-36,112-s),(20,104)]):
            m=p.poly(G(P)); p.vol(m,AB,4); q=ero(m,5); p.put(q&~ero(q,1),AB[2]); [p.put(p.line(G([P[0][:2],lerp(P[0],P[i],.55),lerp(P[0],P[i],.95)])),AB[2],m) for i in range(2,len(P)-1)]
    for y,r in((96,52),(66,60),(34,60),(4,52),(-24,40),(-48,24)): q=p.disc(80,y,r,19); p.vol(q,('#ffe08a','#f0a82a','#b8701a','#6a3a08'),4)
    q=p.disc(80,-28,11,8); p.part(q,'#4a2408'); [abeja(p,x,y+math.sin(w+x)*3,.8,w,f) for x,y,f in((-16,-104,1),(178,-98,-1))]
# ================= ISABELA, esgrimista
ficha('estoque',pelo=PN,ojos=OJ('#4a6aff','#dce4ff','#0e1e7a'),fleco='ladod',atras='cola',manga=('larga',BLA,NAV,BLA),brazo='cadera',boca='seria',ang=2.3)
pzs('estoque',piernas=lambda p,w,g:piernas(p,'pantalon',BLA,'zapato',NE),falda=lambda p,w,g:falda(p,'short',BLA,w,y=108))
@pieza('estoque','torso')
def _(p,w,g): torso(p,NAV); [p.vol(p.taper([(80,y),(94,y-2)],(2.6,2.6)),GO,1) for y in(98,103,108)]; p.ln([(80,92),(80,111)],NAV[3]); cuello(p,'alto',BLA); m=p.poly([(74,93,c),(86,93,c),(84,102),(80,105,c),(76,102)]); p.vol(m,BLA,1); q=p.disc(80,95,2.6); p.vol(q,RJ,1); cinto(p,BR,112,GO,3)
@pieza('estoque','frente')
def _(p,w,g): m=p.poly([(94,90,c),(118,92),(126,112),(120,138,c),(110,130,c),(100,112)]); pass
@pieza('estoque','detras')
def _(p,w,g): capa(p,NAV,w,.86,132,GO,RJ[1])
@pieza('estoque','tocado')
def _(p,w,g): moño(p,54,28,1.25,RJ); q=p.disc(104,34,6); rosa(p,106,34,7.4); m=p.taper([(56,38),(68,31),(82,28.6),(96,30)],(3.4,3.4,3.4,3)); p.vol(m,GO,1)
@pieza('estoque','arma')
def _(p,w,g):   # estoque largo con guarda de rosa
    q=p.taper([(138,130),(138,100)],(5,5)); p.vol(q,NAV,1); q=p.disc(138,132,4.6); p.vol(q,GO,1); m=p.taper([(138,100),(138,20),(138,-80)],(6,4.6,1)); p.vol(m,AG,1); p.put(p.line([(139,92),(139,-60)]),'#ffffff',m); m=p.disc(138,96,17,10); p.vol(m,GO,2); q=p.taper([(152,98),(156,112),(143,128)],(3.6,3.6,3.6)); p.vol(q,GO,1); rosa(p,138,94,9)
@pieza('estoque','emblema')
def _(p,w,g):   # diana de esgrima con rosa y estoques cruzados
    cx,cy=80,34
    for f in(-1,1):
        with p.tf((cx,cy),f*44): m=p.taper([(cx,cy+90),(cx,cy-126)],(7,1.4)); p.vol(m,AG,1); q=p.disc(cx,cy+84,17,11); p.vol(q,GO,2); q=p.taper([(cx,cy+92),(cx,cy+118)],(6,6)); p.vol(q,NAV,1)
    for r,P2 in((80,NAV),(66,BLA),(52,RJ),(38,BLA)): m=p.disc(cx,cy,r); p.vol(m,P2,3)
    for a in range(0,360,45): t=math.radians(a); hoja(p,cx+math.cos(t)*56,cy+math.sin(t)*56,20,a+20)
    rosa(p,cx,cy-8,30); rosa(p,cx-52,cy-50,13); rosa(p,cx+52,cy-50,13)
if __name__=='__main__':
    L=list(H)[UR0:]; hoja_fotos(sys.argv[1].split(',') if len(sys.argv)>1 else L,'/tmp/v/g.png',int(sys.argv[2]) if len(sys.argv)>2 else 4,int(sys.argv[3]) if len(sys.argv)>3 else 1,w=.6)
