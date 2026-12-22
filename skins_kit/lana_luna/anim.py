"""animaciones de Lana "Dulces sueños" (20 cuadros por segundo). python3 anim.py ver|hojas"""
import sys
from lana import *
from lana import S as P_
BW,BH,OY=190,205,55     # lienzo grande: la figura se pega 55 px más abajo
G2=GY+OY
N=dict(i=40,a=57,s=55,u=60)
def lienzo():return Image.new('RGBA',(BW,BH),(0,0,0,0))
class B(L):
    def __init__(s,im=None):s.i=im or lienzo();s.d=ImageDraw.Draw(s.i)
    def e(s,x,y,rx,ry,c,rec=None):
        a0=max(0,int(x-rx)-1);b0=max(0,int(y-ry)-1);a1=min(BW,int(x+rx)+3);b1=min(BH,int(y+ry)+3)
        if a1<=a0 or b1<=b0:return
        yy,xx=np.mgrid[b0:b1,a0:a1];m=((xx-x)/max(.4,rx))**2+((yy-y)/max(.4,ry))**2<=1;s.i.paste((*c[:3],255),(a0,b0),Image.fromarray((m*255).astype(np.uint8)))
    def px(s,x,y,c):
        x,y=round(x),round(y)
        if 0<=x<BW and 0<=y<BH:s.i.putpixel((x,y),(*c[:3],255))
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def disuelve(im,k):   # k=1 completo, 0 nada; tramado
    if k>=1:return im
    a=np.array(im);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];a[BAY[yy%4,xx%4]>=k]=0;return Image.fromarray(a,'RGBA')
def mueve(im,x,y):o=Image.new('RGBA',im.size);o.paste(im,(round(x),round(y)));return o
def fig(st,dy=0,rot=0,ancho=1,piv=None,dx=0):   # figura sin oveja sobre el lienzo grande
    ov=st.ove;st.ove=None;f=figura(st);st.ove=ov;im=lienzo();im.paste(f,(round(dx),OY+round(dy)))
    if ancho!=1:
        w=max(6,round(BW*abs(ancho)));b=im.resize((w,BH),0);b=b.transpose(Image.FLIP_LEFT_RIGHT) if ancho<0 else b;im=lienzo();im.paste(b,(round(CX-CX*abs(ancho)) if ancho>0 else round(CX-(BW-CX)*abs(ancho)),0))
    return gira(im,rot,piv or (CX,G2-10))
def zz(l,x,y,f,n=2,P=40):   # zzz de la oveja
    for i in range(n):
        u=((f+i*P/n)%P)/P;X=round(x+u*12+2*sin(u*7));Y=round(y-u*26);s=3 if u<.35 else 4
        if u>.9:continue
        c=BL if u<.7 else HA[1][2];l.r(X,Y,X+s,Y,c);l.r(X,Y+s,X+s,Y+s,c);[l.px(X+s-q,Y+q,c) for q in range(1,s)]
def nota(l,x,y,c,k=0):
    l.e(x,y,1.7,1.4,c);l.r(x+1,y-6,x+1,y,c)
    if k:l.r(x+1,y-6,x+6,y-6,c);l.r(x+6,y-6,x+6,y-1,c);l.e(x+5,y-1,1.7,1.4,c)
    else:l.r(x+2,y-6,x+3,y-5,c);l.px(x+4,y-4,c)
def polvo_e(l,f,x,y,n,r,sd=3,c=(ORO[0],ORO[1],(255,190,230),BL)):   # polvo de estrella flotando
    R=random.Random(sd)
    for i in range(n):
        a=R.uniform(0,6.28);q=R.uniform(.35,1)*r;v=(f*.045+R.random())%1;X=x+cos(a+v)*q;Y=y+sin(a+v)*q*.8-v*10
        if v<.85:estre(l,X,Y,1 if v<.2 or v>.6 or i%3 else 2,c[i%len(c)],BL)
def lunaG(x,y,r,f=0,k=1):   # luna llena con cráteres, aro y resplandor tramado
    im=lienzo();yy,xx=np.mgrid[0:BH,0:BW];d=np.hypot(xx-x,yy-y);a=np.array(im);g=1-(d-r)/(r*.42);m=(d>r)&(g>0)&(BAY[yy%4,xx%4]<g*.62);a[m]=(*HA[1][2],255);m2=(d>r)&(g>.45)&(BAY[yy%4,xx%4]<(g-.4)*.9);a[m2]=(*ORO[0],255)
    n=(-(xx-x)*.55-(yy-y)*.8)/max(1,r)+BAY[yy%4,xx%4]*.16;D=d<=r;a[D]=(255,232,176,255);a[D&(n>.30)]=(255,246,214,255);a[D&(n<-.36)]=(248,206,160,255);a[D&(n<-.66)]=(232,172,170,255);im=Image.fromarray(a,'RGBA');l=B(im)
    for q,w,s in((-.35,-.3,.17),(.32,-.12,.12),(-.05,.38,.2),(.42,.40,.1),(-.55,.2,.09),(.12,-.58,.1)):
        if r>12:l.e(x+q*r,y+w*r,s*r,s*r*.9,(240,206,158));l.e(x+q*r+s*r*.2,y+w*r+s*r*.22,s*r*.74,s*r*.64,(255,240,204))
    return im
def aro(l,x,y,r,f,n=12,c=ORO):   # aro de estrellas
    for i in range(n):a=i*2*pi/n+f*.045;X,Y=x+cos(a)*r,y+sin(a)*r;(estr5(l,X,Y,3.4,c[1]),l.px(X-1,Y-1,c[0])) if i%3==0 else estre(l,X,Y,1,BL if i%3==1 else c[0])
def nubeP(l,x,y,s=1,c=NB):   # nubecita
    for q,w,r in((-7,1,4),(-2,-2,5.4),(4,-1,4.6),(8,2,3.2),(0,2,5)):l.e(x+q*s+.6,y+w*s+1,r*s,r*s*.86,c[2])
    for q,w,r in((-7,1,4),(-2,-2,5.4),(4,-1,4.6),(8,2,3.2),(0,2,5)):l.e(x+q*s,y+w*s-.4,r*s*.86,r*s*.74,c[1])
    l.e(x-3*s,y-4*s,2.4*s,1.4*s,c[0])
def lerp(a,b,u):return a+(b-a)*u
def base(f,**k):
    t=f*2*pi/40;d=dict(f=f,t=t,vx=.9*sin(t),vy=.6*cos(t),cy=round(.75*sin(t)-.2),mi=(58,113+round(.5*sin(t+.6))),bas=(112,104+round(.5*sin(t+.4)),6),md=(110,104+round(.5*sin(t+.4))));d.update(k);return P_(**d)
def ovej(im,f,**k):q=dict(x=138,y=GY);q.update(k);o=oveja(q.pop('x'),q.pop('y'),f,**q);im.alpha_composite(o,(0,OY))
# ---------------------------------------------------------------- reposo
def idle(f):
    st=base(f,ojo='cer' if f in(24,25,26) else 'pix');im=fig(st);ovej(im,f);l=B();zz(l,150,G2-30,f);im.alpha_composite(orilla(l.i,NO[2]));return im
# ---------------------------------------------------------------- ataque: gira el cayado y suelta una luna
def arcoL(l,x,y,a0,a1,r,w,k):   # estela que crece y se adelgaza (grados, 0 = arriba)
    n=26
    for c,z in((NO[1],1),((206,120,236),.78),((255,160,214),.56),(ORO[1],.36),(BL,.16)):
        A,C=[],[]
        for i in range(n+1):u=i/n;a=math.radians(a0+(a1-a0)*u);q=w*z*(u**1.25)*k;A.append((x+sin(a)*(r+q*.5),y-cos(a)*(r+q*.5)));C.append((x+sin(a)*(r-q*.62),y-cos(a)*(r-q*.62)))
        l.p(A+C[::-1],c)
def ataque(f):
    rt=1-io((f-43)/10) if f>43 else io(f/5);g=f
    if f<=21:u=io((f-3)/14);ang=lerp(6,-62,u);hx,hy=lerp(110,97,u),lerp(104,89,u);inc=lerp(0,3.5,u);cr=lerp(0,4,u);vx=-2.2*u
    elif f<=27:u=((f-21)/6)**1.5;ang=lerp(-62,84,u);hx,hy=lerp(97,113,u),lerp(89,103,u)-4*sin(pi*u);inc=lerp(3.5,-6,u);cr=lerp(4,-3,u);vx=lerp(-2.2,4.5,u)
    elif f<=38:u=(f-27)/11;ang=84+4*sin(u*pi);hx,hy=113,103;inc=-6;cr=-3;vx=lerp(4.5,-1.4,io(u*1.3))
    else:u=io((f-38)/13);ang=lerp(84,6,u);hx,hy=lerp(113,110,u),lerp(103,104,u)-5*sin(pi*u);inc=lerp(-6,0,u);cr=lerp(-3,0,u);vx=-1.4*(1-u)
    t=f*2*pi/40;st=P_(f=f,t=t,vx=vx+.5*sin(t),vy=.4*cos(t),cr=cr,cy=0,ojo='pix' if f<3 or f>53 else 'ani',boca='lin' if f<3 or f>52 else 'abi' if 21<=f<36 else 'son',bas=(hx+1,hy,ang),md=(hx,hy),mi=(lerp(58,62,rt),lerp(113,104,rt)),fal=2.5*sin(pi*cl((f-21)/16)),sx=vx*.5,br=1 if 10<f<30 else 0,bz=2 if 5<f<23 else 1,pies=[(77-2*rt,0,0),(90+3*rt,0,0)])
    im=lienzo();rot=-inc
    if 21<f<33:   # estela por detrás de la mano
        l=B();j=f-21;a1=ang if f<=27 else 84;a0=lerp(-62,60,io((f-24)/8)) if f>24 else -62;arcoL(l,hx-2,hy+OY-2,a0,a1,45,21,1 if f<29 else max(.12,1-(f-28)/5));im.alpha_composite(orilla(l.i,OL))
    if 5<f<22:   # se junta la luz en la luna
        l=B();X,Y=hx+sin(math.radians(ang))*43,hy+OY-cos(math.radians(ang))*43
        for i in range(12):v=((f*.09+i*.31)%1);a=i*2.4;q=30*(1-v);estre(l,X+cos(a)*q,Y+sin(a)*q,1 if v<.7 else 0,(ORO[0],BL,(255,180,226))[i%3])
        im.alpha_composite(l.i)
    im.alpha_composite(fig(st,rot=rot))
    if 26<=f<32:   # destello al soltar
        l=B();X,Y=hx+44,hy+OY-3;q=(f-26)/5
        for i in range(8):a=i*pi/4+.2;r0,r1=6+20*q,(16 if i%2 else 24)*(1.1-q*.5)+14*q;l.ln([(X+cos(a)*r0,Y+sin(a)*r0),(X+cos(a)*r1,Y+sin(a)*r1)],BL if i%2 else ORO[1],2 if q<.5 else 1)
        im.alpha_composite(orilla(l.i,(120,60,150)))
    s=max(0,sin(pi*cl((f-24)/10)))*9;ovej(im,f,salto=s,ojo='ab' if 20<f<46 else 'dor',rot=-6*sin(pi*cl((f-24)/10)));return im
# ---------------------------------------------------------------- habilidad: canción de cuna meciéndose en la luna
def habilidad(f):
    up=eo((f-5)/9)*(1-io((f-43)/8));on=eo((f-2)/7)*(1 if f<45 else 1-(f-45)/7);w=sin((f-12)/31*2*pi*1.5)*up;rot=7*w;dy=-20*up-5*sin(pi*cl((f-3)/11));mid=12<=f<45
    t=f*2*pi/40;st=P_(f=f,t=t,vx=-2.4*w,vy=.8*cos(t),cr=5*up,cy=1 if mid else 0,ojo='pix' if f<3 or f>52 else 'cer' if f>5 else 'ani',boca='o' if mid and int(f/5)%2==0 else 'son' if 5<f<52 else 'lin',mi=(lerp(58,68,up),lerp(113,108,up)),md=(lerp(110,106,up),lerp(104,102,up)),bas=(lerp(112,107,up),lerp(104,102,up),lerp(6,24,up)),pies=[(77+2*up,-28*up,3*up),(90+3*up,-34*up,5*up)],fal=2*up,sx=-1.5*w,br=1 if mid else 0)
    im=lienzo();X,Y=CX+1,G2-27
    if on>0:   # luna cuna: abre hacia arriba
        M=B();r=33;yy,xx=np.mgrid[0:BH,0:BW];d1=(xx-X)**2+(yy-Y)**2<=r*r;d2=(xx-X)**2+(yy-(Y-15))**2<=(r-3.5)**2;m=d1&~d2;n=(-(xx-X)*.35-(yy-Y)*.94)/r;a=np.array(M.i);bb=BAY[yy%4,xx%4]*.2;a[m]=(*ORO[1],255);a[m&(n+bb>-.42)]=(*ORO[0],255);a[m&(n+bb<-.80)]=(*ORO[2],255);M=Image.fromarray(a,'RGBA');q=B(M);[q.e(X+u,Y+v,s,s*.7,ORO[1]) for u,v,s in((-14,24,2.6),(4,27,3.2),(19,21,2))];M=orilla(M,(110,62,30));l=B(M)
        for d in(-1,1):   # estrellas colgando de las puntas
            sx,sy=X+d*30.5,Y-11;l.ln([(sx,sy),(sx-w*2,sy+10)],ORO[2],1);k=B();estr5(k,sx-w*3,sy+14,4,ORO[1]);k.px(sx-w*3-1,sy+13,BL);M.alpha_composite(orilla(k.i,(110,62,30)))
        M=mueve(gira(M,rot,(X,Y-20)),0,(1-eo((f-2)/9))*16+2*(1-on));M=disuelve(M,on);halo=lienzo();a=np.array(halo);d=np.hypot((xx-X)/1.25,yy-(Y-22));g=(1-d/50)*on;a[(g>0)&(BAY[yy%4,xx%4]<g*.5)]=(*NO[0],255);a[(g>.35)&(BAY[yy%4,xx%4]<(g-.3)*.55)]=(*HA[1][2],255);a[G2+2:]=0;im.alpha_composite(Image.fromarray(a,'RGBA'));im.alpha_composite(M)
    im.alpha_composite(fig(st,dy=dy,rot=rot,piv=(X,Y-20)))
    if mid or 6<f<50:   # notas y estrellas
        l=B()
        for i in range(7):
            v=((f-8)*.034+i*.143)%1;d=-1 if i%2 else 1;X2=CX+d*(44+18*v+(i%3)*5)+4*sin(v*9+i);Y2=G2-44-(i%4)*7-44*v
            if 8<f-v*4<50 and v<.9:c=((255,150,206),ORO[1],(150,130,240),BL)[i%4];nota(l,X2,Y2,c,i%2) if i%3 else estr5(l,X2,Y2,3.6,ORO[1])
        im.alpha_composite(orilla(l.i,OL))
    ovej(im,f,salto=round(3*up+1.5*up*sin(t*1.5)));l=B();zz(l,150,G2-32-3*up,f*1.0,3);im.alpha_composite(orilla(l.i,NO[2]));return im
# ---------------------------------------------------------------- ulti: sale la luna llena y llama al rebaño
def ulti(f):
    k=eo((f-7)/13);out=1-io((f-47)/8);R=47*k*out;sal=io((f-10)/9)*(1-io((f-46)/7));dy=(3*sin(pi*cl(f/10)) if f<10 else 0)-15*sal+1.6*sin(f*.3)*sal
    t=f*2*pi/40;an=1
    if 11<=f<21:an=cos((f-11)/10*2*pi);an=max(.62,an) if an>=0 else min(-.62,an)
    u=io((f-19)/8)*(1-io((f-45)/9));hx,hy=lerp(110,104,u),lerp(104,80,u);ang=lerp(6,14,u)
    st=P_(f=f,t=t,vx=2.6*sin(f*.35)*sal+(-3*sin(pi*cl((f-11)/10))),vy=-1.6*sal,cr=3*u,ojo='pix' if f<3 or f>56 else 'cer' if f<18 else 'ani',boca='abi' if 21<=f<50 else 'son' if 3<=f<=56 else 'lin',mi=(lerp(58,50,u),lerp(113,98,u)),md=(hx,hy),bas=(hx+1,hy,ang),fal=5*sal+1.5*sin(f*.5)*sal,fy=-1*sal,sx=1.6*sin(f*.35)*sal,br=1,pies=[(77,18*sal,1*sal),(90,-14*sal,4*sal)])
    im=lienzo();X,Y=CX+2,G2-60
    if R>2:
        im.alpha_composite(disuelve(lunaG(X,Y,R,f),cl(out*1.3)));l=B();aro(l,X,Y,R+9,f);n=np.array(l.i);n[G2+3:]=0;im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),(110,62,30)));l=B()
        if out>.4:nubeP(l,X-42+(f-20)*.5,Y+30,1.2*k,HA[1]);nubeP(l,X+44-(f-20)*.45,Y+20,1*k,HA[0]);nubeP(l,X-36+(f-20)*.3,Y-26,.8*k,HA[0])
        im.alpha_composite(disuelve(orilla(l.i,HA[0][4]),cl(out*1.4)))
    im.alpha_composite(fig(st,dy=dy,ancho=an))
    if 24<=f<50:   # la punta del cayado brilla y reparte rayos
        l=B();q=f-24;TX,TY=hx+1+sin(math.radians(ang))*43,hy+OY+dy-cos(math.radians(ang))*43;z=1 if q<4 else .62+.2*sin(f*.9)
        for i in range(8):a=i*pi/4+f*.05;r1=(26 if i%2==0 else 16)*z;l.ln([(TX+cos(a)*13,TY+sin(a)*13),(TX+cos(a)*(13+r1*.7),TY+sin(a)*(13+r1*.7))],BL if i%2 else ORO[0],2 if i%2==0 else 1)
        polvo_e(l,f,X,Y+10,16,62,5);im.alpha_composite(l.i)
    if 3<f<11:
        l=B();[estre(l,CX+cos(i*.9+f*.2)*(50-f*4),G2-40+sin(i*.9+f*.2)*(40-f*3),1,ORO[0] if i%2 else BL) for i in range(9)];im.alpha_composite(l.i)
    s=max(0,sin(pi*((f-20)/12%1)))*13 if 20<=f<44 else 0;ovej(im,f,salto=s,ojo='ab' if 8<f<54 else 'dor',paso=f*.9 if s else 0,rot=8*cos(pi*((f-20)/12%1)) if s else 0);return im
A=dict(i=idle,a=ataque,s=habilidad,u=ulti)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    que=sys.argv[1]
    if que=='ver':
        a=sys.argv[2];F=[int(x) for x in sys.argv[3].split(',')];z=int(sys.argv[4]) if len(sys.argv)>4 else 2;C=int(sys.argv[5]) if len(sys.argv)>5 else 6;w,h=BW*z,BH*z;o=Image.new('RGBA',(w*C,h*-(-len(F)//C)),(96,104,126,255))
        for i,f in enumerate(F):o.alpha_composite(A[a](f).resize((w,h),0),(i%C*w,i//C*h))
        o.convert('RGB').save('/tmp/t/L1.png')
