exec(open('./urlib.py').read())
import sys
# ---------- THORDIS
FC=(132,84,50)
def th_h(im,f,S,cx,cy):
    fist(im,cx-10,cy,14,0)
    for z in range(3):b=z*2.1+f*.9;zap(im,(cx-10+cos(b)*12,cy+sin(b)*12),(cx-10+cos(b+.8)*24,cy+sin(b+.8)*22),f*3+z,5)
def th_t(im,f,S,cx,cy):
    for y in(-7,0,7):zap(im,(cx-24,cy+y*.7),(cx-66,cy+y*1.6),f*2+y,5)
def th_s(im,f,S):   # puño de trueno gigante de frente
    j=f-7
    if j<0:
        k=f/7;fist(im,-10+66*k*k,70,34,0);
        for z in range(4):zap(im,(-6+50*k,54+z*11),(-40+50*k,50+z*13),f+z*3,6)
    elif j<16:
        if j<9:fist(im,58-j*1.5,70,36*(1-j*.02),0)
        for z in range(6):
            b=z*TAU/6+.4
            if j<11:zap(im,(88,70),(88+cos(b)*(20+6*j),70+sin(b)*(18+5*j)),j//2*5+z,9,ELEC,j<3)
    if j>=0:
        hit(im,88,70,j,ELEC,2);
        if j==0:S.p.add(34,88,70,8,2,(10,22),'px',ELEC)
        if 6<=j<28:
            for z in range(4):a=z*TAU/4+j*.3;star5(im,88+30*cos(a),22+8*sin(a),6 if sin(a)>0 else 4,a,GOLD)
def th_u(im,f,S):   # cadena de rayos con martillo
    P=[(40,112),(92,52),(144,116),(190,60)];g=1-cl((f-62)/8)
    k=cl((f-2)/8);hy=-30+66*k*k
    if f<16:   # martillo cae
        x,y=112,hy;poly3(im,[(-1,-.55),(1,-.55),(1.12,-.35),(1.12,.35),(1,.55),(-1,.55),(-1.12,.35),(-1.12,-.35)],STEEL,3,0,25,x,y);im[path([(x-14,y),(x,y-7),(x+14,y),(x,y+7),(x-14,y)],1)]=ELEC[3];m=(abs(X-x)<4)&(Y<y-14)&(Y>y-60);sh3(im,m,WOOD,1)
    hit(im,112,44,f-10,ELEC,2)
    for i,h in enumerate((14,17,20,23)):   # orbes encadenados
        if f>=h and g>.05:
            x,y=P[i];a=(112,40) if i==0 else P[i-1];n=1 if any(0<=f-q<5 for q in(26,38,50)) else 0
            zap(im,a,(x,y),f//2*3+i,13 if n else 7,ELEC,n)
            R=(11+2*sin(f*.9+i)+4*n)*g;swirl(im,x,y,R,f*.4,ELEC,1,3,4)
            for z in range(3):b=z*2.1+f*.5+i;zap(im,(x,y),(x+cos(b)*22*g,y+sin(b)*22*g),f+z+i*7,6)
    for q,h in enumerate((26,38,50)):
        for i,(x,y) in enumerate(P):
            hit(im,x,y,f-h,ELEC,1.2 if q<2 else 1.9)
            if f==h:S.p.add(9 if q<2 else 18,x,y,6,3,(8,18),'px',ELEC)
        if 0<=f-h<4:
            for i,(x,y) in enumerate(P):zap(im,(x+q*6-6,0),(x,y),h+i+f//2,14,ELEC,1)
# ---------- ZENOBIA
def ze_h(im,f,S,cx,cy):
    pts=[(-44,-3),(-24,-8),(-26,-1),(-8,-8),(-11,0),(9,0),(-14,8),(-12,2),(-30,8),(-27,2)];m=pm([(cx+x,cy+y) for x,y in pts]);im[grow(grow(m))]=GOLD[1];im[grow(m)]=GOLD[3];im[m]=WH
def balanza(im,x,y,s,a,g=1):
    p=GOLD;m=path([(x,y-s*.9),(x,y+s*1.0)],s*.06+.6);sh3(im,m,p,1);poly3(im,[(-.5,1.12),(.5,1.12),(.34,.95),(-.34,.95)],p,1,0,s,x,y);poly3(im,[(-.12,-.9),(0,-1.25),(.12,-.9)],p,1,0,s,x,y)
    A=(x-cos(a)*s*1.05,y-s*.78-sin(a)*s*1.05);B=(x+cos(a)*s*1.05,y-s*.78+sin(a)*s*1.05);sh3(im,path([A,(x,y-s*.88),B],s*.055+.6),p,1)
    for q in(A,B):
        for d in(-1,1):im[line(q,(q[0]+d*s*.42,q[1]+s*.72),.6)]=p[4]
        m=(np.hypot(X-q[0],(Y-q[1]-s*.72)/.6)<s*.48)&(Y>q[1]+s*.72);sh3(im,m,p,1)
    im[cir(x,y-s*.86,s*.12+1)]=WH;return A,B
def gavel(im,x,y,s,a):
    poly3(im,[(-.1,.2),(.1,.2),(.12,1.7),(-.12,1.7)],WOOD,1,a,s,x,y);poly3(im,[(-.85,-.42),(.85,-.42),(.85,.42),(-.85,.42)],WOOD,2,a,s,x,y)
    for d in(-1,1):poly3(im,[(d*.62,-.5),(d*.92,-.5),(d*.92,.5),(d*.62,.5)],GOLD,1,a,s,x,y)
def ze_s(im,f,S):   # mazo del juez
    j=f-14;a=-.62+(1.12*cl((f-8)/6)**2 if f>=8 else -.12*sin(f*.4));
    if f<30:
        px,py=44,104;gavel(im,px+sin(a+.0)*58*1,py-cos(a)*58+(0 if j<0 else 0),27*eo(f/5),a)
    if j>=0:
        hit(im,78,70,j,GOLD,2.1);cracks(im,78,124,j+1 if j<18 else 0,GOLD[3],GOLD,5) if j<18 else 0
        if j==0:S.p.add(34,78,74,7,3,(10,22),'px',GOLD)
        if j<9:beam(im,78,16*(1-j/9),0,124,f,GOLD)
def ze_u(im,f,S):   # veredicto
    g=eo(f/10)*(1-cl((f-70)/7));HT=[28,36,44,52,62];a=.22*sin(f*.16)*(1-cl((f-20)/8))+.3*eo((f-22)/6)
    for i,h in enumerate(HT):
        x=(36,186,74,150,112)[i];j=f-h;z=1 if i<4 else 2.2
        if 0<=j<8:
            if i==4:beam(im,x,32*(1-j/8)**.6,0,146,f,GOLD)
            zap(im,(x+10,0),(x,142),h+j//2,18,GOLD,j<3 or i==4)
        hit(im,x,140,j,GOLD,1.35*z,.34)
        if j==0:S.p.add(int(12*z*z),x,138,5*z**.5,5,(9,20),'px',GOLD,5)
    if g>.05:
        A,B=balanza(im,112,84-6*(1-g),54*g,a)
        q=(B[0],B[1]+32*g);skull(im,q[0],q[1]-2,9*g,RED);heart(im,A[0],A[1]+30*g,7*g,PINK)
        for d in(-1,1):   # alitas
            for z in range(4):poly3(im,[(0,-.12),(d*1,-.55+z*.26),(d*.7,-.2+z*.26),(0,.14)],GOLD,1,0,34*g*(1-z*.13),112+d*6,30)
        if f%5<3:glint(im,112,30,16*g,(GOLD[1],GOLD[4]))
# ---------- CIPRIA
ROSE=[(90,10,40),(170,24,70),(230,60,104),(255,130,160),(255,206,220),WH]
def rose(im,x,y,s,a,p=ROSE,op=1):
    for r_,n,q in((1,6,1),(.68,5,2),(.4,4,3)):
        for i in range(n):b=a+i*TAU/n+r_*2;petal(im,x+cos(b)*s*.52*r_*op,y+sin(b)*s*.52*r_*op,s*.62*r_+.5,b+pi/2,[p[0],p[max(1,q-1)],p[q],p[min(4,q+1)],p[4],WH])
    im[cir(x,y,s*.14+.4)]=p[1]
def ci_h(im,f,S,cx,cy):
    im[grow(line((cx-40,cy),(cx-10,cy),1.2))]=GOLD[1];im[line((cx-40,cy),(cx-10,cy),1.2)]=GOLD[4];heart(im,cx-5,cy,10,ROSE);
    for i in range(3):poly3(im,[(0,0),(-6,-5),(-10,-5),(-5,0),(-10,5),(-6,5)],ROSE,1,0,1,cx-32-i*4,cy)
def ci_t(im,f,S,cx,cy):
    for i in range(8):k=(f*.085+i/8)%1;petal(im,cx-20-46*k,cy+13*sin(i*2.4+k*5),5*(1-.5*k),i+f*.5,ROSE,max(.35,abs(cos(f*.35+i))))
def ci_s(im,f,S):   # rosa abre sobre cada aliada
    g=1-cl((f-40)/8);k=eo(f/10);rose(im,48,24+2*sin(f*.2),19*k*g,f*.03,ROSE,.4+.6*eo((f-4)/10));aura(im,g*eo(f/8),ROSE,f=f)
    rain(im,f,8,lambda im,x,y,s,i:petal(im,x,y,5.4*s+.5,y*.1+i,ROSE,max(.35,abs(cos(y*.12+i)))) if i%3 else heart(im,x,y,4.4*s+.6),16)
def ci_u(im,f,S):   # concha de Afrodita con corazon gigante
    cx=112;g=eo(f/8)*(1-cl((f-74)/8));op=eo((f-12)/12)
    if g<.03:return
    SH=[(130,60,90),(214,120,150),(250,176,190),(255,214,214),(255,240,236),WH]
    def valva(y,s,fl):
        m=np.zeros((H,W),bool)
        for i in range(7):b=-pi/2+(i-3)*.38;m|=pm([(cx,y),(cx+cos(b-.2)*s,y+fl*sin(b-.2)*s*.9),(cx+cos(b)*s*1.09,y+fl*sin(b)*s*.98),(cx+cos(b+.2)*s,y+fl*sin(b+.2)*s*.9)])
        sh3(im,m,SH,3)
        for i in range(7):b=-pi/2+(i-3)*.38+.19;im[line((cx,y),(cx+cos(b)*s*.95,y+fl*sin(b)*s*.86),.9)&m]=SH[1]
    valva(138,86*g*(.28+.72*op),1)
    if op>.2:
        for i in range(12):
            b=f*.02+i*TAU/12;L=(66+8*sin(f*.3+i))*op*g;m=pm([(cx,78),(cx+cos(b-.08)*L,78+sin(b-.08)*L),(cx+cos(b+.08)*L,78+sin(b+.08)*L)]);im[m&(BAY<.6)]=GOLD[4]
        s=34*op*g*(1+.07*sin(f*.5));heart(im,cx,80,s,ROSE);m=(np.hypot((X-cx)/s+.52,(Y-80)/s+.42)<.26);im[m]=ROSE[3];m=(np.hypot((X-cx)/s+.56,(Y-80)/s+.46)<.12);im[m]=WH
        for d in(-1,1):
            for z in range(3):poly3(im,[(0,-.1),(d*1,-.6+z*.3),(d*.72,-.18+z*.3),(0,.18)],[(130,120,150),(196,190,214),(236,232,246),WH,WH,WH],1,0,42*op*g*(1-z*.16),cx+d*s*.72,74)
    m=(np.hypot(X-cx,(Y-141)/.3)<62*g);sh3(im,m,SH,3)
    for i,x in enumerate((-74,-52,54,76,-34,36)):
        k=eo((f-8-i*2)/7)*(1-cl((f-72)/8))
        if k>.1:leaf(im,cx+x+9,143,9*k,1.2);rose(im,cx+x,140+(i%2)*5,(13 if i<4 else 9)*k,i,ROSE)
    if 14<f<66:
        S.p.add(1,cx+(f*37%180)-90,20,1.5,-1.2,(26,40),'pet',ROSE,10,6,.03,(4,6.5))
        if f%4==0:S.p.add(1,cx,84,3.4,2.6,(20,30),'ht',PINK,30,8,.02,(3.4,6))
    hit(im,cx,80,f-24,ROSE,2.4,1,10)
# ---------- APOLONIA
def ap_h(im,f,S,cx,cy):
    m=pm([(cx+7,cy),(cx-6,cy-7),(cx-2,cy),(cx-6,cy+7)]);sh3(im,m,SUN,1);im[grow(line((cx-40,cy),(cx-3,cy),1.4))]=SUN[1];im[line((cx-40,cy),(cx-3,cy),1.4)]=SUN[4];sun(im,cx-22,cy,7,f*.4,SUN,0,8)
def ap_t(im,f,S,cx,cy):
    m=(X<cx-20)&(X>cx-66)&(abs(Y-cy)<8*np.clip((X-cx+66)/46,0,1)*(1+.25*np.sin(X*.5+f*2)));im[grow(m)]=FIREP[2];im[m]=FIREP[3];im[m&(abs(Y-cy)<3)]=FIREP[5]
def ap_s(im,f,S):   # rayo diagonal desde un sol
    x,y=72,80;g=eo(f/6)*(1-cl((f-30)/6));sun(im,116,20,11*g,f*.1,SUN)
    j=f-8
    if 0<=j<18:
        w=(5 if j<3 else 13*(1-(j-3)/15)**.6);d,k=seg((114,24),(x-6,122),1);m=d<w*(1+.12*np.sin(k*30-f*2));im[grow(m)]=SUN[1];im[m]=SUN[3];im[d<w*.62]=SUN[4];im[d<w*.34]=WH
    hit(im,x-4,112,j-2,SUN,1.8,.5);hit(im,x,y,j-3,SUN,1.4)
    if 2<=j<14:S.p.add(3,x-4,116,4,4,(8,18),'px',SUN,8)
    if j>=2:S.f.h[(abs(X-x+4)<16*(1-cl((j-10)/8)))&(Y>116)&(Y<124)&(j<14)]=1
    S.f.step(f,1.5);S.f.draw(im,FIREP)
def ap_u(im,f,S):   # mediodia: sol abrasador baja y estalla
    cx=112;k=cl((f-4)/30);j=f-52
    if j<0:
        R=(14+26*eo(f/26))*(1+.05*sin(f*.7));y=30+44*k*k;t=np.arctan2(Y-y,X-cx);r=np.hypot(X-cx,Y-y)
        e=R*(1.32+.16*np.sin(6*t+f*.35)+.12*np.sin(11*t-f*.5));im[grow(r<e)]=FIREP[0];im[r<e]=FIREP[1];e2=R*(1.18+.1*np.sin(7*t-f*.4)+.07*np.sin(13*t+f*.6));im[r<e2]=FIREP[2]
        m=r<R;v=.62+.22*np.sin(X*.22+f*.2+1.5*np.sin(Y*.17))+.2*np.sin(Y*.26-f*.17)-.28*(r/R)**3+.12;grad(im,m,np.clip(v,0,.999),FIREP[2:],.5)
        for i in range(3):   # llamaradas en arco
            b=i*2.1+f*.05;q=(f*.06+i*.33)%1;pts=[(cx+cos(b+z*.09)*(R+sin(pi*z/9)*22*sin(pi*q)),y+sin(b+z*.09)*(R+sin(pi*z/9)*22*sin(pi*q))) for z in range(10)];p=path(pts,2.4,1.4);im[grow(p)]=FIREP[1];im[p]=FIREP[4]
        for i,h in enumerate((20,30,40)):
            jj=f-h
            if 0<=jj<9:
                for d in((-1,1) if i%2 else(-1.7,1.7)):b=pi/2+d*.42;L=min(130,30+30*jj);s_,q=seg((cx+cos(b)*R,y+sin(b)*R),(cx+cos(b)*L,y+sin(b)*L),1);im[s_<7*(1-jj/9)+1]=SUN[2];im[s_<4*(1-jj/9)+.6]=WH
            hit(im,cx,140,jj-1,SUN,1.9,.3)
            if jj==2:S.f.h[(Y<148)&(Y>146-13*abs(np.sin(X*.13+h))*np.clip(1-abs(X-cx)/72,0,1))&(abs(X-cx)<66)]=1
    else:
        hit(im,cx,78,j,SUN,3.4,.85,12)
        if j<9:R=[44,66,82,90,92,86,72,50,24][j];r=np.hypot(X-cx,(Y-78)/.86);im[r<R*1.1]=SUN[2];im[r<R]=SUN[4];im[r<R*.8]=WH
        if j==0:S.p.add(60,cx,78,10,4,(14,28),'px',SUN,20,20);S.p.add(12,cx,78,8,4,(14,26),'rock',FIREP,20,20,sz=(3,6))
        if j<5:S.f.h[(Y<149)&(Y>146-30*abs(np.sin(X*.11+j))*np.clip(1.1-abs(X-cx)/100,0,1))&(abs(X-cx)<98)]=1
    S.f.step(f,1.1);S.f.draw(im,FIREP)
# ---------- ADAMA
ROCK=[(34,30,36),(76,72,80),(118,116,122),(164,164,164),(208,210,200),WH]
def rfist(im,x,y,s,a=0,moss=1):   # puno de piedra hacia arriba
    T=lambda q:tr(q,a,s,x,y)
    sh3(im,pm(T([(-.5,.2),(.5,.2),(.62,1.9),(-.62,1.9)])),ROCK,2);sh3(im,pm(T([(-.85,-.55),(-.6,-.85),(.7,-.85),(.9,-.5),(.85,.35),(.5,.6),(-.55,.6),(-.85,.3)])),ROCK,3)
    for v in(-.45,-.02,.42):im[path(T([(v,-.82),(v,-.2)]),max(.6,s*.04))]=ROCK[0]
    sh3(im,pm(T([(-.95,-.12),(.2,-.22),(.35,.05),(.2,.28),(-.8,.3)])),ROCK,2)
    if moss:
        for u,v,z in((-.5,-.8,.3),(.35,-.86,.26),(.7,-.45,.24),(-.7,.5,.26)):leaf(im,*T([(u,v)])[0],s*z,a+u*2,LEAF)
def ad_h(im,f,S,cx,cy):
    m=pm([(cx+4,cy-6),(cx+4,cy+7),(cx-3,cy+12),(cx-19,cy+11),(cx-23,cy+4),(cx-23,cy-5),(cx-18,cy-11),(cx-2,cy-11)]);sh3(im,m,ROCK,2)
    for v in(-5,1,7):im[line((cx-9,cy+v),(cx+3,cy+v),.7)]=ROCK[0]
    for i in range(3):leaf(im,cx-22+i*4,cy-11+i*10,6,i+2,LEAF)
def ad_t(im,f,S,cx,cy):
    for i in range(8):
        k=(f*.09+i/8)%1;x,y=cx-24-44*k,cy+13*sin(i*2.3+k*4)
        (leaf(im,x,y,5.4*(1-.4*k),i+f*.5) if i%2 else sh3(im,cir(x,y,3*(1-k)+1),ROCK,1))
def ad_s(im,f,S):   # raices que atrapan
    cx=72;o=1-cl((f-42)/8);cracks(im,cx,124,f if f<44 else 0,WOOD[3],WOOD,5) if f<44 else 0
    for i in range(7):
        d=(-1,1,-1,1,-1,1,1)[i];k=eo((f-3-i)/7)*o;x=cx+d*(16+11*(i//2))
        if k>.03:
            pts=[(x+d*(12*sin(z/14*pi)*(1-.4*cl((f-12)/5)))-(x-cx)*(z/14)**2*.95,126-z*(5.6-.5*(i//2))*k+0) for z in range(15)];m=path(pts,5.4-.6*(i//2),1.6);sh3(im,m,WOOD,1)
            for z in(4,8,11):leaf(im,pts[z][0]+d*5,pts[z][1],5.5*k,d*1.2,LEAF)
    hit(im,cx,84,f-12,LEAF,1.7)
    if f==12:S.p.add(18,cx,90,6,4,(10,22),'leaf',LEAF,14,16,.14,(3,5.5));S.p.add(8,cx,122,4,5,(10,18),'rock',ROCK,24,sz=(2,4))
def ad_u(im,f,S):   # punos gigantes de tierra
    o=cl((f-66)/9);cracks(im,112,148,f if f<68 else 0,LEAF[3],[WOOD[0]]*6,8) if f<68 else 0
    for i,(x,h,s) in enumerate(((52,12,19),(172,22,20),(112,34,31))):
        j=f-h;k=eo((j+1)/4)*(1-o)
        if j>=0 and k>.03:
            for d in(-1,1):   # raices junto al puno
                pts=[(x+d*(s*1.1+8*sin(z*.7)),150-z*s*.24*k) for z in range(12)];sh3(im,path(pts,s*.16,1),WOOD,1)
                for z in(4,8,11):leaf(im,pts[z][0]+d*4,pts[z][1],s*.24+2,d*1.1,LEAF)
            rfist(im,x+(2*sin(j*2) if j<6 else 0),150-s*2.5*k,s,(-.1,.1,0)[i])
        hit(im,x,140,j,LEAF,1.5 if i<2 else 2.4,.36)
        if j==0:S.p.add(14+i*8,x,144,6+i,8,(12,26),'rock',ROCK,s,sz=(2.5,5+i));S.p.add(10,x,130,5,3,(16,28),'leaf',LEAF,s,10,.1,(3,5.5))
    im[(Y>148)&(abs(X-112)<100*eo(f/8)*(1-o))&(NOI<.9)]=WOOD[1]
# ---------- SUSANOA: el hoyo negro dorado
def su_h(im,f,S,cx,cy):
    m,d,_=cres(cx-18,cy,27,14,-1.35,1.35,1,1.1);im[grow(grow(m))]=STORM[0];im[grow(m)]=STORM[1];im[m]=STORM[2];im[m&(d<.66)]=STORM[3];im[m&(d<.34)]=WH;zap(im,(cx-10,cy-24),(cx+2,cy+22),f,7,[STORM[0],STORM[2],STORM[2],STORM[4],WH,WH])
def su_t(im,f,S,cx,cy):
    for y in(-14,-4,7,15):zap(im,(cx-16,cy+y),(cx-60+abs(y),cy+y*1.1),f*3+y,4,[STORM[0],STORM[1],STORM[2],STORM[3],WH,WH])
def su_s(im,f,S):   # dos cortes relampago
    for i,h in enumerate((2,9)):
        j=f-h;a,b=(((8,24),(136,120)),((136,24),(8,120)))[i]
        tcorte(im,a,b,j,17,STP,30,i+4)
        if 0<=j<6:zap(im,a,b,i*9+j//2,13,[STORM[0],STORM[2],STORM[2],STORM[4],WH,WH],j<2)
        if j==0:S.p.add(16,72,72,7,2,(8,18),'px',STORM)
def su_u(im,f,S):
    cx,cy=112,80;g=eo(f/12)*(1-cl((f-54)/6)**2);tl=-.30
    if g>.04:
        U=(X-cx)*cos(tl)+(Y-cy)*sin(tl);V=-(X-cx)*sin(tl)+(Y-cy)*cos(tl);R=np.hypot(U,V/.4)/g;T=np.arctan2(V/.4,U);r=np.hypot(X-cx,Y-cy)/g;l=np.log(np.maximum(R,1));ph=f*.2
        GP=[(20,8,10),(70,28,10),(140,66,12),(214,120,24),(250,180,56),(255,226,120),(255,248,206),WH]
        I=.62*(.5+.5*np.cos(3*T+9*l-3*ph))**1.5+.28*(.5+.5*np.cos(5*T+15*l-5*ph))+.12*(.5+.5*np.cos(8*T-14*l-8*ph));fa=np.clip((92-R)/62,0,1);v=I*(.35+.9*fa)+.62*fa**2.2-.12;e=82+10*np.cos(3*T+9*l-3*ph);d=(R>25)&(R<e);gm=lambda m:grad(im,m,np.clip(v,0,.999),GP,.9)
        gm(d);im[r<27]=GP[4];im[r<25]=GP[6];im[(r<25)&(np.cos(np.arctan2(Y-cy,X-cx)-ph)>.5)]=WH;im[r<22.5]=GP[3];im[r<21]=(8,4,10);gm(d&(V>0))
        for i in range(40):
            k=(f*.035+i*.618)%1;a=i*2.4+6*k**1.5;q=(106-82*k**1.4)*g;u,w=q*cos(a),q*sin(a)*.4
            if not(w<0 and math.hypot(u,w)<27):disc(im,cx+u*cos(tl)-w*sin(tl),cy+u*sin(tl)+w*cos(tl),2 if i%3==0 else 1,GP[5] if k<.6 else WH)
    HT=[18,25,32,39,46,58];AN=[.5,-.7,1.5,.1,-1.2]
    for i,h in enumerate(HT[:5]):
        j=f-h;a=AN[i];d=(cos(a)*92,sin(a)*62)
        tcorte(im,(cx-d[0],cy-d[1]),(cx+d[0],cy+d[1]),j,17,STP,28,i+8)
        if 0<=j<5:b=a+1.3;zap(im,(cx+cos(b)*20,cy+sin(b)*18),(cx+cos(b)*92,cy+sin(b)*70),h+j//2,13,[STORM[0],STORM[2],STORM[2],STORM[4],WH,WH],j<2)
    j=f-58
    if j>=0:
        hit(im,cx,cy,j,GOLD,3,.7,12);hit(im,cx,cy,j-2,STORM,2.4,.8,12)
        if j<8:
            for z in range(7):b=z*TAU/7+.3;zap(im,(cx,cy),(cx+cos(b)*(40+12*j),cy+sin(b)*(30+8*j)),j//2*7+z,13,[STORM[0],STORM[2],STORM[2],STORM[4],WH,WH],j<3)
        if j==0:S.p.add(44,cx,cy,10,2,(12,26),'px',GOLD);S.p.add(30,cx,cy,9,2,(12,26),'px',STORM)
# ---------- DULCE (merengue)
CAN=[(110,30,80),(214,70,130),(255,130,176),(255,186,208),(255,228,236),WH]
MIN=[(20,80,76),(60,160,140),(130,220,190),(190,246,220),(230,255,244),WH]
def cake(im,x,y,s,p=CAN):   # rebanada
    poly3(im,[(-1,-.1),(1,-.35),(1,.55),(-1,.8)],[(120,70,40),(214,160,90),(246,206,136),(255,230,176),WH,WH],1,0,s,x,y);im[pm(tr([(-1,.3),(1,.05),(1,.17),(-1,.42)],0,s,x,y))]=p[2];poly3(im,[(-1,-.1),(1,-.35),(.1,-.72),(-.9,-.45)],CREAM,1,0,s,x,y);im[pm(tr([(-1,-.12),(1,-.37),(1,-.15),(-1,.1)],0,s,x,y))]=p[3];q=cir(x+s*.1,y-s*.72,s*.26);sh3(im,q,RED,1)
def candy(im,x,y,s,a,p=CAN):
    for d in(-1,1):poly3(im,[(d*.7,0),(d*1.5,-.55),(d*1.35,0),(d*1.5,.55)],p,1,a,s,x,y)
    m=cir(x,y,s*.78);sh3(im,m,p,1);im[m&(np.sin(((X-x)*cos(a+.7)+(Y-y)*sin(a+.7))*2.6/s*1.6)>.35)]=WH
def me2_h(im,f,S,cx,cy):candy(im,cx-8,cy,13,f*.4)
def me2_t(im,f,S,cx,cy):
    dots(im,f,cx-14,cy,CAN,8,46);ribs(im,f,cx-14,cy,(CAN[3],MIN[3]))
def me2_s(im,f,S):
    g=1-cl((f-40)/8);k=cl(f/9);y=26+3*sin(f*.2)-50*(1-k*(2-k));cake(im,48,y,20*g*(1+.12*sin(pi*cl((f-9)/6))));aura(im,g*eo(f/8),CAN,f=f)
    rain(im,f,9,lambda im,x,y,s,i:(candy(im,x,y,4.6*s+.6,y*.1+i,CAN if i%2 else MIN) if i%3 else plus(im,x,y,4.4*s+.5)),13)
def me2_u(im,f,S):   # pastel de fiesta gigante
    cx=112;o=cl((f-72)/8)
    T=[(140,66,24,2,CAN),(112,50,22,8,MIN),(87,34,20,14,CAN)]
    for i,(y,w,h,t0,p) in enumerate(T):
        k=cl((f-t0)/6);yy=y-90*(1-k*k)+(-abs(sin((f-t0-6)*.8))*5*max(0,1-(f-t0-6)/8) if f>t0+6 else 0)+40*o*o
        if f<t0:continue
        w=w*(1-.0*o);m=((abs(X-cx)<w)&(Y>yy-h)&(Y<yy))|(np.hypot(X-cx,(Y-yy)/.16)<w)|(np.hypot(X-cx,(Y-yy+h)/.16)<w);sh3(im,m,[p[0],p[1],p[2],p[3],p[4],WH],3)
        t=np.hypot(X-cx,(Y-yy+h)/.16)<w;im[grow(t)&m]=CREAM[1];im[t]=CREAM[3]
        for q in range(int(w/6)):   # betun que escurre
            x=cx-w+6+q*12+0;L=5+4*((q*7+i)%3);d=((abs(X-x)<4)&(Y>yy-h-1)&(Y<yy-h+L+4))|cir(x,yy-h+L+4,4);d&=(abs(X-cx)<w);im[grow(d)&m&~t]=CREAM[1];im[d&~t]=WH
        for q in range(int(w/8)):x=cx-w+8+q*16;b=cir(x,yy-3,4);sh3(im,b,(RED if i%2 else GOLD),1)
        if f==t0+6:S.p.add(10,cx,yy,5,1,(8,16),'px',p,w)
    if f>=21 and o<.4:
        for i,x in enumerate((-20,-7,7,20)):   # velas
            y=62;box(im,cx+x-1.6,y-14,cx+x+1.6,y+4,CAN if i%2 else BLUE,1);q=1+.25*sin(f*1.3+i*2);
            if f>=26:m=pm(tr([(0,-1),(.5,.1),(.3,.6),(-.3,.6),(-.5,.1)],0,6*q,cx+x+sin(f+i)*.6,y-20));im[grow(m)]=FIREP[2];im[m]=FIREP[4]
    if f>=28 and f<68:
        if f%2==0:S.p.add(1,cx,60,6,5,(26,40),('st','ht')[f//2%2],(GOLD,CAN)[f//2%2],60,8,.14,(3.4,5.4))
    rain(im,f,28,lambda im,x,y,s,i:candy(im,x,y,7*s+.6,y*.08+i,(CAN,MIN,HON)[i%3]),14,10,214,0,140,22)
    hit(im,cx,54,f-26,CAN,2,1,10)
# ---------- COSMO
ORG=[(110,44,10),(210,90,24),(255,150,60),(255,196,120),(255,234,196),WH]
def planet(im,x,y,R,p,a=-.35,rp=GOLD,rg=1):
    m=cir(x,y,R)
    if rg:rr=lambda s:[(x+R*1.75*cos(z*pi/14)*cos(a)-R*.5*s*sin(z*pi/14)*sin(a),y+R*1.75*cos(z*pi/14)*sin(a)+R*.5*s*sin(z*pi/14)*cos(a)) for z in range(15)];b=path(rr(-1),R*.13+.5);im[grow(b)]=rp[0];im[b]=rp[3]
    sh3(im,m,p,max(1,int(R*.22)));im[m&(np.sin((Y-y)*4/R+(X-x)*1.2/R)>.72)]=p[1]
    if rg:b=path(rr(1),R*.13+.5);im[grow(b)]=rp[0];im[b]=rp[4]
def co_h(im,f,S,cx,cy):planet(im,cx-10,cy,10,PLAS,-.35+.1*sin(f*.5),ORG)
def co_t(im,f,S,cx,cy):
    dots(im,f,cx-14,cy,PLAS,10,48)
    for i in range(2):x=cx-30-i*13;im[(np.hypot((X-x)/.35,Y-cy)<9-2*i)&(np.hypot((X-x)/.35,Y-cy)>6.6-2*i)]=ORG[2]
def ufo(im,x,y,s,f):
    d=(np.hypot(X-x,(Y-y+s*.2)/1)<s*.5)&(Y<y);sh3(im,d,PLAS,2);m=np.hypot(X-x,(Y-y)/.32)<s;sh3(im,m,[(50,40,60),(210,100,40),(236,236,244),WH,WH,WH],2)
    for i in range(5):b=cir(x+(i-2)*s*.38,y+s*.06,s*.09+.4);im[b]=GOLD[3] if (i+f//3)%2 else ORG[1]
def co_s(im,f,S):   # gravedad cero
    cx=72;g=eo(f/6)*(1-cl((f-40)/7));y=22+2*sin(f*.25);
    if f>5:u=(Y-y)/(124-y);m=(Y>y)&(Y<126)&(abs(X-cx)<(10+30*u)*g);im[m&(((Y.astype(int)+f*2)//5)%2==0)&(BAY<.62)]=PLAS[3];im[m&(abs(abs(X-cx)-(10+30*u)*g)<1.6)]=PLAS[4]
    m=ring(cx,124,42*g,2.6,.25);im[grow(m)]=PLAS[1];im[m]=PLAS[4];ufo(im,cx,y,24*g,f)
    for i in range(5):a=i*TAU/5+f*.12;x,yy=cx+38*g*cos(a),82+12*g*sin(a)-6*sin(f*.15+i);(planet(im,x,yy,4.6*g,(ORG,PLAS,MAG)[i%3],-.3,GOLD) if i%2 else sh3(im,pm(tr([(-1,-.4),(0,-1),(1,-.3),(.7,.8),(-.6,.9)],a,5*g,x,yy)),ROCK,1))
    hit(im,cx,86,f-14,PLAS,1.7)
    if f==14:S.p.add(20,cx,90,5,2,(12,24),'px',PLAS,16,20,-.06)
def co_u(im,f,S):   # laser orbital
    g=eo(f/12)*(1-cl((f-72)/8));sx=112+(-62+62*eo((f-22)/40)*1.0 if f<60 else 0)+0;sx=50+124*cl((f-26)/34)**.9 if f>=20 else 50+0*f;sx=sx if f<62 else 112+62*(1-eo((f-60)/4));y=24+2*sin(f*.2)-40*(1-g)
    for i in range(16):r=random.Random(i);(glint(im,r.uniform(4,220),r.uniform(2,30),(4,8,5,0)[(f//4+i)%4],(PLAS[1],PLAS[4])) if 6<f<70 else 0)
    on=26<=f<58;ph=f>=64 and f<76
    if 16<=f<26:im[(abs(X-sx)<.8)&(Y>y+18)&(Y<144)&((Y.astype(int)+f)%6<3)]=RED[3];cross(im,sx,136,12,f*.1)
    if on:beam(im,sx,10+2*sin(f*2),y+16,144,f,PLAS);hit(im,sx,142,2+f%3,PLAS,1.1,.35);S.p.add(3,sx,142,5,5,(8,18),'px',PLAS,5);S.f.h[(abs(X-sx)<9)&(Y>140)&(Y<148)]=1
    if ph:q=(f-64);beam(im,112,36*(1-cl((q-4)/8))*eo((q+1)/2),y+16,146,f,PLAS);hit(im,112,140,q,PLAS,2.8,.36,12)
    if f==64:S.p.add(50,112,138,9,8,(12,26),'px',PLAS,30)
    S.f.step(f,1.5);S.f.draw(im,[PLAS[0],PLAS[1],PLAS[1],PLAS[2],PLAS[3],PLAS[5]])
    if g>.05:   # satelite
        x=sx
        for d in(-1,1):
            b=box(im,min(x+d*14,x+d*52),y-8,max(x+d*14,x+d*52),y+8,BLUE,2);im[b&((abs((X-x-d*14)%9.5)<1)|(abs(Y-y)<.8))]=BLUE[0];im[line((x,y),(x+d*14,y),1.4)]=STEEL[3]
        box(im,x-13,y-12,x+13,y+10,[(60,40,30),(214,120,60),(240,236,240),WH,WH,WH],2);poly3(im,[(-6,10),(6,10),(10,19),(-10,19)],ORG,1,0,1,x,y);q=cir(x,y-1,6);sh3(im,q,PLAS,1);im[line((x,y-12),(x,y-20),.8)]=STEEL[3];im[cir(x,y-21,2.2)]=RED[3] if f%8<4 else RED[1]
def gen(w):
    U=lambda n,fn:make(w,'u',224,160,n,fn)
    if w=='thordis':basic(w,th_h,th_t,ELEC);make(w,'s',144,144,38,th_s);U(72,th_u)
    if w=='zenobia':basic(w,ze_h,lambda im,f,S,cx,cy:dots(im,f,cx-34,cy,GOLD,8,30),GOLD);make(w,'s',144,144,36,ze_s);U(80,ze_u)
    if w=='cipria':basic(w,ci_h,ci_t,ROSE,'ht');make(w,'s',96,120,50,ci_s);U(84,ci_u)
    if w=='apolonia':basic(w,ap_h,ap_t,SUN);make(w,'s',144,144,42,ap_s);U(80,ap_u)
    if w=='adama':basic(w,ad_h,ad_t,LEAF,'rock');make(w,'s',144,144,54,ad_s);U(78,ad_u)
    if w=='susanoa':tproj(w,STP,5,lambda im,f,S,cx,cy,k:zap(im,(cx-10,cy-24),(cx-2,cy+24),f,7,[STP[0],STP[1],STP[1],STP[3],WH,WH]) if k else su_t(im,f,S,cx,cy));make(w,'s',144,144,26,su_s);U(80,su_u)
    if w=='merengue':basic(w,me2_h,me2_t,CAN,'st');make(w,'s',96,120,50,me2_s);U(84,me2_u)
    if w=='cosmo':basic(w,co_h,co_t,PLAS);make(w,'s',144,144,50,co_s);U(84,co_u)
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
