"""entradas de los jefes 41 a 60 (72 cuadros); ninguna repite las de 21 a 40"""
from utj import *
import j41 as A,j47 as B,j51 as C,j56 as D
def fig(G,dx=0,dy=0,sq=None,inc=0,rot=0,esc=1,ancho=1,pd=1,**st):
    im=Image.new('RGBA',(W,H),(0,0,0,0));v=G['vuela'];s_=S(modo='in',**st);s_.modo='in';s_.k=st.get('k',.5)
    if G['pie'] and pd and esc==1 and rot==0 and ancho==1:patas(im,G['pie'],G['cp'],G['xs'],(0,0,0),dx,dy)
    im.alpha_composite(hoja(G['f'],s_,dx=dx,dy=dy-v,sq=(0 if v else 1) if sq is None else sq,inc=inc,rot=rot,esc=esc,ancho=ancho));return im
def u_(f,a,b):return cl((f-a)/(b-a))
def mov(a,dx,dy):c=Image.new('RGBA',(W,H));c.paste(a,(round(dx),round(dy)));return c
def trama(a):n=np.array(a);n[(YY+XX)%2==0]=0;return Image.fromarray(n,'RGBA')
def rayitas(im,f,c,x=CX,y=GY-60,r0=66,r1=92,n=16):
    l=L()
    for i in range(n):a=i*2*pi/n+(f%2)*.1;q=r0+(f%3)*4;l.ln([(x+cos(a)*q,y+sin(a)*q*.8),(x+cos(a)*(q+(r1-r0)*(.5+.5*(i%2))),y+sin(a)*(q+(r1-r0)*(.5+.5*(i%2)))*.8)],c,2)
    n_=np.array(l.i);n_[GY+4:]=0;im.alpha_composite(Image.fromarray(n_,'RGBA'))
def piso(a):n=np.array(a);n[GY+2:]=0;return Image.fromarray(n,'RGBA')
# 41: en lo oscuro solo se ve su lucecita; luego los ojos; y de golpe se enciende
@entrada('j41',tt=47/72,cin=4.8,zm=.45)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54)
    u=io(u_(f,0,26));dx=130*(1-u);dy=16*sin(f*.22)*(1-u);bl=f in(31,32,35)
    if f<54:
        a=np.array(fig(G,o=2,t=f%36,m=.7*u_(f,42,47)))
        if f<47:
            if f>=24:
                b=np.array(tinte(Image.fromarray(a,'RGBA'),(12,16,38),.95));rr=26+34*u_(f,24,46)+3*sin(f*.7);L0=np.array(fig(G,o=2,t=f%36,solo=2));ys,xs=np.nonzero(L0[...,3]);cx,cy=(CX-54,GY-116) if len(xs)==0 else (xs[xs<CX-40].mean() if (xs<CX-40).any() else CX-54,ys[xs<CX-40].mean() if (xs<CX-40).any() else GY-110);d=((XX-cx)**2+(YY-cy)**2)**.5;m=(d<rr)|((d<rr+9)&((XX+YY)%2==0));b[m]=a[m];e=(a[...,0]>200)&(a[...,1]<110)&(a[...,2]<90)&(YY<GY-60);b[e]=a[e] if f>=38 else b[e];im.alpha_composite(Image.fromarray(b,'RGBA'))
            if not bl:im.alpha_composite(fig(G,dx=dx,dy=dy,t=f%36,solo=2))
        else:im.alpha_composite(Image.fromarray(a,'RGBA'))
    for i in range(12):
        k=(f*2.2+i*17)%130;x=CX-80+i*15+5*sin(f*.2+i)
        if f<66:det(im,lambda l:(l.e(x,GY-k,2.6+i%3,2.6+i%3,CI[0],1.2),l.px(x-1,GY-k-1,BL)),(40,110,160))
    golpe(im,CX-54,GY-112,f-47,7,(255,240,130));rayitas(im,f,(255,240,150),y=GY-62) if 47<=f<53 else None;onda(im,CX,GY-4,f-48,CI[1],12,120)
# 42: la tierra se raja, una loma crece a empujones y hace erupcion
@entrada('j42',tt=46/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54)
    P=(150,112,120);l=L();R=R_(3);v=1-u_(f,50,58)
    for i in range(11):
        e=pi*(-.02+i/10*1.04);q=[(CX,GY)]
        for z in range(int(6*u_(f,0,10))):q.append((q[-1][0]+cos(e)*(8+R.random()*7),min(GY+6,q[-1][1]+sin(e)*1.4+R.uniform(-1.6,2.4))))
        if len(q)>1 and v>.1:l.ln(q,(90,26,34),3);l.ln(q,LV[1 if (f//3+i)%3 else 0],1)
    im.alpha_composite(l.i)
    if 6<f<54:
        esc=.0+.36*eo(u_(f,6,13))+.3*eo(u_(f,18,25))+.34*eo(u_(f,30,38));tem=(f%2)*2-1 if (f<14 or 17<f<26 or 29<f<46) else 0;a=fig(G,esc=max(.06,esc),o=3 if f<46 else 2,lava=0 if f<46 else 1,dx=tem*1.4,t=f%36,m=0 if f<46 else .9) if esc<.999 else fig(G,o=3 if f<46 else 2,lava=0 if f<46 else 1,dx=tem*1.4,t=f%36,m=0 if f<46 else .9);im.alpha_composite(piso(a) if esc<.999 else a)
        for t0 in(6,18,30):polvo(im,CX,GY,f-t0,11,P,1.6+t0/14);chis(im,f,CX,GY-20-t0*2,[(110,76,90),LV[2]],8,t0,1.4)
    if 46<=f<62:
        l=L();h=cl((f-45)/3)*cl((62-f)/6);y0=OFY+6;[l.p([(CX-13*q,y0+4),(CX-(15+4*sin(f))*q,y0-44*h),(CX-34*q,-4),(CX+34*q,-4),(CX+(15-4*sin(f))*q,y0-44*h),(CX+13*q,y0+4)],c) for q,c in((h,LV[2]),(h*.64,LV[1]),(h*.3,LV[0]))];im.alpha_composite(orilla(l.i,(110,24,24)))
    for i in range(16):
        q=f-46-i*.5
        if 0<q<26:
            e=pi*(.1+.8*((i*.618)%1));x=CX+cos(e)*q*6.4;y=OFY-sin(e)*q*7+q*q*.62
            if y<GY:det(im,lambda l:A.bomba(l,x,y,i,q,3+i%4*1.4))
    golpe(im,CX,OFY+6,f-46,5,LV[1]);onda(im,CX,GY,f-46,LV[1],12,130)
# 43: los tentaculos brotan uno por uno y al final sale la cabeza
@entrada('j43',tt=48/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=55:ruge(G,im,f,55);return
    N=6;T=[4+i*4.2 for i in range(N)];hz=u_(f,34,47)
    if hz>0:im.alpha_composite(piso(fig(G,solo=2,o=2 if f>42 else 3,dy=122*(1-rebote(hz)) if hz<1 else 0,t=f%36,m=.8*u_(f,46,50))))
    for i in range(N):
        k=eo(u_(f,T[i],T[i]+9))
        if k>0:
            a=np.array(fig(G,solo=1,nt=i+1,t=f%36))
            if i>0:b=np.array(fig(G,solo=1,nt=i,t=f%36));a[(a==b).all(-1)]=0
            im.alpha_composite(orilla(piso(mov(Image.fromarray(a,'RGBA'),0,96*(1-k)))))
        x=CX+(48,-52,56,-56,40,-40)[i];polvo(im,x,GY,f-T[i],7,(130,96,130),1.8);chis(im,f,x,GY-4,[LV[1],LV[2]],5,T[i],1.2)
    l=L();v=u_(f,28,36)*(1-u_(f,48,55));[l.e(CX,GY+1,58*v*q,9*v*q,c) for q,c in((1,LV[3]),(.82,LV[2]),(.5,LV[1]))] if v>0 else None;n=np.array(l.i);n[:GY-3]=0;b=Image.fromarray(n,'RGBA');im.alpha_composite(b)
    golpe(im,CX,GY-30,f-36,4,LV[1]);chis(im,f,CX,GY-12,[LV[0],LV[1],LV[2]],14,35,2.6);onda(im,CX,GY,f-47,LV[1],12,130)
# 44: se tienden las vias y llega desde lejos, creciendo, hasta frenar
@entrada('j44',tt=48/72,cin=4.8,zm=.3)
def _(G,im,f):
    hx,hy=CX+92,GY-98;v=1-u_(f,54,64);X=lambda u,o:(hx+(CX+o-hx)*u*1.0,hy+(GY+4-hy)*u)
    if v>0:
        l=L();n=15;m=u_(f,0,14)
        for i in range(n):
            u=(i/n)**1.7*1.02
            if i/n>m:continue
            a,b=X(u,-52),X(u,50);w=1+4*u;l.p([(a[0],a[1]),(b[0],b[1]),(b[0],b[1]+w),(a[0],a[1]+w)],MA[2])
        for o in(-40,38):a=X(0,o);b=X(m**1.7,o);l.ln([a,b],FE_[1],3);l.ln([(a[0],a[1]-1),(b[0],b[1]-1)],AC[0],1)
        q=np.array(l.i);q[(np.random.default_rng(2).random((H//4+1,W//4+1)).repeat(4,0).repeat(4,1)[:H,:W])>v]=0;im.alpha_composite(orilla(Image.fromarray(q,'RGBA')))
    if f>=55:ruge(G,im,f,55)
    elif f>=10:
        k=u_(f,12,46);e=.07+.93*k**2.1;x,y=(hx-CX)*(1-k**2.1),(hy-GY)*(1-k**2.1);b=(f%2)*1.4*e*(k<1);rb=-6*sin(pi*u_(f,46,53));a=fig(G,esc=e,dx=x,dy=y+b,t=f*1.4,o=2,m=.3) if e<.985 else fig(G,t=0,o=2,rot=rb,dx=-6*sin(pi*u_(f,46,53)),m=.5)
        for i in range(8):
            q=f-10-i*4.4
            if q>0:kk=u_(10+i*4.4,12,46)**2.1;xx,yy=CX-24*kk+(hx-CX)*(1-kk)+q*1.6,GY-120*kk+(hy-GY)*(1-kk)-q*1.5;r=(4+q*.5)*(.3+kk);det(im,lambda l:l.e(xx,yy,r,r*.9,((226,222,234),(196,192,212))[i%2]),(120,116,140)) if q<22 and yy>4 else None
        im.alpha_composite(a)
        if f<18 or f%8<4:l=L();c=(CX-21*e+x,GY-56*e+y);r=(4 if f<20 else 10*e)*(1.4 if f<20 else 1);l.e(c[0],c[1],r,r,(255,250,200)) if f<30 else None;im.alpha_composite(l.i)
        if 36<f<50:chis(im,(f%6)+14,CX-30,GY-3,[(255,226,130),(255,160,60),BL],9,14,1.7);chis(im,(f%7)+14,CX+20,GY-3,[(255,226,130),(255,160,60)],7,14,1.4)
    golpe(im,CX-52,GY-8,f-47,2.8,(255,200,110));polvo(im,CX,GY,f-46,13,(206,170,130),3.4)
FE_=A.FE
# 45: rebanadas de piedra que llegan de los lados y se apilan
@entrada('j45',tt=49/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=55:ruge(G,im,f,55);return
    a=np.array(fig(G,o=3 if f<49 else 2));y0=OFY-14;n=10;h=(GY+6-y0)/n
    for i in range(n):
        yb=GY+6-i*h;t0=1+i*4.1;k=u_(f,t0,t0+8);b=a.copy();b[:max(0,round(yb-h))]=0;b[round(yb):]=0
        if k<=0:continue
        d=1 if i%2 else -1;q=1-(1-k)**2.4;dx=d*190*(1-q)+(4*sin(f*2) if .97<k<1 else 0);im.alpha_composite(orilla(mov(tinte(Image.fromarray(b,'RGBA'),(200,160,104),.35*(1-k)),dx,-3*(k<1)),(96,66,50)) if k<1 else Image.fromarray(b,'RGBA'))
        if k<1:l=L();[l.r(CX+dx+d*(50+z*9),yb-h*.5+z*4-4,CX+dx+d*(64+z*13),yb-h*.5+z*4-3,(240,214,160)) for z in range(3)];im.alpha_composite(l.i)
        polvo(im,CX,yb,f-t0-8,7,(228,196,140),2.2)
    [golpe(im,CX+x,OFY+36,f-49,2.6,(255,120,90)) for x in(-15,12)];onda(im,CX,GY,f-49,(236,200,130),12,130);rayitas(im,f,(255,226,130)) if 49<=f<54 else None
# 46: un bulto cruza bajo la arena, asoman las pinzas y brinca hacia afuera
@entrada('j46',tt=47/72,cin=4.8,zm=.35)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54);return
    AR=[(255,236,180),(232,192,124),(196,150,92)];u=u_(f,0,20);x=CX+110-150*u if u<1 else CX-40+40*io(u_(f,20,27));l=L()
    if f<34:
        h=(11+3*sin(f*.9))*(1-u_(f,30,34));l.e(x,GY+4,34,h+6,AR[2]);l.e(x-3,GY+3,31,h+4,AR[1]);l.e(x-10,GY-h*.4,14,h*.4+1,AR[0]);n=np.array(l.i);n[GY+4:]=0;b=Image.fromarray(n,'RGBA')
        if 20<=f:a=fig(G,dx=x-CX,dy=66-26*sin(pi*u_(f,20,33))-6*sin(f*.8),t=f*2,o=3);im.alpha_composite(piso(a))
        im.alpha_composite(orilla(b,(130,90,60)));[polvo(im,x+30+q*16,GY,(f*1.2+q*3)%9,5,AR[1],1.5) for q in range(3) if f<21]
    else:
        k=u_(f,34,47);a=fig(G,dy=-66*sin(pi*k)+60*(1-k)**3,rot=-26*(1-k)+0,t=f*2,o=2,m=.8) if k<1 else fig(G,o=2,sq=1+9*(1-u_(f,47,53)));im.alpha_composite(piso(a) if k<.4 else a)
    for i in range(20):
        q=f-33-i*.3
        if 0<q<22:
            e=pi*(.08+.84*((i*.618)%1));vv=5+(i%4)*1.2;X,Y=CX+cos(e)*q*vv,GY-sin(e)*q*vv*1.6+q*q*.55
            if Y<GY:det(im,lambda l:l.e(X,Y,4-(i%3),3.4-(i%3)*.8,AR[i%3]),(130,90,60))
    polvo(im,CX,GY,f-33,13,AR[1],3.4);polvo(im,CX,GY,f-47,13,AR[1],3.6);onda(im,CX,GY,f-47,AR[0],12,130);golpe(im,CX-40,GY-10,f-47,2.6,(180,240,110))
# 47: entra marchando tieso, paso por paso, y saluda
@entrada('j47',tt=46/72,cin=4.8,zm=.35)
def _(G,im,f):
    n=6;p=min(n,f/6.2);i=int(p);u=p-i;k=io(cl(u*1.7));dx=162*(1-(i+k)/n) if p<n else 0;lift=9*sin(pi*cl(u*1.7)) if p<n else 0
    if f>=57:ruge(G,im,f,57)
    else:
        s_=1 if 41<=f<54 else 0;patas(im,G['pie'],G['cp'],G['xs'],(lift*1.2 if i%2==0 else 0,lift*1.2 if i%2 else 0,0),dx);im.alpha_composite(fig(G,dx=dx,dy=-lift*.3,inc=(3 if i%2 else -3)*sin(pi*cl(u*1.7)) if p<n else 0,saludo=s_,o=2 if f>46 else 0,pd=0,sq=1+(3 if u<.12 and p<n else 0)))
    for q in range(1,n+1):polvo(im,CX+162*(1-q/n)-14,GY,f-q*6.2+2,6,(226,216,220),1.7);onda(im,CX+162*(1-q/n),GY,f-q*6.2+2,(255,226,170),7,44)
    if f<57:
        for q in range(4):   # notas de tambor
            z=(f*1.5+q*11)%44;xx=CX+dx+20+q*9;C.nota and det(im,lambda l:C.nota(l,xx,GY-104-z*.8,q*2,f)) if z<34 and f<40 else None
    golpe(im,CX-26,GY-104,f-43,2.4,(255,226,130));rayitas(im,f,(255,226,130),y=GY-66) if 46<=f<52 else None
# 48: se carga por bloques, como computadora vieja, y se prende la pantalla
_ord=np.random.default_rng(5).random((60,60))
@entrada('j48',tt=49/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    on=f>=49;a=fig(G,pant=1 if on else 0,o=2,t=f%36 if on else 0)
    if f<38:
        z=16 if f<18 else 8 if f<27 else 4 if f<33 else 2;n=np.array(a).astype(int);hh,ww=H//z,W//z;q=n[:hh*z,:ww*z].reshape(hh,z,ww,z,4);al=q[...,3].sum((1,3));c=(q[...,:3]*(q[...,3:]>0)).sum((1,3))/np.maximum(1,(q[...,3]>0).sum((1,3)))[...,None];on_=al>255*z*z*.3
        if z==16:row=np.arange(hh)[:,None];col=np.arange(ww)[None,:];g=(row-(OFY-20)//z)*ww+(col);tot=(GY-OFY+30)//z*ww;on_&=g<tot*u_(f,1,17)
        o=np.zeros((H,W,4),np.uint8);c=(c//32*32+16) if z>4 else c;o[:hh*z,:ww*z,:3]=c.repeat(z,0).repeat(z,1).astype(np.uint8);o[:hh*z,:ww*z,3]=(on_*255).repeat(z,0).repeat(z,1)
        if z>=8:gr=((XX%z)==z-1)|((YY%z)==z-1);o[gr&(o[...,3]>0),:3]=(o[gr&(o[...,3]>0),:3]*.72).astype(np.uint8)
        im.alpha_composite(orilla(Image.fromarray(o,'RGBA'),(60,240,250) if f%4<2 else (30,24,60)))
        if z==16:
            k=u_(f,1,17)*((GY-OFY+30)//16);y=OFY-20+int(k)*16;xx=(k%1)*W;l=L();l.r(max(CX-70,min(CX+60,xx)),y,max(CX-70,min(CX+60,xx))+12,y+13,BL);im.alpha_composite(l.i)
        l=L();x0=CX-44;l.r(x0-2,2,x0+90,12,(20,14,40));l.r(x0,4,x0+88*u_(f,0,37),10,CY);im.alpha_composite(orilla(l.i,BL))
    else:
        im.alpha_composite(a);y=GY-150+(GY-34-(GY-150))*u_(f,38,46)**2;w=(6,4,1.4,4)[f%4]
        if f<46:det(im,lambda l:(l.e(CX-10,y,w,7,OR[1]),l.e(CX-10-w*.3,y-2,w*.4,3,OR[0])))
    golpe(im,CX-10,GY-24,f-46,2.2,OR[1])
    if f in(49,50,53):im.paste(tinte(im,(200,255,255),.7),(0,0))
    golpe(im,CX-2,GY-76,f-49,5,CY);rayitas(im,f,(120,240,250),y=GY-64) if 49<=f<55 else None
# 49: las piezas llegan volando y se ensamblan
@entrada('j49',tt=48/72,cin=5.0,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    PZ=(((1,),0,(0,150),0),((2,),9,(-230,-40),200),((5,),18,(200,-60),-260),((3,),24,(-240,20),260),((4,),33,(0,-190),360))
    for part,t0,(dx,dy),gi in PZ:
        k=u_(f,t0,t0+10)
        if k<=0:continue
        e=1-(1-k)**2.6;a=fig(G,partes=part,o=3 if f<48 else 2,t=f%36 if f>=48 else 0)
        if part==(1,):a=piso(mov(a,0,dy*(1-e))) if k<1 else a
        elif k<1:
            a=a.rotate(gi*(1-e),Image.NEAREST,center=(CX,GY-70));a=mov(a,dx*(1-e),dy*(1-e))
            l=L();x,y=CX+dx*(1-e),GY-70+dy*(1-e);d=math.hypot(dx,dy);[l.ln([(x+dx/d*(26+q*5)-dy/d*(q-1)*9,y+dy/d*(26+q*5)+dx/d*(q-1)*9),(x+dx/d*(60+q*9)-dy/d*(q-1)*9,y+dy/d*(60+q*9)+dx/d*(q-1)*9)],(255,240,170),2) for q in range(3)];im.alpha_composite(l.i)
        im.alpha_composite(orilla(a) if k<1 else a)
    for t0,x,y in((10,0,8),(19,0,58),(28,40,66),(34,-40,66),(43,0,84)):golpe(im,CX+x,GY-y,f-t0,3,(255,240,150));chis(im,f,CX+x,GY-y,[BL,(255,226,110)],7,t0,1.5)
    onda(im,CX,GY,f-43,LD_[2][1],12,130);rayitas(im,f,(255,240,150),y=GY-64) if 48<=f<55 else None
    if f==48:im.paste(tinte(im,BL,.8),(0,0))
LD_=B.LD
# 50: se clava el fierro, se van ensartando las carnes, cae la piña y se prende
@entrada('j50',tt=49/72,cin=4.8,zm=.35)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    k=u_(f,0,7)**2;vib=3*sin(f*2.6)*(1-u_(f,7,14)) if f>=7 else 0;nc=0 if f<11 else min(12,int((f-10)/1.9)+1);pz=f>=42;fu=0 if f<46 else 1.3*eo(u_(f,46,50))-.3*u_(f,50,55)
    im.alpha_composite(fig(G,dy=-(1-k)*210,dx=vib*.6,capas=nc,pina=1 if pz else 0,fuego=fu,o=3 if f<49 else 2,t=f%36,m=.8*u_(f,49,52),sq=1+7*sin(pi*u_(f,42,46)),inc=vib*.5,pd=k>=1))
    polvo(im,CX,GY,f-7,11,s=2.8);golpe(im,CX,GY-6,f-7,2.4,(230,236,250))
    for i in range(12):   # carnes que llegan girando
        q=u_(f,10+i*1.9-7,10+i*1.9+.6)
        if 0<q<1:
            d=1 if i%2 else -1;y=GY-28-i*6.4;x=CX+d*170*(1-q)**1.3;w=(15+i*2.2-max(0,i-9)*5)*(.4+.6*abs(cos(q*9)));det(im,lambda l:(l.rr(x-w,y-4,x+w,y+3,B.CN[1]),l.r(x-w+1,y-4,x+w*.4,y-3,B.CN[0]),l.r(x+w*.6,y-2,x+w,y+3,B.CN[2])))
        golpe(im,CX+(20 if i%2 else -20),GY-28-i*6.4,f-(10+i*1.9),1.1,(255,190,110))
    if 34<=f<42:p=u_(f,34,42);det(im,lambda l:B.pina(l,CX-1,OFY+10-(1-p*p)*130,16,f))
    golpe(im,CX,OFY+24,f-42,3.4,OR[1]);chis(im,f,CX,OFY+20,[OR[1],OR[0],B.HJ[1]],10,42,1.8);onda(im,CX,GY,f-46,LV[1],12,130)
# 51: se prenden las veladoras, los petalos forman su silueta y se van con el viento
_fl=None
@entrada('j51',tt=49/72,cin=5.0,zm=.45)
def _(G,im,f):
    global _fl
    if _fl is None:
        m=np.array(fig(G,pd=0))[...,3]>0;R=np.random.default_rng(6);P=[]
        for y in range(OFY-20,GY,9):
            for x in range(CX-70,CX+70,9):
                X,Y=x+int(R.integers(-3,4))+(y//9%2)*4,y+int(R.integers(-2,3))
                if 0<=Y<H and 0<=X<W and m[Y,X]:P.append((X,Y,R.random(),int(R.integers(0,3))))
        _fl=sorted(P,key=lambda p:-p[1]+p[2]*26)
    if f>=56:ruge(G,im,f,56)
    elif f>=44:im.alpha_composite(fig(G,o=2,t=f%36,k=.5))
    V=[(CX+d*(70+i*13),GY-2-i*5+ (i%2)*4) for i in range(4) for d in(-1,1)];l=L()
    for i,(x,y) in enumerate(sorted(V,key=lambda p:p[1])):
        q=f-1-i*2.2
        if q>0 and x<W-4:
            h=(16+(i%3)*5)*eo(q/4);l.r(x-4,y-h,x+4,y,((250,240,224),(255,150,190),(150,220,230))[i%3]);l.r(x+2,y-h,x+4,y,((214,200,190),(206,96,140),(100,170,190))[i%3])
            if q>4:llama(l,x,y-h,9*(1-u_(f,66,72)*0),14,f*.5+i)
    im.alpha_composite(orilla(l.i))
    n=len(_fl)
    if 12<f<47:
        ls=[L() for _ in range(6)]
        for i,(x,y,r,c) in enumerate(_fl):
            t0=12+i/n*20;q=(f-t0)/7
            if q<=0:continue
            if f<43:e=eo(q);X,Y=x+(1-e)*120*cos(i*2.4+q*2),y-(1-e)*(90+60*r)
            else:z=f-43;X,Y=x-z*(9+r*10),y-z*(3+r*6)+4*sin(z+i)
            if Y>2 and X>-6:C.flor(ls[i*7%6],X,Y,5.4,((255,150,40),(255,190,60),(236,110,40))[c],(255,232,140),5,i)
        [im.alpha_composite(orilla(q.i,(130,50,30))) for q in ls]
    for i in range(18):
        z=f-46-i*.4
        if 0<z<24:x,y=CX+60-((i*47)%150)-z*6,GY-120+((i*31)%110)+z*1.6+4*sin(z*.4+i);l=L();C.flor(l,x,y,4,((255,150,40),(255,190,60),PC[0])[i%3]);im.alpha_composite(orilla(l.i,(130,50,30))) if x>-6 and y<GY else None
    rayitas(im,f,(255,206,120),y=GY-66) if 49<=f<55 else None
# 52: llega rodando el puesto cerrado, algo golpea por dentro y se levanta la cortina
@entrada('j52',tt=47/72,cin=5.0,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    u=eo(u_(f,0,16));dx=170*(1-u);kn=[t for t in(21,26,31) if 0<=f-t<4];co=eo(u_(f,37,44));br=(4*sin(pi*(f-kn[0])/4) if kn else 0)
    im.alpha_composite(fig(G,dx=dx+(kn and ((f%2)*2-1) or 0),dy=-br,rot=0,cortina=co,atk=1 if f<14 else 0,j=-9 if f<14 else -99,t=f*2 if f<16 else 0,o=3 if f<47 else 2,m=.9*u_(f,47,50),sq=1,inc=4*sin(pi*u_(f,12,20))))
    if f<16:[polvo(im,CX+dx+40+q*12,GY,(f*1.2+q*3)%9,5,(150,160,186),1.6) for q in range(3)]
    for t in(21,26,31):golpe(im,CX+(-16,14,-2)[(t-21)//5],GY-64,f-t,2.4,(230,236,250));polvo(im,CX,GY,f-t,9,(150,160,186),2)
    if f>=36:   # humo verde
        for i in range(12):
            z=f-37-i*.5
            if 0<z<22:e=pi*(.05+.9*((i*.618)%1));x,y=CX+cos(e)*z*5,GY-60-sin(e)*z*3.4-z;r=(9-i%4)*(1-z/24);l=L();l.e(x,y,r,r*.86,C.VE[1 if i%2 else 2]);im.alpha_composite(trama(orilla(l.i,(20,70,50))))
    golpe(im,CX-6,GY-80,f-44,4,C.VE[1]);chis(im,f,CX,GY-50,[C.VE[1],C.VE[0]],12,44,2);rayitas(im,f,C.VE[1],y=GY-66) if 47<=f<55 else None
# 53: dos reflectores lo buscan en lo oscuro, lo encuentran y abre la tapa
@entrada('j53',tt=48/72,cin=5.0,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    k=io(u_(f,24,33));x1=CX+92*sin(f*.17+.4)*(1-k)-6*k;x2=CX-96*sin(f*.14+.9)*(1-k)+6*k;ta=eo(u_(f,38,46));a=fig(G,tapa=ta,o=3 if f<34 else 2,t=f%36 if f>44 else 0,m=.7*u_(f,47,50));b=np.array(tinte(a,(12,10,26),.93));o=np.array(a);m=np.zeros((H,W),bool)
    for x in(x1,x2):r=34+26*k;m|=((XX-x)**2/r**2+(YY-(GY-52))**2/(r*1.25)**2)<1
    if f>=36:m[:]=1
    b[m]=o[m];v=1-u_(f,50,56);l=L()
    for x,xa,c in((x1,CX-70,(255,246,190)),(x2,CX+72,(190,236,255))):
        r=(34+26*k);l.p([(xa-5,0),(xa+5,0),(x+r,GY-20),(x+r*.8,GY+2),(x-r*.8,GY+2),(x-r,GY-20)],c)
    n=np.array(l.i);n[((YY+XX)%2==0)|((YY%4)==0)]=0;n[...,3]=np.where(n[...,3]>0,int(150*v),0);im.alpha_composite(Image.fromarray(n,'RGBA'));im.alpha_composite(Image.fromarray(b,'RGBA'))
    l=L();[(l.p([(xa-9,-2),(xa+9,-2),(xa+6,9),(xa-6,9)],HN_[1]),l.r(xa-6,8,xa+6,10,c)) for xa,c in((CX-70,(255,246,190)),(CX+72,(190,236,255)))] if v>0 else None;im.alpha_composite(orilla(l.i))
    for i in range(12):
        z=f-40-i*.9
        if 0<z<24:e=pi*(.1+.8*((i*.618)%1));x,y=CX+6+cos(e)*z*5,GY-92-sin(e)*z*4.4+4*sin(z*.5);det(im,lambda l:C.nota(l,x,y,i,z)) if y>2 else None
    golpe(im,CX,GY-90,f-46,4,(210,170,255));onda(im,CX,GY,f-46,(200,160,255),12,130)
HN_=B.HN
# 54: se infla un globo de chicle, truena y el pastel estaba adentro
@entrada('j54',tt=46/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=55:ruge(G,im,f,55);return
    CH=[(255,226,240),(255,150,200),(232,96,164),(170,50,120)]
    if f<43:
        k=.12+.3*eo(u_(f,2,9))+.26*eo(u_(f,13,20))+.36*eo(u_(f,24,33))+.06*u_(f,33,43);w=.05*sin(f*.9)*(1+2*u_(f,33,43));r=66*k;l=L();y=GY-r*.98;l.e(CX,GY-2,r*.4,5*k+1,CH[2]);l.e(CX+1,y+1,r*(1+w),r*(1-w),CH[2]);l.e(CX-r*.05,y-r*.05,r*.93*(1+w),r*.93*(1-w),CH[1]);l.e(CX-r*.36,y-r*.42,r*.3,r*.2,CH[0]);l.e(CX-r*.5,y-r*.14,r*.08,r*.12,BL);n=orilla(l.i,CH[3])
        if f>22:s_=np.array(tinte(fig(G,fuego=0,o=3),CH[3],1));s_[(YY+XX)%2==0]=0;m=np.array(l.i)[...,3]>0;s_[~m]=0;s_[...,3]=(s_[...,3]*u_(f,22,34)*.8).astype(np.uint8);n.alpha_composite(Image.fromarray(s_,'RGBA'))
        im.alpha_composite(mov(n,((f%2)*2-1)*(f>35),0))
    else:
        im.alpha_composite(fig(G,o=2 if f>46 else 3,fuego=0 if f<47 else 1.4*eo(u_(f,47,51))-.4*u_(f,51,55),t=f%36,sq=1-9*sin(pi*u_(f,43,49)),m=.8*u_(f,47,51)))
        for i in range(22):
            e=i*2.39996;z=f-43;vv=6+(i%4)*2.4;x,y=CX+cos(e)*(50+z*vv),GY-64+sin(e)*(54+z*vv)*.9+z*z*.45
            if z<18 and y<GY:det(im,lambda l:(l.e(x,y,(8-i%4)*(1-z/20),(6-i%3)*(1-z/20),CH[1]),l.e(x-1,y-1,2.4*(1-z/20),1.8*(1-z/20),CH[0])),CH[3])
        l=L();[l.e(CX+x,GY+1,14*(1-u_(f,56,70)),3.4*(1-u_(f,56,70)),CH[1]) for x in(-48,-10,44)] if f<55 else None;im.alpha_composite(orilla(l.i,CH[3]))
    golpe(im,CX,GY-62,f-43,8,(255,170,214));rayitas(im,f,(255,190,226),y=GY-62) if 43<=f<48 else None
# 55: barras de ecualizador bailan, suben todas y al bajar aparece
@entrada('j55',tt=47/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56)
    n=13;x0=CX-66;w=10;a=np.array(fig(G,o=2,t=f%36,m=.8*u_(f,46,50))) if f<56 else None;l=L();CO=(PC[1],PC[1],PC[3],PC[3],PC[2],PC[2],PC[5],PC[0],PC[0],PC[4],PC[4],PC[4],BL,BL,BL,BL,BL,BL,BL,BL,BL,BL)
    vis=np.zeros((H,W),bool)
    for i in range(n):
        be=abs(sin(f*.26))*.7+.3;hh=(18+46*abs(sin(i*1.7+f*.19))*be+20*abs(sin(i*.6-f*.33))*be)*u_(f,0,5);up=io(u_(f,28+abs(i-6)*.5,36+abs(i-6)*.5));dn=io(u_(f,38+abs(i-6)*.6,49+abs(i-6)*.6));h=(hh*(1-up)+146*up)*(1-dn);x=x0+i*w
        for q in range(int(h/7)):c=CO[min(len(CO)-1,q)] if not up or q<12 else PC[(q+f)%6];l.r(x,GY-q*7-5,x+w-2,GY-q*7,c);l.r(x,GY-q*7-5,x+w-4,GY-q*7-5,tuple(min(255,int(v*.5+128)) for v in c))
        if up>=1:vis[:max(0,int(GY-h)),x:x+w]=1
    if a is not None:
        if f>=37:vis[:,:x0]|=f>=44;vis[:,x0+n*w:]|=f>=44;a[~vis]=0;im.alpha_composite(Image.fromarray(a,'RGBA'))
    im.alpha_composite(orilla(l.i,(40,20,60)))
    for i in range(8):
        z=(f*1.8+i*13)%60
        if f<44:x=CX-90+i*25;det(im,lambda l:C.nota(l,x+5*sin(z*.2),GY-60-z*1.3,i,f)) if z<50 else None
    onda(im,CX,GY,f-48,(255,130,200),12,140);rayitas(im,f,PC[f%6],y=GY-62) if 48<=f<55 else None
# 56: dos luces neon dibujan su contorno, se rellena de cuadricula y se enciende
@entrada('j56',tt=48/72,cin=5.0,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    a=fig(G,o=3 if f<48 else 2,t=0);n=np.array(a);m=n[...,3]>0;e=m.copy();e[2:-2,2:-2]=m[2:-2,2:-2]&~(m[:-4,2:-2]&m[4:,2:-2]&m[2:-2,:-4]&m[2:-2,4:]);an=np.arctan2(XX-CX,YY-(GY-56));u=pi*u_(f,1,24);o=np.zeros_like(n);on=e&(np.abs(an)<u);o[on&(an<0)]=(*CY,255);o[on&(an>=0)]=(*MG,255);q=on&(np.abs(an)>u-.12);o[q]=(*BL,255)
    y=GY+4-150*io(u_(f,24,40));g=m&(YY>y);rej=((YY%6)==0)|((XX%6)==0)
    if f>=24:o[g&~e]=(20,26,70,255);o[g&rej&~e]=(50,150,190,255)
    y2=GY+4-150*io(u_(f,33,47));h=YY>y2
    if f>=33:o[h]=n[h];z=h&e;o[z]=np.where((an<0)[...,None],np.array((*CY,255)),np.array((*MG,255)))[z] if f<47 else o[z]
    im.alpha_composite(Image.fromarray(o.astype(np.uint8),'RGBA') if f<48 else a);l=L()
    if 24<=f<47:[(l.r(CX-70,yy-1,CX+70,yy+1,c),l.r(CX-70,yy,CX+70,yy,BL)) for yy,c in((y,CY),(y2,MG)) if yy<GY+3 and yy>OFY-26]
    if f<25:
        for d,c in((-1,CY),(1,MG)):
            z=m&e&(np.abs(np.abs(an)-u)<.08)&((an<0) if d<0 else (an>=0));ys,xs=np.nonzero(z)
            if len(xs):x,yy=xs.mean(),ys.mean();l.e(x,yy,5,5,c);l.e(x,yy,2.6,2.6,BL)
    im.alpha_composite(l.i);golpe(im,CX-3,GY-64,f-48,6,CY);rayitas(im,f,(MG if f%2 else CY),y=GY-62) if 48<=f<55 else None;im.paste(tinte(im,(200,250,255),.7),(0,0)) if f in(48,50) else None
# 57: su sombra crece detras de una puerta de papel, la corta en diagonal y las mitades caen
@entrada('j57',tt=48/72,cin=5.0,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    x0,x1,y0=CX-64,CX+64,GY-140;k=eo(u_(f,0,9));dx=190*(1-k);l=L();M=[(170,116,76),(120,76,54)];l.r(x0,y0,x1,GY+2,M[1]);l.r(x0+4,y0+5,x1-4,GY-3,(255,236,190));P=np.array(l.i)
    if f>=9 and f<37:
        s_=np.array(tinte(fig(G,esc=.62+.38*io(u_(f,10,32)),pd=0,o=3,t=f%36),(70,40,54),1));z=(s_[...,3]>0)&(XX>x0+4)&(XX<x1-4)&(YY>y0+5)&(YY<GY-3);P[z]=(96,58,66,255) if f<20 else (66,36,50,255)
        if f>=26:l=L();e=.5+.5*sin(f*.9);B.ojosG(l,CX-19,CX+4,19+OFY,2,14,10,0);q=np.array(l.i);z=q[...,3]>0;P[z]=q[z]
    elif f>=37:P[(P[...,3]>0)&(XX>x0+4)&(XX<x1-4)&(YY>y0+5)&(YY<GY-3)]=(255,236,190,255)
    l=L(Image.fromarray(P,'RGBA').height);l.i=Image.fromarray(P,'RGBA');l.d=ImageDraw.Draw(l.i);[l.r(x-1,y0,x+1,GY+2,M[1]) for x in(CX-42,CX-21,CX,CX+21,CX+42)];[l.r(x0,y,x1,y+1,M[1]) for y in range(y0+28,GY-34,24)];l.r(x0,GY-32,x1,GY+2,M[0]);l.r(x0,GY-32,x1,GY-30,(214,160,110));l.r(x0,y0,x1,y0+5,M[0]);l.r(x0,y0,x0+4,GY+2,M[0]);l.r(x1-4,y0,x1,GY+2,M[0]);p=orilla(l.i)
    if f<37:im.alpha_composite(mov(p,dx,0))
    else:
        im.alpha_composite(fig(G,o=2 if f>47 else 3 if f<42 else 0,t=0));q=f-37;z=q*q*.62;D_=(YY-(GY-62))+(XX-CX)*.62
        for d in(-1,1):b=np.array(p);b[(D_*d<0)]=0;b=Image.fromarray(b,'RGBA').rotate(-d*q*1.5,Image.NEAREST,center=(CX+d*70,GY-60));im.alpha_composite(piso(mov(b,d*(q*4.4+4),z*(1.2 if d>0 else .8)-q*(3 if d<0 else 0)))) if q<17 else None
    if 34<=f<41:
        z=cl((f-34)/2);w=6*(1-u_(f,36,41));l=L();[l.p([(CX-110,GY-62+68),(CX-110+220*z,GY-62+68-136*z-w*c_),(CX-110+220*z,GY-62+68-136*z+w*c_*.4)],c) for c_,c in((1,D.SK[0]),(.5,BL))];[l.p([(CX-108,GY+5),(CX,GY-62-w*c_),(CX+110,GY-131),(CX,GY-62+w*c_)],c) for c_,c in((1,D.SK[0]),(.5,BL))] if z>=1 else None;im.alpha_composite(orilla(piso(l.i),(130,30,70)))
    for i in range(16):
        z=f-38-i*.6
        if 0<z<28:x,y=CX+70-((i*53)%150)-z*4,GY-126+((i*37)%110)+z*1.8+3*sin(z*.4+i);l=L();l.p([(x-3.4,y),(x,y-2.4),(x+4,y),(x,y+2)],D.SK[i%2]);im.alpha_composite(orilla(l.i,(150,60,100))) if y<GY else None
    golpe(im,CX-46,GY-96,f-48,3,D.SK[1]);rayitas(im,f,D.SK[1],y=GY-62) if 48<=f<55 else None
# 58: cruza volando la pantalla, da la vuelta y se enrosca
_cam=None
@entrada('j58',tt=48/72,cin=5.0,zm=.25)
def _(G,im,f):
    global _cam
    if _cam is None:
        P=curva([(CX+150,-60),(CX+90,-72),(CX+10,-66),(CX-80,-40),(CX-150,10),(CX-168,60),(CX-130,92),(CX-70,70),(CX-30,20),(CX+30,-30),(CX+84,-20),(CX+104,30),(CX+84,70)]+D.CD[::-1],420);S_=[0]
        for i in range(1,len(P)):S_.append(S_[-1]+math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]))
        _cam=(P,S_)
    if f>=56:ruge(G,im,f,56);return
    P,S_=_cam;T=S_[-1];Q=curva(D.CD,30);lon=sum(math.hypot(Q[i][0]-Q[i-1][0],Q[i][1]-Q[i-1][1]) for i in range(1,31));d=lon/30;h=T*(.02+.98*(1-(1-u_(f,0,50))**1.55));pts=[]
    for i in range(31):
        z=max(0,h-i*d);j=min(len(P)-1,max(0,int(np.searchsorted(S_,z))));x,y=P[j]
        if h-i*d<0:x,y=P[0][0]+(i*d-h),P[0][1]
        pts.append((x,y))
    b=u_(f,48,55);st=S(t=f,o=2,m=.5+.5*sin(f*.4) if f<46 else .3);st.modo='in';Z=[(x+1.8*sin(i*.6),y+2.2*sin(i*.8+1)) for i,(x,y) in enumerate(Q)];st.pts=[(p[0]*(1-b)+q[0]*b,p[1]*(1-b)+q[1]*b) for p,q in zip(pts,Z)];l=L(H,OFY-G['vuela'])
    if f<46:st.cab=0;q=st.pts;D.cuerpoD(l,q[1:],f);D.cabezaD(l,q[0][0]-8,q[0][1]-6,1,st.m,f,2)
    else:G['f'](l,st)
    im.alpha_composite(orilla(l.i));l=L()
    for i in range(18):
        z=f-i*.9
        if 0<z:
            j=min(len(P)-1,int(np.searchsorted(S_,max(0,h-lon-i*13))));x,y=P[j]
            if h-lon-i*13>0 and f<50:l.r(x-2+(i*7)%9-4,y+OFY-8+(i*5)%11-5,x+1+(i*7)%9-4,y+OFY-6+(i*5)%11-5,(CY,MG,BL)[i%3])
    im.alpha_composite(l.i);golpe(im,CX-20,GY-80,f-48,5,CY);rayitas(im,f,(MG if f%2 else CY),y=GY-62) if 48<=f<55 else None
# 59: se juntan las nubes, caen tres rayos y le cae la corona
@entrada('j59',tt=49/72,cin=4.8,zm=.4)
def _(G,im,f):
    if f>=56:ruge(G,im,f,56);return
    N_=D.NU
    if f<39:
        l=L();Q=[]
        for i in range(12):
            e=i*2*pi/12+.3;t0=i*1.2;u=io(u_(f,t0,t0+17));R=(1-u)*170;tx,ty,rf=((-32,-46,18),(30,-68,20),(-20,-68,20),(36,-46,18),(2,-80,24),(0,-42,28),(-16,-28,16),(18,-28,16),(-40,-56,13),(12,-60,22),(-6,-58,24),(42,-58,13))[i];x,y=CX+tx+cos(e)*R,GY+ty-6+sin(e)*R*.7;Q.append((x,y,11+(rf-11)*u+1.4*sin(f*.4+i),i))
        k=u_(f,22,34);cc=lambda c:tuple(int(v*(1-.42*k)) for v in c);[l.e(x+2,y+3,r,r*.84,cc(N_[2])) for x,y,r,i in Q];[l.e(x,y,r*.92,r*.76,cc(N_[1])) for x,y,r,i in Q];[l.e(x-r*.3,y-r*.34,r*.42,r*.26,cc(N_[0])) for x,y,r,i in Q];im.alpha_composite(orilla(l.i,(50,58,104)))
        if 26<f<39 and f%5<3:l=L();ojosG(l,CX-26,CX+7,45+OFY-G['vuela'],2,17,12,0);im.alpha_composite(l.i)
    else:im.alpha_composite(fig(G,o=2 if f>=47 else 0,corona=1 if f>=47 else 0,t=f%36,m=.8*u_(f,49,52)))
    for t0,x in((22,-34),(30,30),(38,0)):
        if 0<=f-t0<5:rayoz(im,CX+x,0,GY-(0 if t0<38 else 40),t0+int((f-t0)/2),D.AMA[1],5 if t0<38 else 8,18*(1 if x>0 else -1));golpe(im,CX+x,GY-(4 if t0<38 else 60),f-t0,3 if t0<38 else 7,D.AMA[1])
        polvo(im,CX+x,GY,f-t0,9,N_[1],2.2)
    if 40<=f<47:k=u_(f,40,47);l=L(H,OFY-G['vuela']-(1-k*k)*150);D.corona59(l,0);im.alpha_composite(orilla(l.i).rotate(26*(1-k),Image.NEAREST,center=(CX,OFY)) if k<1 else orilla(l.i))
    golpe(im,CX,OFY+4,f-47,4,D.AMA[1]);chis(im,f,CX,OFY+8,[D.AMA[0],D.AMA[1]],10,47,1.8);rayitas(im,f,D.AMA[1],y=GY-66) if 49<=f<55 else None
# 60: se rasga el vacio, dos garras lo abren, un ojo mira y sale el Devorador
@entrada('j60',tt=50/72,cin=5.6,zm=.5)
def _(G,im,f):
    if f>=57:ruge(G,im,f,57)
    cy=GY-62;w=(3*u_(f,2,8)+7*eo(u_(f,9,14))+44*io(u_(f,18,32)))*(1-io(u_(f,46,56)));hh=(20+50*eo(u_(f,2,12)))*(1-u_(f,48,57)*.6);l=L()
    if w>.4:
        def forma(k,z=1):
            P=[];n=12
            for i in range(n+1):v=i/n;P.append((CX-(w*sin(pi*v)**.7+k)*z-3*sin(i*2.3)*(0<i<n),cy-hh-k+(2*hh+2*k)*v))
            Q=[(CX+(w*sin(pi*(1-i/n))**.7+k)*z+3*sin(i*1.9)*(0<i<n),cy+hh+k-(2*hh+2*k)*i/n) for i in range(n+1)];return P+Q
        l.p(forma(5),D.HV[0]);l.p(forma(2.6),D.HV[1]);l.p(forma(1),BL);l.p(forma(0),(14,6,30));R=R_(4)
        for i in range(40):
            x,y=CX+R.uniform(-1,1)*w*.8,cy+R.uniform(-1,1)*hh*.8
            if abs(x-CX)<w*.8*max(0,1-abs(y-cy)/hh)**.6:l.r(x,y,x,y,((255,240,255),(190,150,250),(120,190,250))[i%3])
        k=eo(u_(f,22,28))*(1-u_(f,36,40))
        if k>0:
            ap=k*(1 if f%19 not in(9,10) else .15);px=5*sin(f*.5);l.p([(CX-30*k,cy),(CX-14*k,cy-17*ap),(CX+14*k,cy-17*ap),(CX+30*k,cy),(CX+14*k,cy+17*ap),(CX-14*k,cy+17*ap)],(250,236,250));l.e(CX+px,cy,13*k,15*ap,RO[1]);l.e(CX+px,cy,9*k,11*ap,RO[2]);l.e(CX+px,cy,2.6*k,13*ap,NG);l.e(CX+px-5,cy-5*ap,3*k,3*ap,BL)
        im.alpha_composite(orilla(l.i,(50,10,70)))
        for i in range(14):
            z=(f*2.1+i*9)%44;e=i*2.39996;x,y=CX+cos(e)*(w+8+z*1.7),cy+sin(e)*(hh*.8+z);det(im,lambda l:l.p([(x-3,y+1),(x,y-3.4),(x+3,y)],D.HV[1 if i%2 else 0]),(50,10,70)) if 6<f<50 and y<GY and z<36 else None
    if 34<=f<57:
        k=io(u_(f,34,49));a=fig(G,parte=0 if f>=50 else 1,esc=.4+.6*k,dy=-30*(1-k),o=2 if f>=50 else 3 if f<42 else 0,ojo=1 if f>=42 else 0,t=f%36,m=.9*u_(f,50,54)) if k<1 else fig(G,parte=0 if f>=50 else 1,o=2,t=f%36,m=.9*u_(f,50,54));im.alpha_composite(tinte(a,(24,8,46),.85*(1-u_(f,38,49))))
    if 12<=f<50:   # garras que jalan las orillas
        k=eo(u_(f,12,18));z=io(u_(f,36,49));g=fig(G,parte=2,t=f%36);n=np.array(g)
        for d in(-1,1):
            b=n.copy();b[(XX-CX)*d<0]=0;x=(d*(w+2)-d*51)*(1-z);y=-(36-10*d)*(1-z)-6*(1-k);im.alpha_composite(mov(Image.fromarray(b,'RGBA'),x+((f%2)*2-1)*(18<f<32)*.8,y)) if k>.2 else None
    golpe(im,CX,cy,f-9,3.4,D.HV[1]);golpe(im,CX,cy,f-50,9,D.HV[1]);onda(im,CX,GY,f-50,D.HV[1],14,150);onda(im,CX,GY,f-54,D.HV[2],12,120);rayitas(im,f,D.HV[1],y=cy,r0=74,r1=104) if 50<=f<57 else None
if __name__=='__main__':
    import sys
    N=sys.argv[2].split(',');F=[3,8,14,20,26,32,37,41,44,47,50,58];v=Image.new('RGB',(len(F)*200,len(N)*178),(140,146,140))
    for r,n in enumerate(N):
        for c,f in enumerate(F):q=cuadro(n,'in',f).crop((CX-104,12,CX+96,190));v.paste(q,(c*200,r*178),q)
    v.save(sys.argv[1])
