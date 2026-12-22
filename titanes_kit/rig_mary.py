from lib2 import *
GO=('#fff2b8','#f4c351','#bd8230','#754a1c'); WH=('#ffffff','#f3f4fa','#c3d2ea','#8ea2c8'); TU=('#eaffff','#7ff3ff','#2fb4d8','#13607e')
SKN=('#fff0de','#ffe0c8','#f3b795','#c47f64'); HB,HS,HD,HL,HH='#f4c25a','#dc9836','#a9651f','#ffe08f','#fff6d0'
OA='#3a4468'; GL=('#3fd6f0','#eaffff')
def pluma(p,x,y,a,L,w,pal=WH,ol=OA):
    ux,uy=math.cos(a),-math.sin(a); nx,ny=-uy,ux; X=lambda u,v:(x+ux*L*u+nx*w*v,y+uy*L*u+ny*w*v)
    m=p.poly([X(0,-.3),X(.35,-.5),X(.75,-.52),X(1,-.05)+(c,),X(.86,.42),X(.5,.5),X(0,.35)],.45); p.part(m,pal[1],ol)
    p.put(m&~sh(m,-1,-2),pal[2]); p.put(m&~sh(m,0,-1),pal[3]) ; p.put(m&~sh(m,1,1),pal[0]); p.put(p.line([X(.1,0),X(.8,0)]),pal[2],m); return m
def ala(p,x,y,f,P,rows):
    """P = hueso del ala; rows = [(n, largo_ini, largo_fin, ang_ini, ang_fin, ancho)]"""
    q=p.pts([(a,b) for a,b in P]); 
    for n,l0,l1,a0,a1,w,u0,u1 in rows:
        for i in range(n):
            u=i/(n-1); k=int((u0+(u1-u0)*(1-u))*(len(q)-1)); bx,by=q[k]; a=math.radians(a1+(a0-a1)*u); L=l1+(l0-l1)*u if False else l0+(l1-l0)*(1-u)
            a=a if f>0 else math.pi-a; pluma(p,bx,by,a,L,w)
    m=p.taper(P,(10,9,7,5)[:len(P)]); p.part(m,WH[1],OA); p.put(m&~sh(m,0,-2),WH[2]); p.put(m&~sh(m,0,1),WH[0])
def espejo(P,cx=80): return [(2*cx-x[0],)+tuple(x[1:]) for x in P]
def boca_m(p,fc,f):
    if f: p.put(p.poly([(77,71,c),(87,71,c),(86,75.6,c),(78,75.6,c)]),'#7a2a30',fc); p.put(p.poly([(78,71.8,c),(86.4,71.8,c),(86,73.6,c),(78.6,73.6,c)]),'#ffffff',fc)
    else: [p.dot(x,72.6,'#a84a44') for x in range(79,85)]; p.dot(78,72,'#a84a44'); p.dot(85,72,'#a84a44')
# alas: abiertas atras (u=0) o cerradas al frente (u=1)
AB=[([(92,84),(116,60),(140,34),(150,2)],[(11,62,46,-30,64,12,.12,1),(10,40,30,-34,58,10,.1,.96),(9,22,18,-38,54,8,.08,.92)]),
    ([(92,96),(118,92),(142,88),(160,78)],[(9,48,34,-66,12,11,.15,1),(8,28,20,-66,8,9,.1,.95)]),
    ([(92,108),(112,111),(132,117),(148,127)],[(9,44,34,-104,-30,11,.12,1),(8,26,20,-102,-30,9,.08,.95)])]
CE=[([(120,96),(118,76),(102,66),(82,70)],[(11,40,50,-74,-101,13,.04,1),(10,26,34,-74,-101,11,.04,1),(9,14,18,-74,-101,9,.04,1)]),
    ([(126,124),(124,104),(106,94),(82,98)],[(9,40,48,-74,-102,14,.04,1),(8,24,30,-74,-102,11,.04,1)]),
    ([(122,150),(120,132),(104,122),(82,126)],[(9,34,44,-72,-102,14,.04,1),(8,20,26,-72,-102,11,.04,1)])]
def sexta(p,k,f,u,g=0,cae=0):
    A,Ra=AB[k]; Z,Rz=CE[k]; r=math.radians(-g); ca,sa=math.cos(r),math.sin(r); q=A[0]
    R=lambda x,y:(q[0]+(x-q[0])*ca-(y-q[1])*sa,q[1]+(x-q[0])*sa+(y-q[1])*ca)
    P=[lerp(R(*a),b,u) for a,b in zip(A,Z)]; rows=[]
    for a,b in zip(Ra,Rz): m=[x+(y-x)*u for x,y in zip(a,b)]; m[0]=a[0]; m[3]-=g*(1-u); m[4]-=g*(1-u); m[3]+=cae; m[4]+=cae; rows.append(tuple(m))
    ala(p,0,0,f,P if f>0 else espejo(P),rows)
def lanza(p,x,y,a,L,z=1):
    """lanza de luz"""
    with p.tf((x,y),a,(0,0),z):
        m=p.poly([(x-L*.5,y,c),(x-L*.4,y-2.4,c),(x+L*.28,y-2.4,c),(x+L*.26,y-9,c),(x+L*.36,y-5,c),(x+L*.62,y,c),(x+L*.36,y+5,c),(x+L*.26,y+9,c),(x+L*.28,y+2.4,c),(x-L*.4,y+2.4,c)]); p.part(m,TU[1],'#13607e'); p.put(m&(p.yy>y+.6),TU[2]); p.put(p.poly([(x-L*.4,y-.9,c),(x+L*.5,y-.9,c),(x+L*.56,y,c),(x-L*.4,y+.9,c)]),'#ffffff',m)
        g=p.poly([(x+L*.2,y-6),(x+L*.27,y,c),(x+L*.2,y+6),(x+L*.14,y,c)]); p.vol(g,GO,1)
def codo(S,H,a,b,s):
    dx,dy=H[0]-S[0],H[1]-S[1]; D=math.hypot(dx,dy); z=max(1,D/(a+b-2)); a*=z; b*=z; L=max(1e-3,min(D,a+b-.5)); t=math.acos(max(-1,min(1,(a*a+L*L-b*b)/(2*a*L)))); g=math.atan2(dy,dx)+s*t; return (S[0]+math.cos(g)*a,S[1]+math.sin(g)*a)
def brazo_m(p,f,H):
    S=(53,95) if f<0 else (107,95); E=codo(S,H,24,30,1 if f<0 else -1); m=p.taper([S,E],(14,12)); p.vol(m,SKN,2); m=p.taper([lerp(S,E,.75),E,lerp(E,H,.5)],(12,13,10)); p.vol(m,SKN,2,None)
    m=p.taper([lerp(E,H,-.12),lerp(E,H,.5),lerp(E,H,.92)],(17,14,11)); p.vol(m,GO,2)
    for u in (.12,.55): a,b=lerp(E,H,u),lerp(E,H,u+.02); n=(-(H[1]-E[1])/30,(H[0]-E[0])/30); p.put(p.line([(a[0]-n[0]*8,a[1]-n[1]*8),(a[0]+n[0]*8,a[1]+n[1]*8)]),GO[3],m)
    return m
def _espada(p,gt):
    sr=gt('sr',0); hx_,hy_=80+gt('sx',0),110+gt('sy',0)
    Hs=lambda f:(hx_-6*f*-1 if abs(sr)<120 else hx_+6*f,hy_)
    def espada():
        if True:
            brazo_m(p,-1,(hx_-6,hy_)); brazo_m(p,1,(hx_+6,hy_))
            with p.tf((80,110),0,(gt('sx',0),gt('sy',0)),gt('anti',1)), p.tf((80,110),sr):
                # ---- espada de luz al centro ----
                m=p.poly([(73,124,c),(87,124,c),(87.5,172),(80,190,c),(72.5,172)]); p.part(m,TU[1],'#13607e'); p.put(p.poly([(80,124,c),(87,124,c),(87.5,172),(80,190,c)]),TU[2],m); p.put(p.poly([(77.5,126,c),(82.5,126,c),(82,170),(80,182,c),(78,170)]),'#ffffff',m); p.put(m&~sh(m,1,0),TU[0])
                for y in (134,146,158): p.put(p.poly([(80,y-4,c),(82.5,y,c),(80,y+4,c),(77.5,y,c)]),GL[0],m)
                hl=p.taper([(80,98),(80,122)],(5.4,5.4)); p.vol(hl,GO,1); p.put(hl&((p.yy%3)==0),GO[3]); g=p.disc(80,97,4.6); p.vol(g,GO,2); g=p.disc(80,97,2.4); p.part(g,TU[1],TU[3]); p.dot(79,96,'#ffffff')
                for f in (1,-1):
                    g=(lambda P:P) if f<0 else espejo
                    for k,P in enumerate(([(80,121,c),(68,118),(56,121),(48,116,c),(54,127),(68,128),(80,127,c)],[(80,124,c),(70,125),(62,129,c),(68,132),(80,130,c)])): m=p.poly(g(P)); p.vol(m,GO,1)
                g=p.poly([(80,117,c),(86,124,c),(80,133,c),(74,124,c)]); p.vol(g,TU,2); p.dot(79,122,'#ffffff'); p.dot(79,123,'#ffffff')
                # manos
                m=p.poly([(72,105),(80,103),(87,105),(88,110),(82,113),(73,112)]); p.vol(m,SKN,1); [p.put(p.line([(x,106),(x,111)]),SKN[3],m) for x in (77,81,85)]
                m=p.poly([(73,112),(80,111),(88,112),(88,117),(80,119.5),(72,118)]); p.vol(m,SKN,1); [p.put(p.line([(x,113),(x,118)]),SKN[3],m) for x in (75,79,83)]

    espada()
def titan(**QQ):
    gt=lambda k,d=0:QQ.get(k,d)
    p=gt('lienzo',None) or T(440,400,140,180)
    baja=gt('baja',0); sy=1-baja/56; u=gt('cap',0); fl=gt('flap',0)
    FL=(fl,fl*.7,-fl*.5)
    def alas(frente):
        for k in (2,1,0) if frente else (2,0,1):
            for f in (1,-1):
                v=gt('e%d'%(k*2+(f<0)),1)
                if v<.5 or (u>.42)!=frente: continue
                sexta(p,k,f,u,FL[k]+gt('ab%d'%k,0)*(1 if f>0 or True else 1),gt('cae',0))
    if gt('nada',False): return p
    with p.tf((80,150),gt('todo',0),(gt('tx',0),gt('ty',0)+gt('by',0))):
        with p.tf((80,48),0,(0,baja+gt('soly',0)),max(.02,gt('sol',1))):
            if gt('sol',1)>.05:
                # sol detras: aro con picos
                cx,cy=80,48; Z=gt('sol',1)
                for i in range(24):
                    a=math.radians(i*15+7.5+gt('gira',0)); r0,r1=48,((66 if i%2 else 59)+gt('pico',0)*(1 if i%2 else .4)); w=.075
                    m=p.poly([(cx+math.cos(a-w)*r0,cy-math.sin(a-w)*r0,c),(cx+math.cos(a)*r1,cy-math.sin(a)*r1,c),(cx+math.cos(a+w)*r0,cy-math.sin(a+w)*r0,c)]); p.vol(m,GO,1,'#6a4418')
                m=p.disc(cx,cy,50)&~p.disc(cx,cy,43); p.vol(m,GO,2,'#6a4418'); m=p.disc(cx,cy,47)&~p.disc(cx,cy,45.6); p.put(m,GO[2])
                for i in range(12):
                    a=math.radians(i*30-gt('gira',0)); x,y=cx+math.cos(a)*46.6,cy-math.sin(a)*46.6; m=p.disc(x,y,3.2); p.vol(m,TU,1,'#6a4418')
                m=p.disc(cx,cy,38)&~p.disc(cx,cy,36.4); p.put(m,TU[1])
        with p.tf((80,118),gt('lean',0),(0,baja)):
            alas(False)
        if gt('solo_alas',False): return p
        if gt('solo_f',False):
            with p.tf((80,118),gt('lean',0),(0,baja)):
                if gt('espf',False): _espada(p,gt)
            return p
        if gt('solo_alas_f',False):
            with p.tf((80,118),gt('lean',0),(0,baja)): alas(True)
            return p
        with p.tf((80,118),gt('lean',0),(0,baja)):
            pass
            # ---- pelo largo de atras ----
            for f in (1,-1):
                g=(lambda P:P) if f<0 else espejo
                for P,w in (([(60,50),(48,74),(42,100),(48,124),(38,146)],(20,20,17,12,1)),([(58,60),(40,84),(30,106),(32,126),(20,142)],(14,14,12,8,1))):
                    P=[(x+math.sin(gt('w',0)+(y-50)*.03)*max(0,(y-60))*.05,y) for x,y in P]; m=p.taper(g(P),w); p.part(m,HS); p.put(m&~sh(m,3,1),HB); p.put(m&~sh(m,-2,-1),HD); p.put(p.line([(x+1,y) for x,y in g(P)][:-1]),HD,m); p.put(p.line([(x-3,y) for x,y in g(P)][:-1]),HL,m)
        with p.tf((80,176),0,(0,0),(1,sy)):
            # ---- pies flotando ----
            for x,y,k in ((66,176,-1),(94,178,1)):
                m=p.poly([(x-5,y-22,c),(x+5,y-22,c),(x+5,y-6),(x+5*1,y+4),(x,y+11,c),(x-5,y+3),(x-5,y-8)]); p.vol(m,WH,2); p.put(m&(p.yy>y-6)&(p.yy<y-2),GO[1]); p.put(m&(p.yy>y+2),GO[1]); p.put(m&(p.yy>y+2)&~sh(m,-2,-1),GO[2])
            # ---- falda en capas ----
            m=p.poly([(60,116,c),(100,116,c),(116,138),(128,160,c),(118,166),(108,160,c),(100,170),(90,163,c),(80,174),(70,163,c),(60,170),(52,160,c),(42,166),(32,160,c),(44,138)]); p.vol(m,WH,3)
            for P in ([(66,118,c),(54,142),(44,165,c),(38,164,c),(50,138)],[(76,118,c),(72,146),(70,163,c),(62,168,c),(68,140)],[(90,118,c),(98,144),(102,168,c),(96,166,c),(90,142)],[(98,118,c),(112,142),(122,164,c),(114,163,c),(104,140)]): p.put(p.poly(P),WH[2],m)
            for P in ([(62,120),(50,144),(42,164)],[(74,120),(68,146),(66,166)],[(94,120),(102,146),(104,164)],[(100,120),(114,144),(122,163)]): p.put(p.line(P),WH[3],m)
            p.put(m&~sh(m,0,-4)&sh(m,0,-1),GO[1]); p.put(m&~sh(m,0,-2)&sh(m,0,-1),GO[2]); p.put(m&~sh(m,0,-1),GO[3]); p.put(m&~sh(m,0,-4)&sh(m,0,-3),GO[0])
        with p.tf((80,118),gt('lean',0),(0,baja)):
            # faldones dorados
            for P in ([(58,117,c),(74,117,c),(66,134),(50,150,c),(48,136)],[(102,117,c),(86,117,c),(94,134),(110,150,c),(112,136)]):
                q=p.poly(P); p.vol(q,GO,2); a=P[0]; e=P[3]; p.put(p.line([lerp(a,P[1],.5),lerp(P[2],P[4],.5),lerp(e,P[2],.2)]),GO[2],q); x,y=lerp(P[2],P[4],.5); g=p.disc(x,y-4,3.4); p.vol(g,TU,1)
            # ---- torso: peto ----
            to=p.poly([(55,86,c),(66,79),(94,79),(105,86,c),(103,102),(99,118,c),(61,118,c),(57,102)]); p.vol(to,WH,3)
            do=p.poly([(60,90),(70,88),(80,94,c),(90,88),(100,90),(101,100),(92,107),(86,118,c),(74,118,c),(68,107),(59,100)]); p.vol(do,GO,3)
            for P in ([(63,95),(70,93),(77,99)],[(97,95),(90,93),(83,99)],[(67,103),(74,106),(77,114)],[(93,103),(86,106),(83,114)]): p.put(p.line(P),GO[2],do); p.put(p.line([(x,y+1) for x,y in P]),GO[0],do)
            g=p.poly([(80,92,c),(87,100,c),(80,110,c),(73,100,c)]); p.vol(g,TU,2); p.put(p.poly([(80,95,c),(83,99,c),(80,104,c),(77,99,c)]),'#ffffff')
            for P in ([(88,103),(93,107),(91,111),(96,115)],[(72,103),(67,107),(69,111),(64,115)]): p.crack(P,GL,to)
            ob=p.poly([(59,115,c),(101,115,c),(102,121,c),(58,121,c)]); p.vol(ob,GO,1)
            nk=p.poly([(70,72,c),(90,72,c),(91,82),(80,90,c),(69,82)]); p.put(nk,SKN[2]); p.put(p.poly([(76,79,c),(91,78,c),(80,89,c)]),SKN[1])
            m=p.taper([(66,82),(73,88),(80,91),(87,88),(94,82)],(3,3.4,4,3.4,3)); p.vol(m,GO,1)
            espada=lambda:_espada(p,gt)
            if not gt('espf',False): espada()
            # ---- hombreras de plumas doradas ----
            for f in (1,-1):
                g=(lambda P:P) if f<0 else espejo
                for P in ([(60,84,c),(50,92),(40,106,c),(36,98),(44,86)],[(62,82,c),(48,86),(32,98,c),(32,88),(46,79)],[(64,80,c),(48,79),(28,86,c),(34,77),(50,73)]): m=p.poly(g(P)); p.vol(m,GO,2)
                x=(56 if f<0 else 104); m=p.disc(x,82,6); p.vol(m,GO,2); m=p.disc(x,82,3.2); p.vol(m,TU,1)
            if not gt('sin_cabeza',False):
                with p.tf((80,78),gt('hr',0),(0,gt('hy',0))):
                    # ==== cabeza ====
                    bk=p.poly([(66,26),(54,36),(48,52),(50,68),(56,80,c),(64,84),(74,80,c),(70,40)]); p.part(bk,HS); p.put(bk&~sh(bk,-2,-2),HD)
                    for P in ([(58,36),(52,54),(57,74)],[(62,42),(57,58),(62,78)]): p.put(p.line(P),HD,bk)
                    p.put(p.line([(56,36),(50,54),(55,74)]),HL,bk)
                    er=p.poly([(58,56),(53.5,56),(51.5,60),(53.5,66),(59,69,c),(62,62)]); p.vol(er,SKN,1); p.put(p.poly([(57,58.5),(55,59.5),(56,64),(59,66)]),SKN[2],er)
                    fc=p.poly([(62,42,c),(62,64),(64.5,71),(70,75.5),(78,77.5),(87,77),(93,73),(96,66),(96.5,56),(96,42,c)]); p.part(fc,SKN[1])
                    p.put(fc&~sh(fc,0,-1)&(p.yy>70),SKN[2]); p.put(p.poly([(62,42,c),(96,42,c),(96,52),(91,54),(84,57),(76,55),(70,58),(66,61),(62,66,c)]),SKN[2],fc)
                    for x,y in ((66,69),(67,69),(68,69),(69,69),(67,70),(68,70),(90,69),(91,69),(92,69),(91,70)): p.dot(x,y,'#ffa99a',fc)
                    if gt('cerrados',0)>.5:
                        for P in ([(68,61),(71,64),(76,61)],[(86,61),(90,64),(94,61)]): p.put(p.line(P),'#4a2c1a',fc); p.put(p.line([(x,y+1) for x,y in P]),'#4a2c1a',fc)
                    elif gt('furia',0)>.5:
                        pal={'#':'#4a2c1a','y':'#7ff3ff','w':'#ffffff','o':'#2fb4d8','k':'#13607e'}
                        p.art(66,55,['##..........','.####.......','..######....','...########.','.#yyy#####..','.#ywwyyy##..','.#wwwwyyy#..','..#ywwyyo#..','...oyyyo#...','....kkkk....'],pal,fc)
                        p.art(85,55,['..........##','.......####.','....######..','.########...','..#####yyy#.','..##yyywwy#.','..#yyywwww#.','..#oyywwy#..','...#oyyyo...','....kkkk....'],pal,fc)
                    else:
                        pal={'#':'#4a2c1a','k':'#13607e','o':'#2fb4d8','y':'#7ff3ff','w':'#ffffff'}
                        p.art(67,56,['..#####...','.########.','##kkkkkk##','#koyyyyok#','.oyywwyyo.','.oywwwwyo.','.oyywwyyo.','.koyyyyok.','..koyyok..','...kkkk...'],pal,fc)
                        p.art(86,56,['..#####..','.#######.','#kkkkkk##','koyyyyok#','oyywwyyo.','oywwwwyo.','oyywwyyo.','koyyyyok.','.koyyok..','..kkkk...'],pal,fc)
                    for P in ([(64,70),(67,73),(66,76)],[(95,68),(92,71),(93,74)]): p.crack(P,GL,fc)
                    p.dot(84,69,SKN[3]); boca_m(p,fc,gt('furia',0)>.5)
                    fr=p.poly([(61,56),(57,44),(60,32),(70,24),(82,21.5),(94,24),(103,32),(107,44),(107,60),(109,74),(104,84,c),(100,78),(97.5,68),(97,56),(94.5,47,c),(92,53),(88,57.5,c),(86,50),(83.5,46.5,c),(81,53),(76,58,c),(75.5,51),(73,48,c),(70,54),(65.5,59,c),(66,68),(63,82,c),(59,72)]); p.part(fr,HB)
                    p.put(p.poly([(99,30),(107,44),(107,62),(109,74),(104,84,c),(101,74),(100,56)]),HS,fr); p.put(p.poly([(58,48),(60,66),(63,82,c),(62,64),(62,52)]),HS,fr)
                    for P in ([(65,59,c),(69,54),(73,48.5,c),(69,51)],[(76,58,c),(79,52),(83,47,c),(81,53)],[(88,57,c),(90,51),(94.5,47.5,c),(92,53)]): p.put(p.poly(P),HS,fr)
                    for P in ([(73.5,47),(74,39),(77,32)],[(84,46),(85,38),(84,31)],[(95,46),(95,38),(91,31)],[(61.5,76),(60,60),(61,46)],[(103,80),(103,62),(102,46)]): p.put(p.line(P),HD,fr)
                    for P in ([(63,46,c),(65,40),(69,37,c),(68,43),(67,49,c)],[(71,44,c),(73,37),(78,35,c),(76,41),(76,47,c)],[(80,43,c),(82,35),(88,35,c),(86,40),(86,46,c)],[(90,43,c),(91,36),(96,38,c),(96,43),(95,46,c)]):
                        m=p.poly(P); p.put(m,HL,fr); p.put(p.poly([((x[0]*.7+P[1][0]*.3),(x[1]*.5+P[1][1]*.5))+tuple(x[2:]) for x in P]),HH,fr)
                    p.put(p.poly([(68,27),(78,23.5),(90,24),(97,28),(84,26.5),(74,28)]),HH,fr)
                    # corona y aureola
                    m=p.poly([(58,42,c),(64,34),(80,30),(98,34),(105,42,c),(104,46,c),(96,39),(80,35.5),(66,39),(59,46,c)]); p.vol(m,GO,1)
                    for P in ([(77,33,c),(82,18,c),(87,33,c)],[(66,37,c),(66,25,c),(73,34,c)],[(97,37,c),(98,25,c),(90,34,c)]): m=p.poly(P); p.vol(m,GO,1)
                    g=p.poly([(82,24,c),(86,31,c),(82,38,c),(78,31,c)]); p.vol(g,TU,1); p.dot(81,29,'#ffffff')
                    hy=6+math.sin(gt('w',0)*2)*1.2+gt('hal',0)
                    m=p.disc(82,hy,25,8)&~p.disc(82,hy,19.5,4.6); p.vol(m,GO,2,'#6a4418'); p.put(m&~sh(m,0,1),'#ffffff')
            if gt('espf',False) and not gt('sin_frente',False): espada()
            if not gt('sin_frente',False): alas(True)
        for a in gt('lanzas',[]): lanza(p,*a)
        for x,y,a,L in gt('plumas',[]): pluma(p,x,y,math.radians(a),L,L*.3)
    return p
