"""efectos de Bridget "Cascanueces". python3 nav_brigid.py a|s|u
a = estocada de dulce (24) · s = 3 estocadas y brotan bastones de dulce, remata una menta gigante (golpes 2, 19, 34) · u = marchan los soldaditos, 8 cortes de dulce (5..26) y la gran menta (45)"""
TAM=dict(a=(192,128),s=(208,168),u=(296,212))
import os;AQ_=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(AQ_,'fxbase.py')).read());exec(open(os.path.join(AQ_,'navfx.py')).read())
RS=[(96,8,28),(206,30,52),(248,86,98),(255,206,206),(255,255,255)];BL=[(150,120,150),(222,206,222),(246,238,246),WH,WH];OR=[(130,62,10),(216,132,26),(255,192,60),(255,234,146),(255,255,240)];AZU=[(16,28,92),(44,84,200),(96,152,246),(196,222,255),(255,255,255)];VR=[(8,56,36),(26,124,70),(72,192,112),(180,244,180),(244,255,238)]
def vidrio(im,cx,cy,j,n,v,sd=0,T=20,g=.34,r0=0.):   # pedazos de caramelo
    q=random.Random(sd)
    for i in range(n):
        a=q.random()*TAU;w=v*q.uniform(.4,1.1);t=j-q.uniform(0,1.5);tt=T*q.uniform(.6,1)
        if 0<=t<tt:x,y=cx+cos(a)*(r0+w*t*(1-t*.014)),cy+sin(a)*(r0+w*t*(1-t*.014))+g*t*t/2;s=q.uniform(3,6)*(1-.6*t/tt);b=a+t*q.uniform(-.4,.4);m=pm(P2(x,y,[(-1,-.45),(.2,-1),(1,.2),(-.2,.9)],b,s));im[grow(m)]=RJ[0];im[m]=(WH,RJ[2],(255,214,220))[i%3]
def bas(f):   # centro 112,64
    im=new();cx,cy=112,64
    if 2<=f<17:g=min(1,(f-1)/4);s=1 if f<11 else 1-(f-11)/9;dulce_v(im,cx+2,cy,27*s*g,f*.22,RJ,6)
    if f<13:
        punta(im,(8,cy+9),(cx+44,cy-3),f,13,RS,25,3)
        for i in range(3):   # liston blanco que gira en la estocada
            Q=[(10+(cx+26-10)*t,cy+9-12*t+(9-4*t)*sin(t*9+f*1.2+i*2.1)) for t in np.linspace(0,1,90)];M=cinta_m(Q,lambda t:2.*(1-f/14)*sin(pi*min(1,t+.1))+.2);im[M]=(WH,OR[2],WH)[i]
    pica(im,cx+4,cy,f-1,50,FR,5,9)
    for i in range(3):
        j=f-1-i*2;r=12+6.5*j
        if 0<=j<9:m=(abs(np.hypot((X-cx-10-9*i)/.42,Y-cy+1)-r)<1.7*(1-j/9)+.4);im[m&(X>cx+10+9*i-r*.12)]=(RS[3],WH,OR[2])[i]
    vidrio(im,cx+4,cy,f-2,18,5.2,7,20);rocio(im,cx+4,cy,f-2,9,4.6,9,20,(3,7),pi,.12,8);chispas(im,cx+4,cy,f-2,8,4.4,OR,6,16,.25,pi,(5,10))
    if f>17:limpia(im,(f-17)/7)
    return im
def hab(f):   # centro 112,92
    im=new();cx,cy=112,92;vi=1 if f<54 else cl(1-(f-54)/9)
    BA=[(-46,58,30,3,-.30),(48,58,31,5,.30),(-24,64,26,20,-.14),(27,64,27,22,.16),(-64,52,22,33,-.42),(66,52,23,34,.42)]
    # nieve al pie
    if f<62:r=np.sqrt(((X-cx)/(70*min(1,(f+1)/6)*vi+.1))**2+((Y-cy-60)/(11*min(1,(f+1)/6)*vi+.1))**2)+.10*np.sin(X*.3);im[r<1.06]=NV[1];im[r<1]=NV[2];im[r<.84]=WH
    for i,(dx,dy,s,t0,a) in enumerate(BA):   # bastones que brotan del piso
        g=(eo((f-t0)/4)*(1+.22*sin((f-t0)*.9)*max(0,1-(f-t0)/12)) if f>=t0 else 0)*vi
        if g>.12:t=new();fx_=1 if dx<0 else -1;baston(t,cx+dx,cy+dy-s*.86*g,s*g,a,(RJ,VD)[i%4==2]);t=t if fx_>0 else t;m=~((t==np.array(G)).all(2))&(Y<cy+dy+2);im[m]=t[m];mm=((X-cx-dx)/(9*g))**2+((Y-cy-dy)/(3.4*g))**2<1;im[grow(mm)]=NV[1];im[mm]=WH
    for t,a,b,w,sd in((1,(2,cy+40),(cx+46,cy-14),25,3),(18,(2,cy-46),(cx+46,cy+14),25,8),(32,(-6,cy+2),(cx+76,cy-2),40,21)):
        j=f-t
        if 0<=j<(14 if w<30 else 20):punta(im,a,b,j,14 if w<30 else 20,(RS,VR,RS)[(t>10)+(t>30)],w,sd)
    for k,(t,R,x,y) in enumerate(((2,48,cx+4,cy+6),(19,48,cx+4,cy-2),(34,80,cx+4,cy))):
        j=f-t;pica(im,x,y,j,R,(FR,FDO,FR)[k],k+3,9+k*2)
        vidrio(im,x,y,j,(10,10,26)[k],(4.8,5,7)[k],k+9,(16,16,24)[k]);rocio(im,x,y,j,(6,7,16)[k],(4.6,4.8,6.6)[k],k+4,(18,18,28)[k],(3,8),pi,.12,6);chispas(im,x,y,j,(6,7,14)[k],(4.4,4.6,6)[k],OR,k+14,18,.25,pi,(5,11))
        if 1<=j<9:r=(12+5*j)*(1+.4*(k==2));m=abs(np.hypot(X-x,(Y-y))-r)<2.6*(1-j/9)+.4;im[grow(m)]=RS[1];im[m]=WH
    if 35<=f<58:
        s=min(1,(f-34)/5);R=38*s*(1+.10*sin((f-35)*.5)*(f<42))
        for i in range(10):a=i*TAU/10+f*.05;l=R*(1.34+.12*sin(f*.5+i));m=pm([(cx+cos(a-.12)*R*.9,cy+sin(a-.12)*R*.9),(cx+cos(a)*l,cy+sin(a)*l),(cx+cos(a+.12)*R*.9,cy+sin(a+.12)*R*.9)]);im[grow(m)]=OR[0];im[m]=OR[2] if i%2 else OR[3]
        dulce_v(im,cx,cy,R,(f-35)*.10,RJ,7)
    if f>=58:vidrio(im,cx,cy,f-58,26,5.4,41,14,.3,12);confeti(im,cx,cy,f-58,12,4.6,43,14,.2,pi,10)
    if f>62:limpia(im,(f-62)/9)
    return im
CO=[(5,30,24,258,62),(8,270,46,28,94),(11,20,122,270,32),(14,276,20,36,152),(17,24,170,274,98),(20,270,152,20,68),(23,42,26,258,178),(26,16,186,280,180)]
def uls(f):   # centro 148,106
    im=new();cx,cy=148,106;yp=196;vi=1 if f<72 else cl(1-(f-72)/10);k_=min(1,f/7)*vi
    for lay in(0,1):yy=yp-6+lay*8;hh=(7+4*np.sin(X*.05+lay*2)+2.4*np.sin(X*.13+lay))*k_;m=(Y>yy-hh)&(Y<yy+9*k_)&(abs(X-cx)<142*k_-(Y-yy)**2*.12);im[grow(m)]=NV[0] if lay else NV[1];im[m]=WH if lay else NV[2]
    nieve(im,f,34,5,0,W,0,yp,k_,1.8)
    # soldaditos: entran marchando por los dos lados, se cuadran y saludan el remate
    if f<78:
        for sd,fx in((-1,1),(1,-1)):
            for i in range(3):
                x1=cx+sd*(62+i*27);x=x1+sd*max(0,(30-f))*(4.4) if f<30 else x1;mar=f<30;sal=0
                if f>=45:sal=26*abs(sin((f-45)*.30))*math.exp(-(f-45)*.07)
                s=27-i*1.5;y=yp-3+i%2*3-sal
                if -20<x<W+20:
                    if vi<1:t=new();soldado(t,x,y,s,0,i,fx);m=~((t==np.array(G)).all(2))&(_nb()<vi);im[m]=t[m]
                    else:soldado(im,x,y,s,f if mar else 0,i*1.2,fx)
    for i,(t,x0,y0,x1,y1) in enumerate(CO):   # ocho cortes que crecen
        j=f-t+1
        if 0<=j<20:tajo(im,('line',x0,y0,x1,y1),j,20,(RS,BL,VR,OR)[i%4],(28,24,30,22)[i%4],i+3,.28,1.6,3,8,12)
        j=f-t
        if 0<=j<3:estrella(im,x1,y1,(12,18,10)[j],WH,RS[2])
        if j>=0:vidrio(im,x0+(x1-x0)*.7,y0+(y1-y0)*.7,j,6,4.4,i+20,18);rocio(im,x0+(x1-x0)*.5,y0+(y1-y0)*.5,j,4,4.2,i+50,18,(3,7),pi,.12)
    if 28<=f<46:   # marcas que se quedan como baston de dulce
        for i,(t,x0,y0,x1,y1) in enumerate(CO):
            m=line((x0,y0),(x1,y1),1.3+.5*((f+i)%4==0));im[grow(m)&(NOI<.8)]=RJ[0];im[m]=WH;im[m&(((X+Y+f*2)//7)%2==0)]=(RJ[2],VD[2])[i%2];u=((f-28)/18+i*.13)%1;estrella(im,x0+(x1-x0)*u,y0+(y1-y0)*u,9,WH,OR[2])
    if 30<=f<45:   # la menta se va armando
        q=random.Random(8)
        for i in range(40):
            t=cl((f-30-q.uniform(0,4))/10);a=q.random()*TAU+t*1.8;r=(150+q.uniform(-20,30))*(1-t**1.7)+6
            if 0<t<1:x,y=cx+cos(a)*r,cy+sin(a)*r*.72;(dulce_v(im,x,y,4.6,a+f*.3,(RJ,VD)[i%2]) if i%3==0 else copo(im,x,y,5.4,f*.1+i,WH,NV[1]) if i%3==1 else estrella(im,x,y,7,WH,OR[2]))
        g=cl((f-32)/12);dulce_v(im,cx,cy,14+22*g+2*sin(f*1.8),-f*.16,RJ,6)
        for i in range(3):r=64-(f*4+i*20)%64;m=abs(np.hypot(X-cx,(Y-cy)/.8)-r-18)<1.3;im[m]=RS[3]
    j=f-45
    if j>=0:
        if j<34:
            R=88*(.50+.50*eo((j+1)/6))*(1+.05*sin(j*.8)*(j<10))*(1 if j<24 else 1-(j-24)/20)
            if R>5:
                for i in range(18):a=i*TAU/18+j*.03;l=R*(1.26+.10*sin(j*.6+i*1.7))*(1 if i%2 else .93);m=pm([(cx+cos(a-.10)*R*.9,cy+sin(a-.10)*R*.9),(cx+cos(a)*l,cy+sin(a)*l),(cx+cos(a+.10)*R*.9,cy+sin(a+.10)*R*.9)]);im[grow(m)]=OR[0];im[m]=OR[2] if i%2 else OR[3]
                dulce_v(im,cx,cy,R,j*.07,RJ,8);est5(im,cx,cy,R*.42,.12*sin(j*.4),OO)
        if j<26:tajo(im,('line',-14,cy+72,W+14,cy-72),j,26,BL if j<3 else RS,64,77,.18,2,3,34,40,.06)
        if 2<=j<24:tajo(im,('line',26,cy-84,W-26,cy+84),j-2,22,OR,30,31,.22,1.8,3,14,20,.06)
        pica(im,cx,cy,j,152,FR,6,13)
        if 1<=j<14:
            for sq,v0 in((.42,11),(.9,9)):rr=34+v0*j;m=abs(np.hypot(X-cx,(Y-cy-(34 if sq<.5 else 0))/sq)-rr)<4.8*(1-j/14)+.5;im[grow(m)]=RS[1];im[m]=WH if j<4 else RS[3]
        if j<22:corona(im,cx,cy+84,116,j,FF,.22,.55,9,22)
        vidrio(im,cx,cy,j-1,46,11,60,30,.26,26);rocio(im,cx,cy,j-1,26,9,61,32,(4,10),pi,.12,24);confeti(im,cx,cy,j-1,44,9.6,71,36,.18,pi,24)
        if j<26:
            for i in range(8):q=random.Random(i+80);a=-pi/2+q.uniform(-1.5,1.5);v=q.uniform(6,10);R_=q.uniform(7,11)*(1-j/30);x,y=cx+cos(a)*(24+v*j),cy+sin(a)*(24+v*j)+.34*j*j;(baston(im,x,y,R_*1.6,j*.35+i,(RJ,VD)[i%2]) if i%2 else dulce_v(im,x,y,R_,j*.4,(RJ,VD,RSA)[i%3])) if R_>2.6 else None
        if j>=22:confeti(im,cx,cy,j-22,40,8,90,22,.2,pi,30)
    if f>78:limpia(im,(f-78)/12)
    return im
FNS=dict(a=(bas,24),s=(hab,71),u=(uls,90))
if __name__=='__main__':corre('brigid','navi',dict(a=8,s=10,u=10),dict(a=6,s=6,u=5))
