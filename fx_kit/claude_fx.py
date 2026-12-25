"""efectos de Claude (heroe de temporada, por arriba de las Limited Plus). Cada lamina va con su tamano:
   python3 claude_fx.py            -> todas, en game/px_claude_*.webp
   vf vh vr vd = balas en vuelo (loop) · f h r d = golpe de cada bala · x = Explosion · g = Tiro de gracia · u = el galeon de la Andanada"""
import os,sys,subprocess
TAM=dict(vf=(132,60),vh=(132,60),vr=(132,60),vd=(132,60),f=(190,210),h=(190,210),r=(190,190),d=(190,210),x=(260,300),g=(280,300),u=(340,230))
if len(sys.argv)<2 or sys.argv[1] not in TAM:
    for k in TAM:subprocess.run([sys.executable,__file__,k],check=True,env={**os.environ,'SZ':'%d,%d'%TAM[k]})
    sys.exit()
import math,random
K=sys.argv[1]
exec(open('kit.py').read())
size(*TAM[K])
pi=math.pi;sin,cos=math.sin,math.cos
FU,HI,LU,HO=P('fuego'),P('hielo'),P('luz'),P('hoja')
VE=[(18,78,40),(48,156,62),(142,226,88),(242,255,206),(255,214,80),(84,108,84)]                    # verde lima del Rebote
OR=[(94,44,8),(178,98,14),(236,166,34),(255,212,84),(255,240,168),WH]                                # oro de monedas y calavera
LIN=(46,20,8)
def moneda(im,x,y,r,t,cruz=1):
    """doblon que gira: t = angulo"""
    a=abs(cos(t))*r;m=np.hypot((X-x)/max(1.2,a),(Y-y)/r)<1;im[grow(m)&~m]=LIN;im[m]=OR[1]
    n=np.hypot((X-x+a*.12)/max(.9,a*.80),(Y-y+r*.08)/(r*.82))<1;im[n]=OR[3]
    if a>r*.45 and r>4:im[n&(np.hypot((X-x)/max(1,a*.5),(Y-y)/(r*.5))<1)]=OR[2];im[n&(abs(X-x)<a*.16)&(abs(Y-y)<r*.42)]=OR[4]
    im[n&(np.hypot(X-x+a*.35,Y-y+r*.4)<r*.24)]=WH
def calavera(im,x,y,s,p,abre=0,ojo=(255,96,40),panu=1,huesos=1,lin=LIN):
    """calavera pirata: s = medio ancho del craneo; abre 0..1 = boca que se rie"""
    if huesos:
        for d in(-1,1):
            A,B=(x-d*s*1.75,y+s*1.35),(x+d*s*1.75,y-s*.55);m=seg(A,B,1)[0]<s*.17
            for q,e in((A,-d),(B,d)):
                for o in(-1,1):m|=cir(q[0]+e*s*.02+o*s*.10,q[1]+o*s*.17*d,s*.22)
            im[grow(grow(m)) if s>30 else grow(m)]=lin;sh3(im,m,p,max(1,int(s*.06)),lin)
    ja=y+s*(.86+.42*abre);m=(np.hypot((X-x)/(s*.56),(Y-ja)/(s*.42))<1)&(Y>ja-s*.22);im[grow(grow(m)) if s>30 else grow(m)]=lin;sh3(im,m,p,max(1,int(s*.07)),lin)
    c=(np.hypot((X-x)/s,(Y-y)/(s*.90))<1)|((abs(X-x)<s*.62-(Y-y-s*.6)*.18)&(Y>y)&(Y<y+s*1.02));im[grow(grow(c)) if s>30 else grow(c)]=lin;sh3(im,c,p,max(1,int(s*.09)),lin)
    if abre>.15:im[(abs(X-x)<s*.46)&(Y>y+s*1.0)&(Y<ja-s*.02)]=lin
    for i in range(-2,3):im[(abs(X-x-i*s*.21)<max(.6,s*.03))&(Y>y+s*.80)&(Y<y+s*1.02)]=lin
    for i in range(-1,2):im[(abs(X-x-i*s*.21)<max(.6,s*.03))&(Y>ja-s*.2)&(Y<ja+s*.10)]=lin
    for d in(-1,1):
        e=np.hypot((X-x-d*s*.42)/(s*.27),(Y-y-s*.12-(X-x-d*s*.42)*d*-.22)/(s*.30))<1;im[e]=lin
        if ojo:im[cir(x+d*s*.40,y+s*.14,s*.14)]=ojo;im[cir(x+d*s*.40,y+s*.12,s*.07)]=WH
    im[pm([(x,y+s*.38),(x-s*.13,y+s*.64),(x+s*.13,y+s*.64)])]=lin
    if panu:                                             # la panoleta azul de Claude
        AZ=[(20,34,92),(44,74,164),(84,126,220),(150,188,250),WH,WH];b=c&(Y<y-s*.26+((X-x)/s)**2*s*.16);sh3(im,b,AZ,max(1,int(s*.07)),(12,18,52))
        for i,(u,v) in enumerate(((-.55,-.42),(-.2,-.6),(.18,-.48),(.52,-.5),(0,-.78),(-.38,-.72),(.36,-.74))):im[cir(x+u*s,y+v*s,max(1,s*.055))&b]=WH
        for o in(.0,.34):q=pm([(x-s*.86,y-s*.30),(x-s*(1.42-o*.5),y-s*.38+o*s),(x-s*(1.22-o*.6),y+s*.02+o*s)]);im[grow(q)]=(12,18,52);im[q]=AZ[1+(o>0)]
def cristal(im,x,y,a,l,w,g=1,rot=0):
    """pico de hielo con dos caras; a = angulo hacia donde crece"""
    l*=g
    if l<4:return
    u,v=cos(a),sin(a);n=(-v,u);Q=lambda s,t:(x+u*l*s+n[0]*w*t,y+v*l*s+n[1]*w*t);T=[Q(0,-.62),Q(.70,-1),Q(1,0),Q(.62,1),Q(0,.62)];m=pm(T);im[grow(m)]=HI[0];im[m]=HI[1]
    c=pm([Q(0,-.62),Q(.70,-1),Q(1,0),Q(.66,.05),Q(0,0)]);im[c]=HI[2];im[pm([Q(.05,-.40),Q(.66,-.72),Q(.62,-.30),Q(.05,-.12)])]=HI[3];im[pm([Q(.70,-1),Q(1,0),Q(.66,.05)])]=WH
    q=pm([Q(.62,1),Q(1,0),Q(.66,.05)]);im[q]=HI[2]
def limpio(im):return ~((im[...,0]==0)&(im[...,1]==255)&(im[...,2]==0))
def neg(im,j,p,R,cx,cy,sd=0,sq=1):
    """cuadro de impacto: estrella blanca y luego negra"""
    q=random.Random(sd);n=13;T=[]
    for i in range(n*2):a=i*pi/n+sd;l=R*(q.uniform(.95,1.6) if i%2==0 else q.uniform(.36,.52));T.append((cx+cos(a)*l,cy+sin(a)*l*sq))
    m=pm(T);im[grow(grow(grow(m)))]=p[2];im[grow(m)]=p[3];im[m]=WH if j==0 else NEG
def aro(im,cx,cy,R,t,p,sq=1,w=.055):
    if 0<=t<1:
        r=np.hypot(X-cx,(Y-cy)/sq);Z=R*eo(t)+2;m=(abs(r-Z)<Z*w*(1-t)**.8+.9)&((t<.5)|(NOI<1.5-t*1.4));im[grow(m)&~m]=p[1];im[m]=WH if t<.3 else p[3] if t<.6 else p[2]
def esquirlas(im,cx,cy,R,t,p,n,sd=0,hielo=0,sube=0):
    q=random.Random(sd)
    for i in range(n):
        a=q.uniform(0,TAU);v=R*q.uniform(.45,1.15);l=q.uniform(.6,1);u=t/l
        if not 0<=u<1:continue
        x,y=cx+cos(a)*v*eo(u*1.3),cy+sin(a)*v*eo(u*1.3)*.9+R*.5*u*u-sube*u;z=q.uniform(4,10)*(1-u*.8)
        if hielo:cristal(im,x,y,a+u*5*(1 if i%2 else -1),z*1.9,z*.45)
        else:estrella(im,x,y,z,WH if i%2 else p[3],p[1])
def reflejar(F):return F
# ------------------------------------------------ balas en vuelo
def vuelo(k):
    p=dict(f=FU,h=HI,r=VE,d=LU)[k];F=[]
    for f in range(12):
        im=new();x=94
        cometa(im,x,30,14 if k!='d' else 15,f*1.33,p,sd=dict(f=1,h=4,r=7,d=2)[k],largo=1.0)
        if k=='f':
            for i in range(3):a=f*.52+i*TAU/3;poly3(im,[(0,-4),(11,0),(0,4)],[FU[0],FU[1],FU[2],FU[3],WH,WH],1,a,1,x+cos(a)*13,30+sin(a)*13)
        elif k=='h':
            cristal(im,x-14,30,0,42,9)
            for i in range(4):u=(f/12+i/4)%1;cristal(im,x-10-u*62,30+(12+6*u)*(1 if i%2 else -1),pi*(1+.12*(1 if i%2 else -1)),15*(1-u),4*(1-u)+1)
        elif k=='r':
            for i in range(2):
                T=[(x+14-u*86,30+sin(u*8-f*TAU/12+i*pi)*(4+17*u*(1.3-u))) for u in[z/50 for z in range(51)]];m=cinta_m(T,lambda u:2.6*(1-u)+.5);im[grow(m)]=VE[0];im[m]=WH if i else VE[4]
            im[cir(x+3,30,9)]=VE[0];im[cir(x+3,30,7.6)]=VE[2];im[cir(x+5,28,4.4)]=VE[3];im[cir(x+6,27,2)]=WH
        else:
            for i in range(4):u=(f/12+i/4)%1;moneda(im,x-20-u*66,30+(15*sin(i*2.4+u*3)),5.5*(1-u*.6),f*.52+i)
            calavera(im,x+2,28,12,[OR[0],OR[1],OR[3],OR[4],WH,WH],.2+.2*sin(f*TAU/6),None,0,0)
            for d in(-1,1):im[cir(x+2+d*5,30,2)]=(255,70,30)
        F.append(im)
    return F
# ------------------------------------------------ golpes
def g_f():
    F=[]
    for j in range(28):
        im=new();cx,cy,pi_=95,128,178
        if j>=1:corona(im,cx,pi_,66,j-1,FU,.24,.72,3,20)
        if j>=2:burbujas(im,cx,cy,47,j-2,FU,5,24,13)
        if j<2:neg(im,j,FU,54,cx,cy,2)
        if 1<j:aro(im,cx,cy,84,(j-1)/11,FU)
        for z in range(4):                                # lenguas que giran hacia arriba
            t=j-2-z*1.2
            if 0<=t<14:s=z*1.6;pincel(im,cx,cy-t*2.6,34+z*11,s,s+2.7,t,14,FU,12,4,.72,z+3,2,False)
        esquirlas(im,cx,cy,88,(j-2)/22,FU,20,4)
        F.append(im)
    return F
def g_h():
    q=random.Random(8);C=[]
    for i in range(13):
        u=(i-6)/6;C.append((95+u*46+q.uniform(-3,3),183-abs(u)*3+(i%2)*4,-pi/2+u*.86+q.uniform(-.08,.08),(112 if i%2==0 else 72)*(1-.42*abs(u))*q.uniform(.9,1.06),(15 if i%2==0 else 10)*(1-.25*abs(u)),abs(u)*2.2))
    C.sort(key=lambda c:c[1]);F=[]
    for j in range(32):
        im=new();fin=j-19
        if j<3:aro(im,95,180,84,(j+1)/12,HI,.26)
        if fin<0:
            m=np.hypot((X-95)/(76*eo((j+1)/4)),(Y-184)/(15*eo((j+1)/4)))<1;im[grow(m)&~m]=HI[1];im[m]=HI[2];im[m&(fbm(X*.10,Y*.3,2)>.52)]=HI[3]
            for x,y,a,l,w,d in C:cristal(im,x,y,a,l,w,(eo((j-d)/3.2)*(1.10 if j-d<4 else 1)) if j>d else 0)
            if j in(1,2):neg(im,j-1,HI,46,95,120,3)
            if j>=3:aro(im,95,180,92,(j-1)/14,HI,.26)
            for i in range(6):                            # destellos que recorren el hielo
                x,y,a,l,w,d=C[(i*5+2)%13];t=(j*.13+i*.37)%1
                if j>4:estrella(im,x+cos(a)*l*(.3+.65*t),y+sin(a)*l*(.3+.65*t),9*sin(pi*t),WH,HI[4])
            if j>=17:                                     # se cuartea
                for i in range(7):R_=rayo_pts((95+(i-3)*14,186),(95+(i-3)*24,96+abs(i-3)*18),6,9,i);
                for i in range(7):
                    T=rayo_pts((95+(i-3)*14,186),(95+(i-3)*22,92+abs(i-3)*18),6,9,i+3);m=cinta_m(T,1.4);im[m&limpio(im)]=WH if j==18 else HI[0]
        else:
            if fin<2:neg(im,fin,HI,66,95,126,5)
            aro(im,95,128,92,(fin+1)/11,HI);esquirlas(im,95,128,96,(fin+1)/14,HI,30,3,1);esquirlas(im,95,128,80,(fin+1)/13,HI,12,9)
        F.append(im)
    return F
def g_r():
    F=[]
    for j in range(24):
        im=new();cx,cy=95,98
        if j<2:neg(im,j,VE,50,cx,cy,4)
        else:
            impacto(im,cx,cy,52,j,VE,3,22)
            for z in range(3):                            # resortes: aros que rebotan hacia afuera
                aro(im,cx,cy,(48,70,92)[z],(j-2-z*2.4)/11,VE if z%2==0 else [VE[0],(200,140,20),VE[4],(255,244,190),VE[4],VE[5]],1,.07)
            for z in range(3):
                s=z*TAU/3+j*.10;t=j-2-z
                if t>=0:pincel(im,cx,cy,58+z*10,s,s+1.9,t,16,VE,13,4,1,z+11,2)
        esquirlas(im,cx,cy,92,(j-1)/18,VE,18,6)
        F.append(im)
    return F
def g_d():
    q=random.Random(5);M=[(q.uniform(-pi*.92,-pi*.08),q.uniform(70,150),q.uniform(4.5,8.5),q.uniform(0,6),q.uniform(.75,1.05)) for _ in range(24)];F=[]
    for j in range(32):
        im=new();cx,cy=95,120
        if j<2:neg(im,j,LU,56,cx,cy,1)
        else:
            corona(im,cx,186,64,j-2,LU,.22,.6,7,20);impacto(im,cx,cy,50,j,LU,1,20);aro(im,cx,cy,92,(j-1)/11,LU)
            if j<12:estrella(im,cx,cy,96*(1-(j-2)/10)**.8,WH,LU[2]);estrella(im,cx,cy,60*(1-(j-2)/10)**.8,LU[3],LU[1],1)
        for a,v,r,o,l in M:
            u=(j-1)/29/l
            if 0<=u<1:
                x=cx+cos(a)*v*.62*eo(u*1.4);y=cy+sin(a)*v*u*2.1+190*u*u
                if y>196:y=196-abs(sin((y-196)*.08))*6
                moneda(im,x,y,r*(1 if u<.8 else 1-(u-.8)*4),o+j*.62)
                if u<.8 and int(o*9+j)%7==0:estrella(im,x+3,y-4,8,WH,OR[3])
        F.append(im)
    return F
# ------------------------------------------------ combos
def g_x():
    F=[]
    for j in range(40):
        im=new();cx,cy,py=130,160,262
        if j<2:neg(im,j,FU if j==0 else HI,104,cx,cy,2)
        else:
            corona(im,cx,py,104,j-2,FU,.24,.95,5,27)
            if j<26:                                      # el hielo sale disparado del piso alrededor de la lumbre
                g=eo((j-1)/3)*(1-cl((j-16)/8))
                for i in range(11):u=(i-5)/5;cristal(im,cx+u*100,py+10-abs(u)*8,-pi/2+u*.95,(66+22*(i%2))*(1-.2*abs(u)),11,g)
            burbujas(im,cx,cy-8,88,j-2,FU,9,33,20)
            for z in range(5):
                t=j-3-z*1.3
                if 0<=t<18:s=z*1.35;pincel(im,cx,cy-t*2.4,52+z*15,s,s+2.8*(1 if z%2 else -1),t,18,FU if z%2==0 else HI,17,5,.8,z+2,2,z==1)
            aro(im,cx,cy,132,(j-1)/12,FU,1,.07);aro(im,cx,cy,128,(j-5)/13,HI,1,.08);aro(im,cx,py,126,(j-3)/14,HI,.24)
        esquirlas(im,cx,cy,136,(j-2)/26,HI,30,3,1,20);esquirlas(im,cx,cy,130,(j-2)/24,FU,26,8,0,30)
        if j>33:dissolve(im,(j-33)/7)
        F.append(im)
    return F
def g_g():
    q=random.Random(12);M=[(q.uniform(-pi*.97,-pi*.03),q.uniform(120,250),q.uniform(6,12),q.uniform(0,6),q.uniform(.7,1.05)) for _ in range(46)];F=[]
    GO=[OR[1],OR[2],OR[3],OR[4],WH,WH]
    for j in range(56):
        im=new();cx,cy,py=140,142,272;R=62
        if j<2:                                           # la bala parte todo de lado a lado
            m=abs(Y-cy)<(16 if j==0 else 9)*np.clip(1-abs(X-cx)/142,0,1)**.5;im[grow(grow(m))]=LU[2];im[m]=WH;neg(im,j,LU,92,cx,cy,1)
        elif j<34:
            k=j-2;g=eo((k+1.5)/4)*(1+.10*math.exp(-k*.35)*sin(k*1.5));ri=.5+.5*sin(k*1.05) if 5<k<26 else .15
            corona(im,cx,py,108,k,LU,.22,.8,3,30)
            for z in range(6):                            # llamas doradas atras de la calavera
                a=z*TAU/6+k*.07;b=(cx+cos(a)*R*1.05,cy+8+sin(a)*R*.95);w=11+4*sin(k*.9+z*2);m=pm([(b[0]-sin(a)*w,b[1]+cos(a)*w),(b[0]+cos(a)*(34+10*sin(k*1.1+z)),b[1]+sin(a)*(34+10*sin(k*1.1+z))-12),(b[0]+sin(a)*w,b[1]-cos(a)*w)]);im[grow(m)]=LU[0];im[m]=LU[1]
                m=pm([(b[0]-sin(a)*w*.55,b[1]+cos(a)*w*.55),(b[0]+cos(a)*22,b[1]+sin(a)*22-8),(b[0]+sin(a)*w*.55,b[1]-cos(a)*w*.55)]);im[m]=LU[2]
            calavera(im,cx,cy-6+3*sin(k*1.05)-(ri*6),R*g,GO,ri,(255,84,30))
            aro(im,cx,cy,136,(k+1)/11,LU,1,.07);aro(im,cx,py,132,(k-1)/13,LU,.22)
            if k>1:
                for z in range(7):t=(k*.09+z*.31)%1;a=z*2.4;estrella(im,cx+cos(a)*R*1.75,cy+sin(a)*R*1.35,16*sin(pi*t),WH,LU[2])
            if k>=29:                                     # se cuartea antes de tronar
                for i in range(9):T=rayo_pts((cx,cy-10),(cx+cos(i*.7)*70,cy+sin(i*.7)*70),6,10,i);m=cinta_m(T,1.8);im[m&limpio(im)]=WH
        else:
            k=j-34
            if k<2:neg(im,k,LU,96,cx,cy,3)
            aro(im,cx,cy,136,(k+1)/12,LU,1,.07);burbujas(im,cx,cy,66,k,LU,3,21,13) if k>0 else 0;esquirlas(im,cx,cy,136,(k+1)/19,LU,26,5)
        for a,v,r,o,l in M:
            for t0 in((2,) if r<9 else (34,)):
                u=(j-t0)/(30 if t0==2 else 22)/l
                if 0<=u<1:x=cx+cos(a)*v*.62*eo(u*1.35);y=cy+sin(a)*v*u*2+280*u*u;moneda(im,x,min(y,286),r*(1 if u<.8 else 1-(u-.8)*4),o+j*.6)
        F.append(im)
    return F
# ------------------------------------------------ el galeon fantasma de la Andanada: 6 canonazos, uno por bala
CA=[(28,36,84),(52,72,146),(88,124,204),(150,190,244),(222,240,255),WH];CO=(14,18,52);MA=[(40,30,70),(74,58,112),(116,96,160),(170,150,206),(220,206,240),WH]
T6=[13+round(i*7/24*20) for i in range(6)];PX=[(98+i*28,163+(1 if i in(0,5) else 3)) for i in range(6)]
def g_u():
    F=[]
    for j in range(66):
        im=new();nac=cl(j/11);se=cl((j-50)/14);bo=3*sin(j*.17);ca=sum(max(0,1-(j-t)/4)*2.4 for t in T6 if 0<=j-t<4)
        Q=lambda x,y:(x-ca+.02*(y-150)*sin(j*.17),y+bo+(x-170)*.012*sin(j*.13)*2)
        B=lambda L:pm([Q(*z) for z in L])
        def caja(L,p,r=3):m=B(L);im[grow(grow(m))]=CO;sh3(im,m,p,r,CO);return m
        vi=sin(j*.21)
        for x,h in((104,96),(170,122),(232,92)):          # palos y vergas
            m=line(Q(x,150),Q(x,150-h),2.6);im[grow(m)]=CO;im[m]=MA[2]
        m=line(Q(262,140),Q(322,108),2.6);im[grow(m)]=CO;im[m]=MA[2]
        for a,b in(((170,30),(262,140)),((170,30),(74,120)),((232,60),(318,110)),((104,56),(66,118))):im[line(Q(*a),Q(*b),.8)]=CO
        def vela(x,y0,y1,w,p,sk=0):
            pa=9+3*vi;L=[(x-w,y0)]+[(x-w-pa*.35*sin(pi*u),y0+(y1-y0)*u) for u in(.3,.7)]+[(x-w*1.08,y1)]+[(x+w*(-1.08+2.16*u)+pa*.6,y1-7*sin(pi*u)) for u in(.25,.5,.75)]+[(x+w*1.08+pa*.4,y1)]+[(x+w+pa*sin(pi*u),y1-(y1-y0)*u) for u in(.25,.5,.75)]+[(x+w,y0)]
            m=caja(L,p,3)
            for u in(-.45,0,.45):l=line(Q(x+u*w,y0+2),Q(x+u*w*1.1+pa*.5,y1-8),.7);im[l&m]=p[1]
            v=line(Q(x-w*1.12,y0),Q(x+w*1.12,y0),2);im[grow(v)]=CO;im[v]=MA[3]
            if sk:cx,cy=Q(x+pa*.3,(y0+y1)/2-4);calavera(im,cx,cy,w*.36,[OR[1],OR[2],OR[3],OR[4],WH,WH],.2+.5*(ca>.6),(255,80,30),0,1)
        vela(104,58,84,20,CA);vela(104,90,128,27,CA);vela(232,62,86,19,CA);vela(232,92,130,26,CA);vela(170,34,58,22,CA);vela(170,64,126,37,CA,1)
        fl=[Q(170,14)]+[Q(170-u*30,14+3*sin(u*6-j*.7)) for u in(.33,.66,1)]+[Q(170-u*30,25+3*sin(u*6-j*.7)) for u in(1,.66,.33)]+[Q(170,25)];m=pm(fl);im[grow(m)]=CO;im[m]=(222,52,60);l=line(Q(170,12),Q(170,34),1.4);im[l]=MA[3]
        caja([(58,106),(98,110),(100,146),(66,150)],MA,3)                                                                          # castillo de popa
        for i in range(3):cx,cy=Q(70+i*10,122);im[(abs(X-cx)<3.4)&(abs(Y-cy)<4.6)]=CO;im[(abs(X-cx)<2.2)&(abs(Y-cy)<3.4)]=OR[3] if (j//3+i)%4 else OR[4]
        caja([(56,140),(100,146),(250,146),(284,134),(272,164),(250,196),(92,196),(68,172)],MA,4)                                     # casco
        for y in(158,172,184):l=line(Q(66,y-3),Q(270-(y-150)*.5,y-2),.8);im[l&limpio(im)]=MA[0]
        for a,b in(((58,143),(100,149)),((100,149),(250,149)),((250,149),(282,138))):l=line(Q(*a),Q(*b),2);im[grow(l)]=CO;im[l]=OR[3]
        cx,cy=Q(286,140);calavera(im,cx,cy,8,[OR[1],OR[2],OR[3],OR[4],WH,WH],0,None,0,0)                                             # mascaron
        for x,y in PX:cx,cy=Q(x,y+4);m=(abs(X-cx)<6.4)&(abs(Y-cy)<6);im[m]=OR[2];im[(abs(X-cx)<4.8)&(abs(Y-cy)<4.6)]=CO;im[cir(cx,cy+1,3.4)]=MA[1];im[cir(cx,cy+1,1.8)]=(6,6,20)
        w=j*.22                                                                                                                       # neblina en lugar de mar
        for z,(y,c) in enumerate(((188,CA[1]),(198,CA[2]),(208,CA[3]))):
            t=y+4*np.sin(X*.055+w*(1.3 if z%2 else -1)+z*2)+3*np.sin(X*.13-w+z);m=(Y>t)&(Y<t+15-z*2)&(abs(X-170)<150-z*14+10*np.sin(Y*.5+z));im[m&(Y<t+2)]=WH if z==2 else CA[4];im[m&(Y>=t+2)]=c
        for i,(x,y) in enumerate(PX):                                                                                                  # fogonazos y humo
            k=j-T6[i];cx,cy=Q(x,y+5)
            if 0<=k<3:neg(im,0 if k<2 else 1,FU,(26,20,10)[k],cx,cy+4,i)
            if 1<=k<16:burbujas(im,cx,cy+8,15,k-1,[CA[1],CA[2],CA[3],WH,CA[4],CA[2]],i+2,15,6)
        a=np.minimum(nac*1.35-(210-Y)/230*.9+.0,1.3-se*1.5);im[(BAY*.55+NOI*.45>np.clip(a*1.6,0,1.01))]=G
        F.append(im)
    return F
F=vuelo(K[1]) if K[0]=='v' else globals()['g_'+K]()
d=np.minimum(np.minimum(X+1,W-X),np.minimum(Y+1,H-Y))/10
if K[0]!='v':
    for im in F:im[(d<1)&(d<BAY*.55+NOI*.45)]=G
game('px_claude_'+K,F,8)
n=12;c=Image.new('RGB',(W*6,H*2),(96,84,72))
for j in range(n):
    im=F[min(len(F)-1,int(j*len(F)/n+(.0 if K[0]=='v' else .4)))].copy();im[~limpio(im)]=(96,84,72);c.paste(Image.fromarray(im),(j%6*W,j//6*H))
c.save(f'/tmp/cl/fx_{K}.png')
