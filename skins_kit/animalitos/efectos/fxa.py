"""efectos propios de las skins de animalitos. python3 fxa.py <id> [ver]"""
import os,sys
AQ=os.environ.get('AQFX') or os.path.dirname(os.path.abspath(sys.argv[0] if 'fxs' in sys.argv[0] else __file__))+'/';K_=os.environ.get('FXKIT',AQ+'../../../fx_kit/');_c=os.getcwd();os.chdir(K_);__file__=K_+'kit.py';exec(open('kit.py').read());exec(open('tajo.py').read());os.chdir(_c)
import pickle
PEL=pickle.load(open(AQ+'peluche.pkl','rb'))
def hx(c):return tuple(int(c[i:i+2],16) for i in(0,2,4))
def PA(s):return [hx(c) for c in s.split()]
def T5(p):return [p[0],p[1],p[2],p[3],WH]
def T6(p):return [p[0],tuple((np.array(p[0])*.35+np.array(p[1])*.65).astype(int)),p[1],p[2],p[3],WH]
def suelo(q):   # q 0..1 rebote suave
    return 1-(1-cl(q))**3
def s2x(a,pr=None):   # pr: zona que se deja tal cual, sin redondear
    p=np.pad(a,((1,1),(1,1),(0,0)));v=(p[...,0].astype(int)<<24)|(p[...,1].astype(int)<<16)|(p[...,2].astype(int)<<8)|p[...,3];E=v[1:-1,1:-1];B,D_,F,H_=v[:-2,1:-1],v[1:-1,:-2],v[1:-1,2:],v[2:,1:-1];o=np.zeros((E.shape[0]*2,E.shape[1]*2),np.int64);c=(B!=H_)&(D_!=F)
    if pr is not None:   # tampoco donde cruzan dos diagonales: ahi salian motitas de tablero
        k=(E[:-1,:-1]==E[1:,1:])&(E[1:,:-1]==E[:-1,1:])&(E[:-1,:-1]!=E[1:,:-1]);z=np.zeros(E.shape,bool)
        for a_,b_ in((0,0),(0,1),(1,0),(1,1)):z[a_:a_+k.shape[0],b_:b_+k.shape[1]]|=k
        c&=~(pr|z)
    o[::2,::2]=np.where(c&(D_==B),D_,E);o[::2,1::2]=np.where(c&(B==F),F,E);o[1::2,::2]=np.where(c&(D_==H_),D_,E);o[1::2,1::2]=np.where(c&(H_==F),F,E)
    return np.stack([(o>>24)&255,(o>>16)&255,(o>>8)&255,o&255],-1).astype(np.uint8)
_g={}
def cab(i,t,ab):   # t: ch, gr, gi
    if t=='gi':
        if (i,ab) not in _g:_g[i,ab]=s2x(PEL[i]['gr'][0 if ab else 1],PEL[i]['pr'])
        return _g[i,ab]
    return PEL[i][t][0 if ab else 1]
def blit(im,s,x,y,sx=1.,sy=1.,fl=0,pie=0,osc=None):   # centro (o pie) en x,y ; aplastado por renglones sin suavizar
    h,w=s.shape[:2];H2,W2=max(1,int(round(h*sy))),max(1,int(round(w*sx)))
    if (H2,W2)!=(h,w):s=s[(np.arange(H2)*h/H2).astype(int)][:,(np.arange(W2)*w/W2).astype(int)]
    if fl:s=s[:,::-1]
    x0,y0=int(round(x-W2/2)),int(round(y-(H2 if pie else H2/2)));a,b,c,d=max(0,y0),min(H,y0+H2),max(0,x0),min(W,x0+W2)
    if a>=b or c>=d:return
    q=s[a-y0:b-y0,c-x0:d-x0];m=q[...,3]>0;r=im[a:b,c:d];r[m]=q[...,:3][m] if osc is None else osc
# ---------------------------------------------------------------- motivos: im,x,y,s,a(giro),p
def pol(im,P_,a,s,x,y,c,o=None,fl=1):
    m=pm(tr(P_,a,s,x,y,fl))
    if o is not None:im[grow(m)]=o
    im[m]=c;return m
def gordo(im,m,p,r=1):sh3(im,m,T6(p),r)
OS=(26,18,30)
def m_gota(im,x,y,s,a,p):gordo(im,pm(tr([(0,-1.3),(.5,-.5),(.78,.15),(.6,.75),(0,1),(-.6,.75),(-.78,.15),(-.5,-.5)],a,s,x,y)),p,max(1,int(s*.16)))
def m_hex(im,x,y,s,a,p):
    P_=[(cos(i*pi/3+pi/6),sin(i*pi/3+pi/6)) for i in range(6)];m=pm(tr(P_,a,s,x,y));gordo(im,m,p,max(1,int(s*.15)))
    if s>5:im[pm(tr(P_,a,s*.5,x,y))]=p[0];im[pm(tr(P_,a,s*.38,x,y+s*.08))]=p[2]
def m_murci(im,x,y,s,a,p):
    f=.55+.45*sin(a*3)
    for q in(-1,1):m=pm([(x,y-s*.1),(x+q*s*.5,y-s*.7*f),(x+q*s*1.4,y-s*.55*f),(x+q*s*1.15,y+s*.05),(x+q*s*.85,y-s*.12*f),(x+q*s*.6,y+s*.3),(x+q*s*.32,y+s*.05),(x,y+s*.4)]);im[grow(m)]=OS;im[m]=p[1]
    m=cir(x,y,s*.34);im[grow(m)]=OS;im[m]=p[0]
    for q in(-1,1):im[pm([(x+q*s*.05,y-s*.25),(x+q*s*.3,y-s*.6),(x+q*s*.34,y-s*.1)])]=p[0];disc(im,x+q*s*.14,y-s*.06,1 if s<8 else 2,(255,230,90))
def m_luna(im,x,y,s,a,p):m=cir(x,y,s)&~cir(x+cos(a)*s*.45,y+sin(a)*s*.45,s*.82);gordo(im,m,p,max(1,int(s*.12)))
def m_onda(im,x,y,s,a,p):
    aa=np.arctan2(Y-y,X-x);d=np.abs((aa-a+pi)%TAU-pi);r=np.hypot(X-x,Y-y)
    for k,c in((1,p[1]),(.74,p[2]),(.5,p[3])):m=(abs(r-s*k)<np.maximum(1,s*.075*(1-d/1.1)))&(d<.95);im[grow(m)]=p[0];im[m]=c
def m_pez(im,x,y,s,a,p):
    c,n=cos(a),sin(a);u=(X-x)*c+(Y-y)*n;v=-(X-x)*n+(Y-y)*c;m=((u/s)**2+(v/(s*.55))**2<1);t=pm(tr([(-.8,0),(-1.6,-.6),(-1.4,0),(-1.6,.6)],a,s,x,y));gordo(im,m|t,p,max(1,int(s*.14)));ex,ey=x+c*s*.5+n*s*.12,y+n*s*.5-c*s*.12;im[cir(ex,ey,max(1,s*.16))]=OS
def m_burb(im,x,y,s,a,p):
    m=ring(x,y,s,max(1,s*.16));im[grow(m)&~cir(x,y,s*.8)]=p[0];im[m]=p[2];im[cir(x-s*.35,y-s*.4,max(.8,s*.2))]=WH
    if s>5:im[cir(x+s*.4,y+s*.4,max(.6,s*.1))]=p[3]
def m_copo(im,x,y,s,a,p):flake(im,x,y,s,a,[p[0],p[1],p[1],p[2],p[3],WH])
def m_hielo(im,x,y,s,a,p):crystal(im,x,y+s*.9,s*2,s*.95,(a+pi/2)*1.6 if a<-1 else a,[p[0],p[1],p[1],p[2],p[3],WH])
def m_estam(im,x,y,s,a,p):
    m=cir(x,y,s);gordo(im,m,p,max(1,int(s*.2)))
    for k in(-.55,-.1,.35):q=path(tr([(-.9,k),(-.3,k+.24),(.4,k+.16),(.92,k-.2)],a,s,x,y),max(.6,s*.05));im[q&m]=p[0]
    q=path(tr([(-.2,-.95),(.1,-.3),(.05,.4),(-.3,.95)],a,s,x,y),max(.6,s*.05));im[q&m]=p[3]
def m_cuerno(im,x,y,s,a,p):   # punta hacia a
    m=pm(tr([(-.9,-.34),(1.5,0),(-.9,.34)],a,s,x,y));im[grow(m)]=OS;im[m]=(255,236,190)
    for k in(-.6,-.1,.4,.8):q=path(tr([(k-.1,-.4),(k+.2,.4)],a,s,x,y),max(.6,s*.07));im[q&m]=(214,160,76)
    im[pm(tr([(-.9,-.34),(1.5,0),(-.9,-.12)],a,s,x,y))&m&(im[...,0]>230)]=WH
def m_pata(im,x,y,s,a,p):
    c,n=cos(a),sin(a);B_=[(0,.32,.62),(-.72,-.28,.27),(-.28,-.78,.28),(.28,-.78,.28),(.72,-.28,.27)];M=np.zeros((H,W),bool)
    for u,v,r in B_:M|=cir(x+(u*c-v*n)*s,y+(u*n+v*c)*s,max(.8,r*s))
    gordo(im,M,p,max(1,int(s*.12)))
def m_rayito(im,x,y,s,a,p):m=pm(tr([(.2,-1.1),(-.6,.12),(-.05,.12),(-.35,1.1),(.65,-.2),(.08,-.2),(.6,-1.1)],a,s,x,y));gordo(im,m,p,1)
def m_pua(im,x,y,s,a,p):m=pm(tr([(-1,-.24),(1.3,0),(-1,.24)],a,s,x,y));im[grow(m)]=OS;im[m]=p[0];im[pm(tr([(.3,-.12),(1.3,0),(.3,.12)],a,s,x,y))&m]=p[3];im[pm(tr([(-1,-.24),(.3,-.1),(.3,0),(-1,-.05)],a,s,x,y))&m]=p[1]
def m_herra(im,x,y,s,a,p):
    c,n=cos(a),sin(a);u=(X-x)*c+(Y-y)*n;v=-(X-x)*n+(Y-y)*c;r=np.hypot(u,v*.86);m=(r<s)&(r>s*.52)&~((v>s*.2)&(abs(u)<s*.5));gordo(im,m,p,1)
    if s>5:
        for k in(-2.6,-2,-1.15,-.5):im[cir(x+(cos(k)*c-sin(k)*n)*s*.76,y+(cos(k)*n+sin(k)*c)*s*.8,max(.6,s*.09))]=p[0]
def m_bambu(im,x,y,s,a,p):
    m=pm(tr([(-1.3,-.2),(1.3,-.2),(1.3,.2),(-1.3,.2)],a,s,x,y));gordo(im,m,p,1)
    for k in(-.7,0,.7):im[pm(tr([(k-.07,-.27),(k+.07,-.27),(k+.07,.27),(k-.07,.27)],a,s,x,y))]=p[0]
    leaf(im,*tr([(.35,-.65)],a,s,x,y)[0],s*.42,a+.8,LEAF)
def m_campana(im,x,y,s,a,p):
    m=pm(tr([(0,-1),(.4,-.8),(.6,-.1),(.95,.5),(-.95,.5),(-.6,-.1),(-.4,-.8)],a,s,x,y));b=tr([(0,.68)],a,s,x,y)[0];im[grow(cir(*b,s*.24))]=OS;im[cir(*b,s*.24)]=(150,84,20);gordo(im,m,[(140,70,10),(232,164,30),(255,214,84),(255,246,180)],max(1,int(s*.15)))
def m_pluma(im,x,y,s,a,p):
    m=pm(tr([(1.2,0),(.7,-.36),(-.2,-.44),(-.9,-.12),(-.9,.12),(-.2,.44),(.7,.36)],a,s,x,y));gordo(im,m,p,1);im[path(tr([(-1.3,0),(.9,0)],a,s,x,y),.6)]=p[3]
def m_sol(im,x,y,s,a,p):
    P_=[(cos(i*pi/10)*(1.35 if i%2 else .92),sin(i*pi/10)*(1.35 if i%2 else .92)) for i in range(20)];m=pm(tr(P_,a,s,x,y));im[grow(m)]=p[0];im[m]=p[1];m=cir(x,y,s*.8);im[m]=p[2];im[cir(x-s*.14,y-s*.14,s*.52)]=p[3]
def m_platano(im,x,y,s,a,p):
    q=path(tr([(-1.1,-.5),(-.7,.15),(0,.42),(.7,.15),(1.1,-.5)],a,s,x,y),0,0,s*.36);im[grow(q)]=OS;im[q]=(255,220,58);q2=path(tr([(-.95,-.18),(-.5,.38),(.1,.58),(.7,.36)],a,s,x,y),max(.6,s*.09));im[q2&q]=(224,168,30)
    for k in((-1.12,-.55),(1.12,-.55)):im[cir(*tr([k],a,s,x,y)[0],max(1,s*.14))]=(110,74,24)
def m_colmi(im,x,y,s,a,p):m=pm(tr([(-.4,-1),(.5,-1),(.3,.2),(-.2,1.2),(-.35,.1)],a,s,x,y));im[grow(m)]=p[0];im[m]=WH;im[pm(tr([(.1,-1),(.5,-1),(.3,.2),(-.2,1.2)],a,s,x,y))&m]=p[2]
def m_aleta(im,x,y,s,a,p):   # sale del agua, base en y
    m=pm([(x-s*.9,y),(x-s*.1,y-s*1.5),(x+s*.5,y-s*1.7),(x+s*.35,y-s*.9),(x+s*.8,y)]);gordo(im,m,[(38,52,78),(94,116,146),(138,162,192),(190,210,230)],max(1,int(s*.2)))
    for k in(-1.3,1.1):im[cir(x+k*s,y,s*.4,.5)]=p[3]
    im[line((x-s*1.6,y),(x+s*1.4,y),1)]=p[2]
def m_flama(im,x,y,s,a,p):
    f=.12*sin(a*4);P_=[(0+f,-1.5),(.36,-.8),(.3,-.45),(.66,-.7),(.74,.1),(.5,.72),(0,.95),(-.5,.72),(-.74,.1),(-.5,-.62),(-.26,-.3),(-.2,-.9)]
    m=pm(tr(P_,0,s,x,y));im[grow(m)]=p[0];im[m]=p[1];im[pm(tr(P_,0,s*.68,x,y+s*.2))]=p[2];im[pm(tr(P_,0,s*.38,x,y+s*.36))]=p[3]
def m_yuzu(im,x,y,s,a,p):m=cir(x,y,s);gordo(im,m,[(150,84,10),(240,164,26),(255,212,60),(255,246,160)],max(1,int(s*.18)));leaf(im,*tr([(.25,-1.15)],a,s,x,y)[0],s*.46,a+1,LEAF)
def m_hoja(im,x,y,s,a,p):
    q=pm(tr([(1.3,0),(.4,-.42),(-.7,-.3),(-1.1,0),(-.7,.3),(.4,.42)],a,s,x,y));gordo(im,q,p,1);im[path(tr([(-1.3,0),(1,0)],a,s,x,y),.6)&q]=p[3]
def m_zeta(im,x,y,s,a,p):
    q=path(tr([(-.8,-.8),(.8,-.8),(-.8,.8),(.8,.8)],a*.2,s,x,y),max(.9,s*.2));im[grow(q)]=p[0];im[q]=WH
def m_lata(im,x,y,s,a,p):   # tapa de bote
    f=abs(cos(a));m=((X-x)/s)**2+((Y-y)/(s*(.28+.72*f)))**2<1;gordo(im,m,p,1)
    if s>4:q=((X-x)/(s*.6))**2+((Y-y)/(s*(.28+.72*f)*.6))**2;im[(q<1)&(q>.6)]=p[0];im[cir(x,y,max(.8,s*.16))]=p[3]
def m_zana(im,x,y,s,a,p):   # punta hacia a
    for k in(-.5,0,.5):leaf(im,*tr([(-1.25,k*.7)],a,s,x,y)[0],s*.46,a-pi/2-k,LEAF)
    m=pm(tr([(-1,-.42),(-.5,-.5),(1.5,0),(-.5,.5),(-1,.42)],a,s,x,y));gordo(im,m,[(150,50,10),(240,110,26),(255,156,60),(255,214,140)],max(1,int(s*.16)))
    for k in(-.4,.2):im[path(tr([(k,-.32),(k+.1,.05)],a,s,x,y),max(.6,s*.06))&m]=(170,64,14)
def m_hueso(im,x,y,s,a,p):
    M=pm(tr([(-.9,-.22),(.9,-.22),(.9,.22),(-.9,.22)],a,s,x,y))
    for u,v in((-1,-.32),(-1,.32),(1,-.32),(1,.32)):M|=cir(*tr([(u,v)],a,s,x,y)[0],s*.38)
    gordo(im,M,[(130,96,66),(236,216,180),(255,246,224),WH],1)
def m_cora(im,x,y,s,a,p):heart(im,x,y,s,T6(p))
def m_estre(im,x,y,s,a,p):star5(im,x,y,s,a,T6(p))
def m_petalo(im,x,y,s,a,p):petal(im,x,y,s,a,T6(p))
def m_peine(im,x,y,s,a,p):pass
def m_nota(im,x,y,s,a,p):
    m=cir(x-s*.35,y+s*.6,s*.42,.8)|((X>x-s*.1)&(X<x+s*.12)&(Y>y-s)&(Y<y+s*.6))|pm([(x-s*.1,y-s),(x+s*.8,y-s*.6),(x+s*.7,y-s*.1),(x-s*.1,y-s*.5)]);gordo(im,m,p,1)
def m_nenu(im,x,y,s,a,p):
    m=(((X-x)/s)**2+((Y-y)/(s*.42))**2<1)&~pm([(x,y),(x+s*1.2,y-s*.3),(x+s*1.2,y+s*.1)]);gordo(im,m,[(20,80,40),(58,150,66),(120,206,90),(210,250,170)],1)
def m_nube(im,x,y,s,a,p):
    M=np.zeros((H,W),bool)
    for u,v,r in((-.8,.15,.55),(0,-.15,.75),(.8,.15,.55),(.3,.3,.6),(-.4,.3,.6)):M|=cir(x+u*s,y+v*s,r*s)
    im[grow(M)]=p[1];im[M]=p[3];im[M&~sft(M,-1,-2)]=p[2]
def M_(im,n,x,y,s,a,p):
    if s<1.6:disc(im,x,y,max(1,int(s)),p[2]);return
    if n.startswith('@'):   # cabeza chiquita
        blit(im,cab(n[1:],'ch',1),x,y);return
    globals()['m_'+n](im,x,y,s,a,p)
# ---------------------------------------------------------------- piezas de escena. t0 en cuadros
def polvo(im,x,y,j,T,n,R,p,sd=0,g=16,mo=None,z=(3,6),up=0):
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T
    for i in range(n):
        a=q.uniform(0,TAU) if not up else -pi/2+q.uniform(-1.2,1.2);d=R*q.uniform(.35,1.05)*eo(k*1.25);xx=x+cos(a)*d;yy=y+sin(a)*d*.8+g*k*k;vi=q.uniform(.6,1);r=q.uniform(-6,6)
        if k>vi:continue
        s=q.uniform(*z)*(1-(k/vi)**2*.8)
        if mo and i%2==0:M_(im,mo,xx,yy,s,r*k+i,p)
        elif i%3==0:estrella(im,xx,yy,s*1.5,WH if j%4<2 else p[3],p[1])
        else:disc(im,xx,yy,2 if s>3 else 1,p[1+i%3])
def anillo(im,x,y,j,T,R,p,sq=1):
    if 0<=j<T:k=j/T;m=ring(x,y,R*(.25+.85*eo(k*1.2)),max(1.2,R*.14*(1-k)),sq);im[grow(m)]=p[0];im[m]=p[2] if k<.5 else p[1]
def pum(im,x,y,j,R,p,sd=0,mo=None,sq=1,g=18,n=14):   # golpe completo
    if j<0:return
    if j<14:burbujas(im,x,y,R*.62,j,p6(p),sd,14,8) if R>16 else None
    anillo(im,x,y,j,9,R*1.25,p,sq)
    if j<3:s=(1,1.3,.8)[j]*R;q=random.Random(sd);P_=[(x+cos(i*pi/9+.2)*s*(q.uniform(.9,1.3) if i%2==0 else .42),y+sin(i*pi/9+.2)*s*(q.uniform(.85,1.2) if i%2==0 else .4)) for i in range(18)];pinta(im,pm(P_),(WH,p[2],p[3])[j],(p[2],WH,p[1])[j])
    polvo(im,x,y,j-1,18,n,R*1.55,p,sd+3,g,mo)
def p6(p):return [p[0],p[1],p[2],p[3],p[1],p[5] if len(p)>5 else tuple(int(c*.6) for c in p[1])]
def zarpa(im,x,y,j,R,p,fl=1,n=3,T=13,w=None,a=.62):   # zarpazo: tajos que crecen como el de Rider
    if not 0<=j<T+n:return
    for i in range(n):
        o=(i-(n-1)/2)*R*.46;c,s=cos(a),sin(a);nx,ny=-s*fl,c;L=R*(1.05 if i==n//2 else .86);xa,ya=x+nx*o*fl-c*L*fl,y+o*.62*c-s*L;xb,yb=x+nx*o*fl+c*L*fl,y+o*.62*c+s*L
        tajo(im,('line',xa,ya,xb,yb),j-i*.6,T,T5(p),(w or R*.42),i*7+int(x),.42,1.3,4,8,10,.14)
def cae(im,mo,x,y,j,tp,s,p,alto=90,dx=-26,gira=.5,al=None):   # cae y llega en tp
    if j<0 or j>tp:return
    k=(j/tp)**1.7 if tp else 1;xx,yy=x+dx*(1-k),y-alto*(1-k)
    if j>2:
        for z in(1,2,3):q=((max(0,j-z*1.3))/tp)**1.7;M=line((x+dx*(1-q),y-alto*(1-q)),(xx,yy),max(.7,s*.34/z));im[M]=p[3 if z==1 else 2 if z==2 else 1]
    M_(im,mo,xx,yy,s,j*gira,p)
def cabeza(im,i,x,y,j,th,p,modo='muerde',sd=0,grande='gi',fl=0,salida=12):
    """la cabeza gigante: brota chica, crece, y en th cierra la boca (o cae) sobre los enemigos. y = piso"""
    e=th-j
    if e>22 or modo!='cae' and e>16 or j>th+salida:return
    ch,gr,gi=cab(i,'ch',1),cab(i,'gr',1),cab(i,grande,1);h=gi.shape[0]
    if modo=='cae':
        y0=h+3;dy=max(0,y-y0)   # asoma arriba completa, se queda viendo y cae de panzazo
        if e>22:return
        if e>19:blit(im,ch,x,y0-h*.35,1,1,fl,1);return
        if e>16:blit(im,gr,x,y0-h*.2,1,1,fl,1);return
        if e>7:blit(im,gi,x,y0+(1 if e%4<2 else 0),1,1,fl,1);return
        if e>0:
            k=(1-e/7)**2
            for q in(-1,0,1):m=line((x+q*34,y0+dy*k-h*.6-34*k),(x+q*34,y0+dy*k-h*.5),1.2);im[m]=p[3]
            blit(im,gi,x,y0+dy*k,.96,1.03,fl,1);return
    elif modo=='brota':
        if e>0:
            k=eo((16-e)/9);yy=y+h*(1-k);t=im.copy();blit(im,gi,x,yy+2,1,1,fl,1);im[int(y)+1:]=t[int(y)+1:];return
    elif modo=='pasa':   # entra corriendo por la izquierda
        w=gi.shape[1];x0=w/2+2
        if e>13:blit(im,ch,x0-20,y,1,1,fl,1);return
        if e>10:blit(im,gr,x0-10,y,1,1,fl,1);return
        if e>7:blit(im,gi,x0,y,1.0,.94 if e==10 else 1,fl,1);return
        if e>0:
            k=(1-e/7)**1.5;xx=x0+(x-x0)*k
            for q in(.2,.45,.7):m=line((max(2,xx-w*.5-26*k-6),y-h*q),(xx-w*.4,y-h*q),1.3);im[m]=p[3]
            polvo(im,max(16,xx-w*.4),y-3,3,9,6,14,p,int(j),-4);blit(im,gi,xx,y-abs(sin((7-e)*.9))*6,1,.98,fl,1);return
    else:
        if e>12:blit(im,ch,x,y-h*.2,1,1,fl,1);return
        if e>9:blit(im,gr,x,y,1,1,fl,1);return
        if e>1:o=(0,3)[(j//2)%2] if e<6 else 0;blit(im,gi,x,y-o-(4 if e<4 else 0),1.,1.+(.05 if e<4 else 0),fl,1);return
        if e>0:blit(im,gi,x,y-6,.95,1.1,fl,1);return
    d=j-th;c=cab(i,grande,0)
    if d<3:blit(im,c,x,y,1.14,.80,fl,1)
    elif d<6:blit(im,c,x,y,.97,1.05,fl,1)
    elif d<salida-3:blit(im,c,x,y-(1 if d%4<2 else 0),1,1,fl,1)
    else:blit(im,cab(i,'gr',0),x,y-(d-salida+3)*4,1,1,fl,1)
def lluvia(im,mo,j,t0,t1,n,xs,y,p,s=(5,8),sd=0,T=11,alto=110,pumR=0,gira=.5,dx=-22):
    q=random.Random(sd)
    for i in range(n):
        a=t0+(t1-t0)*i/max(1,n-1)+q.uniform(-1.5,1.5);x=q.uniform(*xs);z=q.uniform(*s);yy=y-q.uniform(0,18);t=j-a
        if 0<=t<=T:cae(im,mo,x,yy,int(t),T,z,p,alto,dx,gira)
        elif T<t<T+9:(pum(im,x,yy,int(t-T-1),pumR,p,i,None,1,10,6) if pumR else polvo(im,x,yy,int(t-T-1),9,5,z*2.4,p,i,8))
def corre(im,i,j,t0,n,y,p,vel=9,sd=0,t='ch',sep=5,fl=0):   # estampida de cabecitas
    q=random.Random(sd);L=[]
    for k in range(n):L.append((y-q.uniform(0,30),t0+k*sep/2+q.uniform(-1,1),q.uniform(.85,1.2),q.random()*6))
    for yy,a,v,f in sorted(L):
        u=j-a;x=17+u*vel*v
        if u<0 or x>W+30:continue
        if u<3 or x>W-17:
            if u<3:polvo(im,18,yy-8,int(u)+2,9,6,13,p,int(a),-4)
            elif x<W+6:polvo(im,W-18,yy-8,int((x-W+17)/vel)+1,8,6,13,p,int(a),-4)
            continue
        b=abs(sin(u*.62+f));blit(im,cab(i,t,1 if int(u/4+f)%2 else 0),x,yy-b*11,1+(.1 if b<.2 else 0),1-(.14 if b<.2 else 0),fl,1)
        if b<.3 and x>6:polvo(im,x-12,yy,3,9,5,12,p,int(x),-6)
def orbita(im,mo,cx,cy,R,j,n,p,s=5,w=.22,sq=.4,frente=None,ph=0):
    for i in range(n):
        a=j*w+i*TAU/n+ph
        if frente is None or (sin(a)>0)==frente:M_(im,mo,cx+cos(a)*R,cy+sin(a)*R*sq,s*(1+.22*sin(a)),j*.3+i,p)
def aura(im,mo,j,N,p,at,sd=0,s=(3.4,6),n=12,x=None,y=None,R=30,id=None):   # aliada: anillo al pie, cosas que suben, brillo al curar
    x=W/2 if x is None else x;y=H-9 if y is None else y;g=gg(j,N,6,8)
    if g>.05:
        m=ring(x,y,R*g,2.2,.3);im[grow(m)]=p[0];im[m]=p[2];m=ring(x,y,R*.66*g,1.4,.3);im[m]=p[3]
    if id and 3<j<N-7:
        u=(j-3)%9/9;b=sin(u*pi);blit(im,cab(id,'ch',1 if j>at and (j//5)%2 else 0),x+30,y+6-b*9*(1 if j>5 else 0),1+(.1 if b<.2 else 0),1-(.12 if b<.2 else 0),0,1)
    q=random.Random(sd)
    for i in range(n):
        t=j-q.uniform(1,N*.5);l=q.uniform(17,26);xx=x+q.uniform(-1,1)*R*.95
        if 0<=t<l:k=t/l;M_(im,mo,xx+sin(t*.3+i)*3,y-4-k*q.uniform(60,96),q.uniform(*s)*min(1,.4+k*4)*(1 if k<.75 else (1-k)*4),t*.16+i,p)
    e=j-at
    if 0<=e<12:anillo(im,x,y-42,e,10,34,p);[estrella(im,x+cos(z)*(10+e*3.4),y-42+sin(z)*(10+e*3.4),9*(1-e/12),WH,p[2]) for z in np.arange(0,TAU,TAU/8)]
def piso(im,y):im[int(y)+1:]=G
# ---------------------------------------------------------------- plantillas
FPS=20
def F(t,f=FPS):return int(round(t*f))
def proy(mo,p,s=15,gira=.45,rec=0,tr_=None,sd=1,fin=None,cabz=None):
    def fn(im,f):
        cx,cy=W-46,H/2;k=min(1,f/11);e=f-15
        if f<16:
            z=s*(.5+.5*eo(k));q=random.Random(sd)
            for i in range(9):
                u=((f*.11+i/9)%1);d=u*70*min(1,(f+2)/9);yy=cy+sin(i*2.4+f*.5)*z*.55*(1-u*.4)
                if d>4:M_(im,tr_ or mo,cx-z*.4-d,yy,max(1.2,z*.34*(1-u)),f*.4+i,p)
            for i in(-1,0,1):L=26*min(1,f/8)*(1.2 if i==0 else .8);m=line((cx-z*.5-L,cy+i*z*.5),(cx-z*.4,cy+i*z*.42),max(.8,z*.09));im[m]=p[2+(i==0)]
            if cabz:blit(im,cab(cabz,'ch',1),cx,cy+sin(f*.8)*1.5)
            else:M_(im,mo,cx,cy,z,(f*gira if not rec else rec-1),p)
        else:(fin or pum)(im,cx+6,cy,e-1,24,p,sd,tr_ or mo)
    return fn
def tajop(p,mo,sd=3,sq=1.02,R=34,w=27):   # basico de espada: crece como el de Rider
    def fn(im,f):
        cx,cy=W-49,H/2;k=.55+.45*eo(f/11);tajo(im,('arc',cx-31*k,cy,R*k,1.8,-1.8,sq),f,27,T5(p),w*k,sd,.6,1.3,5,18,16,.12);q=random.Random(sd)
        for i in range(5):
            u=(f*.09+i/5)%1
            if f<20:M_(im,mo,cx-20-u*62,cy+q.uniform(-26,26),5*(1-u*.7),f*.5+i,p)
        if f>=16:polvo(im,cx,cy,f-16,10,10,34,p,sd,8,mo)
    return fn
SP={}   # id -> (palabras) ; cada valor: dict(a=(w,h,n,z,fn), s=..., u=...)
