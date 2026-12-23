# TITANES CHIBI dibujados directo en chibi (Lana, Freya, Astra). Suelo en y=147, cuello en y=94, cabeza escalada 1.5
from rigc import *
E_=1.18; PES.update(lana=1,garra=1,astra=1)
GLO.update(lana=('#3f97f0','#bfe6ff','#ffffff','#1f3f7a'),garra=('#f26a1a','#ffd23c','#ffffff','#7a240c'),astra=('#8a4dff','#8ff7e0','#ffffff','#2a1a66'))
WL=('#ffffff','#eef2fb','#c6d0e8','#8c9ac0'); HN=('#fff0bc','#eab54e','#b2742a','#6a3c16'); BL=('#d8edff','#93c3f0','#5789c8','#2f4f86'); GO=('#fff2b4','#f2bd45','#b8792a','#6a4418'); WH_=('#ffffff','#f3f0f4','#c8c6da','#8a88a8'); WD=('#d8a068','#a06a3a','#6e4222','#40240f'); SKL=('#fff0e0','#ffd9bd','#eeb092','#c07a62'); BR=('#b07a4c','#7e4c2a','#54301a','#321a0e')
PAL.setdefault('lana',dict(pelo=('#ffffff','#eef2fb','#8c9ac0','#5a6a9a'))); PAL.setdefault('garra',dict(pelo=('#9a6438','#6e4022','#4a2814','#2a1408'))); PAL.setdefault('astra',dict(pelo=('#c0fff2','#5fd0c4','#3490a4','#1c3a66')))
def lanita(p,D,pal=WL,ol=OL,k=2):
    """bolas de lana pegadas: una sola orilla por fuera y sombra suave entre bola y bola"""
    m=np.zeros_like(p.a)
    for x,y,r in D: m|=p.disc(x,y,r)
    p.part(m,pal[1],ol)
    for x,y,r in D:
        d=p.disc(x,y,r); p.put(d,pal[1]); p.put(d&~p.disc(x-r*.16,y-r*.2,r*.94),pal[2]); p.put(d&~p.disc(x+r*.13,y+r*.15,r*.97)&~p.disc(x-r*.16,y-r*.2,r*.94)|(d&~p.disc(x+r*.13,y+r*.15,r*.97)),pal[0])
    e=m&~ero(m,1); p.put(e&(p.yy>D[0][1]+4),pal[3]) if False else None
    return m
def cara(p,OJ,S_,rubor='#ffa99a',bajo=52):
    er=p.poly([(59,55),(54,54.5),(51.5,59),(54,66),(60,68.5,c),(63,61)]); p.vol(er,S_,1); p.put(p.poly([(58,57.5),(55.5,58.5),(56.5,63),(59.5,65)]),S_[2],er)
    fc=p.poly([(62,42,c),(62,62),(64,69),(70,75),(79,78.4),(88,75.6),(94,69.6),(96.4,63),(96.5,54),(96,42,c)]); p.part(fc,S_[1]); p.put(fc&~sh(fc,0,-2)&(p.yy>70),S_[2])
    p.put(p.poly([(62,42,c),(96,42,c),(96,bajo),(84,bajo+3),(74,bajo+3),(66,bajo+6),(62,bajo+11,c)]),S_[2],fc)
    for x in (66.5,92): p.put(p.disc(x,70,2.6,1.4),rubor,fc)
    return fc
def cuerno(p,f,P,w,pal=HN,n=9):
    g=[(x if f<0 else 162-x,y) for x,y in P]; m=p.taper(g,w); p.vol(m,pal,2)
    Q=Px.pts(p,g); 
    for i in range(1,n):
        j=int(len(Q)*i/n); a=Q[j]; d=Q[min(len(Q)-1,j+3)]-Q[max(0,j-3)]; d=d/(np.linalg.norm(d)+1e-9); r=np.interp(i/n,np.linspace(0,1,len(w)),w)*.5; q=p.line([(a[0]-d[1]*r,a[1]+d[0]*r),(a[0]+d[0]*1.2,a[1]+d[1]*1.2),(a[0]+d[1]*r,a[1]-d[0]*r)]); p.put(q,pal[3],m); p.put(sh(q,1,1)&~q,pal[0],m)
    return m
def espj(P): return [(162-q[0],)+tuple(q[1:]) for q in P]
def mano(p,x,y,S_,r=5.5):
    m=p.disc(x,y,r,r*.95); p.vol(m,S_,1); [p.put(p.line([(x+d,y-r*.5),(x+d+.4,y+r*.5)]),S_[3],m) for d in (-2,1.4)]; return m
# ---------------------------------------------------------------- LANA
def oveja(p,x,y,k=1,mira=1,gl='#8fd4ff',w=0):
    """oveja guardiana sobre su nube"""
    with p.tf((0,0),0,(x,y),(k*mira,k)):
        lanita(p,[(-15,13,6),(15,13,6),(-7,15,7),(7,15,7),(0,14,7)],('#ffffff','#d8e6fa','#a6bfe4','#6c86b8'))
        lanita(p,[(-10,-1,7),(-9,5,6),(-2,-5,8),(6,-2,7),(5,5,7),(-2,5,7),(-1,0,8)])
        h=p.poly([(7,-8),(14,-9),(19,-4),(18,3),(13,6),(8,3)]); p.vol(h,('#6a6488','#48425e','#322c46','#1c1828'),1)
        m=p.taper([(9,-7),(5,-11),(3,-6),(6,-3)],(4,3.4,2.4,.8)); p.vol(m,HN,1)
        e=p.poly([(11.4,-4.6,c),(17,-3,c),(16.4,.6),(12.4,.4)]); p.put(e,gl); p.put(p.disc(14.2,-1.8,1.1),'#ffffff')
        lanita(p,[(9,-10,4),(13,-11,3.6)])
def cab_lana(p,OJ,**d):
    gt=lambda k,v=0:d.get(k,v); b=1+.02*math.sin(gt('w')*2)+gt('puf')*.16
    lanita(p,[(x,y,r*b) for x,y,r in ((45,79,8),(39,68,10),(38,54,11),(43,40,11),(53,28,11),(67,20,11.5),(83,16.5,12),(98,21,11),(110,31,10.5),(117,44,10.5),(118,58,9.5),(113,70,8.5),(56,60,10),(50,70,9),(104,58,10),(106,70,7),(60,44,12),(101,44,12))])
    fc=cara(p,OJ,SKL,'#ff9fa0',50); OJ(p,fc)
    lanita(p,[(x,y,r*(1+gt('puf')*.1)) for x,y,r in ((58,57,6.5),(102,57,6),(60,47,8),(100,47,8),(68,41,8.6),(94,40,8.6),(77,38,9.4),(87,38,8.6),(82,31,11),(66,31,10),(98,31,10))])
    # cuernos de carnero
    S0=[(63,32),(53,20),(39,18),(28,28),(28,42),(38,49),(46,42),(41,36)]
    for f in (-1,1): cuerno(p,f,S0,(11,12,11.4,10,8.4,6.4,4,1.4),n=10)
    # diadema de oro con estrella azul y lazo
    m=p.taper([(62,34),(72,29),(82,27.5),(92,29),(101,34)],(3,4,4.6,4,3)); p.vol(m,GO,1)
    P=[(82+math.cos(a*.6283-1.5708)*(9 if a%2==0 else 4),27+math.sin(a*.6283-1.5708)*(9 if a%2==0 else 4),c) for a in range(10)]; m=p.poly(P); p.vol(m,GO,1); m=p.disc(82,27.4,3); p.vol(m,BL,1); p.dot(81,26,'#ffffff')
def lana(parte='todo',**Q):
    gt=lambda k,d=0:Q.get(k,d); p=T(520,420,180,270); w=gt('w')
    with p.tf((80,SU),0,(0,0),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty'))):
        if parte in('todo','atras'):
            for i,(x,y,k,mi) in enumerate(((16,-24,1.2,1),(13,108,1.2,1),(182,112,1.2,-1))):
                if gt('o%d'%i,1): oveja(p,gt('ox%d'%i,x),gt('oy%d'%i,y+math.sin(w+i*2)*3),k,gt('om%d'%i,mi))
        if parte=='atras' or not gt('vis',1): return p
        with p.tf((80,120),gt('lean'),(0,gt('baja'))):
            # botas con lana
            for x in (65,95): m=p.poly([(x-9,128,c),(x+9,128,c),(x+12,141),(x+11,146.5,c),(x-11,146.5,c),(x-11,140)]); p.vol(m,BR,2); p.put(m&(p.yy>143.6),BR[3]); lanita(p,[(x-7,130,4.4),(x,131,4.8),(x+7,130,4.4)])
            # vestido
            m=p.poly([(62,108,c),(98,108,c),(114,120),(123,133,c),(113,138),(104,133,c),(95,140),(86,135,c),(80,141),(74,135,c),(65,140),(56,133,c),(47,138),(37,133,c),(46,120)]); p.vol(m,BL,3)
            for P in ([(60,112),(50,124),(44,134)],[(100,112),(110,124),(116,134)],[(54,114),(40,130)],[(106,114),(120,130)]): p.put(p.line(P),BL[3],m)
            p.put(m&~sh(m,0,-3)&sh(m,0,-1),'#ffffff'); p.put(m&~sh(m,0,-1),BL[3])
            # mandil de placas blancas con orilla de oro
            m=p.poly([(64,107,c),(96,107,c),(104,122),(100,131),(90,130,c),(80,137),(70,130,c),(60,131),(56,122)]); p.vol(m,WH_,3); p.put(m&~ero(m,2)&(p.yy>110),GO[1]); p.put(m&~ero(m,1)&(p.yy>110),GO[2])
            for P in ([(72,111),(68,121),(67,127)],[(88,111),(92,121),(93,127)]): p.put(p.line(P),WH_[2],m)
            st=[(80+math.cos(a*.6283-1.5708)*(6.5 if a%2==0 else 2.8),121+math.sin(a*.6283-1.5708)*(6.5 if a%2==0 else 2.8),c) for a in range(10)]; m=p.poly(st); p.vol(m,GO,1)
            # torso y brazo de atras
            with p.tf((56,102),gt('la')):
                m=p.taper([(52,103),(42,113),(36,120)],(15,14,10)); p.vol(m,BL,2); m=p.taper([(33.5,117),(40,123.5)],(5,5)); p.vol(m,GO,1); mano(p,32,126,SKL,6)
                lanita(p,[(47,101,6.4),(53,97,7),(44,107,5)])
            m=p.poly([(60,90,c),(100,90,c),(99,110,c),(61,110,c)]); p.vol(m,BL,2); m=p.poly([(66,92,c),(94,92,c),(96,111,c),(64,111,c)]); p.vol(m,WH_,2)
            m=p.poly([(59,107,c),(101,107,c),(102,112.5,c),(58,112.5,c)]); p.vol(m,GO,1)
            # cuello de lana y campana
            lanita(p,[(60,95,6.5),(70,98,7),(90,98,7),(100,95,6.5),(80,99,7.4)])
            m=p.poly([(80,99),(74.5,103),(73,111,c),(87,111,c),(85.5,103)]); p.vol(m,GO,2); m=p.disc(80,112,2.2); p.part(m,GO[3]); p.put(p.line([(74,109),(86,109)]),GO[3])
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): cab_lana(p,ojos_t('lana',Q),**Q); (llamas(p,'lana',Q) if gt('furia')>.5 else None)
            # cayado y brazo de enfrente
            with p.tf((104,102),gt('ra'),(-gt('ral')*.42,gt('ral'))):
                cayado(p,gt('cr'))
                m=p.taper([(108,103),(120,111),(131,112)],(15,14,10)); p.vol(m,BL,2); m=p.taper([(129,106.5),(130,117.5)],(5,5)); p.vol(m,GO,1); mano(p,137,112,SKL,7)
                lanita(p,[(107,98,7),(114,101,6.4),(116,107,5)])
    return p
def cayado(p,rot=0):
    with p.tf((137,112),rot):
        m=p.taper([(137,146),(137,90),(136,30),(134,0),(136,-18),(148,-31),(164,-28),(171,-14),(163,-3),(154,-8)],(8,8,8,8.6,9,9.4,9,8,6,3)); p.vol(m,WD,2)
        for y in (138,96,60,24): q=p.poly([(130,y-3.4,c),(144,y-3.4,c),(144,y+3.4,c),(130,y+3.4,c)]); p.vol(q&dil(m,1),GO,1)
        p.put(p.line([(139,130),(139,100)]),WD[3],m); p.put(p.line([(135,84),(135,66)]),WD[3],m); p.put(p.line([(137,52),(137,34)]),WD[3],m)
        for x,y in ((140,-23),(156,-31),(169,-20)): q=p.disc(x,y,3); p.vol(q,BL,1); p.dot(x-.5,y-1,'#ffffff')
        # lazo, borla y campanita que cuelga
        for P in ([(137,8,c),(150,2),(156,10),(148,15)],[(137,8,c),(124,2),(119,10),(127,15)]): q=p.poly(P); p.vol(q,BL,2)
        for P,ww in (([(135,10),(130,24),(133,38)],(5,5,1)),([(139,10),(147,22),(144,36)],(5,5,1))): q=p.taper(P,ww); p.vol(q,BL,1)
        q=p.disc(137,8.6,4); p.vol(q,GO,1)
        p.put(p.line([(154,-8),(154,2)]),GO[3]); q=p.poly([(154,-1),(149,4),(148,12,c),(160,12,c),(159,4)]); p.vol(q,GO,1); q=p.disc(154,13,1.8); p.part(q,GO[3])
# ---------------------------------------------------------------- FREYA
HF=('#a86c3c','#764624','#522c16','#301808'); TN=('#f6be88','#dd9256','#b4662f','#7c3e1c'); BN=('#fffaea','#eedcb0','#bd9a62','#70522c'); FU=('#fff6dc','#ecd6a6','#c29c66','#7c5a34'); AC=('#f4faff','#b9c6d6','#7a889e','#3e4860')
def mecha(p,P,w,pal=HF):
    m=p.taper(P,w); p.part(m,pal[1]); p.put(m&~sh(m,-2,-1),pal[2]); p.put(m&~sh(m,1,1),pal[0]); return m
def brasa(p,m,cx,cy,r0,r1):
    """puntas del pelo encendidas"""
    d=np.hypot(p.xx-cx,(p.yy-cy)*1.05); t=(d-r0)/(r1-r0); B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16; g=B[np.arange(p.H)%4][:,np.arange(p.W)%4]
    for lo,col in ((0,'#a83a14'),(.34,'#ea5c1c'),(.7,'#ffa838')): p.put(m&(t+ (g-.5)*.3>lo),col)
def piel(p,P,S_=FU,n=10,L=8,seed=3):
    """orilla de piel esponjada: mechones pegados con una sola orilla"""
    Q=Px.pts(p,P); rr=np.random.RandomState(seed); M=[]; al=np.zeros_like(p.a)
    for i in range(n+1):
        j=int((len(Q)-1)*i/n); a=Q[j]; d=Q[min(len(Q)-1,j+4)]-Q[max(0,j-4)]; d=d/(np.linalg.norm(d)+1e-9); l=L*(.85+.4*rr.rand()); k=(rr.rand()-.3)*3.4
        m=p.taper([(a[0]+d[1]*L*.35,a[1]-d[0]*L*.35),(a[0]-d[1]*l*.45,a[1]+d[0]*l*.45),(a[0]-d[1]*l+d[0]*k,a[1]+d[0]*l+d[1]*k)],(L*.9,L*.95,.3)); M.append(m); al|=m
    p.part(al,S_[1])
    for m in M: p.put(m,S_[1]); p.put(m&~sh(m,-1,-2),S_[2])
    p.put(al&~sh(al,0,2),S_[0]); return al
def melena(p,**d):
    gt=lambda k,v=0:d.get(k,v); w=gt('w'); al=np.zeros_like(p.a)
    L=[([(60,66),(52,82),(54,94),(44,104)],(16,15,10,.4)),([(58,58),(43,72),(43,86),(29,95)],(19,17,11,.4)),([(58,46),(40,56),(35,70),(20,74)],(20,18,11,.4)),([(60,36),(41,38),(33,50),(19,49)],(20,18,11,.4)),([(66,27),(50,22),(41,29),(28,23)],(20,17,10,.4)),([(76,22),(64,11),(54,13),(45,4)],(18,15,9,.4))]
    R=[([(102,66),(110,82),(107,94),(118,103)],(16,15,10,.4)),([(104,58),(119,71),(119,85),(134,92)],(19,17,11,.4)),([(104,46),(122,55),(127,68),(142,71)],(20,18,11,.4)),([(102,36),(121,37),(130,48),(144,45)],(20,18,11,.4)),([(96,27),(112,21),(121,28),(134,20)],(20,17,10,.4)),([(88,22),(99,10),(108,13),(117,3)],(18,15,9,.4)),([(80,24),(78,10),(84,4),(79,-6)],(15,12,8,.4))]
    m=p.disc(81,50,33,32); p.part(m,HF[2]); al|=m
    for i,(P,ww) in enumerate(L+R): Pq=[(x,y) if k<2 else (x+math.sin(w+i)*.8*(k-1),y+math.cos(w+i*1.3)*.8*(k-1)) for k,(x,y) in enumerate(P)]; m=mecha(p,Pq,ww); al|=m; p.put(p.line([lerp(Pq[0],Pq[1],.6),Pq[1],lerp(Pq[1],Pq[2],.8)]),HF[3],m)
    b=gt('br')*(1+.12*math.sin(w*3)); brasa(p,al,81,48,50-20*b,68-22*b)
def cab_freya(p,OJ,**d):
    gt=lambda k,v=0:d.get(k,v)
    # cuernos de hueso
    for f in (-1,1):
        cuerno(p,f,[(61,31),(49,26),(40,15),(40,1),(47,-10)],(12,11.5,9,5.4,.8),BN,7); g=(lambda P:P) if f<0 else espj; m=p.taper(g([(62,33),(53,27)]),(15,15)); p.vol(m,GO,2)
    fc=cara(p,OJ,TN,'#c8623c',50)
    for P in ([(63,64,c),(72,69,c),(71,72,c),(63,67,c)],[(63.5,69,c),(71,73.5,c),(69,75.5,c),(65,72,c)],[(97,64,c),(90,69,c),(91,72,c),(97,67,c)],[(96,69,c),(90,73.5,c),(91,75.5,c),(95,72,c)]): p.put(p.poly(P),'#b3262a',fc)
    OJ(p,fc)
    # colmillos
    for x in (76.4,87): m=p.poly([(x-1.6,76,c),(x+1.6,76,c),(x+.2,70.6,c)],.4); p.put(m,'#fffaea',fc)
    fr=p.poly([(60,60,c),(55,50),(54,38),(60,27),(72,20),(86,19),(99,24),(107,35),(108,48),(104,62,c),(100,55),(97,48,c),(93,57,c),(89,49),(86,45,c),(82,57,c),(78,48),(75,44,c),(70,56,c),(67,49),(65,47,c)]); p.part(fr,HF[1])
    p.put(p.poly([(98,26),(108,40),(107,52),(104,62,c),(99,50),(97,40)]),HF[2],fr)
    for P in ([(70,56,c),(71,49),(75,44.5,c),(73,50)],[(82,57,c),(83,50),(86,45.5,c),(84.5,50)],[(93,57,c),(94,51),(97,48,c),(95.5,52)],[(60,60,c),(60,52),(64,47,c),(62,53)]): p.put(p.poly(P),HF[2],fr)
    for P in ([(75,43),(74,36),(77,28)],[(86,44),(87,36),(85,28)],[(97,47),(97,38),(92,29)],[(65,46),(64,38),(67,30)]): p.put(p.line(P),HF[3],fr)
    for P in ([(67,43,c),(68,37),(71,34,c),(71,40)],[(79,42,c),(80,35),(84,33,c),(83,40)],[(90,42,c),(90,35),(93,35,c),(94,42)]): p.put(p.poly(P),HF[0],fr)
    # diadema de cuero con craneo de lobo
    m=p.taper([(57,37),(68,29),(82,26.5),(96,29),(106,37)],(6,6.6,7,6.6,6)); p.vol(m,BR,2)
    for x,y in ((64,31.6),(70,28.8),(94,28.8),(100,31.8)): q=p.disc(x,y,1.7); p.vol(q,GO,1)
    m=p.poly([(73,17,c),(76,20),(88,20),(91,17,c),(92.5,24),(89,30),(87,37),(82,40),(77,37),(75,30),(71.5,24)]); p.vol(m,BN,2)
    for x,s_ in ((77.6,1),(86.4,-1)): p.put(p.poly([(x-2.6,25-s_*.8,c),(x+2.6,25+s_*.8,c),(x+1,29.4),(x-1.4,29.2)]),'#2a1408'); p.put(p.disc(x,27.2,1,1),'#ff7a1e')
    p.put(p.poly([(82,32,c),(83.6,35,c),(80.4,35,c)]),'#4a2c14'); [p.put(p.line([(x,37),(x,39)]),BN[3],m) for x in (79.6,82,84.4)]
def hacha(p,gt):
    """hacha doble con brasas"""
    m=p.taper([(130,146),(130,60),(130,-24)],(8,8,8)); p.vol(m,WD,2)
    for y in range(74,112,7): q=p.poly([(125.5,y,c),(134.5,y-4,c),(134.5,y,c),(125.5,y+4,c)]); p.put(q&m,BR[2]); p.put(q&m&~sh(q,0,1),BR[0])
    for f in (-1,1):
        g=lambda P:[((130+(x-130)*f),)+((y,)+tuple(r)) for x,y,*r in P]
        b=p.poly(g([(133,-14,c),(146,-18),(158,-30,c),(171,-14),(174,4),(170,22),(157,38,c),(146,26),(133,22,c)])); p.vol(b,AC,3)
        e=b&~sh(b,-f*5,0)&(np.abs(p.xx-130)>26); p.put(e,AC[0]); p.put(e&~sh(e,f*1,0) if False else b&~sh(b,-f*2,0)&(np.abs(p.xx-130)>30),'#ffffff')
        q=p.poly(g([(134,-8,c),(143,-10),(149,-4),(149,12),(143,18),(134,16,c)])); p.vol(q,GO,2); q=p.poly(g([(136,-3,c),(142,-4),(145,1),(145,8),(142,12),(136,11,c)])); p.vol(q,BR,1)
        for P in ([(149,2),(156,-3),(160,3),(168,-2)],[(150,12),(156,14),(159,21),(164,22)],[(152,-10),(157,-16),(158,-22)]): p.crack(g(P),('#ff5a1e','#ffd23c'),b)
    m=p.poly([(124,-22,c),(136,-22,c),(137,28,c),(123,28,c)]); p.vol(m,GO,2); m=p.poly([(130,-9,c),(135,2,c),(130,14,c),(125,2,c)]); p.vol(m,('#ffd23c','#f2541c','#a8280e','#5a1408'),1); p.dot(129,-2,'#ffffff')
    m=p.poly([(126,-22,c),(134,-22,c),(132,-34),(130,-41,c),(128,-34)]); p.vol(m,AC,1)
    lanita_=[(123,36),(130,40),(137,36)]; piel(p,[(122,30),(130,32),(138,30)],FU,4,7,2)
def garra(parte='todo',**Q):
    gt=lambda k,d=0:Q.get(k,d); p=T(700,440,270,290); w=gt('w'); g_=math.cos(math.radians(gt('giro'))); g_=1 if not gt('giro') else (1 if g_>=0 else -1)*max(.3,abs(g_))
    with p.tf((80,SU),0,(0,0),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty')),(g_,1)):
        if gt('libre',None):
            x,y,a=gt('libre')
            with p.tf((130,20),a,(x-130,y-20)): hacha(p,gt)
        if parte=='atras' or not gt('vis',1): return p
        with p.tf((80,120),gt('lean'),(0,gt('baja'))):
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): melena(p,**Q)
            # capa de piel atras
            m=p.poly([(58,92,c),(102,92,c),(116,112),(120,136,c),(110,131),(104,142,c),(94,134),(80,144,c),(66,134),(56,142,c),(50,131),(40,136,c),(44,112)]); p.vol(m,HF,3); 
            # piernas y botas de piel
            for x in (64,96):
                m=p.poly([(x-8,122,c),(x+8,122,c),(x+9,134,c),(x-9,134,c)]); p.vol(m,TN,2)
                m=p.poly([(x-10,131,c),(x+10,131,c),(x+13,142),(x+12,146.5,c),(x-12,146.5,c),(x-12,141)]); p.vol(m,BR,2); p.put(m&(p.yy>143.6),BR[3]); piel(p,[(x-9,129),(x,130),(x+9,129)],FU,5,7,int(x))
            # falda de cuero y placas
            m=p.poly([(60,108,c),(100,108,c),(108,126,c),(98,132),(90,127,c),(80,138),(70,127,c),(62,132),(52,126,c)]); p.vol(m,BR,3)
            for x in (66,75,85,94): p.put(p.line([(x,112),(x+(x-80)*.3,128)]),BR[3],m)
            piel(p,[(56,124),(66,129),(74,126)],FU,4,6,5); piel(p,[(86,126),(94,129),(104,124)],FU,4,6,6)
            m=p.poly([(71,109,c),(89,109,c),(88,126),(80,137,c),(72,126)]); p.vol(m,('#d8504a','#a82a2c','#741820','#420c14'),2); m=p.poly([(80,116,c),(84,122,c),(80,129,c),(76,122,c)]); p.vol(m,GO,1)
            # brazo de atras en la cintura
            with p.tf((56,100),gt('la')):
                m=p.taper([(56,99),(42,106),(40,117)],(15,14,12)); p.vol(m,TN,2); m=p.taper([(40,113),(46,121)],(13,13)); p.vol(m,BR,2)
                for a,b in (((36,115),(44,111)),((39,120),(48,116))): p.put(p.line([a,b]),FU[1],m)
                mano(p,50,122,TN,7)
            # torso
            m=p.poly([(60,92,c),(100,92,c),(99,102),(97,112,c),(63,112,c),(61,102)]); p.vol(m,TN,2); p.put(p.line([(80,104),(80,110)]),TN[3],m)
            m=p.poly([(60,91,c),(100,91,c),(99,103),(88,105.5),(80,103),(72,105.5),(61,103)]); p.vol(m,BR,2); [p.put(p.line([(78,y),(82,y+2)]),FU[1],m) for y in (96,99)]
            m=p.poly([(58,108,c),(102,108,c),(103,114.5,c),(57,114.5,c)]); p.vol(m,BR,1); m=p.disc(80,111,6.4,5.6); p.vol(m,GO,2); m=p.disc(80,111,3); p.vol(m,('#ffd23c','#f2541c','#a8280e','#5a1408'),1)
            # hombreras de piel y collar de colmillos
            piel(p,[(40,102),(50,95),(62,93),(72,97)],FU,8,11,1); piel(p,[(88,97),(98,93),(110,95),(120,102)],FU,8,11,9)
            for i,(x,y) in enumerate(((66,98),(72,101.5),(78.5,103),(85,101.8),(91,98.6))): m=p.poly([(x-2.6,y,c),(x+2.6,y,c),(x,y+7.5,c)]); p.vol(m,BN,1)
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): cab_freya(p,ojos_t('garra',Q),**Q); (llamas(p,'garra',Q) if gt('furia')>.5 else None)
            # hacha y brazo de enfrente
            with p.tf((106,100),gt('ra'),(-gt('ral')*.42,gt('ral'))):
                if not gt('libre',None):
                    with p.tf((130,112),14+gt('hh'),(9,0)): hacha(p,gt)
                m=p.taper([(108,100),(122,103),(134,110)],(16,16,13)); p.vol(m,TN,2); m=p.taper([(122,103.5),(132,109)],(15,14)); p.vol(m,BR,2)
                for a,b in (((123,97),(120,110)),((129,101),(126,113))): p.put(p.line([a,b]),FU[1],m)
                mano(p,140,112,TN,8); piel(p,[(98,95),(108,94),(118,99)],FU,4,10,4)
    return p
# ---------------------------------------------------------------- ASTRA
TE=('#c8fff4','#62d4c8','#3695a8','#1c3a66'); NV=('#5a74c8','#26356e','#182250','#0c1230'); SKA=('#fff0e4','#ffdcc6','#eab49c','#b8785e'); CI=('#ffffff','#a8fff0','#46c8d8','#1c5a86'); PL=('#f4ecff','#c9a8f2','#8a62c8','#442a80')
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def degra(p,m,y0,y1):
    """pelo que pasa de turquesa a lavanda y morado"""
    g=BAY[np.arange(p.H)%4][:,np.arange(p.W)%4]; t=(p.yy-y0)/(y1-y0)+(g-.5)*.22; r=p.rgb.copy()
    for a,b,D_ in ((0,.5,dict(zip(TE,('#cfe6ff','#7fb4e0','#5a80c4','#2a2f6e')))),(.5,9,dict(zip(TE,('#eed8ff','#b894ea','#8a62c8','#3c2676'))))):
        z=m&(t>a)&(t<=b)
        for k,v in D_.items(): p.rgb[z&(r==np.array(hx(k),r.dtype)).all(-1)]=hx(v)
def estrella(p,x,y,r,pal=CI,k=.3,rot=0,ol=OL,n=4):
    P=[]; 
    for i in range(n*2): a=math.radians(rot+i*180/n-90); q=r if i%2==0 else r*k; P.append((x+math.cos(a)*q,y+math.sin(a)*q,c))
    m=p.poly(P,.4); p.part(m,pal[1],ol); p.put(m&(p.xx<x)&~sh(m,0,0)|(m&(p.yy<y)&(p.xx<x)),pal[0]); p.put(m&(p.xx>x+.4)&(p.yy>y+.4),pal[2]); return m
def mechon(p,P,w,y0=70,y1=128):
    m=p.taper(P,w); p.part(m,TE[1]); p.put(m&~sh(m,-2,-1),TE[2]); p.put(m&~sh(m,1,1),TE[0]); Q=Px.pts(p,P); p.put(p.line([(x+.8,y) for x,y in Q[4:int(len(Q)*.8):6]]),TE[3],m); degra(p,m,y0,y1); return m
def espacio(p,m,seed=1,n=30):
    rr=np.random.RandomState(seed); ys,xs=np.nonzero(ero(m,2)); 
    if len(ys)<9: return
    for i in rr.choice(len(ys),min(n,len(ys)),False):
        p.rgb[ys[i],xs[i]]=hx(['#ffffff','#8ff7e0','#c9a8f2'][i%3])
        if i%7==0:
            for a,b in ((0,1),(1,0),(0,-1),(-1,0)):
                if ys[i]+a<p.H and xs[i]+b<p.W and m[ys[i]+a,xs[i]+b]: p.rgb[ys[i]+a,xs[i]+b]=hx('#6fd8e0')
            p.rgb[ys[i],xs[i]]=hx('#ffffff')
def planeta(p,x,y,r,pal,aro=True):
    with p.tf((x,y),-18):
        e=lambda k,j:((p.xx-x)/k)**2+((p.yy-y)/j)**2<=1
        a=e(r*2.05,r*.74)&~e(r*1.5,r*.4)
        if aro: p.vol(a&(p.yy<y),GO,1)
        d=p.disc(x,y,r); p.vol(d,pal,2); p.put(d&(np.abs(p.yy-y+r*.42)<r*.16),pal[2]); p.put(d&(np.abs(p.yy-y-r*.5)<r*.13),pal[0])
        if aro: q=a&(p.yy>=y); p.part(q,GO[1]); p.put(q&~sh(q,0,1),GO[0]); p.put(q&~sh(q,0,-1),GO[2])
CONS=[180+16,180-14,180-52,90,52,14,-16]
def constela(p,gt):
    """rueda celeste: aro fino con marcas y 7 estrellas unidas. sv = cuantas estrellas ya salieron; lit = encendida"""
    cx,cy,R=80,58,97; n=gt('sv',7); lit=gt('lit'); f=min(1,n/6.5)
    lim=236-292*f; ang=np.degrees(np.arctan2(cy-p.yy,p.xx-cx)); ang=np.where(ang<-90,ang+360,ang); vis=(ang>=lim-3)&(p.yy<128)
    for a in range(0,360,6):
        t=math.radians(a); q=p.line([(cx+math.cos(t)*(R-2),cy+math.sin(t)*(R-2)),(cx+math.cos(t)*(R+(4 if a%30==0 else 1)),cy+math.sin(t)*(R+(4 if a%30==0 else 1)))]); p.part(q&vis,GO[1])
    for r0,col in ((R-3,GO[0] if lit else GO[1]),(R-9,CI[1] if lit else CI[2])): m=(p.disc(cx,cy,r0)&~p.disc(cx,cy,r0-(2.6 if lit else 1.7)))&vis; p.part(m,col)
    P=[(cx+math.cos(math.radians(a))*(R-6-(i%2)*7),cy-math.sin(math.radians(a))*(R-6-(i%2)*7)) for i,a in enumerate(CONS)]
    for i,(a,b) in enumerate(zip(P,P[1:])):
        if i+1<n+.01: l=p.taper([a,b],(3.4,3.4)) if lit else p.line([a,b]); p.part(l,'#ffffff' if lit else '#8ff7e0','#46c8d8' if lit else '#1c3a66')
    for i,(x,y) in enumerate(P):
        if i>=n: continue
        k=1.35 if lit else 1; dy=gt('cs%d'%i); estrella(p,x,y+dy,(13 if i in(1,3,5) else 10)*k,('#ffffff','#fff2b4','#f2bd45','#8a5a1c') if not lit else ('#ffffff','#ffffff','#ffe98a','#b8792a'),.32)
def cab_astra(p,OJ,**d):
    gt=lambda k,v=0:d.get(k,v)
    bk=p.poly([(64,26),(52,38),(48,54),(50,72),(56,84,c),(66,84),(72,70)]); p.part(bk,TE[2]); p.put(bk&~sh(bk,-2,-2),TE[3])
    fc=cara(p,OJ,SKA,'#f8a0c0',50); OJ(p,fc)
    fr=p.poly([(60,56),(55,44),(58,31),(69,22),(82,19),(95,22),(105,31),(109,44),(109,60),(111,76),(107,90,c),(102,80),(98.6,66),(97.5,54),(95.5,47,c),(92.5,55,c),(89,48),(86.5,46,c),(84,56.5,c),(80,49),(77,46,c),(74,56,c),(70.5,50),(68,48,c),(65.6,58,c),(65.5,68),(62,88,c),(57,74)]); p.part(fr,TE[1])
    p.put(p.poly([(100,27),(109,44),(109,62),(111,76),(107,90,c),(103,76),(101,56)]),TE[2],fr); p.put(p.poly([(57,46),(58,64),(62,88,c),(61.4,64),(61,50)]),TE[2],fr)
    for P in ([(65.6,58,c),(67,52),(70,49,c),(68.6,53)],[(74,56,c),(75.4,50),(78.6,47,c),(77,52)],[(84,56.5,c),(85,51),(88,47,c),(87,52)],[(92.5,55,c),(93.4,50),(96,47,c)]): p.put(p.poly(P),TE[2],fr)
    for P in ([(77,46),(76,37),(79,28)],[(86.5,46),(88,37),(86,28)],[(96,47),(97,38),(92,28)],[(68,48),(67,39),(70,30)],[(60.4,78),(58.6,62),(60,46)],[(106,82),(105.4,64),(105,46)]): p.put(p.line(P),TE[3],fr)
    for P in ([(63,46,c),(64.6,39),(68,35,c),(67,43)],[(71,43,c),(73,36),(77,34,c),(75,42)],[(81,42,c),(82,35),(86,34,c),(85,42)],[(90,42,c),(90.6,35),(95,37,c),(95,44)],[(99.6,46,c),(99.6,39),(103,42,c),(103.6,50)]): p.put(p.poly(P),TE[0],fr)
    p.put(p.poly([(68,26),(78,21.5),(90,22),(97,26),(84,24.5),(74,26.5)]),'#ffffff',fr); degra(p,fr,66,92)
    # diadema: luna acostada con estrella; tres estrellas flotando
    m=p.taper([(56,43),(64,34),(82,29.6),(100,34),(108,43)],(3,4,4.4,4,3)); p.vol(m,GO,1)
    a=p.disc(82,20,13.5,12.5)&~p.disc(82,14.5,11.4,11); p.vol(a,GO,2)
    estrella(p,82,15,12.5,('#ffffff','#dffff8','#6fe0e0','#1c5a86'),.3)
    b=math.sin(gt('w')*2)*1.2
    for x,y,r in ((60,14,6.6),(104,14,6.6)): estrella(p,x,y+b,r,('#ffffff','#fff2b4','#f2bd45','#8a5a1c'),.32)
    estrella(p,102,38,7.4,('#ffffff','#ffffff','#a8fff0','#1c5a86'),.34)
def baston(p,gt):
    m=p.taper([(138,146),(138,40),(138,14)],(6.4,6.4,6)); p.vol(m,('#7c86c8','#363e7e','#222858','#10142e'),2)
    for y in (140,98,62): q=p.poly([(133,y-3,c),(143,y-3,c),(144.6,y,c),(143,y+3,c),(133,y+3,c),(131.4,y,c)]); p.vol(q,CI,1)
    cx,cy=138,-6; a=p.disc(cx,cy,24)&~p.disc(cx+6.5,cy-7.5,20.5); p.vol(a,CI,3)
    for P in ([(118,4),(124,9),(122,14)],[(134,14),(140,12),(146,15)]): p.put(p.line(P),CI[2],a)
    q=p.poly([(138,10,c),(143,17,c),(138,26,c),(133,17,c)]); p.vol(q,PL,1)
    estrella(p,143,-14,23,('#ffffff','#e4fffa','#7fe8e4','#1c5a86'),.24); m=p.disc(143,-14,3.6); p.put(m,'#ffffff')
    for x,y,r in ((168,-30,4.6),(118,-32,4),(166,6,3.6)): estrella(p,x,y+math.sin(gt('w')+x)*1.4,r,('#ffffff','#fff2b4','#f2bd45','#8a5a1c'),.3)
def astra(parte='todo',**Q):
    gt=lambda k,d=0:Q.get(k,d); p=T(600,460,215,310); w=gt('w'); by=gt('by')
    with p.tf((80,SU),0,(0,0),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty')+by)):
        if parte in('todo','atras') and gt('rueda',1):
            with p.tf((0,0),0,(0,-by)): constela(p,gt)
        if parte=='atras' or not gt('vis',1): return p
        with p.tf((80,120),gt('lean'),(0,gt('baja'))):
            # pelo largo de atras
            for f in (-1,1):
                g=(lambda P:P) if f<0 else (lambda P:[(160-x,y) for x,y in P]); o=lambda P:[(x+math.sin(w+y*.05)*max(0,y-70)*.035,y) for x,y in P]
                for P,ww in (([(60,56),(34,74),(24,100),(36,122),(22,139),(10,132)],(26,26,20,14,8,.6)),([(56,60),(44,86),(46,112),(38,130),(44,143)],(24,24,19,12,.6))): mechon(p,o(g(P)),ww,66,126)
            # vestido de noche
            m=p.poly([(64,106,c),(96,106,c),(108,120),(124,132),(130,143,c),(112,141),(102,146.5,c),(90,142),(80,146.8,c),(70,142),(58,146.5,c),(48,141),(30,143,c),(36,132),(52,120)]); p.vol(m,NV,3)
            for P in ([(66,110),(56,126),(46,140)],[(94,110),(104,126),(114,140)],[(74,112),(70,128),(69,142)],[(86,112),(90,128),(91,142)]): p.put(p.line(P),NV[3],m)
            espacio(p,m,5,46)
            # listones turquesa que ondean
            for P,ww in (([(94,106),(78,113),(58,118),(44,130),(28,136),(18,130)],(4,7,9,10,7,.6)),([(66,106),(84,114),(104,119),(118,131),(134,136),(144,128)],(4,7,9,10,7,.6))): q=p.taper([(x,y+math.sin(w*1+x*.06)*1.2) for x,y in P],ww); p.vol(q,CI,2)
            # brazo de atras con planeta flotando
            with p.tf((58,100),gt('la')):
                m=p.poly([(62,94,c),(50,97),(36,104),(22,110,c),(27,122),(40,126,c),(52,114),(62,107,c)]); p.vol(m,NV,2); espacio(p,m,8,10); q=m&~sh(m,2,-2)&(p.xx<44); p.put(q,CI[1]); p.put(m&~sh(m,1,-1)&(p.xx<44),CI[0])
                mano(p,24,113,SKA,6); planeta(p,14,94+math.sin(w)*1.6,9,PL)
            # torso
            m=p.poly([(62,92,c),(98,92,c),(97,109,c),(63,109,c)]); p.vol(m,NV,2); q=p.poly([(72,91,c),(88,91,c),(80,103,c)]); p.put(q,SKA[1]); p.put(p.poly([(72,91,c),(88,91,c),(86,94.5,c),(74,94.5,c)]),SKA[2])
            for P in ([(62,92),(70,99),(80,107)],[(98,92),(90,99),(80,107)]): q=p.taper(P,(4,4,3)); p.vol(q,CI,1)
            estrella(p,80,105,8,('#ffffff','#fff2b4','#f2bd45','#8a5a1c'),.36)
            # hombros
            for f in (-1,1):
                X=lambda P:[((x if f<0 else 160-x),)+tuple(r) for x,*r in P]; q=p.poly(X([(66,90,c),(54,90),(42,98,c),(50,103),(62,102,c)])); p.vol(q,GO,2); q=p.poly(X([(62,92,c),(54,93),(47,98,c),(54,100),(61,99,c)])); p.vol(q,NV,1)
            with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): cab_astra(p,ojos_t('astra',Q),**Q); (llamas(p,'astra',Q) if gt('furia')>.5 else None)
            with p.tf((104,100),gt('ra'),(-gt('ral')*.42,gt('ral'))):
                with p.tf((138,112),gt('hh')): baston(p,gt)
                m=p.poly([(98,94,c),(110,97),(122,102),(136,103,c),(137,116),(126,124,c),(110,114),(98,107,c)]); p.vol(m,NV,2); espacio(p,m,9,10); q=m&~sh(m,-2,-2)&(p.xx>118); p.put(q,CI[1]); p.put(m&~sh(m,-1,-1)&(p.xx>118),CI[0]); mano(p,139,109,SKA,6.6)
    return p
NU=dict(lana=lana,garra=garra,astra=astra)
if __name__=='__main__':
    import sys
    from ver import junta
    junta([corta(NU[h]()).crop(corta(NU[h]()).getbbox()) for h in sys.argv[1].split(',')],z=4,cols=3)
