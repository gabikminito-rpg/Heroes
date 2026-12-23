"""efectos de Bridget "Rosa escarlata". python3 brigid_fx.py a|s|u
a = estocada carmesí con rosa que se deshoja (24) · s = 3 estocadas con enredadera de espinas (golpes 2, 19, 34 a 20 fps) · u = 8 cortes en zigzag (5..26) y rosa gigante con la estocada final (45)"""
TAM=dict(a=(192,128),s=(208,168),u=(288,208))
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fxbase.py')).read())
RS=[(78,6,28),(168,16,46),(232,50,78),(255,146,166),(255,242,240)]      # carmesí
RP=[(120,16,54),(214,52,96),(255,120,150),(255,196,208),(255,252,250)]    # rosa clara
RO=[(110,40,16),(206,116,28),(255,190,62),(255,234,150),(255,255,240)]    # oro
RI=[(98,8,34),(196,26,56),(255,96,120),(255,232,226),(255,196,84),(70,40,56)]   # para impacto/corona
VE=[(14,34,24),(30,84,44),(58,138,62),(150,206,104)]
SA=[(110,4,24),(206,16,40),(255,90,96)]
rot=lambda p,q,a:(p*cos(a)-q*sin(a),p*sin(a)+q*cos(a))
def pet(im,x,y,s,a,vo=1.,c=RS):   # petalo suelto; vo = que tan de canto esta
    if s<1.2:disc(im,x,y,1 if s>.7 else 0,c[2]);return
    P_=lambda k,z=1.:pm([(x+rot(p*s*k*z,q*s*k*vo,a)[0],y+rot(p*s*k*z,q*s*k*vo,a)[1]) for p,q in((-1.15,0),(-.55,-.62),(.25,-.80),(.92,-.50),(.72,0),(.92,.50),(.25,.80),(-.55,.62))]);m=P_(1);im[grow(m)]=c[0];im[m]=c[2]
    if s>2.4:dx,dy=rot(X-x,Y-y,-a);im[m&(dy>.1*s*vo)]=c[1];im[m&(dy<-.28*s*vo)&(dx>-.3*s)]=c[3]
def lluvia(im,cx,cy,j,n,v,sd=0,T=30,s=(3,5.4),up=pi,r0=0.,g=.055,vi=.6,cs=(RS,RP,RS),fr=.16):   # petalos que estallan y caen meciendose
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1,1)*up;w=v*q.uniform(.4,1.1);t=j-q.uniform(0,2.5);z=q.uniform(*s);tt=T*q.uniform(.62,1);fa=q.uniform(0,TAU);gi=q.uniform(-.28,.28)
        if not 0<=t<tt:continue
        e=(1-math.exp(-t*fr))/fr;x,y=cx+cos(a)*(r0+w*e)+vi*t*.6+3.2*sin(t*.32+fa)*min(1,t/8),cy+sin(a)*(r0+w*e)+g*t*t;pet(im,x,y,z*(1 if t<tt*.7 else 1-(t/tt-.7)/.36),fa+gi*t,.35+.65*abs(cos(t*.24+fa)),cs[i%len(cs)])
def rosa(im,x,y,R,g=1.,a=0.,c=RS,hoj=1,sq=1.):   # rosa por capas; g = que tan abierta (0..1)
    if R*g<3:disc(im,x,y,max(1,int(R*g)),c[2]);return
    if hoj and g>.35:
        for i in range(5):
            b=a+i*TAU/5+.5;L=R*(1.06+.30*min(1,g))*1.0;m=pm([(x+cos(b+w)*L*r,y+sin(b+w)*L*r*sq) for w,r in((-.30,.62),(-.17,.88),(0,1.08),(.17,.88),(.30,.62))]);im[grow(m)]=VE[0];im[m]=VE[2];im[line((x+cos(b)*L*.6,y+sin(b)*L*.6*sq),(x+cos(b)*L*1.0,y+sin(b)*L*1.0*sq),max(.6,R*.02))]=VE[3]
    for n,d,p,o,cc in((6,.60,.47,0.,(0,1,2)),(5,.42,.42,.55,(1,2,3)),(4,.25,.33,.2,(1,2,3)),(3,.12,.22,.9,(1,2,3))):
        ab=min(1,g*1.25-(.18 if d>.5 else 0)) if d>.3 else min(1,.4+g);
        if ab<=.05:continue
        for i in range(n):
            b=a*(1.0 if d>.3 else 1.4)+o+i*TAU/n;px_,py_=x+cos(b)*d*R*ab,y+sin(b)*d*R*ab*sq;r=p*R*(.55+.45*ab);dd=np.hypot(X-px_,(Y-py_)/sq);wv=1+.05*np.sin(np.arctan2(Y-py_,X-px_)*5+i);m=dd<r*wv;im[grow(m)]=c[0];im[m]=c[cc[1]]
            u=((X-px_)*cos(b)+(Y-py_)/sq*sin(b))/r;im[m&(u<-.05)]=c[cc[0]];e=np.hypot(X-px_+cos(b)*r*.26,(Y-py_)/sq+sin(b)*r*.26);im[m&(e>r*.90*wv)&(u>.05)]=c[cc[2]]
            if R>26:im[m&(e>r*1.10*wv)&(u>.3)]=c[min(4,cc[2]+1)]
    r=R*.13;im[grow(cir(x,y,r))]=c[0];im[cir(x,y,r)]=c[1]
    if R>9:
        for t in np.linspace(0,1,int(26+R)):b=a*1.6+t*TAU*1.6;q=R*(.02+.15*t);disc(im,x+cos(b)*q,y+sin(b)*q*sq,1 if R>30 else 0,c[3])
def vid(im,P_,g=1.,w=3.2,sd=0,esp=9,ho=1,c=VE,vi=1.,filo=0.):   # enredadera con espinas que crece por el camino P_
    n=max(2,int(len(P_)*g));Q=P_[:n];M=cinta_m(Q,lambda t:w*(1-.55*max(0,t*g-.55)/.45)*(1 if t*g<.98 else .6));T_=np.zeros((H,W),bool);L_=np.zeros((H,W),bool);q=random.Random(sd);ac=0;k=0
    for i in range(3,n-2):
        ac+=math.hypot(Q[i][0]-Q[i-1][0],Q[i][1]-Q[i-1][1])
        if ac<esp:continue
        ac=0;k+=1;s_=1 if k%2 else -1;x,y=Q[i];a=math.atan2(Q[i+2][1]-Q[i-2][1],Q[i+2][0]-Q[i-2][0]);nx,ny=-sin(a)*s_,cos(a)*s_;l=w*(1.5+filo)+2.2;b=w*.72
        if ho and k%5==3:l=w*2.4+3;t=.7*s_;m=pm([(x,y),(x+cos(a+t-.5)*l*.7,y+sin(a+t-.5)*l*.7),(x+cos(a+t)*l*1.35,y+sin(a+t)*l*1.35),(x+cos(a+t+.5)*l*.7,y+sin(a+t+.5)*l*.7)]);L_|=m
        else:T_|=pm([(x-cos(a)*b,y-sin(a)*b),(x+nx*(w+l)+cos(a)*2.5,y+ny*(w+l)+sin(a)*2.5),(x+cos(a)*b,y+sin(a)*b)])
    v=_nb()<vi;A=(M|T_|L_)&v;im[grow(A)]=c[0];im[T_&v]=(255,214,170) if filo else c[3];im[L_&v]=c[2];im[M&v]=c[1];M2=cinta_m([(x-.4*w,y-.42*w) for x,y in Q],lambda t:w*.42);im[M2&M&v]=c[2] if w<4 else c[3]
    return Q[-1]
def gotas(im,cx,cy,j,n,v,sd=0,T=16,g=.42,di=0.,ab=.9):
    q=random.Random(sd)
    for i in range(n):
        a=di+q.uniform(-ab,ab);w=v*q.uniform(.35,1.1);t=j-q.uniform(0,1.5);tt=T*q.uniform(.6,1)
        if 0<=t<tt:x,y=cx+cos(a)*w*t,cy+sin(a)*w*t+g*t*t/2;r=q.choice((1,1,2,2,3))*(1-.6*t/tt);b=math.atan2(sin(a)*w+g*t,cos(a)*w);im[grow(cir(x,y,r))]=SA[0];im[line((x,y),(x-cos(b)*r*2.2,y-sin(b)*r*2.2),max(.5,r*.55))]=SA[1];im[cir(x,y,r)]=SA[1];im[cir(x-.6,y-.6,r*.4)]=SA[2]
def bas(f):   # 192x128, centro 112,64
    im=new();cx,cy=112,64
    if 2<=f<17:
        g=min(1,(f-1)/4);s=1 if f<11 else 1-(f-11)/9;rosa(im,cx+2,cy,30*s,g,f*.07,RS,1 if f<12 else 0)
    if f<13:punta(im,(8,cy+9),(cx+44,cy-3),f,13,RS,25,3)
    pica(im,cx+4,cy,f-1,50,RI,5,9)
    for i in range(3):
        j=f-1-i*2;r=12+6.5*j
        if 0<=j<9:m=(abs(np.hypot((X-cx-10-9*i)/.42,Y-cy+1)-r)<1.7*(1-j/9)+.4);im[m&(X>cx+10+9*i-r*.12)]=(RS[3],WH,RO[2])[i]
    lluvia(im,cx+4,cy,f-2,22,5.6,7,22,(3,5.6),pi,8,.06)
    gotas(im,cx+16,cy,f-2,9,4.6,3,13,.4,-.35,.8)
    if f>17:limpia(im,(f-17)/7)
    return im
def aro(cx,cy,rx,ry,a0,vu,inc=0.,n=90):   # vuelta alrededor del cuerpo
    o=[]
    for i in range(n):t=i/(n-1);a=a0+vu*TAU*t;o.append((cx+cos(a)*rx,cy+inc*(t-.5)+sin(a)*ry))
    return o
def hab(f):   # 208x168, centro 112,92
    im=new();cx,cy=112,92;ap=1-.16*eo(cl((f-33)/3))*(1 if f<56 else 1);vi=1 if f<54 else cl(1-(f-54)/9)
    A=[aro(cx,cy+30,40*ap,11,2.2,1.15,-10),aro(cx,cy+2,38*ap,11,-2.4,-1.15,-9),aro(cx,cy-26,33*ap,9,2.6,1.1,-8)];t0=(3,20,33);fr=lambda P_:[p for p in P_]
    if f<64:
        for i in range(3):   # parte de atras
            g=cl((f-t0[i])/(9,8,4)[i])
            if g>0 and vi>0:Q=A[i];vid(im,[(x,y) for x,y in Q],g,3.4+.8*(f>=34),i+3,8,1,VE,vi,.9 if 33<=f<42 else 0)
    # raices que salen del piso
    for i,dx in enumerate((-46,48,-20,30)):
        g=cl((f-2-i*1.5)/8)
        if g>0 and vi>0 and f<64:P_=[(cx+dx+(8*sin(t*5+i)-dx*.42*t),cy+58-(62+8*i)*t) for t in np.linspace(0,1,60)];vid(im,P_,g,2.6,i+11,8,1,VE,vi)
    # estocadas
    for t,a,b,w,sd in((1,(2,cy+40),(cx+46,cy-14),25,3),(18,(2,cy-46),(cx+46,cy+14),25,8),(32,(-6,cy+2),(cx+76,cy-2),40,21)):
        j=f-t
        if 0<=j<(14 if w<30 else 20):punta(im,a,b,j,14 if w<30 else 20,RS if w<30 else RP if j%2==0 and j<4 else RS,w,sd)
    for k,(t,R,x,y) in enumerate(((2,48,cx+4,cy+6),(19,48,cx+4,cy-2),(34,78,cx+4,cy))):
        j=f-t;pica(im,x,y,j,R,RI,k+3,9+k*2)
        if j>=0:gotas(im,x+10,y,j,(9,10,22)[k],(4.6,4.8,6.6)[k],k+4,(15,15,20)[k],.42,-.4,(.9,.9,1.7)[k]);lluvia(im,x,y,j,(8,9,30)[k],(4.4,4.6,7.2)[k],k+9,(18,18,30)[k],(2.6,4.6) if k<2 else (3,6.4),pi,6,.05)
        if 1<=j<9:r=(12+5*j)*(1+.4*(k==2));m=abs(np.hypot(X-x,(Y-y))-r)<2.6*(1-j/9)+.4;im[grow(m)]=RS[1];im[m]=RP[3]
    # botones que se abren en cada vuelta y la rosa grande del remate
    for t,x,y,R in((8,cx-30,cy+36,9),(12,cx+34,cy+26,8),(25,cx+31,cy-4,9),(28,cx-32,cy+8,8)):
        if t<=f<56:rosa(im,x,y,R,min(1,(f-t+1)/5),.1*f if f<t+6 else .1*(t+6),RP if R==8 else RS,1)
        elif 56<=f:lluvia(im,x,y,f-56,3,2.2,int(x),12,(2,3.6),pi,3,.05)
    if 35<=f<58:s=min(1,(f-34)/5);rosa(im,cx,cy,34*(1+.10*sin((f-35)*.5)*(f<42)),s,(f-35)*.03,RS,1)
    if f>=58:lluvia(im,cx,cy,f-58,20,4.6,41,14,(3,5.6),pi,12,.06)
    if f>62:limpia(im,(f-62)/9)
    return im
CO=[(5,30,22,250,60),(8,262,44,26,92),(11,20,120,262,30),(14,268,18,34,150),(17,24,168,266,96),(20,262,150,20,66),(23,40,24,250,176),(26,16,184,272,178)]
def uls(f):   # 288x208, centro 144,104
    im=new();cx,cy=144,104
    # enredadera del ruedo
    vi=1 if f<72 else cl(1-(f-72)/10)
    if 6<=f<82:
        g=cl((f-6)/24)
        for i in range(2):P_=aro(cx,cy+66,128,26,.6+i*pi,(.56),0,150);vid(im,P_,g,4.2,i+2,11,1,VE,vi)
        for i in range(8):
            a=.6+i*TAU/8+.2;t=12+i*2.2
            if f>=t and vi>.3:rosa(im,cx+cos(a)*128,cy+66+sin(a)*26,(10,8)[i%2],min(1,(f-t)/6),0,(RS,RP)[i%2],1)
    # ocho cortes que crecen
    for i,(t,x0,y0,x1,y1) in enumerate(CO):
        j=f-t+1
        if 0<=j<20:tajo(im,('line',x0,y0,x1,y1),j,20,(RS,RP,RS,RO)[i%4],(28,24,30,20)[i%4],i+3,.28,1.6,3,8,12)
        j=f-t
        if 0<=j<3:mx,my=(x0+x1)/2,(y0+y1)/2;estrella(im,x1,y1,(12,18,10)[j],WH,RS[2])
        if j>=0:lluvia(im,x0+(x1-x0)*.7,y0+(y1-y0)*.7,j,7,4.2,i+20,20,(2.6,5),pi,4,.05);gotas(im,cx+(-40,30,0,50,-20,10,-50,20)[i],cy+(-30,-20,0,-10,20,10,30,30)[i],j,5,4.2,i+50,13,.4,0 if i%2 else pi,.9)
    # marcas finas que se quedan y se encienden
    if 28<=f<46:
        for i,(t,x0,y0,x1,y1) in enumerate(CO):
            m=line((x0,y0),(x1,y1),.9+.5*((f+i)%4==0));im[grow(m)&(NOI<.75)]=RS[0];im[m&((X+Y*2+f*9+i*13)%23<17)]=(RS[3],WH,RP[2],RO[3])[(i+f//2)%4]
            u=((f-28)/18+i*.13)%1;estrella(im,x0+(x1-x0)*u,y0+(y1-y0)*u,9,WH,RS[2])
    # petalos que se juntan antes del remate
    if 30<=f<45:
        q=random.Random(8)
        for i in range(46):
            t=cl((f-30-q.uniform(0,4))/(10));a=q.random()*TAU+t*1.8;r=(150+q.uniform(-20,30))*(1-t**1.7)+6
            if 0<t<1:pet(im,cx+cos(a)*r,cy+sin(a)*r*.72,q.uniform(3,5.6),a+t*6,.35+.65*abs(cos(f*.3+i)),(RS,RP)[i%2])
        g=cl((f-34)/10);rosa(im,cx,cy,16+18*g+2*sin(f*1.8),.35+.2*g,-f*.10,RS,0)
        for i in range(3):r=60-(f*4+i*20)%60;m=abs(np.hypot(X-cx,(Y-cy)/.8)-r-16)<1.3;im[m]=RP[3]
    j=f-45
    if j>=0:
        # rosa gigante
        if j<34:
            g=min(1,.42+(j+1)/8);R=90*(.55+.45*eo((j+1)/6))*(1+.05*sin(j*.8)*(j<10))*(1 if j<24 else 1-(j-24)/22);rosa(im,cx,cy,R,g,j*.028,RS,1,.92)
            if 3<=j<26:
                for i in range(7):a=i*TAU/7+j*.05;r=R*(.5+.4*((i*3)%5)/5);estrella(im,cx+cos(a)*r,cy+sin(a)*r*.9,5+4*sin(j*.7+i*2),WH,RP[2])
        if j<26:tajo(im,('line',-14,cy+72,302,cy-72),j,26,RP if j<3 else RS,64,77,.18,2,3,34,40,.06)
        if 2<=j<24:tajo(im,('line',26,cy-84,262,cy+84),j-2,22,RO,30,31,.22,1.8,3,14,20,.06)
        pica(im,cx,cy,j,150,RI,6,13)
        if 1<=j<14:
            for sq,v0 in((.42,11),(.9,9)):rr=34+v0*j;m=abs(np.hypot(X-cx,(Y-cy-(30 if sq<.5 else 0))/sq)-rr)<4.8*(1-j/14)+.5;im[grow(m)]=RS[1];im[m]=WH if j<4 else RP[3]
        if j<22:corona(im,cx,cy+70,112,j,RI,.24,.55,9,22)
        lluvia(im,cx,cy,j-1,64,17,60,40,(3.4,7.6),pi,26,.04,fr=.12);gotas(im,cx,cy,j-1,26,7.6,71,20,.42,-pi/2,2.2)
        if j>=22:lluvia(im,cx,cy,j-22,46,8,90,22,(3.4,7.4),pi,30,.05,fr=.11)
    if f>78:limpia(im,(f-78)/12)
    return im
FNS=dict(a=(bas,24),s=(hab,71),u=(uls,90))
if __name__=='__main__':corre('brigid','rosa',dict(a=8,s=10,u=10),dict(a=6,s=6,u=4))
