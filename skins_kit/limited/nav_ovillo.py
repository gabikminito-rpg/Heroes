"""efectos de Aurora "Suéter navideño". python3 nav_ovillo.py a|s|u
a = bola de estambre que rueda dejando hilo (16 + 10) · s = la enreda con foquitos y la deja envuelta para regalo (golpes 4 y 23, amarre 33) · u = red de luces, lluvia de esferas y una bola de estambre gigante (28 y 51)"""
TAM=dict(a=(264,176),s=(184,160),u=(288,212))
import os;AQ_=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(AQ_,'fxbase.py')).read());exec(open(os.path.join(AQ_,'navfx.py')).read())
FV=[(8,60,36),(34,140,78),(110,214,130),(236,255,226),(255,96,104),(80,110,96)]
def aguja(im,x,y,L,a,p=RJ):   # aguja de tejer de dulce
    P_=(x-cos(a)*L,y-sin(a)*L);Q=(x+cos(a)*L,y+sin(a)*L);m=line(P_,Q,max(1.4,L*.055));im[grow(m)]=p[0];im[m]=WH;t=(X-x)*cos(a)+(Y-y)*sin(a);im[m&(((t+200)//max(3,L*.16))%2==0)]=p[2];b=cir(P_[0],P_[1],max(2.4,L*.11));im[grow(b)]=OO[0];im[b]=OO[2];im[cir(P_[0]-1,P_[1]-1,max(1,L*.045))]=OO[4]
def hebra(im,Q,w=2.2,p=VD,g=1.,al=1.):   # hilo de estambre torcido
    M=cinta_m(Q,lambda t:w,0,g)
    if al<1:M&=_nb()<al
    im[grow(M)]=p[0];im[M]=p[2];n=len(Q);T_=np.zeros((H,W),bool)
    for i in range(0,int((n-1)*g),4):x,y=Q[i];T_|=cir(x+w*.3,y+w*.35,w*.5)
    im[T_&M]=p[1];T_=np.zeros((H,W),bool)
    for i in range(2,int((n-1)*g),4):x,y=Q[i];T_|=cir(x-w*.3,y-w*.4,w*.4)
    im[T_&M]=p[3]
def bas(f):
    im=new();cx,cy=172,88
    if f<16:
        w=f*TAU/16
        for i,p in enumerate((RJ,VD)):hebra(im,[(cx-10-128*t,cy+(6+20*t)*sin(t*7-w+i*pi)) for t in np.linspace(0,1,150)],3.-.6*i,p)
        q=random.Random(4)
        for i in range(12):t=(f/16+q.random())%1;x,y=cx-20-114*t,cy+q.uniform(-32,32);(copo(im,x,y,q.uniform(4,7)*(1-t*.5),f*.2+i,WH,NV[1]) if i%2 else estrella(im,x,y,8*(1-t),WH,OO[2]))
        for k in(-1,1):aguja(im,cx,cy,38,w+k*.42+.4,RJ)
        estambre(im,cx,cy,26,w,VD);return im
    j=f-16
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,FV,5,22)
    pica(im,cx,cy,j,78,FV,2,12)
    if j<10:   # la bola se deshace en hebras
        for i in range(9):
            a=i*TAU/9+.2;r=(12+8.5*j)*(1-j*.02);Q=[(cx+cos(a+.9*t)*r*(.55+.6*t),cy+sin(a+.9*t)*r*(.55+.6*t)+3*sin(t*9+j)) for t in np.linspace(0,1,34)];hebra(im,Q,2.6*(1-j/11)+.4,(VD,RJ,VD)[i%3])
        for k in range(4):a=k*pi/2+.6;v=8*j;aguja(im,cx+cos(a)*(8+v),cy+sin(a)*(8+v)+.3*j*j,16*(1-j/12)+2,a+j*.4)
    if j>=1:rocio(im,cx,cy,j*1.7,14,6,4,20,(4,8),pi,.12,10);chispas(im,cx,cy,j*1.8,12,5.4,OO,6,18,.25,pi,(6,12),0,14)
    if 1<=j<8:m=abs(np.hypot(X-cx,Y-cy)-(24+9.5*j))<3.4*(1-j/8)+.5;im[grow(m)]=VD[1];im[m]=WH
    if j>6:limpia(im,(j-6)/5)
    return im
def vuelta(cx,cy,rx,ry,a0,vu,inc=0.,n=80):return [(cx+cos(a0+vu*TAU*t)*rx,cy+inc*(t-.5)+sin(a0+vu*TAU*t)*ry) for t in np.linspace(0,1,n)]
def hab(f):
    im=new();cx,cy=116,88;ap=1-.18*eo(cl((f-22)/4));vi=1 if f<58 else cl(1-(f-58)/9)
    if f<4:   # llega la serie de luces como latigo
        t=(f+1)/4;luces(im,[(cx-112+ (112*t)*z,cy+10*sin(z*7+f)*(1-z*.6)) for z in np.linspace(0,1,60)],f,12,2.6,1,(20,70,44),0,1);return im
    V_=[vuelta(cx,cy+30,42*ap,11,2.2,1.15,-10),vuelta(cx,cy+6,40*ap,11,-2.4,-1.15,-9),vuelta(cx,cy-18,36*ap,9,2.6,1.1,-8),vuelta(cx,cy-38,28*ap,7,-2.0,-1.1,-6)];t0=(4,9,14,18)
    env=f>=33
    if not env or f<37:
        for i,Q in enumerate(V_):
            g=cl((f-t0[i])/6)
            if g>0:luces(im,Q,f,12,2.7,g,(20,70,44),i*2,1 if f<23 or f%2 else 0)
    pica(im,cx,cy,f-4,50,FV,3,9)
    if 5<=f<26:rocio(im,cx,cy,f-5,10,4.6,4,22,(4,8),1.7,.16,6);confeti(im,cx,cy,f-5,10,4.6,14,22,.2,1.7)
    if f>=23:   # todos los focos truenan
        j=f-23;pica(im,cx,cy,j,76,FDO,7,11)
        if j<14:
            for i in range(14):a=i*TAU/14+.1;v=7.4*j*(1-j*.03);x,y=cx+cos(a)*(16+v),cy+sin(a)*(14+v*.86)+.2*j*j;c=LUZ[i%5];r=4.4*(1-j/15);m=cir(x,y,r);im[grow(m)]=(30,24,40);im[m]=c;im[cir(x-1,y-1,r*.4)]=WH;estrella(im,x,y,10*(1-j/14),WH,c) if j%3==i%3 else None
        if j<10:m=abs(np.hypot(X-cx,Y-cy)-(18+7.4*j))<3.2*(1-j/10)+.4;im[grow(m)]=OO[1];im[m]=WH
        confeti(im,cx,cy,j,16,5.4,24,24,.2,1.8);chispas(im,cx,cy,j,14,5.2,OO,8,20,.2,pi,(6,12),0,8)
    if env and vi>0:   # queda envuelta para regalo
        j=f-33;z=(1.30,1.12,1.04,1.)[min(3,j)]*(1+(.045*sin(f*1.7) if j>4 and f<56 else 0));s=36*z;x,y=cx,cy+10;tb=new();regalo(tb,x,y,s,.05*sin(f*.8)*(j>4),RJ,OO);m=~((tb==np.array(G)).all(2))
        if vi<1:m&=_nb()<vi
        im[m]=tb[m]
        if vi>.6:
            for u,v in((-.62,-.28),(.62,.0),(-.62,.45),(.66,.62)):copo(im,x+u*s,y+v*s,6,0,WH,None)
            luces(im,vuelta(x,y+s*.20,s*1.24,s*.24,.25,.46,-4),f,11,2.6,1,(20,70,44),1,1)
        if j<4:pica(im,cx,cy,j,64,FR,5,10) if j<2 else None;estrella(im,cx,cy-24,30-6*j,WH,OO[2])
        for i in range(4):a=i*TAU/4+f*.14;(estrella(im,cx+cos(a)*54,cy+6+sin(a)*16,7,WH,OO[2]) if sin(a)>-.3 else None)
    if f>=58:confeti(im,cx,cy,f-58,22,4.6,41,16,.2,pi)
    if f>62:limpia(im,(f-62)/12)
    return im
def red(im,cx,cy,Rx,Ry,f,g,tens=0.,al=1.,on=1):   # telaraña de series de luces
    n=9
    for k in range(3):
        rr=(.42,.72,1.)[k];gg=cl(g*3-k)
        if gg<=0:continue
        P_=[(cx+cos(i*TAU/n-.35)*Rx*rr,cy+sin(i*TAU/n-.35)*Ry*rr) for i in range(n+1)];Q=[]
        for (x0,y0),(x1,y1) in zip(P_,P_[1:]):
            for t in np.linspace(0,1,24):sg=(9+4*k)*(1-tens)*sin(pi*t);dx,dy=(x0+x1)/2-cx,(y0+y1)/2-cy;l=math.hypot(dx,dy)+.01;Q.append((x0+(x1-x0)*t-dx/l*sg,y0+(y1-y0)*t-dy/l*sg))
        luces(im,Q,f+k*3,13,2.5,gg,(18,66,42),k*2,on,al)
    for i in range(n):
        gg=cl(g*1.6-.02*i);a=i*TAU/n-.35;Q=[(cx+cos(a)*Rx*1.1*t,cy+sin(a)*Ry*1.1*t+3*sin(t*pi)*(1-tens)) for t in np.linspace(0,1,60)];hebra(im,Q,1.7,VD if i%2 else RJ,gg,al)
LL=[(44,160,14,24),(98,172,12,26),(244,158,15,25),(194,174,12,27),(144,160,22,28),(70,134,9,30),(222,134,10,31),(122,178,9,32),(170,138,9,30)]
def uls(f):
    im=new();cx,cy=144,104;g=min(1,f/16);vi=1 if f<68 else cl(1-(f-68)/12);te=max(0,1-abs(f-52)/6);red(im,cx,cy,136,92,f,g,te,vi,1 if not(46<f<51) else f%2)
    nieve(im,f,26,5,0,W,0,H,min(1,f/10)*vi,1.6)
    for i,(x,y,R,t1) in enumerate(LL):   # lluvia de esferas
        t0=t1-13;p=(RJ,OO,AZ,VD,RSA)[i%5]
        if t0<=f<t1:t=(f-t0)/13;yy=-40+(y+40-R*.4)*t**1.7;x0=x-22*(1-t);M=cinta_m([(x0-16*z*(.3+t),yy-R*3.6*z*(.4+t)) for z in np.linspace(0,1,24)],lambda z,R=R:R*.62*(1-z)+.3);im[grow(M)]=p[1];im[M]=p[3];im[cinta_m([(x0-16*z*(.3+t),yy-R*3.6*z*(.4+t)) for z in np.linspace(0,.7,20)],lambda z,R=R:R*.34*(1-z)+.3)]=WH;esfera(im,x0,yy,R,f*.3*(1 if i%2 else -1),p,i%4+1 if i%4<3 else 0,1)
        j=f-t1
        if 0<=j<22:
            corona(im,x,y+2,R*1.9,j,(FF,FDO)[i%2],.28,.9,i,20)
            if j>=1 and R>11:impacto(im,x,y-R*.5,R*1.4,j+1,(FR,FDO,FF,FV,FR)[i%5],i,20)
            pica(im,x,y-R*.4,j,R*3,(FDO,FR)[i%2],i,10);confeti(im,x,y-R*.4,j if j>1 else -1,8 if R<16 else 16,5,i+30,24,.22,1.6,4);rocio(im,x,y-R*.4,j,5,5,i+60,22,(3,7),1.6,.16)
    # la bola de estambre gigante
    yf=178;R=54
    if 34<=f<82:
        if f<51:t=(f-34)/17;y=-70+(yf-R-4+70)*t**1.9;an=f*.16
        elif f<56:y=yf-R-4+(10,6,-4,0,0)[f-51];an=51*.16+.1*(f-51)
        elif f<70:y=yf-R-4+1.5*sin(f*.6);an=51*.16+.5+.03*sin(f*.5)
        else:t=(f-70)/12;y=yf-R-4;an=51*.16+.5;R=54*(1-t**1.6)
        if f<51:   # hilo y sombra
            hebra(im,[(cx+10*sin(t*6+f*.2)*(1-t),-6+(y-R*.6+6)*t) for t in np.linspace(0,1,70)],2.4,RJ);r=np.hypot((X-cx)/(66*t+8),(Y-yf)/((66*t+8)*.22));m=(r<1)&((X.astype(int)+Y.astype(int))%2==0);im[m]=VD[0];ri=abs(r-1)<.07;im[ri]=RJ[2]
        if R>4:
            for k in(-1,1):aguja(im,cx+k*6,y-R*.30,R*1.42,pi/2+k*.62,RJ)
            estambre(im,cx,y,R,an,VD);luces(im,vuelta(cx,y+R*.1,R*1.02,R*.30,.12,.44,0,60),f,12,3.,1,(18,66,42),0,1);luces(im,vuelta(cx,y-R*.42,R*.86,R*.24,.12,.44,0,50),f,12,3.,1,(18,66,42),2,1) if R>30 else None
            hebra(im,[(cx+R*.7+44*t,y+R*.72+10*sin(t*5+f*.2)*(1-t*.4)+ (yf-y-R*.72)*t) for t in np.linspace(0,1,50)],2.4,VD) if 51<=f else None
    j=f-51
    if j>=0:
        pica(im,cx,150,j,142,FDO,6,13)
        if 1<=j<16:
            for sq,v0 in((.42,11),(.9,8)):rr=34+v0*j;m=abs(np.hypot(X-cx,(Y-156)/sq)-rr)<4.8*(1-j/16)+.5;im[grow(m)]=(RJ,VD)[sq<.5][1];im[m]=WH if j<5 else OO[3]
        if j<24:corona(im,cx,yf-2,108,j,FF,.24,.72,9,24)
        for i in range(10):   # hebras que azotan
            a=-pi+i*pi/9;r=(40+9*j)*(1-j*.012);Q=[(cx+cos(a)*r*t+6*sin(t*8+j*.6+i)*t,150+sin(a)*r*.8*t+.16*j*j*t) for t in np.linspace(.35,1,40)]
            if j<18:hebra(im,Q,2.8*(1-j/19)+.3,(VD,RJ)[i%2])
        if j<24:
            for i in range(14):q=random.Random(i+40);a=-pi/2+q.uniform(-1.4,1.4);v=q.uniform(6,10);R_=q.uniform(5,9)*(1-j/28);x,y=cx+cos(a)*(20+v*j),148+sin(a)*(16+v*j)+.32*j*j;(esfera(im,x,y,R_,j*.4+i,(RJ,OO,AZ,VD,RSA)[i%5],i%4,1) if R_>2.4 else None)
        confeti(im,cx,144,j if j>1 else -1,54,9,50,34,.24,1.7,24);rocio(im,cx,146,j,26,8,51,30,(4,10),1.8,.18,20);chispas(im,cx,146,j if j>1 else -1,20,6.6,OO,52,22,.2,pi,(6,13),0,20)
    if f>76:limpia(im,(f-76)/12)
    return im
FNS=dict(a=(bas,26),s=(hab,74),u=(uls,88))
if __name__=='__main__':corre('ovillo','navi',dict(a=9,s=10,u=10),dict(a=5,s=7,u=5))
