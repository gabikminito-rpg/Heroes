exec(open('./srlib.py').read())
import time
exec(open('./tajo.py').read())
CR=[(28,4,16),(96,8,30),(190,20,46),(244,64,64),(255,160,120),WH]
INK=[(8,6,14),(18,10,24),(34,14,34),(60,18,44),(96,24,52)]
MOON=[(96,8,24),(150,14,30),(206,30,40),(240,66,52),(255,120,84),(255,180,130)]
FEA=[(44,54,130),(140,166,222),(206,222,248),(244,248,255),WH,WH]
HAIR=[(130,70,16),(200,126,34),(244,180,64),(255,222,116),(255,246,190),WH]
SKIN=[(150,86,70),(226,164,136),(255,214,186),(255,234,214),WH,WH]
ROBE=[(84,96,160),(170,184,226),(236,242,255),WH,WH,WH]
CIEL=[(16,14,54),(26,24,84),(38,40,120),(52,64,160),(66,104,196),(94,164,220),(170,224,226),(255,240,196)]
NUB=[(58,64,148),(110,120,204),(168,180,240),(222,226,255),WH,WH]
AG=[(20,120,150),(50,186,206),(130,236,232),(214,252,244),WH,WH]
def poly(im,pts,c,edge=None,half=None):
    """poligono recortado (rapido); half=(color, a) sombrea un lado"""
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];x0,x1,y0,y1=int(max(0,min(xs)-2)),int(min(W,max(xs)+3)),int(max(0,min(ys)-2)),int(min(H,max(ys)+3))
    if x0>=x1 or y0>=y1:return
    i=Image.new('1',(x1-x0,y1-y0));ImageDraw.Draw(i).polygon([(float(x)-x0,float(y)-y0) for x,y in pts],fill=1);m=np.array(i);s=im[y0:y1,x0:x1]
    if edge is not None:s[grow(m)]=edge
    s[m]=c
    if half:i=Image.new('1',(x1-x0,y1-y0));ImageDraw.Draw(i).polygon([(float(x)-x0,float(y)-y0) for x,y in half[1]],fill=1);s[np.array(i)&m]=half[0]
def feather_(im,b,a,L,w,p,tip=None):
    c,s=cos(a),sin(a);T=lambda u,v:(b[0]+u*c-v*s,b[1]+u*s+v*c);O=[T(0,-w*.35),T(L*.35,-w),T(L*.8,-w*.85),T(L,0),T(L*.8,w*.8),T(L*.35,w),T(0,w*.35)]
    poly(im,O,p[3],p[0],(p[2],[T(0,0),T(L,0),T(L*.8,w*1.2),T(0,w*1.2)]))
    if tip and L>12:poly(im,[T(L*.82,-w*.8),T(L,0),T(L*.82,w*.8)],tip)
def wingA(im,x,y,d,s,op,fl=0,p=FEA,tip=GOLD[3]):
    """ala con hueso: op 0 plegada..1 abierta, fl aleteo"""
    lp=lambda a,b:a+(b-a)*op
    A=lambda a:a if d>0 else pi-a
    ae=lp(1.0,-.95)+fl*.35;E_=(x+s*.46*cos(A(ae)),y+s*.46*sin(A(ae)));n=10
    for row,(k,L,wd) in enumerate(((n,1.0,.075),(8,.66,.07),(6,.4,.065))):
        for i in range(k-1,-1,-1):
            t=i/(k-1);bx=(E_[0]+(x-E_[0])*t*.92,E_[1]+(y-E_[1])*t*.92);a=lp(1.25+.25*t,-1.05+1.75*t**.9)+fl*(.5-.25*t)
            feather_(im,bx,A(a),s*L*(1-.42*t**1.3)*(.8+.2*op),max(1.2,s*wd),p,tip if row==0 else None)
    m=path([(x,y),E_],s*.05+.8);im[grow(m)]=p[0];im[m]=WH
def espada(im,x,y,L,a,g=1,p=None):
    """espada de luz ancha; a=0 arriba"""
    p=p or [AG[0],AG[2],WH,WH];T=lambda q:tr(q,a,L,x,y)
    if g>1:poly(im,T([(-.13,0),(-.12,-.86),(0,-1.1),(.12,-.86),(.13,0)]),GOLD[4],GOLD[2])
    poly(im,T([(-.07,0),(-.075,-.8),(0,-1),(.075,-.8),(.07,0)]),WH,p[0],(p[1],T([(0,0),(0,-1),(.09,-.8),(.09,0)])))
    m=path(T([(-.2,-.05),(0,.02),(.2,-.05)]),L*.032+.8)|path(T([(0,0),(0,.24)]),L*.026+.8);im[grow(m)]=GOLD[0];im[m]=GOLD[3];q=T([(0,.0)])[0];im[cir(q[0],q[1],L*.045+.8)]=AG[1]
def _sv(pts,n=10):
    """curva que pasa por todos los puntos"""
    o=[];q=[pts[0]]+list(pts)+[pts[-1]]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        nn=max(2,int(math.hypot(c[0]-b[0],c[1]-b[1])*1.4)+1)
        for k in range(nn):
            t=k/nn;o.append(tuple(.5*(2*b[z]+(c[z]-a[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(3*b[z]-a[z]-3*c[z]+d[z])*t**3) for z in(0,1)))
    return o+[tuple(pts[-1])]
def cinta_m(pts,w,ini=0,fin=1,corte=0,sd=0):
    """mascara de una pincelada: gorda y picuda. w=ancho o funcion(t); corte 0..1 la parte en ganchitos"""
    m=np.zeros((H,W),bool);n=len(pts);q=random.Random(sd);ph=q.random()*9;fr=q.uniform(3.5,6)
    for i,(x,y) in enumerate(pts):
        t=i/max(1,n-1)
        if not ini<=t<=fin:continue
        k=(t-ini)/max(1e-3,fin-ini);r=(w(t) if callable(w) else w*(.25+.75*math.sin(math.pi*min(1,k*.98+.01))**.8))
        if corte:r*=max(0,(.5+.5*math.sin(t*fr*TAU+ph))-corte*1.05)*(1+corte)
        if r<.35:continue
        a,b,c,d=int(max(0,x-r-1)),int(min(W,x+r+2)),int(max(0,y-r-1)),int(min(H,y+r+2))
        if a<b and c<d:m[c:d,a:b]|=np.hypot(X[c:d,a:b]-x,Y[c:d,a:b]-y)<r
    return m
def _mz(a,b,k):return tuple(int(a[z]*(1-k)+b[z]*k) for z in(0,1,2))
def _ala(x,y,S,s,o,n,sd,j,da=0):
    """plumas de un ala: (curva, ancho, u, fila). o=que tan abierta 0..1"""
    q=random.Random(sd);F=[];A=lambda u:(x+s*S*(.05+.30*u),y-S*(.02+.27*math.sin(u*pi*.62))*(.25+.75*o)+S*.16*(1-o)*u)
    for fila,(m,le,wd) in enumerate(((n,1,.052),(n-2,.52,.046),(n-3,.27,.036))):
        for i in range(m-1,-1,-1):
            u=i/(m-1);a=math.radians((-62+94*u**.92)*o+(74+14*u)*(1-o)+da+q.uniform(-2.5,2.5)+2.6*sin(j*.17-u*1.8-fila*.5)*min(1,o));l=S*le*(.98-.50*u+.10*math.sin(u*pi))*(.42+.58*o)*q.uniform(.95,1.05);bx,by=A(1-u*.92);v=[]
            for z in range(23):
                t=z/22;v.append((bx+s*(cos(a)*l*t-S*.02*fila),by+sin(a)*l*t+l*(.20-.10*u)*t*t-l*.10*math.sin(t*pi)))
            F.append((v,S*wd*(1.12-.35*u),u,fila))
    return F
# ---- angel de luz: figura sin rostro
LZ=[(206,128,34),(255,206,104),(255,236,176),(255,250,232),WH]           # cuerpo: orilla, sombra, medio, luz
AZ=[(52,58,168),(132,156,250),(198,214,255),(238,244,255),WH]             # alas
def wingL(im,x,y,d,S,op,fl=0):
    F=_ala(x,y,S,d,max(0,min(1.05,op)),10,3,0,fl*22);pf=lambda e:(lambda t:e*(.45+.75*math.sin(pi*min(1,t*.80+.10)))*(1 if t<.78 else (1-t)/.22*.85+.15))
    for fi in(0,1,2):
        U=np.zeros((H,W),bool);K=[]
        for v,e,u,q in F:
            if q!=fi:continue
            m=cinta_m(v,pf(e));K.append((m,cinta_m([(a,b-e*.42) for a,b in v],pf(e*.52),.06,.93),u));U|=m
        im[grow(U)]=AZ[0]
        for m,hi,u in K:im[grow(m)&U]=_mz(AZ[0],AZ[1],.6);im[m]=(_mz(AZ[1],AZ[2],u*.5),AZ[2],AZ[3])[fi];im[hi]=(_mz(AZ[2],AZ[3],.3+u*.5),AZ[3],WH)[fi]
def angel(im,x,y,s=1,rot=0,fx=1,arm=-.4,sw=.2,op=1,fl=0,L=46,sway=0,two=False,glow=0,hr=0):
    """figura de luz SIN ROSTRO: cabeza lisa, melena y vestido que se deshacen en puntas. arm = direccion del brazo (0=arriba), sw = angulo de la espada"""
    T=lambda q:tr([(u*fx,v) for u,v in q],rot,s,x,y);t1=lambda u,v:T([(u,v)])[0]
    for d in(-1,1):b=t1(d*2*fx,-15);wingL(im,b[0],b[1],d,64*s,op,fl)
    cur=lambda P_,w,ini=0,fin=1:cinta_m([(a,b) for a,b in _sv(T(P_))],w,ini,fin)
    w=sway*1.4;hm=np.zeros((H,W),bool);hl=hm.copy()   # melena: tres mechones largos de luz
    for i,(a,b,c,e,g) in enumerate((((-1,-34),(-11,-27),(-19,-12+sway),(-33,-6+sway*2.4),3.6),((-2,-31),(-9,-19),(-15,-3+sway),(-26,8+sway*1.9),3.2),((-2,-28),(-7,-15),(-9,1+sway*.5),(-16,14+sway*1.3),2.7))):
        f_=lambda t,g=g:g*s*(1-t)**.65*(.75+.5*min(1,t*4))+.3;hm|=cur((a,b,c,e),f_);hl|=cur(tuple((u+.6,v-1.2) for u,v in(a,b,c,e)),lambda t,g=g:g*s*.45*(1-t)**.7)
    im[grow(hm)]=LZ[0];im[hm]=LZ[1];im[hl&hm]=LZ[2]
    ho=[(-1.5,-25),(1.7,-25),(1.9,-21.6),(4.4,-20.2),(6,-17.6),(5.2,-13.6),(3.9,-9.5),(3.0,-5.5),(4.6,-.5),(6.8,7)];iz=[(-6.8,7),(-4.6,-.5),(-3.0,-5.5),(-3.9,-9.5),(-5.2,-13.6),(-6,-17.6),(-4.4,-20.2),(-1.9,-21.6)]
    cu=ho+[(11-w*.4,25),(9-w*.8,38),(5.5-w,31),(3-w*1.2,52),(-1-w*1.1,37),(-6-w*1.5,57),(-7.5-w,37),(-14-w*1.6,48),(-11-w,25)]+iz
    def cuerpo(solo=0):
        poly(im,T(cu if not solo else ho[:8]+iz[2:]),LZ[3],None if solo else LZ[0],(LZ[2],T([(1.7,-25),(6,-17.6),(3,-5.5),(1.0,-5.5),(2.6,-13)])))
        if solo:return
        poly(im,T([(1.4,-4),(3.4,-4),(6.4,7),(10.2-w*.4,25),(8.6-w*.8,36),(5.2-w,29),(2.8-w*1.2,48),(1.6-w*.6,24)]),AZ[2])
        for P_ in([(-1.2,-3),(-4-w*.4,20),(-9-w*1.1,40)],[(.6,-1),(-1.5-w*.4,24),(-4.5-w*1.2,46)]):im[cinta_m(_sv(T(P_)),lambda t:.9*s*(1-t*.5))]=LZ[1]
        im[cinta_m(_sv(T([(-3,0),(-6,14),(-9.5-w*.9,30)])),lambda t:1.1*s*(1-t))]=WH
    cuerpo()
    def brazo(sx,a,ln=16):
        S0=t1(sx,-17.5);ha=(S0[0]+fx*sin(a)*ln*s,S0[1]-cos(a)*ln*s);m=path([S0,ha],2.3*s,1.5*s);im[grow(m)]=LZ[0];im[m]=LZ[3];return ha
    bk=arm<.15 and not two
    if not two:brazo(-4.5,pi-.5,14)
    else:brazo(-5,.5 if arm<.6 else -2.75,17)
    if bk:
        ha=brazo(-5,arm)
        if L:espada(im,ha[0],ha[1],L*s,fx*sw,glow)
    cuerpo(1);im[path(T([(-3.2,-5),(0,-4),(3.2,-5)]),1.1*s)]=GOLD[3]
    q=t1(0,-13);im[cir(*q,2.6*s)]=AG[2];im[cir(*q,1.5*s)]=WH
    c=t1(.8,-30);hd=cir(c[0],c[1],5.7*s,1.24);im[grow(hd)]=LZ[0];im[hd]=LZ[3];e=t1(2.6,-29);im[hd&~cir(e[0],e[1],5.5*s,1.24)]=LZ[1];e=t1(2.2,-31);im[hd&cir(e[0],e[1],3.0*s,1.3)]=WH;lk=cinta_m(_sv(T([(-2.4,-34),(-5.6,-29),(-5,-22),(-7.5,-14+sway*.4)])),lambda t:2.0*s*(1-t)**.6+.3);im[grow(lk)&~hd]=LZ[0];im[lk]=LZ[1]   # cabeza lisa
    q=t1(0,-43);halo(im,q[0],q[1],12*s+hr,GOLD,2.6,.32)
    if bk:return ha
    ha=brazo(5.5,arm)
    if L:espada(im,ha[0],ha[1],L*s,fx*sw,glow)
    return ha
def runa(im,x,y,R,sq,rot,p,n=8,lit=1):
    if R<6:return
    for r,w in((1,2.2),(.86,1.2),(.5,1.4)):m=ring(x,y,R*r,w/max(.5,sq**.5),sq);im[m]=p[3]
    P_=[(x+R*.86*cos(rot+i*TAU/n),y+R*.86*sq*sin(rot+i*TAU/n)) for i in range(n)];k=3 if n==8 else 2
    for i in range(n):im[line(P_[i],P_[(i+k)%n],.8)]=p[2]
    for i in range(n*3):a=-rot*1.4+i*TAU/n/3;disc(im,x+R*.93*cos(a),y+R*.93*sq*sin(a),2 if i%3==0 else 1,WH)
    if lit:
        for i in range(n):glint(im,P_[i][0],P_[i][1],min(12,max(4,R*.13)),(p[1],WH))
def puff(im,pts,p,r=2):
    m=np.zeros((H,W),bool)
    for x,y,q in pts:
        x0,x1,y0,y1=int(max(0,x-q-1)),int(min(W,x+q+2)),int(max(0,y-q-1)),int(min(H,y+q+2))
        if x0<x1 and y0<y1:m[y0:y1,x0:x1]|=np.hypot(X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y)<q
    sh3(im,m,p,r);return m
def pluma(S,n,x,y,v,up,life=(26,46),sx=10,sy=8,sz=(4,7)):S.p.add(n,x,y,v,up,life,'pet',[FEA[0],FEA[1],FEA[3],WH,WH,WH],sx,sy,.05,sz)
def orillas(im,l=12):
    d=np.minimum(X,W-1-X)/l;im[d<BAY]=G
def pinta(im,m,col,orilla=None):
    if orilla is not None:im[grow(m)]=orilla
    im[m]=col
def trazo(a,b,amp,sd,paso=24,filo=.7):
    """rayo a pluma: camino con esquinas y ancho 0..1 que engorda EN las esquinas y adelgaza en los tramos"""
    q=random.Random(sd);dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)+.01;ux,uy=dx/L,dy/L;n=max(2,int(L/paso+q.uniform(.3,1.2)));s=q.choice((-1,1));c=[q.uniform(.4,1.8) for _ in range(n+1)];t_=sum(c);u=0;K=[(0,0)]
    for i in range(n):
        u+=c[i]/t_
        if q.random()<.85:s=-s
        K.append((u*L,s*amp*q.uniform(.25,1)))
    K.append((L,0));V=[(a[0]+ux*u-uy*v,a[1]+uy*u+ux*v) for u,v in K];P_=[];Q=[];B_=[(0,0)]
    for i in range(1,len(V)-1):gx,gy=(V[i-1][0]+V[i+1][0])/2-V[i][0],(V[i-1][1]+V[i+1][1])/2-V[i][1];g=math.hypot(gx,gy)+.01;B_.append((gx/g,gy/g))
    B_.append((0,0));I_=[]
    W_=[q.uniform(.25,.6)]+[q.choice((.35,.7,.95,1.15)) for _ in range(n)]+[q.uniform(.3,.7)]
    for i in range(len(V)-1):
        A,B=V[i],V[i+1];l=math.hypot(B[0]-A[0],B[1]-A[1])+.01;bo=q.uniform(-.24,.24);C=((A[0]+B[0])/2-(B[1]-A[1])*bo,(A[1]+B[1])/2+(B[0]-A[0])*bo);m=max(2,int(l*1.8));f0,f1=q.uniform(.14,.36),q.uniform(.12,.3)
        for z in range(m):
            t=z/m;P_.append(((1-t)**2*A[0]+2*t*(1-t)*C[0]+t*t*B[0],(1-t)**2*A[1]+2*t*(1-t)*C[1]+t*t*B[1]));e0,e1=W_[i]*math.exp(-(t/f0)**2),W_[i+1]*math.exp(-((1-t)/f1)**2);Q.append(max(e0,e1));I_.append(B_[i] if e0>e1 else B_[i+1])
    P_.append(V[-1]);Q.append(W_[-1]);I_.append((0,0))
    if q.random()>filo or L<26:   # esquinas redondas de vez en cuando
        for _ in range(2):P_=[P_[0]]+[((x0+x1*2+x2)/4,(y0+y1*2+y2)/4) for (x0,y0),(x1,y1),(x2,y2) in zip(P_,P_[1:],P_[2:])]+[P_[-1]]
    return P_,Q,I_
def tinta(tr,w,base=.16,come=0):
    """mascara del trazo; come>0 lo va borrando por lo delgado, hasta dejar solo ganchitos en las esquinas"""
    P_,Q,I_=tr;m=np.zeros((H,W),bool)
    for (x,y),k,(gx,gy) in zip(P_,Q,I_):
        r=w*(base+(1-base)*k)-come*w
        if r<.34:continue
        r=max(.62,r);x+=gx*(r-.62)*.85;y+=gy*(r-.62)*.85;a,b,c,d=int(max(0,x-r-1)),int(min(W,x+r+2)),int(max(0,y-r-1)),int(min(H,y+r+2))
        if a<b and c<d:m[c:d,a:b]|=np.hypot(X[c:d,a:b]-x,Y[c:d,a:b]-y)<r
    return m
def zap(im,a,b,sd,amp=9,p=None,th=0):
    """rayo vivo de un cuadro (lo llaman las ultis con semilla que cambia): misma pluma, forma distinta cada vez"""
    p=p or ELEC;L=math.hypot(b[0]-a[0],b[1]-a[1]);w=(4.3 if L>70 else 3.2) if th else 2.7 if L>70 else 1.9;amp=max(3.2,min(amp*.95,L*.30));v=int(sd)*7+int(a[0]+b[1]);e=int(sd)%3
    if th:M=tinta(trazo(a,b,amp*.8,v,28),w,.42)|tinta(trazo(a,b,amp,v+1,20),w*.42,.36)
    else:M=tinta(trazo(a,b,amp,v,24 if L>50 else 12),w,.24,(0,0,.14)[e])
    pinta(im,M,WH if th and e!=1 else p[3],p[1])
# ================= MARY =================
CC=[[(150,96,10),(240,180,50),(255,226,130),(255,248,210)],[(16,116,140),(50,190,206),(130,240,232),(220,255,250)],[(150,50,100),(236,110,160),(255,176,214),(255,230,242)],[(80,60,170),(140,116,230),(206,180,255),(240,230,255)]]
def m_h(im,f,S,cx,cy):   # orbe chiquito que cambia de color y se deshace antes de llegar
    p=CC[(f//2)%4];q=CC[(f//2+1)%4];k=1-cl((f-10)/6)*.75;R=(7.5+.8*sin(f*1.4))*k;x=cx-6
    im[ring(x,cy,R+5,1.3)]=p[1];m=cir(x,cy,R+1.6);im[grow(m)]=p[0];im[m]=p[1];im[cir(x,cy,R)]=p[2];im[cir(x-1,cy-1,R*.66)]=p[3];im[cir(x-R*.25,cy-R*.3,R*.36)]=WH
    for i in range(3):a=f*.7+i*TAU/3;disc(im,x+cos(a)*(R+6),cy+sin(a)*(R+6)*.5,2,q[2])
    if f%4<2:glint(im,x+R*.5,cy-R*.6,13*k,(p[1],WH))
    if f>9:S.p.add(2,x,cy,2.4,.4,(7,13),'px',[None,None,None,q[2],WH],3,4,.02)
def m_t(im,f,S,cx,cy):
    for z in range(3):
        c=CC[(z+f//3)%4]
        for i in range(26):
            k=i/26
            if (i+f)%9<7:x=cx-13-58*k;y=cy+(8+5*k)*sin(k*7-f*.55+z*TAU/3)*min(1,k*3);disc(im,x,y,2 if k<.45 else 1,c[2] if k<.7 else c[1])
    for i in range(4):k=(f*.08+i/4)%1;glint(im,cx-20-46*k,cy+13*sin(i*2.6+f*.12),10*(1-k)+2,(CC[i][1],WH))
def m_e(im,e,S,cx,cy):
    x=cx-6
    if e==1:
        for z in range(4):S.p.add(7,x,cy,6,1.2,(9,20),'px',[None,None,None,CC[z][2],WH],2,2,.05)
        S.p.add(5,x,cy,4,1,(10,18),'pet',[FEA[0],FEA[1],FEA[3],WH,WH,WH],3,3,.04,(3,5))
    for z in range(2):
        j=e-1-z*2
        if 0<=j<7:im[ring(x,cy,7+5*j,max(1.2,3.4-.5*j))]=CC[(z+e)%4][2]
    if e<7:glint(im,x,cy,[0,28,34,26,18,11,6][e],(CC[e%4][1],CC[e%4][3]))
def m_s(im,f,S):   # rayo del cielo: 128x208, suelo en y=190
    cx,cy=64,190;j=f-9;g=eo(f/7)*(1-cl((f-34)/8))
    if g>.05:   # portal de arriba y runa del suelo
        runa(im,cx,18,34*g,.3,f*.09,GOLD,8,0);halo(im,cx,18,20*g,AG,2.4,.3);runa(im,cx,cy,46*g,.27,-f*.07,GOLD,8,0)
        for i in range(6):a=i*TAU/6+f*.1;glint(im,cx+46*g*cos(a),cy+12*g*sin(a),8,(GOLD[1],GOLD[4]))
    if j<0:   # luz que se junta
        for i in range(12):k=(f*.09+i/12)%1;b=i*2.4;disc(im,cx+cos(b)*30*(1-k),20+sin(b)*20*(1-k)+4*k,2,GOLD[3+i%2])
        if f>3:im[(abs(X-cx)<1)&(Y>18)&(Y<cy)&(BAY<.6)]=GOLD[4]
    elif j<20:
        k=(1-j/20)**.75;w=(23 if j<2 else 19)*k;beam(im,cx,w+5*k,16,cy,f,[GOLD[0],GOLD[1],GOLD[2],GOLD[3],GOLD[4],WH])
        for d in(-1,1):   # listones de luz que suben girando
            for q in range(60):
                yy=cy-q*2.9
                if yy>18:xx=cx+(w+9*k)*sin(q*.17+f*.55+(d>0)*pi);(disc(im,xx,yy,3,AG[2 if d>0 else 3]) if cos(q*.17+f*.55+(d>0)*pi)>0 else None)
        if j<14:
            for d in(-1,0,1):zap(im,(cx+d*10,14),(cx+d*5,cy),j//2*5+d+7,19,GOLD,j<5 and d==0)
        if j<10:
            for i in range(5):b=pi*(i+.5)/5+.1;r=random.Random(j//2*9+i);zap(im,(cx,cy-3),(cx+cos(b)*r.uniform(34,58),cy-3-sin(b)*r.uniform(8,26)*(1 if i%2 else -.4)),j//2*7+i,7,GOLD)
        for z in range(3):
            q=j-z*3
            if 0<=q<11:m=ring(cx,cy,14+5*q,3.6-.24*q+1,.27);im[grow(m)]=GOLD[1];im[m]=(GOLD[4],AG[2],GOLD[3])[z]
        if j<7:   # alas de luz que se abren en el golpe
            for d in(-1,1):wingA(im,cx+d*4,cy-14,d,50*eo((j+1)/3),1,-.15*j,[GOLD[1],GOLD[2],GOLD[4],WH,WH,WH],GOLD[3])
        if j<6:glint(im,cx,cy-6,[44,62,50,34,20,10][j],(GOLD[1],GOLD[4]))
        if j==0:S.p.add(34,cx,cy-2,7,7,(12,26),'px',GOLD,10,2,.3);S.p.add(10,cx,cy,5,6,(16,26),'rock',GOLD,12,2,.35,(1.6,3));pluma(S,9,cx,cy-80,3,1,(20,30),14,50)
def m_b(im,f,S):   # escenario: el cielo se abre (15 cps)
    g=eo(f/8);cx,cy=144,62;o=cl((f-58)/9);b=max(0,1-abs(f-47)/7)
    r=np.hypot((X-cx)/1.5,(Y-cy)*1.05);R=98*g;t2=np.arctan2(Y-cy,X-cx);e=R+5*np.sin(t2*9+f*.1)+3*np.sin(t2*17-f*.13)
    q0=(r<e+5)&(Y<160);im[q0&(BAY<.5)]=CIEL[4];im[(r<e+2)&(Y<160)]=GOLD[3];m=(r<e)&(Y<168)
    v=.97-(r/150)**.62*1.02+b*.3+.1*np.clip((np.cos(t2*11+f*.07)-.35)*6,0,1)*np.clip(1.15-r/190,0,1)+.06*np.clip((np.cos(t2*6-f*.05)-.5)*6,0,1);grad(im,m,np.clip(v,0,.999),CIEL,.55)
    for i in range(46):
        q=random.Random(i);x,y=q.uniform(4,284),q.uniform(4,120)
        if m[int(y),int(x)] and math.hypot((x-cx)/1.5,y-cy)>44:(glint(im,x,y,(4,8,11,7)[(f//2+i)%4],(CIEL[4],WH)) if i%5==0 else disc(im,x,y,1+(i%4==0),WH if (f//2+i)%4 else CIEL[5]))
    if g>.5:   # gran sello celestial
        G2=[CIEL[3],GOLD[2],GOLD[3],GOLD[4]];runa(im,cx,cy,56*eo((f-3)/9)*(1+.1*b),1,f*.035,[GOLD[1],GOLD[2],GOLD[3],GOLD[4],WH,WH],8);im[ring(cx,cy,64*eo((f-4)/9),1.4)]=PINK[4];im[ring(cx,cy,70*eo((f-5)/9)+2*sin(f*.4),2)]=AG[3]
        for i in range(12):a=-f*.05+i*TAU/12;x,y=cx+67*cos(a),cy+67*sin(a);(star5(im,x,y,5,a,GOLD) if i%3==0 else disc(im,x-1,y-1,3,WH)) if f>9 else 0
    # nubes: se abren desde el centro y forman el piso
    for side in(-1,1):
        P_=[]
        for i in range(8):q=random.Random(i*3+(side>0));u=i/7;P_.append((cx+side*(16+66*eo(f/16)+u*62+3*sin(f*.08+i)),14+u*u*46+q.uniform(-7,7)+14*(1-g),(13+q.uniform(0,9))*min(1,g*1.2)))
        puff(im,[p for p in P_ if p[2]>2],NUB,3)
    for lay,(yy,p) in enumerate(((146,[CIEL[1],CIEL[3],NUB[1],NUB[2],NUB[3],WH]),(160,NUB))):
        P_=[(i*19-10+((f*(.3+.25*lay))%19)*(1 if lay else -1),yy+5*sin(i*2.1+lay)+34*(1-g),(17+5*sin(i*1.7+lay*2)))for i in range(17)];puff(im,P_,p,3)
    im[Y>168+3*np.sin(X*.3+f*.2)]=G
    k=cl((f-60)/8);im[(NOI<k)]=G;im[(Y>158)&(BAY<(Y-158)/12)]=G;orillas(im,22)
def m_u(im,f,S):   # angel (30 cps, 140 cuadros)
    cx=144;gy=140;H3=[38,52,66];HF=98
    KEY=[(0,cx,-60),(12,cx,-50),(28,cx,64),(32,cx,60),(37,92,84),(42,96,80),(51,196,84),(56,192,80),(65,140,96),(70,144,88),(82,144,66),(92,144,62),(98,144,92),(112,144,88),(126,144,74),(141,144,60)]
    for (a,x0,y0),(b,x1,y1) in zip(KEY,KEY[1:]):
        if a<=f<b:u=(f-a)/(b-a);u=u*u*(3-2*u) if b!=98 else u**2.2;x,y=x0+(x1-x0)*u,y0+(y1-y0)*u
    dis=cl((f-108)/18)
    if 92<=f<98:   # estela de la picada
        for q in range(4):im[line((x-14+q*9,y-70),(x-14+q*9,y-20),1.4)]=(GOLD[4],AG[2])[q%2]
    # columna final
    j=f-HF
    if 0<=j<34:
        k=(1-j/34)**.6;w=(54 if j<3 else 44)*k;beam(im,cx,w,0,gy+6,f,[GOLD[1],GOLD[2],GOLD[3],GOLD[4],WH,WH])
        for d in(-1,1):
            u=abs(X-cx-d*(w+12*k))/(5*k+.6);m=(u<1)&(Y<gy+4);im[m]=AG[2];im[m&(u<.5)]=AG[3]
        if j<20:
            m=(abs(Y-(gy-52))<9*k*(1-abs(X-cx)/132))&(abs(X-cx)<126);im[grow(m)]=GOLD[3];im[m]=WH   # brazo de la cruz de luz
        for q in range(26):yy=(gy-((j*9+q*37)%170));xx=cx+w*.8*sin(q*2.1);im[line((xx,yy),(xx,yy-12),1)]=(WH,AG[3],GOLD[4])[q%3]
        runa(im,cx,gy+4,(40+90*eo(j/9))*(1 if j<24 else 1-.03*(j-24)),.25,-f*.06,[GOLD[1],GOLD[2],GOLD[3],GOLD[4],WH,WH],8)
    # brazo, espada y cuerpo segun el momento
    arm,sw,rot,fx,op,fl,two,L,sway=.9,1.0,0,1,1,.25*sin(f*.5),False,46,3*sin(f*.35)
    if f<24:op=.12+.1*sin(f*.6);arm,sw=2.5,2.9;rot=0;sway=-9;fl=0
    elif f<32:op=eo((f-24)/6);arm,sw=2.3-1.4*op,2.7-1.7*op;sway=-9+12*op
    for i,h in enumerate(H3):   # tajos: carga, golpe y seguimiento
        q=f-h
        if -8<=q<7:
            fx=(-1,1,1)[i];a0,a1=(-1.0,2.5) if i<2 else (-1.5,2.9);u=0 if q<-2 else eo((q+2)/4);arm=a0+(a1-a0)*u;sw=arm+(-.7+1.3*u);rot=fx*(-.18+.45*u);fl=.6-1.1*u;sway=5-12*u;L=52
    if 73<=f<92:u=eo((f-73)/8);arm,sw,two=1.2-1.2*u,1.0-1.0*u,True;L=46+22*eo((f-78)/10);op=1;fl=.35*u+.12*sin(f*.6);sway=2;rot=0
    if 92<=f<98:arm,sw,two=2.75,pi,True;L=68;op=.35;fl=-.3;sway=-12
    if f>=98:arm,sw,two=2.75,pi,True;L=68;op=eo((f-98)/6);fl=.3-.02*(f-98);sway=-2+2*sin(f*.3)
    if 76<=f<98:   # la luz del cielo entra en la espada
        k=eo((f-76)/8)
        if f<92:beam(im,x+7,9*k+2*sin(f),0,y-60,f,[GOLD[1],GOLD[2],GOLD[3],GOLD[4],WH,WH])
        for i in range(16):u=(f*.055+i/16)%1;b=i*2.4+f*.04;D_=92*(1-u);disc(im,x+7+cos(b)*D_,y-62+sin(b)*D_*.8,2+(i%3==0),(GOLD[3],AG[2],PINK[3],WH)[i%4])
        if f<92:
            for z in range(2):m=ring(x+7,y-62,max(3,60-((f-76+z*8)%16)*3.6),1.6);im[m]=GOLD[4]
    tmp=im
    if dis<1 and f>=11:
        im2=new();angel(im2,x,y,1,rot,fx,arm,sw,op,fl,L,sway,two,2 if f>=80 else 0,2*sin(f*.4)*(f>76));m=~((im2[...,0]==0)&(im2[...,1]==255)&(im2[...,2]==0))
        if dis:m&=NOI>dis+.15*(Y-y)/60
        if f>=76:   # borde de luz
            g=grow(grow(m))&~m;im[g]=GOLD[3] if f<98 else AZ[0]
        im[m]=im2[m]
        if dis and f%2==0:pluma(S,2,x,y,2,1.4,(16,30),46,34,(3,5.5))
    for i,h in enumerate(H3):   # medias lunas de luz
        q=f-h;P0=[GOLD[0],GOLD[2],(AG[2],PINK[3],GOLD[3])[i],(AG[3],PINK[4],GOLD[4])[i],WH,WH];tx,ty=((78,102),(212,102),(144,118))[i]
        a0,a1=((-1.0,-4.6),(-2.2,1.5),(-3.0,.6))[i];slash(im,(92,196,144)[i],(92,92,96)[i],(66,66,86)[i],(24,24,32)[i],a0,a1,q,P0,(1,1,.8)[i],4,13)
        tajo(im,('arc',(92,196,144)[i],(94,94,98)[i],(66,66,88)[i],a0,a1,(1,1,.8)[i]),q,(27,27,31)[i],(CEL,ROS,ORO)[i],(34,34,46)[i],i+5,.3,1.2,3)
        if q==1:S.p.add(24,tx,ty,8,3,(10,24),'px',(AG,PINK,GOLD)[i],10,8);S.p.add(6,tx,ty,6,3,(12,22),'st',GOLD,8,8,sz=(2.6,4.6));pluma(S,5,tx,ty-10,4,2)
    if f==26:pluma(S,26,cx,60,6,2,(30,52),30,16);S.p.add(24,cx,60,8,1,(12,24),'px',GOLD,20,10,.05)
    if 24<=f<31:im[ring(cx,60,20+(f-24)*17,5-.6*(f-24))]=GOLD[4]
    if 0<=j<13:
        for z in range(3):
            q=j-z*2
            if q>=0:m=ring(cx,gy+4,24+13*q,5.5-.35*q,.26);im[grow(m)]=GOLD[2];im[m]=(WH,AG[2],GOLD[4])[z]
        if j<7:glint(im,cx,gy-6,[60,84,70,50,32,18,9][j],(GOLD[2],GOLD[4]))
    if j==0:S.p.add(60,cx,gy-4,11,9,(14,34),'px',GOLD,30,4,.3);S.p.add(16,cx,gy-6,9,8,(18,32),'st',GOLD,30,4,.25,(3,5.5));pluma(S,24,cx,50,9,3,(34,54),110,40)
    if f%5==0 and 30<f<126:pluma(S,1,cx,6,2,-1.5,(40,60),130,6)
# ================= RIDER =================
def luna(im,x,y,R,f,off=0,ang=-.52,clip=None):
    """luna roja con crateres; off separa las dos mitades por el corte"""
    n=(-sin(ang),cos(ang));t=(cos(ang),sin(ang))
    for s in(-1,1):
        ox,oy=x+s*(n[0]*off*.55+t[0]*off*.8),y+s*(n[1]*off*.55+t[1]*off*.8);dx,dy=X-ox,Y-oy;r=np.hypot(dx,dy);m=(r<R)
        if off:m&=(dx*n[0]+dy*n[1])*s>0
        elif s<0:continue
        if clip is not None:m&=clip
        v=.86-np.hypot(dx+R*.32,dy+R*.34)/(R*1.75)
        for a,b,q in((-.35,-.1,.22),(.3,.28,.17),(.12,-.48,.13),(-.2,.45,.15),(.55,-.15,.1),(-.62,.2,.09)):
            d=np.hypot(dx-a*R,dy-b*R);v=np.where(d<q*R,v-.2,v);v=np.where((d<q*R)&(np.hypot(dx-a*R-1.5,dy-b*R-1.5)<q*R*.86),v+.07,v)
        grad(im,m,np.clip(v,0,.999),MOON,.7);im[(r<R+1.6)&(r>=R)&(m|(~m if not off else (dx*n[0]+dy*n[1])*s>0))&(clip if clip is not None else True)]=MOON[5]
        if off:q=m&(abs(dx*n[0]+dy*n[1])<2.2);im[q]=WH
def pet(S,n,x,y,v,up,life=(24,44),sx=10,sy=8,sz=(3,5.4)):S.p.add(n,x,y,v,up,life,'pet',CR,sx,sy,.05,sz)
def r_b(im,f,S):   # escenario de tinta: luna, montes, torii, agua (15 cps, 70 cuadros)
    CUT=44;cx,cy=150,64;q=cl(f/7);ed=-20+330*eo(q);HZ=112
    br=ed+16*np.sin(Y*.5+1)+10*np.sin(Y*1.7)+7*((NOI*3).astype(int));qq=np.random.default_rng(8).random((4,W));sm=lambda q,n:np.convolve(np.r_[q,q[:n]],np.ones(n)/n,'same')[:W];top=5+16*abs(sm(qq[0],21)-.5)*2+3*qq[1]*(np.sin(X[0]*.09)>-.2);bot=170-16*abs(sm(qq[2],17)-.5)*2-3*qq[3]*(np.sin(X[0]*.07+1)>-.1)
    M=(X<br)&(Y>top)&(Y<bot);off=0 if f<CUT else 15*eo((f-CUT)/12)
    im[M]=INK[0];sky=M&(Y<HZ);v=.95-np.hypot((X-cx)/1.5,Y-cy)/118;grad(im,sky,np.clip(v,0,.999),INK,1)
    for i in range(5):yy=22+i*15+3*np.sin(X*.05+i*2+f*.05);im[sky&(abs(Y-yy)<1.1)&(np.sin(X*.045+i*1.9-f*.03)>.25)]=INK[4]   # nubes en tinta
    ry=70+40*(1-eo((f-2)/12));luna(im,cx,ry-6,45,f,off,-.52,sky)
    for k,(c,h,fr) in enumerate((((46,12,40),24,.034),((26,8,28),14,.055))):yy=HZ-h*(.55+.45*np.sin(X*fr+k*2.1))-6*abs(np.sin(X*fr*2.3+k));im[sky&(Y>yy)]=c
    # agua con reflejo
    wa=M&(Y>=HZ);v=.34+.12*np.sin(Y*.9+X*.05-f*.25);grad(im,wa,np.clip(v,0,.999),INK,.8);d=Y-HZ;wx=(26+d*.35)*(1+.25*np.sin(Y*1.25-f*.5));rf=wa&(abs(X-cx-2.5*np.sin(Y*.6+f*.4))<wx)&(np.sin(Y*1.5+f*.3)>-.25);im[rf]=MOON[2];im[rf&(abs(X-cx)<wx*.5)]=MOON[3];im[wa&(Y<HZ+1.6)]=MOON[4]
    for i in range(6):yy=HZ+5+i*8;im[wa&(abs(Y-yy)<.7)&(np.sin(X*.09+i*2.3+f*.12)>.72)]=MOON[4]
    # torii y pinos
    for x,s in((42,1),(252,.62)):
        K=(12,4,14);T=lambda P_:[(x+u*s,HZ+6+v*s) for u,v in P_]
        for P_ in([(-20,0),(-17,-52),(-12,-52),(-14,0)],[(20,0),(17,-52),(12,-52),(14,0)],[(-25,-43),(25,-43),(25,-38),(-25,-38)],[(-34,-60),(-18,-55),(18,-55),(34,-60),(32,-51),(-32,-51)],[(-3,-52),(3,-52),(3,-42),(-3,-42)]):pp=pm(T(P_));im[pp&M]=K;im[pp&~sft(pp,-1,1)&M]=MOON[1]
    if off:   # corte que atraviesa todo el escenario
        a=-.52;n=-(X-cx)*sin(a)+(Y-66)*cos(a);w=[15,12,8,5.5,4,3,2.4,2,1.6][min(8,f-CUT)] if f-CUT<16 else 0;c=M&(abs(n)<w);im[grow(c)&M]=CR[3];im[c]=WH if f-CUT<9 else CR[4]
    r2=(X>br-7)&M;im[r2&(NOI<.5)]=INK[2]
    k=cl((f-58)/9);im[NOI<k*1.02]=G;orillas(im,8)
def samurai(im,x,y,s,fx,pose,c=(14,8,18),rim=CR[3]):
    """silueta original: mono de pelo, kimono, faja al viento y katana"""
    T=lambda q:[(x+u*s*fx,y+v*s) for u,v in q];m=cir(*T([(1,-27)])[0],6.6*s)|cir(*T([(-6,-33)])[0],3.6*s)|path(T([(-6,-34),(-12,-37),(-17,-33)]),1.3*s,.6*s)|path(T([(-5,-26),(-9,-21),(-8,-16)]),1.5*s,.7*s)
    if pose==0:   # embestida
        m|=pm(T([(-4,-22),(6,-21),(9,-10),(4,-4),(18,4),(22,10),(14,9),(0,1),(-14,10),(-26,14),(-22,7),(-9,-4)]));m|=path(T([(5,-17),(17,-13)]),2.3*s);h=T([(17,-13)])[0];K=T([(17,-13),(50,-19)]);sash=T([(-5,-10),(-18,-13),(-30,-9),(-42,-14)])
    else:   # envaina, de pie
        m|=pm(T([(-6,-21),(6,-21),(8,-12),(6,-7),(10,8),(12,20),(6,19),(3,22),(-1,18),(-6,22),(-13,19),(-9,6),(-6,-7),(-8,-12)]));m|=path(T([(5,-17),(11,-9),(4,-6)]),2.2*s);K=T([(4,-6),(-24,6)]);sash=T([(-5,-8),(-16,-4),(-24,-8),(-36,-3)])
    m|=path(sash,2.2*s,.8*s);im[grow(m)]=rim;im[m]=c;k=path(K,1.3*s,.7*s);im[grow(k)]=rim;im[k]=WH;e=T([(4,-27)])[0];im[path(T([(2,-27),(7,-28)]),.8)]=CR[3]
CUTS=[(-.62,150,84),(.55,138,92),(-1.15,120,84),(.12,150,104),(-.3,166,76),(1.0,176,88),(-.85,134,96),(.3,150,86)]
def corte(im,x,y,a,L,j,w=9):
    if not 0<=j<11:return
    d=(cos(a)*L,sin(a)*L);hd=eo((j+1)/2.5);tl=cl((j-3)/8)**1.3;A_=(x-d[0]+2*d[0]*tl*.9,y-d[1]+2*d[1]*tl*.9);B_=(x-d[0]+2*d[0]*hd,y-d[1]+2*d[1]*hd);t=taper(A_,B_,w*[.9,1.3,1.1,.9,.72,.56,.44,.34,.26,.2,.14][j]);im[t<1.6]=CR[0];im[t<1.24]=CR[2];im[t<.9]=CR[3];im[t<.66]=CR[4];im[t<.46]=WH
def r_u(im,f,S):   # accion (30 cps, 138 cuadros)
    cx,cy=150,86;C0=34;ST=5;FI=88
    if 4<f<C0-2:   # destello de la hoja al salir
        k=eo((f-5)/18);a=-.12;x0,x1=70,70+168*k;m=pm([(x0,113),(x1,113-(x1-x0)*.12-3),(x1+9*(k<1),113-(x1-x0)*.12),(x1,113-(x1-x0)*.12+3),(x0,118)]);
        if f<C0-6:im[grow(m)]=CR[1];im[m]=STEEL[3];q=m&~sft(m,0,3);im[q]=WH;h=path([(40,121),(68,116)],3.6);im[grow(h)]=CR[0];im[h]=CR[1];im[h&((X+Y).astype(int)%5<2)]=(236,230,236);g=path([(69,107),(70,125)],2.6);im[grow(g)]=GOLD[0];im[g]=GOLD[3]
        glint(im,x1,113-(x1-x0)*.12,20+14*sin(pi*k) if f<C0-6 else 40-9*(f-C0+6),(CR[2],WH))
    sc=cl((f-FI)/3)
    for i,(a,x,y) in enumerate(CUTS):   # 8 cortes de llama con su silueta; la cicatriz sigue ardiendo
        j=f-C0-i*ST;L=118 if abs(a)<.9 else 84;G1=('line',x-cos(a)*L,y-sin(a)*L,x+cos(a)*L,y+sin(a)*L)
        if i%2:G1=(*G1[:1],G1[3],G1[4],G1[1],G1[2])
        if 9<=j and f<FI:tajo(im,G1,8+(f%7),60,CARF,7+(1.5 if f>FI-5 else 0),i+30,.9,1.6,1,0,3)
        elif FI<=f<FI+12:tajo(im,G1,f-FI+7,19,CARF,10,i+30,.25,1.6,1,4,6)
        if i%2:tajo(im,('arc',x-cos(a)*44+sin(a)*10,y-sin(a)*44-cos(a)*10,70,a-1.9,a+1.9,.92),j,21,CARF,31,i+3,.26,1.3,3)
        else:tajo(im,G1,j,20,CARF,27,i+3,.26,1.5,3)
        if 0<=j<6:sx=x+cos(a)*(-96+34*min(j,4)+60*(j>1)) ;sy=y+sin(a)*(-60+36*min(j,4));fxx=1 if i%2==0 else -1;samurai(im,2*x-sx if fxx<0 else sx,min(140,max(44,sy+14)),1,fxx,0)
        if j==1:pet(S,3,x,y,4,1,(20,34),60,24)
    if 74<=f<FI:   # silencio: envaina de espaldas
        samurai(im,150,118,1.35,1,1);k=cl((f-80)/6)
        if f>=83:glint(im,150-22,118+2,(8,20,34,24,12)[min(4,f-83)],(CR[3],WH))
    j=f-FI
    if 0<=j<22:   # tajo gigante
        a=-.52
        for i in range(16):r=random.Random(i);u=r.uniform(-1,1);o=(r.uniform(12,40)+j*3.4)*(1 if i%2 else -1);x,y=cx+u*150*cos(a)-sin(a)*o,cy-20+u*150*sin(a)+cos(a)*o;L=26*(1-j/22);im[line((x-cos(a)*L,y-sin(a)*L),(x+cos(a)*L,y+sin(a)*L),1.2)]=(CR[3],WH,CR[4])[i%3]
    if 0<=j<36:tajo(im,('line',cx-cos(.52)*176,cy-20+sin(.52)*176,cx+cos(.52)*176,cy-20-sin(.52)*176),j,36,CARF,60,77,.2,2,3,44,54,.08)
    if j==1:
        for i in range(5):u=(i-2)/2.2;S.p.add(16,cx+u*120*cos(-.52),cy-20+u*120*sin(-.52),10,3,(14,32),'px',CR,12,8,.2);pet(S,5,cx+u*120*cos(-.52),cy-20+u*120*sin(-.52),7,2,(30,48),16,12,(3.4,6.4))
    if f%3==0 and 8<f<74:S.p.add(1,300,30,2,-1.4,(60,80),'pet',CR,20,50,.02,(3,5.4),(pi*.85,pi*1.05))
    if FI-14<f<FI:pass
def rs(v):   # habilidad: tajo de llama, 3 variantes de 160x160 (30 cps)
    a=(-.55,.6,.03)[v-1]
    def fn(im,f,S):
        cx,cy=80,(74,90,82)[v-1];R=54
        if v==3:tajo(im,('line',cx-72,cy+16,cx+72,cy-16),f,32,CARF,34,43,.28,1.5,3)
        else:tajo(im,('arc',cx-cos(a)*34,cy-sin(a)*34,R,a-2.15*(1 if v==1 else -1),a+2.15*(1 if v==1 else -1),.95),f,32,CARF,40,40+v,.28,1.3,3)
        if f==2:pet(S,4,cx,cy,4,2,(16,26),18,12)
    return fn
class Lat:   # fuego que corre hacia atras
    def __init__(s):s.h=np.zeros((H,W))
    def step(s,f):
        u=np.zeros_like(s.h);u[:,:-3]=s.h[:,3:];wv=np.sin(X*.2+f*.9)+.7*np.sin(Y*.23+X*.08+f*.5);u=np.take_along_axis(u,np.clip((Y+np.round(wv*.9)).astype(int),0,H-1),0);u=(u*2+np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1))/5;u[:,-2:]=0
        n=.5+.25*np.sin(Y*.5+1.3*np.sin((X-f*4)*.13)+f*.3)+.25*np.sin(Y*.27-(X+f*5)*.19);s.h=np.maximum(0,u-(.018+.15*n**1.5))
def r_h(im,f,S,cx,cy):   # tajo de fuego carmesi con llama viva
    if not hasattr(S,'l') or f==0:
        S.l=Lat()
        for q in range(-14,0):r_src(S,q,cx,cy);S.l.step(q)
    r_src(S,f,cx,cy);S.l.step(f);m=S.l.h>.16;im[grow(m)]=CR[0];grad(im,m,np.clip((S.l.h-.1)/.86,0,.999),[CR[1],CR[2],CR[3],FIREP[3],FIREP[4],WH],.35);r_luna(im,f,cx,cy,1)
def r_src(S,f,cx,cy):
    m,d,_=cres(cx-26,cy,33,14+2*sin(f*1.3),-1.35,1.35,1,1.12);S.l.h[m]=np.maximum(S.l.h[m],.78+.22*np.sin(Y[m]*.8+f*1.7))
def r_luna(im,f,cx,cy,k):
    m,d,_=cres(cx-26,cy,35,(12+1.6*sin(f*1.3))*k,-1.4,1.4,1,1.12);im[grow(m)&(X>cx-18)]=CR[1];im[m]=CR[3];im[m&(d<.62)]=FIREP[4];im[m&(d<.42)]=WH
def r_t(im,f,S,cx,cy):S.p.add(1,cx-14,cy,2.4,.2,(8,15),'px',[CR[0],CR[1],CR[2],CR[3],FIREP[4],WH],6,18,0,(2,2),(pi*.8,pi*1.2))
def r_e(im,e,S,cx,cy):
    S.l.step(16+e);h=S.l.h;m=h>.2+.03*e;im[grow(m)]=CR[0];grad(im,m,np.clip((h-.1)/.86,0,.999),[CR[1],CR[2],CR[3],FIREP[3],FIREP[4],WH],.35)
    if e<6:r_luna(im,16+e,cx+e*.6,cy,1-e*.15)
    for a in(-.75,.75):corte(im,cx-2,cy,a,36,e-1,6.5)
    if e<5:glint(im,cx-2,cy,[0,30,24,15,8][e],(CR[2],FIREP[4]))
    if e==1:S.p.add(20,cx-4,cy,7,1.4,(7,16),'px',[CR[0],CR[1],CR[2],CR[3],FIREP[4],WH],3,14,.1)
def mk(id,k,w,h,n,fn,fade,cols):t=time.time();make(id,k,w,h,n,fn,fade,cols);print(id,k,round(time.time()-t),'s',flush=True)
J=dict(ma=lambda:proj('mary',m_h,m_t,m_e),ms=lambda:mk('mary','s',128,208,44,m_s,7,10),mb=lambda:mk('mary','b',288,176,70,m_b,3,10),mu=lambda:mk('mary','u',288,176,140,m_u,8,12),
 ra=lambda:proj('rider',r_h,r_t,r_e),rs=lambda:[mk('rider',f's{v}',160,160,33,rs(v),4,11) for v in(1,2,3)],rb=lambda:mk('rider','b',288,176,70,r_b,3,10),ru=lambda:mk('rider','u',288,176,138,r_u,8,12))
if __name__=='__main__':
    for a in sys.argv[1:]:J[a]()
