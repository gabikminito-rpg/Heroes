"""efectos de Astra "Reina del sol". python3 astra_fx.py a|s|u|w
a = solecito con estela (16 + 10) · s = cae un rayo de sol (golpe en 13) · u = sol gigante que jala y revienta (38, 44, 50, 56, 62, 68) · w = alas de fuego"""
TAM=dict(a=(264,176),s=(176,176),u=(240,208),w=(200,150))
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fxbase.py')).read())
SO=[(150,38,16),(236,96,22),(255,176,40),(255,240,150),(255,96,72),(120,70,60)]
CO=[(122,16,40),(224,60,60),(255,140,70),(255,222,150),(255,236,170),(110,60,70)]
ALF=[(150,40,20),(244,110,30),(255,196,70),(255,252,220),(255,120,90),(120,80,60)]
def astro(im,cx,cy,R,f,cor=1.,p=SO,sd=0,cara=0,vel=1.):   # sol vivo: superficie que hierve y corona de fuego
    dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy)/R;a=np.arctan2(dy,dx);ca,sa=np.cos(a),np.sin(a)
    ll=fbm(ca*2.1+9,sa*2.1+9-f*.09*vel,sd)*.62+fbm(ca*4.6+20+f*.05*vel,sa*4.6+9-f*.15*vel,sd+3)*.38
    ex=1.06+cor*np.clip((ll-.30)*1.5,0,1)**1.1*(1+.25*np.sin(a*3+f*.35*vel));m=r<ex;im[grow(m)&~m]=p[0];im[m]=p[0];im[r<1.03+(ex-1.03)*.72]=p[1];im[r<1.02+(ex-1.02)*.42]=p[2]
    b=r<1;z=np.sqrt(np.clip(1-r*r,0,1))+.25;u,v=dx/R/z,dy/R/z;n=fbm(u*2.0+f*.045*vel+4,v*2.0+7+.35*np.sin(f*.06*vel),sd+6);n2=fbm(u*4.2-f*.06*vel,v*4.2+3,sd+8);q=n*.62+n2*.38
    im[b]=p[2];im[b&(q>.50)]=p[3];im[b&(q<.36)]=p[1];im[b&(q<.27)]=p[0];im[b&(r>.90)&(q<.60)]=p[2];im[b&(r<.52)&(q>.42)]=p[3];im[b&(r<.30)]=(255,250,214)
    if cara and R>12:   # carita de sol dormido, como de carta antigua
        k=R/20
        if cara==2:   # despierto y enojado
            for s in(-1,1):
                e=((X-cx-s*8*k)/(3.4*k))**2+((Y-cy+1*k)/(4.0*k))**2<1;im[grow(e)]=p[0];im[e]=(70,16,20);im[((X-cx-s*8*k+1.1*k)/(1.3*k))**2+((Y-cy+2.4*k)/(1.5*k))**2<1]=WH;M=cinta_m([(cx+s*(3.2+9*t)*k,cy-(6.2+3.4*t)*k) for t in np.linspace(0,1,20)],lambda t:1.2*k);im[M]=p[0]
            e=((X-cx)/(4.4*k))**2+((Y-cy-8.4*k)/(2.6*k))**2<1;im[grow(e)]=p[0];im[e]=(120,20,24);im[e&(Y<cy+7.2*k)]=WH;return
        for s in(-1,1):M=cinta_m([(cx+s*(5+7*t)*k,cy-3*k+4*k*sin(pi*t)) for t in np.linspace(0,1,20)],lambda t:.9*k+.2);im[M]=p[0]
        M=cinta_m([(cx+(-4+8*t)*k,cy+7*k+2.4*k*sin(pi*t)) for t in np.linspace(0,1,20)],lambda t:.8*k+.2);im[M]=p[0]
def rayos(im,cx,cy,r0,r1,n,gi,p=SO,w=.13,sq=1.,alt=.75,fr=1.):   # rayos de sol en cuña
    for i in range(n):
        a=gi+i*TAU/n;l=r0+(r1-r0)*(1 if i%2==0 else alt)*fr;P_=lambda aa,rr:(cx+cos(aa)*rr,cy+sin(aa)*rr*sq);ww=w*(1 if i%2==0 else .7);m=pm([P_(a-ww,r0),P_(a,l),P_(a+ww,r0)]);im[grow(m)]=p[0];im[m]=p[2] if i%2==0 else p[1];im[pm([P_(a-ww*.5,r0),P_(a,r0+(l-r0)*.7),P_(a+ww*.35,r0)])]=p[3] if i%2==0 else p[2]
def protu(im,cx,cy,R,a,h,j,T,p=SO,w=4.5):   # llamarada en arco que sale y regresa al sol
    if not 0<=j<T:return
    k=j/T;g=eo((j+1)/4);d=.36;b=[]
    for z in range(110):t=z/109;an=a-d+2*d*t;rr=R*(.90)+h*g*(1+.3*k)*sin(pi*t)**.8;b.append((cx+cos(an)*rr,cy+sin(an)*rr))
    i0=max(0,(k-.45)/.55);M=cinta_m(b,lambda t:w*(.45+.7*sin(pi*t))*(1-k*.75)+.4,i0*.9,min(1,(j+1)/3.5),max(0,k-.5)*1.3,int(a*10));im[grow(M)]=p[0];im[M]=p[1];im[cinta_m(b,lambda t:(w*(.45+.7*sin(pi*t))*(1-k*.75))*.62+.2,i0*.95,min(1,(j+1)/3.5))&M]=p[2];im[cinta_m(b,lambda t:(w*(.45+.7*sin(pi*t))*(1-k*.75))*.28,i0,min(1,(j+1)/3.5))&M]=WH
def bas(f):
    im=new();cx,cy=172,88
    if f<16:
        w=f*TAU/16
        for i,(A,ph,c,wd) in enumerate(((17,0,SO[1],11),(13,2.2,SO[2],8),(19,4.1,SO[4],6),(6,1.,SO[3],6))):   # listones de fuego
            S=[(cx-6-126*t,cy+A*(.35+.9*t)*sin(t*5.4-w*(1 if i<3 else 2)+ph)) for t in np.linspace(0,1,120)];M=cinta_m(S,lambda t,wd=wd:wd*(1-t)**.85*(.8+.35*sin(t*9-w*2+ph))+.3,0,1,0);im[grow(M)]=SO[0];im[M]=c;im[cinta_m(S,lambda t,wd=wd:wd*.45*(1-t)**.9,0,.8)&M]=SO[3] if i!=1 else WH
        q=random.Random(4)
        for i in range(12):t=(f/16+q.random())%1;x=cx-22-118*t;y=cy+q.uniform(-26,26)*(1-.3*t);estrella(im,x,y,q.uniform(5,9)*(1-t),WH if i%2 else SO[3],SO[1])
        rayos(im,cx,cy,22,43,12,w/6,SO,.15);astro(im,cx,cy,24,w*16/TAU/ .9*0+f*1.0,.0,SO,1,1);im[(np.hypot(X-cx,Y-cy)<25.4)&(np.hypot(X-cx,Y-cy)>=24)]=SO[0]
        return im
    j=f-16
    if j>=1:rayos(im,cx,cy,30+5*j,60+7*j,14,.2+j*.06,SO,.11*(1-j/12),1,.7)if j<7 else None
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,SO,5,22)
    pica(im,cx,cy,j,76,SO,2,12)
    if j>=1:chispas(im,cx,cy,j*1.8,18,5.2,SO,4,18,.25,pi,(6,12),0,14)
    if 1<=j<8:m=abs(np.hypot(X-cx,Y-cy)-(24+9.5*j))<3.4*(1-j/8)+.5;im[grow(m)]=SO[1];im[m]=WH
    if j>6:limpia(im,(j-6)/5)
    return im
def hab(f):   # se abre un sol en el cielo, marca el piso y cae el rayo
    im=new();cx,cy=76,128;g=eo((f+1)/7);sy=20
    vi=1 if f<26 else cl(1-(f-26)/7)
    if f<13:   # marca en el piso que se cierra
        R=58-26*eo(f/12);a=np.arctan2((Y-cy)/.30,X-cx);r=np.hypot(X-cx,(Y-cy)/.30);m=abs(r-R)<2.6;im[grow(m)]=SO[0];im[m]=SO[2];m2=m&(np.cos(a*8-f*.5)>.3);im[m2]=WH
        for i in range(8):an=i*TAU/8+f*.08;P_=[(cx+cos(an)*(R-4),cy+sin(an)*(R-4)*.30),(cx+cos(an-.13)*(R+9),cy+sin(an-.13)*(R+9)*.30),(cx+cos(an+.13)*(R+9),cy+sin(an+.13)*(R+9)*.30)];pinta(im,pm(P_),SO[1],SO[0])
        for x0 in(-1,1):   # haz fino que apunta
            if f>4:m=(abs(X-cx-x0*R*.55*(Y-sy)/(cy-sy))<.8)&(Y>sy)&(Y<cy)&((Y+f*3)%7<4);im[m]=SO[3]
    j=f-12
    if 0<=j<18:   # columna de luz
        k=j/18;wd=(27,33,29,26,24,23,22,21,20,18,16,14,11,8,6,4,2.5,1.4)[j];ru=3.2*(fbm(Y*.10-f*1.2,Y*0+3,2)-.5);e=wd+ru+6*np.clip((Y-cy+16)/16,0,1)**2;d=abs(X-cx);in_=(Y>sy-6)&(Y<cy+4-(d/np.maximum(e,1))**2*5*-1)
        for q,c in((1,SO[0]),(.94,SO[1]),(.76,SO[2]),(.56,SO[3]),(.36,WH)):im[(d<e*q)&in_]=c
        n=fbm(X*.22,Y*.05+f*.9,5);im[(d<e*.94)&(d>e*.5)&in_&(n>.62)]=SO[3];im[(d<e*.6)&in_&(n<.28)]=SO[2]
        for i in range(4):   # aros que bajan por el rayo
            y=sy+((i*28+f*13)%(cy-sy));m=(abs(np.hypot((X-cx)/1.,(Y-y)/.24)-(wd+9))<2.0)&((Y>y-1)|(d>wd));im[grow(m)]=SO[1];im[m]=WH
    if 13<=f<17:pica(im,cx,cy-20,f-13,86,SO,5,12)
    if 12<=f<34:corona(im,cx,cy,46,f-12,SO,.28,1.15,3,22)
    if 13<=f<36:   # sol grabado en el piso
        k=f-13;v2=1 if k<12 else cl(1-(k-12)/11);r=np.hypot(X-cx,(Y-cy)/.30);nn=_nb()<v2
        for R,wd in((40,2.6),(24,2.)):m=(abs(r-R*eo((k+2)/4))<wd)&nn;im[m]=SO[3] if v2>.6 else SO[2]
        a=np.arctan2((Y-cy)/.30,X-cx);m=(r>26)&(r<38)&(np.cos(a*10+f*.12)>.45)&nn;im[m]=SO[2]
    # sol del cielo
    if f<33:R=13*g*vi*(1.25 if 11<f<16 else 1);(rayos(im,cx,sy,R*1.05,R*2.1,12,f*.05,SO,.16),astro(im,cx,sy,R,f,.0,SO,1,1)) if R>3 else None
    if 13<=f:chispas(im,cx,cy-18,f-13,20,4.4,SO,8,24,.22,1.7,(5,11))
    if f>=20:   # soles mareados sobre la cabeza
        k=min(1,(f-20)/4)*(1 if f<48 else cl(1-(f-48)/5));q=[]
        for i in range(4):a=i*TAU/4+f*.21;q.append((sin(a),cx+cos(a)*27,56+sin(a)*7,k))
        for z,x,y,k in sorted(q):s=(5.2+1.3*z)*k;(rayos(im,x,y,s*.8,s*1.9,8,f*.1,SO,.3),pinta(im,cir(x,y,s),SO[2],SO[0]),im.__setitem__(cir(x-1,y-1,s*.55),SO[3])) if s>1.4 else None
    if f>48:limpia(im,(f-48)/7)
    return im
HT=(38,44,50,56,62)
def uls(f):   # sol gigante que jala y revienta en 68
    im=new();cx,cy=120,104;g=eo(f/16);pu=max([0]+[1-(f-h)/5 for h in HT if 0<=f-h<5]);n=sum(f>=h for h in HT)
    R=(30*g+2.6*n+2.4*sin(f*.35))*(1+.07*pu)
    if f>=62:R*=max(.10,1-((f-62)/5.2)**1.5) if f<68 else 0
    if f<68:
        # remolino de fuego que jala, atras del sol
        dx,dy=X-cx,(Y-cy)/.42;r=np.hypot(dx,dy)/(112*g+1);a=np.arctan2(dy,dx);l=np.log(np.maximum(r,.04));sx=a+l*1.9+f*.16;v=.52*(.5+.5*np.sin(sx*4))+.62*fbm(np.cos(sx)*2.2+9,np.sin(sx)*2.2+l*2.6+f*.12,3)-np.clip(r-.5,0,2)**1.2*1.15-.12;m=(r<1.05)
        if f>=60:v-=.0
        for q,c in((.12,SO[0]),(.27,(186,58,20)),(.42,SO[1]),(.58,SO[2]),(.74,SO[3])):im[m&(v>q)]=c
        q=random.Random(6)
        for i in range(26):   # brasas que caen hacia el sol
            t=(f*q.uniform(.018,.032)+q.random())%1;a0=q.random()*TAU;rr=112*g*(1-t)**.8+R*.7;an=a0+3.2*t**1.6;x,y=cx+cos(an)*rr,cy+sin(an)*rr*.42;x2,y2=cx+cos(an-.16)*(rr+7),cy+sin(an-.16)*(rr+7)*.42;im[line((x2,y2),(x,y),.9)]=SO[2];disc(im,x,y,1,WH if i%3==0 else SO[3])
        ra=max(0,1-(f-62)/5) if f>=62 else 1
        for i,h in enumerate(HT):   # llamaradas que asoman por detras
            for z in(0,1,2):protu(im,cx,cy,30+2.6*i,(i*1.35+z*TAU/3+.4),36,f-h-z*.6,15,SO if (i+z)%2 else CO,5.6)
        if R>5:rayos(im,cx,cy,R*1.05,R*1.05+(19+7*pu+3*sin(f*.5))*g*ra,16,f*.035,SO,.115,1,.62)
        if R>4:astro(im,cx,cy,R,f,.30*ra+.10*pu,SO,2,(2 if f>32 else 1) if R>20 else 0)
        for i,h in enumerate(HT):   # cada golpe: llamaradas y un aro
            j=f-h;R0=30+2.6*i
            if 0<=j<9:rr=R0+13+8.6*j;m=abs(np.hypot(X-cx,(Y-cy)/.96)-rr)<3.2*(1-j/9)+.4;im[grow(m)]=SO[1];im[m]=WH
            if 0<=j<18:chispas(im,cx,cy,j,11,4.6,SO,i+20,16,.15,pi,(6,11),0,R0+4)
        if 62<=f:   # todo se junta en un punto
            for i in range(14):a=i*TAU/14+.2;t=(f-62)/6;r0=100*(1-t)+10;r1=r0+34*(1-t)+5;pinta(im,line((cx+cos(a)*r0,cy+sin(a)*r0*.8),(cx+cos(a)*r1,cy+sin(a)*r1*.8),1.3),WH if i%2 else SO[3],SO[1])
            if f>=65:estrella(im,cx,cy,16+9*(f-65),WH,SO[2])
        if f<4:estrella(im,cx,cy,(6,14,20,14)[f],WH,SO[2])
        return im
    j=f-68   # supernova
    if j<14:rayos(im,cx,cy,8,(120,140,134,126,116,108,100,92,84,74,62,50,38,24)[j],18,.1+j*.02,SO,.13*(1-j/15),1,.72)
    if 1<=j<20:impacto(im,cx,cy,72,j+1,SO,3,22)
    if 2<=j<20:burbujas(im,cx,cy,46,j-2,[SO[0],SO[1],SO[2],SO[3],SO[4],SO[5]],7,19,13)
    pica(im,cx,cy,j,128,SO,9,14)
    for q,(s0,sq) in enumerate(((0,1.),(2,.36))):   # cascaron que se abre
        z=j-s0
        if 0<=z<15:rr=20+13*z*(1-z*.018);m=abs(np.hypot(X-cx,(Y-cy)/sq)-rr)<(6.5 if q==0 else 9)*(1-z/15)+.6;im[grow(m)]=SO[1];im[m]=WH if z<5 else SO[3] if z<9 else SO[2]
    chispas(im,cx,cy,j if j>1 else -1,40,7.2,SO,31,20,.18,pi,(6,14),0,18)
    if j>12:limpia(im,(j-12)/8)
    return im
def alw(f):im=new();alas(im,100,92,66,f,ALF,74);return im
FNS=dict(a=(bas,26),s=(hab,54),u=(uls,88),w=(alw,74))
if __name__=='__main__':corre('astra','sol',dict(a=9,s=10,u=10,w=10),dict(a=5,s=7,u=5,w=6),nombre=dict(w='px_alas_astra_sol'))
