exec(open('/tmp/fx4/base5.py').read())
def pl_(im,P_,w,p,ojo=0):
    """pluma larga de fuego por una curva; ojo = mancha en la punta"""
    n=len(P_);L_,R_=[],[]
    for i,(x,y) in enumerate(P_):
        a=P_[max(0,i-1)];b=P_[min(n-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy)+.01;u=i/(n-1);z=w*(.35+.65*sin(pi*min(1,u*.86+.08)))*(1 if u<.86 else max(0,(1-u)/.14)**.6);L_.append((x-dy/d*z,y+dx/d*z));R_.append((x+dy/d*z,y-dx/d*z))
    m=pm(L_+R_[::-1]);im[grow(m)]=p[0];im[m]=p[2];im[pm(L_+P_[::-1])&m]=p[3];im[path(P_[:-1],max(.6,w*.12))&m]=p[4]
    if ojo:
        x,y=P_[int(n*.82)];o=cir(x,y,w*.62);im[grow(o)&m]=p[1];im[o]=p[4];im[cir(x,y,w*.28)]=p[1]
def fenix(im,x,y,s,a,al,f=0,p=FEN,frente=0):
    """ave de fuego. a = hacia donde vuela; al = alas (-1 arriba .. 1 abajo). frente=1: de frente con las alas abiertas"""
    fl=1 if cos(a)>=-.05 else -1
    def T(P_):
        c,n=cos(a),sin(a);return [(x+s*(u*c-v*fl*n),y+s*(u*n+v*fl*c)) for u,v in P_]
    if frente:
        for z in range(7):   # cola
            t=(z-3)/3;P_=T([(-.3-u*(2.0-.25*abs(t)),t*.95*u**1.2+.10*sin(u*5+f*.6+z)) for u in np.linspace(0,1,14)]);pl_(im,P_,s*.17,p,1)
        for sd in(-1,1):
            for fila,(n,l0,wd) in enumerate(((9,2.35,.21),(6,1.35,.19),(4,.8,.17))):
                for i in range(n):
                    t=i/(n-1);b=-1.05+t*1.9+al*.42*(1-t*.3);L=l0*(1-.38*abs(t-.32)**1.2);bx=.30-.35*t;P_=T([(bx+sin(-b)*L*u,sd*(.22+cos(b)*L*u+.10*L*u*u)) for u in np.linspace(0,1,9)]);pl_(im,P_,s*wd*(1.05-.25*t),p if (i+fila)%2 else [p[0],p[1],p[1],p[2],p[3],WH])
    else:
        for z in range(5):
            t=(z-2)/2;P_=T([(-.5-u*(2.5-.3*abs(t)),t*.62*u**1.1+.20*sin(u*5.2-f*.75+z*.6)*u) for u in np.linspace(0,1,15)]);pl_(im,P_,s*.15,p,1)
        for cap in(1,0):   # ala de atras y ala de adelante
            n=8;aa=al*1.05+(0.25 if cap else 0)
            for i in range(n):
                t=i/(n-1);b=-pi/2+aa*1.15-.55+t*1.15;L=(2.15 if cap else 2.35)*(1-.45*t**1.3);P_=T([(.35-.75*t+cos(b)*L*u-.38*u*u*L*.5,-.08+sin(b)*L*u) for u in np.linspace(0,1,9)]);pl_(im,P_,s*.19*(1.05-.25*t),[p[0],p[1],p[1],p[2],p[3],WH] if cap else (p if i%2 else [p[0],p[1],p[2],p[2],p[4],WH]))
    m=pm(T([(.95,-.10),(.72,-.36),(.2,-.42),(-.55,-.16),(-.72,.02),(-.5,.20),(.1,.44),(.66,.34),(.92,.12)]));sh3(im,m,p,max(1,int(s*.09)));im[pm(T([(.8,.06),(.5,.30),(-.1,.28),(-.3,.12),(.2,.1)]))&m]=p[4]
    for i in range(3):P_=T([(1.02,-.16),(.78-.05*i,-.48-.10*i),(.36-.16*i,-.74-.12*i+.05*sin(f*.7+i))]);q=path(P_,s*.07,s*.03);im[grow(q)]=p[0];im[q]=p[4] if i%2 else p[3]
    c=T([(1.04,-.10)])[0];m=cir(*c,s*.30);im[grow(m)]=p[0];im[m]=p[3];im[m&~sft(m,1,2)]=p[4]
    m=pm(T([(1.26,-.18),(1.72,-.02),(1.26,.10)]));im[grow(m)]=p[0];im[m]=ORA[2];im[m&~sft(m,0,1)]=ORA[4]
    e=T([(1.12,-.14)])[0];q=cir(*e,max(1,s*.085));im[q]=(60,8,10);disc(im,e[0],e[1]-1,1,WH)
def lumbre(S,f,P_,cool=1.,v=1.):
    """fuego de verdad: P_ = [(x,y,ancho,fuerza)] puntos que alimentan la llama"""
    r=np.random.default_rng(f*7+3)
    for x,y,w,k in P_:
        a,b=int(max(2,x-w/2)),int(min(W-2,x+w/2));yy=int(min(H-1,max(1,y)))
        if b>a:S.f.h[yy-1:yy+1,a:b]=np.maximum(S.f.h[yy-1:yy+1,a:b],k*(.72+.28*r.random((1,b-a))))
    S.f.step(f,cool)
# --- basico: lanza de fuego
def at_a(im,f,S):
    punta(im,(-8,56),(122,46),f,13,PFE,20,4)
    e=f-1
    if 0<=e<12:
        k=e/12
        q=random.Random(4)
        for i in range(7):
            b=i*TAU/7+.3;d=(10+36*eo(k*1.4))*q.uniform(.7,1.05)
            if e<10:pluma(im,100+cos(b)*d,48+sin(b)*d*.8-6*k,15*(1-k*.75),b+e*.22,[FEN[0],FEN[1],FEN[2],FEN[3],FEN[4]] if i%2 else [FEN[0],ORA[1],ORA[2],ORA[3],WH])
        polvo(im,100,48,e,11,14,48,[FEN[3],FEN[4],WH],2,-8,0)
    hit(im,100,48,f-1,[FEN[1],FEN[2],FEN[3],FEN[4],FEN[4],WH],1.05)
# --- habilidad: las alas del fenix cierran y queda el escudo de fuego (14)
def at_s(im,f,S):
    g=1-cl((f-41)/7);cx,cy=48,82
    if f>=12:lumbre(S,f,[(cx,109,66*g,.95*g)] if f<41 else [],1.25)
    if f<15:   # baja con las alas abiertas y se cierra sobre ella
        k=cl(f/14);y=lerp(-6,80,eo(k*1.15));z=lerp(12,17,k);fenix(im,cx,y,z*(1 if f<11 else 1-.13*(f-10)),-pi/2,lerp(-.7,.9,k)+.35*sin(f*1.1)*(1-k),f,FEN,1)
        for i in range(5):
            u=(f*.09+i/5)%1;pluma(im,cx+(-26,20,-8,30,-34)[i]+4*sin(u*8),y-10-40*u,9*(1-u),u*4+i,[FEN[0],FEN[1],FEN[2],FEN[3],FEN[4]]) if y-10-40*u>-8 else None
    else:
        q=g*eo((f-12)/4);at=S.f.h>.17
        if q>.05:
            for sd in(-1,1):   # alas que quedan abrazando el escudo
                for i in range(6):t=i/5;b=-1.25+t*1.35;L=(35-9*abs(t-.3))*q;x0,y0=cx+sd*17*q,96-4*t;pl_(im,[(x0+sd*(cos(b)*L*u*.62+7*sin(u*pi)*q),y0+sin(b)*L*u+1.5*sin(f*.3+i)*u) for u in np.linspace(0,1,9)],4.8*q,FEN if i%2 else [FEN[0],FEN[1],FEN[1],FEN[2],FEN[3],WH])
            R=24*q*(1+.03*sin(f*.5));m=cir(cx,cy,R);im[grow(grow(m))]=FEN[0];sh3(im,m,ORA,3);im[ring(cx,cy,R*.84,2)]=ORA[1]
            if q>.6:fenix(im,cx,cy+3,7.2*q,-pi/2,.25*sin(f*.4),f,[(120,20,10),(186,34,14),(226,58,20),(250,110,30),(255,190,70),WH],1)
            u=((f-14)%15)/15;z=m&(abs((X-cx)+(Y-cy)*.6-(-46+92*u))<3.4);im[z]=WH
    if f>=12:
        S.f.draw(im,FEN)
        for i in range(5):   # brasas
            u=(f*.045+i/5)%1;x=cx+(-34,30,-20,24,4)[i]+4*sin(u*9+i);y=104-90*u;z=3.6*sin(pi*u)*g
            if z>1:im[pm([(x,y-z*1.6),(x+z*.8,y),(x,y+z),(x-z*.8,y)])]=(FEN[3],FEN[2],FEN[4])[i%3]
    j=f-14;hit(im,cx,cy,j,[FEN[1],FEN[2],FEN[3],FEN[4],FEN[4],WH],1.1);polvo(im,cx,cy,j,14,16,46,[FEN[3],FEN[4],ORA[3],WH],4,-14,1)
# --- ultimate: el fenix pasa 4 veces y al final cae en picada
HT=[19,29,39,49,61];LX_=((150,70),(170,108),(146,48),(172,92),(166,94))
def ruta(i,t):   # t en cuadros contra el golpe; entra por la izquierda y sale por la derecha
    x1,y1=LX_[i];up=-1 if i%2 else 1;k=t/9;x=x1+k*(170 if t<0 else 118);y=y1+(46*k*k*up if t<0 else -58*k*k);return x,y
def at_u(im,f,S):
    k=eo((f-2)/8)*(1-cl((f-68)/6))   # suelo encendido
    lumbre(S,f,[(112+90*sin(i*2.4+f*.05),157,46+22*sin(f*.4+i*1.7),k*(.62+.3*sin(f*.5+i*2.1))) for i in range(6)]+[(LX_[i][0],157,58,1.) for i,h in enumerate(HT) if 0<=f-h<7]+([(166,157,130,1.)] if 0<=f-61<9 else []),1.15);S.f.draw(im,FEN)
    for i,h in enumerate(HT[:4]):
        t=f-h
        if -9<=t<9:
            x,y=ruta(i,t);x2,y2=ruta(i,t+.6);a=math.atan2(y2-y,x2-x)
            for z in range(7,0,-1):   # estela de fuego
                u,v=ruta(i,t-z*.75);r=(15-1.6*z)*(1 if t<6 else .7);m=ell(u,v+2*sin(z+f),r*1.5,r*.8,a);im[m&(BAY<.95-.10*z)]=FEN[3] if z<3 else FEN[2] if z<5 else FEN[1]
            fenix(im,x,y,17.5,a,.75*sin(f*1.15+i),f)
        x,y=LX_[i];j=f-h
        if 0<=j<12:tajo(im,('line',x-62,y+(26 if i%2 else -20),x+56,y-(20 if i%2 else -14)),j+1,13,PFE,20,i,.34,1.3,3,8,8)
        hit(im,x,y,j,[FEN[1],FEN[2],FEN[3],FEN[4],FEN[4],WH],1.35);polvo(im,x,y,j,14,13,54,[FEN[3],FEN[4],ORA[3],WH],i,-10,0)
        if 0<=j<18:
            q=random.Random(i+3)
            for z in range(5):b=q.uniform(-2.8,-.3);d=q.uniform(18,46)*eo(j/9);xx,yy=x+cos(b)*d,y+sin(b)*d+.10*j*j;pluma(im,xx,yy,13*(1-j/22),j*.25+z,[FEN[0],FEN[1],FEN[2],FEN[3],FEN[4]])
    x,y=166,92;t=f-61
    if -9<=t<0:   # sube y cae
        k=(t+9)/9
        if k<.45:yy=lerp(60,18,eo(k/.45));fenix(im,x-22*(1-k/.45),yy,20,-1.1,-.6,f)
        else:
            u=(k-.45)/.55;yy=lerp(14,96,u**2.1)
            for z in range(6):im[ell(x,yy-14-z*11,13-1.8*z,9)&(BAY<.95-.13*z)]=FEN[3] if z<2 else FEN[2]
            fenix(im,x,yy,20,pi/2,-.95,f)
    if t>=0:
        if t<2:im[star(x,y,130)]=WH;im[star(x,y,92,1)]=FEN[4]
        if t<13:beam(im,x,40*(1-t/13)**.7,0,152,f,FEN)
        if t<15:aro(im,x,146,16+104*eo(t/10),5+19*eo(t/10),max(1.5,9*(1-t/14)),FEN[3],FEN[0])
        if 2<=t<17:k=eo((t-1)/5)*(1-cl((t-12)/5));fenix(im,x,86-t*1.6,27*k,-pi/2,-.35+.5*sin(t*.55),f,FEN,1) if k>.15 else None
        hit(im,x,y,t,[FEN[1],FEN[2],FEN[3],FEN[4],FEN[4],WH],2.4,1,11);polvo(im,x,y,t,20,44,112,[FEN[3],FEN[4],ORA[3],WH],9,-18,0)
        q=random.Random(8)
        for z in range(13):
            b=q.uniform(-3,-.14);v=q.uniform(36,104);k=t/20;xx=x+cos(b)*v*eo(k*1.7)+6*sin(t*.3+z*2);yy=y+sin(b)*v*.85*eo(k*1.7)+44*k*k
            if t<19:pluma(im,xx,yy,16*(1-.5*k),.9*sin(t*.26+z)+z,[FEN[0],FEN[1],FEN[2],FEN[3],FEN[4]] if z%3 else [FEN[0],ORA[1],ORA[2],ORA[3],WH])
    piso(im,158)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(156,88,16,at_a,1,4,10),s=(96,120,50,at_s,1,6,10),u=(252,160,82,at_u,1,7,10))[k];fr=salva('px_hoplita_fenix_'+k,*d);Q=dict(a=[0,1,2,3,5,7,9,12],s=[2,6,10,13,14,16,20,26,32,38,43,46],u=[8,12,16,19,21,24,29,33,39,49,54,57,60,61,63,66,70,74])[k];ver(fr,Q,4 if k!='s' else 6,dict(a=3,s=3,u=2)[k],f'/tmp/fx4/v_{k}.png')
