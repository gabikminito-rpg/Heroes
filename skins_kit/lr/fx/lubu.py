exec(open('/tmp/fx4/base.py').read())
import tajo_r
tajo_r.JADE=JT
OJ=[(130,60,8),(206,124,20),(250,190,50),(255,232,130),(255,250,210),WH]
# --- basico: el tajo de fuego de Rider en jade: nace chico y va creciendo
def lb_a(im,f,S):
    j=min(29,round(f*19/15)) if f<16 else 20+f-16
    a,ax,ay=tajo_r.cuadro(j,.29,0,'JADE');x0,y0=round(100-ax),round(44-ay);h,w=a.shape[:2]
    for yy in range(h):
        Yd=y0+yy
        if 0<=Yd<H:
            xs=np.nonzero(a[yy,:,3])[0]+x0;ok=(xs>=0)&(xs<W);im[Yd,xs[ok]]=a[yy,xs[ok]-x0,:3]
    if f<16:   # escamas de jade que suelta
        q=random.Random(2)
        for i in range(8):
            k=(f*.1+i/8)%1;x=88-60*k;y=44+q.uniform(-26,26)*(.6+.5*k)
            if f>3:m=pm(tr([(0,-1),(.75,-.35),(.62,.5),(0,1.1),(-.62,.5),(-.75,-.35)],f*.3+i,3.6*(1-.5*k),x,y));im[grow(m)]=JAD[0];im[m]=(JAD[3] if i%2 else OJ[3])
    else:
        e=f-16;hit(im,98,44,e,[JAD[1],JAD[2],OJ[3],OJ[4],JAD[3],WH],1.1);polvo(im,96,44,e,10,16,44,[JAD[3],OJ[3],JAD[4]],4)
# --- habilidad: garras
def zarpa(im,x,y,s,a,p=JAD,ab=1,fl=1):
    """pata de dragon: palma con escamas y cuatro dedos con garra dorada. a=hacia donde rasga"""
    u=lambda P_:tr(P_,a,s,x,y,fl)
    br=pm(u([(-.34,-.1),(-.42,-1.5),(.42,-1.5),(.34,-.1)]));im[grow(br)]=p[0];im[br]=p[1];im[br&~sft(br,-3,0)]=p[2]
    for z in range(4):
        c=u([(0,-.35-z*.28)])[0];e=ell(*c,.34*s,.10*s,a);im[e&br]=p[2];im[e&br&~sft(e,1,1)]=p[3]
    for z,(b,l) in enumerate(((-.62,.86),(-.2,1.02),(.22,1.02),(.66,.84))):   # dedos
        b*=.55+.45*ab;k0,k1,k2=u([(b*.62,.05),(b*1.02,.05+l*.42),(b*1.10,.05+l*.70)])
        m=path([k0,k1,k2],.17*s,.12*s);im[grow(m)]=p[0];im[m]=p[2];im[m&~sft(m,1,2)]=p[3];im[m&~sft(m,-2,-1)]=p[1]
        g=pm(u([(b*1.10-.13,.05+l*.64),(b*1.10+.13,.05+l*.64),(b*1.02,.05+l*1.28)]));im[grow(g)]=OJ[0];im[g]=OJ[2];im[g&~sft(g,1,1)]=OJ[4]
    m=ell(*u([(0,.0)])[0],.52*s,.44*s,a);im[grow(m)]=p[0];im[m]=p[2];im[m&~sft(m,2,2)]=p[3];im[m&~sft(m,-3,-3)]=p[1]
    for dx,dy in((-.2,-.1),(.12,-.16),(0,.1),(.28,.06),(-.3,.12)):e=ell(*u([(dx,dy)])[0],.09*s,.07*s,a);im[e&m]=p[1];im[e&m&~sft(e,1,1)]=p[4]
C=[(60,84,-.75,1,34),(164,84,.75,-1,34),(104,92,-.35,1,38),(136,86,.4,-1,38),(112,84,-1.0,1,44)]
HL=[4,8,12,16,20]
def rasgu(im,x,y,L,a,j,T,sep,n,w,sd=0):
    """n rasgunos de jade paralelos que nacen, crecen y se rompen"""
    if not 0<=j<T:return
    ux,uy=-sin(a),cos(a)
    for z in range(n):
        o=(z-(n-1)/2)*sep;l=L*(1-.10*abs(z-(n-1)/2));cx,cy=x+cos(a)*o,y+sin(a)*o
        tajo(im,('line',cx-ux*l,cy-uy*l,cx+ux*l,cy+uy*l),j,T,JT,w*(1+.02*j),sd+z,.34,1.3,3,4,5,.14)
def lb_s(im,f,S):
    for i,(x,y,a,d,L) in enumerate(C):
        j=f-HL[i];rasgu(im,x,y,L*(.72+.075*i),a,j+1,13,13,3,13+i,i*5)
        if j>=0:hit(im,x,y,j,[JAD[1],JAD[2],OJ[3],OJ[4],JAD[4],WH],.95);polvo(im,x,y,j,12,9,40,[JAD[3],OJ[3],JAD[4]],i)
    for i,(x,y,a,d,L) in enumerate(C):
        j=f-HL[i]
        if -3<=j<2:k=(j+3)/4;ux,uy=-sin(a),cos(a);v=lerp(-L*1.1,L*.55,k**1.3);zarpa(im,x+ux*v,y+uy*v-6,17+i,a,JAD,1-.25*k,d)
    j=f-30   # garra gigante que cae
    if -8<=j<0:
        k=(j+8)/8;aro(im,112,142,46*k,10*k,2,JAD[3],JAD[0]);zarpa(im,112,lerp(-46,40,k**2.2),44,0,JAD,1)
    if 0<=j<8:zarpa(im,112,lerp(62,84,eo(j/3)),44,0,JAD,1-.4*eo(j/3))
    if 0<=j<26:
        rasgu(im,112,82,64,0,j,24,30,4,24,40)
        if j<8:zarpa(im,112,lerp(62,84,eo(j/3))-(0 if j<5 else (j-4)*22),44,0,JAD,.6)
        if j<1:im[star(112,128,106)]=WH
        if j<16:aro(im,112,142,14+92*eo(j/10),4+14*eo(j/10),max(1.3,7*(1-j/14)),JAD[3],JAD[0])
        cracks(im,112,143,j+1,JAD[3],JAD,8);hit(im,112,138,j,[JAD[1],JAD[2],OJ[3],OJ[4],JAD[4],WH],2.2,.38,11);polvo(im,112,128,j,24,34,96,[JAD[3],OJ[3],JAD[4],OJ[4]],9,26)
        if j==0:S.p.add(9,112,138,5,7,(14,24),'rock',[JAD[0],JAD[1],JAD[2],JAD[3],JAD[4],WH],30,sz=(3,6))
    k=eo((f-19)/4)*(1-cl((f-40)/6))   # nube de donde sale la pata
    if k>.08:
        im[:20,60:165]=G
        for c,o in((JAD[1],0),(JAD[2],-3),(JAD[3],-6)):
            m=np.zeros((H,W),bool)
            for z in range(-3,4):m|=ell(112+z*15*k+2*sin(f*.5+z),23+o*k+2*(z%2),15*k,(13-abs(z)*1.8)*k)
            if o==0:im[grow(m)]=JAD[0]
            im[m]=c
        for z in(-1,1):m=path([(112+z*(8+q*3.2)*k,23*1.0+3*sin(q*.9+f*.4)*k) for q in range(9)],1.2);im[m]=JAD[4]
    piso(im,157)
# --- ultimate: un dragon cruza el campo
KP=[(-4,-136,46),(3,8,58),(8,64,112),(12,120,126),(15,176,112),(19,206,70),(22,166,38),(26,112,30),(29,58,48),(32,38,86),(36,82,118),(40,142,106),(43,172,54),(45,150,16),(46.5,124,-6),(47.6,112,22),(49,112,118),(52,112,240),(62,112,640)]
_c=None
def ruta():
    global _c
    if _c is None:
        P_=suave_([(a+78,b+40) for _,a,b in KP]);_c=P_
    return _c
def suave_(pts):
    """curva con el tiempo de cada punto"""
    t=[k[0] for k in KP];o=[]
    for f in np.arange(-4,62,.02):
        i=max(0,min(len(t)-2,np.searchsorted(t,f,side='right')-1));p0=pts[max(0,i-1)];p1=pts[i];p2=pts[i+1];p3=pts[min(len(pts)-1,i+2)];T0,T1,T2,T3=t[max(0,i-1)],t[i],t[i+1],t[min(len(t)-1,i+2)];k=(f-T1)/(T2-T1);d=T2-T1
        m1=[(p2[z]-p0[z])/max(.01,T2-T0)*d for z in(0,1)];m2=[(p3[z]-p1[z])/max(.01,T3-T1)*d for z in(0,1)]
        o.append((f,)+tuple((2*k**3-3*k*k+1)*p1[z]+(k**3-2*k*k+k)*m1[z]+(-2*k**3+3*k*k)*p2[z]+(k**3-k*k)*m2[z] for z in(0,1)))
    return np.array(o)
def cuerpo(f,L,n):
    """n puntos desde la cabeza hacia atras, separados parejo; tambien el angulo"""
    R=ruta();e=int((f+4)/.02);e=min(e,len(R)-1);q=R[:e+1,1:][::-1];d=np.hypot(*np.diff(q,axis=0).T);s=np.concatenate([[0],np.cumsum(d)]);t=np.linspace(0,L,n);t=t[t<=s[-1]]
    if len(t)<3:return []
    x=np.interp(t,s,q[:,0]);y=np.interp(t,s,q[:,1]);a=np.arctan2(-np.gradient(y),-np.gradient(x));return list(zip(x,y,a,t))
def cabeza(im,x,y,s,a,op,f):
    fl=1 if cos(a)>=0 else -1;b=a if fl>0 else a-pi
    u=lambda P_:[(x+s*(px*fl*cos(b)-py*sin(b)),y+s*(px*fl*sin(b)+py*cos(b))) for px,py in P_];M_=lambda P_:pm(u(P_))
    # melena
    for i in range(7):
        t=i/6;o=.10*sin(f*.7+i);P_=[(-.1-.1*t,-.62+1.15*t),(-1.0-.45*sin(t*pi),-.95+1.75*t+o),(-.25-.1*t,-.30+1.05*t)];m=M_(P_);im[grow(m)]=OJ[0];im[m]=OJ[2] if i%2 else OJ[1];im[m&~sft(m,1,2)]=OJ[3]
    for z,(dx,dy) in enumerate(((0,0),(.18,.05))):   # cuernos
        m=path(u([(-.10+dx,-.50+dy),(-.42+dx,-.92+dy),(-.86+dx,-1.12+dy),(-1.16+dx,-1.02+dy)]),.13*s,.03*s)|path(u([(-.52+dx,-.98+dy),(-.60+dx,-1.30+dy)]),.08*s,.02*s);im[grow(m)]=OJ[0];im[m]=OJ[3];im[m&~sft(m,-1,-1)]=OJ[2]
    # mandibula de abajo
    q=.10+.42*op;m=M_([(-.20,.18),(.55,.20+q*.55),(1.02,.16+q),(.92,.34+q),(.40,.46+q*.7),(-.22,.52)]);im[grow(m)]=JAD[0];im[m]=JAD[2];im[m&~sft(m,-1,-2)]=JAD[1]
    if op>.1:
        m=M_([(-.05,.12),(1.0,.05),(.95,.18+q),(.4,.26+q*.6),(-.05,.3)]);im[m]=(120,14,40);m=M_([(.1,.26),(.62,.22+q*.6),(.78,.10+q*.7),(.5,.36+q*.6)]);im[m]=(255,92,110)
        for px in(.42,.60,.78,.92):m=M_([(px-.07,.16+q*(.3+px*.75)),(px+.07,.16+q*(.3+px*.75)),(px,-.06+q*(.3+px*.75))]);im[m]=WH
    m=M_([(-.34,.36),(-.36,-.40),(-.02,-.62),(.24,-.44),(.60,-.32),(.92,-.36),(1.12,-.16),(1.10,.08),(.55,.10),(.1,.22)]);im[grow(m)]=JAD[0];im[m]=JAD[2];im[m&~sft(m,1,3)]=JAD[3];im[m&~sft(m,0,-2)]=JAD[1]
    for px in(.52,.70,.86,1.02):g=M_([(px-.07,.06),(px+.07,.06),(px+.01,.30)]);im[grow(g)&~m]=JAD[0];im[g]=WH
    m=cir(*u([(.98,-.20)])[0],max(1,.07*s));im[m]=JAD[0]
    m=M_([(-.06,-.58),(.40,-.30),(.34,-.18),(-.10,-.34)]);im[grow(m)]=JAD[0];im[m]=OJ[2];im[m&~sft(m,1,1)]=OJ[4]   # ceja
    m=M_([(.0,-.30),(.40,-.13),(.12,.02)]);im[grow(m)]=JAD[0];im[m]=(255,244,150);im[cir(*u([(.19,-.13)])[0],max(1.2,.07*s))]=(200,20,30)
    for z in(0,1):   # bigotes
        P_=u([(1.04,-.10+z*.08)]+[(1.04+.34*sin(t*pi*.8)-1.25*t*t,(-.10-.95*t if not z else .10+1.15*t)+.12*sin(t*7-f*.8+z)*t) for t in np.linspace(.1,1,12)]);m=path(P_,.045*s,.5);im[grow(m)]=OJ[0];im[m]=OJ[3]
    im[grow(M_([(-.2,.42),(.05,.46),(-.28,.95)]))]=OJ[0];im[M_([(-.2,.42),(.05,.46),(-.28,.95)])]=OJ[2]
def dragon(im,f,L=330,r0=13.5,op=.5,yc=999):
    B=cuerpo(f,L,120)
    if not B:return
    n=len(B);rad=lambda t:r0*(.80+.35*sin(pi*min(1,t/L*1.7+.12)))*(1-cl((t/L-.45)/.55)**1.5*.86)
    for i in range(n-1,-1,-1):   # cola a cabeza
        x,y,a,t=B[i];r=rad(t)
        if not(-30<x<W+30 and -30<y<H+30):continue
        nx,ny=-sin(a),cos(a);s=1 if cos(a)>=0 else -1
        if abs(cos(a))<.35:s=1 if x<190 else -1
        if i%3==0 and t>16:   # cresta dorada
            b=(x-nx*s*r*.8,y-ny*s*r*.8);m=pm([(b[0]+cos(a)*r*.42,b[1]+sin(a)*r*.42),(b[0]-cos(a)*r*.95-nx*s*r*.85,b[1]-sin(a)*r*.95-ny*s*r*.85),(b[0]-cos(a)*r*.42,b[1]-sin(a)*r*.42)]);im[grow(m)]=OJ[0];im[m]=OJ[2] if i%2 else OJ[3]
        if i in(24,58) and t>16:   # patas
            for z in(0,1):
                sw=.5*sin(f*.8+i+z*2);P_=[(x+nx*s*r*.6,y+ny*s*r*.6),(x+nx*s*r*1.5-cos(a)*r*(.6+sw),y+ny*s*r*1.5-sin(a)*r*(.6+sw)),(x+nx*s*r*2.1-cos(a)*r*(.1+sw),y+ny*s*r*2.1-sin(a)*r*(.1+sw))]
                m=path(P_,r*.36,r*.22);im[grow(m)]=JAD[0];im[m]=JAD[2] if z else JAD[1]
                for g in(-.5,0,.5):e=(P_[2][0]+cos(a+g+s*.9)*r*.75,P_[2][1]+sin(a+g+s*.9)*r*.75);m=path([P_[2],e],r*.13,.6);im[grow(m)]=OJ[0];im[m]=OJ[4]
        m=cir(x,y,r);v=((X-x)*nx+(Y-y)*ny)*s/r;im[grow(m)&~m&(abs(v)>.80)]=JAD[0];im[m]=JAD[2]
        im[m&(v<-.35)]=JAD[3];im[m&(v>.42)]=OJ[3];im[m&(v>.42)&((((t/2.75)%4)<1.1))]=OJ[2];im[m&(v>.86)]=OJ[1]
        h_=i+int(r*.62/2.7)+1
        if h_%3==0 and h_<n and r>4:   # escamas en dos hileras (cuando ya nadie las tapa)
            x3,y3,a3,t3=B[h_];r3=rad(t3);n3=(-sin(a3)*s,cos(a3)*s)
            for o in((-.10,) if (h_//3)%2 else (-.50,.24)):
                cx,cy=x3+n3[0]*r3*o,y3+n3[1]*r3*o;w=(X-cx)*cos(a3)+(Y-cy)*sin(a3);e=cir(cx,cy,r3*.30);im[e&(w<.3)&~cir(cx+cos(a3)*1.5,cy+sin(a3)*1.5,r3*.30)]=JAD[1] if o>-.4 else JAD[2]
    if n>8:   # borla de la cola
        x,y,a,t=B[-1]
        if t>L*.95:
            for z in range(-2,3):m=path([(x,y),(x-cos(a+z*.33)*r0*1.6,y-sin(a+z*.33)*r0*1.6)],r0*.30,.5);im[grow(m)]=OJ[0];im[m]=OJ[2] if z%2 else OJ[3]
    x,y,a,t=B[0];a=B[2][2];cabeza(im,x+cos(a)*4,y+sin(a)*4,r0*2.05,a,op,f)
HU=[8,15,22,29,36]
def lb_u(im,f,S):
    R=ruta();at=lambda f:R[min(len(R)-1,max(0,int((f+4)/.02))),1:]
    if f<62:   # nubes de jade que deja al pasar
        for i in range(24):
            t0=-2+i*2.1;j=f-t0-2
            if 0<=j<14 and t0<45:a,b=at(t0);q=random.Random(i);humo(im,a+q.uniform(-6,6),b+q.uniform(-4,8),j/14,11,(JAD[4],JAD[3]),JAD[2],6,i,.7,8)
    for i,h in enumerate(HU):
        j=f-h;x,y=at(h);x=max(102,min(278,x))
        if 0<=j<12:hit(im,x,y+8,j,[JAD[1],JAD[2],OJ[3],OJ[4],JAD[4],WH],1.35);polvo(im,x,y+6,j,12,14,50,[JAD[3],OJ[3],JAD[4],OJ[4]],i)
        if 0<=j<12:rasgu(im,x,y+4,34,(-.7,.7,.2,-.4,.8)[i],j,12,15,3,15,i*7)
    D=np.full_like(im,0);D[:]=G
    op=.95 if min(abs(f-h) for h in HU+[49])<=2 else .35;dragon(D,f,330,13.5,op)
    if f>=44:D[183:]=G
    v=~((D[...,0]==0)&(D[...,1]==255)&(D[...,2]==0));im[v]=D[v]
    j=f-49
    if 0<=j:
        if j<14:   # columnas de fuego de jade
            for z,dx in enumerate((-78,-40,0,40,78)):
                e=j-abs(dx)*.06
                if e>=0:tajo(im,('line',190+dx,190,190+dx*1.12,190-(120 if dx==0 else 88 if abs(dx)<50 else 58)*eo((e+1)/4)),e+1,17,JT,34 if dx==0 else 24,z+3,.3,2.2,2,8,8,.05)
        if j<2:im[star(190,162,110)]=WH;im[star(190,162,84,1)]=JAD[4]
        if j<18:aro(im,190,182,16+100*eo(j/10),4+15*eo(j/10),max(1.4,9*(1-j/15)),JAD[3],JAD[0]);aro(im,190,182,8+76*eo(j/12),3+11*eo(j/12),max(1.2,5*(1-j/15)),OJ[3],OJ[0])
        hit(im,190,178,j,[JAD[1],JAD[2],OJ[3],OJ[4],JAD[4],WH],2.6,.4,12)
        if j<16:cracks(im,190,184,j+1,JAD[3],JAD,9)
        polvo(im,190,166,j,22,56,190,[JAD[3],OJ[3],JAD[4],OJ[4]],11,26)
        if j==0:S.p.add(12,190,178,6,8,(14,22),'rock',[JAD[0],JAD[1],JAD[2],JAD[3],JAD[4],WH],40,sz=(3,6))
    piso(im,197)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(132,88,26,lb_a,2,4,9),s=(224,160,60,lb_s,1,9,10),u=(302,200,72,lb_u,1,9,10))[k];fr=salva('px_lubu_jade_'+k,*d);Q=dict(z=[8,15,22,29,40,47],a=[1,4,8,12,15,17,20,23],s=[2,4,7,8,11,12,16,19,21,24,28,30,31,33,36,44],u=[2,5,8,12,15,19,22,26,29,33,36,40,44,47,48,49,50,52,56,62])[k];ver(fr,Q,4,dict(a=3,s=2,u=2)[k],f'/tmp/fx4/v_{k}.png')
