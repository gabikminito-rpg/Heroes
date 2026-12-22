exec(open('./lrlib.py').read())
import sys
# ---------- ATENA: lanza de luz, buho de la sabiduria
SPEAR=[(0,-1),(.13,-.72),(.05,-.66),(.035,1),(-.035,1),(-.05,-.66),(-.13,-.72)]
def lance(im,x,y,L,a,p=GOLD,w=1.0):
    m=pm(tr([(u*w,v) for u,v in SPEAR],a,L,x,y));im[grow(grow(m))]=p[1];im[grow(m)]=p[3];im[m]=WH
    wg=np.zeros((H,W),bool)
    for s in(-1,1):wg|=pm(tr([(s*.05*w,-.62),(s*.26*w,-.72),(s*.16*w,-.5),(s*.05*w,-.52)],a,L,x,y))
    im[grow(wg)]=p[1];im[wg]=p[4]
def at_t(im,f,S,cx,cy):
    for i in range(4):
        y=cy+(-9,6,-4,11)[i];k=(f*.13+i*.27)%1;x=cx-12-56*k;im[line((x-16*(1-k),y),(x,y),1.1)]=GOLD[3] if i%2 else GOLD[4]
    r=np.hypot(X-cx+26,(Y-cy)*1.0);
    for i in range(2):
        x=cx-20-i*17;im[(np.hypot((X-x)/.35,Y-cy)<9-2*i)&(np.hypot((X-x)/.35,Y-cy)>7-2*i)]=GOLD[3]
def at_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,GOLD)
    if e==1:S.p.add(14,cx,cy,5,1,(5,9),'px',GOLD)
    for i in range(8):
        a=i*TAU/8+.2;d=8+4*e;im[line((cx+cos(a)*d,cy+sin(a)*d),(cx+cos(a)*(d+9-e),cy+sin(a)*(d+9-e)),1)]=GOLD[4]
def atena_s(im,f,S):   # 5 lanzas del cielo
    XS=[70,152,112,44,180]
    for i,x in enumerate(XS):
        h=6+i*5;j=f-h;y=132-(i%2)*14
        if -6<=j<0:k=(j+6)/6;im[ring(x,y,16*(1-k)+5,2,.3)]=GOLD[3];im[(abs(X-x)<1)&(Y<y)&((Y.astype(int)//4+f)%2==0)]=GOLD[3]
        if -3<=j<0:yy=y-40-(-j)*46;im[(abs(X-x)<4)&(Y<yy-20)]=GOLD[2];im[(abs(X-x)<2)&(Y<yy-20)]=GOLD[4];lance(im,x,yy+8,44,pi,GOLD,1.3)
        if 0<=j<26:
            if j<18:beam(im,x,11*(1-j/18),0,y,f,GOLD)
            lance(im,x,y-38,44,pi,GOLD,1.3);im[(Y>y+2)&(abs(X-x)<8)&False]=0
            hit(im,x,y,j,GOLD,1.15,.34)
        if j==0:S.p.add(16,x,y,4,5,(8,16),'px',GOLD)
def atena_u(im,f,S):   # buho de luz abre alas y lluvia de luz
    g=eo(f/14)*(1-cl((f-66)/8));cx,cy=112,62-5*sin(f*.15);fl=sin(f*.28)
    if g>.05:
        for s in(-1,1):   # alas por plumas
            for i in range(8):
                a=(-.35+i*.24+fl*.13*(1+i*.1))*1;L=(74-abs(i-2)*6)*g;b=pi/2+s*(pi/2-a) ;ux,uy=cos(a)*s,sin(a);bx,by=cx+s*13*g,cy-2+i*2.6*g
                m=pm([(bx,by-4*g),(bx+ux*L*.7-uy*s*6*g,by+uy*L*.7-abs(ux)*6*g),(bx+ux*L,by+uy*L),(bx+ux*L*.75,by+uy*L*.75+6*g),(bx,by+5*g)]);sh3(im,m,GOLD if i%2 else [GOLD[0],GOLD[2],GOLD[3],GOLD[4],WH,WH],2)
        m=cir(cx,cy+8,21*g,1.25);sh3(im,m,GOLD,3)
        for i in range(4):
            for z in range(-1,2):
                q=cir(cx+z*8+(i%2)*4,cy+12+i*6,3.4);im[q&m&~sft(q,0,-2)]=GOLD[1]
        m=cir(cx,cy-16,19*g,.9)|pm([(cx-18*g,cy-20),(cx-17*g,cy-41*g),(cx-4*g,cy-30)])|pm([(cx+18*g,cy-20),(cx+17*g,cy-41*g),(cx+4*g,cy-30)]);sh3(im,m,GOLD,3)
        op=cl((f-16)/3)
        for s in(-1,1):
            e=cir(cx+s*8.5*g,cy-16,8*g);im[grow(e)]=GOLD[0];im[e]=WH;q=cir(cx+s*8.5*g,cy-16,5.6*g,max(.12,op));im[q]=(60,170,255);im[cir(cx+s*8.5*g,cy-16,2.6*g,max(.1,op))]=(16,30,90);disc(im,cx+s*8.5*g-3,cy-20,2,WH)
        im[pm([(cx-4,cy-11),(cx+4,cy-11),(cx,cy-3)])]=(230,120,30)
        if 18<=f<24:
            for s in(-1,1):glint(im,cx+s*8.5,cy-16,[20,40,56,40,24,10][f-18],((40,110,220),(150,220,255)))
    for i,x in enumerate((50,174,84,142)):   # 4 rayos
        j=f-(26+i*6)
        if 0<=j<10:beam(im,x,13*(1-j/10),0,142,f,GOLD);hit(im,x,142,j,GOLD,1.2,.32)
        if j==0:S.p.add(12,x,140,4,5,(8,14),'px',GOLD)
    j=f-56
    if j>=-4 and j<22:
        if j<0:lance(im,112,30+(j+4)*14,62,pi,GOLD,1.5)
        else:
            if j<14:beam(im,112,34*(1-j/14)**.7,0,144,f,GOLD)
            hit(im,112,138,j//1,GOLD,2.6,.4,12)
        if j==0:S.p.add(46,112,132,8,7,(12,24),'px',GOLD);S.p.add(10,112,120,6,4,(12,22),'gl',GOLD,sz=(3,5))
# ---------- LUBU: alabarda carmesi
RB=[(16,4,10),(70,6,20),(168,16,36),(236,50,52),(255,150,110),WH]
def halb(im,x,y,L,a):
    f=lambda q:pm(tr(q,a,L,x,y));im[grow(grow(f([(-.03,-1),(.03,-1),(.03,1),(-.03,1)])))]=RB[0];im[grow(f([(-.03,-.6),(.03,-.6),(.03,1),(-.03,1)]))]=RB[2]
    b=f([(0,-1.2),(.08,-.92),(.045,-.78),(-.045,-.78),(-.08,-.92)]);bl=f([(.04,-.74),(.16,-.76),(.27,-1.0),(.42,-.84),(.48,-.6),(.42,-.36),(.27,-.2),(.16,-.44),(.04,-.46)]);b2=f([(-.04,-.68),(-.26,-.74),(-.16,-.6),(-.26,-.46),(-.04,-.52)])
    for m in(b2,bl,b):sh3(im,m,[RB[1],STEEL[1],STEEL[3],STEEL[4],WH,WH],2)
def lb_t(im,f,S,cx,cy):
    for i in range(5):
        k=(f*.12+i*.2)%1;y=cy+(-17,-8,2,10,18)[i];x=cx-8-46*k;im[line((x-18*(1-k),y),(x,y),1.4)]=RB[2] if i%2 else RB[0]
def lb_h(im,f,S,cx,cy):
    for R,dx,p in((25,-9,[RB[0]]*2+[RB[1]]*3+[RB[1]]),(26,0,RB)):
        m,d,_=cres(cx-18+dx,cy,R,15,-1.35,1.35,1,1.1);im[grow(grow(m))&~grow(m)]=RB[0];im[grow(m)&~m]=p[1];im[m]=p[2];im[m&(d<.66)]=p[3]
        if dx==0:im[m&(d<.34)]=WH
def lb_e(im,e,S,cx,cy):
    slash(im,cx-6,cy,28,15,-2.4,1.2,e-1,RB,1,1,7);slash(im,cx+6,cy,26,13,5.4,1.9,e-2,RB,1,1,7);hit(im,cx,cy,e-1,RB,.8)
    if e==1:S.p.add(16,cx,cy,5,2,(5,9),'px',RB)
def lubu_s(im,f,S):   # 5 tajos y la alabarda cae del cielo
    C=[(66,88,34,-2.6,1),(158,82,34,5.6,2),(96,104,40,-3,.6),(138,96,40,6,2.4),(112,86,50,-2.8,1.3)]
    for i,c in enumerate(C):slash(im,c[0],c[1],c[2],17,c[3],c[4],f-3-i*4,RB,.8)
    j=f-30
    if -5<=j<0:halb(im,112,60+(j+1)*24,62,pi)
    if 0<=j<24:
        if j<20:S.f.h[(abs(X-112)<44*(1-j/20)*(1-np.clip((142-Y)/(92*eo((j+1)/4)),0,1)**1.4))&(Y<142)&(Y>142-92*eo((j+1)/4))&(j<9)]=1
    S.f.step(f,1.1);S.f.draw(im,RB)
    if 0<=j<26:
        halb(im,112,82,62,pi);cracks(im,112,142,j+1,RB[3],RB,7)
        hit(im,112,138,j,RB,2.1,.36,11)
        if j==0:S.p.add(34,112,138,6,8,(12,24),'px',RB,30);S.p.add(8,112,138,5,7,(14,24),'rock',[(20,10,16),(50,26,34),(84,46,54),(120,70,74),(160,110,110),WH],30,sz=(3,6))
def lubu_u(im,f,S):   # torbellino carmesi con alabarda girando y corte final en X
    if f<44:
        g=eo(f/8)*(1-cl((f-38)/6))
        for i in range(5):
            y=136-i*22*g;R=(26+i*11)*g;a=f*.75+i*1.1
            for s in range(2):
                tajo(im,('arc',112+4*sin(f*.4+i),y,max(8,R),a+s*pi,a+s*pi+2.7,.3),f+6,400,LUBP,(15+i*2.6)*max(.2,g),i*2+s,1,1.6,3,0,0,0,0)
        halb(im,112,72,50*g,f*.8)
        if f%3==0:S.p.add(5,112,120,7,4,(8,16),'px',RB,30,20)
    j=f-48
    if -4<=j<0:glint(im,112,80,(j+5)*14,(RB[2],RB[4]))
    if 0<=j<16:
        pass
    if 0<=j<24:
        tcorte(im,(8,4),(216,156),j,24,LUBP,42,1);tcorte(im,(216,4),(8,156),j-2,22,LUBP,42,2)
        if j==1:S.p.add(56,112,80,9,3,(12,26),'px',RB)
# ---------- KAGURA: sombrilla y tormenta violeta
def umb_top(im,x,y,R,a,p=MAG,sq=1):
    r=np.hypot(X-x,(Y-y)/sq);t=np.arctan2((Y-y)/sq,X-x)-a;e=R*(.93+.07*abs(np.cos(t*5)));m=r<e;im[grow(m)]=p[0];k=(np.floor((t%TAU)/TAU*10)%2)==0;im[m]=p[1];im[m&k]=p[2];im[m&(r>R*.78)&(r<R*.86)]=p[4];im[m&(abs(((t%TAU)/TAU*10)%1-.0)<.07)]=p[0];im[m&(r<R*.16)]=p[4];im[m&(r<R*.09)]=WH
def umb_side(im,x,y,R,ph,p=MAG):
    m=(np.hypot(X-x,(Y-y)/.72)<R)&(Y<y);sc=np.zeros((H,W),bool)
    for i in range(5):sc|=cir(x-R+R*.2+i*R*.4,y+R*.02,R*.2,.75)
    m&=~sc;st=line((x,y-R*.8),(x,y+R*.95),1.4);im[grow(st)]=p[0];im[st]=(236,200,120);im[path([(x,y+R*.95),(x+3,y+R*1.08),(x+7,y+R*1.02),(x+7,y+R*.92)],1.4)]=(236,200,120)
    im[grow(m)]=p[0];u=(X-x)/np.maximum(R*np.sqrt(np.clip(1-((Y-y)/(R*.72))**2,0,1)),1);k=(np.floor((np.arcsin(np.clip(u,-1,1))/pi*5+ph))%2)==0;im[m]=p[1];im[m&k]=p[2];im[m&~sft(m,2,3)]=p[3]
def kg_h(im,f,S,cx,cy):umb_top(im,cx-8,cy,20,f*.8);glint(im,cx-8,cy,12+4*(f%2),(MAG[1],MAG[4]))
def kg_t(im,f,S,cx,cy):
    for i in range(7):
        k=(f*.09+i/7)%1;petal(im,cx-22-48*k,cy+(-14,10,-5,16,3,-18,8)[i]*(.6+k*.5),4.4*(1-.5*k),i+f*.4,MAG)
    for s in(-1,1):m,d,_=cres(cx-16,cy,27,6,s*1.6 if s>0 else -2.9,(s*1.6 if s>0 else -2.9)+1.3,1);im[m]=MAG[4]
def kg_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,MAG)
    if e==1:S.p.add(14,cx,cy,5,1,(6,10),'pet',MAG,sz=(3,4.5))
def kagura_s(im,f,S):
    cx=112;k=cl((f-8)/6)**2;y=30+k*64
    if f<8:umb_side(im,cx,26+4*sin(f),46*eo(f/6),f*.4)
    elif f<34:umb_side(im,cx,y,46,f*.55)
    j=f-14
    if j>=0:
        g=eo(j/6)*(1-cl((j-20)/8));swirl(im,cx,140,86*g,j*.22,MAG,.24,4,5)
        if f<34:umb_side(im,cx,y,46,f*.55)
        hit(im,cx,132,j,MAG,2.4,.36,12)
        for i in range(5):
            if (j-3-i*3)//3==0 and j>=3+i*3:x=(46,176,80,146,112)[i];zap(im,(x+8,4),(x,138),i*7+j//2,12,VOID[1:3]+[MAG[3]]*3)
        if j in(0,4,8,12):S.p.add(16,cx,120,7,5,(14,26),'pet',MAG,50,10,.12,(3.5,6))
def kagura_u(im,f,S):   # lluvia de petalos
    g=eo(f/9)*(1-cl((f-60)/8));umb_top(im,112,30,62*g,f*.3,MAG,.34)
    for i in range(46):
        r=random.Random(i);t=(f*.045+r.random());n=int(t);k=t%1
        if f<8+r.random()*8 or f>64+r.random()*6:continue
        x=112+(r.uniform(-100,100))*(.5+.6*k)+16*sin(k*5+i);y=34+k*112;petal(im,x,y,r.uniform(3.4,6.4),k*7+i,MAG if i%3 else PINK,max(.3,abs(cos(k*9+i))))
    for n,h in enumerate((16,24,32,40,48)):
        x=(60,160,112,82,140)[n];j=f-h
        if 0<=j<5:zap(im,(112+(x-112)*.4,36),(x,140),n*5+j//2,13,[MAG[0],MAG[1],MAG[2],MAG[3],MAG[4],WH],j<2)
        hit(im,x,140,j,MAG,1.25,.34)
        if j==0:S.p.add(12,x,138,5,5,(10,20),'pet',MAG,8,0,.15,(3,5))
    j=f-58
    if 0<=j<14:
        hit(im,112,92,j,MAG,3,.75,12)
        for i in range(8):a=i*TAU/8+j*.12;flower(im,112+cos(a)*(18+7*j),92+sin(a)*(12+5*j),max(2,10-j*.6),a+j*.2,MAG if i%2 else PINK)
        if j==0:S.p.add(44,112,92,9,2,(14,26),'pet',MAG,20,20,.08,(4,7))
# ---------- LIENZA: pintura
def splat(im,x,y,R,c,sd=0,sq=1,d=None):
    t=np.arctan2((Y-y)/sq,X-x);r=np.hypot(X-x,(Y-y)/sq);e=R*(.78+.13*np.sin(5*t+sd)+.10*np.sin(9*t+sd*2.3)+.06*np.sin(14*t-sd));m=r<e;im[grow(m)]=d or VOID[0];im[m]=c;im[m&(r>e*.55)&(r<e*.72)&(t<-1.4)&(t>-2.5)]=WH;return m
def hand(im,x,y,h,c,d,a):   # mano de pintura
    if h<5:return
    u=lambda px,py:(x+(px*cos(a)-py*sin(a)),y+(px*sin(a)+py*cos(a)));s=h/44
    m=path([u(0,6),u(sin(h*.2)*2,-h*.5),u(0,-h*.66)],8*s,5.5*s)|cir(*u(0,-h*.72),8.5*s)
    for i,b in enumerate((-.62,-.2,.2,.6)):m|=path([u(0,-h*.74),u(sin(b)*19*s,-h*.74-cos(b)*19*s)],2.9*s,2.4*s)
    m|=path([u(0,-h*.66),u(-14*s,-h*.70)],3*s,2.4*s);im[grow(m)]=VOID[0];im[m]=c;im[m&~sft(m,-2,-1)]=d;im[m&~sft(m,2,2)&sft(m,1,1)]=WH
def lz_a(im,f,S):   # charco y manos, sobre el enemigo
    g=eo(f/7)*(1-cl((f-34)/9))
    if g>.05:
        splat(im,48,122,34*g,CMY[0],1,.3,CMYD[0]);splat(im,96,122,34*g,CMY[2],2,.3,CMYD[2]);splat(im,72,126,32*g,CMY[1],3,.3,CMYD[1])
    for i,(x,a,c,h) in enumerate(((44,.5,0,62),(100,-.5,2,62),(72,0,1,68),(28,.75,1,44),(116,-.75,0,44))):
        k=eo((f-5-i)/5)*(1-cl((f-26-i)/8));w=.35*sin(f*.6+i);sl=(a*1.1 if 11<=f<16 else 0);hand(im,x,124,h*k,CMY[c],CMYD[c],a*.6+w*.5+sl)
    for n,h in enumerate((12,)):hit(im,72,80,f-h,[VOID[1],CMY[2],CMY[1],CMY[0],WH,WH],1.5)
    if f==12:
        for c in range(3):S.p.add(9,72,84,6,3,(9,18),'blob',[VOID[0],CMYD[c],CMYD[c],CMY[c],WH,WH],sz=(2,4.5))
def lz_s(im,f,S):   # cuerda enrollada y salpicon
    if f<26:
        for i in range(4):
            k=eo((f-i*1.5)/4)
            if k<=0:continue
            y=48+i*16;pts=[(72+36*cos(z*.33-.4+f*.3)*(1.1-.2*k),y+7*sin(z*.33-.4+f*.3)) for z in range(int(20*k)+1)]
            if len(pts)>1:m=path(pts,2.8);im[grow(m)]=VOID[0];im[m]=CMY[i%3];im[m&(((X+Y).astype(int)//4)%3==0)]=WH
    j=f-8
    if j>=0:
        for i in range(6):
            q=j-i*1.3
            if q>=0:a=i*1.05+.3;splat(im,72+cos(a)*30,78+sin(a)*24,(9+5*(i%3))*eo(q/3)*(1-cl((q-14)/8)),CMY[i%3],i,1,CMYD[i%3])
        hit(im,72,78,j,[VOID[1],CMY[2],CMY[1],CMY[0],WH,WH],1.7)
        if j==0:
            for c in range(3):S.p.add(12,72,78,7,3,(10,20),'blob',[VOID[0],CMYD[c],CMYD[c],CMY[c],WH,WH],sz=(2,5))
def lz_u(im,f,S):   # hoyo negro pintado a brochazos
    cx,cy=112,80;g=eo(f/12)*(1-.0);c=cl((f-52)/6)**2;g*=1-c
    if g>.03:
        for i in range(6):   # brochazos que giran hacia dentro
            col=i%3;pts=[]
            for z in range(34):
                u=z/33;R=(98-68*u)*g;a=i*TAU/6+u*2.6+f*.2;pts.append((cx+R*cos(a),cy+R*.68*sin(a)))
            m=path(pts,1,7*g);im[grow(m)]=VOID[0];im[m]=CMY[col];im[m&~sft(m,1,2)]=WH;im[m&~sft(m,-2,-2)]=CMYD[col]
        r=np.hypot(X-cx,(Y-cy)/.8);t=np.arctan2(Y-cy,X-cx);R=40*g;e=R*(1+.07*np.sin(7*t-f*.5)+.05*np.sin(11*t+f*.7));m=r<e;im[grow(grow(m))]=VOID[3];im[m]=VOID[1];im[r<e*.86]=VOID[2];im[(r<e*.8)&(np.cos(4*t+r*.25-f*.6)>.3)]=VOID[3];im[r<e*.62]=VOID[0];glint(im,cx-R*.3,cy-R*.32,9*g,(VOID[3],VOID[4]))
        for i in range(26):
            k=(f*.05+i*.383)%1;a=i*2.4+k*3;R=(108-84*k)*g;q=cir(cx+R*cos(a),cy+R*.68*sin(a),3.4*(1-k)+1);im[grow(q)]=VOID[0];im[q]=CMY[i%3]
    j=f-58
    if j>=0:
        for i in range(11):
            a=i*TAU/11;d=eo(j/6)*(34+22*(i%3));splat(im,cx+cos(a)*d,cy+sin(a)*d*.72,(13+7*(i%3))*eo((j+1)/3)*(1-cl((j-9)/9)),CMY[i%3],i,1,CMYD[i%3])
        hit(im,cx,cy,j,[VOID[2],CMY[2],CMY[1],CMY[0],WH,WH],2.7,.8,12)
        if j==0:
            for c in range(3):S.p.add(18,cx,cy,10,3,(12,26),'blob',[VOID[0],CMYD[c],CMYD[c],CMY[c],WH,WH],sz=(2,6))
# ---------- CENTELLA: rayo y punos
FC=(222,34,44)
def fist(im,x,y,s,a):
    f=lambda q:tr(q,a,s,x,y);m=pm(f([(-1.6,-.5),(-.5,-.55),(-.4,-.9),(.6,-.95),(1,-.6),(1,.6),(.6,.95),(-.4,.9),(-.5,.55),(-1.6,.5)]));im[grow(grow(m))]=ELEC[2];im[grow(m)]=(60,20,14);im[m]=(255,214,170);im[pm(f([(-1.6,-.5),(-.55,-.55),(-.55,.55),(-1.6,.5)]))]=FC
    for v in(-.45,0,.45):im[path(f([(.2,v),(.95,v)]),.6)]=(170,90,60)
def ce_a(im,f,S):   # rafaga de 7 punos electricos
    HTS=[0,4,7,11,15,19,23]
    for i,h in enumerate(HTS):
        j=f-h;r=random.Random(i+3);x,y=64+r.uniform(-16,16),52+r.uniform(-24,24);a=r.uniform(-.35,.35)
        if 0<=j<5:
            for z in range(3):im[line((x-58,y-6+z*6-58*sin(a)*.6),(x-18,y-6+z*6),1)]=ELEC[3]
            fist(im,x-10+min(j,1)*8,y,(12 if i<6 else 19)*(1-.12*j),a)
        hit(im,x+8,y,j,ELEC,.8 if i<6 else 1.5)
        if 0<=j<4:
            for z in range(3):b=r.random()*TAU;zap(im,(x+8,y),(x+8+cos(b)*40,y+sin(b)*34),i*9+z+j//2,8)
        if j==0:S.p.add(7,x+8,y,6,1,(5,11),'px',ELEC)
def ce_s(im,f,S):   # corte relampago atravesando + rayo
    j=f-1
    if 0<=j<9:
        w=[7,11,9,7,5,4,3,2,1.4][j];t=taper((0,86),(144,52),w);im[t<1.5]=ELEC[1];im[t<1.1]=ELEC[2];im[t<.75]=ELEC[4];im[t<.45]=WH
    if 0<=j<7:zap(im,(84,0),(72,118),3+j//2,16,ELEC,j<3)
    hit(im,72,70,j,ELEC,1.5);hit(im,72,122,j,ELEC,1.3,.3)
    if j==0:S.p.add(24,72,70,7,2,(8,18),'px',ELEC)
    if 5<=j<16:
        for z in range(3):r=random.Random(j//2*7+z);a=r.random()*TAU;zap(im,(72+cos(a)*14,74+sin(a)*20),(72+cos(a+.9)*34,74+sin(a+.9)*34),j//2+z*5,6)
def ce_u(im,f,S):   # tormenta: nube, rayos y puno final
    g=eo(f/9)*(1-cl((f-60)/8));cx=112
    CL=[(44,30,19),(70,20,22),(100,17,25),(132,18,25),(160,22,22),(184,31,18),(86,34,20),(118,36,22),(148,36,19)]
    def nube():
        m=np.zeros((H,W),bool);v=np.zeros((H,W))
        for x,y,r in CL:
            x=cx+(x-114)*g+2*sin(f*.2+x);q=np.hypot(X-x,Y-y);R=r*g;m|=q<R;v=np.where(q<R,np.maximum(v,.95-np.hypot(X-x+.3*R,Y-y+.4*R)/(R+.1)*.62),v)
        im[grow(grow(m))]=(16,12,30);lit=any(0<=f-h<3 for h in HU);grad(im,m,np.clip(v+(.3 if lit else 0),0,.999),[(30,26,54),(54,48,86),(88,80,126),(134,126,172),(196,190,220)] if not lit else [(110,90,60),(190,160,70),(240,220,120),(255,244,190),WH],.35)
    HU=[12,18,24,30,36,42]
    for i,h in enumerate(HU):
        x=(58,166,96,190,34,132)[i];j=f-h
        if 0<=j<6:zap(im,(cx+(x-cx)*.75,38),(x,142),i*11+j//2,18,ELEC,j<3)
        hit(im,x,142,j,ELEC,1.35,.32)
        if j==0:S.p.add(12,x,140,5,5,(8,16),'px',ELEC)
    if g>.05:nube()
    j=f-54
    if -5<=j<0:
        for z in range(5):a=z*1.26+f;zap(im,(cx+cos(a)*70,80+sin(a)*56),(cx,82),z+f,10)
        glint(im,cx,82,(j+6)*11,(ELEC[1],ELEC[3]))
    if 0<=j<16:
        if j<9:
            for d in(-14,0,14):zap(im,(cx+d*2.4,0),(cx+d*.3,146),j//2+d+40,20,ELEC,1)
            fist(im,cx,86-8*(1-min(1,j/2)),44*(1-.05*j),pi/2)
        hit(im,cx,132,j,ELEC,2.8,.42,12)
        if j<12:cracks(im,cx,144,j+1,ELEC[3],ELEC,8)
        if j==0:S.p.add(52,cx,130,9,8,(12,26),'px',ELEC,20)
def gen(w):
    if w=='atena':proj('atena',lambda im,f,S,cx,cy:lance(im,cx-22,cy,32,pi/2,GOLD,1.3),at_t,at_e);make('atena','s',224,160,52,atena_s);make('atena','u',224,160,84,atena_u)
    if w=='lubu':tproj('lubu',LUBP,3);make('lubu','s',224,160,60,lubu_s);make('lubu','u',224,160,72,lubu_u)
    if w=='kagura':proj('kagura',kg_h,kg_t,kg_e);make('kagura','s',224,160,54,kagura_s);make('kagura','u',224,160,80,kagura_u)
    if w=='lienza':make('lienza','a',144,144,44,lz_a);make('lienza','s',144,144,34,lz_s);make('lienza','u',224,160,82,lz_u)
    if w=='centella':make('centella','a',128,104,34,ce_a,6);make('centella','s',144,144,20,ce_s,5);make('centella','u',224,160,78,ce_u)
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
