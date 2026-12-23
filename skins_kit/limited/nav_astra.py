"""efectos de Astra "Arbolito de Navidad". python3 nav_astra.py a|s|u|w
a = esfera con liston que gira (16 + 10) · s = la estrella del arbol cae del cielo (golpe en 13) · u = pino gigante que se prende y revienta (38, 44, 50, 56, 62, 68) · w = alas de nieve y oro"""
TAM=dict(a=(264,176),s=(176,176),u=(240,208),w=(200,150))
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fxbase.py')).read());exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'navfx.py')).read())
def bas(f):
    im=new();cx,cy=172,88
    if f<16:
        w=f*TAU/16
        for i,(A,ph,p,wd) in enumerate(((20,0,RJ,11),(16,2.2,VD,9),(22,4.1,OO,6))):   # listones que ondean
            S=[(cx-8-128*t,cy+A*(.3+.95*t)*sin(t*5.2-w+ph)) for t in np.linspace(0,1,130)];M=cinta_m(S,lambda t,wd=wd:wd*(1-t)**.75*(.75+.3*sin(t*9-w*2+ph))+.3,0,1,0);im[grow(M)]=p[0];im[M]=p[2];im[cinta_m([(x,y-wd*.25) for x,y in S],lambda t,wd=wd:wd*.36*(1-t)**.8,0,.85)&M]=p[3];im[cinta_m([(x,y+wd*.45*(1-(x-cx)/-136)) for x,y in S],lambda t,wd=wd:wd*.25*(1-t)**.8,0,.85)&M]=p[1]
        q=random.Random(4)
        for i in range(14):t=(f/16+q.random())%1;x=cx-16-120*t;y=cy+q.uniform(-30,30)*(1-.2*t);(copo(im,x,y,q.uniform(3,6)*(1-t*.6),i+f*.1,WH,NV[1]) if i%2 else estrella(im,x,y,q.uniform(5,10)*(1-t),WH,OO[2]))
        esfera(im,cx,cy,27,w+.3,RJ,2,1)
        for i in range(3):a=w+i*TAU/3;estrella(im,cx+cos(a)*34,cy+sin(a)*15,8,WH,OO[2]) if sin(a)>-.5 else None
        return im
    j=f-16
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,FR,5,22)
    pica(im,cx,cy,j,78,FR,2,12)
    q=random.Random(9)
    if j<9:   # pedazos de la esfera
        for i in range(13):a=i*TAU/13+q.uniform(-.2,.2);v=q.uniform(4,8.5);x,y=cx+cos(a)*(12+v*j*(1-j*.03)),cy+sin(a)*(12+v*j*(1-j*.03))+.35*j*j;s=q.uniform(5,9)*(1-j/11);b=a+j*q.uniform(-.5,.5);m=pm(P2(x,y,[(-1,-.3),(.1,-.9),(1,.1),(-.1,.8)],b,s));im[grow(m)]=RJ[0];im[m]=(RJ[2],WH,OO[2])[i%3]
    if j>=1:rocio(im,cx,cy,j*1.7,14,6,4,20,(4,8),pi,.12,10);chispas(im,cx,cy,j*1.8,12,5.4,OO,6,18,.25,pi,(6,12),0,14)
    if 1<=j<8:m=abs(np.hypot(X-cx,Y-cy)-(24+9.5*j))<3.4*(1-j/8)+.5;im[grow(m)]=OO[1];im[m]=WH
    if j>6:limpia(im,(j-6)/5)
    return im
def hab(f):   # la estrella del arbol cae y lo deja viendo estrellitas
    im=new();cx,cy=76,128;vi=1 if f<26 else cl(1-(f-26)/7)
    if f<13:   # marca en el piso: corona de pino que se cierra
        R=58-24*eo(f/12);r=np.hypot(X-cx,(Y-cy)/.30);a=np.arctan2((Y-cy)/.30,X-cx);m=abs(r-R)<4.5+1.5*np.sin(a*18);im[grow(m)]=VD[0];im[m]=VD[1];im[m&(Y<cy+(r-R)*.3)&(np.sin(a*18)>.2)]=VD[2]
        for i in range(10):an=i*TAU/10+f*.09;x,y=cx+cos(an)*R,cy+sin(an)*R*.30;c=LUZ[i%5];im[grow(cir(x,y,2.6))]=(30,24,40);im[cir(x,y,2.6)]=c;disc(im,x-1,y-1,0,WH)
    j=f-13;ys=-34+(cy-30+34)*cl(f/12.5)**1.9
    if f<13:   # estrella fugaz con cola
        for w_,c in((21,OO[1]),(15,OO[2]),(9,OO[3]),(4,WH)):m=cinta_m([(cx+(5*sin(t*7-f*.9))*t,ys-10-92*t) for t in np.linspace(0,1,80)],lambda t,w_=w_:w_*(1-t)**.8);im[m]=c
        q=random.Random(3)
        for i in range(12):t=(f*.11+q.random())%1;estrella(im,cx+q.uniform(-22,22)*(1-t*.4),ys-14-84*t,7*(1-t),WH,OO[2])
        est5(im,cx,ys,30,f*.34,OO)
    if 0<=j<20:   # columna de luz que se apaga
        wd=(30,34,30,27,24,22,20,18,16,14,12,10,8,6,5,4,3,2.4,1.8,1.2)[j];d=abs(X-cx);e=wd+3*(fbm(Y*.10-f*1.2,Y*0+3,2)-.5);in_=(Y<cy+4)
        for q_,c in((1,OO[1]),(.80,OO[2]),(.58,OO[3]),(.34,WH)):im[(d<e*q_)&in_&(_nb()<1.2-j*.045)]=c
    pica(im,cx,cy-20,j,90,FDO,5,12)
    if 0<=j<21:corona(im,cx,cy,46,j,FF,.28,1.0,3,22)
    if 0<=j<24:rocio(im,cx,cy-14,j,18,6.2,8,26,(4,9),1.8,.16);chispas(im,cx,cy-18,j,18,4.8,OO,8,24,.22,1.7,(6,12))
    if 1<=j<14:   # la estrella se clava y revienta en estrellas chicas
        for i in range(5):a=-pi/2+i*TAU/5+.1;v=7.5*j*(1-j*.026);est5(im,cx+cos(a)*(10+v),cy-26+sin(a)*(8+v*.8)+.3*j*j,12*(1-j/15),j*.5+i,OO)
    if f>=20:   # estrellitas mareadas
        k=min(1,(f-20)/4)*(1 if f<48 else cl(1-(f-48)/5));q=[]
        for i in range(5):a=i*TAU/5+f*.21;q.append((sin(a),cx+cos(a)*29,54+sin(a)*8,k,i))
        for z,x,y,k,i in sorted(q):s=(8.5+2*z)*k;(est5(im,x,y,s,f*.12+i,OO) if i%2==0 else copo(im,x,y,s,f*.1,WH,AZ[1])) if s>1.6 else None
    if f>48:limpia(im,(f-48)/7)
    return im
HT=(38,44,50,56,62)
def uls(f):   # pino gigante
    im=new();cx,cy=120,186;n=sum(f>=h for h in HT);g=eo(f/20)*(1+.04*sin(f*.9)*max(0,1-f/26));pu=max([0]+[1-(f-h)/5 for h in HT if 0<=f-h<5])
    if f<68:
        k=1. if f<62 else 1+.05*sin(f*2.6)
        # remolino de nieve y luces que jala
        for i in range(3):
            Q=[];b=f*.17+i*TAU/3
            for t in np.linspace(0,1,70):a=b+t*3.6;r=(112-84*t)*min(1,f/14);Q.append((cx+cos(a)*r,cy-8+sin(a)*r*.24-t*34))
            M=cinta_m(Q,lambda t:4.6*sin(pi*min(1,t+.06))+.4);im[grow(M)]=NV[0];im[M]=(NV[2],OO[2],NV[2])[i];im[cinta_m([(x,y-1.4) for x,y in Q],lambda t:1.7*sin(pi*t))&M]=WH
        q=random.Random(6)
        for i in range(30):   # copos que se van al pino
            t=(f*q.uniform(.016,.03)+q.random())%1;a0=q.random()*TAU;r=114*(1-t)**.8+16;an=a0+3*t**1.5;x,y=cx+cos(an)*r*min(1,f/10),cy-10+sin(an)*r*.26-60*t;(copo(im,x,y,4.4*(1-t*.5),t*6,WH,NV[1]) if i%3 else disc(im,x,y,1,OO[3]))
        pr=set(range(n)) if f>=38 else set();ba=(1+.05*pu)*k;pino(im,cx,cy,142*ba,122*ba,f,min(1.04,g),1,5,3,pr)
        if f>=12:   # serie de luces que lo rodea por enfrente
            gg=cl((f-12)/16)
            for i in range(4):u=i/4;y0=cy-26-30*i;w0=(54-13*i)*ba;Q=[(cx+w0*(1-2*t)*(1 if i%2 else -1),y0+7*sin(t*pi)+(3-6*t)) for t in np.linspace(0,1,40)];luces(im,Q,f,12,2.3,cl(gg*4-i),(14,60,38),i,1)
        ty=cy-142*ba*.98*min(1.04,g)-6
        if f>=16:s=eo((f-16)/6)*(22+7*pu+(1.4*(f-62) if f>=62 else 0));(rayos_o(im,cx,ty,s*1.0,s*(1.9+.5*pu),12,f*.06),est5(im,cx,ty,s,.10*sin(f*.3),OO))
        for i,h in enumerate(HT):   # cada golpe: avienta esferas de ese piso y un aro de luz
            j=f-h;yy=cy-30-26*i
            if 0<=j<9:rr=26+12*j;m=abs(np.hypot((X-cx)/1.25,(Y-yy)/.62)-rr)<3.4*(1-j/9)+.4;im[grow(m)]=(OO,RJ,VD,AZ,RSA)[i][1];im[m]=WH
            if 0<=j<15:
                for z in range(6):a=z*TAU/6+i*.5;v=8.2*j*(1-j*.022);R=8.4*(1-j/17);esfera(im,cx+cos(a)*(20+v),yy+sin(a)*(10+v*.62)+.24*j*j,R,j*.5+z,(RJ,OO,AZ,VD,RSA)[(i+z)%5],(z%3)+1,1)
                chispas(im,cx,yy,j,10,4.6,OO,i+20,16,.15,pi,(6,11),0,16)
            if 0<=j<3:estrella(im,cx,yy,(30,40,22)[j],WH,OO[2])
        if 62<=f:
            for i in range(16):a=i*TAU/16+.2;t=(f-62)/6;r0=104*(1-t)+12;r1=r0+34*(1-t)+5;pinta(im,line((cx+cos(a)*r0,cy-80+sin(a)*r0*.8),(cx+cos(a)*r1,cy-80+sin(a)*r1*.8),1.3),WH if i%2 else OO[3],OO[1])
        if f<4:estrella(im,cx,cy-8,(8,18,26,16)[f],WH,OO[2])
        return im
    j=f-68;cy=100   # revienta
    if j<14:rayos_o(im,cx,cy,8,(124,146,138,128,118,108,100,92,84,74,62,50,38,24)[j],18,.1+j*.02,1)
    if 1<=j<20:impacto(im,cx,cy,72,j+1,FDO,3,22)
    if j<16:   # el pino abierto en agujas
        q=random.Random(12)
        for i in range(60):a=q.random()*TAU;v=q.uniform(4,11);d=16+v*j*(1-j*.026);x,y=cx+cos(a)*d,cy+sin(a)*d*.9+.12*j*j;l=q.uniform(6,12)*(1-j/18);pinta(im,line((x,y),(x+cos(a+j*.1)*l,y+sin(a+j*.1)*l),1.2),VD[2] if i%3 else VD[3],VD[0])
    pica(im,cx,cy,j,132,FDO,9,14)
    for i in range(16):   # esferas que vuelan
        q=random.Random(i+40);a=i*TAU/16+q.uniform(-.2,.2);v=q.uniform(5.5,10);R=q.uniform(6,11)*(1-max(0,j-6)/16)
        if j<21 and R>2.4:d=20+v*j*(1-j*.022);esfera(im,cx+cos(a)*d,cy+sin(a)*d*.86+.2*j*j,R,j*.4+i,(RJ,OO,AZ,VD,RSA)[i%5],i%4,1)
    for q_,(s0,sq) in enumerate(((0,1.),(2,.36))):
        z=j-s0
        if 0<=z<15:rr=20+13*z*(1-z*.018);m=abs(np.hypot(X-cx,(Y-cy)/sq)-rr)<(6.5 if q_==0 else 9)*(1-z/15)+.6;im[grow(m)]=OO[1];im[m]=WH if z<5 else OO[3] if z<9 else OO[2]
    rocio(im,cx,cy,j,34,10,33,20,(4,10),pi,.12,20);chispas(im,cx,cy,j if j>1 else -1,30,7.2,OO,31,20,.18,pi,(6,14),0,18)
    if 1<=j<9:est5(im,cx,cy,34*(1-j/10)+6,j*.25,OO)
    if j>12:limpia(im,(j-12)/8)
    return im
def rayos_o(im,cx,cy,r0,r1,n,gi,gr=0):
    for i in range(n):
        a=gi+i*TAU/n;l=r0+(r1-r0)*(1 if i%2==0 else .66);w=(.13 if gr else .12)*(1 if i%2==0 else .7);P_=lambda aa,rr:(cx+cos(aa)*rr,cy+sin(aa)*rr);m=pm([P_(a-w,r0),P_(a,l),P_(a+w,r0)]);im[grow(m)]=OO[1];im[m]=OO[3] if i%2==0 else OO[2];im[pm([P_(a-w*.5,r0),P_(a,r0+(l-r0)*.65),P_(a+w*.35,r0)])]=WH if i%2==0 else OO[3]
ALN=[(22,92,58),(120,196,150),(232,248,238),(255,255,255),(255,214,110),(120,140,150)]
def alw(f):
    im=new();alas(im,100,92,66,f,ALN,74)
    if 9<f<62:
        q=random.Random(5)
        for i in range(9):s=1 if i%2 else -1;a,b=q.uniform(16,62),q.uniform(-34,18);z=(f*.09+i*.4)%1;(estrella(im,100+s*a,92+b,8*sin(z*pi),WH,OO[2]) if i%3 else esfera(im,100+s*a,92+b,3.4,0,(RJ,OO,AZ)[i%3],0,0))
    return im
FNS=dict(a=(bas,26),s=(hab,54),u=(uls,88),w=(alw,74))
if __name__=='__main__':corre('astra','navi',dict(a=9,s=10,u=10,w=10),dict(a=5,s=7,u=5,w=6),nombre=dict(w='px_alas_astra_navi'))
