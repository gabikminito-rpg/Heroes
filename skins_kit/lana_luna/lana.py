"""Lana "Dulces sueños": skin dibujada por completo con código, en pixeles. Lienzo lógico 190x150, piso y=138, centro x=84. Se exporta a 2x."""
import numpy as np,math,random
from PIL import Image,ImageDraw
W,H=190,150;GY=138;CX=84
sin,cos,pi=math.sin,math.cos,math.pi
cl=lambda t,a=0,b=1:min(b,max(a,t))
io=lambda t:(lambda t:t*t*(3-2*t))(cl(t))
eo=lambda t:1-(1-cl(t))**3
mz=lambda a,b,t:tuple(int(round(p+(q-p)*t)) for p,q in zip(a,b))
OL=(26,16,46);INK=(20,12,34);BL=(255,253,255)
SK=[(255,232,214),(255,216,196),(240,182,170),(214,140,142)];RUB=(255,164,176)
ORO=[(255,250,206),(255,218,104),(232,164,52),(164,98,34)]
NO=[(136,120,224),(92,76,188),(62,48,146),(42,30,104),(28,20,74)]      # noche
MO=[(214,150,240),(172,104,218)]
NB=[(255,255,255),(240,234,255),(212,200,244),(176,160,226)]            # nube
# pelo: de lila casi blanco arriba a rosa abajo
HA=[[(255,255,255),(246,240,255),(222,210,250),(188,170,234),(146,124,206)],
    [(255,250,255),(246,228,255),(224,196,248),(196,158,232),(154,114,204)],
    [(255,244,252),(255,220,244),(242,182,234),(214,142,216),(168,100,190)],
    [(255,240,246),(255,208,230),(255,166,212),(232,126,192),(186,86,166)]]
class L:
    def __init__(s,im=None):s.i=im or Image.new('RGBA',(W,H),(0,0,0,0));s.d=ImageDraw.Draw(s.i)
    def p(s,q,c):s.d.polygon([(round(x),round(y)) for x,y in q],fill=(*c[:3],255))
    def r(s,x0,y0,x1,y1,c):
        x0,y0,x1,y1=map(round,(x0,y0,x1,y1))
        if x1>=x0 and y1>=y0:s.d.rectangle((x0,y0,x1,y1),fill=(*c[:3],255))
    def e(s,x,y,rx,ry,c,rec=None):
        a0=max(0,int(x-rx)-1);b0=max(0,int(y-ry)-1);a1=min(W,int(x+rx)+3);b1=min(H,int(y+ry)+3)
        if a1<=a0 or b1<=b0:return
        yy,xx=np.mgrid[b0:b1,a0:a1];m=((xx-x)/max(.4,rx))**2+((yy-y)/max(.4,ry))**2<=1
        if rec is not None:m&=((xx-rec[0])/rec[2])**2+((yy-rec[1])/rec[3])**2<=1
        s.i.paste((*c[:3],255),(a0,b0),Image.fromarray((m*255).astype(np.uint8)))
    def ln(s,q,c,w=1):s.d.line([(round(x),round(y)) for x,y in q],fill=(*c[:3],255),width=int(w))
    def px(s,x,y,c):
        x,y=round(x),round(y)
        if 0<=x<W and 0<=y<H:s.i.putpixel((x,y),(*c[:3],255))
    def mapa(s,x,y,M,C,flip=0):
        for j,r in enumerate(M):
            for i,k in enumerate(r[::-1] if flip else r):
                if k in C:s.px(x+i,y+j,C[k])
def orilla(im,c=OL,diag=0):
    a=np.array(im);m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:]
    a[g&~m]=(*c,255);return Image.fromarray(a,'RGBA')
def gira(im,ang,c):return im.rotate(ang,Image.NEAREST,center=c) if abs(ang)>.3 else im
def estre(l,x,y,r,c,c2=None):   # destello de 4 puntas
    x,y=round(x),round(y);r=int(round(r));l.r(x-r,y,x+r,y,c);l.r(x,y-r,x,y+r,c)
    if r>1:l.r(x-1,y-1,x+1,y+1,c);l.px(x,y,c2 or BL)
def estr5(l,x,y,r,c,t=-pi/2,k=.46):l.p([(x+cos(t+i*pi/5)*(r if i%2==0 else r*k),y+sin(t+i*pi/5)*(r if i%2==0 else r*k)) for i in range(10)],c)
def luna(l,x,y,r,ang=0,g=.62,c=ORO,off=.62):   # luna creciente con volumen; ang = hacia dónde abre
    R=int(r)+2;yy,xx=np.mgrid[-R:R+1,-R:R+1];ox,oy=cos(ang)*r*off,sin(ang)*r*off;m=(xx**2+yy**2<=r*r+.5)&((xx-ox)**2+(yy-oy)**2>(r*(1-(1-g)*.55))**2)
    f=(xx*-.6+yy*-.8)/r;A=np.zeros((*m.shape,4),np.uint8);A[m]=(*c[1],255);A[m&(f>.42)]=(*c[0],255);A[m&(f<-.38)]=(*c[2],255);l.i.alpha_composite(Image.fromarray(A,'RGBA'),(max(0,round(x)-R),max(0,round(y)-R)))
# ---------- PELO
def tono(y):
    u=cl((y-52)/15.5,0,3);k=min(2,int(u));q=round((u-k)*3)/3;return [mz(a,b,q) for a,b in zip(HA[k],HA[k+1])]
def rizo(l,x,y,r,k=0,c=None):   # un rizo de lana: volumen + espiral
    c=c or tono(y);l.e(x,y,r,r,c[2]);l.e(x-r*.12,y-r*.14,r*.86,r*.84,c[1]);l.e(x-r*.3,y-r*.36,r*.46,r*.38,c[0])
    if r>4.2:
        n=int(r*4);a0=.3+k%1.1
        for i in range(n):a=a0+i/n*2.5;q=r*.8;l.px(x+cos(a)*q,y+sin(a)*q,c[3])
        for i in range(int(r*1.6)):a=a0+3.6+i/(r*1.6)*2.6;q=r*.34;l.px(x+r*.1+cos(a)*q,y+r*.08+sin(a)*q,c[2])
ATR=[(47,86,8),(41,96,8),(46,107,8),(56,113,7),(53,99,9),(50,74,8),(56,64,8.5),(66,56,9),(78,52,10),(91,54,9),(101,62,8.5),(106,72,8),(108,83,8),(107,94,7.5),(103,103,6),(62,106,7),(60,86,10),(64,72,10),(80,66,13),(98,76,9),(100,90,8)]
def pelo_atras(st):
    l=L();t=st.t
    for i,(x,y,r) in enumerate(ATR):
        lo=cl((y-60)/50);dx=st.vx*lo*2.2+sin(t+i*.9)*(.35+.75*lo);dy=st.vy*lo*1.6+cos(t*1+i*.7)*.45*lo;rizo(l,x+dx,y+dy,r+(.25*sin(t+i)),i*.8)
    for i,(x,y) in enumerate([(44,92),(52,78),(48,104),(58,98),(104,86),(106,98),(62,60)]):   # estrellitas vivas dentro del pelo
        q=(st.f*.05+i*.37)%1
        if q<.5:estre(l,x+st.vx,y,2 if q<.3 and i%2==0 else 1,ORO[1] if i%3 else BL,ORO[0])
    return orilla(l.i)
def cuernos(st):   # broches de cuerno dorado
    l=L()
    for d,x,y in((-1,60,69),(1,103,68)):
        P=[(x+d*(cos(a)*(6.4-a*.72)),y+sin(a)*(6.4-a*.72)) for a in [i*.36-1.2 for i in range(17)]]
        for i,(u,v) in enumerate(P):r=2.7-i*.12;l.e(u,v,r,r,ORO[2] if i%4==3 else ORO[1])
        for u,v in P[:9:2]:l.px(u-.8,v-1.2,ORO[0])
    return orilla(l.i)
def curva2(a,b,c,n=8):return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/n for i in range(n+1)]]
def flequillo(st):
    im=Image.new('RGBA',(W,H));w=st.vx*.5;c0,c1=tono(58),tono(64)
    l=L();l.p([(62,74),(61,66),(65,58),(73,53),(84,51),(94,53),(101,58),(105,66),(105,74),(98,66),(84,64),(70,66)],c0[1]);im.alpha_composite(l.i)
    # mechones redondos: (x izq, x der, y de arriba, punta x, punta y)
    for k,(a,b,y,tx,ty) in enumerate(((97,106,62,104,86),(61,69,62,61.5,86),(92,102,61,99,77),(65,74,61,66,78),(85,96,60,93,72.5),(71,82,60,72.5,74),(77,89,59,82,71))):
        l=L();tx+=w*(1.3 if ty>80 else .7);A=curva2((a,y),(a-1.5,(y+ty)/2+2),(tx-1,ty));B=curva2((tx+1,ty),(b+1.5,(y+ty)/2+3),(b,y));l.p(A+B,c1[1] if ty<80 else tono(70)[1]);l.ln(B[1:-2],c1[2],2);l.ln(B[2:-2],c1[3],1);M=curva2((a+3,y+1),(a+1.5,(y+ty)/2),(tx,ty-3));l.ln(M[1:5],c1[0],2)
        g=orilla(l.i,mz(c1[4],OL,.25));q=np.array(g);q[:round(y)+1]=0 if 0 else q[:round(y)+1];im.alpha_composite(g)
    # corona de rizos
    l=L()
    for k,(x,y,r) in enumerate(((64,65,5.4),(104,65,5.2),(69,58.5,5.8),(99.5,58.5,5.6),(76,54,6),(92.5,54,6),(84,52.5,6.4))):rizo(l,x+w*.3,y,r,k*.7,tono(y-2))
    im.alpha_composite(orilla(l.i,mz(c0[4],OL,.3)));a=np.array(im);return orilla(Image.fromarray(a,'RGBA'))
def tiara(st):
    l=L();P=[(62,70),(67,65),(74,62),(84,60.5),(94,62),(101,65),(106,70)];l.ln(P,ORO[2],3);l.ln([(x,y-1) for x,y in P],ORO[1],1)
    for x,y in P[1:-1:2]:l.px(x,y+2,ORO[1]);l.r(x,y+3,x,y+4,NO[0]);l.px(x,y+3,BL)
    im=orilla(l.i,(110,62,30));l=L();luna(l,84,56,6.6,-pi/2,.62);im.alpha_composite(orilla(l.i,(110,62,30)));l=L(im)
    l.e(84,54.4,2.2,2.2,(255,150,206));l.px(83,53,BL);l.px(85,56,(214,90,160));return im
def mono(st):   # moño de noche con estrella
    l=L();s=st.vx*.8;x,y=57,59
    l.p([(x,y+2),(x-5+s,y+13),(x-9+s,y+22),(x-4+s,y+19),(x-2+s,y+24),(x+2,y+12)],NO[2]);l.p([(x+1,y+2),(x+1+s,y+13),(x+2+s,y+21),(x+5+s,y+18),(x+8+s,y+21),(x+6,y+10)],NO[1])
    l.p([(x,y),(x-7,y-8),(x-13,y-6),(x-14,y+1),(x-10,y+6),(x-4,y+4)],NO[1]);l.p([(x,y),(x+5,y-10),(x+11,y-10),(x+13,y-4),(x+9,y+3),(x+3,y+3)],NO[1]);l.p([(x-3,y-1),(x-8,y-5),(x-11,y-3),(x-8,y)],NO[2]);l.p([(x+3,y-2),(x+8,y-7),(x+10,y-4),(x+6,y)],NO[2])
    l.ln([(x-7,y-8),(x-13,y-6),(x-14,y+1)],ORO[1],1);l.ln([(x+5,y-10),(x+11,y-10),(x+13,y-4)],ORO[1],1);l.ln([(x-9+s,y+22),(x-4+s,y+19),(x-2+s,y+24)],ORO[1],1);l.ln([(x+2+s,y+21),(x+5+s,y+18),(x+8+s,y+21)],ORO[1],1)
    [l.px(x+a,y+b,BL) for a,b in((-11,-1),(-6,3),(8,-8),(-4,12),(4,14),(-6,18))]
    im=orilla(l.i);l=L();estr5(l,x,y,5,ORO[1]);l.px(x-1,y-2,ORO[0]);l.px(x,y-1,ORO[0]);im.alpha_composite(orilla(l.i,(110,62,30)));return im
# ---------- CARA
OJO=["..KKKKK.",".KKKKKKK","KKddddKK","Kwhhdddw",".whhddiw",".wddiihw",".wdiiilw",".wiillhw","..illl..","..kkkk.."]
OJ2=[".KKKKK..","KKKKKKK.","KKddddKK","whhdddwK","whhddiw.","wddiihw.","wdiiilw.","wiillhw.",".illl...",".kkkk..."]
def cara(st):
    l=L();l.p([(66,70),(100,70),(102,80),(100,87),(95,92),(88,95),(79,95),(71,92),(66,87),(64,79)],SK[1]);l.p([(66,70),(100,70),(101,80),(97,79),(91,77),(83,76.5),(75,78),(68,80),(65,82)],SK[2])
    l.p([(74,92),(92,92),(88,95),(79,95)],SK[0]);l.e(69.5,87.5,2.8,1.7,RUB);l.e(96.5,87.5,2.8,1.7,RUB);l.px(68,87,(255,200,204));l.px(95,87,(255,200,204))
    x1,x2,y=70,88,78+st.oy;C={'K':INK,'w':BL,'d':(70,34,140),'i':(140,84,226),'l':(214,160,255),'h':(255,246,216),'k':(150,96,130)}
    if st.ojo=='pix':
        for x in(x1+2,x2+1):l.r(x,y+1,x+3,y+8,INK);l.px(x+1,y+2,(90,70,140))
    elif st.ojo=='cer':
        for x in(x1,x2):l.ln([(x,y+5),(x+2,y+6),(x+5,y+6),(x+7,y+5)],INK,1);l.px(x-1 if x==x1 else x+8,y+4,INK);l.r(x+2,y+7,x+5,y+7,INK) if 0 else None
    elif st.ojo=='fel':
        for x in(x1,x2):l.ln([(x,y+6),(x+2,y+4),(x+5,y+4),(x+7,y+6)],INK,1);l.ln([(x+1,y+4),(x+3,y+3),(x+5,y+3)],INK,1)
    else:l.mapa(x1-1,y-1,OJO,C);l.mapa(x2,y-1,OJ2,C)
    if st.ojo in('ani',):pass
    m=st.boca;X=83
    if m=='lin':l.r(X-1,90,X+2,90,(150,76,92))
    elif m=='son':l.px(X-2,89,(150,76,92));l.r(X-1,90,X+2,90,(150,76,92));l.px(X+3,89,(150,76,92))
    elif m=='abi':l.r(X-3,88,X+4,88,INK);l.p([(X-3,89),(X+4,89),(X+2,92),(X-1,92)],(206,60,96));l.r(X-1,89,X+2,89,BL);l.r(X-1,92,X+2,92,(255,150,170))
    elif m=='o':l.e(X+.5,90,1.8,2,(180,50,86));l.px(X,91,(255,150,170))
    elif m=='zzz':l.r(X-1,90,X+1,90,(150,76,92))
    return orilla(l.i)
# ---------- CUERPO
def botas(st):
    im=Image.new('RGBA',(W,H))
    for k,(x,a,h) in enumerate(st.pies):
        l=L();y=GY-h;l.r(x-3,y-15,x+3,y-9,(250,240,255));l.r(x+1,y-15,x+3,y-9,NB[2]);l.r(x-4,y-9,x+3,y-1,NO[2]);l.r(x-4,y-9,x-3,y-2,NO[1]);l.r(x+2,y-9,x+3,y-3,NO[3]);l.r(x-4,y-4,x+6,y-1,NO[2]);l.r(x-3,y-4,x+3,y-4,NO[1]);l.r(x-4,y,x+6,y,NO[4]);l.r(x-4,y-10,x+3,y-9,ORO[1]);l.px(x-3,y-10,ORO[0]);l.r(x+2,y-3,x+3,y-2,ORO[1]);l.px(x+4,y-3,NO[0]);im.alpha_composite(gira(orilla(l.i),a,(x,y-12)))
    return im
def falda(st):
    l=L();f=st.fal;s=st.sx;y0=106;y1=127+st.fy;X=83.5;n=30;t=st.t
    a0,a1=X-9,X+9;b0,b1=X-20-f+s,X+20+f+s
    # tela con degradado de noche a amanecer (tramado)
    P=np.array(l.i);by=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16;R=[NO[3],NO[2],NO[1],(120,84,206),MO[1],MO[0]]
    for y in range(y0,int(y1)+1):
        u=(y-y0)/(y1-y0);v=u**.8;xa=a0+(b0-a0)*v;xb=a1+(b1-a1)*v
        for x in range(round(xa),round(xb)+1):
            w=(x-xa)/max(1,xb-xa);z=u*4.6+.2;pl=sin(w*pi*6+.6+s*.12+sin(t)*.25);z+=.55*pl-(.9 if w>.82 else 0)-(.4 if w>.93 else 0)+(.35 if w<.12 else 0);c=R[int(cl(z+by[y%4,x%4]*.8,0,5))]
            if 0<=x<W and 0<=y<H:P[y,x]=(*c,255)
    l=L(Image.fromarray(P,'RGBA'))
    for i,(w,u) in enumerate([(.10,.62),(.22,.86),(.16,.36),(.80,.55),(.90,.84),(.72,.80),(.27,.55)]):
        v=u**.8;x=(a0+(b0-a0)*v)+(a1+(b1-a1)*v-(a0+(b0-a0)*v))*w;y=y0+(y1-y0)*u;q=(st.f*.05+i*.29)%1
        if q<.55:estre(l,x,y,1,BL if i%2 else ORO[0]) 
        else:l.px(x,y,ORO[1])
    # panel de nube al frente con luna bordada
    l.p([(X-6,y0),(X+6,y0),(X+10+s*.6,y1-7),(X+6+s*.7,y1-3),(X+s*.7,y1-1.4),(X-6+s*.7,y1-3),(X-10+s*.6,y1-7)],NB[1]);l.p([(X+2,y0),(X+6,y0),(X+10+s*.6,y1-7),(X+6+s*.7,y1-3),(X+4+s*.7,y1-4)],NB[2]);l.ln([(X-6,y0),(X-10+s*.6,y1-7),(X-6+s*.7,y1-3),(X+s*.7,y1-1.4),(X+6+s*.7,y1-3),(X+10+s*.6,y1-7),(X+6,y0)],ORO[1],1);luna(l,X-.5+s*.4,(y0+y1)/2+1,4.4,-.35,.6);l.px(X+2+s*.4,(y0+y1)/2,ORO[1])
    im=orilla(l.i);l=L()   # orilla de lana: bolitas
    m=11
    for i in range(m):u=i/(m-1);x=b0+(b1-b0)*u;y=y1+1.5+sin(u*pi)*2.6+.5*sin(t+i);r=3.3 if i%2 else 2.8;l.e(x,y,r,r*.9,NB[2]);l.e(x-.5,y-.6,r*.8,r*.7,NB[1]);l.px(x-1,y-2,NB[0]);l.px(x,y-2,NB[0])
    im.alpha_composite(orilla(l.i));return im
def torso(st):
    l=L();X=83.5;l.p([(X-8,93),(X+8,93),(X+9,100),(X+8,108),(X-8,108),(X-9,100)],NO[2]);l.p([(X+3,93),(X+8,93),(X+9,100),(X+8,108),(X+4,108)],NO[3]);l.p([(X-8,94),(X-6,94),(X-6,107),(X-8,107)],NO[1])
    l.p([(X-4,94),(X+4,94),(X+3,107),(X-3,107)],NB[1]);[l.ln([(X-3,97+i*3),(X+3,98+i*3)],ORO[1],1) for i in range(3)];l.r(X-9,106,X+9,108,ORO[1]);l.r(X-9,106,X+6,106,ORO[0]);l.r(X-9,108,X+9,108,ORO[2]);estr5(l,X,107,3.4,ORO[0]);l.px(X,107,NO[0])
    return orilla(l.i)
def cuello(st):   # cuello de lana con broche
    l=L();X=83.5
    for i in range(9):u=i/8;x=X-13+26*u;y=94+sin(u*pi)*4.6;r=3.7;l.e(x,y,r,r*.9,NB[2]);l.e(x-.6,y-.7,r*.78,r*.66,NB[1]);l.e(x-1,y-1.4,1.3,1,NB[0])
    im=orilla(l.i);l=L();l.e(X,100,2.6,2.6,ORO[1]);l.px(X-1,99,ORO[0]);l.e(X+.2,100.2,1.1,1.1,(255,120,190));im.alpha_composite(orilla(l.i,(110,62,30)));return im
def capa(st):   # capita de noche por detrás
    l=L();s=st.vx;t=st.t;l.p([(70,94),(98,94),(106-s*.2,110),(110+s,124+sin(t)*1),(103+s,121),(97+s,126),(90+s,122),(76+s,122),(69+s,126),(62+s,121),(56+s*1.4,125-sin(t)*1),(61+s*.3,110)],NO[3]);l.p([(70,94),(76,94),(68+s*.5,112),(62+s,121),(56+s*1.4,125-sin(t)*1),(61+s*.3,110)],NO[2])
    l.ln([(56+s*1.4,125-sin(t)),(62+s,121),(69+s,126),(76+s,122)],ORO[1],1);l.ln([(90+s,122),(97+s,126),(103+s,121),(110+s,124+sin(t))],ORO[1],1);[l.px(x+s,y,BL if i%2 else ORO[0]) for i,(x,y) in enumerate(((62,113),(66,119),(59,119),(104,114),(101,119),(65,106)))]
    return orilla(l.i)
def brazo(st,hx,hy,ax,ay,atras=0,mano='abre'):   # manga de farol + puño dorado + mano; de (ax,ay) hombro a (hx,hy) mano
    l=L();d=max(1,math.hypot(hx-ax,hy-ay));ux,uy=(hx-ax)/d,(hy-ay)/d;c=[NO[1],NO[2],NO[3]] if not atras else [NO[2],NO[3],NO[4]]
    n=int(d)+1
    for i in range(n+1):
        u=i/n;x,y=ax+(hx-ax)*u*.82,ay+(hy-ay)*u*.82;r=4.3+2.5*sin(pi*cl(u*1.05))**.9-(1.6 if u>.9 else 0);l.e(x+.7,y+.8,r,r,c[2])
    for i in range(n+1):
        u=i/n;x,y=ax+(hx-ax)*u*.82,ay+(hy-ay)*u*.82;r=3.9+2.4*sin(pi*cl(u*1.05))**.9-(1.6 if u>.9 else 0);l.e(x-.3,y-.4,r*.9,r*.88,c[1])
    x,y=ax+(hx-ax)*.38,ay+(hy-ay)*.38;l.e(x-1.4,y-2,2.8,2.2,c[0]);l.px(x+2,y+1,ORO[0]);l.px(x-3,y+4,BL)
    x,y=ax+(hx-ax)*.84,ay+(hy-ay)*.84
    for q in(-3,-2,-1,0,1,2,3):l.r(x-uy*q,y+ux*q,x-uy*q+1,y+ux*q+1,ORO[1] if q<1 else ORO[2])
    im=Image.new('RGBA',(W,H));m=L();m.e(hx,hy,3.1,3.1,SK[1]);m.e(hx-.6,hy-.8,2,1.8,SK[0]);m.px(hx+2,hy+1,SK[2]);m.px(hx+1,hy+2,SK[2]);im.alpha_composite(orilla(m.i));im.alpha_composite(orilla(l.i));return im
def baston(st,x,y,ang,brillo=0):   # (x,y) = mano; ang en grados; largo 66: 38 arriba, 28 abajo
    l=L();X,Y=95,80;l.r(X-1,Y-26,X+1,Y+27,(110,72,150));l.r(X-1,Y-26,X-1,Y+27,(158,112,200));l.r(X+1,Y-26,X+1,Y+27,(74,44,110))
    for q in(-25,-8,6,26):l.r(X-2,Y+q,X+2,Y+q+1,ORO[1]);l.px(X-1,Y+q,ORO[0]);l.px(X+2,Y+q+1,ORO[2])
    l.p([(X-2,Y+28),(X+2,Y+28),(X,Y+32)],ORO[2]);l.e(X,Y-28,3,2.6,NB[1]);l.e(X-1,Y-29,1.6,1.2,NB[0]);im=orilla(l.i)
    l=L();luna(l,X+1,Y-40,11,-.18,.66,ORO,.60);im.alpha_composite(orilla(l.i,(110,62,30)));l=L()   # luna grande
    w=sin(st.t*1.0)*1.6+st.vx*.5;l.ln([(X+4,Y-50),(X+4+w*.5,Y-45)],ORO[2],1);estr5(l,X+4+w,Y-40.5,4.2,ORO[0] if brillo else ORO[1]);l.px(X+3+w,Y-42,BL);im.alpha_composite(orilla(l.i,(110,62,30)))
    l=L();s=st.vx*.6;l.p([(X+2,Y-28),(X+8+s,Y-25),(X+9+s,Y-16),(X+6+s,Y-18),(X+4+s,Y-14)],(255,150,206));l.p([(X+2,Y-28),(X+5+s,Y-24),(X+4+s,Y-14)],(222,104,176));im.alpha_composite(orilla(l.i));im=gira(im,-ang,(X,Y));o=Image.new('RGBA',(W,H));o.paste(im,(round(x-X),round(y-Y)));return o
def oveja(x,y,f,st=None,paso=0,ojo='dor',salto=0,rot=0):   # Nube: lana lila, cuernitos y gorro de dormir
    l=L();t=f*.15708;y=y-salto;b=.6*sin(t);PT=((-8,0),(-2,1),(3,0),(8,1))
    for i,(dx,q) in enumerate(PT):h=2.6*max(0,sin(paso+i*1.8)) if paso else 0;l.r(x+dx,y-6,x+dx+2,y-1-h,(150,120,190) if not q else (112,86,156));l.r(x+dx,y-1-h,x+dx+2,y-h,NO[3])
    im=orilla(l.i);l=L();B=((-10,-9,4.6),(-6,-14,5),(1,-15.5,5),(6,-12,4.6),(-7,-7,4.6),(0,-7,5),(6,-7,4.2),(-2,-11,6.4),(-14,-10,2.8))
    for dx,dy,r in B:l.e(x+dx+.7,y+dy+b+.8,r,r,HA[1][2])
    for dx,dy,r in B:l.e(x+dx-.3,y+dy+b-.4,r*.86,r*.86,HA[1][1])
    for dx,dy,r in B[:7]:l.e(x+dx-1.2,y+dy+b-1.8,r*.42,r*.34,HA[1][0]);[l.px(x+dx+cos(a)*r*.7,y+dy+b+sin(a)*r*.7,HA[1][3]) for a in(.5,.8,1.1,1.4,1.7)]
    l.px(x-6,y-11+b,ORO[1]);l.px(x+2,y-12+b,BL);im.alpha_composite(orilla(l.i))
    l=L();hx,hy=x+12,y-12+b   # cabeza
    l.p([(hx-5,hy-1),(hx-10,hy),(hx-11,hy+3),(hx-7,hy+4),(hx-4,hy+3)],(255,186,210));l.ln([(hx-10,hy+3),(hx-7,hy+3)],(226,140,176),1);im.alpha_composite(orilla(l.i));l=L()
    l.e(hx+1,hy+2,6.2,5.6,(255,226,218));l.e(hx+.4,hy+1.2,5,4.4,(255,240,234));l.e(hx+4.6,hy+4.4,2.8,2.2,(255,248,244));l.r(hx+5,hy+3,hx+6,hy+3,(226,110,140));l.px(hx+5,hy+5,(214,140,142));l.e(hx-1.5,hy+4.4,1.4,1,RUB)
    if ojo=='dor':l.ln([(hx,hy+2),(hx+1,hy+3),(hx+2,hy+3),(hx+3,hy+2)],INK,1)
    else:l.r(hx+1,hy+1,hx+2,hy+3,INK);l.px(hx+1,hy+1,BL)
    im.alpha_composite(orilla(l.i));l=L();s_=1.4*sin(t);K=[(hx-5,hy-2),(hx+6,hy-3),(hx+3,hy-9),(hx-2,hy-13),(hx-9,hy-13+s_),(hx-13,hy-8+s_),(hx-9,hy-9+s_)];l.p(K,NO[1]);l.p([K[0],(hx-1,hy-3),(hx-3,hy-10),K[4],K[5],K[6]],NO[2]);l.px(hx+1,hy-6,ORO[0]);l.px(hx-3,hy-10,BL);l.px(hx-5,hy-6,ORO[1]);im.alpha_composite(orilla(l.i));l=L()
    l.e(hx-13,hy-6.5+s_,2.4,2.4,NB[1]);l.px(hx-14,hy-7+s_,BL);[l.e(hx-5+i*2.9,hy-2.6-i*.25,1.9,1.7,NB[1] if i<4 else NB[2]) for i in range(5)];im.alpha_composite(orilla(l.i));return gira(im,rot,(x,y-9))
class S:
    def __init__(s,**k):
        s.f=0;s.t=0;s.vx=0;s.vy=0;s.oy=0;s.ojo='pix';s.boca='lin';s.pies=[(77,0,0),(90,0,0)];s.fal=0;s.sx=0;s.fy=0;s.dx=0;s.dy=0;s.inc=0;s.cx=0;s.cy=0;s.cr=0
        s.mi=(58,113);s.md=(110,104);s.bas=(112,104,6);s.bz=1;s.ove=dict(x=136,y=GY);s.br=0;s.__dict__.update(k)
def figura(st):
    im=Image.new('RGBA',(W,H),(0,0,0,0));C=Image.new('RGBA',(W,H),(0,0,0,0));cab=Image.new('RGBA',(W,H),(0,0,0,0))
    mv=lambda a,x,y:(lambda o:(o.paste(a,(round(x),round(y))),o)[1])(Image.new('RGBA',(W,H))) if round(x) or round(y) else a
    atr=gira(pelo_atras(st),st.cr,(84,95))
    for a in(cara(st),flequillo(st),cuernos(st),mono(st),tiara(st)):cab.alpha_composite(a)
    cab=gira(cab,st.cr,(84,95));hx,hy=st.cx,st.cy
    C.alpha_composite(capa(st));C.alpha_composite(mv(atr,hx,hy))
    C.alpha_composite(botas(st))
    if st.bz==0:C.alpha_composite(baston(st,*st.bas,st.br))
    C.alpha_composite(falda(st));C.alpha_composite(brazo(st,*st.mi,72,98));C.alpha_composite(torso(st));C.alpha_composite(cuello(st))
    if st.bz==2:C.alpha_composite(baston(st,*st.bas,st.br));C.alpha_composite(brazo(st,*st.md,95,98))
    C.alpha_composite(mv(cab,hx,hy))
    if st.bz==1:C.alpha_composite(baston(st,*st.bas,st.br));C.alpha_composite(brazo(st,*st.md,95,98))
    im.alpha_composite(mv(gira(C,st.inc,(84,GY-2)),st.dx,st.dy))
    if st.ove:o=dict(st.ove);im.alpha_composite(oveja(o.pop('x'),o.pop('y'),st.f,**o))
    return im
if __name__=='__main__':
    o=Image.new('RGBA',(130*7*2,118*7),(110,120,140,255))
    for i,st in enumerate((S(),S(ojo='ani',boca='abi',f=9,t=1.2,vx=1.5,ove=dict(x=132,y=GY,ojo='ab')))):b=figura(st).crop((26,24,156,142)).resize((130*7,118*7),0);o.alpha_composite(b,(i*910,0))
    o.convert('RGB').save('/tmp/t/L0.png')
