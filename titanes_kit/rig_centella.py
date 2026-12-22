from lib2 import *
GO=('#fff0b0','#f2bd45','#b8792a','#6e4218'); RE=('#ff7a68','#dc2f36','#9c1a2c','#5e0f20'); NE=('#7d7b94','#3d3c4c','#292834','#16151e')
WH=('#ffffff','#eceaf2','#b9b6c8','#7e7b92'); SKN=('#fde0ba','#fbcf9f','#e39f70','#a8623f')
HB,HS,HD,HL,HH='#2e2b38','#1f1c27','#121019','#4c485c','#857f9c'
GL=('#ffd52e','#fffbd6'); RY=('#fffbd6','#ffe14a','#e89a18','#5a3408')
def rayo(p,P,w=4,ol='#5a3408'):
    n=len(P); L,R=[],[]
    for i,(x,y) in enumerate(P):
        a=P[max(0,i-1)]; b=P[min(n-1,i+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1])+1e-6; nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d
        k=w/2*(1-.45*i/(n-1)) if 0<i<n-1 else (w/2*.7 if i==0 else .25)
        L.append((x+nx*k,y+ny*k,c)); R.append((x-nx*k,y-ny*k,c))
    m=p.poly(L+R[::-1],.4); p.part(m,RY[1],ol); p.put(ero(m,1),RY[0]); return m
def tambor(p,x,y,r,a,on=0):
    ux,uy=math.cos(a),-math.sin(a)
    b=p.disc(x+ux*4,y+uy*4,r); p.vol(b,RE,2)
    m=p.disc(x,y,r); p.vol(m,GO,1); m=p.disc(x,y,r-2.4); p.part(m,'#ffe14a' if on else '#cdb894',OL); p.put(m&~sh(m,-2,-2),'#f2a51e' if on else '#a08860'); on and p.put(p.disc(x,y,r-7),'#fff6b8')
    p.put(p.disc(x,y,r-5)&~p.disc(x,y,r-6.4),'#ffffff' if on else '#8a5a4a'); q=r/14.5
    z=p.poly([(x+3*q,y-8*q,c),(x-5.5*q,y+1.2*q,c),(x-1*q,y+1.2*q,c),(x-3.5*q,y+8.5*q,c),(x+5.5*q,y-1.6*q,c),(x+1*q,y-1.6*q,c),(x+6*q,y-8*q,c)],.45); p.put(z,'#c2410c' if on else '#7a3a3a'); p.put(z&~sh(z,1,1),'#ff7a2a' if on else '#94504a')
    for k in range(8): t=k*.785; p.dot(x+math.cos(t)*(r-1),y+math.sin(t)*(r-1),GO[3])
ST=('#e4ebf6','#98a4bd','#59637d','#2c3348')
def puno(p,x,y,s,f=1,rot=0,car=0):
    """guantelete de metal: acero, placa roja con rayo encendido y picos dorados en los nudillos"""
    with p.tf((x,y),rot):
        X=lambda a,b:(x+a*s*f,y+b*s)
        m=p.poly([X(-15,-13),X(-4,-17),X(9,-16),X(17,-10),X(19,0),X(17,10),X(8,15),X(-6,15),X(-15,10),X(-17,-2)]); p.vol(m,ST,3)
        # picos de los nudillos
        for k in range(4):
            b=-12.6+k*6.4; q=p.poly([X(13,b-1)+(c,),X(27-abs(k-1.5)*1.6,b+2.4)+(c,),X(13,b+5.6)+(c,)]); p.vol(q,GO,1)
        # dedos blindados en dos tramos
        for k in range(4):
            b=-13+k*6.6; q=p.poly([X(4,b),X(12,b-.6),X(17.5-abs(k-1.5)*1.2,b+1.6),X(17.5-abs(k-1.5)*1.2,b+4.8),X(12,b+6.4),X(4,b+6)]); p.vol(q,ST,2)
            p.put(p.line([X(10.5,b+.2),X(10.5,b+5.6)]),ST[3],q); p.put(p.line([X(11.6,b+.4),X(11.6,b+5.4)]),ST[0],q)
            if k<3: p.put(p.line([X(5,b+6.3),X(15,b+6.3)]),'#ffd52e' if car<.5 else '#fffbd6')
        # placa roja con filo dorado
        d=p.poly([X(-14,-12),X(-4,-16),X(4,-13),X(6,-6)+(c,),X(3,2),X(-4,8),X(-15,5)]); p.vol(d,GO,1); d2=ero(d,max(1,round(1.5*s))); p.vol(d2,RE,2,None)
        z=p.poly([X(-2,-12)+(c,),X(-10,-3)+(c,),X(-5,-3)+(c,),X(-8,5)+(c,),X(2,-5.5)+(c,),X(-3,-5.5)+(c,),X(1.5,-12)+(c,)],.4); p.put(dil(z)&d2,'#7a1420'); p.put(z,'#ffe14a' if car<.5 else '#ffffff',d); p.put(z&~sh(z,1,1),'#fffbd6',d)
        for a,b in ((-12,-8),(-12,1),(1,-11)): p.dot(*X(a,b),GO[0],d)
        th=p.poly([X(-7,8),X(4,6),X(12,9),X(12.5,14),X(3,17),X(-7,15)]); p.vol(th,ST,2); p.put(p.line([X(3,7),X(3,16)]),ST[3],th); p.put(p.line([X(4,7),X(4,16)]),ST[0],th)
    return m
ANTI=1
def brazo(p,S,Wr,s,f,rot,car,codo=6):
    """brazo de la chamarra: hombro -> muneca, con puno de metal al final"""
    dx,dy=Wr[0]-S[0],Wr[1]-S[1]; L=math.hypot(dx,dy)+1e-6; n=(-dy/L,dx/L); M=(S[0]+dx*.5+n[0]*codo,S[1]+dy*.5+n[1]*codo)
    m=p.taper([S,M,Wr],(20,17,16*min(1.25,s))); p.vol(m,RE,3); p.put(p.taper([(S[0]-n[0]*5,S[1]-n[1]*5),(M[0]-n[0]*5,M[1]-n[1]*5),(Wr[0]-n[0]*4,Wr[1]-n[1]*4)],(2.6,2.6,2.6)),WH[1],m)
    a=math.degrees(math.atan2(dy,dx))+rot; ux,uy=math.cos(math.radians(a)),math.sin(math.radians(a))
    X=lambda u,v:(Wr[0]+ux*u-uy*v,Wr[1]+uy*u+ux*v)
    with p.tf(Wr,0,(0,0),ANTI):
        for u0,h,pal in ((-6,13*s,ST),(0,14.5*s,GO),(5,13.5*s,ST)):
            q=p.poly([X(u0,-h)+(c,),X(u0+6,-h)+(c,),X(u0+6,h)+(c,),X(u0,h)+(c,)]); p.vol(q,pal,2)
        F=X(10+17*s,0); fl=1 if f>0 else -1
        puno(p,F[0],F[1],s,fl,(a if f>0 else a-180),car)
    return F
def nube(p,x,y,r,sd):
    L=[(0,0,1),(-.62,.18,.62),(.62,.12,.62),(-.34,-.55,.66),(.36,-.5,.68),(0,.55,.6),(-.1,-.75,.45)]
    m=np.zeros((p.H,p.W),bool)
    for a,b,k in L: m|=p.disc(x+a*r*sd,y+b*r,r*k)
    p.part(m,HB); p.put(m&~sh(m,-3,-4),HS); p.put(m&~sh(m,-1,-2),HD)
    for a,b,k in L[1:5]:
        q=p.disc(x+a*r*sd,y+b*r,r*k); p.put(q&~sh(q,2,2)&m&ero(m,1),HL)
        w=p.disc(x+a*r*sd,y+b*r,r*k*.72); p.put(w&~sh(w,1,2)&(p.xx<x+a*r*sd+2),HS,m)
    q=p.disc(x-.34*r*sd,y-.55*r,r*.5); p.put(q&~sh(q,2,2),HH,m)
    # panza electrica
    p.put(m&~sh(m,0,-2)&~(m&~sh(m,0,-1)),'#8a5a1c'); p.put(m&~sh(m,0,-1)&((p.xx%5)!=0),GL[0])
    return m
def ojos(p,fc):
    pal={'#':OL,'k':'#7a4a08','o':'#f0a01c','y':'#ffe14a','w':'#fffde8'}
    p.art(65,55,['............','..####......','.########...','#...######..','.##oyyyyo##.','#.#oyywwyyo#','..#yywwwwyy#','..#oyywwyyo#','...#oyyyyo#.','....koyyok..','.....kook...'],pal,fc)
    p.art(86,55,['...........','.....####..','..########.','.######..##','#oyyyyo##..','oyywwyyo#.#','yywwwwyy#..','oyywwyyo#..','.oyyyyo#...','.koyyok....','..kook.....'],pal,fc)
    for P in ([(67,53.5),(71,52),(75,53.5)],[(86,53.5),(90,52),(94,53)]): p.put(p.line(P),'#2a1a22',fc)
    for x,y in ((72,61),(90,61)):
        for d in range(-5,6): p.dot(x,y+d,'#fffde8') if abs(d)<5 else None
        for d in range(-6,7): p.dot(x+d,y,'#fffde8',fc|(p.xx>94)|(p.xx<64)) if abs(d)<6 else None
def ojos_f(p,fc):
    pal={'#':OL,'o':'#f08a14','y':'#ffe14a','w':'#ffffff','k':'#7a4a08'}
    p.art(65,54,['..##.........','.#####.......','..#######....','....#######..','......######.','..#yyyy####..','.#.ywwwyyy##.','#..ywwwwyy#..','..#oywwyy#...','...#oyyo#....','....kkk......'],pal,fc)
    p.art(85,54,['.........##..','.......#####.','....#######..','..#######....','.######......','..####yyyy#..','.##yyywwwy.#.','..#yywwwwy..#','...#yywwyo#..','....#oyyo#...','......kkk....'],pal,fc)
def ojos_c(p,fc):
    for P in ([(67,62),(71,65),(76,62)],[(86,62),(90,65),(95,62)]): p.put(p.line(P),OL,fc); p.put(p.line([(x,y+1) for x,y in P]),OL,fc)
def boca(p,fc,f):
    if f:
        p.put(p.poly([(76,70.5,c),(88,70.5,c),(87,75.6,c),(77.5,75.6,c)]),'#5e1420',fc); p.put(p.poly([(77,71.4,c),(87.4,71.4,c),(86.6,74.2,c),(78,74.2,c)]),'#ffffff',fc); [p.dot(x,72,'#5e1420') for x in (80,83,86)]; [p.dot(x,73,'#5e1420') for x in (80,83,86)]
    else: [p.dot(x,73,'#a83a3a') for x in range(80,84)]; p.dot(79,72,'#a83a3a'); p.dot(84,72,'#a83a3a'); p.dot(81,74,SKN[2]); p.dot(82,74,SKN[2])
def titan(**QQ):
    gt=lambda k,d=0:QQ.get(k,d)
    p=gt('lienzo',None) or T(470,370,134,170)
    baja=gt('baja',0); sy=1-baja/52
    global ANTI; ANTI=gt('anti',1)
    LW=(23+gt('lx',0),118+gt('ly',0)); RW=(136+gt('rx',0),109+gt('ry',0))
    def cerca(): return brazo(p,(54,96),LW,1.12*gt('ls',1),1 if gt('lfr',False) else -1,gt('lr',0),gt('car',0),8 if not gt('lfr',False) else -8)
    def lejos(): return brazo(p,(106,97),RW,1.4*gt('rs',1),1,gt('rr',0)-22*(1-min(1,abs(gt('rx',0))/30)),gt('car',0),-5)
    if gt('nada',False): return p
    with p.tf((80,170),gt('todo',0),(gt('tx',0),gt('ty',0))):
        with p.tf((80,78),0,(gt('ax_',0),gt('by',0)*.6+baja+gt('ay_',0)),gt('aesc',1)):
            if gt('conaro',True):
                cx,cy=80,78
                # aro de tambores
                if gt('fierro',1)>.5:
                    ring=p.disc(cx,cy,96)&~p.disc(cx,cy,91)&(p.yy<cy+gt('corte',24)); p.vol(ring,GO,2)
                AN=[-10,20,52,90,128,160,190]
                for z,a in enumerate(AN):
                    a=math.radians(a+gt('aro',0)); on=z<gt('lit',0)
                    if gt('v%d'%z,1)<.5: continue
                    R=93.5+(gt('late',0)*(3 if on else 0)); y0=gt('d%d'%z,0); tambor(p,cx+math.cos(a)*R,cy-math.sin(a)*R+y0,15.5*(1+.06*gt('late',0)*on),a,on)
        if gt('solo_aro',False): return p
        if gt('solo_brazos',False):
            with p.tf((80,118),gt('lean',0),(0,gt('by',0)+baja)):
                if gt('lfr',False): cerca()
                if gt('rfr',False): lejos()
            return p
        with p.tf((80,118),gt('lean',0),(0,gt('by',0)+baja)):
            # listones del mono al viento
            for P,w in (([(92,18),(70,6),(48,-10),(26,-8),(6,-24),(-14,-20)],(6,8,9,8,7,1)),([(56,84),(34,92),(14,86),(-6,96),(-28,90)],(8,11,10,8,1)),([(58,92),(38,104),(20,102),(2,114),(-18,112)],(7,10,9,7,1))):
                if P[0][0]==92: continue
                P=[(x,y+math.sin(gt('w',0)*2+P[0][1]*.2+(60-x)*.05)*min(1,max(0,60-x)/40)*5) for x,y in P]; m=p.taper(P,w); p.vol(m,RE,3); p.put(p.taper([(x,y-1.4) for x,y in P[:-1]],[v*.24 for v in w[:-1]]),WH[1],m)
        with p.tf((80,170),0,(0,0),(1+baja*.004,sy)):
            # ---- piernas ----
            def pierna(P,kx,ky):
                m=p.poly(P); p.vol(m,NE,3); return m
            a=p.poly([(56,116,c),(80,118,c),(74,138),(62,152),(56,164,c),(34,164,c),(38,146),(48,130)]); p.vol(a,NE,3)
            p.put(p.taper([(53,120),(44,136),(38,152),(36,164)],(3,3,3,3)),WH[1],a)
            b=p.poly([(78,118,c),(104,116,c),(114,130),(122,146),(126,164,c),(104,164,c),(98,150),(86,134)]); p.vol(b,NE,3)
            p.put(p.taper([(104,120),(114,136),(120,150),(122,164)],(3,3,3,3)),WH[1],b)
            for x,y in ((52,142),(106,142)):
                g=p.poly([(x-9,y-6),(x,y-10),(x+9,y-6),(x+9,y+4),(x,y+12,c),(x-9,y+4)]); p.vol(g,GO,2)
                z=p.poly([(x+2,y-6,c),(x-5,y+2,c),(x-1,y+2,c),(x-3,y+8,c),(x+5,y-1,c),(x+1,y-1,c),(x+4,y-6,c)],.4); p.put(z,RE[2])
        def tenis(x,y):
            t=p.poly([(x-12,y-14,c),(x+6,y-14,c),(x+10,y-5),(x+20,y),(x+22,y+6,c),(x-13,y+6,c),(x-14,y-4)]); p.vol(t,RE,3)
            s=p.poly([(x-15,y+5,c),(x+22,y+5,c),(x+24,y+9),(x+22,y+12,c),(x-15,y+12,c)]); p.vol(s,WH,1); p.put(s&((p.xx%5)==0)&~(s&~sh(s,0,2)),WH[3])
            q=p.poly([(x+11,y-3),(x+20,y),(x+22,y+5,c),(x+11,y+5,c)]); p.vol(q,WH,1)
            for k in range(3): p.put(p.taper([(x+3+k*2.5,y-10+k*3.2),(x+10+k*2,y-9+k*3.2)],(1.6,1.6)),WH[0],t)
            # alitas doradas del talon
            for k in range(3):
                w=p.poly([(x-9,y-8+k*3.4),(x-17-(2-k)*3,y-14+k*4),(x-23-(2-k)*4,y-17+k*5.5,c),(x-17,y-8+k*4),(x-9,y-4+k*3.2)]); p.vol(w,GO,1)
        tenis(44,166); tenis(112,168)
        with p.tf((80,118),gt('lean',0),(0,gt('by',0)+baja)):
            if not gt('rfr',False) and gt('ratras',False): lejos()
            # ---- torso: chamarra blindada ----
            to=p.poly([(50,86,c),(64,79),(94,79),(108,86,c),(105,99),(97,112),(98,121,c),(62,121,c),(63,112),(55,99)]); p.vol(to,RE,3)
            p.put(p.poly([(50,86,c),(58,82),(62,100),(67,112),(66,121,c),(60,121,c),(52,102)]),RE[2],to)
            ch=p.poly([(58,88,c),(78,92,c),(78,107,c),(66,107,c),(59,98)]); p.vol(ch,RE,2); ch=p.poly([(82,92,c),(100,88,c),(101,98),(94,107,c),(82,107,c)]); p.vol(ch,RE,2)
            for y0 in (111,115.5): p.put(p.line([(64,y0),(80,y0+2),(96,y0)]),RE[3],to); p.put(p.line([(64,y0+1),(80,y0+3),(96,y0+1)]),RE[0],to)
            zp=p.taper([(80,84),(80,120)],(3.4,3.4)); p.vol(zp,WH,1); p.put(zp&((p.yy%3)==0),WH[3])
            # rayo-nucleo del pecho
            g=p.disc(80,99,9.4); p.vol(g,GO,2); g=p.disc(80,99,6.8); p.part(g,'#3a1420',OL); z=p.poly([(82,92.5,c),(75,100,c),(79,100,c),(77,106,c),(85,97.6,c),(81,97.6,c),(84.5,92.5,c)],.4); p.put(z,GL[0]); p.put(z&~sh(z,1,1),GL[1])
            for P in ([(88,104),(93,109),(90,112),(94,117)],[(72,103),(66,107),(70,112),(66,117)],[(87,93),(93,90),(96,93)],[(73,93),(67,91),(64,94)]): p.crack(P,GL,to)
            ob=p.poly([(59,117,c),(100,117,c),(104,125,c),(55,125,c)]); p.vol(ob,WH,1); g=p.poly([(72,116,c),(88,116,c),(90,121),(86,128,c),(74,128,c),(70,121)]); p.vol(g,GO,2); z=p.poly([(82,117.5,c),(76,122.5,c),(79.5,122.5,c),(78,127,c),(84.5,121,c),(81,121,c),(84,117.5,c)],.4); p.put(z,RE[2])
            # cuello alto
            nk=p.poly([(69,72,c),(91,72,c),(90,84,c),(70,84,c)]); p.put(nk,SKN[2])
            m=p.poly([(60,78,c),(66,74),(74,82),(79,90,c),(70,90,c),(59,85,c)]); p.vol(m,RE,2); m=p.poly([(99,78,c),(94,74),(86,82),(81,90,c),(90,90,c),(101,85,c)]); p.vol(m,RE,2)
            for P in ([(61,79),(67,76.5),(74,84),(78,89)],[(98,79),(93,76.5),(87,84),(82,89)]): p.put(p.line(P),WH[1])
            if not gt('lfr',False): cerca()
            if not gt('rfr',False) and not gt('ratras',False): lejos()
            # ---- hombreras ----
            for x,y,f in ((46,90,-1),(110,90,1)):
                g=p.poly([(x-14*(1 if f<0 else .8),y+8),(x-13*(1 if f<0 else .9),y-6),(x,y-14),(x+13*(1 if f>0 else .9),y-6),(x+14*(1 if f>0 else .8),y+8),(x,y+12)]); p.vol(g,RE,3)
                p.put(p.poly([(x-3,y-14,c),(x+3,y-14,c),(x+4,y+13,c),(x-4,y+13,c)]),WH[1],g); p.put(p.poly([(x+2,y-14,c),(x+3,y-14,c),(x+4,y+13,c),(x+2,y+13,c)]),WH[2],g)
                t=g&~sh(g,0,-3); p.put(t,GO[1]); p.put(g&~sh(g,0,-1),GO[2]); p.put(g&sh(~g&dil(g,1),0,-3)&False,GO[0])
                p.crack([(x+7*f,y-9),(x+9*f,y-4),(x+6*f,y),(x+10*f,y+5)],GL,g)
            if not gt('sin_cabeza',False):
                with p.tf((80,78),gt('hr',0),(0,gt('hy',0))):
                    # ==== cabeza ====
                    bk=p.poly([(64,28),(54,38),(50,52),(52,66),(57,76),(62,80,c),(66,70)]); p.part(bk,HS); p.put(bk&~sh(bk,2,1),HB)
                    for P in ([(56,40),(54,54),(58,70)],[(60,44),(58,58),(61,72)]): p.put(p.line(P),HD,bk)
                    nube(p,49,15,19*(1+.035*math.sin(gt('w',0)*2)),1); nube(p,115,13,19*(1+.035*math.sin(gt('w',0)*2+1.5)),-1)
                    er=p.poly([(59,55),(54,54.5),(51.5,59),(54,66),(60,68.5,c),(63,61)]); p.vol(er,SKN,1); p.put(p.poly([(58,57.5),(55.5,58.5),(56.5,63),(59.5,65)]),SKN[2],er)
                    fc=p.poly([(62,42,c),(62,64),(64.5,71),(70,75.5),(78,77.5),(87,77),(93,73),(96,66),(96.5,56),(96,42,c)]); p.part(fc,SKN[1])
                    p.put(fc&~sh(fc,0,-1)&(p.yy>70),SKN[2]); p.put(p.poly([(62,42,c),(96,42,c),(96,49),(90,51),(84,55),(76,53),(70,55),(66,58),(62,63,c)]),SKN[2],fc)
                    (ojos_f if gt('furia',0)>.5 else ojos_c if gt('cerrados',0)>.5 else ojos)(p,fc)
                    for P in ([(64,69),(68,71),(67,75)],[(95,67),(92,70),(93,74)],[(80,46),(83,50),(81,54)]): p.crack(P,GL,fc)
                    [p.dot(x,y,'#ff9a86',fc) for x,y in ((66,69),(67,69),(68,69),(67,70),(68,70),(91,69),(92,69),(93,69),(91,70),(92,70))]; p.dot(84,69,SKN[3]); boca(p,fc,gt('furia',0)>.5)
                    p.put(p.poly([(58,24,c),(104,22,c),(104,34,c),(58,36,c)]),HB); fr=p.poly([(60,52),(56,42),(60,31),(70,23),(82,20.5),(94,23),(103,31),(106.5,43),(106,56),(107,64,c),(103,60),(102,70,c),(98,62),(96.5,52),(94,46,c),(91,54.5,c),(87.5,47,c),(84,57,c),(79.5,48,c),(75,54,c),(72,48,c),(67.5,54.5,c),(66,50),(64,58),(63.5,68,c),(60.5,62)]); p.part(fr,HB)
                    p.put(p.poly([(98,28),(105,40),(107,64,c),(102,70,c),(97,54),(99,42)]),HS,fr)
                    for P in ([(67,54,c),(69,48),(72,47,c),(70,50)],[(75,54,c),(77,49),(79.5,47,c),(78,51)],[(84,57,c),(85,50),(88,46,c),(87,52)],[(91,54,c),(92,49),(94,45,c)]): p.put(p.poly(P),HS,fr)
                    for P in ([(73,47),(73,42)],[(80,47),(81,42)],[(87.5,46),(88,41)],[(62,60),(60,48)],[(102,66),(102,52)]): p.put(p.line(P),HD,fr)
                    p.put(p.poly([(66,27),(76,22.5),(88,22),(96,26),(84,25.5),(74,27)]),HL,fr)
                    for P,w in (([(62,46),(60,58),(61,70),(57,84)],(6,6.5,5,.4)),([(101,44),(103.5,58),(101,70),(105,85)],(7,7,5,.4)),([(105,46),(110,56),(109,66),(114,74)],(4,4,3,.3))):
                        m=p.taper(P,w); p.part(m,HB); p.put(m&~sh(m,-2,-1),HS); p.put(m&~sh(m,1,0),HL); p.put(p.line([(x+.6,y) for x,y in P[:-1]]),HD,m)
                    # banda roja, rayo y mono
                    m=p.poly([(55,48,c),(57,38),(66,30),(80,26.5),(94,28),(106,36,c),(107,44,c),(95,35.5),(80,33.5),(67,37.5),(60,45),(58,54,c)]); p.vol(m,RE,2)
                    p.put(p.line([(59,46),(67,35.5),(80,31.5),(95,33.5),(105,40)]),RE[3],m)
                    for P in ([(97,29),(104,18),(114,12),(121,16),(118,25),(108,31)],[(95,29),(88,18),(80,11),(74,15),(77,24),(87,30)]):
                        m=p.poly(P); p.vol(m,RE,3); g=[lerp(P[0],q,.62) for q in P]; w=p.poly(g); p.put(w,RE[2],m); p.put(p.line([P[0],lerp(P[0],P[2],.55)]),RE[3],m)
                    m=p.poly([(91,24),(98,23),(102,28),(100,34),(93,35),(89,30)]); p.vol(m,GO,2); z=p.poly([(97,25,c),(92,30,c),(95,30,c),(94,34,c),(99.5,28.5,c),(96.5,28.5,c),(98.5,25,c)],.4); p.put(z,RE[2])
                    z=int(gt('z',0)); J=lambda P,k:[(x+((z*7+k*13+n*5)%5-2)*.9,y+((z*3+k*5+n*11)%5-2)*.7) for n,(x,y) in enumerate(P)]
                    if gt('rayos',1)>.5:
                        if z%4!=1: rayo(p,J([(42,2),(51,9),(44,13),(54,21),(49,28)],1),5)
                        if z%4!=3: rayo(p,J([(124,1),(116,7),(123,12),(114,18),(119,26)],2),5)
                        if z%3!=0: rayo(p,J([(33,26),(24,36),(31,41),(20,54)],3),5)
                        if z%3!=1: rayo(p,J([(132,24),(142,34),(135,39),(147,52)],4),5)
            if gt('lfr',False) and not gt('sin_frente',False): cerca()
            if gt('rfr',False) and not gt('sin_frente',False): lejos()
        for P,w in gt('extra',[]): rayo(p,P,w)
        for cx,cy,r,th in gt('ondas',[]):
            m=p.disc(cx,cy,r*.34,r)&~p.disc(cx,cy,max(.5,(r-th)*.34),max(1,r-th)); p.part(m,RY[1],'#8a5a10'); p.put(ero(m,1),RY[0])
    return p
