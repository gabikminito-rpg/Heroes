"""efectos finos de Claude (heroe de temporada): trazos delgados de luz dibujados con cairo y pasados a pixel.
   python3 claude_fx.py [lamina...]   -> game/cl_<k>.webp y /tmp/cl/fx_<k>.png (muestra)
   1 pixel de la lamina = 2/3 de pixel del juego (se dibuja con sc 2/3): por eso se ven delgados y nitidos.
   vf vh vr vd = balas en vuelo · f h r d = golpes · x = Explosion · g, k = rosa de los vientos y su aro de afuera (un cuadro: el juego los gira) · c = destello y chispas de oro que van con ella · s = calavera · u = galeon"""
import os,sys,math,random,subprocess
import numpy as np,cv2,cairocffi as cairo
from PIL import Image
E=1.5;TAU=2*math.pi;pi=math.pi;sin,cos=math.sin,math.cos
#        k: ancho, alto (en px del juego), cuadros
TAM=dict(vf=(150,48,12),vh=(150,48,12),vr=(150,48,12),vd=(150,48,12),f=(200,216,28),h=(200,216,32),r=(200,200,26),d=(200,216,30),x=(290,300,30),g=(300,300,1),k=(300,300,1),c=(300,300,20),s=(156,170,40),u=(340,236,14))
COL=dict(s=232,u=240,g=232,k=200)      # colores por lamina
cl=lambda v,a=0.,b=1.:max(a,min(b,v));eo=lambda k,n=3:1-(1-cl(k))**n;ei=lambda k,n=2:cl(k)**n;ss=lambda k:(lambda q:q*q*(3-2*q))(cl(k));hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
#      sombra     cuerpo     claro      nucleo
FU=[hx(c) for c in('#a8160e','#f2501a','#ffab2e','#fff6cf')]
HI=[hx(c) for c in('#1b3fae','#2f8cf0','#86e0ff','#ffffff')]
VE=[hx(c) for c in('#0d6a3c','#23b45c','#a6f06a','#fbffe6')]
OR=[hx(c) for c in('#8f4a08','#e8961a','#ffd75a','#fffbe2')]
AZ=[hx(c) for c in('#142a78','#3a62c8','#9cc4f8','#ffffff')]
class Hoja:
    """un cuadro: capa de luz (se difumina en escalones) y capa de trazos"""
    def __init__(s,w,h):
        s.w,s.h=int(w*E),int(h*E);s.S=cairo.ImageSurface(cairo.FORMAT_ARGB32,s.w,s.h);s.c=cairo.Context(s.S);s.c.scale(E,E);s.L=cairo.ImageSurface(cairo.FORMAT_ARGB32,s.w,s.h);s.l=cairo.Context(s.L);s.l.scale(E,E)
    def poli(s,P,col,a=1,g=None,ca=1):
        if len(P)<3 or a<=0:return
        for c,al in((s.c,a),(s.l,(g or 0)*a)):
            if al<=0:continue
            c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(*col[:3],cl(al));c.fill()
    def disco(s,x,y,r,col,a=1,g=0):
        if r<=0 or a<=0:return
        for c,al in((s.c,a),(s.l,g*a)):
            if al>0:c.arc(x,y,r,0,TAU);c.set_source_rgba(*col[:3],cl(al));c.fill()
    def luz(s,x,y,r,col,a=.6):
        """resplandor redondo suave"""
        if r<=0 or a<=0:return
        G=cairo.RadialGradient(x,y,0,x,y,r)
        for q,k in((0,1),(.35,.55),(.7,.16),(1,0)):G.add_color_stop_rgba(q,*col[:3],a*k)
        s.l.set_source(G);s.l.arc(x,y,r,0,TAU);s.l.fill()
    def cinta(s,P,w,p,a=1,g=.5,fin=(1,1)):
        """trazo de pincel: P puntos, w ancho (numero o funcion de 0..1); se afila en las puntas y lleva 3 tonos"""
        n=len(P)
        if n<3 or a<=0:return
        N=[]
        for i in range(n):
            A,B=P[max(0,i-1)],P[min(n-1,i+1)];dx,dy=B[0]-A[0],B[1]-A[1];L=math.hypot(dx,dy) or 1;N.append((-dy/L,dx/L))
        def W(u):
            z=w(u) if callable(w) else w*sin(pi*min(1,max(0,u)))**.75
            return max(0,z)
        # filo: la luz va cargada a un lado y la sombra al otro, y las puntas quedan claras
        for lo,hi,c,al,rec in((-1,1,p[0],.92,0),(-.82,.62,p[1],1,.02),(-.80,.12,p[2],1,.05),(-.70,-.28,p[3],1,.10)):
            I,D=[],[]
            for i,(x,y) in enumerate(P):
                u=i/(n-1);h=W(u)*.5*(cl((u-rec*.5)/.06)*cl((1-rec-u)/.10) if rec else 1);I.append((x+N[i][0]*h*lo,y+N[i][1]*h*lo));D.append((x+N[i][0]*h*hi,y+N[i][1]*h*hi))
            s.poli(I+D[::-1],c,a*al,g if lo==-1 else 0)
    def raya(s,x0,y0,x1,y1,w,p,a=1,g=.4):
        """rayita afilada de las dos puntas"""
        L=math.hypot(x1-x0,y1-y0)
        if L<.5 or a<=0:return
        nx,ny=-(y1-y0)/L*w/2,(x1-x0)/L*w/2;mx,my=x0+(x1-x0)*.62,y0+(y1-y0)*.62
        s.poli([(x0,y0),(mx+nx,my+ny),(x1,y1),(mx-nx,my-ny)],p[1],a,g);s.poli([(x0+(x1-x0)*.2,y0+(y1-y0)*.2),(mx+nx*.45,my+ny*.45),(x1,y1),(mx-nx*.45,my-ny*.45)],p[3],a)
    def aro(s,x,y,r,w,p,a=1,sq=1,g=.35,cor=None,rot=0):
        """circulo fino; cor=(n,lleno) lo parte en n arcos"""
        if r<=1 or a<=0:return
        T=[(0,TAU)] if not cor else [(rot+i*TAU/cor[0],rot+(i+cor[1])*TAU/cor[0]) for i in range(cor[0])]
        for a0,a1 in T:
            for c,ww,co,al in((s.l,w*2,p[1],g*a),(s.c,w,p[1],a),(s.c,w*.45,p[3],a)):
                c.save();c.translate(x,y);c.scale(1,sq);c.new_sub_path();c.arc(0,0,r,a0,a1);c.restore();c.set_line_width(ww);c.set_source_rgba(*co,cl(al));c.stroke()
    def estrella(s,x,y,r,p,a=1,rot=0,n=4,g=.6):
        if r<.6 or a<=0:return
        P=[(x+cos(rot+i*pi/n)*(r if i%2==0 else r*.13),y+sin(rot+i*pi/n)*(r if i%2==0 else r*.13)) for i in range(n*2)]
        s.poli(P,p[2],a,g);s.poli([(x+(q-x)*.62,y+(z-y)*.62) for q,z in P],p[3],a)
    def listo(s,des=0):
        A=lambda S:np.frombuffer(S.get_data(),np.uint8).reshape(s.h,s.w,4)[...,[2,1,0,3]].astype(np.float32)/255
        T=A(s.S);L=A(s.L);G=cv2.GaussianBlur(L,(0,0),2.2*E)*.75
        g2=cv2.resize(cv2.GaussianBlur(cv2.resize(L,(max(1,s.w//3),max(1,s.h//3)),interpolation=cv2.INTER_AREA),(0,0),2.6*E),(s.w,s.h),interpolation=cv2.INTER_LINEAR);G=np.minimum(1,G+g2*.7)
        O=T+G*(1-T[...,3:]);al=O[...,3];C=O[...,:3]/np.maximum(al,1e-4)[...,None];y,x=np.mgrid[0:s.h,0:s.w];B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[y%4,x%4]/16-.47
        d=np.minimum(np.minimum(x+1,s.w-x),np.minimum(y+1,s.h-y))/14;al=al*np.clip(d,0,1)
        if des>0:al=al*(BR[:s.h,:s.w]>des)
        q=np.where(T[...,3]>.02,np.round(al*8)/8,np.floor(al*6+.35)/6);q[al>.9]=1;q[q<.1]=0;C=np.clip(np.where((T[...,3]>.02)[...,None],np.round(C*20)/20,np.round(C*9)/9),0,1);return np.dstack([C*(q>0)[...,None],q])
BR=cv2.resize(np.random.default_rng(3).random((400,400)).astype(np.float32),(800,800),interpolation=cv2.INTER_NEAREST)
R=lambda sd:random.Random(sd)
def espiral(x,y,r0,r1,a0,giro,n=34,sq=1):return[(x+cos(a0+giro*u)*(r0+(r1-r0)*u),y+sin(a0+giro*u)*(r0+(r1-r0)*u)*sq) for u in[i/(n-1) for i in range(n)]]
def chispas(h,x,y,rad,t,p,n,sd,w=1.7,cae=18,l0=.5,arr=0):
    """lluvia de rayitas finas que salen y se apagan"""
    q=R(sd)
    for i in range(n):
        a=q.uniform(0,TAU);v=rad*q.uniform(.45,1.12);d=q.uniform(0,.12);l=q.uniform(l0,1);u=(t-d)/l
        if not 0<u<1:continue
        f=lambda z:(x+cos(a)*v*eo(z*1.15),y+sin(a)*v*eo(z*1.15)+cae*z*z-arr*z);A,B=f(max(0,u-.16*(1-u))),f(u);h.raya(*A,*B,w*(1-u)**.5,p,1-ei(u,4))
def polvo(h,x,y,rad,t,p,n,sd,arr=30):
    """motas y estrellitas que flotan"""
    q=R(sd)
    for i in range(n):
        a=q.uniform(0,TAU);r=rad*math.sqrt(q.random());o=q.random()*.35;l=q.uniform(.45,.65);u=(t-o)/l;z=q.random()
        if not 0<u<1:continue
        X,Y=x+cos(a)*r+sin(u*5+i)*3,y+sin(a)*r-arr*u*q.uniform(.4,1);b=sin(pi*u)
        if z<.4:h.estrella(X,Y,(3+5*q.random())*b,p,1)
        else:h.disco(X,Y,.55+.8*q.random()*b,p[2] if z<.75 else p[3],b,.5)
# ---------------------------------------------------------------- piezas
def lengua(h,x,y,al,an,p,f,a=1,lad=1,cur=.5,g=.5):
    """llama delgada que sube y se enrosca"""
    P=[(x+lad*(cur*al*.34*sin(u*pi*1.15+f)*u+an*.2*sin(u*7-f*2.2)*u),y-al*u) for u in[i/21 for i in range(22)]];h.cinta(P,lambda u:an*(.42+1.15*sin(pi*min(1,u*1.05+.10))**1.2)*(1-u)**.55,p,a,g)
def cristal(h,x,y,a,l,w,g=1,al=1):
    """aguja de hielo de dos caras"""
    l*=g
    if l<3:return
    u,v=cos(a),sin(a);Q=lambda s,t:(x+u*l*s-v*w*t,y+v*l*s+u*w*t);h.poli([Q(0,-.5),Q(.74,-1),Q(1,0),Q(.68,1),Q(0,.5)],HI[0],al,.45);h.poli([Q(0,-.38),Q(.74,-.80),Q(.975,0),Q(.70,.10),Q(0,.06)],HI[2],al);h.poli([Q(0,.06),Q(.70,.10),Q(.975,0),Q(.68,.80),Q(0,.38)],HI[1],al);h.poli([Q(.10,-.30),Q(.72,-.66),Q(.72,-.40),Q(.10,-.14)],HI[3],al);h.raya(*Q(.62,.08),*Q(.99,0),1,HI,al,0)
def copo(h,x,y,r,g,rot,p,a=1,w=1.7):
    """copo de nieve de 6 brazos que se va dibujando (g 0..1)"""
    if g<=0 or a<=0:return
    for i in range(6):
        b=rot+i*TAU/6;P=lambda s,o=0:(x+cos(b)*r*s-sin(b)*o,y+sin(b)*r*s+cos(b)*o);G=cl(g*1.5);h.raya(*P(.05),*P(G),w*1.25,p,a,.5)
        for s,l in((.30,.24),(.50,.34),(.70,.24),(.86,.12)):
            k=cl((g*1.5-s)/.35)
            if k>0:
                for d in(-1,1):A=P(s);z=b+d*pi/3;h.raya(*A,A[0]+cos(z)*r*l*k,A[1]+sin(z)*r*l*k,w,p,a,.3)
        if g>.55:
            z=cl((g-.55)/.3);c=P(1.03);h.estrella(*c,6*z,p,a,b)
            for d in(-1,1):A=P(.26);B=(x+cos(b+d*pi/6)*r*.30,y+sin(b+d*pi/6)*r*.30);h.raya(*A,A[0]+(B[0]-A[0])*z,A[1]+(B[1]-A[1])*z,w*.8,p,a,0)
def moneda(h,x,y,r,t,a=1):
    c=abs(cos(t));w=max(.9,r*c)
    for k,co in((1.18,hx('#5a2a06')),(1,OR[1]),(.80,OR[2])):
        for C,al in((h.c,a),(h.l,.3*a if k>1.1 else 0)):
            if al:C.save();C.translate(x,y);C.scale(w*k+(.4 if k>1 else 0),r*k);C.arc(0,0,1,0,TAU);C.restore();C.set_source_rgba(*co,al);C.fill()
    if c>.35:h.raya(x-w*.35,y-r*.55,x-w*.35,y+r*.3,1.1,[OR[2],OR[3],OR[3],OR[3]],a,0);h.raya(x+w*.12,y-r*.4,x+w*.12,y+r*.42,1.3,[OR[0]]*4,a,0)
def monedas(h,x,y,t,n,sd,rad=90,alto=120,piso=None):
    q=R(sd)
    for i in range(n):
        a=q.uniform(-pi*.94,-pi*.06);v=q.uniform(.5,1);l=q.uniform(.78,1);o=q.uniform(0,6);r=q.uniform(2.4,4.6);u=t/l
        if not 0<u<1:continue
        X=x+cos(a)*rad*v*eo(u*1.3);Y=y+sin(a)*alto*v*u*2.3+alto*2.1*u*u
        if piso and Y>piso:Y=piso-abs(sin((Y-piso)*.09))*5
        moneda(h,X,Y,r,o+t*17,1-ei(u,5))
        if (i*7+int(t*22))%9==0:h.estrella(X+1.5,Y-2,5.5,OR)
def rosa(h,x,y,r,g,rot,p,a=1,gira=0):
    """rosa de los vientos en filigrana de oro: aros con marcas, 16 puntas de dos caras; g 0..1 la dibuja"""
    if g<=0 or a<=0:return
    k=eo(g*1.25);h.luz(x,y,r*1.05,p[1],.34*a*k)
    for f,w,c in((.99,1.5,None),(.92,.8,None),(.80,.9,(24,.55)),(.47,1.2,None),(.41,.7,(12,.6))):h.aro(x,y,r*f*k,w,p,a*cl(g*2),1,.3,c,gira*(1 if f>.6 else -1.6))
    for i in range(72):
        if i/72>g*1.4:break
        b=rot+i*TAU/72;L=.055 if i%9 else .0
        if L:h.raya(x+cos(b)*r*.985*k,y+sin(b)*r*.985*k,x+cos(b)*r*(.955 if i%3 else .925)*k,y+sin(b)*r*(.955 if i%3 else .925)*k,.8,p,a,0)
    for n,L,w,o in((8,.62,.075,pi/8),(4,.80,.10,pi/4),(4,1.13,.125,0)):
        G=eo(cl((g-(.10 if n==8 else .18 if o else .26))/.42),4)
        for i in range(n):
            b=rot+o+i*TAU/n if n<8 else rot+pi/8+i*TAU/8;T=(x+cos(b)*r*L*G,y+sin(b)*r*L*G)
            for d,c in((-1,p[2]),(1,p[0])):
                M=(x+cos(b+d*pi/(8 if n<8 else 16)*.99)*r*w*1.9*G,y+sin(b+d*pi/(8 if n<8 else 16)*.99)*r*w*1.9*G);h.poli([(x,y),M,T],c,a,.35);h.raya(*M,*T,.8,[p[3]]*4 if d<0 else [p[1]]*4,a,0)
            h.raya(x,y,*T,.8,[p[3]]*4,a,0)
    h.disco(x,y,r*.075*k,p[0],a,.4);h.disco(x,y,r*.055*k,p[3],a)
def rayos(h,x,y,r0,r1,n,rot,p,a=1,w=1.6,sd=1):
    q=R(sd)
    for i in range(n):b=rot+i*TAU/n;L=q.uniform(.6,1);h.raya(x+cos(b)*r0,y+sin(b)*r0,x+cos(b)*(r0+(r1-r0)*L),y+sin(b)*(r0+(r1-r0)*L),w,p,a,.4)
def golpe(h,x,y,t,p,r,sd=0):
    """el instante del impacto: destello delgado en cruz, no una mancha"""
    if 0<=t<.2:
        k=t/.2;a=1-k*k;h.luz(x,y,r*.95,p[2],.95*a);h.estrella(x,y,r*(.55+.85*eo(k*2)),p,a,.12);h.estrella(x,y,r*(.35+.4*eo(k*2)),p,a,.12+pi/4);rayos(h,x,y,r*.25+r*.5*k,r*(.7+.75*k),18,sd,p,a,2.2,sd+3)
# ---------------------------------------------------------------- balas en vuelo (la punta a la derecha)
def v_(k,h,f):
    y,x=24,122;w=f/12*TAU
    p=dict(f=FU,h=HI,r=VE,d=OR)[k];h.luz(x-6,y,20,p[1],.75);h.luz(x-34,y,22,p[1],.35)
    for i in range(3 if k!='h' else 2):                     # listones que se trenzan atras
        P=[(x-2-u*106,y+sin(u*9-w+i*TAU/3)*(1.5+9.5*u*(1.25-u*.6))) for u in[z/39 for z in range(40)]];h.cinta(P,lambda u:(3.6 if i==0 else 2.4)*(1-u)**.7*min(1,u*9+.3),p,1-.25*i,.45)
    h.raya(x-92,y,x+4,y,3.4,p,1,.7)
    if k=='f':
        for i in range(5):u=(f/12+i/5)%1;lengua(h,x-8-u*54,y+(3 if i%2 else -3),13*(1-u*.6),4*(1-u),FU,w+i,1-u,1 if i%2 else -1)
        h.cinta([(x+15,y),(x+8,y-3.5),(x-4,y-5),(x-15,y)],5,FU,1,.6);h.cinta([(x+15,y),(x+8,y+3.5),(x-4,y+5),(x-15,y)],5,FU,1,.6);h.disco(x,y,4.4,FU[2],1,.8);h.disco(x+1,y,2.8,FU[3])
    elif k=='h':
        cristal(h,x-24,y,0,48,5.4);cristal(h,x-14,y,.5,17,2.6);cristal(h,x-14,y,-.5,17,2.6)
        for i in range(4):u=(f/12+i/4)%1;copo(h,x-26-u*72,y+(8+6*u)*(1 if i%2 else -1),5.5*(1-u*.6),1,w*.5+i,HI,1-u,.9)
    elif k=='r':
        h.disco(x,y,7,VE[0],1,.8);h.disco(x,y,5.6,VE[1]);h.disco(x+1.4,y-1.2,3.5,VE[2]);h.disco(x+2.4,y-2.2,1.5,VE[3])
        for i in range(2):h.cinta([(x+cos(a)*11.5*(1 if i else .6),y+sin(a)*11.5*(.6 if i else 1)) for a in[w*2+i*pi+z*.16 for z in range(16)]],2.2,VE,1,.5)
    else:
        moneda(h,x+1,y,8.6,.25*sin(w));h.aro(x+1,y,11.5,1,OR,.9,1,.5,(6,.5),w)
        for i in range(5):u=(f/12+i/5)%1;h.estrella(x-14-u*88,y+sin(i*2.6)*9*(.4+u),6*(1-u),OR,1,w)
    for i in range(7):u=(f/12*2+i/7)%1;h.disco(x-16-u*98,y+sin(i*5.1)*11*(.3+u),1.1*(1-u)+.3,p[3] if i%2 else p[2],1-u,.4)
# ---------------------------------------------------------------- golpes: (x,y) = centro, py = piso
def g_f(h,f):
    t=f/28;x,y,py=100,128,192;golpe(h,x,y,t,FU,64,1);k=cl((t-.04)/.24);ap=1-ei((t-.45)/.5,1.6) if t>.45 else 1
    h.luz(x,py,70*k,FU[1],.45*ap);h.luz(x,y,62*k,FU[1],.4*ap)
    for i,(r,o) in enumerate(((66,0),(50,.05))):h.aro(x,py,r*eo((t-o)/.3),1.5-.5*i,FU,ap,.24,.5,(9,.8) if i else None,t*3)
    for i in sorted(range(26),key=lambda i:sin(i*TAU/26+.2)): # corona de llamas en el piso, inclinadas todas hacia el mismo lado
        a=i*TAU/26+.2+t*.7;z=sin(a);q=.55+.45*abs(sin(i*2.7));lengua(h,x+cos(a)*62*eo(t/.25),py+z*15,(44 if z<0 else 32)*q*k*(1-.5*ei((t-.4)/.6)),7.5*q*ap,FU,t*13+i*1.7,ap*(.8 if z<0 else 1),1,.9,.6)
    for i in range(9):                                       # flor de fuego: listones que giran y suben
        a=i*TAU/9+t*4.2;u=eo((t-.03)/.4);P=[(x+cos(a+v*2.5)*(5+66*u*v**.85),y+26-52*u*v*.55-34*t*v+sin(a+v*2.5)*(4+42*u*v**.85)) for v in[z/33 for z in range(34)]];h.cinta(P,lambda v,i=i:(12 if i%2 else 7.5)*sin(pi*v**.62)**.9*ap,FU,ap,.5)
    h.luz(x,y+12,44*k,FU[2],.75*ap)
    chispas(h,x,y,96,t/.85,FU,38,5,1.9,26,.5,30);polvo(h,x,y+6,72,t,FU,30,9,64);return ei((t-.86)/.14)
def g_h(h,f):
    t=f/32;x,y,py=100,104,196;golpe(h,x,y+10,t,HI,60,2);ro=t>.62;b=(t-.62)/.38;k=eo((t-.03)/.22)
    q=R(8);C=[]
    for i in range(17):u=(i-8)/8;C.append((x+u*60,py-abs(u)*4+(i%2)*4,-pi/2+u*.80+q.uniform(-.06,.06),(96 if i%2==0 else 60)*(1-.45*abs(u))*q.uniform(.88,1.05),(6.4 if i%2==0 else 4.2),abs(u)*.10))
    h.luz(x,y+6,84*k,HI[1],.5*(1-ei(b)));h.luz(x,py,70*k,HI[2],.4*(1-ei(b)))
    if not ro:
        copo(h,x,y,72,cl((t-.02)/.34),t*.8,HI,1,1.9);h.aro(x,y,77*k,1,HI,.9,1,.3,(12,.6),-t*1.6)
        h.aro(x,py,70*k,1.5,HI,1,.2,.5);h.aro(x,py,58*k,.8,HI,.8,.2,.2,(16,.5),t)
        for X,Y,a,l,w,d in sorted(C,key=lambda c:c[1]):cristal(h,X,Y,a,l,w,eo((t-.05-d)/.16,4)*(1+.05*sin(min(1,(t-.05-d)/.3)*pi)))
        for i in range(9):X,Y,a,l,w,d=C[(i*5+2)%17];z=(t*2.6+i*.37)%1;h.estrella(X+cos(a)*l*(.3+.7*z),Y+sin(a)*l*(.3+.7*z),7*sin(pi*z)*k,HI)
    else:
        golpe(h,x,y+14,b*.6,HI,72,4);copo(h,x,y,72+34*eo(b),1,.5+b*.5,HI,1-ei(b,1.3),1.7*(1-b*.5));h.aro(x,y+10,96*eo(b*1.4),1.3,HI,1-b,1,.4);q=R(4)
        for i in range(34):
            X,Y,a,l,w,d=C[i%17];s=q.uniform(.3,1);z=a+q.uniform(-.7,.7);v=q.uniform(26,70)*eo(b*1.2);cristal(h,X+cos(a)*l*s+cos(z)*v,Y+sin(a)*l*s+sin(z)*v+46*b*b,z+b*5*(1 if i%2 else -1),l*.24*(1-b*.7),w*.42,1,1-ei(b,3))
    chispas(h,x,y+10,86,t/.5,HI,22,3,1.5,10);polvo(h,x,y+20,84,t,HI,40,6,40)
    if ro:chispas(h,x,y+14,98,b,HI,34,8,1.6,34)
    return ei((t-.9)/.1)
def g_r(h,f):
    t=f/26;x,y=100,100;golpe(h,x,y,t,VE,58,3);ap=1-ei((t-.5)/.5,1.5) if t>.5 else 1;h.luz(x,y,88*eo(t/.3),VE[1],.5*ap);h.luz(x,y,34*eo(t/.3),VE[2],.8*ap)
    for n,r,w,s,o in((9,86,10,1,.02),(9,60,6.5,-1,.07),(6,36,4.5,1,.12)):   # tres flores de listones que giran al reves una de otra
        u=eo((t-o)/.34)
        for i in range(n):
            a=i*TAU/n+s*t*4.4;h.cinta([(x+cos(a+s*v*1.7)*r*u*(.22+.78*v**.8),y+sin(a+s*v*1.7)*r*u*(.22+.78*v**.8)) for v in[z/27 for z in range(28)]],lambda v,w=w:w*sin(pi*v**1.25)**.9*ap,VE if i%3 else [OR[0],OR[1],OR[2],OR[3]],ap,.45)
    for i in range(3):                                       # ondas de resorte
        u=(t-.05-i*.10)/.55
        if 0<u<1:h.aro(x,y,(94-i*8)*eo(u),1.7*(1-u)+.5,VE,1-ei(u),1,.4)
    q=R(6)
    for i in range(16):                                      # hojitas
        a=q.uniform(0,TAU);v=q.uniform(40,96);u=(t-.05)/q.uniform(.6,.95)
        if 0<u<1:
            X,Y=x+cos(a+u*1.4)*v*eo(u),y+sin(a+u*1.4)*v*eo(u);b=a+u*8;z=8*(1-u*.6);h.cinta([(X-cos(b)*z,Y-sin(b)*z),(X+sin(b)*z*.22,Y-cos(b)*z*.22),(X+cos(b)*z,Y+sin(b)*z)],4.2*(1-u*.5),VE,1-ei(u,3),.3)
    chispas(h,x,y,94,t/.8,VE,28,5,1.6,0);polvo(h,x,y,78,t,VE,24,2,12);return ei((t-.88)/.12)
def g_d(h,f):
    t=f/30;x,y,py=100,110,196;golpe(h,x,y,t,OR,66,5);ap=1-ei((t-.55)/.45,1.6) if t>.55 else 1
    rayos(h,x,y,20,96*eo(t/.25),28,t*.7,OR,.75*ap,1.5,4);
    h.aro(x,py,66*eo(t/.3),1.4,OR,ap,.22,.5);h.aro(x,py,52*eo(t/.36),.8,OR,ap*.8,.22,.2,(14,.55),t*2)
    monedas(h,x,y,(t-.05)/.95,24,5,92,82,205);chispas(h,x,y,96,t/.75,OR,34,7,1.7,20);polvo(h,x,y,84,t,OR,34,3,40);return ei((t-.9)/.1)
def g_x(h,f):
    """fuego y hielo: dos espirales que se persiguen y revientan en un copo en llamas"""
    t=f/34;x,y,py=145,150,264;golpe(h,x,y,t,FU,104,1);ap=1-ei((t-.52)/.48,1.5) if t>.52 else 1;u=eo((t-.01)/.36)
    h.luz(x-34,y,104*u,FU[1],.55*ap);h.luz(x+34,y,104*u,HI[1],.55*ap);h.luz(x,y,62*u,(1,1,.96),.95*ap)
    for i,r in enumerate((122,104)):h.aro(x,py,r*eo(t/.32),1.6-.6*i,HI if i else FU,ap,.2,.5,(14,.6) if i else None,t*2.4)
    for i in range(13):z=(i-6)/6;cristal(h,x+z*106,py+8-abs(z)*7,-pi/2+z*.75,(58 if i%2==0 else 38)*(1-.25*abs(z)),(6 if i%2==0 else 4),eo((t-.05-abs(z)*.08)/.16,4)*(1-ei((t-.6)/.35)),1)
    for n in range(12):                                      # doce listones, uno de lumbre y uno de hielo
        a=n*TAU/12-t*4.6;p=FU if n%2 else HI;h.cinta([(x+cos(a-v*2.7)*122*u*(.10+.90*v**.9),y+sin(a-v*2.7)*112*u*(.10+.90*v**.9)-10*t) for v in[z/43 for z in range(44)]],lambda v,n=n:(17 if n%4<2 else 9)*sin(pi*v**1.05)**.95*ap,p,ap,.5)
    copo(h,x,y-6,92*eo(t/.3),cl(t/.36),-t*1.1,HI,ap,2)
    for i in range(3):
        z=(t-.03-i*.09)/.5
        if 0<z<1:h.aro(x,y,(140-i*14)*eo(z),2*(1-z)+.5,(FU,HI,FU)[i],1-ei(z),1,.5)
    chispas(h,x,y,142,t/.8,FU,54,5,2.1,30,.5,24);chispas(h,x,y,138,(t-.04)/.8,HI,50,9,1.9,34);polvo(h,x,y,120,t,FU,36,2,60);polvo(h,x,y,124,t,HI,40,7,30);return ei((t-.88)/.12)
def g_g(h,f):rosa(h,150,150,122,1,0,OR);return 0
def g_k(h,f):
    x=y=150;rayos(h,x,y,112,144,48,0,OR,.85,1.6,6);h.aro(x,y,126,1.2,AZ,1,1,.6,(8,.72));h.aro(x,y,132,.8,OR,.85,1,.3,(48,.4))
    for i in range(8):a=i*TAU/8+.36;h.estrella(x+cos(a)*126,y+sin(a)*126,11,AZ if i%2 else OR,1,a)
    return 0
def g_c(h,f):
    t=f/20;x=y=150;golpe(h,x,y,t*.8,OR,112,2);chispas(h,x,y,142,t,OR,50,5,1.9,10);polvo(h,x,y,124,t,OR,44,3,34)
    for o in(0,.12):h.aro(x,y,140*eo((t-o)/.6),2*(1-cl((t-o)/.7))+.3,OR,1-ei((t-o)/.8),1,.5) if o<t<o+.8 else None
    return ei((t-.9)/.1)
def craneo(h,x,y,s,abre,p,az,a=1,ojo=1,panu=1,huesos=1):
    """calavera pirata fina: oro con luz de arriba, contorno delgado y pañoleta con lunares"""
    lin=hx('#3c1a06');C=h.c
    def forma(fn,rell,o=1.3,gl=.35):
        fn(C);C.set_source_rgba(*lin,a);C.set_line_width(o*2);C.set_line_join(cairo.LINE_JOIN_ROUND);C.stroke_preserve();C.set_source(rell);C.fill()
        if gl:fn(h.l);h.l.set_source_rgba(*p[1],gl*a);h.l.fill()
    def deg(y0,y1,c):
        G=cairo.LinearGradient(x-s*.5,y0,x+s*.4,y1);[G.add_color_stop_rgba(q,*k,a) for q,k in c];return G
    oro=lambda y0,y1:deg(y0,y1,((0,p[3]),(.28,p[2]),(.62,p[1]),(1,p[0])))
    if huesos:
        for d in(-1,1):
            A,B=(x-d*s*1.62,y+s*1.28),(x+d*s*1.62,y-s*.52);b=math.atan2(B[1]-A[1],B[0]-A[0]);L=math.hypot(B[0]-A[0],B[1]-A[1]);w=s*.105
            def hueso(c):
                c.save();c.translate(*A);c.rotate(b);c.new_path();c.move_to(0,-w);c.line_to(L,-w);c.arc(L+w*.7,-w*1.25,w*1.35,pi*.75,pi*.35+TAU);c.arc(L+w*.7,w*1.25,w*1.35,-pi*.35,pi*.75+pi*.5);c.line_to(0,w);c.arc(-w*.7,w*1.25,w*1.35,-pi*.25,pi*1.35);c.arc(-w*.7,-w*1.25,w*1.35,pi*.65,pi*1.75+.4);c.close_path();c.restore()
            forma(hueso,oro(y-s*.7,y+s*1.4))
    m=abre*s*.36
    def mand(c):c.new_path();c.move_to(x-s*.52,y+s*.62+m*.5);c.curve_to(x-s*.52,y+s*1.28+m,x-s*.24,y+s*1.36+m,x,y+s*1.36+m);c.curve_to(x+s*.24,y+s*1.36+m,x+s*.52,y+s*1.28+m,x+s*.52,y+s*.62+m*.5);c.close_path()
    forma(mand,oro(y+s*.3,y+s*1.5+m))
    def cran(c):c.new_path();c.move_to(x-s*.56,y+s*.94);c.curve_to(x-s*.58,y+s*.72,x-s*.98,y+s*.66,x-s,y+s*.02);c.curve_to(x-s*1.02,y-s*1.12,x+s*1.02,y-s*1.12,x+s,y+s*.02);c.curve_to(x+s*.98,y+s*.66,x+s*.58,y+s*.72,x+s*.56,y+s*.94);c.curve_to(x+s*.3,y+s*1.02,x-s*.3,y+s*1.02,x-s*.56,y+s*.94);c.close_path()
    if m>1:C.rectangle(x-s*.42,y+s*.9,s*.84,m);C.set_source_rgba(*hx('#2a0c04'),a);C.fill()
    forma(cran,oro(y-s*.95,y+s*1.05))
    for i in range(-3,4):
        X=x+i*s*.145;h.raya(X,y+s*.80,X,y+s*1.0,1.1,[lin]*4,a,0);h.raya(X,y+s*.96+m,X,y+s*1.13+m,1.1,[lin]*4,a,0)
    for d in(-1,1):
        def cu(c):c.save();c.translate(x+d*s*.42,y+s*.16);c.rotate(d*.22);c.scale(max(.02,s*.27),max(.02,s*.30));c.new_path();c.arc(0,0,1,0,TAU);c.restore()
        cu(C);C.set_source_rgba(*hx('#2a0c04'),a);C.fill();h.raya(x+d*s*.18,y-s*.10,x+d*s*.74,y-s*.22,2.2,[p[0]]*4,a,0)
        if ojo:h.luz(x+d*s*.41,y+s*.18,s*.42,hx('#ff5a1e'),.9*ojo*a);h.disco(x+d*s*.41,y+s*.18,s*.105,hx('#ff7a2a'),a,1);h.disco(x+d*s*.41,y+s*.17,s*.055,(1,1,.9),a)
        h.cinta([(x+d*s*.66,y+s*.56),(x+d*s*.55,y+s*.62),(x+d*s*.52,y+s*.76)],2,[p[0]]*4,a,0)
    h.poli([(x,y+s*.40),(x-s*.115,y+s*.64),(x-s*.02,y+s*.60),(x+s*.02,y+s*.60),(x+s*.115,y+s*.64)],hx('#2a0c04'),a)
    if panu:
        def pa(c):c.new_path();c.move_to(x-s*1.0,y-s*.10);c.curve_to(x-s*1.06,y-s*1.20,x+s*1.06,y-s*1.20,x+s*1.0,y-s*.10);c.curve_to(x+s*.5,y-s*.46,x-s*.5,y-s*.46,x-s*1.0,y-s*.10);c.close_path()
        forma(pa,deg(y-s*1.1,y,((0,az[2]),(.35,az[1]),(1,az[0]))),1.2,.2)
        for u,v in((-.62,-.50),(-.30,-.66),(.04,-.60),(.36,-.66),(.66,-.48),(-.10,-.84),(.22,-.84),(-.46,-.80)):h.disco(x+u*s,y+v*s,max(.9,s*.036),az[3],a)
        for o in(0,1):h.poli([(x-s*.94,y-s*.22),(x-s*(1.52-.2*o),y-s*(.40-.44*o)+sin(o*2)*2),(x-s*(1.36-.2*o),y-s*(.06-.40*o))],az[o],a,.2)
def g_s(h,f):
    """aparece la calavera, se rie y se deshace en luz"""
    t=f/40;x,y=78,74;k=eo(t/.14,4)*(1+.10*math.exp(-t*22)*sin(t*60));b=(t-.76)/.24;ri=(.5+.5*sin(t*46)) if .2<t<.72 else 0;a=cl(t/.05)*(1-ei(b,1.4) if b>0 else 1);h.luz(x,y+10,74*k,OR[1],.45*a)
    craneo(h,x,y+3*sin(t*46)*(ri>0)*.6+(b*-16 if b>0 else 0),33*k*(1+.12*cl(b)),ri,OR,AZ,a);return ei(b/1.05,1.2)*.95 if b>0 else 0
def g_u(h,f):
    """galeon de luz: 14 cuadros en ciclo; aparecer, irse y los canonazos van por codigo"""
    w=f/14*TAU;bo=2.2*sin(w);D,M,L,N=hx('#1a2358'),hx('#3f5cb8'),hx('#8fb8f4'),hx('#eef7ff');MD,MM,ML=hx('#2c1c4c'),hx('#5a3f8c'),hx('#9a7cc8');C=h.c;Q=lambda x,y:(x+.012*(y-150)*sin(w)*2,y+bo+(x-170)*.010*sin(w+.8))
    def fig(P,c0,c1,o=1.1,gl=.25,v=1):
        P=[Q(*p) for p in P];ys=[p[1] for p in P];C.move_to(*P[0]);[C.line_to(*p) for p in P[1:]];C.close_path();G=cairo.LinearGradient(min(p[0] for p in P),min(ys),max(p[0] for p in P)*.4+min(p[0] for p in P)*.6,max(ys));G.add_color_stop_rgba(0,*c0,1);G.add_color_stop_rgba(1,*c1,1);C.set_line_join(cairo.LINE_JOIN_ROUND);C.set_source_rgba(*hx('#0f1338'),1);C.set_line_width(o*2);C.stroke_preserve();C.set_source(G);C.fill();h.poli(P,M,0);h.l.move_to(*P[0]);[h.l.line_to(*p) for p in P[1:]];h.l.close_path();h.l.set_source_rgba(*L,gl);h.l.fill()
    def ln(x0,y0,x1,y1,c,g=1):
        A,B=Q(x0,y0),Q(x1,y1);C.move_to(*A);C.line_to(*B);C.set_source_rgba(*c,1);C.set_line_width(g);C.stroke()
    h.luz(170,150,150,M,.4)
    for x,t in((104,94),(170,66),(232,98)):ln(x,152,x,152-t-30,hx('#0f1338'),4.6);ln(x,152,x,152-t-30,MM,2.8);ln(x-.6,152,x-.6,152-t-30,ML,.9)
    ln(262,140,324,104,hx('#0f1338'),4);ln(262,140,324,104,MM,2.4)
    for a,b in(((170,58),(320,107)),((232,26),(320,107)),((170,58),(66,120)),((104,30),(62,112)),((232,26),(170,58)),((104,30),(170,58))):ln(*a,*b,hx('#26306e'),.8)
    for x0,x1 in((104,88),(104,120),(170,150),(170,190),(232,216),(232,248)):ln(x0,60,x1,148,hx('#26306e'),.7)
    vi=1+.10*sin(w)
    def vela(x,y0,y1,w0,sk=0):
        w1=w0*1.13;pa=8*vi;P=[(x-w0+2*w0*u,y0) for u in(0,1)]+[(x+w0+(w1-w0)*u+pa*sin(pi*u)*1.1,y0+(y1-y0)*u) for u in[i/8 for i in range(1,9)]]+[(x+w1-2*w1*u,y1-6*sin(pi*u)*vi) for u in[i/8 for i in range(1,9)]]+[(x-w1+(w1-w0)*u-pa*.25*sin(pi*u),y1+(y0-y1)*u) for u in[i/8 for i in range(1,8)]]
        fig(P,N if sk else L,M,1.1,.35)
        for i in range(1,5):u=i/5;ln(x-w0+2*w0*u,y0+2,x-w1+2*w1*u+pa*.5,y1-7*vi,L if not sk else hx('#b8d2fa'),.8)
        for u in(.34,.68):ln(x-w0-2*u,y0+(y1-y0)*u,x+w1+pa*.8,y0+(y1-y0)*u+1.5,hx('#7ea6ee'),.7)
        ln(x-w0*1.12,y0,x+w0*1.12,y0,hx('#0f1338'),4);ln(x-w0*1.12,y0,x+w0*1.12,y0,ML,2.2)
        if sk:X,Y=Q(x+pa*.35,(y0+y1)/2-3);craneo(h,X,Y,w0*.33,.15,OR,AZ,1,.7,1,1)
    vela(104,56,82,18);vela(104,88,128,26);vela(232,60,86,18);vela(232,92,130,25);vela(170,36,58,20);vela(170,64,126,36,1)
    for x,y,s in((170,24,1),(104,28,.7),(232,24,.7)):
        P=[(x,y)]+[(x-26*s*u,y+2.4*sin(u*6-w)*u) for u in(.25,.5,.75,1)]+[(x-20*s,y+5*s+2*sin(5-w))]+[(x-26*s*u,y+10*s+2.4*sin(u*6-w)*u) for u in(1,.75,.5,.25,0)];fig(P,hx('#ff6a70'),hx('#b01c3c'),.9,.2)
    fig([(58,104),(98,110),(100,146),(66,150)],ML,MD)
    for i in range(4):X,Y=Q(66+i*9,121);h.poli([(X-2.6,Y+5),(X-2.6,Y-3),(X,Y-5.4),(X+2.6,Y-3),(X+2.6,Y+5)],OR[2],1,.9)
    fig([(56,140),(100,147),(250,147),(286,132),(276,162),(252,194),(94,194),(68,170)],MM,MD,1.2)
    for y in(156,165,174,183):ln(64+(y-156)*.7,y-4,274-(y-156)*.8,y-3,hx('#3a2866'),.8)
    for a,b,c in(((57,142),(100,149),2),((100,149),(250,149),2),((250,149),(284,134),2),((62,154),(98,160),1),((98,160),(254,160),1),((254,160),(280,150),1)):ln(*a,*b,OR[0],c*1.8);ln(*a,*b,OR[2],c)
    X,Y=Q(290,134);craneo(h,X,Y,6.5,0,OR,AZ,1,.6,0,0)
    for i in range(6):X,Y=Q(98+i*28,170);h.poli([(X-5.5,Y-5),(X+5.5,Y-5),(X+5.5,Y+5),(X-5.5,Y+5)],OR[1],1,.3);h.poli([(X-4.2,Y-3.8),(X+4.2,Y-3.8),(X+4.2,Y+3.8),(X-4.2,Y+3.8)],hx('#12102c'));h.disco(X,Y,2.7,MM);h.disco(X,Y,1.4,(0,0,.08))
    for z,(y,c,al) in enumerate(((190,M,.9),(200,hx('#6f9cec'),.85),(210,L,.8))):   # espuma de luz en lugar de mar
        P=[(x,y+3.4*sin(x*.050+w*(1 if z%2 else -1)+z*2)+1.8*sin(x*.13-w*2+z)) for x in range(18+z*9,326-z*9,4)];h.poli(P+[(x,yy+11-z*2) for x,yy in P[::-1]],c,al,.3);h.cinta(P,2.2,AZ,1,.4)
    return 0
def lamina(k):
    w,H,n=TAM[k];F=[]
    for f in range(n):
        h=Hoja(w,H);d=v_(k[1],h,f) if k[0]=='v' else globals()['g_'+k](h,f);F.append(h.listo(d or 0))
    A=np.stack(F);cw,ch=A.shape[2],A.shape[1];cols=min(n,4090//cw);o=np.zeros((ch*-(-n//cols),cw*cols,4),np.uint8)
    for i,q in enumerate(A):o[i//cols*ch:i//cols*ch+ch,i%cols*cw:i%cols*cw+cw]=np.round(q*255)
    os.makedirs('game',exist_ok=True);f=f'game/cl_{k}.webp';Image.fromarray(o).quantize(COL.get(k,144),method=Image.Quantize.FASTOCTREE,dither=0).convert('RGBA').save(f,'webp',lossless=True,quality=95,method=6);print(k,cw,ch,n,cols,os.path.getsize(f)//1024,'KB',flush=True)
    m=12;c=np.zeros((ch*2,cw*6,3),np.float32);c[:]=np.array([176,150,140])/255 if k!='u' else np.array([70,74,80])/255
    for j in range(m):q=A[min(n-1,int(j*n/m+(0 if k[0]=='v' else .6)))];s=c[j//6*ch:j//6*ch+ch,j%6*cw:j%6*cw+cw];s[:]=q[...,:3]*q[...,3:]+s*(1-q[...,3:])
    Image.fromarray((c*255).astype(np.uint8)).save(f'/tmp/cl/fx_{k}.png')
if __name__=='__main__':
    for k in sys.argv[1:] or TAM:lamina(k)
