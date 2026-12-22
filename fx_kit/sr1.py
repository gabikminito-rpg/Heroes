exec(open('./srlib.py').read())
# PIP: viento
def pip_h(im,f,S,cx,cy):
    for R,c in((25,None),):m,d,_=cres(cx-18,cy,R,13,-1.3,1.3,1,1);im[grow(m)]=WIND[0];im[m]=WIND[2];im[m&(d<.62)]=WIND[3];im[m&(d<.34)]=WH
    for i in range(2):a=f*.8+i*pi;m,d,_=cres(cx-16,cy,12,4,a,a+2,1);im[m]=WIND[3]
def pip_t(im,f,S,cx,cy):ribs(im,f,cx-14,cy,(WIND[4],WIND[2],WIND[3]),3,13,2)
def pip_s(im,f,S):
    thrust(im,(0,86),(142,58),f-3,15,WIND,15);j=f-4
    for z in range(3):
        q=j-z*1.5
        if 0<=q<9:u=((X-74-z*22-q*3)*.98-(Y-72+z*4)*.2);v=((X-74-z*22-q*3)*.2+(Y-72+z*4)*.98);r=np.hypot(u/.3,v);R=11+3.4*q;im[(r<R)&(r>R-3+.25*q)]=WIND[3]
    if j==0:S.p.add(24,98,68,7,2,(9,20),'px',WIND)
def pip_u(im,f,S):   # remolino con hojas de papel
    g=gg(f,78,14);HT=[20,27,34,41,48,57];pu=max([0]+[1-(f-h)/6 for h in HT if 0<=f-h<6]);cx=112+10*sin(f*.07)
    if g<.04:return
    P=[(i*2.4,(i*.37)%1,1.1+.35*((i*7)%5)/4) for i in range(18)]
    def pap(fr):
        for i,(a0,o,rm) in enumerate(P):
            a=a0+f*.26;k=(o+f*.012)%1
            if (sin(a)>0)!=fr:continue
            R=(16+58*k)*rm*g;x,y=cx+R*cos(a),142-118*k*g+R*.2*sin(a);m=pm(tr([(-.7,-1),(.7,-1),(.7,1),(-.7,1)],a+f*.1,(6 if fr else 4.4)*g,x,y,max(.3,abs(cos(f*.3+i)))));im[grow(m)]=WIND[0];im[m]=WH if fr else WIND[3]
    pap(False)
    for i in range(3):m=ring(cx,144,(18+22*i+(f*3)%22)*g,3,.24)&((np.cos(4*np.arctan2((Y-144)*4,X-cx)-f*.8+i)>-.2));im[m]=WIND[2]
    tornado(im,cx,142,124,(62+12*pu),f,WIND,11,g);pap(True)
    for i,h in enumerate(HT):
        x,y=(70,158,96,140,80,112)[i],(100,80,60,112,76,84)[i];hit(im,x,y,f-h,WIND,1.2 if i<5 else 2.3)
        if f==h:S.p.add(10 if i<5 else 34,x,y,7,2,(9,20),'px',WIND)
# NORI: martillo rosa y anillos de luz
def ham(im,x,y,s,a,p=PINK):
    poly3(im,[(-.11,-.1),(.11,-.1),(.13,1.9),(-.13,1.9)],WOOD,1,a,s,x,y);poly3(im,[(-1,-.58),(1,-.58),(1,.48),(-1,.48)],p,2,a,s,x,y)
    for d in(-1,1):poly3(im,[(d*.72,-.68),(d*1.08,-.68),(d*1.08,.58),(d*.72,.58)],GOLD,1,a,s,x,y)
    q=tr([(0,-.05)],a,s,x,y)[0];heart(im,q[0],q[1],s*.34,[PINK[0],WH,WH,WH,WH,WH])
def nor_h(im,f,S,cx,cy):a=f*.7;ham(im,cx-14+sin(a)*-8,cy+cos(a)*-8*-1*-1,13,a)
def nor_t(im,f,S,cx,cy):
    for i in range(3):a=f*.7-.5-i*.5;m,d,_=cres(cx-14,cy,24-i,5,a-pi/2-1,a-pi/2,1);im[m]=PINK[3-i//2]
    dots(im,f,cx-24,cy,PINK,6,38)
def nor_s(im,f,S):   # domo rosa de hexagonos
    g=eo(f/8)*(1-cl((f-40)/8));cx,cy=48,96;R=44*g
    if g<.05:return
    r=np.hypot(X-cx,(Y-cy)/1.25);D=(r<R)&(Y<112);im[D&(BAY<.14)]=PINK[4];q,w=(X-cx)/11,(Y-cy)/9.5
    for i in range(-4,5):
        for j in range(-6,2):
            x,y=cx+(i+j*.5%1)*12.5,cy+j*10.8
            if math.hypot(x-cx,(y-cy)/1.25)<R-5 and y<108:
                lit=((i*3+j*5+f//4)%7==0);h=pm([(x+6.6*cos(z*pi/3+pi/6),y+6.6*sin(z*pi/3+pi/6)) for z in range(6)]);b=h&~sft(h,1,1)|h&~sft(h,-1,-1);im[b]=PINK[3]
                if lit:im[h&(BAY<.55)]=WH
    m=D&~((r<R-2.6));im[grow(m)&(Y<113)]=PINK[1];im[m]=PINK[4];halo(im,cx,111,44*g,PINK);heart(im,cx,cy-R*1.25+1,8*g,PINK);hit(im,cx,cy-34,f-9,PINK,1)
def nor_u(im,f,S):   # anillos de luz que suben
    g=gg(f,80);cx=112
    if g<.04:return
    for i in range(5):
        k=((f*.022+i/5)%1);y=146-118*k;R=(78-18*k)*g*min(1,k*8+.2);z=min(1,(1-k)*5);fr=np.arctan2(Y-y,X-cx)
        m=ring(cx,y,R,5*z+1.4,.27);im[grow(m)]=SKY[1];im[m]=SKY[3];im[m&(np.cos(fr*3-f*.4+i)>.4)]=WH
        for w in range(4):a=w*TAU/4+f*.09+i;glint(im,cx+R*cos(a),y+R*.27*sin(a),9*z,(SKY[1],SKY[4]))
    ham(im,cx,60+4*sin(f*.15),24*g*eo((f-6)/8),.18*sin(f*.1)) if f>6 else 0
    for w in range(10):
        b=f*.03+w*TAU/10;im[line((cx+cos(b)*46*g,68+sin(b)*46*g),(cx+cos(b)*(60+6*sin(f*.4+w))*g,68+sin(b)*(60+6*sin(f*.4+w))*g),1.2)]=PINK[3]
    rain(im,f,14,lambda im,x,y,s,i:(heart(im,x,y,5.6*s+.6) if i%2 else plus(im,x,y,6*s+.5,SKY)),16,14,210,150,24,22);hit(im,cx,66,f-24,PINK,2.2,1,10)
# KIKO: arco y anillo de fuego
def arrow(im,x,y,L,a,p=STEEL,fl=RED,w=1):
    m=path(tr([(0,0),(-L,0)],a,1,x,y),1.3*w);im[grow(m)]=WOOD[0];im[m]=WOOD[4];poly3(im,[(5,0),(-6,-4.6),(-3,0),(-6,4.6)],p,1,a,w,x,y)
    for d in(-1,1):poly3(im,[(-L+8*w,0),(-L-4*w,d*5.5*w),(-L-9*w,d*5.5*w),(-L-1*w,0)],fl,1,a,1,x,y)
def kik_h(im,f,S,cx,cy):arrow(im,cx-1,cy,38,0)
def kik_t(im,f,S,cx,cy):
    for y in(-7,0,7):im[line((cx-64+abs(y),cy+y),(cx-42-(f*5+y*3)%12,cy+y),1)]=(RED[4] if y else WH)
def kik_s(im,f,S):   # marca y flecha
    x,y=84,70;g=1-cl((f-40)/8);k=eo(f/7);j=f-15
    cross(im,x,y,(38-14*k)*g,f*.06) if g>.1 else 0
    if j<0:
        if f>6:q=(f-6)/9;arrow(im,-20+(x+18)*q,y+16*(1-q),40,-.14,STEEL,RED,1.3);[im.__setitem__(line((-20+(x+18)*q-90,y+30-16*q+i*5),(-20+(x+18)*q-48,y+20-16*q+i*5),1),RED[4]) for i in(-1,1)]
    elif g>.1:arrow(im,x+4,y,40,-.14+.05*sin(j*2)*max(0,1-j/8),STEEL,RED,1.3)
    hit(im,x,y,j,RED,1.7)
    if j==0:S.p.add(20,x,y,6,2,(9,18),'px',GOLD)
def kik_u(im,f,S):   # flecha encendida y anillo de fuego
    cx=112;j=f-18
    if j<0 and f>4:k=((f-4)/14)**2;y=-30+158*k;arrow(im,cx,y,44,pi/2,FIREP,FIREP,1.7);S.f.h[(np.hypot(X-cx,(Y-y+20)/2.4)<8)]=1
    if 0<=j<46:
        R=min(82,14+9*j);t=np.arctan2((Y-128)/.3,X-cx);w=5+3*np.sin(5*t+f*.5);q=np.hypot(X-cx,(Y-128)/.3);S.f.h[(q<R+w)&(q>R-w)]=np.maximum(S.f.h[(q<R+w)&(q>R-w)],.86)
        if j<12:S.f.h[cir(cx,120,16-j)]=1
        if j>=24:
            k=j-24
            if k<14:S.f.h[(abs(X-cx-5*np.sin(Y*.1+f))<26*(1-k/16)*(1-.8*np.clip((132-Y)/126,0,1)**1.6))&(Y<134)&(Y>134-126*eo((k+1)/3))]=1
    S.f.step(f,1 if f<60 else 1.5);S.f.draw(im,FIREP)
    if 0<=j<40:arrow(im,cx,120,44,pi/2,STEEL,RED,1.7)
    hit(im,cx,122,j,FIREP,1.8,.4);hit(im,cx,96,j-25,FIREP,2.8,.9,12)
    if j==0:S.p.add(22,cx,124,7,5,(10,22),'px',FIREP)
    if j==25:S.p.add(54,cx,110,9,6,(12,28),'px',FIREP,14,20)
    if 0<=j<24:
        for i in range(8):a=i*TAU/8+f*.12;R=min(82,14+9*j);glint(im,cx+R*cos(a),128+R*.3*sin(a),10,(FIREP[2],FIREP[4]))
# YUZU: hielo
def yuz_h(im,f,S,cx,cy):
    for i in range(6):a=i*TAU/6+f*.3;crystal(im,cx-9+cos(a)*4,cy+sin(a)*4,14,7,a+pi/2)
    m=cir(cx-9,cy,6);sh3(im,m,MAR,1)
def yuz_t(im,f,S,cx,cy):ribs(im,f,cx-18,cy,(ICE[3],MAR[3]),2,9);[flake(im,cx-28-46*((f*.09+i/5)%1),cy+12*sin(i*2.3+f*.1),5*(1-.5*((f*.09+i/5)%1)),i+f*.2) for i in range(5)]
def yuz_s(im,f,S):   # flor de escarcha
    cx,cy=72,78;o=f-42
    if f<12:flake(im,cx,cy,44*eo(f/8),f*.12)
    if f>=8 and o<0:
        k=eo((f-8)/6)
        for i in range(8):a=i*TAU/8+.2;crystal(im,cx+cos(a)*9,cy+sin(a)*9,(44 if i%2 else 32)*k,15*k,a+pi/2)
        for i in range(8):a=i*TAU/8+.6;crystal(im,cx+cos(a)*4,cy+sin(a)*4,20*k,10*k,a+pi/2,MAR)
        flake(im,cx,cy,13*k,f*.05);glint(im,cx+(-24,20,4)[f//6%3],cy+(-18,-10,26)[f//6%3],(4,9,14,9,4,0)[f%6],(ICE[1],ICE[4]))
    hit(im,cx,cy,f-12,ICE,1.8)
    if f==12:S.p.add(18,cx,cy,7,2,(10,20),'px',ICE)
    if o==0:S.p.add(30,cx,cy,7,3,(10,22),'rock',ICE,22,22,.35,(3,6))
DRG=[(20,40,104),(40,96,190),(110,190,244),(176,226,255),(230,248,255),WH]
yuz_d=swapped(mi_u,RED=DRG,FIREP=ICE,GOLD=[(20,84,96),(50,160,164),(130,226,214),(190,248,234),(236,255,250),WH],fan=lambda *a,**k:None)
def yuz_u(im,f,S):
    yuz_d(im,f,S)
    for i,h in enumerate((24,42,60)):
        for z,x in enumerate(((60,104),(150,190),(84,132,176))[i]):
            j=f-h-z;crystal(im,x,150,(44+10*i)*eo((j+1)/4)*(1-cl((f-70)/6)),18,(-.12,.1,.02)[z]) if 0<=j else 0
            if j==0:S.p.add(8,x,144,5,6,(8,18),'px',ICE,8)
    if f<70 and f%2==0:S.p.add(1,112,8,1.5,-1.4,(28,40),'fl',ICE,100,6,.03,(3,5.6))
# TAMA: rayo morado
VOL=[(40,16,90),(96,44,190),(160,96,255),(206,164,255),(240,224,255),WH]
def boba(im,x,y,s,a=0):
    poly3(im,[(-.6,-.8),(.6,-.8),(.45,1),(-.45,1)],[(60,40,80),(200,170,190),(236,214,222),(250,238,240),WH,WH],1,a,s,x,y);im[pm(tr([(-.54,-.3),(.54,-.3),(.45,.95),(-.45,.95)],a,s,x,y))]=(206,170,226)
    for u,v in((-.25,.7),(.08,.75),(.3,.6),(-.05,.45)):q=tr([(u,v)],a,s,x,y)[0];im[cir(*q,s*.13+.4)]=(50,26,50)
    poly3(im,[(-.7,-.98),(.7,-.98),(.7,-.76),(-.7,-.76)],VOL,1,a,s,x,y);im[path(tr([(.1,-.9),(.3,-1.7)],a,s,x,y),max(.7,s*.08))]=(255,120,190)
def tam_h(im,f,S,cx,cy):
    boba(im,cx-12,cy,12,f*.35)
    for z in range(3):b=z*2.1+f*.9;zap(im,(cx-12+cos(b)*14,cy+sin(b)*14),(cx-12+cos(b+.8)*23,cy+sin(b+.8)*21),f*3+z,5,VOL)
def tam_t(im,f,S,cx,cy):
    for y in(-6,6):zap(im,(cx-26,cy+y),(cx-66,cy+y*1.4),f*2+y,5,VOL)
def tam_s(im,f,S):
    j=f-4
    if f<4:swirl(im,72,14,16*eo((f+1)/3),f*.5,VOL)
    if 0<=j<8:swirl(im,72,14,16*(1-j/9),f*.5,VOL);[zap(im,(72+d*4,14),(72+d*3,112),j//2*3+d,17,VOL,j<3 and d==0) for d in(-1,0,1)]
    hit(im,72,74,j,VOL,1.6);hit(im,72,116,j,VOL,1.3,.3)
    if j==0:S.p.add(20,72,76,6,2,(8,18),'px',VOL)
    if 5<=j<15:
        for z in range(3):r=random.Random(j//2*7+z);a=r.random()*TAU;zap(im,(72+cos(a)*12,76+sin(a)*20),(72+cos(a+.9)*32,76+sin(a+.9)*32),j//2+z*5,6,VOL)
def tam_u(im,f,S):   # esfera electrica gigante
    cx,cy=112,76;g=eo(f/16)*(1-cl((f-64)/4));HT=[24,38,52]
    if g>.05:
        R=(38+3*sin(f*.7)+9*max([0]+[1-(f-h)/6 for h in HT if 0<=f-h<6]))*g
        for z in range(7):b=z*TAU/7+f*.13;zap(im,(cx+cos(b)*R*.8,cy+sin(b)*R*.8),(cx+cos(b+.4)*R*1.75,cy+sin(b+.4)*R*1.45),f//2*7+z,10,VOL)
        r=np.hypot(X-cx,Y-cy);im[r<R+3]=VOL[0];m=r<R;v=.55+.25*np.sin(X*.16+f*.4+2*np.sin(Y*.12))+.2*np.sin(Y*.2-f*.5)-.35*(r/R)**2+.1;grad(im,m,np.clip(v,0,.999),VOL,.5)
        for z in range(3):b=z*2.1+f*.31;zap(im,(cx+cos(b)*R*.9,cy+sin(b)*R*.9),(cx-cos(b+.6)*R*.9,cy-sin(b+.6)*R*.9),f//2*5+z,14,VOL)
        im[cir(cx-R*.38,cy-R*.42,R*.13)]=WH
    for i,h in enumerate(HT):
        for z,(x,y) in enumerate(((30,132),(96,146),(156,142),(204,118))):
            j=f-h-z
            if 0<=j<6:zap(im,(cx,cy),(x,y),h+z*3+j//2,17,VOL,j<3)
            hit(im,x,y,j,VOL,1.1 if i<2 else 1.5,.6)
            if j==0:S.p.add(8,x,y,5,3,(8,18),'px',VOL)
    j=f-66;hit(im,cx,cy,j,VOL,3,.9,12)
    if j==0:S.p.add(50,cx,cy,10,2,(10,24),'px',VOL,20,20)
# MIKA: estrellas y cometa
def mik_h(im,f,S,cx,cy):star5(im,cx-10,cy,17,f*.45,GOLD,2);face(im,cx-10,cy,9)
def mik_t(im,f,S,cx,cy):[star5(im,cx-28-44*((f*.08+i/5)%1),cy+13*sin(i*2.3+f*.1),6*(1-.5*((f*.08+i/5)%1)),f*.3+i,(ORG,GOLD)[i%2]) for i in range(5)];ribs(im,f,cx-20,cy,(ORG[3],GOLD[3]),2,8)
def pompon(im,x,y,s,f,p):
    for i in range(14):a=i*TAU/14+.1*sin(f*.7);q=line((x,y),(x+cos(a)*s*(1 if i%2 else .8),y+sin(a)*s*(1 if i%2 else .8)),s*.13+.5);im[grow(q)]=p[0]
    for i in range(14):a=i*TAU/14+.1*sin(f*.7);q=line((x,y),(x+cos(a)*s*(1 if i%2 else .8),y+sin(a)*s*(1 if i%2 else .8)),s*.13+.5);im[q]=p[3] if i%2 else p[2]
def mik_s(im,f,S):
    g=eo(f/7)*(1-cl((f-40)/8));aura(im,g,ORG,f=f)
    for d in(-1,1):pompon(im,48+d*(27+3*sin(f*.5)),(66-20*abs(sin(f*.3+(d>0)*.8))),16*g,f,ORG if d<0 else GOLD)
    star5(im,48,17+2*sin(f*.3),12*g,.15*sin(f*.3),GOLD,2);rain(im,f,8,lambda im,x,y,s,i:star5(im,x,y,5*s+.6,y*.1,(GOLD,ORG)[i%2]),12,14,82,104,34)
def mik_u(im,f,S):   # cometa con carita
    HX,HY=118,122;j=f-26
    for i in range(12):r=random.Random(i);glint(im,r.uniform(6,216),r.uniform(4,70),(5,10,6,0)[(f//3+i)%4] if f<30 else 0,(GOLD[1],GOLD[4]))
    if j<0:
        k=(f/26)**1.6;x,y=HX-130*(1-k),HY-140*(1-k);comet(im,x,y,-.68,-.73,min(130,20+120*k),19,f,FIREP);star5(im,x,y,28,f*.25,GOLD,3);face(im,x,y,14)
        S.p.add(3,x,y,3,0,(10,22),'px',GOLD,10,10)
    else:
        g=eo(j/5)*(1-cl((j-30)/10));swirl(im,HX,140,84*g,j*.2,FIREP,.24,5,5)
        if j<34:
            for i in range(5):a=i*TAU/5+j*.09;R=(16+3.4*j);star5(im,HX+cos(a)*R,100+sin(a)*R*.6,13*(1-j/40),a+j*.2,(GOLD,ORG)[i%2],2)
        hit(im,HX,118,j,GOLD,3,.7,12);hit(im,HX,138,j-3,ORG,2.6,.3,12)
        if j==0:S.p.add(50,HX,122,9,7,(14,28),'px',GOLD,16);S.p.add(12,HX,122,7,6,(18,30),'st',GOLD,20,sz=(4,7))
        if 6<j<36 and j%3==0:S.p.add(1,112,140,2,4,(16,26),'st',ORG,90,4,.02,(3,5))
# SORA: gravedad y cristal
def sor_h(im,f,S,cx,cy):swirl(im,cx-10,cy,17,f*.4,SKY,1,3,4);crystal(im,cx-10,cy+12,24,11,.0,SKY)
def sor_t(im,f,S,cx,cy):[crystal(im,cx-28-42*((f*.08+i/4)%1),cy+5+11*sin(i*2.2+f*.1),12*(1-.5*((f*.08+i/4)%1)),6,f*.3+i,SKY) for i in range(4)];ribs(im,f,cx-18,cy,(SKY[3],SKY[2]),2,10)
def sor_s(im,f,S):   # pozo pequeno que aplasta
    cx=72;g=eo(f/8)*(1-cl((f-40)/7));swirl(im,cx,120,52*g,-f*.2,SKY,.3,4,6)
    for i in range(4):
        k=(f*.05+i/4)%1;m=ring(cx,30+86*k,(44-10*k)*g,2.4,.26)
        if g>.2:im[grow(m)]=SKY[0];im[m]=SKY[3]
    for i in range(6):a=i*TAU/6+f*.1;y=96-46*(1-cl((f-10)/8))+6*sin(f*.2+i);crystal(im,cx+40*cos(a)*g,y+9*sin(a),17*g,8*g,pi+.2*cos(a),SKY)
    hit(im,cx,92,f-16,SKY,1.8)
    if f==16:S.p.add(20,cx,96,6,3,(10,20),'rock',SKY,16,16,.3,(2,4.5))
def sor_u(im,f,S):
    cx,cy=112,82;c=cl((f-52)/5)**2;g=eo(f/14)*(1-c)
    if g>.04:
        swirl(im,cx,cy,96*g,-f*.17,[(10,14,50),SKY[0],SKY[1],SKY[2],SKY[3],SKY[4]],.62,4,7,.05);q=np.hypot(X-cx,(Y-cy)/.8);im[q<21*g+3]=SKY[4];im[q<21*g]=(8,10,34)
        for i in range(14):
            k=(f*.018+i*.618)%1;a=i*2.4-k*5-f*.05;R=(104-74*k)*g;crystal(im,cx+R*cos(a),cy+R*.62*sin(a)+8,(24-10*k)*g,(11-4*k)*g,a+f*.1,SKY if i%3 else LAV)
        for i in range(24):k=(f*.03+i*.383)%1;a=i*2.1-k*5;R=(110-86*k)*g;disc(im,cx+R*cos(a),cy+R*.62*sin(a),2 if i%3==0 else 1,WH)
    for i,h in enumerate((22,34,44)):
        if 0<=f-h<9:m=ring(cx,cy,100-10*(f-h),3.4,.64);im[grow(m)]=SKY[1];im[m]=WH
    j=f-57;hit(im,cx,cy,j,SKY,3.1,.8,12)
    if j>=0:
        for i in range(12):a=i*TAU/12+.1;k=eo((j+1)/4)*(1-cl((j-9)/7));crystal(im,cx+cos(a)*12,cy+sin(a)*9,(66 if i%2 else 46)*k,(18 if i%2 else 13)*k,a+pi/2,SKY)
        if j==0:S.p.add(48,cx,cy,9,3,(12,26),'rock',SKY,14,14,.25,(2.5,5.5))
# RIN: guitarra
GUI=[(50,8,20),(140,16,36),(222,34,54),(255,96,96),(255,190,180),WH]
def guitar(im,x,y,s,a,f=0):
    T=lambda q:tr(q,a,s,x,y);sh3(im,pm(T([(.35,-.1),(2.1,-.075),(2.1,.075),(.35,.1)])),WOOD,1);sh3(im,pm(T([(2.05,-.16),(2.5,-.26),(2.62,-.02),(2.45,.18),(2.05,.13)])),GUI,1)
    sh3(im,pm(T([(-1.0,-.55),(-.4,-.42),(.15,-.72),(.68,-.95),(.42,-.38),(.5,.28),(.72,.62),(.1,.5),(-.45,.45),(-1.05,.75),(-.8,.08)])),GUI,3);sh3(im,pm(T([(-.55,-.2),(.2,-.3),(.28,.22),(-.5,.24)])),[(20,14,20),(236,232,240),WH,WH,WH,WH],1)
    for u in(-.3,.05):im[pm(T([(u-.05,-.17),(u+.06,-.17),(u+.06,.17),(u-.05,.17)]))]=(24,18,26)
    for v in(-.05,0,.05):im[path(T([(-.5,v),(1.3,v+.02*sin(f*2+v*40)),(2.1,v)]),.45)]=(250,240,220)
def rin_h(im,f,S,cx,cy):
    for i in range(4):r=np.hypot((X-cx+4+i*11)/.42,Y-cy);R=22-i*4;m=(r<R)&(r>R-4.4)&(X>cx-10-i*11);im[grow(m)]=GUI[0];im[m]=(GUI[3],GUI[2],GOLD[3],GUI[2])[i]
def rin_t(im,f,S,cx,cy):[note(im,cx-46-22*((f*.09+i/3)%1),cy+10*sin(i*2.2+f*.1),6,(GUI,GOLD)[i%2],i%2) for i in range(3)];[zap(im,(cx-8,cy+d),(cx-64,cy+d*2),f*2+d,4,GUI) for d in(-4,5)]
def rin_s(im,f,S):   # nota sonica
    j=f-10
    if j<0:k=(f+1)/11;note(im,-6+78*k,20+52*k*k,15,GUI,1,.4*sin(f))
    for z in range(4):
        q=j-z*2.4
        if 0<=q<10:m=ring(72,72,6+5.4*q,4.4-.35*q);im[grow(m)]=GUI[0];im[m]=(GUI[3],GOLD[3],GUI[4],WH)[z]
    hit(im,72,72,j,GUI,1.4)
    if j==0:S.p.add(18,72,72,6,2,(9,18),'px',GUI)
    if 0<=j<16:[note(im,72+(20+2.4*j)*cos(i*TAU/5+.4),72+(16+2*j)*sin(i*TAU/5+.4),8*(1-j/18),(GUI,GOLD)[i%2],i%2) for i in range(5)]
def rin_u(im,f,S):   # guitarra gigante dispara laser
    g=gg(f,82,9);cy=80;on=26<=f<64;ch=cl((f-8)/18);sk=2*sin(f*2.9) if on else 0;x0=92
    if g<.04:return
    for d in(-1,1):   # bocinas
        y=cy+d*47;b=box(im,2-60*(1-g),y-22,38-60*(1-g),y+22,[(14,10,18),(34,28,42),(56,48,66),(80,70,92),(110,100,124),WH],2);pu=2*abs(sin(f*.8)) if f>8 else 0
        for q,R in((-9,7),(9,10)):c=cir(20-60*(1-g),y+q,R+pu*.6);im[c]=GUI[1];im[cir(20-60*(1-g),y+q,R*.62+pu*.6)]=(20,14,22);im[cir(20-60*(1-g),y+q,R*.25)]=GUI[3]
    if on:
        q=f-26;w=(22+3*sin(f*2.1)+8*max([0]+[1-(f-h)/4 for h in(28,36,44,52,60) if 0<=f-h<4]))*eo((q+1)/3)*(1-cl((f-60)/4));wy=cy+5*np.sin(X*.07-f*.9);u=abs(Y-wy)/max(w,1);m=(X>x0)&(u<1+.1*np.sin(X*.2-f*1.8));v=1-u*.95+.15*np.sin(X*.13-f*1.5+Y*.3);grad(im,m,np.clip(v,0,.999),GUI[1:],.4)
        for i in range(3):yy=cy+(w+7)*np.sin(X*.09-f*.7+i*2.1);m=(X>x0+4)&(abs(Y-yy)<1.4);im[m]=(GOLD[3],WH,GUI[4])[i]
        if f%3==0:S.p.add(2,x0+40+f*7%110,cy,3,1,(9,18),'px',GUI,10,20,0)
        for i in range(3):x=(x0+((f*6+i*46)%132));note(im,x,cy+(-1)**i*(w+12),7,(GOLD,GUI)[i%2],i%2)
    guitar(im,40-70*(1-g)+sk,cy+2,29*g,0+.02*sin(f*2) if on else -.1*(1-ch),f)
    if 8<f<26:
        for i in range(8):k=(f*.1+i/8)%1;b=i*2.4;d=44*(1-k);disc(im,x0+10+cos(b)*d,cy+sin(b)*d,2,GUI[3] if i%2 else GOLD[3])
        q=cir(x0+12,cy,3+12*ch+sin(f*2));im[grow(q)]=GUI[2];im[q]=WH
    for i,h in enumerate((28,36,44,52,60)):hit(im,(150,186,166,196,170)[i],(66,92,104,60,80)[i],f-h,GUI,1.4 if i<4 else 2.5);(S.p.add(14 if i<4 else 40,(150,186,166,196,170)[i],80,7,2,(9,20),'px',GUI,4,14) if f==h else 0)
# MARY: celestial
CEL=[(60,90,170),(110,170,226),(170,226,240),(236,240,220),(255,250,226),WH]
CC=[(255,226,130),(130,240,232),(255,176,214),(206,180,255)]
def mar_h(im,f,S,cx,cy):
    c=CC[f//3%4];q=cir(cx-4,cy,7);im[grow(grow(q))]=c;im[grow(q)]=WH;im[q]=WH;glint(im,cx-4,cy,20+5*(f%2),(c,WH));halo(im,cx-4,cy-13,8,GOLD,2.2,.4)
def mar_t(im,f,S,cx,cy):
    for i in range(9):k=(f*.09+i/9)%1;x,y=cx-12-54*k,cy+9*sin(i*2.1+k*6);(glint(im,x,y,9*(1-k)+2,(CC[i%4],WH)) if i%2 else disc(im,x,y,2,CC[(i+f//3)%4]))
    for d in(-1,1):petal(im,cx-24-6*sin(f*.4),cy+d*(9+3*sin(f*.6)),7,pi/2+d*.6,[CEL[0],CEL[2],WH,WH,WH,WH])
def feat(im,x,y,s,a):petal(im,x,y,s,a,[CEL[0],CEL[2],(240,248,255),WH,WH,WH],.7)
def mar_s(im,f,S):   # tres rayos del cielo
    for i,x in enumerate((60,164,112)):
        h=6+i*6;j=f-h;z=1 if i<2 else 1.4
        if -5<=j<0:halo(im,x,12,22*eo((j+6)/4)*z,GOLD,3,.32);halo(im,x,142,20*eo((j+6)/4)*z,GOLD,2,.28)
        if 0<=j<12:
            beam(im,x,15*z*(1-j/12)**.7,12,144,f,GOLD);[zap(im,(x+d*8,12),(x+d*4,142),h+j//2+d,13,GOLD,j<3 and d==0) for d in(-1,0,1)] if j<7 else 0;halo(im,x,12,22*z*(1-j/14),GOLD,3,.32)
        hit(im,x,140,j,GOLD,1.7*z,.34)
        if j==0:S.p.add(18,x,138,6,6,(10,20),'px',GOLD,6);S.p.add(4,x,70,3,2,(20,30),'pet',[CEL[0],CEL[2],WH,WH,WH,WH],10,20,.05,(4,6))
def wing(im,x,y,s,d,fl,p=CEL):
    for i in range(9):
        a=-1.0+i*.21+fl*.16*(1+i*.12);L=s*(1.25-abs(i-2)*.085);ux,uy=cos(a)*d,sin(a);b0=(x+d*s*.08,y+i*s*.035);m=pm([(b0[0],b0[1]-s*.06),(b0[0]+ux*L*.65-uy*d*s*.1,b0[1]+uy*L*.65-abs(ux)*s*.1),(b0[0]+ux*L,b0[1]+uy*L),(b0[0]+ux*L*.7,b0[1]+uy*L*.7+s*.1),(b0[0],b0[1]+s*.08)]);sh3(im,m,[p[0],p[1],p[3] if i%2 else WH,WH,WH,WH],max(1,int(s*.03)))
def mar_u(im,f,S):   # espada celestial alada: 3 tajos y columna
    cx=112;g=eo(f/12)*(1-cl((f-72)/8));HT=[24,33,42,56]
    if g<.03:return
    if f<54:
        i=sum(f>=h-4 for h in HT[:3]);a=[0,2.2,-2.2,.0][i];pr=[0,0,2.2,-2.2][i];h=HT[i-1] if i else 0;t=eo((f-h+4)/5) if i else 1;ang=pr+(a-pr)*t
        if i==3 and f>47:ang=-2.2+(2.2)*eo((f-47)/5)
        y=66-60*(1-g)+3*sin(f*.2)
        for d in(-1,1):wing(im,cx,y-6,58*g,d,sin(f*.3))
        sword(im,cx,y,62*g,ang,[CEL[0],GOLD[1],GOLD[2],WH,WH,WH],GOLD);halo(im,cx,y-40*g if abs(ang)>.5 else y-70*g,16*g,GOLD,3,.34)
    else:
        k=cl((f-54)/2);y=20+66*k
        if 56<=f<70:beam(im,cx,36*(1-(f-56)/15)**.6,0,148,f,[GOLD[0],GOLD[2],GOLD[3],GOLD[4],WH,WH])
        for d in(-1,1):wing(im,cx,y-26,54*g,d,sin(f*.3)*.6)
        sword(im,cx,y-6,66*g,pi,[CEL[0],GOLD[1],GOLD[2],WH,WH,WH],GOLD)
    for i,h in enumerate(HT[:3]):slash(im,cx,86,(72,72,80)[i],24,(-2.9,6.0,-2.9)[i],(.3,2.9,.4)[i],f-h,[CEL[0],GOLD[1],GOLD[3],GOLD[4],WH,WH],.72,3,11);hit(im,(150,74,112)[i],(100,100,112)[i],f-h-1,GOLD,1.5);(S.p.add(14,(150,74,112)[i],100,7,3,(10,22),'px',GOLD,10) if f==h+1 else 0)
    j=f-56;hit(im,cx,140,j,GOLD,3,.38,12)
    if j==0:S.p.add(48,cx,136,8,8,(14,28),'px',GOLD,30)
    if f%2==0 and 6<f<68:S.p.add(1,cx,30,2,-1,(28,42),'pet',[CEL[0],CEL[2],WH,WH,WH,WH],80,16,.02,(3.6,6))
# RIDER: katana carmesi
def kat(im,x,y,L,a):
    m=pm(tr([(-.03,0),(.05,0),(.07,-.5),(.02,-1),(-.05,-.86),(-.03,-.5)],a,L,x,y));sh3(im,m,[CRIM[0],CRIM[2],STEEL[3],WH,WH,WH],1);im[pm(tr([(-.03,0),(.0,0),(.02,-.5),(.0,-.9),(-.05,-.86),(-.03,-.5)],a,L,x,y))]=CRIM[3]
    g=path(tr([(-.12,.01),(.13,.01)],a,L,x,y),L*.022+.8);h=path(tr([(.01,.03),(-.02,.3)],a,L,x,y),L*.026+.8);im[grow(g|h)]=CRIM[0];im[h]=CRIM[1];im[h&((X+Y).astype(int)%4<2)]=(236,230,236);im[g]=GOLD[3]
def rid_h(im,f,S,cx,cy):
    S.f.h[:]=0;m,d,_=cres(cx-20,cy,28,15,-1.4,1.4,1,1.1);im[grow(grow(m))]=CRIM[0];im[grow(m)]=CRIM[1];im[m]=CRIM[2];im[m&(d<.68)]=CRIM[3];im[m&(d<.42)]=FIREP[4];im[m&(d<.24)]=WH
    for i in range(6):y=cy-22+i*9;L=12+10*sin(f*1.3+i*2);q=pm([(cx-10-abs(i-2.5)*4,y-3),(cx-16-L-abs(i-2.5)*4,y+2*sin(f+i)),(cx-10-abs(i-2.5)*4,y+4)]);im[q]=(CRIM[2],FIREP[2])[i%2]
def rid_t(im,f,S,cx,cy):
    for i in range(7):k=(f*.1+i/7)%1;disc(im,cx-26-42*k,cy+18*sin(i*2.1+k*2),2 if k<.6 else 1,(FIREP[4],CRIM[3])[i%2])
def rcut(im,x,y,a,L,j,w=9):
    if not 0<=j<9:return
    d=(cos(a)*L,sin(a)*L);t=taper((x-d[0],y-d[1]),(x+d[0],y+d[1]),w*[.8,1.2,1,.8,.6,.46,.34,.24,.16][j]);im[t<1.5]=CRIM[0];im[t<1.15]=CRIM[2];im[t<.8]=CRIM[3];im[t<.48]=WH
def rid_s(im,f,S):   # 6 tajos
    for i,(x,y,a) in enumerate(((70,90,-.6),(154,82,.5),(110,70,-1.2),(86,112,.2),(144,110,-.4),(112,88,-.75))):
        j=f-3-i*4;z=1 if i<5 else 1.8;rcut(im,x,y,a,46*z,j,9*z);hit(im,x,y,j,CRIM,1*z)
        if j==0:S.p.add(int(9*z),x,y,6*z,2,(8,18),'px',CRIM)
    slash(im,112,88,66,26,-2.7,.8,f-24,CRIM,.8,3,11)
def rid_u(im,f,S):   # corte del instante
    cx,cy=112,80;N=(20,4,14);k=eo(f/8)*(1-cl((f-54)/5))
    if k>.02:
        e=np.clip(np.minimum(X,W-1-X)/26,0,1);m=(abs(Y-cy)<62*k)&(NOI<e+.03);im[m]=N;im[m&(abs(Y-cy)>62*k-2.6)]=CRIM[2];q=m&cir(cx,62,36);im[q]=CRIM[1];im[q&cir(cx,62,33)]=CRIM[2];im[q&cir(cx-6,56,26)]=CRIM[3]
        for i in range(3):yy=96+i*13+4*np.sin(X*.05+f*.05*(i+1)+i);im[m&(abs(Y-yy)<1.2)]=CRIM[1]
        for i in range(12):r=random.Random(i);x,y=(r.uniform(0,224)+f*1.6)%224,20+(r.uniform(0,120)+f*1.3)%120;(petal(im,x,y,4.4,f*.15+i,CRIM,max(.35,abs(cos(f*.2+i)))) if abs(y-cy)<58*k else 0)
    if 4<f<16:kat(im,cx-34+20*eo((f-4)/6),118-10*eo((f-4)/6),86,.9);glint(im,cx+34,cy-20+0,(f-4)*5 if f<12 else 0,(CRIM[2],CRIM[4]))
    for i in range(8):
        r=random.Random(i+9);x,y=cx+r.uniform(-52,52),cy+r.uniform(-30,30);rcut(im,x,y,(-.7,.6,-1.2,.15,-.35,1.0,-.9,.35)[i],72,f-17-i*3,9);hit(im,x,y,f-17-i*3,CRIM,.8)
        if f==17+i*3:S.p.add(6,x,y,6,1,(8,16),'px',CRIM)
    j=f-54
    if j>=0:
        if j<20:
            w=[18,38,34,30,26,22,18,15,12,10,8,7,6,5,4,3.4,2.8,2.2,1.6,1][j];t=taper((-10,146),(234,14),w);n=.14*np.sin(X*.5+Y*.2+j);im[t<1.34+n]=CRIM[0];im[t<1.06+n]=CRIM[2];im[t<.8]=CRIM[3];im[t<.6]=FIREP[4];im[t<.44]=WH
        hit(im,cx,cy,j,CRIM,3.2,.8,12)
        if j==1:S.p.add(60,cx,cy,10,3,(12,28),'px',CRIM,40,20);S.p.add(14,cx,cy,7,3,(18,30),'pet',CRIM,40,20,.1,(4,7))
def gen(w):
    if w=='pip':tproj(w,VIP,7);E_(w,24,pip_s);U_(w,78,pip_u)
    if w=='nori':shot(w,nor_h,nor_t,PINK,'ht');ally(w,nor_s);U_(w,80,nor_u)
    if w=='kiko':shot(w,kik_h,kik_t,RED);E_(w,50,kik_s);U_(w,74,kik_u)
    if w=='yuzu':shot(w,yuz_h,yuz_t,ICE,'fl');E_(w,54,yuz_s);U_(w,80,yuz_u)
    if w=='tama':shot(w,tam_h,tam_t,VOL);E_(w,24,tam_s);U_(w,78,tam_u)
    if w=='mika':shot(w,mik_h,mik_t,GOLD,'st');ally(w,mik_s);U_(w,74,mik_u)
    if w=='sora':shot(w,sor_h,sor_t,SKY,'rock');E_(w,50,sor_s);U_(w,76,sor_u)
    if w=='rin':shot(w,rin_h,rin_t,GUI);E_(w,34,rin_s);U_(w,82,rin_u)
    if w=='mary':shot(w,mar_h,mar_t,GOLD);make(w,'s',224,160,44,mar_s);U_(w,82,mar_u)
    if w=='rider':shot(w,rid_h,rid_t,CRIM);make(w,'s',224,160,42,rid_s);U_(w,82,rid_u)
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
