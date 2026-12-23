# TITANES CHIBI, tercer grupo: Brisa (viento), Aurora (estambre) y Bridget (esgrima de plata)
# Mismo esqueleto que nuevas.py: suelo en y=147, cuello en y=94, cabeza escalada 1.5
from nuevas import *
PES.update(brisa=1,ovillo=1,brigid=1)
GLO.update(brisa=('#2fb4ff','#c8f4ff','#ffffff','#14507e'),ovillo=('#ff5aa8','#ffd0ec','#ffffff','#7a1a5a'),brigid=('#a88aff','#ece4ff','#ffffff','#3e2a86'))
PAL.setdefault('brisa',dict(pelo=('#b07a4c','#7e4c2a','#54301a','#321a0e')))
PAL.setdefault('ovillo',dict(pelo=('#f0e2ff','#c8aaf0','#9a78d0','#5a3c96')))
PAL.setdefault('brigid',dict(pelo=('#ffffff','#e2dcf4','#b2a8d8','#6a5ea0')))
# ---------------------------------------------------------------- paletas
HB_=('#c08a58','#8e5a32','#643a1e','#3a200e')          # pelo cafe de Brisa
NAV=('#5a6eb4','#2e3c78','#1e2856','#0e1430')          # uniforme azul marino
RJ=('#ff7a6a','#e0303a','#a01828','#5a0a14')           # bufanda roja
VI=('#9adcff','#46b4f0','#1e78c0','#0c3a6a')           # cristal y viento
CR=('#fff8ea','#f4e6c8','#d8c098','#9a7c54')           # sueter crema
TQ=('#9ae8dc','#3ab4a8','#1e7c78','#0c4246')           # falda turquesa
RS=('#ffc6dc','#ff7ab0','#d8407e','#7a1a4a')           # estambre rosa
MO=('#e8c8ff','#b07ae8','#7a48b8','#3e2070')           # estambre morado
LV=('#f4ecff','#c8aaf0','#9a78d0','#5a3c96')           # pelo lavanda de Aurora
SV=('#ffffff','#e2dcf4','#b2a8d8','#6a5ea0')           # pelo plata lavanda de Bridget
BLA=('#ffffff','#eef0f8','#c4c8dc','#7e84a6')          # traje blanco de esgrima
AG=('#ffffff','#d8e0f0','#9aa6c4','#4a5478')           # plata
LA=('#e8dcff','#a88aff','#6e52c8','#33226e')           # lila
def vela(p,P,w,pal):
    m=p.taper(P,w); p.part(m,pal[1]); p.put(m&~sh(m,-2,-1),pal[2]); p.put(m&~sh(m,1,1),pal[0]); return m
def fleco(p,pal,y0=46,lado=1):
    """flequillo de mechones en punta, igual que en las demas"""
    fr=p.poly([(60,56),(55,44),(58,31),(69,22),(82,19),(95,22),(105,31),(109,44),(106,60),(102,52),(97.5,54),(95.5,47,c),(92.5,55,c),(89,48),(86.5,46,c),(84,56.5,c),(80,49),(77,46,c),(74,56,c),(70.5,50),(68,48,c),(65.6,58,c),(63,50)]); p.part(fr,pal[1])
    p.put(p.poly([(100,27),(109,44),(106,60),(102,48)]),pal[2],fr); p.put(p.poly([(57,46),(60,56),(62,48)]),pal[2],fr)
    for P in ([(65.6,58,c),(67,52),(70,49,c),(68.6,53)],[(74,56,c),(75.4,50),(78.6,47,c),(77,52)],[(84,56.5,c),(85,51),(88,47,c),(87,52)],[(92.5,55,c),(93.4,50),(96,47,c)]): p.put(p.poly(P),pal[2],fr)
    for P in ([(77,46),(76,37),(79,28)],[(86.5,46),(88,37),(86,28)],[(96,47),(97,38),(92,28)],[(68,48),(67,39),(70,30)]): p.put(p.line(P),pal[3],fr)
    for P in ([(63,46,c),(64.6,39),(68,35,c),(67,43)],[(71,43,c),(73,36),(77,34,c),(75,42)],[(81,42,c),(82,35),(86,34,c),(85,42)],[(90,42,c),(90.6,35),(95,37,c),(95,44)]): p.put(p.poly(P),pal[0],fr)
    return fr
# ---------------------------------------------------------------- BRISA
def helice(p,a=0,gt=None):
    """helice de madera de dos aspas con cubo de laton, detras de ella"""
    cx,cy=80,58
    for k in (0,180):
        with p.tf((cx,cy),a+k):
            m=p.poly([(cx-4,cy-6,c),(cx+4,cy-6,c),(cx+11,cy-38),(cx+9,cy-80),(cx+2,cy-92,c),(cx-6,cy-88),(cx-10,cy-60),(cx-8,cy-28)]); p.vol(m,WD,3)
            p.put(m&(p.yy<cy-78),'#e8e8f0'); p.put(m&(p.yy<cy-78)&(p.yy>cy-83),RJ[1])
            p.put(p.line([(cx+1,cy-10),(cx+3,cy-48),(cx+1,cy-80)]),WD[3],m)
    m=p.disc(cx,cy,12); p.vol(m,GO,2); m=p.disc(cx,cy,6); p.vol(m,('#fff2b4','#c8a050','#8a6420','#4a3410'),1); p.dot(cx-2,cy-2,'#ffffff')
def remolino(p,x,y,L,f=1,k=1,w=0):
    """rafaga que termina en espiral (viento, no rayo)"""
    P=[(x+f*u*L,y+math.sin(u*3.1+w)*3*k) for u in (0,.25,.5,.75)]; ex,ey=P[-1]
    for a in range(0,330,30): t=math.radians(a); r=9*k*(1-a/420); P.append((ex+f*(math.sin(t)*r),ey-r+math.cos(t)*r))
    W=[.6]+[3.4*k]*3+[3.4*k*(1-i/14) for i in range(len(P)-4)]
    m=p.taper(P,W); p.part(m,'#ecfcff','#2a7ab8'); p.put(m&~sh(m,0,-1),'#9adcff'); return m
def rafagas(p,w,gt):
    """rachas de viento que la rodean"""
    for i,(x,y,L,f,k) in enumerate(((-30,30,58,1,1),(170,16,44,-1,.9),(-34,104,50,1,1),(192,96,52,-1,1.1))):
        remolino(p,x+math.sin(w*2+i)*3,y,L,f,k,w*2+i)
def cab_brisa(p,OJ,**d):
    gt=lambda k,v=0:d.get(k,v); w=gt('w')
    # pelo largo de atras que se lo lleva el viento
    for i,(P,ww) in enumerate((([(58,50),(40,62),(22,70),(4,66),(-10,74)],(20,18,14,9,.4)),([(56,60),(42,78),(26,88),(10,86),(-2,94)],(18,16,12,8,.4)),([(102,52),(112,64),(110,80),(104,90)],(16,14,10,.4)))):
        Q=[(x+math.sin(w*2+i+k)*k*.5,y+math.cos(w*2+i*1.3+k)*k*.4) for k,(x,y) in enumerate(P)]; m=vela(p,Q,ww,HB_); p.put(p.line(Q[:4]),HB_[3],m)
    bk=p.poly([(64,26),(54,36),(50,54),(54,72),(60,78,c),(66,74),(72,60)]); p.part(bk,HB_[2])
    fc=cara(p,OJ,SKL,'#ff9fa0',50); OJ(p,fc)
    fleco(p,HB_)
    # gorra de piloto: copa azul, banda negra con cordon dorado, visera y alas
    m=p.poly([(52,30,c),(58,14),(72,6),(90,5),(106,12),(112,24),(110,32,c)]); p.vol(m,NAV,3)
    p.put(p.poly([(60,14),(72,8),(88,7),(80,10),(66,16)]),NAV[0],m)
    m=p.poly([(55,28,c),(109,28,c),(109,37,c),(55,37,c)]); p.vol(m,('#3a3a48','#22222c','#14141c','#08080c'),1)
    m=p.taper([(56,30),(82,27),(108,30)],(2.2,2.2,2.2)); p.vol(m,GO,1)
    v=p.poly([(56,36,c),(108,36,c),(112,41),(98,45),(80,46),(62,45),(52,41)]); p.vol(v,('#4a4a5a','#24242e','#14141c','#08080c'),2); p.put(v&~sh(v,0,2)&(p.yy<41),'#6a6a7e')
    # insignia: alas de oro con un cristal de viento
    for f in (-1,1):
        P=[(82+f*4,20),(82+f*12,15),(82+f*22,14),(82+f*18,18),(82+f*22,19),(82+f*15,23),(82+f*5,24)]; m=p.poly(P); p.vol(m,GO,1)
        for k in (10,15): p.put(p.line([(82+f*k,17),(82+f*(k+3),21)]),GO[2],m)
    m=p.disc(82,20,4.4); p.vol(m,VI,1); p.dot(81,18.6,'#ffffff')
    # gafas de aviador sobre la gorra
    for x in (68,96):
        m=p.disc(x,9,6.4,5.6); p.vol(m,BR,1); q=p.disc(x,9,4.4,3.8); p.put(q,VI[1]); p.put(q&(p.yy<8)&(p.xx<x),VI[0]); p.dot(x-2,7,'#ffffff')
    m=p.taper([(73,9),(82,7.6),(91,9)],(2.4,2.4,2.4)); p.vol(m,BR,1)
def linterna(p,gt):
    """linterna de laton con un remolino de viento y luz adentro"""
    w=gt('w'); cx,cy=138,124
    m=p.taper([(cx-8,cy-28),(cx,cy-38),(cx+8,cy-28)],(3,3,3)); p.vol(m,GO,1)
    m=p.poly([(cx-11,cy-24,c),(cx+11,cy-24,c),(cx+9,cy-18,c),(cx-9,cy-18,c)]); p.vol(m,GO,2); p.put(p.disc(cx,cy-27,3),GO[2])
    g=p.poly([(cx-10,cy-18,c),(cx+10,cy-18,c),(cx+12,cy+12,c),(cx-12,cy+12,c)]); p.part(g,'#d8f6ff'); p.put(g&~ero(g,2),VI[2])
    sp=[(cx+math.cos(w*3+a*.5)*(9-a*.9),cy-14+a*3) for a in range(9)]; p.put(p.taper(sp,[3,3,2.6,2.4,2,1.8,1.4,1,.6]),VI[1],g); p.put(p.line(sp[2:7]),'#ffffff',g)
    p.put(p.disc(cx,cy-2,4.6,5.6),'#fff6c8',g); p.put(p.disc(cx,cy-2,2.4,3),'#ffffff',g)
    for x in (cx-11,cx+11): m=p.taper([(x,cy-18),(x+(1 if x>cx else -1)*1.6,cy+12)],(3,3)); p.vol(m,GO,1)
    m=p.poly([(cx-14,cy+10,c),(cx+14,cy+10,c),(cx+12,cy+17,c),(cx-12,cy+17,c)]); p.vol(m,GO,2)
def brisa(parte='todo',**Q):
    gt=lambda k,d=0:Q.get(k,d); p=T(640,460,240,300); w=gt('w')
    with p.tf((80,SU),0,(0,0),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty'))):
        if parte in('todo','atras'):
            with p.tf((80,58),0,(0,gt('hy0',-30)),1.12): helice(p,gt('hel',100))
            if gt('raf',1): rafagas(p,w,gt)
        if parte=='atras' or not gt('vis',1): return p
        with p.tf((80,120),gt('lean'),(0,gt('baja'))):
            # bufanda larga que vuela detras
            Q1=[(72,100),(52,96),(30,100),(10,92),(-12,98),(-26,90)]; Q1=[(x+math.sin(w*3+i)*i*.7,y+math.cos(w*3+i*1.2)*i*.9) for i,(x,y) in enumerate(Q1)]
            m=p.taper(Q1,(10,11,10,9,7,.6)); p.vol(m,RJ,2); p.put(p.line(Q1[1:5]),RJ[3],m)
            # botas y pantalon
            for x in (66,94):
                m=p.poly([(x-8,118,c),(x+8,118,c),(x+8,132,c),(x-8,132,c)]); p.vol(m,NAV,2)
                m=p.poly([(x-10,129,c),(x+10,129,c),(x+12,141),(x+11,146.5,c),(x-11,146.5,c),(x-11,140)]); p.vol(m,('#4a4a5a','#24242e','#14141c','#08080c'),2); p.put(m&(p.yy>143.6),'#08080c'); p.put(p.line([(x-9,131),(x+9,131)]),GO[1],m)
            # saco largo de piloto (cola)
            m=p.poly([(60,104,c),(100,104,c),(108,120),(112,130,c),(98,127),(90,122,c),(80,128),(70,122,c),(62,127),(48,130,c),(52,120)]); p.vol(m,NAV,3)
            p.put(p.line([(80,108),(80,126)]),NAV[3],m)
            # brazo de atras: mano en la cintura
            with p.tf((56,100),gt('la')):
                m=p.taper([(56,99),(42,106),(40,117)],(15,14,12)); p.vol(m,NAV,2); m=p.taper([(39,112),(43,119)],(13,13)); p.vol(m,GO,1)
                p.put(p.line([(41,104),(46,100)]),GO[1],m); mano(p,48,121,SKL,6.6)
            # torso: saco cruzado con botones de oro
            m=p.poly([(60,92,c),(100,92,c),(100,104),(98,112,c),(62,112,c),(60,104)]); p.vol(m,NAV,2)
            m=p.poly([(70,92,c),(90,92,c),(84,104,c),(76,104,c)]); p.vol(m,('#ffffff','#f0f2fa','#c4c8dc','#7e84a6'),1)
            m=p.taper([(76,94),(80,100),(84,94)],(3,3,3)); p.vol(m,('#2a2a38','#14141c','#0a0a10','#000000'),1)
            for y in (100,106):
                for x in (72,88): q=p.disc(x,y,1.9); p.vol(q,GO,1)
            m=p.poly([(58,109,c),(102,109,c),(102,114,c),(58,114,c)]); p.vol(m,('#4a4a5a','#24242e','#14141c','#08080c'),1); m=p.poly([(76,108,c),(84,108,c),(84,115,c),(76,115,c)]); p.vol(m,GO,1)
            # charreteras doradas con flecos
            for f in (-1,1):
                X=lambda P:[((x if f<0 else 160-x),)+tuple(r) for x,*r in P]
                q=p.poly(X([(66,89,c),(52,90),(46,97,c),(54,99),(64,97,c)])); p.vol(q,GO,2)
                for k in range(4): x=(48+k*4) if f<0 else 160-(48+k*4); p.put(p.line([(x,98),(x,102.5)]),GO[1]); p.dot(x,103,GO[2])
            # bufanda al cuello
            m=p.poly([(64,88,c),(96,88,c),(98,96,c),(80,99,c),(62,96,c)]); p.vol(m,RJ,2); m=p.poly([(68,96),(76,95),(74,108),(66,110,c)]); p.vol(m,RJ,2)
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): cab_brisa(p,ojos_t('brisa',Q),**Q); (llamas(p,'brisa',Q) if gt('furia')>.5 else None)
            # linterna y brazo de enfrente
            with p.tf((104,100),gt('ra'),(-gt('ral')*.42,gt('ral'))):
                with p.tf((138,112),gt('hh')): linterna(p,gt)
                m=p.taper([(106,99),(120,104),(132,104)],(15,14,11)); p.vol(m,NAV,2); m=p.taper([(129,98.5),(131,109.5)],(5,5)); p.vol(m,GO,1); mano(p,138,100,SKL,6.6)
    return p
# ---------------------------------------------------------------- AURORA
def ovillo_(p,x,y,r,pal=RS,ag=True,rot=0):
    """bola de estambre con vueltas de hilo y dos agujas"""
    m=p.disc(x,y,r); p.vol(m,pal,2)
    for k,a in enumerate((-.5,.2,.9,1.6)):
        with p.tf((x,y),rot+a*57):
            q=p.line([(x-r*.9,y-r*.35),(x,y-r*.62),(x+r*.9,y-r*.35)]); p.put(q,pal[3],m); p.put(sh(q,0,-1)&m&~q,pal[0])
    if ag:
        for a,col in ((-28,('#fff0dc','#d8b07a','#9a6a3a','#4a2e14')),(18,('#fff0dc','#d8b07a','#9a6a3a','#4a2e14'))):
            with p.tf((x,y),a):
                q=p.taper([(x-r*1.35,y+r*.2),(x+r*1.55,y+r*.2)],(2.4,2.4)); p.vol(q,col,1); q=p.disc(x-r*1.4,y+r*.2,2.2); p.vol(q,GO,1)
    return m
def telar(p,gt):
    """telarana de estambre: aro de madera con hilos rosas, como atrapasuenos gigante"""
    cx,cy,R=80,54,92; w=gt('w'); n=gt('hilos',1)
    a=p.disc(cx,cy,R)&~p.disc(cx,cy,R-6); p.vol(a,WD,2)
    for k in range(0,360,30): t=math.radians(k); q=p.taper([(cx+math.cos(t)*(R-3),cy+math.sin(t)*(R-3)),(cx+math.cos(t)*(R+3),cy+math.sin(t)*(R+3))],(4,4)); p.vol(q,RS,1)
    sp=[math.radians(k+15) for k in range(0,360,45)]
    for t in sp: p.part(p.taper([(cx,cy),(cx+math.cos(t)*(R-5),cy+math.sin(t)*(R-5))],(2,2)),RS[1],RS[3])
    for r in (22,40,58,74):
        P=[(cx+math.cos(t)*r*(1+.04*math.sin(w+t*3)),cy+math.sin(t)*r) for t in sp]
        for a_,b_ in zip(P,P[1:]+P[:1]): p.part(p.taper([a_,lerp(a_,b_,.5),b_],(1.8,1.6,1.8)),RS[0] if r%2 else RS[1],RS[3])
    for i,(t,L) in enumerate(((200,30),(250,46),(300,24),(338,40))):
        x,y=cx+math.cos(math.radians(t))*R,cy-math.sin(math.radians(t))*R; y2=y+L+math.sin(w+i)*2
        p.part(p.line([(x,y),(x+math.sin(w+i)*1.5,y2)]),RS[2],None); ovillo_(p,x+math.sin(w+i)*1.5,y2+5,5.4,(RS,MO,TQ,MO)[i],False)
def mechonL(p,P,w,pal=LV):
    m=p.taper(P,w); p.part(m,pal[1]); p.put(m&~sh(m,-2,-1),pal[2]); p.put(m&~sh(m,1,1),pal[0]); Q=Px.pts(p,P); p.put(p.line([(x+.8,y) for x,y in Q[4:int(len(Q)*.8):6]]),pal[3],m); return m
def cab_ovillo(p,OJ,**d):
    gt=lambda k,v=0:d.get(k,v)
    bk=p.poly([(64,26),(52,38),(48,54),(50,72),(56,84,c),(66,84),(72,70)]); p.part(bk,LV[2])
    # chongo de estambre con agujas
    with p.tf((82,10),math.sin(gt('w')*2)*2): ovillo_(p,82,10,12,MO,True,10)
    fc=cara(p,OJ,SKL,'#ff9fc0',50); OJ(p,fc)
    fr=fleco(p,LV)
    # ondas a los lados de la cara
    for f in (-1,1):
        g=(lambda P:P) if f<0 else (lambda P:[(160-x,y) for x,y in P]); mechonL(p,g([(60,52),(54,66),(58,78),(52,90)]),(10,10,8,.5))
    # broche de flor tejida y hilo rosa
    for x,y,r in ((104,40,5.6),(58,40,4.6)):
        for k in range(5): t=k*1.2566; q=p.disc(x+math.cos(t)*r*.6,y+math.sin(t)*r*.6,r*.5); p.vol(q,RS,1)
        q=p.disc(x,y,r*.34); p.vol(q,GO,1)
def ganchillo(p,gt):
    """baston de madera con un capullo de estambre morado arriba"""
    m=p.taper([(138,146),(138,40),(137,4),(136,-10)],(6.4,6.4,6,5)); p.vol(m,WD,2)
    for y in (128,92,56): q=p.taper([(134,y),(142,y+5)],(3,3)); p.vol(q,RS,1)
    for i in range(5): q=p.disc(136+math.sin(i*1.7)*3,-16+i*-2.6,9-i*.8,7-i*.5); p.vol(q,MO,2)
    for k in range(6): p.put(p.line([(128+k*3,-28),(132+k*3,-6)]),MO[3])
    m=p.taper([(144,-14),(152,-4),(150,10),(156,24)],(2,2,2,1)); p.part(m,MO[1])
def ovillo(parte='todo',**Q):
    gt=lambda k,d=0:Q.get(k,d); p=T(640,470,240,310); w=gt('w')
    with p.tf((80,SU),0,(0,0),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty'))):
        if parte in('todo','atras') and gt('telar',1): telar(p,gt)
        if parte=='atras' or not gt('vis',1): return p
        with p.tf((80,120),gt('lean'),(0,gt('baja'))):
            # pelo largo y ondulado de atras
            for f in (-1,1):
                g=(lambda P:P) if f<0 else (lambda P:[(160-x,y) for x,y in P]); o=lambda P:[(x+math.sin(w+y*.06)*max(0,y-70)*.04,y) for x,y in P]
                for P,ww in (([(60,56),(36,72),(28,96),(38,116),(26,134),(16,128)],(26,26,22,16,9,.6)),([(56,60),(46,86),(48,110),(40,128),(46,141)],(24,24,20,13,.6))): mechonL(p,o(g(P)),ww)
            # falda larga turquesa con punto de estambre
            m=p.poly([(62,106,c),(98,106,c),(110,122),(122,138),(124,146,c),(36,146,c),(38,138),(50,122)]); p.vol(m,TQ,3)
            for y in (124,132,140):
                for x in range(40,122,8): q=p.poly([(x,y-2),(x+4,y+2),(x+8,y-2),(x+4,y)]); p.put(q&m,TQ[2])
            p.put(p.taper([(38,142),(80,144),(122,142)],(3,3,3))&m,RS[1])
            # brazo de atras con la bola gigante
            with p.tf((58,100),gt('la')):
                m=p.taper([(58,99),(48,110),(42,121)],(15,14,12)); p.vol(m,CR,2); [p.put(p.line([(46+k*4,104),(44+k*3,118)]),CR[2],m) for k in range(3)]; q=p.taper([(38,119),(47,123)],(6,6)); p.vol(q,RS,1)
                ovillo_(p,30,124+math.sin(w)*1.2,15,RS,True,-10); mano(p,42,126,SKL,6.4)
            # sueter de trenzas
            m=p.poly([(60,90,c),(100,90,c),(102,108,c),(58,108,c)]); p.vol(m,CR,2)
            for x in (70,80,90):
                for y in range(94,106,4): q=p.poly([(x-3,y),(x,y+3),(x+3,y),(x,y+1.4)]); p.put(q&m,CR[2])
            m=p.poly([(56,106,c),(104,106,c),(104,112,c),(56,112,c)]); p.vol(m,CR,1); [p.put(p.line([(x,106),(x,112)]),CR[2],m) for x in range(58,104,3)]
            m=p.taper([(64,90),(80,96),(96,90)],(6,6,6)); p.vol(m,CR,1)
            # hilo rosa que la envuelve
            Hq=[(40,100),(60,104),(80,99),(102,104),(120,98)]; p.part(p.taper([(x,y+math.sin(w*2+x*.1)) for x,y in Hq],(2,2,2,2,2)),RS[1],RS[3])
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): cab_ovillo(p,ojos_t('ovillo',Q),**Q); (llamas(p,'ovillo',Q) if gt('furia')>.5 else None)
            with p.tf((104,100),gt('ra'),(-gt('ral')*.42,gt('ral'))):
                with p.tf((138,112),gt('hh')): ganchillo(p,gt)
                m=p.taper([(102,99),(116,106),(131,110)],(15,14,11)); p.vol(m,CR,2); [p.put(p.line([(110+k*5,101),(108+k*5,113)]),CR[2],m) for k in range(3)]; q=p.taper([(129,104),(131,116)],(6,6)); p.vol(q,RS,1); mano(p,138,110,SKL,6.6)
    return p
# ---------------------------------------------------------------- BRIDGET
def florete(p,gt,L=1):
    """florete de plata: hoja larga y cazoleta con lirio"""
    m=p.taper([(140,122),(140,96)],(4.4,4.4)); p.vol(m,('#5a4a7a','#3a2c5a','#241a3c','#120c20'),1)
    m=p.disc(140,124,4.4); p.vol(m,AG,1)
    m=p.poly([(126,96,c),(154,96,c),(152,88),(140,84,c),(128,88)]); p.vol(m,AG,2); p.put(p.disc(140,90,3.2),LA[1]); p.dot(139,89,'#ffffff')
    m=p.taper([(140,86),(140,30),(140,-40*L)],(4.6,3.6,1)); p.vol(m,AG,1); p.put(p.line([(141,84),(141,-30*L)]),'#ffffff',m)
    if gt('brillo'):
        for k in (0,1): p.put(p.taper([(140-6,-10+k*30),(140,-14+k*30),(140+6,-10+k*30)],(.4,2,.4)),'#ffffff')
def medalla(p,gt):
    """medallon de esgrima detras: aro de plata con laureles y dos floretes cruzados"""
    cx,cy,R=80,52,80; w=gt('w')
    a=p.disc(cx,cy,R)&~p.disc(cx,cy,R-7); p.vol(a,AG,2)
    a=p.disc(cx,cy,R-9)&~p.disc(cx,cy,R-12); p.part(a,LA[1],LA[3])
    for f in (-1,1):
        for k in range(9):
            t=math.radians(200+k*16) if f<0 else math.radians(-20-k*16); x,y=cx+math.cos(t)*(R+5),cy-math.sin(t)*(R+5)
            with p.tf((x,y),math.degrees(-t)+90*f): q=p.poly([(x-3,y,c),(x,y-7,c),(x+3,y,c),(x,y+3,c)]); p.vol(q,GO,1)
    for a_ in (-38,38):
        with p.tf((cx,cy+10),a_):
            q=p.taper([(cx,cy+60),(cx,cy-60)],(4,1.2)); p.vol(q,AG,1); q=p.poly([(cx-9,cy+44,c),(cx+9,cy+44,c),(cx+7,cy+38),(cx,cy+35,c),(cx-7,cy+38)]); p.vol(q,AG,1)
    for k in range(12):
        t=k*.5236+w*.4; x,y=cx+math.cos(t)*(R-24),cy+math.sin(t)*(R-24)
        if k%3==0: estrella(p,x,y,3.6,('#ffffff','#ece4ff','#a88aff','#33226e'),.3)
def careta(p,x,y,k=1):
    """careta de esgrima de malla con la cruz de lila"""
    with p.tf((x,y),-14,(0,0),k):
        m=p.poly([(x-11,y-12,c),(x+11,y-12,c),(x+13,y+4),(x+8,y+14,c),(x-8,y+14,c),(x-13,y+4)]); p.vol(m,('#5a5a72','#34344a','#22222e','#101018'),2)
        for i in range(-10,12,3): p.put(p.line([(x+i,y-12),(x+i,y+14)]),'#6e6e8a',ero(m,2)); p.put(p.line([(x-12,y+i),(x+12,y+i)]),'#6e6e8a',ero(m,2))
        q=p.poly([(x-13,y+8,c),(x+13,y+8,c),(x+10,y+20,c),(x-10,y+20,c)]); p.vol(q,BLA,1); q=p.taper([(x-12,y-12),(x,y-14),(x+12,y-12)],(3,3,3)); p.vol(q,BLA,1)
def cab_brigid(p,OJ,**d):
    gt=lambda k,v=0:d.get(k,v); w=gt('w')
    bk=p.poly([(64,26),(52,38),(48,54),(50,72),(56,84,c),(66,84),(72,70)]); p.part(bk,SV[2])
    fc=cara(p,OJ,SKL,'#ffa8c8',50); OJ(p,fc)
    fleco(p,SV)
    # trenza que cae por el hombro
    T_=[(104,54),(108,64),(106,74),(109,84),(107,94)]
    for i in range(len(T_)-1):
        a,b=T_[i],T_[i+1]
        for k in (0,1):
            q=p.disc(*lerp(a,b,.3+k*.45),4.6-i*.4,3.8-i*.2); p.vol(q,SV,1); p.put(p.line([lerp(a,b,.2+k*.45),lerp(a,b,.42+k*.45)]),SV[3],q)
    q=p.taper([(103,97),(111,97)],(3.4,3.4)); p.vol(q,LA,1); m=vela(p,[(107,99),(105,106),(108,112)],(5,4,.5),SV)
    # diadema de plata con lirio lila
    m=p.taper([(56,43),(64,34),(82,29.6),(100,34),(108,43)],(3,4,4.4,4,3)); p.vol(m,AG,1)
    for P in ([(82,30),(76,20),(80,12),(82,18)],[(82,30),(88,20),(84,12),(82,18)],[(82,30),(82,14),(82,8)]): q=p.poly(P) if len(P)>3 else p.taper(P,(5,4,.5)); p.vol(q,LA,1)
    q=p.disc(82,30,3); p.vol(q,AG,1)
def brigid(parte='todo',**Q):
    gt=lambda k,d=0:Q.get(k,d); p=T(620,470,230,310); w=gt('w')
    with p.tf((80,SU),0,(0,0),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty'))):
        if parte in('todo','atras') and gt('med',1): medalla(p,gt)
        if parte=='atras' or not gt('vis',1): return p
        with p.tf((80,120),gt('lean'),(0,gt('baja'))):
            # pelo largo de atras
            for f in (-1,1):
                g=(lambda P:P) if f<0 else (lambda P:[(160-x,y) for x,y in P]); o=lambda P:[(x+math.sin(w+y*.05)*max(0,y-70)*.03,y) for x,y in P]
                if f<0: mechonL(p,o(g([(60,56),(40,72),(34,96),(42,114),(36,128)])),(24,22,18,12,.6),SV)
                else: mechonL(p,o(g([(60,56),(48,74),(48,92)])),(20,18,.6),SV)
            # piernas: calzon blanco, medias largas y zapatillas
            for x in (66,94):
                m=p.poly([(x-9,116,c),(x+9,116,c),(x+8,128,c),(x-8,128,c)]); p.vol(m,BLA,2)
                m=p.poly([(x-7.5,127,c),(x+7.5,127,c),(x+7,140,c),(x-7,140,c)]); p.vol(m,BLA,1); p.put(p.line([(x-7,129),(x+7,129)]),LA[2],m)
                m=p.poly([(x-9,139,c),(x+9,139,c),(x+11,146.5,c),(x-10,146.5,c)]); p.vol(m,LA,2); p.put(m&(p.yy>144.4),LA[3])
            # chaqueta de esgrima: cuerpo blanco, cierre en diagonal y peto de plata
            m=p.poly([(60,104,c),(100,104,c),(104,118,c),(56,118,c)]); p.vol(m,BLA,3)
            with p.tf((56,100),gt('la')):
                m=p.taper([(58,99),(46,108),(42,120)],(15,14,12)); p.vol(m,BLA,2)
                careta(p,34,120+math.sin(w)*1,1); mano(p,40,124,SKL,6)
            m=p.poly([(60,90,c),(100,90,c),(102,106),(98,110,c),(62,110,c),(58,106)]); p.vol(m,BLA,2)
            p.put(p.line([(70,90),(92,108)]),BLA[3],m); [p.put(p.disc(x,y,1),LA[2],m) for x,y in ((76,95),(82,100),(88,105))]
            m=p.poly([(62,96,c),(74,92),(78,104),(72,110,c),(62,108)]); p.vol(m,AG,2); estrella(p,69,101,4,('#ffffff','#ece4ff','#a88aff','#33226e'),.36)
            m=p.poly([(57,108,c),(103,108,c),(103,113,c),(57,113,c)]); p.vol(m,LA,1); q=p.disc(80,110.5,3.4); p.vol(q,AG,1)
            m=p.poly([(66,88,c),(94,88,c),(92,95,c),(68,95,c)]); p.vol(m,BLA,1); p.put(p.line([(68,92),(92,92)]),LA[1],m)
            # hombros con capa corta lila
            m=p.poly([(60,90,c),(46,96),(40,110),(52,108),(60,100)]); p.vol(m,LA,2)
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): cab_brigid(p,ojos_t('brigid',Q),**Q); (llamas(p,'brigid',Q) if gt('furia')>.5 else None)
            with p.tf((104,100),gt('ra'),(-gt('ral')*.42,gt('ral'))):
                with p.tf((140,112),gt('hh'),(0,0)): florete(p,gt)
                m=p.taper([(102,99),(118,106),(132,112)],(15,14,11)); p.vol(m,BLA,2); m=p.taper([(128,106),(134,118)],(8,8)); p.vol(m,AG,1); mano(p,140,120,AG,7)
    return p
NU.update(brisa=brisa,ovillo=ovillo,brigid=brigid)
