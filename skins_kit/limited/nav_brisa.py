"""efectos de Brisa "Piloto del trineo". python3 nav_brisa.py a|s|u
a = regalo volador con viento de nieve (16 + 10) · s = torbellino de nieve con dulces (golpes 12, 24, 36 a 33 cps) · u = el trineo cruza y bombardea con regalos (40, 53, 68, 82, 96 y el gigante en 113)"""
TAM=dict(a=(264,176),s=(144,128),u=(300,200))
import os;AQ_=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(AQ_,'fxbase.py')).read());exec(open(os.path.join(AQ_,'navfx.py')).read())
VT=[(40,64,140),(110,160,226),(192,226,250),(255,255,255),(255,214,110)]
_b=open(os.path.join(AQ_,'brisa_fx.py')).read();exec(_b[_b.index('def torb('):_b.index('# ------------------------------------------------ ulti')].split('def hab(')[0])
FN2=[(44,76,150),(110,164,230),(200,232,252),(255,255,255),(255,96,104),(110,130,160)]
def bas(f):
    im=new();cx,cy=172,88
    if f<16:
        w=f*TAU/16
        for lado in(0,1):
            for i in range(3):   # helice de viento con nieve
                S=[(cx+4-134*t,cy+(10+26*t)*sin(t*8.4-w*1+i*TAU/3)) for t in np.linspace(0,1,140)];z=[cos(t*8.4-w+i*TAU/3) for t in np.linspace(0,1,140)]
                M=np.zeros((H,W),bool)
                for k in range(0,139):
                    if (z[k]>0)==bool(lado):x,y=S[k];M|=cir(x,y,5.4*(1-k/139)**.8+.4)
                im[grow(M)]=VT[0];im[M]=VT[2] if lado else VT[1];M2=np.zeros((H,W),bool)
                for k in range(0,125):
                    if (z[k]>.1)==bool(lado):x,y=S[k];M2|=cir(x,y-1.6,2.3*(1-k/139)**.8)
                im[M2&M]=WH if lado else VT[2]
            if lado==0:
                q=random.Random(4)
                for i in range(12):t=(f/16+q.random())%1;copo(im,cx-14-118*t,cy+q.uniform(-34,34),q.uniform(4,7)*(1-t*.5),f*.2+i,WH,NV[1])
                regalo(im,cx+2,cy+3,24,w+.0,RJ,OO)
        return im
    j=f-16
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,FN2,5,22)
    pica(im,cx,cy,j,80,FN2,2,12)
    if j<9:regalo(im,cx,cy+4,20*(1-j/12),.1*j,RJ,OO,1 if j<3 else 0,min(3.,j*.55))
    if j>=1:confeti(im,cx,cy,j*1.8,34,7.4,4,20,.22,pi,8);rocio(im,cx,cy,j*1.7,10,6,9,20,(4,8),pi,.12,10);chispas(im,cx,cy,j*1.8,8,5.4,OO,6,18,.25,pi,(6,12),0,14)
    if 1<=j<8:m=abs(np.hypot(X-cx,Y-cy)-(24+9.5*j))<3.4*(1-j/8)+.5;im[grow(m)]=VT[1];im[m]=WH
    if j>6:limpia(im,(j-6)/5)
    return im
def hab(f):
    im=new();cx,cy=72,116;k=eo((f+1)/8)*(1 if f<44 else 1-.25*(f-44)/22);pu=max(0,1-min([f-h for h in(12,24,36) if f>=h] or [9])/5);h=94*k;w=(38+5*pu)*k
    if f<44:nubes(im,cx,cy,22*k,f,k,4,VT)
    torb(im,cx,cy,h,w,f,0,VT)
    for i in range(10):   # dulces, copos y esferas que dan vueltas
        v=((i*.37+f*.013)%1)*.85+.08;a=i*2.4+f*.34;r=w*(.13+.87*v**1.35)*1.28+4;x,y=cx+cos(a)*r+4.5*sin(v*3.2-f*.21)*v,cy-h*v+sin(a)*r*.25
        if f>4 and sin(a)>-.15 and f<54:
            if i%4==0:dulce_v(im,x,y,5.4,f*.3,RJ)
            elif i%4==1:copo(im,x,y,7,f*.15,WH,NV[0])
            elif i%4==2:esfera(im,x,y,5.4,f*.2,(VD,OO,AZ)[i%3],1,0)
            else:baston(im,x,y,9,f*.25+i,RJ)
    if f<48:nubes(im,cx,cy+3,25*k,f+9,k,5,VT)
    for z,h0 in enumerate((12,24,36)):
        j=f-h0
        if j<0:continue
        if j<16:corona(im,cx,cy-1,(30,34,44)[z],j,FF,.26,.7,z,16)
        pica(im,cx+(-6,8,0)[z],cy-(30,46,40)[z],j,(32,36,52)[z],FN2,z,10)
        rocio(im,cx,cy-36,j,(8,9,18)[z],(3.6,3.8,5)[z],z+3,22,(3,7),1.7,.16);confeti(im,cx,cy-36,j,(5,6,14)[z],(3.6,3.8,5)[z],z+13,22,.2,1.7)
        if 2<=j<8:pinta(im,cinta_m([(cx+cos(t*TAU*.8+j*.5+z)*(18+4*j),cy-38+sin(t*TAU*.8+j*.5+z)*(18+4*j)*.6) for t in np.linspace(0,1,50)],lambda t,j=j:2.6*(1-j/9)*sin(pi*t)+.3),WH,VT[1])
    if f>50:limpia(im,(f-50)/14)
    return im
BO=[(40,96,26,RJ,OO),(53,206,24,VD,RJ),(68,150,30,AZ,NV),(82,60,28,RSA,OO),(96,236,26,OO,RJ)]      # golpe, x, tamaño, papel, liston
def nave(f):   # por donde va el trineo: ida por arriba (izq a der) y regreso (der a izq)
    if f<66:t=(f-6)/58;return -70+440*t,64-26*sin(pi*cl(t))+4*sin(f*.22),-.20*cos(pi*cl(t)),1
    t=(f-68)/62;return 372-450*t,46-14*sin(pi*cl(t))+4*sin(f*.22),-.12*cos(pi*cl(t)),-1
def uls(f):
    im=new();cy=178
    nieve(im,f,40,5,0,W,0,cy,min(1,f/10)*(1 if f<128 else cl(1-(f-128)/16)),1.5)
    if f<132:
        x,y,a,fx=nave(f);s=21
        # estela de estrellas
        S=[]
        for t in range(150):
            g=nave(f-t*.25)
            if (g[3]!=fx):break
            S.append((g[0]-fx*20,g[1]+12))
        if len(S)>4:
            for w_,c in((9,OO[1]),(6,OO[2]),(3.4,OO[3]),(1.6,WH)):im[cinta_m(S,lambda t,w_=w_:w_*(1-t)**.8)]=c
            q=random.Random(f//3)
            for i in range(9):p=S[int(q.random()*(len(S)-1))];estrella(im,p[0],p[1]+q.uniform(-12,14),q.uniform(4,8),WH,OO[2])
        for z in(1,0):   # dos renos
            rx,ry=x+fx*(s*2.5+z*s*1.9+4),y-3-(2+z*2)*sin(-a)*4*(1)+1.6*sin(f*.4+z);reno(im,rx,ry,14.5,f*1.1,z*1.6,z==1,fx)
        q0=(x+fx*s*1.05,y-4);q1=(x+fx*(s*2.5+4),y-6);im[line(q0,q1,.8)]=OO[1];im[line((q1[0],q1[1]),(q1[0]+fx*s*1.9,q1[1]-1),.8)]=OO[1]
        trineo(im,x,y,s,a*fx*0+ (a if fx>0 else -a)*0,f,fx)
    for i,(h,bx,s,p,ql) in enumerate(BO):
        t0=h-15
        if t0<=f<h:   # cae con su paracaidas de liston
            t=(f-t0)/15;sx,sy,_,_2=nave(t0);x=sx+(bx-sx)*t;y=sy+12+(cy-s*.8-sy-12)*t**1.7;M=cinta_m([(x-(x-sx)*.12*z,y-s*1.4-34*z*t) for z in np.linspace(0,1,24)],lambda z:s*.30*(1-z)+.3);im[grow(M)]=VT[1];im[M]=WH;regalo(im,x,y,s*(.5+.5*t)*.72,.35*sin(f*.4+i),p,ql)
        j=f-h
        if j>=0:
            yy=cy-22
            if 1<=j<20:impacto(im,bx,yy,s*1.35,j+1,(FR,FDO,FF,FR,FDO)[i],i+3,20)
            pica(im,bx,yy,j,s*2.7,(FDO,FR,FF,FDO,FR)[i],i,11)
            if j<22:corona(im,bx,cy,s*1.5,j,(FDO,FF,FF,FR,FDO)[i],.26,.8,i,22)
            confeti(im,bx,yy,j,18,6.6,i+30,30,.22,1.8,6);rocio(im,bx,yy,j,8,5.6,i+20,26,(4,8),1.8,.16,6)
            if j<20:
                for z in range(3):a=-pi/2+(z-1)*.7;v=6.2;x,y=bx+cos(a)*v*j,yy+sin(a)*v*j+.34*j*j;(dulce_v(im,x,y,6*(1-j/24),j*.4,(RJ,VD,RSA)[(i+z)%3]) if z%2 else baston(im,x,y,11*(1-j/24),j*.35,RJ))
    # el regalo gigante
    h=113;t0=94;bx=150
    if t0<=f<h:
        t=(f-t0)/(h-t0);y=-60+(cy-44+60)*t**1.8;s=46;r=1-t;m=(np.hypot((X-bx)/(60-26*t),(Y-cy)/((60-26*t)*.24))<1);im[m&((X.astype(int)+Y.astype(int))%2==0)]=RJ[0];ri=abs(np.hypot((X-bx)/(60-26*t),(Y-cy)/((60-26*t)*.24))-1)<.07;im[ri]=RJ[2]
        for i in range(5):xx=bx+(i-2)*22;im[(abs(X-xx)<1.4)&(Y<y-50+8*(i%2))&(Y>y-120)]=WH
        regalo(im,bx,y,s,.10*sin(f*.5),RJ,OO)
    j=f-h
    if j>=0:
        yy=cy-50
        if j<14:
            for i in range(18):a=i*TAU/18+j*.03;l=(150,172,160,148,136,124,112,100,88,76,62,48,34,20)[j]*(1 if i%2 else .7);w=.10*(1-j/15);m=pm([(bx+cos(a-w)*14,yy+sin(a-w)*14),(bx+cos(a)*l,yy+sin(a)*l),(bx+cos(a+w)*14,yy+sin(a+w)*14)]);im[grow(m)]=OO[1];im[m]=OO[3] if i%2 else WH
        if 1<=j<24:impacto(im,bx,yy,72,j+1,FR,3,24);burbujas(im,bx,yy,50,j-1,[NV[0],NV[1],NV[2],WH,OO[3],NV[1]],7,22,12) if j>1 else None
        pica(im,bx,yy,j,140,FDO,9,14)
        if j<26:corona(im,bx,cy,104,j,FF,.22,.9,6,26)
        for q_,(s0,sq) in enumerate(((0,1.),(2,.34))):
            z=j-s0
            if 0<=z<15:rr=22+12*z*(1-z*.018);c0=yy if q_==0 else cy;m=abs(np.hypot(X-bx,(Y-c0)/sq)-rr)<(6 if q_==0 else 10)*(1-z/15)+.6;im[grow(m)]=RJ[1];im[m]=WH if z<5 else OO[3]
        confeti(im,bx,yy,j,90,10.5,60,40,.20,pi,16);rocio(im,bx,yy,j,26,8.6,61,34,(4,10),pi,.14,16);chispas(im,bx,yy,j if j>1 else -1,22,7,OO,31,24,.18,pi,(6,14),0,18)
        if j<26:
            for i in range(10):
                q=random.Random(i+70);a=-pi/2+q.uniform(-1.3,1.3);v=q.uniform(7,11);x,y=bx+cos(a)*v*j,yy+sin(a)*v*j+.36*j*j;R=q.uniform(7,11)*(1-j/32)
                if i%4==0:regalo(im,x,y,R,j*.3+i,(VD,AZ,RSA)[i%3],OO)
                elif i%4==1:dulce_v(im,x,y,R,j*.4,RJ)
                elif i%4==2:esfera(im,x,y,R,j*.3,(OO,VD,AZ)[i%3],i%4,1)
                else:baston(im,x,y,R*1.7,j*.3+i,RJ)
    if f>140:limpia(im,(f-140)/14)
    return im
FNS=dict(a=(bas,26),s=(hab,66),u=(uls,156))
if __name__=='__main__':corre('brisa','navi',dict(a=9,s=11,u=12),dict(a=5,s=9,u=5))
