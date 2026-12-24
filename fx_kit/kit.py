"""KIT DE EFECTOS "ACABADO PINCEL" - World Pixel Heroes
Reglas: color plano (3-4 tonos) + orilla de color contrario, cuadro de impacto blanco/negro, golpe grande en 2-4 cuadros,
final que se ahueca -> ganchitos -> puntos, y resplandor por escalones (nunca desenfoque).
Cada efecto recibe: im, posicion, tamano, j (cuadro) y una paleta P('fuego') etc. Se combinan entre si."""
import numpy as np,math,random,sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(globals().get('__file__','kit.py'))),'srlib.py')).read())
#              oscuro        base          claro         nucleo        contra(orilla)  humo
PALS=dict(
 fuego =[(150,24,24),(240,84,24),(255,170,36),(255,244,150),(70,226,214),(74,60,70)],
 vacio =[(48,8,92),(112,22,190),(236,70,252),(255,232,255),(90,214,255),(44,36,66)],
 rayo  =[(196,92,0),(255,150,10),(255,214,60),(255,255,236),(120,120,255),(80,74,84)],
 hielo =[(24,52,150),(40,124,232),(90,220,255),(240,254,255),(196,120,255),(96,120,160)],
 agua  =[(14,56,130),(24,120,206),(60,214,222),(226,255,250),(130,140,255),(84,120,150)],
 sangre=[(84,4,30),(196,18,46),(255,74,74),(255,226,210),(255,150,40),(70,44,56)],
 luz   =[(190,100,16),(250,176,40),(255,226,110),(255,255,240),(110,226,240),(150,130,120)],
 hoja  =[(16,72,44),(40,146,62),(140,222,84),(240,255,200),(255,214,80),(90,104,84)],
 rosa  =[(130,20,86),(226,52,132),(255,130,180),(255,236,244),(150,120,255),(120,90,112)])
P=lambda n:PALS[n]
NEG=(18,6,24)
_T=np.random.default_rng(11).random((64,64))
def ruido(x,y,sd=0):
    x=x+sd*7.31;y=y+sd*3.77;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v);g=lambda a,b:_T[(yi+b)%64,(xi+a)%64]
    return (g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v
fbm=lambda x,y,sd=0:.64*ruido(x,y,sd)+.36*ruido(x*2.1,y*2.1,sd+5)
def suave(pts,n=10):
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
def pinta(im,m,col,orilla=None):
    if orilla is not None:im[grow(m)]=orilla
    im[m]=col
def estrella(im,x,y,s,col=WH,orilla=None,equis=0):
    x,y=int(round(x)),int(round(y));m=np.zeros((H,W),bool);s=int(s)
    if s<1:disc(im,x,y,1,col);return
    dx,dy=abs(X-x),abs(Y-y)
    m=((dx==dy)&(dx<=s*.6)) if equis else ((dx*2.6+dy<=s)|(dy*2.6+dx<=s)|((dx+dy)<=max(1,s*.4)));pinta(im,m,col,orilla)
def rayo_pts(a,b,n,amp,sd,filo=.30):
    """zigzag irregular con esquinas apenas redondeadas"""
    q=random.Random(sd);dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)+.01;s=q.choice((-1,1));c=[0]
    for i in range(1,n):c.append(c[-1]+q.uniform(.35,1.5))
    c=[z/(c[-1]+q.uniform(.4,1)) for z in c];o=[a]
    for i in range(1,n):
        if q.random()<.78:s=-s
        d=s*amp*q.uniform(.15,1.15);o.append((a[0]+dx*c[i]-dy/L*d,a[1]+dy*c[i]+dx/L*d))
    o.append(b);g=[o[0]]
    for u,v,w in zip(o,o[1:],o[2:]):g+=[(v[0]+(u[0]-v[0])*filo*.5,v[1]+(u[1]-v[1])*filo*.5),(v[0]+(w[0]-v[0])*filo*.5,v[1]+(w[1]-v[1])*filo*.5)]
    g.append(o[-1]);R_=[]
    for u,v in zip(g,g[1:]):
        m=max(1,int(math.hypot(v[0]-u[0],v[1]-u[1])*1.3))
        R_+=[(u[0]+(v[0]-u[0])*k/m,u[1]+(v[1]-u[1])*k/m) for k in range(m)]
    return R_+[b]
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
def trueno(im,a,b,j,p,w=4,amp=18,sd=0,T=16,corto=False):
    """trueno a pluma: hilo -> cuerpo de dos hebras -> destello blanco -> VACIO -> vuelve mas grande con otra forma -> ganchitos -> puntos"""
    if corto:j=(0,1,4,7,8,9,11,14)[int(j)] if 0<=j<8 else -1
    if not 0<=j<16 or j in(5,6,10,13):return
    j=int(j);L=math.hypot(b[0]-a[0],b[1]-a[1]);v=sd*11
    M=np.zeros((H,W),bool);col,ori=p[2],p[1]
    if j==0:M|=tinta(trazo(a,b,amp*.55,v,34,0),w*.55,.30)
    elif j==1:M|=tinta(trazo(a,b,amp*.75,v+1),w*1.1,.46)|tinta(trazo(a,b,amp*.95,v+2,20),w*.42,.35)
    elif j in(2,3):M|=tinta(trazo(a,b,amp*1.2,v+3,30),w*.95,.18,0 if j==2 else .20)|tinta(trazo(a,b,amp*.8,v+4,20),w*.45,.34,0 if j==2 else .36)
    elif j==4:M|=tinta(trazo(a,b,amp*.5,v+5,30),w*1.35,.66)|tinta(trazo(a,b,amp*.85,v+6,20),w*.5,.4);col=WH
    else:
        co={7:0,8:.22,9:.42,11:.60,12:.74,14:.86,15:.94}[j];M|=tinta(trazo(a,b,amp*1.5,v+7,26),w*.95,.17,co)
        if L>60:c0=(a[0]+(b[0]-a[0])*.62,a[1]+(b[1]-a[1])*.62);M|=tinta(trazo(c0,(b[0]+amp*(.9 if sd%2 else -.9),b[1]),amp*.7,v+8,18),w*.7,.2,co)
        if j>=9:col,ori=p[1],None
        if j>=14:col=p[0]
    pinta(im,M,col,ori)
def chispazo(im,x,y,j,p,s=12,sd=0,n=4):
    """version chiquita: rayitos sueltos alrededor de un punto (golpes, auras, manos)"""
    q=random.Random(sd);g=q.random()*TAU
    for i in range(n):
        an=g+i*TAU/n+q.uniform(-.4,.4);t=j-(i%3);l=s*q.uniform(1.0,1.9);trueno(im,(x+cos(an)*s*.45,y+sin(an)*s*.45),(x+cos(an+.35)*l*1.25,y+sin(an+.35)*l),t,p,1.9,s*.34,sd*3+i,8,True) if t>=0 else None
def zap(im,a,b,sd,amp=9,p=None,th=0):
    """rayo vivo de un cuadro (lo llaman las ultis con semilla que cambia): misma pluma, forma distinta cada vez"""
    p=p or ELEC;L=math.hypot(b[0]-a[0],b[1]-a[1]);w=(4.3 if L>70 else 3.2) if th else 2.7 if L>70 else 1.9;amp=max(3.2,min(amp*.95,L*.30));v=int(sd)*7+int(a[0]+b[1]);e=int(sd)%3
    if th:M=tinta(trazo(a,b,amp*.8,v,28),w,.42)|tinta(trazo(a,b,amp,v+1,20),w*.42,.36)
    else:M=tinta(trazo(a,b,amp,v,24 if L>50 else 12),w,.24,(0,0,.14)[e])
    pinta(im,M,WH if th and e!=1 else p[3],p[1])
def arco(im,a,b,j,p,amp=9,w=2.2,sd=0,T=6):
    """rayito suelto que nace, brilla y se parte"""
    k=(0,1,4,7,8,9)
    if 0<=j<T:trueno(im,a,b,k[min(5,int(j*6/T))],p,w*1.25,amp,sd)
# ---------------------------------------------------------------- efectos
def cometa(im,cx,cy,R,f,p,nucleo='luz',aro=True,sd=0,largo=1):
    """bola que vuela a la derecha: cuerpo plano que se deshilacha hacia atras, orilla de color contrario y aro que la recorre"""
    u=(cx-X)/R;v=(Y-cy)/R;fl=f*.30
    def cuerpo(l,ex,s,am):
        fr_=1.2*ex;h=np.where(u<0,1.2*np.sqrt(np.clip(1-(u/fr_)**2,0,1)),1.2*np.clip(1-u/(l*largo),0,1)**.55);am=am*np.clip(.22+u*.42,.12,1.15)
        return np.where((u<-fr_)|(u>l*largo),-1,h*ex-abs(v)+(fbm(u*.95-fl*1.5,v*1.75+s,s)-.5)*2.3*am-np.clip(u-1.4,0,9)*.06)
    d=cuerpo(4.6,1.0,sd+3,.95);im[d>.02]=p[0]
    if aro:
        k=((f+sd*3)%16)/9
        if k<1:ax=cx+R*(1.25-2.9*k);rr=R*(.55+1.15*math.sin(math.pi*min(1,k*.9+.12)));e=np.hypot((X-ax)/(rr*.30),(Y-cy)/rr);w=.16*math.sin(math.pi*min(1,k+.08))+.03;A_=(e<1)&(e>1-w*2.2)&(X>ax);im[A_]=p[4]
    d=cuerpo(3.5,1.0,sd,.85);m=d>.06;im[m]=p[1];im[m&(d<.20)&(u<-.05)]=p[4];d2=cuerpo(2.6,.86,sd+7,.95);im[m&(d2>.22)]=p[2];d3=cuerpo(1.9,.66,sd+9,.8);im[m&(d3>.22)]=p[3]
    if nucleo=='oscuro':
        b=cir(cx,cy,R*.72);im[grow(b)]=p[0];im[b]=NEG;im[b&~cir(cx+R*.16,cy-R*.14,R*.72)]=p[0];q=random.Random(sd)
        for i in range(4):a=q.random()*TAU;poly3(im,[(-.16,-.1),(.12,-.18),(.18,.1),(-.08,.16)],[p[0]]*3+[tuple(int(c*.6+30) for c in p[0])]*3,1,a,R,cx+cos(a)*R*.3,cy+sin(a)*R*.3)
        im[b&cir(cx+R*.3,cy-R*.34,R*.14)]=p[3]
    else:
        b=(np.hypot(X-cx-R*.10,Y-cy)<R*.80)&(fbm(u*1.3-fl*1.2,v*2.4,sd+4)>np.clip(u*.75+.02,0,1));im[b]=p[0];b2=b&(np.hypot(X-cx-R*.22,Y-cy)<R*.62);im[b2]=NEG
        for i in range(4):a=i*1.7+f*.35;im[cir(cx+R*.34+cos(a)*R*.15,cy+sin(a)*R*.24,R*(.19+.05*sin(f*.9+i*2)))]=WH
    if aro and k<1:A_=(e<1)&(e>1-w*2.2)&(X<=ax);im[A_]=WH if k<.5 else p[4]
    q=random.Random(sd+1)
    for i in range(12):   # pedazos que se quedan
        o=q.random();k_=(f*.055+o)%1;x=cx-R*(1.3+k_*3.6*largo);y=cy+R*q.uniform(-.95,.95)*(1+.2*k_);s=R*.17*(1-k_)*q.uniform(.6,1.4);m=np.hypot((X-x)/1.7,Y-y)<s;im[m]=p[(2,1,0)[min(2,int(k_*3))]]
def rayo(im,a,b,j,p,amp=13,w=4.5,sd=0,T=16):
    """trueno grande con destello en el piso"""
    if not 0<=j<T:return
    trueno(im,a,b,j,p,w*1.15,amp*1.75,sd)
    if j in(1,4):m=np.hypot((X-b[0])/5,Y-b[1])<w*(.42 if j==1 else .6);im[grow(m)]=p[1];im[m]=p[2] if j==1 else WH
def pincel(im,cx,cy,R,a0,a1,j,T,p,w=16,hebras=6,sq=1,sd=0,inn=3,blanco=True):
    """brochazo curvo de varias hebras; cada una llega y se acaba distinto"""
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T;pr=eo((j+1)/inn);sa=cl((k-.28)/.72);sp=a1-a0;r=np.hypot(X-cx,(Y-cy)/sq);a=np.arctan2((Y-cy)/sq,X-cx);s=((a-a0)%TAU if sp>0 else (a0-a)%TAU)/abs(sp)
    H_=[]
    for i in range(hebras):H_.append((i,q.uniform(0,.16),q.uniform(.82,1.0),q.uniform(.55,1.25),q.uniform(0,.25)))
    for ps in(0,1):
        for i,t0,t1,g,dl in H_:
            u=i/(hebras-1);rc=R*(1+.10*eo(k))-w*u;e=cl((sa-dl)/(1-dl));lo=t0+(t1-t0)*e*.96;hi=t1*pr
            if hi-lo<.02:continue
            z=np.clip((s-lo)/(hi-lo),0,1);h=w/hebras*1.15*g*np.sin(np.pi*z**.62)**.75*(1-.35*e);h=np.where((s<lo)|(s>hi),0,h);h=h*(1+.35*np.sin(s*19+i*2.3))*np.where(e>.35,np.clip(np.sin(s*abs(sp)*4.2+i*1.7)+1.15-1.5*e,0,1),1);m=abs(r-rc)<h
            if ps==0:im[grow(m)]=p[4] if i==0 else p[0]
            else:im[m]=(WH if blanco and i==1 and k<.45 else p[2] if i%3==0 else p[1] if i%3==1 else p[2] if k<.3 else p[0])
def impacto(im,cx,cy,R,j,p,sd=0,T=22):
    """golpe: silueta blanca, negativo, corona de garras que se abre y hebras que suben"""
    if not 0<=j<T:return
    q=random.Random(sd);r=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx)
    if j<2:
        n=11;pts=[]
        for i in range(n*2):an=i*math.pi/n+.1*sin(i*3+sd);l=R*(q.uniform(.85,1.5) if i%2==0 else q.uniform(.34,.5));pts.append((cx+cos(an)*l,cy+sin(an)*l))
        m=pm(pts);pinta(im,m,WH if j==0 else NEG,p[2]);
        for i in range(4):an=q.random()*TAU;estrella(im,cx+cos(an)*R*1.35,cy+sin(an)*R*1.2,9,WH if j==0 else NEG,p[2])
        return
    k=(j-2)/(T-2)
    if k<.55:   # garras
        g=.60+.72*eo(k*2.2);kk=k/.55;n=q.choice((6,7));C=sorted((i+q.uniform(-.28,.28))*TAU/n for i in range(n));aa=a+sd-(r/R-.6)*.75;sp=np.zeros((H,W))
        for c in C:
            wd=q.uniform(.30,.62);al=q.uniform(.55,1.15);d_=np.abs((aa-c+pi)%TAU-pi)/wd;sp=np.maximum(sp,al*np.clip(1-d_,0,1)**1.25)
        ou=R*g*(.80+.75*sp);inn=R*g*(.22+.98*kk**.9)*(1+.55*kk*(fbm(np.cos(a)*2.4+3,np.sin(a)*2.4+3,sd)-.45));m=(r<ou)&(r>inn);im[grow(m)]=p[4] if kk<.45 else p[0];im[m]=p[1];im[m&(ou-r<(ou-inn)*.62)&(sp>.16)]=p[2]
        if kk<.35:im[m&(r<inn+(ou-inn)*.22)]=p[3]
    for i in range(4):   # hebras que giran y suben
        s0=i*TAU/4+sd;t=j-2-i*1.1;pincel(im,cx+3*sin(i*2),cy-14*k*(i+1)/3,R*(.5+.17*i),s0,s0+2.5*(1 if i%2 else -1),t,14,[p[0],p[2],p[2],p[3],p[1],p[5]] if i%2 else [p[0],p[4],p[4],p[3],p[0],p[5]],7,3,.8,sd+i,2,False) if t>=0 else 0
    for i in range(9):
        an=q.random()*TAU;d=R*(.5+1.25*eo(k*1.3)*q.uniform(.6,1.1));s=q.uniform(4,10)*max(0,1-k*1.1);x,y=cx+cos(an)*d,cy+sin(an)*d-6*k;(estrella(im,x,y,s,WH if i%2 else p[3],p[2],(j//3+i)%2 and s<5) if s>=1 else None)
    for i in range(14):an=q.random()*TAU;d=R*(.6+1.5*eo(k)*q.uniform(.5,1.1));(disc(im,cx+cos(an)*d,cy+sin(an)*d+20*k*k,2 if k<.5 else 1,p[1+i%2]) if k<q.uniform(.5,1) else None)
def corona(im,cx,cy,R,j,p,sq=.42,alto=1,sd=0,T=22):
    """anillo de llamas: picos naranjas atras, claros adelante; se sueltan y quedan gotas"""
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T;g=eo((j+1.6)/4);R=R*g;al=R*.95*alto*(1.1 if j<2 else 1)*(1-.25*k);sub=max(0,k-.2);base=lambda an,o=0:(cx+cos(an)*(R+o),cy+sin(an)*(R+o)*sq)
    fuego=[(i*TAU/26+q.uniform(-.09,.09),q.uniform(.25,1)*(1.5 if i%4==0 else .8),q.uniform(.5,1.1)) for i in range(26)]
    a=np.arctan2((Y-cy)/sq,X-cx);r=np.hypot(X-cx,(Y-cy)/sq);lump=(fbm(np.cos(a)*4+9+j*.25,np.sin(a)*4+9,sd)-.42)
    if j<4:   # estallido blanco del piso
        rr=R*(.30+.2*j);m=(r<R*1.05)&(r>rr)&(fbm(np.cos(a)*3.2+5,r/R*3-j*.5,sd+2)>.30+.13*j);im[m]=WH if j<2 else p[3]
    for lado in(-1,1):
        th=R*(.10 if j<5 else .055)*(1-.55*k)
        m=(abs(r-R)<th+R*.16*np.clip(lump,0,1)*(1.4-k))&((Y-cy)*lado>=0)&(NOI<1.25-k*1.0 if k>.55 else True);im[grow(m)]=p[1] if lado<0 else p[4] if j<8 else p[1];im[m]=p[2] if j<9 else p[1]
        for an,h,wd in fuego:
            if sin(an)*lado<0:continue
            x,y=base(an);h_=al*h*(.75+.25*sin(j*1.9+an*5));u=cl(sub*2.1*(1.2-h*.35));y1=y-h_;y0=y-h_*u*1.05;w_=R*.13*wd*(1-u)**.8
            if u>=1 or w_<.6:disc(im,x,y1-10*(k-.4),1 if k<.8 else 0,p[2]);continue
            le=sin(j*.8+an*3)*w_*.8
            if u<.05:P_=[(x-w_*1.5,y0+2),(x-w_*.55,y0-(y0-y1)*.32),(x+le,y1),(x+w_*.55,y0-(y0-y1)*.32),(x+w_*1.5,y0+2)]
            else:P_=[(x,y0),(x-w_*.7,y0-(y0-y1)*.35),(x+le,y1-4*u),(x+w_*.7,y0-(y0-y1)*.35)]
            m=pm(P_);im[m]=p[1] if lado<0 else p[2]
            if lado>0 and u<.4 and w_>3:im[pm([(px*.5+x*.5,py*.55+(y0+1)*.45) for px,py in P_])]=p[3]
    if j>=3 and k<.8:m=(abs(r-R*.84)<max(.9,R*.02))&(NOI<1.5-k*1.4);im[m]=WH if k<.4 else p[2]
def burbujas(im,cx,cy,R,j,p,sd=0,T=24,n=11,columna=False):
    """explosion de bolas: nacen blancas, se hacen fuego, luego humo hueco que queda en ganchitos"""
    if not 0<=j<T:return
    q=random.Random(sd);B=[]
    for i in range(n):an=q.random()*TAU;d=q.uniform(.1,.95)**.7;B.append((cos(an)*d,sin(an)*d*.78,q.uniform(.32,.6)*(1.15-.35*d),q.uniform(0,2.6),q.uniform(-.3,.3)))
    B.sort(key=lambda b:b[1])
    if j<2:   # picos blancos
        pts=[(cx+cos(i*math.pi/10)*R*(1.75 if i%2 else .75)*q.uniform(.7,1.1),cy+sin(i*math.pi/10)*R*(1.6 if i%2 else .7)*q.uniform(.7,1.1)) for i in range(20)];pinta(im,pm(pts),WH if j==0 else p[3],p[2])
    for bx,by,rr,dl,vx in B:
        t=j-dl
        if t<0:continue
        k=t/(T-dl);g=eo((t+1)/4.5);x=cx+bx*R*(.35+.75*g)+vx*R*k*.6;y=cy+by*R*(.35+.75*g)-R*.55*k*k;r_=R*rr*(.45+.75*g)*(1-.12*k)
        C=(WH,p[3],p[2],p[1]) if k<.10 else (p[3],p[2],p[1],p[0]) if k<.27 else (p[2],p[1],p[0],p[5]) if k<.42 else (p[1],p[5],p[5],tuple(int(c*.62) for c in p[5]))
        m=cir(x,y,r_);h=cl((k-.36)/.5)
        if h>0:m&=~cir(x+r_*.22*sin(rr*40),y+r_*(.34-.2*h),r_*(1.04*h**.7));m&=(fbm(X/r_*.9+bx*9,Y/r_*.9,sd)<1.18-h*.62)
        im[grow(m)&~m]=C[3] if k<.6 else p[5]
        im[m]=C[2];im[m&cir(x-r_*.13,y-r_*.15,r_*.80)]=C[1];im[m&cir(x-r_*.25,y-r_*.29,r_*.46)]=C[0]
    for i in range(12):
        an=q.uniform(math.pi*1.05,math.pi*1.95);v=q.uniform(.9,2.2)*R;k=j/T;x=cx+cos(an)*v*eo(k*1.6);y=cy+sin(an)*v*eo(k*1.6)+R*1.7*k*k
        if 1<j and k<q.uniform(.45,.9):di=math.atan2(-sin(an)*-1+k*2,cos(an));im[line((x,y),(x-cos(an)*5*(1-k),y-sin(an)*5*(1-k)),.9)]=p[3] if i%3==0 else p[2]
def dominio(im,cx,cy,R,f,p,sq=.55,g=1,sd=0):
    """circulo de poder que se repite: dos anillos, chispas que suben y arcos que lo recorren"""
    a=np.arctan2((Y-cy)/sq,X-cx);r=np.hypot(X-cx,(Y-cy)/sq);Rg=R*g
    im[(r<Rg)&(BAY<.16+.10*np.clip((Y-cy)/(R*sq),-1,1))]=p[0]
    for rr,w,c0,c1,s in((1,2.0,p[2],p[3],1),(.72,1.5,p[1],p[2],-1)):
        m=abs(r-Rg*rr)<w/np.sqrt(np.cos(a)**2+(np.sin(a)*1.0)**2/sq*.8+.2);im[grow(m)]=p[1] if rr==1 else p[0];im[m]=c0;im[m&(np.cos(a*2-f*.18*s)>.45)]=c1
    for i in range(8):an=i*TAU/8+f*.045;x,y=cx+cos(an)*Rg*.86,cy+sin(an)*Rg*.86*sq;(estrella(im,x,y,5+2*sin(f*.5+i),p[3],p[1]) if i%2==0 else pinta(im,np.abs(X-x)/3+np.abs(Y-y)/2<1,p[2],p[0]))
    q=random.Random(sd)
    for i in range(14):   # chispas que suben con cola
        an=q.random()*TAU;d=q.uniform(.2,1)*Rg;k=((f*q.uniform(.02,.04)+q.random())%1);x,y=cx+cos(an)*d,cy+sin(an)*d*sq-R*.95*k;l=3+9*sin(math.pi*k)
        if g>.7:m=(abs(X-x)<.7)&(Y>y)&(Y<y+l);im[m]=p[4];im[m&(Y<y+l*.45)]=p[3]
    for z in range(3):   # arcos que corren por el anillo
        t=(f+z*9)%26
        if t<6 and g>.8:an=(f//26*1.7+z*2.2)%TAU+t*.12;arco(im,(cx+cos(an)*Rg*.74,cy+sin(an)*Rg*.74*sq),(cx+cos(an+.55)*Rg,cy+sin(an+.55)*Rg*sq),t,p,7,1.9,z*5+f//26,6)
def vortice(im,cx,cy,R,f,p,sq=1,g=1,brazos=3,hoyo=True,sd=0,L=40,tam=1):
    """remolino vivo: brazos lentos afuera, disco rapido adentro y centro que late. Loop de L cuadros.
    hoyo=True traga (tiras que caen al hoyo). hoyo=False es corazon de fuego que avienta lenguas y brasas"""
    if g<.05:return
    R=R*g;dx,dy=X-cx,(Y-cy)/sq;r=np.hypot(dx,dy)/R;a=np.arctan2(dy,dx);l=np.log(np.maximum(r,.03));ph=(f/L)%1;w=TAU*ph;z=1 if hoyo else -1;pu=(ph*2)%1;la=(cl(pu/.12) if pu<.12 else (1-(pu-.12)/.88)**2.2)
    def fl(sx,e,v,s):
        """ruido que corre hacia adentro (o afuera) sin brincos"""
        o=0;k=0
        for h in(0,.5):t=(ph*2+h)%1;q=1-abs(2*t-1);o=o+q*fbm(np.cos(sx)*e+7+h*9,np.sin(sx)*e+7+l*2.2+z*t*v,sd+s+h*4);k+=q
        return o/k
    sx=a+l*1.35-w;v=.54*(.5+.5*np.sin(sx*brazos+.35*sin(w*2)))+.68*fl(sx,2.3,1.5,0)-np.clip(r-.42,0,2)**1.25*.95-.06
    si=a+l*2.3-3*w;vi=.50*(.5+.5*np.sin(si*2))+.62*fl(si,1.7,2.4,9)+.03;k=np.clip((.48+.12*tam-r+.16*(fl(sx,2,1,3)-.5))/.16,0,1);v=v*(1-k)+vi*k
    m=r<1.25
    for u,c in((.10,p[0]),(.26,p[1]),(.44,p[2]),(.62,p[3])):im[m&(v>u)]=c
    im[m&(v>.10)&(v<.15)&(r>.75)]=p[4]
    q=random.Random(sd+5);n=9 if hoyo else 11
    for i in range(n):
        t=(ph*(1 if hoyo else 2)+(i*.618)%1)%1;a0=TAU*i/n+q.uniform(-.3,.3);e=q.uniform(.6,1.3)
        if hoyo:
            P_=lambda t:(lambda rr,an:(cx+cos(an)*rr*R,cy+sin(an)*rr*R*sq))(1.02-.80*t**1.5,a0+1.2*t+5.2*t**2.6)
            b=[P_(max(0,t-.17*(1-u/70))) for u in range(71)];M=cinta_m(b,lambda u,t=t,e=e:R*.045*e*(u**.8)*(1-.5*t)*min(1,t*6)+.3);M&=r>.2*tam;im[grow(M)]=p[0];im[M]=WH if i%3 else p[4]
        else:
            o=.24+.98*eo(t);an=a0+2.6*t;x,y=cx+cos(an)*o*R,cy+sin(an)*o*R*sq;b=[(cx+cos(an-.42*u/60)*(o-.22*u/60*(1-t*.6))*R,cy+sin(an-.42*u/60)*(o-.22*u/60*(1-t*.6))*R*sq) for u in range(61)]
            M=cinta_m(b,lambda u,t=t,e=e:R*.055*e*(1-t)**.8*(1-u*.8)+.25);im[grow(M)]=p[1] if t<.7 else p[0];im[M]=WH if t<.35 else p[3] if t<.7 else p[2]
    lu=lambda vel,e,s:fbm(np.cos(a-vel*w)*e+9,np.sin(a-vel*w)*e+9,sd+s)-.5
    if hoyo:
        t=pu;rr=.80-.52*t**1.4;M=(np.abs(r-rr*(1+.10*lu(2,1.6,3)))<.020*(1-t*.3))&(lu(1,2.4,13)>-.10+.16*t);im[M]=p[4] if t<.5 else WH
        for i in range(5):
            t=(f+i*8)%20;an=i*TAU/5+w
            if t<7:arco(im,(cx+cos(an)*R*.28,cy+sin(an)*R*.28*sq),(cx+cos(an+.5)*R*.8,cy+sin(an+.5)*R*.72*sq),t,[p[0],p[4],p[4],WH,p[4],p[5]],9,1.7,i*3,7)
        h=.235*tam*(1+.17*la)*(1+.30*lu(2,1.2,17));me=.5+.5*np.cos(a-3*w);gr=.018+.085*me**2.2
        im[r<h+gr+.030]=p[4];im[r<h+gr]=WH;im[(r<h+gr*.45)&(me<.80)]=p[2];M=r<h;im[M]=NEG
        c=np.sin((a+l*2.6-4*w)*2)+.9*(fl(a+l*2.6-4*w,1.4,2,21)-.5)*2;im[M&(c>.35)&(r>h*.28)]=_mz(NEG,p[0],.6);im[M&(c>.95)&(r>h*.50)]=p[0]
    else:
        h=.23*(1+.24*la)*(1+.55*lu(3,1.5,17))*(1+.13*np.cos(3*(a+l*.9-4*w)));n1=np.sin((a+l*2.3-3*w)*3)*.035;im[r<h+.07+n1]=p[3];im[(r<h*.98)&(r>=h*.90)&(np.cos(a-3*w)>.1)]=p[2];im[r<h*.90]=WH
        c=np.sin((a+l*2.2-4*w)*2);im[(r<h*1.15)&(r>.045)&(c>.50)]=p[3];im[(r<h*1.05)&(r>.06)&(c>.80)]=p[2]
def tajo_rayo(im,Ge,j,T,p,w=30,sd=0):
    """tajo de llama con rayitos que se enredan"""
    tajo(im,Ge,j,T,[p[0],p[1],p[2],tuple(int(a*.45+b*.55) for a,b in zip(p[2],p[3])),p[3]],w,sd,.34,1.2,3)
    _,cx,cy,R,a0,a1,sq=Ge;q=random.Random(sd);pr=eo((j+1)/3)
    for z in range(3):
        n=9;pts=[]
        for i in range(n):t=i/(n-1);an=a0+(a1-a0)*t*pr;o=(q.uniform(6,14))*(1 if i%2 else -1)*(1+.4*sin(j*1.2+i+z));rr=R-w*.45+o;pts.append((cx+cos(an)*rr,cy+sin(an)*rr*sq))
        t=j-1-z*3
        if 0<=t<11:k=t/11;pinta(im,cinta_m(suave(pts,9),2.0,.08+.5*k,min(1,.55+k),max(0,k-.3)*1.2,z+sd),WH if t<4 else p[4],p[4] if t<4 else None)
_nb=lambda:np.kron(np.random.default_rng(5).random((H//3+1,W//3+1)),np.ones((3,3)))[:H,:W]
def _mz(a,b,k):return tuple(int(a[z]*(1-k)+b[z]*k) for z in(0,1,2))
def charco(im,cx,y,rx,p,f=0,L=40,sq=.13,sd=0):
    """mancha de luz en el piso, 3 anillos con orilla viva y motas (loop de L cuadros)"""
    w=TAU*f/L;yy=np.round((Y-y)/2)*2;d=np.sqrt(((X-cx)/rx)**2+(yy/(rx*sq))**2);z=fbm(yy*.35+cos(w)*.7+9,np.sign(X-cx)*3+sin(w)*.7+9,sd)-.5
    d=d+z*.22
    for r,c in((1,p[0]),(.76,p[1]),(.52,p[2])):im[d<r]=c
    im[(d<.5)&(fbm(X*.16+cos(w)*.8+9,Y*.55+sin(w)*.8+9,sd+2)>.56)]=p[3]
def eclipse(im,cx,cy,R,f,p,suelo=None,g=1,sd=0,L=40,n=11):
    """astro negro con luz liquida: los globos se inflan, se ahuecan, quedan en ganchito y se sueltan. Loop de L cuadros"""
    if suelo is not None:charco(im,cx,suelo,R*2.1*min(1,g),p,f,L,sd=sd)
    R=R*g
    if R<3:return
    q=random.Random(sd+3);w=TAU*f/L;dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);ca,sa=np.cos(a),np.sin(a);ph=f/L
    nz=lambda e,am,s:fbm(ca*e+cos(w)*am+9,sa*e+sin(w)*am+9,sd+s)
    if suelo is not None:
        for i in range(5):
            x=cx+R*(-.72+1.44*(i+q.uniform(.2,.8))/5);t=(ph*2+q.random())%1;y0=cy+math.sqrt(max(0,R*R*1.1-(x-cx)**2));h=suelo-y0;hd=y0+h*cl(t/.45)**1.7;tl=y0+h*cl((t-.42)/.4)**1.5;e=1+(i%2)
            if t<.84:im[(X>=int(x))&(X<int(x)+e)&(Y>=tl)&(Y<hd)]=p[2] if i%3 else p[3];im[cir(x+e/2,min(hd,suelo-1),1.9)]=p[3]
            if .45<t<.75:im[(abs(Y-suelo+1)<1)&(abs(abs(X-x)-(t-.45)*34)<2.2)]=p[3]
    M=r<R*(1.13+.55*np.clip(nz(2.1,.55,1)-.30,0,1)+1.5*np.clip(fbm(ca*4.6+cos(w)*.7+9+r/R*.5,sa*4.6+sin(w)*.7+9-r/R*.5,sd+21)-.60,0,1));D=np.zeros((H,W),bool)
    for i in range(n):
        t=(ph+(i*.618)%1)%1;b=TAU*i/n+q.uniform(-.25,.25)-.35*t*cos(TAU*i/n);s=R*q.choice((.2,.27,.34,.42,.5))*eo(t/.3)*(1-.25*cl((t-.6)/.4));o=R*(.98+.50*t);x,y=cx+cos(b)*o,cy+sin(b)*o-R*.12*t;m=cir(x,y,s)
        if t>.36:
            k=cl((t-.36)/.34);m&=~cir(x+cos(b+.6)*s*.22,y+sin(b+.6)*s*.22,s*(.25+.78*k))
        if t>.62:
            k=cl((t-.62)/.36);aa=(np.arctan2(Y-y,X-x)-b-2.2+pi)%TAU-pi;m&=np.abs(aa)<pi*(1.02-k*.95)
            D|=m;continue
        M|=m
    for i in range(15):
        t=(ph*2+(i*.382)%1)%1;b=TAU*i/15+q.uniform(-.3,.3)+(.25 if i%2 else -.25)*t;o=R*(1.28+.62*t);x,y=cx+cos(b)*o,cy+sin(b)*o-R*.1*t;l=R*q.choice((.10,.16,.24,.34))*(1-t*.7);z=1 if i%2 else -1
        if t<.93:D|=cinta_m([(x+cos(b+z*u/7*2.4)*l,y+sin(b+z*u/7*2.4)*l) for u in range(8)],lambda u,t=t:1.5*(1-t)**1.5*(1-u*.8)+.45)
    im[D]=p[2];im[D&(r<R*1.42)]=p[3];im[M]=p[3];im[M&(r<R*(1.06+.50*np.clip(nz(1.8,.6,4)-.30,0,1)))]=p[2];im[M&(r<R*(1.04+.34*np.clip(nz(1.5,.5,7)-.28,0,1)))]=p[1];im[r<R*1.045]=p[0]
    c=r<R*.985;im[c]=NEG;v=fbm(dx/R*2.6+cos(w)*.35+9,dy/R*2.6+sin(w)*.35+9,sd+8);im[c&(v>.60)&(r>R*.35)]=_mz(NEG,p[0],.34);im[c&(r>R*.90)&(nz(1.7,.5,11)>.52)]=_mz(NEG,p[4],.42)
    b=-.85;k=.5+.5*sin(w*2);estrella(im,cx+cos(b)*R,cy+sin(b)*R,R*(.22+.20*k),WH,p[2]);estrella(im,cx+cos(b+.5)*R*1.02,cy+sin(b+.5)*R*1.02,R*.13*(1-k)+1,WH)
def _ala(x,y,S,s,o,n,sd,j):
    """plumas de un ala: (curva, ancho, u, fila). o=que tan abierta 0..1"""
    q=random.Random(sd);F=[];A=lambda u:(x+s*S*(.05+.30*u),y-S*(.02+.27*math.sin(u*pi*.62))*(.25+.75*o)+S*.16*(1-o)*u)
    for fila,(m,le,wd) in enumerate(((n,1,.052),(n-2,.52,.046),(n-3,.27,.036))):
        for i in range(m-1,-1,-1):
            u=i/(m-1);a=math.radians((-62+94*u**.92)*o+(74+14*u)*(1-o)+q.uniform(-2.5,2.5)+2.6*sin(j*.17-u*1.8-fila*.5)*min(1,o));l=S*le*(.98-.50*u+.10*math.sin(u*pi))*(.42+.58*o)*q.uniform(.95,1.05);bx,by=A(1-u*.92);v=[]
            for z in range(23):
                t=z/22;v.append((bx+s*(cos(a)*l*t-S*.02*fila),by+sin(a)*l*t+l*(.20-.10*u)*t*t-l*.10*math.sin(t*pi)))
            F.append((v,S*wd*(1.12-.35*u),u,fila))
    return F
def alas(im,x,y,S,j,p,T=70,n=9,sd=0,lejos=.70,cae=16):
    """alas que nacen de un boton blanco, estallan en astillas y dejan plumas; al final cada pluma se suelta y se deshace.
    x,y=espalda. lejos=que tan oscura va el ala de atras. Va DETRAS de la heroina"""
    if not 0<=j<T:return
    q=random.Random(sd+9);pf=lambda e:(lambda t:e*(.45+.75*math.sin(pi*min(1,t*.80+.10)))*(1 if t<.78 else (1-t)/.22*.85+.15))
    o=(0,.06,.18,.55,.95,1.10,1.06,1.0)[min(j,7)];ab=(.35,.62,.8,.95,1,1,1,1)[min(j,7)];fin=j-(T-cae)
    for s in (1,-1):
        d=lejos if s>0 else 1;C=[tuple(int(c*d) for c in z) for z in p];F=_ala(x+s*2,y,S*ab,s,o,n,sd,j)
        if j<11:
            M=np.zeros((H,W),bool)
            for v,e,u,fi in F:M|=cinta_m(v,lambda t,e=e:pf(e)(t)*(2.1 if j<9 else 1.5))
            if j<3:M|=cir(x+s*S*(.13+.03*j),y+S*(.08+.04*j),S*(.10+.05*j),1.35)
        if j>=7:
            for fi in(0,1,2):
                R_=[z for z in F if z[3]==fi];U=np.zeros((H,W),bool);K=[]
                for v,e,u,_ in R_:
                    k=cl((fin-(1-u)*4-(2-fi)*1.5+3)/9) if fin>0 else 0
                    if k>=1:continue
                    if k>0:v=[(a+s*k*k*S*.10,b+k*k*S*.30) for a,b in v]
                    m=cinta_m(v,pf(e*(1-k*.55)),k*.85,1);hi=cinta_m([(a,b-e*.42) for a,b in v],pf(e*.52*(1-k*.55)),k*.85+.06,.93);U|=m;K.append((m,hi,u))
                im[grow(U)]=C[0]
                for m,hi,u in K:
                    b=(_mz(C[1],C[2],u*.55),_mz(C[1],C[2],.45+u*.4),C[2])[fi];im[grow(m)&U]=_mz(C[0],C[1],.45);im[m]=b;im[hi]=(_mz(C[2],C[3],u*.45),_mz(C[2],C[3],.45),C[3])[fi]
        if j<11:
            if j>=7:M&=_nb()>(j-6)*.21
            im[M]=C[3] if d==1 else _mz(C[2],C[3],.55)
        if 6<=j<20:
            t=j-6
            for i in range(26):
                v,e,u,fi=F[q.randrange(n)];z=q.randrange(8,23);a,b=v[z];g=eo(t/12);k=S*.42*g*q.uniform(.3,1);an=math.atan2(b-y,(a-x));px,py=a+cos(an)*k,b+sin(an)*k+t*t*.05;c=max(0,q.uniform(1.6,3.4)*(1-t/14))
                if c>.6:im[(abs(X-px)<c)&(abs(Y-py)<c*.6)]=C[3] if t<7 else C[2]
        if fin>0:
            for i in range(18):
                t=fin-q.uniform(0,cae*.6);v,e,u,fi=F[q.randrange(n)];a,b=v[q.randrange(6,23)];h=q.uniform(4,9)
                if 0<t<h:im[(abs(X-a-s*t*1.0)<1.1*(1-t/h)+.4)&(abs(Y-b-t*1.5)<1.1*(1-t/h)+.4)]=C[3] if t<h*.4 else C[2]
def reflejo(A,y0,al=.32,alto=.5):
    """espejo en el piso para una lamina RGBA (escenas de ulti). y0=linea del piso"""
    B=A.copy();h=A.shape[0]
    for i in range(h-y0):
        o=int(y0-1-i)
        if o<0:break
        f=A[o].copy();f[...,3]=(f[...,3]*al*max(0,1-round(i/(h-y0)*4)/4*alto*1.6)).astype(np.uint8);v=B[y0+i,:,3]==0;B[y0+i][v]=f[v]
    return B
def resplandor(fr,al=(120,64,28)):
    """agrega el brillo por escalones de pixel (devuelve RGBA)"""
    o=[]
    for im in fr:
        m=~((im[...,0]==0)&(im[...,1]==255)&(im[...,2]==0));A=np.zeros((*m.shape,4),np.uint8);A[m,:3]=im[m];A[m,3]=255;c=im.astype(int)*m[...,None];lum=c.max(2)>150;mm=m&lum;col=np.where(mm[...,None],c,0);done=m.copy()
        for a in al:
            n=np.zeros(m.shape,int);s=np.zeros((*m.shape,3),int)
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):k=sft(mm,dx,dy);n+=k;s+=np.dstack([np.roll(np.roll(col[...,z],dy,0),dx,1) for z in range(3)])*k[...,None]
            g=(n>0)&~done;A[g,:3]=(s[g]/n[g][:,None]).astype(np.uint8);A[g,3]=a;done|=g;mm=mm|g;col=np.where(g[...,None],A[...,:3],col)
        o.append(A)
    return o
