"""entradas de los 20 jefes (72 cuadros); la ultima pose es el primer cuadro del reposo para que no brinque"""
from motorj import *
import j21 as A,j31 as B
AR,OR_,cristales=A.AR,OR,B.cri
def fig(G,dx=0,dy=0,sq=None,inc=0,rot=0,esc=1,ancho=1,pd=1,**st):
    im=Image.new('RGBA',(W,H),(0,0,0,0));v=G['vuela'];s_=S(modo='in',**st);s_.modo='in';s_.k=st.get('k',.5)
    if G['pie'] and pd and esc==1 and rot==0 and ancho==1:patas(im,G['pie'],G['cp'],G['xs'],(0,0,0),dx,dy)
    im.alpha_composite(hoja(G['f'],s_,dx=dx,dy=dy-v,sq=(0 if v else 1) if sq is None else sq,inc=inc,rot=rot,esc=esc,ancho=ancho));return im
def u_(f,a,b):return cl((f-a)/(b-a))
def dif(a,b):   # lo que tiene a y no tiene b
    x,y=np.array(a),np.array(b);x[(x==y).all(-1)]=0;return Image.fromarray(x,'RGBA')
def mov(a,dx,dy):c=Image.new('RGBA',(W,H));c.paste(a,(round(dx),round(dy)));return c
def celdas(seed,n=22,x0=CX-60,x1=CX+62,y0=GY-124,y1=GY):
    R=np.random.default_rng(seed);px=R.uniform(x0,x1,n);py=R.uniform(y0,y1,n);return np.argmin([((XX-a)**2+(YY-b)**2) for a,b in zip(px,py)],0),px,py
def rayitas(im,f,c,x=CX,y=GY-60,r0=66,r1=92,n=16):
    l=L()
    for i in range(n):a=i*2*pi/n+(f%2)*.1;q=r0+(f%3)*4;l.ln([(x+cos(a)*q,y+sin(a)*q*.8),(x+cos(a)*(q+(r1-r0)*(.5+.5*(i%2))),y+sin(a)*(q+(r1-r0)*(.5+.5*(i%2)))*.8)],c,2)
    im.alpha_composite(l.i)
# 21: la arena cae y levanta el castillo de abajo hacia arriba
@entrada('j21',tt=47/72,zm=.35)
def _(G,im,f):
    if f>=52:ruge(G,im,f,52);return
    a=fig(G,o=3 if f<46 else 2);top=OFY+6;y=BY+4-(BY-top)*io((f-8)/34);l=L();R=R_(f)
    if f<42:
        for i in range(40):yy=R.uniform(0,min(y,GY));x=CX+R.gauss(0,5+3*u_(f,0,40));l.r(x,yy,x+R.randint(1,2),yy+R.randint(2,6),AR[R.randint(0,2)])
    m=u_(f,2,14);l.e(CX,GY+2,46*m,(12 if f<14 else 9)*m,AR[1]);l.e(CX-10,GY-3,28*m,6*m,AR[0]);q=np.array(l.i);q[GY+4:]=0;im.alpha_composite(orilla(Image.fromarray(q,'RGBA'),AR[3]))
    if f>8:
        capa(im,a,y0=y+12);capa(im,tinte(a,AR[1],.85),y0=y,y1=y+12);l=L();n=np.array(a)[...,3]>0
        for i in range(26):
            x=R.randint(CX-46,CX+46);yy=int(min(H-1,max(0,y+R.randint(-2,3))))
            if n[min(H-1,yy+4),x]:l.r(x,yy-R.randint(0,7),x+2,yy,AR[R.randint(0,2)])
        im.alpha_composite(l.i)
    if f>=42:polvo(im,CX,GY,f-42,11,AR[1],3.4,12);onda(im,CX,GY,f-46,AR[0],12,110)
# 22: cae el ancla, y el barco llega jalado por su cadena
def ancla(l,x,y):
    F=[(180,192,220),(104,118,152),(70,80,112)];l.e(x,y-34,5,5,F[0],2);l.r(x-2,y-30,x+2,y-2,F[1]);l.r(x-2,y-30,x-2,y-2,F[0]);l.r(x-9,y-26,x+9,y-23,F[1]);l.ln([(x-15,y-14),(x-9,y-4),(x,y),(x+9,y-4),(x+15,y-14)],F[2],5);l.p([(x-19,y-12),(x-16,y-20),(x-10,y-12)],F[0]);l.p([(x+19,y-12),(x+16,y-20),(x+10,y-12)],F[1])
@entrada('j22',tt=48/72,zm=.3)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54)
    x=CX-74;up=u_(f,56,66)**2*170;ya=GY+3-(1-u_(f,0,8)**2)*190-up;dx=170*(1-eo(u_(f,16,48)));l=L();n=26;x1,y1=CX-44+dx,GY-46
    if up<160:
        for i in range(n):
            u=i/n;X=x+(x1-x)*u;Y=(ya-38)+(y1-(ya-38))*u+(26*4*u*(1-u))*(1-u_(f,10,30))*(f>8);l.e(X,Y,3,2.2,AC[1 if i%2 else 2],1.4)
        im.alpha_composite(orilla(l.i));l=L();ancla(l,x,ya);q=orilla(l.i);capa(im,q,y1=GY+2)
    if f<54:
        w=f*2*pi/20;a=fig(G,dx=dx,dy=2.5*sin(w),inc=2*sin(w)*(1-u_(f,40,54)),t=f%36,m=.0);im.alpha_composite(a) if f>=14 else None
        if 16<=f<50:polvo(im,CX-46+dx,GY,(f%7),7,(200,236,250),2)
    golpe(im,x,GY-6,f-8,2.6,(150,226,255));polvo(im,x,GY,f-8,9,(200,236,250),2.4);onda(im,x,GY,f-8,(150,220,250),12,90);golpe(im,CX-50,GY-30,f-48,2.4,(150,226,255))
# 23: sale de un cofre
def cofre(l,x,y,ab,s=1):
    M=MA;w=26;l.r(x-w,y-24,x+w,y,M[1]);l.r(x-w,y-24,x-w+2,y,M[0]);l.r(x+w-5,y-24,x+w,y,M[3]);[l.r(x+q-3,y-25,x+q+3,y,OR[1 if q<10 else 2]) for q in(-20,0,20)];l.r(x-w,y-26,x+w,y-22,OR[1]);l.r(x-w,y-26,x+w,y-26,OR[0])
    h=16
    if ab<.05:l.p([(x-w,y-26),(x-w,y-34),(x-w+6,y-42),(x+w-6,y-42),(x+w,y-34),(x+w,y-26)],M[1]);l.p([(x-w,y-34),(x-w+6,y-42),(x+w-6,y-42),(x+w-10,y-38),(x-w+8,y-38)],M[0]);[l.r(x+q-3,y-42,x+q+3,y-26,OR[1 if q<10 else 2]) for q in(-20,0,20)];l.r(x-w,y-29,x+w,y-26,OR[2]);l.r(x-5,y-32,x+5,y-20,OR[0]);l.r(x-1,y-28,x+1,y-23,NG)
    else:l.p([(x-w,y-26),(x-w+3,y-26-26*ab),(x+w-3,y-26-26*ab),(x+w,y-26)],M[3]);l.p([(x-w+4,y-27),(x-w+6,y-24-24*ab),(x+w-6,y-24-24*ab),(x+w-4,y-27)],(255,226,130));l.r(x-w+3,y-27-26*ab,x+w-3,y-24-26*ab,OR[1])
@entrada('j23',tt=46/72,zm=.35)
def _(G,im,f):
    if f>=52:ruge(G,im,f,52);return
    y=GY+1-(1-rebote(u_(f,0,11)))*170;sh=(3*sin(f*2.4) if 13<f<25 else 0);ab=eo(u_(f,25,30));k=io(u_(f,29,46))
    if f<46:l=L();cofre(l,CX+sh,y,ab);im.alpha_composite(orilla(l.i));polvo(im,CX,GY,f-7,9,s=2.4)
    if f>=25:
        l=L();v=1-u_(f,42,50);[l.p([(CX-16*q,GY-26),(CX-(50+6*(f%2))*q,0),(CX+(50+6*(f%2))*q,0),(CX+16*q,GY-26)],c) for q,c in((v,(250,206,90)),(v*.66,(255,236,150)),(v*.3,(255,252,226)))];n=np.array(l.i);n[(YY+XX)%2==0]=0;im.alpha_composite(Image.fromarray(n,'RGBA'))
    if k>0:a=fig(G,esc=.16+.84*k,dy=-30*sin(pi*k)-24*(1-k),o=3 if f<40 else 2) if k<1 else fig(G,o=2);im.alpha_composite(tinte(a,(255,236,150),.8*(1-k)))
    for i in range(16):
        q=f-26-i*.7
        if 0<q<22:l=L();e=pi*(.12+.76*((i*.618)%1));A.moneda(l,CX+cos(e)*q*5.4,GY-34-sin(e)*q*8+q*q*.38,i,q);im.alpha_composite(orilla(l.i))
    onda(im,CX,GY,f-46,OR[1],12,120);polvo(im,CX,GY,f-46,11,s=3)
# 24: pasa de largo a toda velocidad, regresa en una llanta y frena
@entrada('j24',tt=48/72,zm=.3)
def _(G,im,f):
    P=(196,154,112)
    if f<17:
        dx=190-26*f;im.alpha_composite(fig(G,dx=dx,t=f*2,atk=1,j=-9,m=.8,inc=6));l=L();[l.r(CX+dx+50,GY-18-i*17,CX+dx+90+(i*37)%50,GY-17-i*17,(255,240,220)) for i in range(6)];im.alpha_composite(l.i)
    for i in range(12):
        x=CX+110-i*26;polvo(im,x,GY,(f-3-i)*.6,6,P,2.2,12)
    if 26<=f<54:
        u=u_(f,27,45);dx=190*(1-eo(u));r=-16*(1-u_(f,41,46)**2)*(f<46);im.alpha_composite(fig(G,dx=dx,rot=r,t=f*2 if f<44 else 0,atk=1 if f<44 else 0,j=-9,m=.6,dy=-6*(r<0),inc=-3*(1-u)));[polvo(im,CX+dx+34-q*13,GY,(f*1.3+q*3)%9,5,P,1.9) for q in range(3) if f<46]
    golpe(im,CX-34,GY-8,f-46,2.4,(255,190,90));polvo(im,CX-26,GY,f-46,9,P,2.6)
    if f>=54:ruge(G,im,f,54)
# 25: caen los leños uno por uno y una chispa la prende
@entrada('j25',tt=45/72,zm=.4)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54);return
    T=((-34,16),(34,-14),(-18,8),(20,-4));n=0
    for i,(x0,x1) in enumerate(T):
        k=rebote(u_(f,i*5,i*5+9))
        if f>=i*5:l=L();A.tronco(l,CX+x0+(1-k)*(30 if i%2 else -30),112+OFY-(1-k)*180,CX+x1,72+OFY-(1-k)*180,10);im.alpha_composite(orilla(l.i));polvo(im,CX+x0,GY,f-i*5-4,5,s=1.4)
    if f>=22:
        k=rebote(u_(f,20,30));fu=0 if f<43 else 1.25*eo(u_(f,43,48)) if f<48 else 1.25-.25*u_(f,48,53);a=fig(G,fuego=fu,t=f%36,o=2,pd=k>=1) if k>=1 else orilla(dif(fig(G,fuego=0,pd=0),fig(G,fuego=0,troncos=4,pd=0)));im=Image.new('RGBA',(W,H)) if k>=1 else im;im.alpha_composite(mov(a,0,-(1-k)*170))
    if 32<=f<43:u=(f-32)/11;l=L();x,y=CX+44*(1-u)*cos(u*7),10+u*(GY-60);l.e(x,y,4,4,(255,170,60));l.e(x,y,2,2,BL);[l.r(x+q*3,y-6-q*q*3,x+q*3+1,y-5-q*q*3,(255,206,90)) for q in(-1,0,1)];im.alpha_composite(orilla(l.i,(120,50,20)))
    golpe(im,CX,GY-56,f-43,6,(255,170,60));chis(im,f,CX,GY-50,[(255,170,60),(255,240,170),(240,90,40)],14,43,2.4);onda(im,CX,GY,f-44,(255,190,90),12,120);return im
# 26: una nube de cuervos se junta y revienta
@entrada('j26',tt=40/72,zm=.35)
def _(G,im,f):
    if f>=50:ruge(G,im,f,50)
    if 24<=f<50:
        a=fig(G,o=3 if f<36 else 2,t=f%36,m=1 if 38<f<48 else 0,dx=(f%2)*2-1 if f<38 else 0)
        if f<38:n=np.random.default_rng(3).random((H//3+1,W//3+1)).repeat(3,0).repeat(3,1)[:H,:W];capa(im,tinte(a,(34,28,46),1),mask=n<u_(f,23,33));(lambda l:(ojosG(l,CX-14,CX+4,30+OFY,2,11,8,0),im.alpha_composite(l.i)))(L()) if f>31 else None
        else:im.alpha_composite(a)
    for i in range(22):
        e=i*2.39996;l=L()
        if f<36:u=io(u_(f,i*.5,24+i*.4));r=190*(1-u)+(16+(i*7)%34)*(f>14);x=CX+cos(e+f*.12)*r;y=GY-58+sin(e+f*.12)*r*.75
        else:q=f-36;x=CX+cos(e)*(26+q*11);y=GY-58+sin(e)*(20+q*9)
        if f<52 and y<GY:cu=A.cuervo;cu(l,x,y,i,f);im.alpha_composite(orilla(l.i,(12,10,18)) if x>-6 else l.i)
    golpe(im,CX,GY-60,f-37,6,(255,170,60));onda(im,CX,GY,f-38,(255,190,90),12,130)
# 27: baja girando como trompo y se le prenden los focos uno por uno
@entrada('j27',tt=52/72,zm=.3)
def _(G,im,f):
    if f>=55:ruge(G,im,f,55);return
    k=rebote(u_(f,0,26));an=cos(f*.62) if f<30 else 1;an=(.16 if an>=0 else -.16) if abs(an)<.16 else an;n=int((f-33)/3.4) if f>=33 else 0;a=fig(G,dy=-(1-k)*200,ancho=an*(1-u_(f,24,30))+u_(f,24,30),luces=max(0,n),o=3 if f<51 else 2,t=f%36);im.alpha_composite(tinte(a,(40,26,64),.55*(1-u_(f,36,51))))
    if f<30:l=L();[l.ln([(CX-50+q*20,GY-126-(1-k)*200-18-q%2*9),(CX-50+q*20,GY-126-(1-k)*200-4)],(255,220,240),2) for q in range(6)];im.alpha_composite(l.i)
    [golpe(im,CX+x,OFY+40,f-33-(i+1)*3.4,1.2,(255,240,150)) for i,x in enumerate((-45,-37,24,32,40))];polvo(im,CX,GY,f-9,11,s=3);polvo(im,CX,GY,f-19,9,s=2.2);rayitas(im,f,(255,206,120),y=GY-70) if 51<=f<55 else None
# 28: niebla, el ataud sale de la tierra y se abre la tapa
@entrada('j28',tt=43/72,zm=.45)
def _(G,im,f):
    if f>=52:ruge(G,im,f,52)
    else:
        k=io(u_(f,8,33));ab=eo(u_(f,41,46));a=fig(G,dy=128*(1-k),dx=(f%2)*2-1 if 8<f<33 else 0,tapa=ab,alas=eo(u_(f,43,50)),o=2,m=.8*(f>44),pd=k>=1);capa(im,a,y1=GY+2)
        if 5<f<36:l=L();R=R_(f//2);[l.e(CX-34+i*8.5,GY+1,6,4+R.uniform(0,4),((96,72,70),(130,98,88))[i%2]) for i in range(9)];im.alpha_composite(orilla(l.i));chis(im,(f%9)+14,CX+R.randint(-26,26),GY-4,[(110,82,78),(150,116,100)],6,14)
    if f>=42:
        for i in range(10):
            q=f-43-i*.5
            if 0<q<24:l=L();e=pi*(.05+.9*((i*.618)%1));A.murc(l,CX+cos(e)*q*8,GY-70-sin(e)*q*6,i,q);im.alpha_composite(orilla(l.i,(20,10,30)))
    golpe(im,CX+20,GY-70,f-42,3.4,(200,120,255));v=1-u_(f,54,70)
    if v>0:
        l=L()
        for i in range(20):x=CX-104+((i*37+f*1.4*(1 if i%2 else -1))%208);l.e(x,GY+3-(i%4)*4,(22-(i%4)*2)*v,(7+(i%3)*1.6)*v,((150,120,190),(120,92,164),(180,156,214))[i%3])
        n=np.array(l.i);n[(YY+XX)%2==0]=0;im.alpha_composite(Image.fromarray(n,'RGBA'))
# 29: caja cerrada, gira la manivela, tiembla... y salta
@entrada('j29',tt=40/72,zm=.4)
def _(G,im,f):
    if f>=55:ruge(G,im,f,55);return
    k=rebote(u_(f,0,11))
    if f<39:q=u_(f,13,38);sh=(3+5*q)*sin(f*2.6)*(sin(f*.55)>.0)*(f>13);a=fig(G,dy=-(1-k)*190,dx=sh*.6,tapa=0,alto=0,manivela=f*.5*(f>12),sq=1+4*abs(sin(f*.9))*q*(f>20));im.alpha_composite(a)
    else:q=f-39;alt=1-.32*math.exp(-q*.22)*cos(q*1.1) if q>1 else .7;im.alpha_composite(fig(G,tapa=1,alto=alt,manivela=0,o=2,m=.9*math.exp(-q*.12),sq=1,t=0))
    polvo(im,CX,GY,f-7,9,s=2.4)
    if 14<f<38:
        for i in range(4):
            p=(f-14-i*6)
            if 0<p<14:l=L();x=CX-30+i*20+4*sin(p*.6);y=GY-58-p*4;l.e(x,y,3,2.4,A.CF[i]);l.r(x+2,y-10,x+3,y,A.CF[i]);l.p([(x+3,y-10),(x+8,y-7),(x+3,y-6)],A.CF[i]);im.alpha_composite(orilla(l.i))
    if f>=39:
        for i in range(30):
            q=f-39-(i%3)*.5
            if 0<q<20:e=pi*(.08+.84*((i*.618)%1));v=4+(i%5)*1.5;x,y=CX+cos(e)*q*v,GY-60-sin(e)*q*v*1.3+q*q*.42;l=L();l.r(x-2,y-1-(q*2+i)%3,x+2,y+1,A.CF[i%4]);im.alpha_composite(orilla(l.i))
    golpe(im,CX,GY-66,f-39,5,(255,150,210))
# 30: los huesos vuelan y se arman
_c30=celdas(30,26,CX-56,CX+62,GY-116,GY)
@entrada('j30',tt=48/72,zm=.35)
def _(G,im,f):
    if f>=52:ruge(G,im,f,52);return
    a=np.array(fig(G,o=3 if f<46 else 2));C,px,py=_c30;R=np.random.default_rng(4);n=len(px);orden=np.argsort(-py);ang=R.uniform(0,2*pi,n)
    for z,i in enumerate(orden):
        u=u_(f,2+z*1.15,16+z*1.15)
        if u<=0:continue
        e=eo(u);d=(1-e)*(150+30*(i%3));b=a.copy();b[C!=i]=0;q=Image.fromarray(b,'RGBA')
        if e<.98:q=q.rotate((1-e)*220*(1 if i%2 else -1),Image.NEAREST,center=(px[i],py[i]))
        im.alpha_composite(orilla(mov(q,cos(ang[i])*d,sin(ang[i])*d*.8-30*(1-e))) if e<1 else q);golpe(im,px[i],py[i],f-(16+z*1.15),.9,(255,246,214))
    golpe(im,CX-4,GY-97,f-46,2.6,(255,90,90));onda(im,CX,GY,f-46,HU_[1],12,120)
HU_=A.HU
# 31: se abre el telon
@entrada('j31',tt=41/72,zm=.3)
def _(G,im,f):
    lz=u_(f,26,36);a=None
    if f>=52:ruge(G,im,f,52)
    else:a=fig(G,o=3 if f<40 else 2,t=0);im.alpha_composite(tinte(a,(24,16,34),.92*(1-lz))) if f>9 else None
    k=eo(u_(f,0,9));ab=io(u_(f,24,42));up=u_(f,46,58)**2*220;R=[(255,110,110),(206,44,60),(150,28,52),(104,18,42)]
    if up<215:
        l=L();x0,x1,y0,y1=CX-72,CX+76,GY-142,GY+3;yb=y0+(y1-y0)*k
        for d in(-1,1):
            w=74*(1-ab)+13*ab
            for i in range(8):
                u0,u1=i/8,(i+1)/8;xa=(x0+w*u0) if d<0 else (x1-w*u0);xb=(x0+w*u1) if d<0 else (x1-w*u1);q=5*sin(i*1.9+f*.3)*(1-ab)+3;l.p([(xa,y0),(xb,y0),(xb,yb+q*.4-up*0),(xa,yb+q*.4)],R[(1,0,1,2,1,1,2,3)[i] if d<0 else (3,2,1,2,1,0,1,2)[i]])
            l.r(x0 if d<0 else x1-w,yb-6,x0+w if d<0 else x1,yb-3,OR[1])
        for i in range(8):l.e(x0+9+i*18.6,y0+8,10,9,R[1 if i%2 else 2])
        l.r(x0-4,y0-6,x1+4,y0+4,OR[1]);l.r(x0-4,y0-6,x1+4,y0-5,OR[0]);l.r(x0-4,y0+3,x1+4,y0+4,OR[2]);n=np.array(l.i);n[GY+5:]=0;b=Image.fromarray(n,'RGBA')
        if 10<f<30:
            for q in(0,1):x=CX+(46*sin(f*.28+q*pi))*(1-u_(f,20,26));y=GY-62+18*sin(f*.4+q);m=((XX-x)**2+(YY-y)**2)<22**2;n=np.array(b);z=m&(n[...,3]>0);n[z,:3]=np.minimum(255,n[z,:3]*1.35+34).astype(np.uint8);b=Image.fromarray(n,'RGBA')
        im.alpha_composite(mov(orilla(b),0,-up))
    if 41<=f<46:rayitas(im,f,(255,240,170),y=GY-60)
# 32: sale de una pelicula vieja en blanco y negro
@entrada('j32',tt=44/72,zm=.35)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54);return
    x0,x1,y0,y1=CX-70,CX+72,GY-128,GY+2;R=R_(f)
    if f<43:
        l=L();N=(34,30,40);dx=230*(1-eo(u_(f,0,9)));j=R.choice((-1,0,0,1));l.r(x0-6+dx,y0-13,x1+6+dx,y1+13,N);l.r(x0+dx,y0+j,x1+dx,y1+j,(206,198,176));q=(f*3)%14;[l.r(x+dx-q,yy,x+dx-q+6,yy+5,(236,230,214)) for x in range(x0-6,x1+20,14) for yy in(y0-10,y1+5) if x0-5<=x-q and x-q+6<=x1+5];b=Image.new('RGBA',(W,H))
        if f<20:
            n='321'[min(2,int((f-2)/6))] if f>=2 else '3';l.e(CX+dx,GY-62,40,40,(150,142,126),2);l.e(CX+dx,GY-62,34,34,(150,142,126),1);l.ln([(x0+dx,GY-62),(x1+dx,GY-62)],(150,142,126));l.ln([(CX+dx,y0),(CX+dx,y1)],(150,142,126));D={'3':("####","...#",".###","...#","####"),'2':("####","...#","####","#...","####"),'1':(".##.","..#.","..#.","..#.",".###")}[n];[l.r(CX-16+dx+u*8,GY-84+v*9,CX-9+dx+u*8,GY-76+v*9,(48,44,56)) for v,r in enumerate(D) for u,c in enumerate(r) if c=='#']
        im.alpha_composite(l.i)
        if f>=20:
            a=np.array(fig(G,o=2,t=f%36,m=.9*(sin(f*.5)>.3),dx=j));g=(a[...,:3]@np.array([.3,.59,.11]))*(.82+.2*R.random());a[...,0]=np.clip(g*1.04,0,255);a[...,1]=np.clip(g*.98,0,255);a[...,2]=np.clip(g*.84,0,255);im.alpha_composite(Image.fromarray(a,'RGBA'))
        l=L();[l.ln([(x,y0),(x+R.randint(-2,2),y1)],(90,84,80) if i%2 else (250,246,232)) for i,x in enumerate(R.sample(range(x0,x1),4))];[l.r(x,y,x+R.randint(1,3),y+R.randint(1,3),(80,74,70)) for x,y in[(R.randint(x0,x1),R.randint(y0,y1)) for _ in range(14)]];im.alpha_composite(l.i) if f>8 else None
    else:
        q=f-43;im.alpha_composite(fig(G,esc=1.22-.22*eo(q/7),o=2,m=1-q/11) if q<7 else fig(G,o=2,m=1-q/11))
        for i in range(26):
            e=i*2.39996;v=5+(i%4)*2;x,y=CX+cos(e)*(40+q*v),GY-62+sin(e)*(40+q*v)*.9+q*q*.3
            if y<GY+4 and q<16:l=L();r=7*(1-q/18);l.p([(x-r,y-r*.6),(x+r*.8,y-r),(x+r,y+r*.7),(x-r*.6,y+r)],((206,198,176),(34,30,40),(226,192,134))[i%3]);im.alpha_composite(orilla(l.i))
    golpe(im,CX,GY-62,f-43,6,(255,226,150))
# 33: una bolita rueda y crece, y le caen encima el cuerpo y la cabeza
@entrada('j33',tt=43/72,zm=.4)
def _(G,im,f):
    if f>=52:ruge(G,im,f,52);return
    u=u_(f,0,17)
    if u<1:r=7+24*u;x=CX+118*(1-u);l=L();B.bolon(l,x,GY-7-r,r);t=f*.7;[l.e(x+cos(t+q)*r*.55,GY-7-r+sin(t+q)*r*.5,r*.13,r*.11,B.NV[3]) for q in(0,2.1,4.2)];im.alpha_composite(orilla(l.i));polvo(im,x+r,GY,f%6,5,B.NV[1],1.4)
    else:
        a=[None]+[fig(G,partes=q,o=2,pd=1) for q in(1,2,3)];k2=rebote(u_(f,19,30));k3=rebote(u_(f,32,43));im.alpha_composite(a[1] if f<30 else a[2] if f<43 else a[3])
        if 19<=f<30:im.alpha_composite(mov(fig(G,solo=2,pd=0),0,-(1-k2)*170))
        if 32<=f<43:im.alpha_composite(mov(fig(G,solo=3,o=2,pd=0),0,-(1-k3)*190))
    [polvo(im,CX,GY-y,f-t,9,B.NV[1],2.4) for y,t in((0,17),(50,23),(92,36))];golpe(im,CX,GY-92,f-43,3,(200,236,255))
    l=L();[l.r((i*47+f*2)%W,(i*31+f*3)%(GY),(i*47+f*2)%W+1,(i*31+f*3)%GY+1,(250,254,255)) for i in range(26)];im.alpha_composite(l.i)
# 34: la broca rompe el piso, sale parada y cae de frente
@entrada('j34',tt=47/72,zm=.35)
def _(G,im,f):
    if f>=53:ruge(G,im,f,53);return
    P=(176,140,116);l=L();R=R_(5);v=1-u_(f,44,53)
    for i in range(9):
        e=pi+i*pi/8+.05;q=[(CX,GY)];n=int(5*u_(f,0,12))
        for z in range(n):q.append((q[-1][0]+cos(e)*(9+R.random()*5),q[-1][1]+sin(e)*2+R.uniform(-1.5,2.5)))
        if len(q)>1 and v>.1:l.ln(q,(50,34,36),2)
    im.alpha_composite(l.i)
    if f>=12:
        if f<32:k=eo(u_(f,12,30));a=fig(G,rot=-90,dy=150*(1-k)-26,dx=(f%2)*2-1,t=f,atk=1,j=-9);capa(im,a,y1=GY+1)
        else:u=u_(f,33,46);a=fig(G,rot=-90*(1-u*u) if u<1 else 0,dy=-26*(1-u)-26*sin(pi*u) if u<1 else 0,t=f if f<46 else 0,atk=1 if f<46 else 0,j=-9);im.alpha_composite(a)
    if 10<f<34:l=L();R=R_(f//2);[l.e(CX-44+i*11,GY+1,8,5+R.uniform(0,5),((130,98,84),(170,130,106))[i%2]) for i in range(9)];im.alpha_composite(orilla(l.i))
    for i in range(18):
        q=f-12-i*1.0
        if 0<q<20:e=pi*(.1+.8*((i*.618)%1));v=5+(i%4);x,y=CX+cos(e)*q*v,GY-sin(e)*q*v*1.7+q*q*.55;l=L();(B.roc(l,x,y,i,q) if i%3==0 else l.p([(x-3,y+2),(x-1,y-3),(x+3,y)],P)) if y<GY else None;im.alpha_composite(orilla(l.i))
    polvo(im,CX,GY,f-46,11,P,3.4);onda(im,CX,GY,f-46,(236,206,170),12,130);golpe(im,CX-50,GY-10,f-46,2.8,(255,200,110))
# 35: despierta congelado y rompe el hielo
_c35=celdas(35,24,CX-58,CX+58,GY-134,GY)
def costra(k):
    l=L()
    for x,h,w,i in((-46,86,12,-8),(46,92,12,8),(-28,118,16,-5),(30,124,16,6),(0,138,20,0),(-58,50,9,-10),(58,54,9,10),(14,112,14,3),(-12,120,14,-3)):B.cri(l,CX+x,GY+1,w,h*k,i,B.HI)
    return l.i
@entrada('j35',tt=46/72,zm=.4)
def _(G,im,f):
    if f>=52:ruge(G,im,f,52);return
    im.alpha_composite(tinte(fig(G,o=3 if f<24 else 2),(110,180,236),.0 if f>=46 else .35)) if f>8 else None;C,px,py=_c35
    if f<46:
        c=np.array(orilla(costra(eo(u_(f,0,15))),(30,70,130)));m=(c[...,3]>0)&((YY+XX)%2==0)&(np.array(costra(1))[...,3]>0) if f>10 else np.zeros((H,W),bool);c[m&(abs(XX-CX)<44)&(YY>GY-112)]=0;t=(f%2)*2-1 if f in(24,25,31,32,37,38,39,42,43,44,45) else 0;im.alpha_composite(mov(Image.fromarray(c,'RGBA'),t,0))
        if f>=24:
            l=L();R=R_(9);nn=1+(f>=31)+(f>=37)*2+(f>=42)*3
            for i in range(nn):
                e=R.uniform(0,2*pi);q=[(CX+R.uniform(-14,14),GY-66+R.uniform(-22,22))]
                for z in range(6):q.append((q[-1][0]+cos(e)*11+R.uniform(-6,6),q[-1][1]+sin(e)*11+R.uniform(-6,6)))
                l.ln(q,(40,90,160),3);l.ln(q,BL,1)
            im.alpha_composite(l.i);[golpe(im,CX+x,GY-y,f-t,1.8,(220,246,255)) for x,y,t in((-10,70,24),(18,96,31),(-24,40,37),(10,60,42))]
    else:
        c=np.array(orilla(costra(1),(30,70,130)));q=f-46
        for i in range(len(px)):
            b=c.copy();b[C!=i]=0;e=math.atan2(py[i]-(GY-60),px[i]-CX);d=q*(9+i%4*2);im.alpha_composite(mov(Image.fromarray(b,'RGBA').rotate(q*14*(1 if i%2 else -1),Image.NEAREST,center=(px[i],py[i])),cos(e)*d,sin(e)*d+q*q*.8))
    golpe(im,CX,GY-62,f-46,6,(200,240,255));onda(im,CX,GY,f-46,(200,236,255),12,130)
# 36: el tanque llega vacio, se llena y despierta con dos rayos
@entrada('j36',tt=48/72,zm=.4)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54);return
    k=rebote(u_(f,0,10));niv=u_(f,14,43);l=L()
    if 12<=f<44:w=5+(f%2);[l.r(CX-w*q,0,CX+w*q,OFY+8,c) for q,c in((1,B.VB[2]),(.7,B.VB[1]),(.3,B.VB[0]))];im.alpha_composite(orilla(l.i,(30,80,50)))
    a=fig(G,dy=-(1-k)*200,nivel=niv if f<47 else 1,o=1 if f<47 else 2,t=f%36,dx=(f%2)*2-1 if 46<f<52 else 0);a=tinte(a,(220,255,200),.75) if f in(47,48,51) else a;im.alpha_composite(a);polvo(im,CX,GY,f-6,9,s=2.6)
    if 12<=f<44:l=L();R=R_(f);[l.e(CX+R.uniform(-13,13),OFY+4+R.uniform(-4,4),2.4,2.4,B.VB[R.randint(0,2)]) for _ in range(5)];im.alpha_composite(orilla(l.i,(30,80,50)))
    for t,x in((46,-14),(50,14)):
        if 0<=f-t<4:rayoz(im,CX+x,0,OFY+3,t+int((f-t)/2),(150,250,130),5,22*(1 if x>0 else -1))
        golpe(im,CX+x,OFY+2,f-t,2.6,(170,255,140))
    if 47<=f<54:rayitas(im,f,(200,255,170))
# 37: aterriza con los motores prendidos
@entrada('j37',tt=43/72,zm=.3)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54)
    k=u_(f,0,41);d=(1-k)**1.7*215;pt=eo(u_(f,20,30));a=fig(G,dy=-d,dx=1.5*sin(f*1.3)*(k<1),fuego=1 if f<41 else max(0,1-(f-41)/4),patas=pt,t=f,sq=1+7*sin(pi*u_(f,41,48))) if f<54 else None
    if a:im.alpha_composite(a)
    if f>=18:
        l=L();v=1-u_(f,48,70)
        for i in range(16):
            s_=1 if i%2 else -1;q=((f-18)*(.7+(i%4)*.16)+i*3.1)%26;r=(3+q*.46)*v
            if r>.8 and f-18>i*.6:l.e(CX+s_*(6+q*4.2),GY-1-r*.5-(i%3)*2*(q/12),r,r*.8,((236,232,240),(206,200,216),(176,170,192))[i%3])
        n=np.array(l.i);n[GY+7:]=0;im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),(120,112,136)))
    onda(im,CX,GY,f-41,(255,206,140),12,130);golpe(im,CX,GY-4,f-41,3,(255,170,90))
# 38: se teletransporta con fallas de señal
@entrada('j38',tt=46/72,zm=.4)
def _(G,im,f):
    if f>=54:ruge(G,im,f,54);return
    R=np.random.default_rng(f//2);u=u_(f,3,46);a=np.array(fig(G,o=2 if f>30 else 3,t=f%36))
    if f<48:
        l=L();v=1-u_(f,40,48);[l.p([(CX-30*q*v,0),(CX+30*q*v,0),(CX+58*q*v,GY),(CX-58*q*v,GY)],c) for q,c in((1,(90,220,250)),(.6,(170,240,255)))];n=np.array(l.i);n[(YY+f)%4!=0]=0;im.alpha_composite(Image.fromarray(n,'RGBA'))
        B_=np.random.default_rng(7).random((H//6+1,W//10+1)).repeat(6,0).repeat(10,1)[:H,:W];a[B_>u*1.1]=0
        for y in range(0,H,6):
            if R.random()<.6*(1-u)+.08:a[y:y+6]=np.roll(a[y:y+6],int(R.integers(-34,34)*(1.1-u)),1)
        b=Image.fromarray(a,'RGBA');g=int(9*(1-u))+(2 if f%5==0 else 0)
        if g:im.alpha_composite(mov(tinte(b,(70,240,250),.9),-g,0));im.alpha_composite(mov(tinte(b,(250,80,220),.9),g,0))
        im.alpha_composite(b);l=L();[l.r(CX-70,y,CX+70,y,(200,250,255)) for y in((f*9)%H,(f*9+90)%H)];im.alpha_composite(l.i)
    else:im.alpha_composite(Image.fromarray(a,'RGBA'))
    golpe(im,CX,GY-66,f-46,6,(170,240,255));rayitas(im,f,(170,240,255),y=GY-66,r0=74,r1=98) if 46<=f<51 else None
# 39: sube la reja y el trono sale de lo oscuro
@entrada('j39',tt=50/72,zm=.35)
def _(G,im,f):
    P=[(196,196,214),(146,146,170),(104,104,134),(66,64,92)];x0,x1,yt=CX-58,CX+58,GY-126;k=rebote(u_(f,0,11));dy=-(1-k)*215-u_(f,52,64)**2*230;re=io(u_(f,24,38))*112;av=io(u_(f,36,50))
    def arco(im):
        l=L();l.p([(x0,GY+2),(x0,yt+34),(x0+14,yt+10),(CX,yt),(x1-14,yt+10),(x1,yt+34),(x1,GY+2)],(20,14,30));im.alpha_composite(mov(l.i,0,dy))
    if dy>-200:arco(im)
    if f<50:
        if 13<f:
            l=L();m=u_(f,13,16);ojosG(l,CX-21,CX+5,44+OFY,2 if (f%17)>1 else 1,15,11,0) if av<.1 else None;im.alpha_composite(l.i)
        if av>0:a=fig(G,esc=.8+.2*av,o=2,dy=-6*(1-av)) if av<1 else fig(G,o=2);im.alpha_composite(tinte(a,(20,14,30),.8*(1-av)))
    elif f<54:im.alpha_composite(fig(G,o=2))
    if dy>-215:
        l=L();yy=GY-re
        if re<108:
            for x in range(x0+8,x1,12):l.r(x,yt+4,x+3,yy-6,(92,96,120));l.r(x,yt+4,x,yy-6,(160,166,190));l.p([(x-1,yy-6),(x+4,yy-6),(x+1.5,yy+1)],(160,166,190))
            for y in range(int(yy)-20,yt,-18):l.r(x0,y,x1,y+3,(92,96,120));l.r(x0,y,x1,y,(160,166,190))
        n=np.array(l.i);n[:yt+6]=0;M=L();M.p([(x0,GY+2),(x0,yt+34),(x0+14,yt+10),(CX,yt),(x1-14,yt+10),(x1,yt+34),(x1,GY+2)],BL);n[np.array(M.i)[...,3]==0]=0;b=Image.fromarray(n,'RGBA');l=L()
        for i in range(9):
            for d in(-1,1):X=(x0-13) if d<0 else x1;y=GY+2-i*12.4;l.r(X,y-12,X+13,y,P[1 if (i+(d>0))%2 else 2]);l.r(X,y-12,X+13,y-12,P[0]);l.r(X+12,y-11,X+13,y,P[3])
        for i in range(9):a0=pi+i*pi/9;a1=pi+(i+1)*pi/9;c=lambda a,r,ry:(CX+cos(a)*r,yt+31+sin(a)*ry);l.p([c(a0,71,45),c(a1,71,45),c(a1,57,31),c(a0,57,31)],P[1 if i%2 else 2]);l.ln([c(a0,71,45),c(a1,71,45)],P[0])
        l.p([(CX-9,yt-18),(CX+9,yt-18),(CX+6,yt+3),(CX-6,yt+3)],OR[1]);l.e(CX,yt-8,3.4,3.4,(226,50,80));b.alpha_composite(orilla(l.i));im.alpha_composite(mov(b,0,dy))
    if f>=54:ruge(G,im,f,54)
    polvo(im,CX,GY,f-7,11,s=3.2);onda(im,CX,GY,f-7,P[0],12,120);polvo(im,CX,GY,f-50,11,s=3);rayitas(im,f,(255,120,140)) if 50<=f<54 else None
# 40: un reloj de luz marca las doce y su manecilla lo revela
@entrada('j40',tt=48/72,cin=5.2,zm=.45)
def _(G,im,f):
    x,y,R0=CX,GY-62,72;O=(255,214,110)
    if f>=54:ruge(G,im,f,54)
    sw=2*pi*io(u_(f,16,46));an=np.arctan2(XX-x,-(YY-y))%(2*pi)
    if 16<f<54:
        a=fig(G,o=3 if f<47 else 2,hora=-1.57 if f<50 else None,t=0)
        if f<46:capa(im,tinte(a,(255,230,150),.75),mask=(an<sw)&(an>=sw-.7));capa(im,a,mask=an<sw-.7)
        else:im.alpha_composite(a)
    g=0 if f<46 else (f-46)*7;v=1-u_(f,46,56)
    if v>0:
        l=L();r=R0*eo(u_(f,0,8))+g;l.e(x,y,r,r,O,3*v+.6);l.e(x,y,r*.9,r*.9,(206,140,60),1.2)
        for i in range(12):
            if f>4+i*.9:
                a=i*pi/6;q=r*(1.0);X,Y=x+sin(a)*q,y-cos(a)*q;l.e(X,Y,5*v+1,5*v+1,OR[1]);l.e(X-1,Y-1,2,2,BL)
        if f<46:
            for a,q,w in((sw,.92,4),(sw/12,.6,5)):l.ln([(x,y),(x+sin(a)*R0*q,y-cos(a)*R0*q)],(120,70,40),w+2);l.ln([(x,y),(x+sin(a)*R0*q,y-cos(a)*R0*q)],BL if q>.7 else O,w-2)
            l.e(x,y,5,5,OR[1])
        n=np.array(l.i);n[GY+8:]=0;im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),(110,64,30)))
    for i in range(8):
        q=f-46
        if 0<=q<15:e=i*pi/4+.3;l=L();B.eng(l,x+cos(e)*(30+q*11),y+sin(e)*(30+q*11)*.8+q*q*.3,8,q*.4*(1 if i%2 else -1),B.BZ if i%2 else OR,8);im.alpha_composite(orilla(l.i))
    golpe(im,x,y,f-46,7,O);onda(im,CX,GY,f-46,O,14,150)
if __name__=='__main__':
    import sys
    N=sys.argv[2].split(',') if len(sys.argv)>2 else list(J_);F=[3,8,14,20,26,32,37,41,44,47,50,58];z=1;v=Image.new('RGB',(len(F)*200*z,len(N)*178*z),(140,146,140))
    for r,n in enumerate(N):
        for c,f in enumerate(F):q=cuadro(n,'in',f).crop((CX-104,12,CX+96,190)).resize((200*z,178*z),0);v.paste(q,(c*200*z,r*178*z),q)
    v.save(sys.argv[1])
