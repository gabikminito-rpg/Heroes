"""efectos de Freya "Leñadora de Navidad". python3 nav_garra.py a|s|u
a = hachazo de hielo con nieve (26) · s = parte el piso helado y brotan pinos nevados (golpes 4, 13, 21) · u = caen tres troncos (9, 19, 29) y se derrumba un pino gigante (46)"""
TAM=dict(a=(160,136),s=(176,168),u=(280,200))
import os;AQ_=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(AQ_,'fxbase.py')).read());exec(open(os.path.join(AQ_,'navfx.py')).read())
HI=[(20,50,130),(54,124,220),(116,200,250),(198,240,255),(255,255,255)]
_b=open(os.path.join(AQ_,'garra_fx.py')).read()
MG=[(24,60,140),(60,140,226),(130,212,252),(220,246,255),(24,40,90),(110,140,180)];RO=[(16,40,96),(58,118,196),(126,196,244),(214,242,255)]
exec(_b[_b.index('def tr_('):_b.index('def limpia(')])
def astillas(im,cx,cy,j,n,v,sd=0,T=24,g=.5,up=1.1):   # astillas de madera
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1.2,1.2)*up;w=v*q.uniform(.4,1.1);t=j-q.uniform(0,1.5);tt=T*q.uniform(.6,1)
        if 0<=t<tt:x,y=cx+cos(a)*w*t,cy+sin(a)*w*t+g*t*t/2;l=q.uniform(3,7);b=a+t*q.uniform(-.5,.5);m=line((x-cos(b)*l,y-sin(b)*l),(x+cos(b)*l,y+sin(b)*l),1.3);im[grow(m)]=MD[0];im[m]=(MD[2],MD[3],MD[4])[i%3]
def bas(f):
    im=new();cx,cy=100,72
    if f<20:tajo(im,('arc',cx-10,cy+2,54,-2.75,1.15,.86),f,20,HI,34,3,.34,1.2,3,22,20)
    if 1<=f<6:tajo(im,('arc',cx-4,cy+4,34,-2.4,1.3,.8),f-1,12,[(200,226,246),(226,242,252),WH,WH,WH],14,9,.3,1.2,2,6,6)
    pica(im,cx,cy,f-1,46,FF,4,9)
    if f>=2:
        rocio(im,cx,cy+4,f-2,18,5.6,5,22,(4,9),1.4,.20,6);chispas(im,cx,cy,f-2,10,5,HI,9,18,.25,pi,(5,10))
        for i in range(7):   # picos de hielo que salen volando
            a=-pi/2+(i-3)*.55;v=7;j=f-2;x,y=cx+cos(a)*(6+v*j),cy+sin(a)*(6+v*j)+.4*j*j;s=9*(1-j/20)
            if s>2:m=pm(P2(x,y,[(-.35,-.6),(0,-1.2),(.35,-.6),(.2,.9),(-.2,.9)],a+pi/2+j*.2,s));im[grow(m)]=HI[0];im[m]=HI[2];im[m&(X<x)]=HI[3]
    if f>21:limpia(im,(f-21)/5)
    return im
def hab(f):
    im=new();cx,cy=88,146;vi=1 if f<34 else cl(1-(f-34)/16);g=eo((f+1)/6);grietas(im,cx,cy,68,g,f,2,10,.27,vi)
    if 3<=f<24:corona(im,cx,cy,34,f-3,FF,.30,.8,3,20)
    K=lambda t0,d=0:(eo((f-t0)/4)*(1+.22*sin((f-t0)*.9)*max(0,1-(f-t0)/14)) if f<44+d else max(0,1-eo((f-44-d)/9))) if f>=t0 else 0
    for x,y,h,w,t0,sd in((-54,2,52,38,13,1),(56,3,56,40,14,2),(-32,-6,66,46,4,3),(34,-6,62,44,5,4)):pino(im,cx+x,cy+y,h,w,f+sd*5,K(t0,sd),0,4,sd)
    if f>=20:
        pr=set(range(5)) if 21<=f<44 and (f//3)%2 else {1,3};pino(im,cx,cy+5,112,84,f,K(20,5),1,5,7,pr);k=K(20,5)
        if k>.5:est5(im,cx,cy+5-112*k-4,13*k+(4 if 21<=f<25 else 0),.12*sin(f*.4),OO)
    for i,h0 in enumerate((4,13,21)):
        j=f-h0;x,y=((cx,cy-24),(cx,cy-30),(cx,cy-52))[i]
        if j<0:continue
        pica(im,x,y,j,(44,54,84)[i],(FF,FF,FDO)[i],i+3,(9,10,13)[i])
        rocio(im,x,cy-10,j,(10,14,28)[i],(5,6,8.4)[i],i+20,28,(4,9),1.7,.2,6);astillas(im,x,cy-10,j,(8,10,18)[i],(5,5.6,7)[i],i+30);salpica(im,cx,cy-6,j,(7,8,12)[i],(4.6,5.2,6.4)[i],i+3,18,.55,1.1,(1.5,3.2),.6)
        for z in range(2):
            t=j-z*3
            if 0<=t<11:m=abs(np.hypot(X-cx,(Y-cy)/.28)-(16+(6,7,9)[i]*t))<5*(1-t/11)+.5;im[grow(m)]=HI[1];im[m]=WH if t<5 else HI[3]
    nieve(im,f,22,4,cx-74,cx+74,20,cy,min(1,f/10)*vi,1.6)
    if f>47:limpia(im,(f-47)/9)
    return im
TR=[(9,66,30,14,.34),(19,214,32,15,-.30),(29,140,38,18,.16)]   # golpe, x, medio largo, radio, giro
def uls(f):
    im=new();cy=170;cx=140;k_=min(1,f/7)*(1 if f<74 else cl(1-(f-74)/10))
    # suelo nevado
    for lay in(0,1):yy=cy+4+lay*9;hh=(9+5*np.sin(X*.05+lay*2)+3*np.sin(X*.13+lay))*k_;m=(Y>yy-hh)&(Y<yy+11*k_)&(abs(X-cx)<132*k_-(Y-yy)**2*.10);im[grow(m)]=NV[0] if lay else NV[1];im[m]=WH if lay else NV[2]
    nieve(im,f,36,5,0,W,0,cy+4,k_,2.)
    # el pino gigante, parado atras a la izquierda, y luego se viene abajo
    def arbol():
        if f<78:
            t=new();g=eo(f/9);bx=40;pino(t,bx,cy+4,158,104,f if f<36 else 36,g,1,5,3,set(range(5)) if (f//4)%2 and f>8 else {0,2,4})
            if f>=6:est5(t,bx,cy-158*g+2,17,.0,OO)
            an=0. if f<33 else (1.36*((f-33)/13)**2.4 if f<46 else 1.36+(-.10,-.04,.03,0)[min(3,f-46)]);an+=.02*sin(f*2.2)*(26<f<34)
            if f>=60:
                z=(f-60)/18;n_=np.kron(np.random.default_rng(8).random((H//5+1,W//5+1)),np.ones((5,5)))[:H,:W];t[n_<z]=G
            gira_im(im,t,an,bx,cy,0,-26*sin(max(0,min(1.5,an)))**2)
    if f<40:arbol()
    for i,(h,x,L,R,a) in enumerate(TR):
        t0=h-9
        if t0<=f<h:t=(f-t0)/9;y=-40+(cy-R-2+40)*t**1.6;tronco(im,x,y,L,R,a+(1-t)*2.4*(1 if i%2 else -1),f);[im.__setitem__((abs(X-x-(q_-1)*L*.6)<1.2)&(Y<y-R-6)&(Y>y-R-34*t-8),WH) for q_ in(0,1,2)]
        j=f-h
        if j>=0:
            bo=(abs(sin(j*.42))*15*math.exp(-j*.13)) if j<24 else 0
            if f<72:xx=x+(j*.5 if i==1 else -j*.4)*(j<20)+(10 if i==1 else -8)*(j>=20)*0;tronco(im,xx,cy-R+1-bo,L*(1 if f<62 else 1-(f-62)/12),R*(1 if f<62 else 1-(f-62)/12),a*math.exp(-j*.12)+.05*sin(j*.5)*(j<20),f)
            pica(im,x,cy-R,j,(56,60,76)[i],(FF,FDO,FF)[i],i,11)
            if j<20:corona(im,x,cy,(36,38,50)[i],j,FF,.26,.85,i,20)
            astillas(im,x,cy-R,j,(12,12,18)[i],(6,6,7.4)[i],i+5);rocio(im,x,cy-R,j,(10,10,16)[i],(5.6,5.8,7)[i],i+9,26,(4,8),1.7,.2,6)
            for z in range(2):
                t=j-z*3
                if 0<=t<11:m=abs(np.hypot(X-x,(Y-cy)/.28)-(16+8*t))<5*(1-t/11)+.5;im[grow(m)]=HI[1];im[m]=WH if t<5 else HI[3]
    if 40<=f:arbol()
    if 27<=f<37:   # hachazos al tronco del pino
        for z,t0 in enumerate((27,31)):
            j=f-t0
            if 0<=j<8:tajo(im,('arc',58,cy-22,30,-1.2+z*.5,2.0+z*.3,.7),j,10,HI,18,z+3,.3,1.2,2,6,8);astillas(im,44,cy-16,j,8,4.6,z+60)
    j=f-46
    if j>=0:
        x=158;yy=cy-28
        pica(im,x,yy,j,140,FDO,9,14)
        if 1<=j<22:impacto(im,x,yy,60,j+1,FF,3,22)
        if j<26:corona(im,x,cy,104,j,FF,.22,.8,6,26)
        q=random.Random(12)
        for i in range(56):   # agujas de pino
            a=-pi/2+q.uniform(-1.5,1.5);v=q.uniform(3,9);d=v*j*(1-j*.02);px_,py_=x+q.uniform(-60,60)+cos(a)*d,yy+sin(a)*d+.2*j*j;l=q.uniform(4,8)*(1-j/26)
            if j<24 and l>1:pinta(im,line((px_,py_),(px_+cos(a+j*.2)*l,py_+sin(a+j*.2)*l),1.1),VD[2] if i%3 else VD[3],VD[0])
        for i in range(12):
            q2=random.Random(i+40);a=-pi/2+q2.uniform(-1.3,1.3);v=q2.uniform(6,10);R=q2.uniform(5,9)*(1-j/30)
            if R>2.4:esfera(im,x+q2.uniform(-50,50)+cos(a)*v*j,yy+sin(a)*v*j+.34*j*j,R,j*.4+i,(RJ,OO,AZ,RSA)[i%4],i%4,1)
        rocio(im,x,yy,j,34,8.6,33,30,(4,10),1.7,.2,24);astillas(im,x,yy,j,20,7.6,81);chispas(im,x,yy,j,20,7,OO,31,22,.2,pi,(6,13),0,16)
        for q_ in range(3):
            t=j-q_*3
            if 0<=t<14:m=abs(np.hypot(X-x,(Y-cy)/.28)-(26+12*t))<7*(1-t/14)+.6;im[grow(m)]=(HI[1],OO[1],HI[1])[q_];im[m]=WH if t<6 else (HI[3],OO[3],HI[3])[q_]
    if f>76:limpia(im,(f-76)/11)
    return im
FNS=dict(a=(bas,26),s=(hab,56),u=(uls,88))
if __name__=='__main__':corre('garra','navi',dict(a=10,s=10,u=10),dict(a=8,s=7,u=5))
