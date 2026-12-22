exec(open('./srlib.py').read())
BREAD=[(90,44,16),(160,88,34),(214,140,62),(244,190,110),(255,226,170),WH]
COF=[(44,22,14),(92,50,28),(142,86,48),(196,138,86),(238,204,160),WH]
SIL=[(50,50,70),(120,124,150),(190,196,214),(232,236,246),WH,WH]
BLK=[(14,12,20),(36,34,48),(62,60,80),(96,94,118),(150,150,176),WH]
CORAL=[(110,24,50),(200,60,84),(250,120,120),(255,176,160),(255,222,206),WH]
def girasol(im,x,y,R,a):
    for r_,o,p in((1,0,SUN),(.86,.2,GOLD)):
        for i in range(12):b=a+i*TAU/12+o;petal(im,x+cos(b)*R*.66*r_,y+sin(b)*R*.66*r_,R*.42*r_,b+pi/2,p,.55)
    m=cir(x,y,R*.44);sh3(im,m,[(50,24,10),(92,50,22),(134,80,36),(170,110,54),WH,WH],max(1,int(R*.06)));im[m&((X.astype(int)+Y.astype(int))%4==0)]=(60,30,12)
# SOFIA
def gi_h(im,f,S,cx,cy):girasol(im,cx-11,cy,17,f*.35)
def gi_t(im,f,S,cx,cy):[petal(im,cx-28-44*((f*.08+i/7)%1),cy+13*sin(i*2.3+f*.1),5.5*(1-.5*((f*.08+i/7)%1)),f*.3+i,SUN) for i in range(7)]
def gi_s(im,f,S):
    g=eo(f/8)*(1-cl((f-40)/8));aura(im,g,SUN,f=f)
    for d,h in((-1,46),(1,38)):
        x=48+d*30;y=112-h*g;im[grow(path([(x,112),(x+2*sin(f*.2),y)],1.6))]=LEAF[0];im[path([(x,112),(x+2*sin(f*.2),y)],1.6)]=LEAF[2];leaf(im,x+6*d,104-h*.25*g,8*g+.3,d*1.1);girasol(im,x+2*sin(f*.2),y,15*g+.2,.1*sin(f*.2))
    sun(im,48,20,10*g+.1,f*.08,SUN,1);rain(im,f,10,lambda im,x,y,s,i:petal(im,x,y,4.6*s+.5,y*.1,SUN),10,16,80,100,40)
def gi_u(im,f,S):   # campo de girasoles con sol
    g=gg(f,82,10,10);cx=112
    if g<.03:return
    for i in range(14):b=f*.02+i*TAU/14;L=(72 if i%2 else 56)*g;im[pm([(cx+cos(b-.1)*24,50+sin(b-.1)*24),(cx+cos(b)*L,50+sin(b)*L),(cx+cos(b+.1)*24,50+sin(b+.1)*24)])]=SUN[3] if i%2 else SUN[4]
    sun(im,cx,52+70*(1-g),26*g+.1,f*.04,SUN,1,12)
    for rw,(y0,s,n,h) in enumerate(((132,9,11,24),(142,13,8,30),(152,18,6,34))):
        for i in range(n):
            x=cx+(i-(n-1)/2)*200/n+(rw%2)*4;k=eo((f-5-rw*4-abs(i-n/2))/9)*g;sw=3*sin(f*.12+x*.03)
            if k>.05:q=path([(x,y0+8),(x+sw,y0-h*k)],1.4+rw*.4);im[grow(q)]=LEAF[0];im[q]=LEAF[2];leaf(im,x+5,y0-h*.2*k,(5+rw*2)*k,1.1);leaf(im,x-5,y0-h*.35*k,(5+rw*2)*k,-1.1);girasol(im,x+sw,y0-h*k,s*k,.08*sin(f*.15+i))
    rain(im,f,20,lambda im,x,y,s,i:petal(im,x,y,5.4*s+.5,y*.1,SUN),14,14,210,120,10,22);hit(im,cx,52,f-24,SUN,2.2,1,10)
# PAOLA
def bdisco(im,x,y,R,f):
    m=cir(x,y,R);sh3(im,m,SIL,max(1,int(R*.15)))
    v=np.clip((Y-y)/max(R,1),-.99,.99);u=np.clip((X-x)/np.maximum(R*np.sqrt(1-v*v),1),-.99,.99);a=np.floor((np.arcsin(u)+f*.09)*4.2);b=np.floor(np.arcsin(v)*4.2);k=(a*7+b*13+f//3)%11
    for q,c in((0,PINK[3]),(3,SKY[3]),(5,GOLD[3]),(7,LAV[3]),(9,WH)):im[m&(k==q)&(np.hypot(X-x,Y-y)<R-1.5)]=c
    fa=(np.arcsin(u)+f*.09)*4.2;fb=np.arcsin(v)*4.2;im[m&((fa-np.floor(fa)<.2)|(fb-np.floor(fb)<.2))&(np.hypot(X-x,Y-y)<R-1)]=SIL[1]
def di_h(im,f,S,cx,cy):bdisco(im,cx-13,cy,14,f*2);glint(im,cx-18,cy-6,12+5*(f%2),(PINK[2],WH))
def di_t(im,f,S,cx,cy):
    for i in range(4):im[line((cx-72,cy-14+i*9),(cx-26,cy-7+i*5),1.4)]=RB[(i+f//3)%6][3]
def di_s(im,f,S):   # dos reflejos
    x,y=74,78;bdisco(im,74,22,17*eo(f/6)*(1-cl((f-24)/6))+.1,f*2)
    for h,x0,p in((7,20,PINK),(15,128,SKY)):
        j=f-h
        if 0<=j<9:t=taper((74,22),(x0,16),1);q=pm([(70,26),(78,26),(x+16*(1-j/9),y+30),(x-16*(1-j/9),y+30)]);im[q&(BAY<.75)]=p[3];im[line((74,26),(x,y+16),2.6*(1-j/10))]=WH
        hit(im,x,y,j,p,1.6)
        if j==0:S.p.add(14,x,y,6,2,(9,18),'px',p)
def di_u(im,f,S):   # bola gigante, pista y reflectores
    g=gg(f,80);cx=112;y=48-90*(1-g);HT=[24,36,50]
    if g<.03:return
    for r in range(4):   # pista
        for c in range(10):
            y0,y1=122+r*9,122+(r+1)*9-1;f0,f1=.62+r*.11,.62+(r+1)*.11;x=lambda k,z:cx+(k-5)*21*z*g;p=RB[(c*2+r*3+f//5)%6]
            im[pm([(x(c,f0),y0),(x(c+1,f0)-1,y0),(x(c+1,f1)-1,y1),(x(c,f1),y1)])]=p[3] if (c+r+f//5)%3 else p[1]
    if f>10:
        for i in range(6):b=pi/2+(i-2.5)*.42+.22*sin(f*.1+i);p=RB[(i+f//10)%6];m=pm([(cx+cos(b)*20,y+sin(b)*20),(cx+cos(b-.09)*150,y+sin(b-.09)*150),(cx+cos(b+.09)*150,y+sin(b+.09)*150)]);im[m&(BAY<.5)&(Y<126)]=p[3]
    im[line((cx,0),(cx,y-30),1)]=SIL[2];bdisco(im,cx,y,32*g+.1,f);[glint(im,cx+(-16,14,-4,20)[i],y+(-12,6,16,-14)[i],(6,14,20,12,0,0)[(f//2+i*2)%6],(LAV[1],WH)) for i in range(4)]
    for q,h in enumerate(HT):
        for z,(x,yy) in enumerate(((36,108),(90,122),(140,120),(190,104))):
            j=f-h-z*2;p=RB[(q+z*2)%6]
            if 0<=j<7:m=taper((cx,y),(x,yy),6*(1-j/8));im[line((cx,y),(x,yy),4*(1-j/8))]=p[2];im[line((cx,y),(x,yy),2*(1-j/8))]=WH
            hit(im,x,yy,j,p,1.2 if q<2 else 1.7,.7);(S.p.add(7,x,yy,5,3,(9,18),'px',p) if j==0 else 0)
# LUCIA
def botiq(im,x,y,s,op=0):
    if op:sh3(im,pm(tr([(-1.1,-.1),(1.1,-.1),(1.1,-.75),(-1.1,-.75)],0,s,x,y-s*.5)),RED,2)
    sh3(im,path(tr([(-.4,-.62),(-.4,-.92),(.4,-.92),(.4,-.62)],0,s,x,y),s*.07+.5),SIL,1) if not op else 0
    box(im,x-s*1.1,y-s*.62,x+s*1.1,y+s*.72,[(120,120,140),(206,206,220),(246,246,250),WH,WH,WH],2);im[cir(x,y+s*.04,s*.48)]=RED[3];plus(im,x,y+s*.04,s*.36,[RED[3],WH,WH,WH,WH,WH])
def cu_h(im,f,S,cx,cy):curita(im,cx-13,cy,18,f*.4)
def cu_t(im,f,S,cx,cy):[plus(im,cx-32-40*((f*.08+i/4)%1),cy+12*sin(i*2.3+f*.1),6*(1-.4*((f*.08+i/4)%1)),(PINK,RED)[i%2]) for i in range(4)];ribs(im,f,cx-22,cy,(WH,PINK[3]),2,7)
def cu_s(im,f,S):   # vendaje que envuelve
    g=1-cl((f-40)/8);aura(im,eo(f/8)*g,PINK,f=f);n=int(70*eo(f/18)*(1 if f<40 else g))
    for fr in(0,1):
        pts=[(48+27*cos(i*.27),108-i*.86+5*sin(i*.27)) for i in range(n)]
        for i in range(1,len(pts)):
            if (sin(i*.27)>0)==bool(fr):q=line(pts[i-1],pts[i],3.6);im[q]=(206,196,210) if not fr else WH;
        for i in range(1,len(pts)):
            if (sin(i*.27)>0)==bool(fr) and i%5==0:x,y=pts[i];im[line((x-1,y-3),(x+1,y+3),.6)]=(190,170,190)
    if f>14:curita(im,48,26,17*eo((f-14)/6)*g+.2,-.35+.1*sin(f*.3))
    rain(im,f,14,lambda im,x,y,s,i:(heart(im,x,y,5*s+.6) if i%2 else plus(im,x,y,5*s+.5,PINK)),10,14,82,100,40)
def cu_u(im,f,S):   # ambulancia
    g=eo(f/16);o=cl((f-72)/9)**2;x=-70+182*g+150*o;y=108;b=abs(sin(f*.5))*(1.4 if g<1 or o else .4);y-=b;si=f//4%2
    if f>4:
        for d,p in((-1,RED),(1,SKY)):
            if (d>0)==bool(si):m=pm([(x-8,y-44),(x+d*110,y-92),(x+d*110,y-26)]);im[m&(BAY<.45)]=p[3]
    for i in range(3):k=(f*.03+i/3)%1;halo(im,x,142,(30+66*k)*min(1,g)*(1-o),PINK,3*(1-k)+1,.18)
    sh3(im,pm([(x-62,y-38),(x+22,y-38),(x+22,y+28),(x-62,y+28)]),SIL,3);sh3(im,pm([(x+22,y-26),(x+42,y-26),(x+58,y+2),(x+62,y+28),(x+22,y+28)]),SIL,3);sh3(im,pm([(x+28,y-20),(x+40,y-20),(x+50,y+2),(x+28,y+2)]),SKY,2)
    im[pm([(x-62,y+8),(x+59,y+8),(x+60,y+14),(x-62,y+14)])]=RED[3];plus(im,x-22,y-14,16,RED);box(im,x-16,y-46,x-2,y-38,(RED if si else SKY),1);im[cir(x+58,y+20,3)]=GOLD[4]
    for a in(-38,38):q=cir(x+a,y+30,12);sh3(im,q,BLK,2);im[cir(x+a,y+30,5)]=SIL[3];c=f*.5 if g<1 or o else 0;im[line((x+a-5*cos(c),y+30-5*sin(c)),(x+a+5*cos(c),y+30+5*sin(c)),.8)]=SIL[1]
    if 18<f<72:   # latido
        k=(f-18)*6;pts=[(12,24),(70,24),(80,14),(90,40),(100,4),(110,34),(118,24),(212,24)];m=path(pts,1.5)&(X<k)&(X>k-230);im[grow(m)]=PINK[1];im[m]=WH
    rain(im,f,18,lambda im,x,y,s,i:(plus(im,x,y,7*s+.5,(RED,LEAF)[i%3>0]) if i%2 else heart(im,x,y,6*s+.6)),16,14,210,130,30,22);hit(im,x-22,y-14,f-20,PINK,2.2,1,10)
# MARGARITA
def pan(im,x,y,s,a):
    T=lambda q:tr(q,a,s,x,y);m=pm(T([(-1.3+.0,0),(-1.05,-.45),(-.4,-.62),(.4,-.62),(1.05,-.45),(1.3,0),(1.05,.42),(.4,.55),(-.4,.55),(-1.05,.42)]));sh3(im,m,BREAD,max(1,int(s*.12)))
    for u in(-.65,-.05,.55):im[path(T([(u-.14,.3),(u+.18,-.38)]),s*.09+.4)]=BREAD[4]
def rod(im,x,y,s,a):
    T=lambda q:tr(q,a,s,x,y)
    for d in(-1,1):sh3(im,path(T([(d*.9,0),(d*1.4,0)]),s*.12+.4),RED,1)
    sh3(im,pm(T([(-.95,-.34),(.95,-.34),(.95,.34),(-.95,.34)])),WOOD,2)
def ho_h(im,f,S,cx,cy):pan(im,cx-15,cy,15,f*.4)
def ho_t(im,f,S,cx,cy):
    for i in range(9):k=(f*.08+i/9)%1;disc(im,cx-30-40*k,cy+11*sin(i*2.3+k*3),3 if k<.4 else 2,(BREAD[4],BREAD[3],WH)[i%3])
def ho_s(im,f,S):   # rodillo en la cabeza
    x,y=74,78;j=f-9
    if j<0:k=((f+1)/10)**1.5;rod(im,x-14,y-54+30*k,27,-1.0+1.0*k);[im.__setitem__(line((x-30+z*14,y-80+20*k),(x-30+z*14,y-60+30*k),1),BREAD[4]) for z in range(3)]
    elif j<18:rod(im,x-14*0,y-22-(4*abs(sin(j*.8))*max(0,1-j/10)),27,.1*sin(j*1.5)*max(0,1-j/10))
    hit(im,x,y-8,j,GOLD,1.9)
    if j==0:S.p.add(20,x,y-8,7,3,(12,24),'blob',[BREAD[2],BREAD[4],WH,WH,WH,WH],16,6,.05,(1.6,3.6))
    if 4<=j<30:[star5(im,x+30*cos(i*TAU/4+j*.3),y-40+7*sin(i*TAU/4+j*.3),6,j*.2,GOLD) for i in range(4)]
def ho_u(im,f,S):   # horno de piedra con panes
    g=gg(f,82,10,10);cx=112
    if g<.03:return
    m=(np.hypot((X-cx)/(66*g),(Y-150)/(92*g))<1)&(Y<150);sh3(im,m,[(70,36,30),(150,80,60),(196,116,86),(230,160,120),WH,WH],3)
    r=((Y-20)//11).astype(int);bk=(((Y-20)%11<1.4)|(((X+(r%2)*9)%18)<1.4))&m&(np.hypot((X-cx)/(66*g-3),(Y-150)/(92*g-3))<1);im[bk]=(116,58,46)
    box(im,cx+22,66-26*g+20,cx+38,90,[(70,36,30),(150,80,60),(196,116,86),WH,WH,WH],2) if g>.9 else 0
    d=(np.hypot((X-cx)/(34*g),(Y-142)/(42*g))<1)&(Y<142);dd=(np.hypot((X-cx)/(40*g),(Y-142)/(49*g))<1)&(Y<145);im[grow(dd)]=(60,30,26);im[dd]=SIL[2];im[d]=(50,14,10);q=(X-cx)/34;h=142-(20+8*np.sin(X*.3+f*.8)+6*np.sin(X*.17-f*.6))*(1-q*q);im[d&(Y>h)]=FIREP[2];im[d&(Y>h+6)]=FIREP[3];im[d&(Y>h+12)]=FIREP[4]
    for i in range(3):   # vapor
        k=(f*.02+i/3)%1;im[path([(cx+30+(i-1)*4+5*sin(z*1.1+f*.2),54-24*k-z*4) for z in range(5)],1.6*(1-k)+.4)]=WH
    for i in range(12):
        t=f-14-i*4.2;r=random.Random(i);tx,ty=24+(i*67%180),r.uniform(100,136)
        if 0<=t<18:k=t/18;pan(im,cx+(tx-cx)*k,118+(ty-118)*k-86*sin(pi*k),11,t*.25*(1 if i%2 else -1));
        if 18<=t<26 and f<72:heart(im,tx,ty-3*(t-18),7*(1-(t-18)/9)+1);plus(im,tx+12,ty-6-3*(t-18),6*(1-(t-18)/9)+.6,BREAD)
    S.p.add(1,cx,120,2,4,(16,26),'px',FIREP,24,4) if 6<f<70 else 0;hit(im,cx,112,f-14,FIREP,2,1,10)
# NADIA
def canon(im,x,y,s,a,f,ch):
    T=lambda q:tr(q,a,s,x,y);sh3(im,pm(T([(-1.3,-.36),(.1,-.44),(.3,-.26),(1.5,-.24),(1.5,.24),(.3,.26),(.1,.44),(-1.3,.36)])),BLK,2);sh3(im,pm(T([(-1.1,.3),(-.7,.3),(-.8,.95),(-1.15,.95)])),BLK,1);sh3(im,pm(T([(-.9,-.36),(-.1,-.4),(-.1,-.62),(-.9,-.58)])),PLAS if 0 else ORG,1)
    for i in range(4):q=pm(T([(.4+i*.27,-.3),(.52+i*.27,-.3),(.52+i*.27,.3),(.4+i*.27,.3)]));im[q]=ORG[4 if ch>i/4 else 1]
    im[pm(T([(-1.0,-.06),(.1,-.06),(.1,.08),(-1.0,.08)]))]=ORG[3]
def plasma(im,x,y,R,f):
    for i in range(3):a=f*.5+i*2.1;zap(im,(x+cos(a)*R*.6,y+sin(a)*R*.6),(x+cos(a+1)*R*1.7,y+sin(a+1)*R*1.5),f*3+i,4,ORG)
    for q,c in((1.25,ORG[1]),(1,ORG[2]),(.75,ORG[3]),(.5,ORG[4]),(.3,WH)):im[cir(x,y,R*q)]=c
def cm_h(im,f,S,cx,cy):plasma(im,cx-11,cy,9+sin(f*1.3),f)
def cm_t(im,f,S,cx,cy):
    for i in range(4):x=cx-28-i*12;m=pm([(x,cy-7+i),(x+7,cy),(x,cy+7-i),(x-3,cy+7-i),(x+4,cy),(x-3,cy-7+i)]);im[grow(m)]=ORG[1];im[m]=ORG[4 if (i+f//2)%4==0 else 3]
def cm_s(im,f,S):   # tiro cargado
    x,y=82,74;j=f-14;g=eo(f/5)*(1-cl((f-26)/6));canon(im,26-(6 if 0<=j<3 else 0),y+4,20*g+.1,0,f,cl(f/12))
    if j<0:plasma(im,60,y+4,2+9*cl(f/13),f);[disc(im,60+cos(i*2.4)*26*(1-(f*.12+i/6)%1),y+4+sin(i*2.4)*26*(1-(f*.12+i/6)%1),2,ORG[3]) for i in range(6)]
    if 0<=j<9:t=1-j/9;m=(X>56)&(abs(Y-y-3)<14*t);im[grow(m)&(X>56)]=ORG[1];im[m]=ORG[2];im[m&(abs(Y-y-3)<9*t)]=ORG[4];im[m&(abs(Y-y-3)<5*t)]=WH
    hit(im,x+6,y+3,j,ORG,2)
    if j==0:S.p.add(26,x+6,y,7,2,(10,20),'px',ORG)
    if 1<=j<14:hx=[pm([(x+6+(10+3*j)*cos(z*pi/3),y+3+(10+3*j)*sin(z*pi/3)) for z in range(6)])];b=hx[0]&~sft(hx[0],2,2)|hx[0]&~sft(hx[0],-2,-2);im[b]=ORG[3]
def cm_u(im,f,S):   # rafaga: dos torretas y tiro final
    g=gg(f,82,8,8);HT=[16,22,28,34,40,58];XY=[(150,50),(182,96),(140,112),(196,58),(164,82),(166,80)]
    if g<.03:return
    k=cl((f-44)/13);rc=max([0]+[1-(f-h)/4 for h in HT if 0<=f-h<4])
    for d in(-1,1):canon(im,-20+52*g-5*rc,80+d*46,19,-d*.22,f,1 if f<44 else 0)
    canon(im,-40+88*g-8*rc,80,33,0,f,k)
    for i in range(18):   # rafaga
        t=f-12-i*1.8;d=(-1,1,0)[i%3];r=random.Random(i);
        if 0<=t<7:u=t/7;x0,y0=(62,80+d*40) if d else (100,80);tx,ty=XY[i%5];x,y=x0+(tx-x0)*u,y0+(ty-y0)*u;a=math.atan2(ty-y0,tx-x0);m=taper((x-14*cos(a),y-14*sin(a)),(x+8*cos(a),y+8*sin(a)),4.4);im[m<1.4]=ORG[1];im[m<1]=ORG[3];im[m<.5]=WH;(glint(im,x0,y0,18,(ORG[2],WH)) if t<1.5 else 0)
    if 44<=f<58:plasma(im,108,80,2+18*k,f);[disc(im,108+cos(i*2.4)*50*(1-(f*.1+i/9)%1),80+sin(i*2.4)*50*(1-(f*.1+i/9)%1),2,ORG[3+i%2]) for i in range(9)]
    j=f-58
    if 0<=j<14:t=(1-j/14)**.7;w=34*t+2*sin(f*2);m=(X>100)&(abs(Y-80)<w*(1+.08*np.sin(X*.2-f*2)));im[grow(m)&(X>100)]=ORG[0];im[m]=ORG[1];im[m&(abs(Y-80)<w*.78)]=ORG[2];im[m&(abs(Y-80)<w*.56)]=ORG[4];im[m&(abs(Y-80)<w*.34)]=WH
    for i,h in enumerate(HT):hit(im,*XY[i],f-h,ORG,1.3 if i<5 else 3,1,8 if i<5 else 12);(S.p.add(10 if i<5 else 50,*XY[i],7,2,(9,22),'px',ORG) if f==h else 0)
# ARCANA
def tarot(im,x,y,s,a,k=0,sx=1,bk=0):
    T=lambda q:tr(q,a,s,x,y,sx);sh3(im,pm(T([(-.66,-1.06),(.66,-1.06),(.66,1.06),(-.66,1.06)])),GOLD,1);im[pm(T([(-.55,-.94),(.55,-.94),(.55,.94),(-.55,.94)]))]=PLUM[1] if bk else (44,30,84)
    if abs(sx)<.35:return
    if bk or s<9:star5(im,x,y,s*.42*abs(sx),a,GOLD);return
    if k==0:   # torre
        P=lambda q,p,r=1:sh3(im,pm(T(q)),p,r);P([(-.24,-.42),(.24,-.42),(.3,.74),(-.3,.74)],SIL,1);P([(-.36,-.62),(-.2,-.62),(-.2,-.52),(-.08,-.52),(-.08,-.62),(.08,-.62),(.08,-.52),(.2,-.52),(.2,-.62),(.36,-.62),(.36,-.36),(-.36,-.36)],SIL,1);im[pm(T([(-.08,-.2),(.08,-.2),(.08,.08),(-.08,.08)]))]=GOLD[3];im[path(T([(.5,-.86),(.2,-.62),(.36,-.5),(.02,-.2)]),s*.05+.5)]=GOLD[4]
    elif k==1:sun(im,x,y,s*.3,a,SUN,0,8)
    elif k==2:q=cir(x,y,s*.4)&~cir(x+s*.18,y-s*.1,s*.34);sh3(im,q,SIL,1)
    else:star5(im,x,y,s*.46,a,GOLD)
def ar_h(im,f,S,cx,cy):tarot(im,cx-13,cy,15,pi/2+.2*sin(f*.8),3);glint(im,cx+1,cy,13+4*(f%2),(PLUM[2],WH))
def ar_t(im,f,S,cx,cy):dots(im,f,cx-22,cy,PLUM,8,44);ribs(im,f,cx-20,cy,(PLUM[3],GOLD[3]),2,10)
def ar_s(im,f,S):   # carta que gira y marca
    x,y=72,68;g=1-cl((f-44)/7);sx=cos(min(f,16)/16*pi*3) if f<16 else 1;yy=y-60*(1-eo(f/9))
    if f>14:halo(im,x,y,(50+2*sin(f*.3))*g,PLUM,2.4,1);[glint(im,x+50*g*cos(i*TAU/8+f*.05),y+50*g*sin(i*TAU/8+f*.05),10*g,(PLUM[2],GOLD[4])) for i in range(8)]
    tarot(im,x,yy,31*g+.1,.05*sin(f*.2),1+0*(f>16)+(1 if f>16 else 0)*2-1*(f<=16),sx if abs(sx)>.1 else .1,sx<0)
    hit(im,x,y,f-16,PLUM,1.8)
    if f==16:S.p.add(18,x,y,7,2,(10,22),'st',GOLD,sz=(2.6,4.4))
def ar_u(im,f,S):   # la torre se derrumba
    cx=112;g=eo(f/12);HT=[26,40,56];br=cl((f-56)/16)
    for i in range(6):   # cartas orbitando
        a=i*TAU/6+f*.06;q=g*(1-cl((f-66)/8))
        if sin(a)<0 and q>.1:tarot(im,cx+92*cos(a)*q,82+24*sin(a),13*q,.2*cos(a),(1,2,3)[i%3],max(.4,abs(cos(f*.08+i))))
    y0=150;
    if f<56:
        t=150-118*g;sk=2*sin(f*3) if any(0<=f-h<6 for h in HT) else 0;X0=cx+sk;ST=[(50,44,78),(100,92,140),(150,142,190),(200,194,226),WH,WH]
        m=pm([(X0-24,t+22),(X0+24,t+22),(X0+30,y0),(X0-30,y0)]);sh3(im,m,ST,3);r=(Y//10).astype(int);im[m&(((Y%10)<1.2)|(((X+(r%2)*8)%16)<1.2))&(abs(X-X0)<22+(Y-t)*.05)]=ST[1]
        sh3(im,pm([(X0-32,t+4),(X0-20,t+4),(X0-20,t+11),(X0-6,t+11),(X0-6,t+4),(X0+6,t+4),(X0+6,t+11),(X0+20,t+11),(X0+20,t+4),(X0+32,t+4),(X0+32,t+24),(X0-32,t+24)]),ST,2)
        for wy in(t+36,t+66):w=cir(X0,wy,6)|((abs(X-X0)<6)&(Y>wy)&(Y<wy+11));im[grow(w)]=ST[0];im[w]=GOLD[3]
        if f>=40:[im.__setitem__(path([(X0-8+z*(-1)**z*3,t+24+z*12) for z in range(8)],1.4),ST[0])]
    else:
        for i in range(34):   # bloques
            r=random.Random(i);t=f-56-r.uniform(0,3);x,y=cx+r.uniform(-28,28),40+r.uniform(0,104)
            if t>=0:x+=r.uniform(-5,5)*t;y=min(146,y+r.uniform(-4,1)*t+.34*t*t)
            box(im,x-6,y-4,x+6,y+4,[(50,44,78),(100,92,140),(150,142,190),(200,194,226),WH,WH],1) if t<22 else 0
    for h,(a,b) in zip(HT,(((160,-6),(124,38)),((60,-6),(100,40)),((112,-6),(112,146)))):
        j=f-h
        if 0<=j<9:zap(im,a,b,h+j//2,20,GOLD,j<4);zap(im,b,(b[0]+(40 if h==26 else -40),120),h+j//2+3,14,GOLD)
        for z,(x,y) in enumerate(((30,124),(82,134),(144,134),(196,122))):hit(im,x,y,j-1-z,GOLD if h<56 else PLUM,1.1 if h<56 else 1.7,.6);(S.p.add(7,x,y,5,4,(9,18),'px',PLUM) if j==1+z else 0)
    hit(im,cx,60,f-57,GOLD,2.8,.9,12)
    for i in range(6):
        a=i*TAU/6+f*.06;q=g*(1-cl((f-66)/8))
        if sin(a)>=0 and q>.1:tarot(im,cx+92*cos(a)*q,82+24*sin(a),16*q,.2*cos(a),(1,2,3)[i%3],max(.4,abs(cos(f*.08+i))))
# NEREA
def anz(im,x,y,s,a,p=SIL):
    T=lambda q:tr(q,a,s,x,y);pts=[(0,-1.1),(0,.35)]+[(-.42+.42*cos(t),.35+.5*sin(t)) for t in np.linspace(0,pi,9)]+[(-.84,.0)];m=path(T(pts),s*.13+.7);sh3(im,m,p,1);poly3(im,[(-.84,-.3),(-.62,.12),(-.92,.1)],p,1,a,s,x,y);o=ring(*T([(0,-1.25)])[0],s*.2+.6,s*.1+.7);im[grow(o)]=p[0];im[o]=p[3]
def pez(im,x,y,s,a,p=SKY,fl=1):
    T=lambda q:tr([(u*fl,v) for u,v in q],a,s,x,y);w=0;sh3(im,pm(T([(-.8,0),(-1.5,-.62),(-1.3,0),(-1.5,.62)])),p,1);sh3(im,pm(T([(-.2,-.5),(.3,-1.0),(.4,-.45)])),p,1);sh3(im,pm(T([(1.1,0),(.7,-.42),(0,-.6),(-.6,-.38),(-.95,0),(-.6,.38),(0,.6),(.7,.42)])),p,max(1,int(s*.14)));q=T([(.66,-.12)])[0];im[cir(*q,s*.15+.6)]=WH;im[cir(*q,s*.08+.4)]=(16,20,40)
def nz_h(im,f,S,cx,cy):anz(im,cx-10,cy,15,-pi/2+.2*sin(f*.7))
def nz_t(im,f,S,cx,cy):
    m=path([(cx-26-i*6,cy+3*sin(i*.9+f*.6)) for i in range(9)],.7);im[m]=WH;[disc(im,cx-34-36*((f*.08+i/6)%1),cy+10*sin(i*2.3),2+(i%2),WATER[3+i%2]) for i in range(6)]
def nz_s(im,f,S):   # anzuelo engancha y tira
    x,y=76,76;j=f-10;dy=-16*eo((j-3)/5)*(1-cl((j-20)/8)) if j>3 else 0;yy=y-70*(1-eo(f/10))+dy;im[line((x+20,-4),(x+3,yy-24),.8)]=WH;anz(im,x+3,yy,21,.12*sin(f*.6),SIL)
    if j>=0:
        for z in range(2):k=(j*.06+z/2)%1;m=ring(x,120,(16+34*k),2.4,.28);im[m&(NOI<1.2-cl((j-18)/9))]=WATER[3]
    hit(im,x-6,y,j,WATER,1.7)
    if j==0:S.p.add(16,x-6,y,6,4,(12,22),'blob',WATER,10,6,.35,(1.6,3.2))
def nz_u(im,f,S):   # red y pez gigante
    g=gg(f,84,10,10);cx=112;j=f-50
    if g<.03:return
    yw=132+20*(1-g);wv=yw+3*np.sin(X*.08+f*.3)
    def agua(o,p):w=wv+o+2*np.sin(X*.05-f*.2+o);im[(Y>w)]=p;im[(Y>w)&(Y<w+2)]=WATER[4]
    agua(-5,WATER[1])
    if 10<f<=50:   # sombra y aleta
        k=(f-10)/40;x=cx+70*cos(k*7);sh=np.hypot((X-x)/34,(Y-145)/6)<1;im[sh]=WATER[0];poly3(im,[(-9,0),(8,0),(-6,-17)],SKY,1,0,1,x,yw);
    if f<50 and f>6:hx=cx;hy=yw-16+3*sin(f*.3)+(10*(f>42));im[line((cx+70,-4),(hx,hy-18),.9)]=WH;anz(im,hx,hy,16,.1*sin(f*.3),SIL);q=cir(hx,hy-26,6);sh3(im,q,RED,1);im[q&(Y<hy-26)]=WH
    if j>=0:
        t=min(j,30);u=t/30;x=cx+10*sin(u*3);y=yw+30-136*sin(min(1,u*1.0)*pi)**.8 if t<30 else 999;a=-pi/2+pi*u*.95;im[line((cx+70,-4),(x+40*cos(a),y+40*sin(a)),.9)]=WH if t<14 else WH;pez(im,x,y,42,a,SKY)
        if j in(0,1):S.p.add(26,cx,yw,8,8,(16,28),'blob',WATER,24,4,.42,(2,4.6))
        if j==26:S.p.add(30,cx,yw,8,8,(12,24),'blob',WATER,30,4,.42,(2,4.6))
        hit(im,cx,70,j-8,WATER,3,.9,12)
    agua(4,WATER[2]);agua(12,WATER[3] if 0 else (76,170,232));orilla(im)
# DIANA
def fle(im,x,y,L,a,w=1):arrow(im,x,y,L,a,LEAF,LEAF,w)
def fc_h(im,f,S,cx,cy):fle(im,cx-1,cy,36,0,1.2);[leaf(im,cx-16-6*i,cy+9*sin(f*.7+i*2.1),6,f*.4+i) for i in range(3)]
def fc_t(im,f,S,cx,cy):ribs(im,f,cx-36,cy,(LEAF[3],LEAF[4]),2,6)
def fc_s(im,f,S):   # dos flechas
    x,y=80,74
    for h,sy,d in((8,-1,-8),(17,1,10)):
        j=f-h
        if -6<=j<0:k=(j+7)/7;fle(im,-10+(x+10)*k,y+d+sy*22*(1-k),40,-sy*.24,1.4)
        elif 0<=j<22:fle(im,x+4,y+d,40,-sy*.24+.08*sin(j*2.4)*max(0,1-j/8),1.4) if f<34 else 0
        hit(im,x,y+d,j,LEAF,1.6);(S.p.add(9,x,y+d,6,2,(12,22),'leaf',LEAF,sz=(3,5)) if j==0 else 0)
def fc_u(im,f,S):   # arco de ramas gigante, diana y flecha
    cx,cy=60,80;g=eo(f/12)*(1-cl((f-60)/8));pl=eo((f-14)/28) if f<46 else 0;j=f-50;TX=178
    k=eo((f-6)/9)*(1-cl((f-74)/7))
    if k>.05:
        for i,R in enumerate((36,28,20,12,5)):m=np.hypot((X-TX)/.5,Y-cy)<R*k;sh3(im,m,(RED if i%2==0 else [(150,140,150),(220,214,220),WH,WH,WH,WH]),1)
    if g>.05:
        B=[(cx-14+30*cos(t),cy+68*g*sin(t)) for t in np.linspace(-1.45,1.45,15)];st=(cx-10-30*pl,cy)
        im[path([B[0],st,B[-1]],.8)]=WH;m=path(B,2.4,2.4,3);sh3(im,m,WOOD,1)
        for i in range(1,14,2):x,y=B[i];leaf(im,x+6,y-2,9*g,1.2+.2*sin(f*.2+i));leaf(im,x-2,y+4,7*g,-.8)
        [flower(im,*B[i],6*g,f*.05,PINK) for i in(3,11)]
        if f<46:fle(im,st[0]+74,cy,74,0,2);[disc(im,st[0]+74+cos(i*2.4)*40*(1-(f*.08+i/8)%1),cy+sin(i*2.4)*40*(1-(f*.08+i/8)%1),2,LEAF[4]) for i in range(8)] if f>16 else 0
    if 46<=f<50:t=(f-45)/5;x=100+(TX-100)*t;comet(im,x,cy,-1,0,90,12,f,LEAF);fle(im,x+10,cy,74,0,2)
    if 0<=j<26:
        fle(im,TX+12,cy,74,.05*sin(j*2.2)*max(0,1-j/10),2)
        if j<9:t=taper((0,cy),(224,cy),[14,20,16,12,9,6,4,2.6,1.4][j]);im[t<1.3]=LEAF[0];im[(t<1)&(t>.5)]=LEAF[3];im[t<.5]=WH
    hit(im,TX,cy,j,LEAF,3,.9,12)
    if j==0:S.p.add(36,TX,cy,9,3,(16,30),'leaf',LEAF,14,14,.1,(4,7));S.p.add(26,TX,cy,9,2,(10,22),'px',GOLD)
# AGATA
def rj_h(im,f,S,cx,cy):gear(im,cx-11,cy,16,f*.4,BRZ,8)
def rj_t(im,f,S,cx,cy):[gear(im,cx-32-34*((f*.07+i/3)%1),cy+10*sin(i*2.2),7*(1-.5*((f*.07+i/3)%1))+1,-f*.4,GOLD,6) for i in range(3)];S.p.add(1,cx-22,cy,2,.5,(6,12),'px',GOLD,4,8)
def rj_s(im,f,S):   # engranes que aprisionan
    x,y=72,76;g=1-cl((f-40)/7);k=eo(f/10);sp=f*.2 if f<14 else 2.8+.06*sin(f*3)*max(0,1-(f-14)/8)
    for d,R in((-1,25),(1,25)):gear(im,x+d*(30+50*(1-k)),y+d*7,R*g+.1,d*sp,BRZ if d<0 else GOLD,10)
    gear(im,x,y-34-40*(1-k),17*g+.1,-sp,GOLD,8);gear(im,x-2,y+37+40*(1-k),15*g+.1,sp,BRZ,8)
    hit(im,x,y,f-14,GOLD,1.8)
    if f==14:S.p.add(24,x,y,7,3,(9,20),'px',GOLD,20,20)
    if 14<f<40:clock(im,x,y,13*eo((f-14)/5)*g+.2,-pi/2+.3,-pi/2+f*0+1.2,BRZ)
def rj_u(im,f,S):   # reloj de bolsillo entre engranes que se traba
    g=eo(f/12)*(1-cl((f-72)/8));cx,cy=112,86;ff=min(f,48);fz=f>=48
    if g<.03:return
    for x,y,R,n,d,p in((34,56,31,12,1,BRZ),(80,26,20,8,-1,GOLD),(192,52,33,12,-1,GOLD),(146,20,17,8,1,BRZ),(30,120,26,10,-1,GOLD),(196,124,27,10,1,BRZ)):gear(im,x,y,R*g,d*ff*.13*(10/n)+(.04*sin(f*3) if 0<=f-48<8 else 0),p,n)
    sh3(im,ring(cx,cy-60*g,9*g,4),GOLD,1);box(im,cx-5,cy-53*g,cx+5,cy-44*g,GOLD,1);clock(im,cx,cy,47*g,-pi/2+ff*.05,-pi/2+ff*.32,BRZ);gear(im,cx,cy+18*g,9*g,ff*.3,GOLD,8)
    for i in range(12):   # cadena
        t=i/11;x,y=cx+8+90*t,cy-66*g+22*sin(t*pi)-8*t;m=ring(x,y,3.6,1.8,.75);im[grow(m)&(g>.9)]=GOLD[0];im[m&(g>.9)]=GOLD[3]
    if fz:
        q=f-48;R=q*17
        if R<130:m=ring(cx,cy,R,5,.8);im[grow(m)]=BRZ[1];im[m]=SKY[4]
        if q>2:
            for i in range(10):a=i*TAU/10+.2;crystal(im,cx+cos(a)*42*g,cy+sin(a)*40*g,(22+(i%3)*7)*eo((q-2)/5)*g,10,a+pi/2,ICE)
    for i,h in enumerate((20,34,49)):hit(im,cx,cy,f-h,(GOLD,GOLD,ICE)[i],(1.7,1.7,3)[i],.9,8 if i<2 else 12);(S.p.add(14+16*(i==2),cx,cy,8,2,(10,24),'px',GOLD,34,30) if f==h else 0)
# FRIDA
def pincel(im,x,y,s,a,p=RED):
    T=lambda q:tr(q,a,s,x,y);sh3(im,pm(T([(-.09,.3),(.09,.3),(.05,2.0),(-.05,2.0)])),WOOD,1);sh3(im,pm(T([(-.13,.0),(.13,.0),(.11,.36),(-.11,.36)])),SIL,1);sh3(im,pm(T([(-.15,.04),(.15,.04),(.17,-.3),(0,-.85),(-.17,-.3)])),p,1)
def mancha(im,x,y,R,p,sd):
    r=np.hypot(X-x,Y-y);t=np.arctan2(Y-y,X-x);e=R*(1+.2*np.sin(3*t+sd)+.13*np.sin(7*t+sd*2));m=r<e;q=random.Random(sd)
    for i in range(6):a=q.random()*TAU;m|=cir(x+cos(a)*R*1.45,y+sin(a)*R*1.45,R*q.uniform(.1,.24))
    sh3(im,m,p,max(1,int(R*.12)));im[cir(x-R*.35,y-R*.38,R*.13)]=WH
def pa_h(im,f,S,cx,cy):mancha(im,cx-12,cy,10+sin(f),RB[f//5%6],f//2%5)
def pa_t(im,f,S,cx,cy):
    for i,p in enumerate((RED,GOLD,SKY)):m=path([(cx-16-k*6,cy+(i-1)*6+3*sin(k*.8+f*.6+i)) for k in range(9)],3.2,.6);im[m]=p[3]
def pa_s(im,f,S):   # dos brochazos
    for h,a,p in((4,-.5,PINK),(14,.55,SKY)):
        j=f-h;k=eo((j+1)/5)
        if j>=0 and f<34:
            c=[(72+(u-.5)*108,76+(u-.5)*108*math.tan(a)*.8+5*sin(u*7)) for u in np.linspace(0,max(.05,k),14)]
            m=path(c,11,8);n=(np.sin((Y*cos(a)-X*sin(a))*1.1)>-.86);sh3(im,m&n,p,2)
            if j<7:pincel(im,c[-1][0],c[-1][1],17,.7+a*.4,p)
            for i in range(4):x,y=c[min(len(c)-1,3+i*3)];im[path([(x,y+6),(x,y+8+min(20,j*1.1)*(.5+i%2*.6))],1.7)]=p[2]
        hit(im,72,76,j-3,p,1.5);(S.p.add(12,72,76,6,3,(10,20),'blob',p,14,10,.3,(1.6,3.4)) if j==3 else 0)
def pa_u(im,f,S):   # lienzo gigante que explota de color
    g=gg(f,80,9,9);cx=112;HT=[20,30,40,56]
    if g<.03:return
    for a,b in(((cx-50,150),(cx-20,20)),((cx+50,150),(cx+20,20)),((cx,150),(cx,130))):sh3(im,path([a,b],2.4),WOOD,1)
    w,h=72*g,50*g;box(im,cx-w-5,70-h-5,cx+w+5,70+h+5,GOLD,3);box(im,cx-w,70-h,cx+w,70+h,[(190,180,170),(236,228,214),(250,246,236),WH,WH,WH],1);C=(abs(X-cx)<w-1)&(abs(Y-70)<h-1)
    if f>10:   # noche pintada con remolinos
        k=cl((f-10)/34);fr=np.clip((X-(cx-w))/(2*w),0,1)<k+.05*np.sin(Y*.4);v=np.sin(Y*.24+3*np.sin(X*.045+f*.05)+np.sin(X*.13));A=C&fr;im[A]=SKY[1];im[A&(v>.35)]=SKY[2];im[A&(v<-.5)]=NAVY if 0 else (34,40,130)
        for i,(x,y,R) in enumerate(((66,46,9),(98,36,7),(132,48,10),(160,38,12))):
            q=np.hypot(X-x,Y-y);z=A&(np.sin(q*1.1-f*.3)>0)&(q<R*1.6);im[z]=GOLD[3];im[A&(q<R*.5)]=GOLD[4]
        hl=100+7*np.sin(X*.05+1);im[A&(Y>hl)]=LEAF[1];im[A&(Y>hl)&(np.sin(X*.3+Y*.6)>.4)]=LEAF[2]
        for x in(82,92,140):im[A&(abs(X-x)<4)&(Y>92)&(Y<104)]=ORG[2];im[A&(abs(X-x)<1.4)&(Y>95)&(Y<99)]=GOLD[4]
        if k<1:pincel(im,cx-w+2*w*k,60+24*sin(f*.8),24,.7,SKY)
    for i in range(16):   # manchas que salen
        r=random.Random(i+3);t=f-16-i*2.6;tx,ty=r.uniform(14,210),r.uniform(96,144);p=(RED,PINK,ORG,GOLD,LEAF,SKY,LAV)[i%7]
        if 0<=t<7:u=t/7;x,y=cx+(tx-cx)*u,70+(ty-70)*u-30*sin(pi*u);comet(im,x,y,-(tx-cx)/110,-.4+.8*(u<.5),18,5,f,p)
        elif 7<=t and f<74:mancha(im,tx,ty,(9+(i%3)*2)*eo((t-6)/3),p,i)
    for i,h_ in enumerate(HT):hit(im,(58,166,100,cx)[i],(116,122,130,84)[i],f-h_,(PINK,SKY,LEAF,GOLD)[i],1.5 if i<3 else 3.1,.8,8 if i<3 else 12);(S.p.add(12 if i<3 else 0,(58,166,100,cx)[i],118,6,4,(10,20),'blob',(PINK,SKY,LEAF,GOLD)[i],10,8,.3) if f==h_ else 0)
    if f==56:[S.p.add(10,cx,80,10,4,(14,28),'blob',p,16,14,.28,(2,4.6)) for p in(RED,ORG,GOLD,LEAF,SKY)]
# MOKA
def taza(im,x,y,s,a=0,f=0,p=None):
    T=lambda q:tr(q,a,s,x,y);p=p or [(120,90,80),(214,196,180),(246,236,222),WH,WH,WH];sh3(im,path(T([(.7,-.3),(1.2,-.25),(1.15,.3),(.62,.35)]),s*.11+.5),p,1);sh3(im,pm(T([(-.82,-.55),(.82,-.55),(.62,.55),(.3,.72),(-.3,.72),(-.62,.55)])),p,max(1,int(s*.12)))
    c=T([(0,-.55)])[0];m=np.hypot(X-c[0],(Y-c[1])/.3)<s*.82;im[grow(m)]=p[0];im[m]=p[1];im[np.hypot(X-c[0],(Y-c[1])/.27)<s*.7]=COF[1];(heart(im,c[0],c[1],s*.22,[COF[3]]*6) if s>16 else 0);heart(im,*T([(0,.05)])[0],s*.26,[COF[2]]*6)
def grano(im,x,y,s,a):m=pm(tr([(cos(t)*1.0,sin(t)*.68) for t in np.linspace(0,TAU,14)[:-1]],a,s,x,y));sh3(im,m,COF,1);im[path(tr([(-.9,0),(-.3,.16),(.3,-.16),(.9,0)],a,s,x,y),s*.1+.4)]=COF[0]
def vapor(im,x,y,s,f,n=3):
    for i in range(n):k=(f*.03+i/n)%1;im[path([(x+(i-(n-1)/2)*s*.5+s*.14*sin(z*1.3+f*.2),y-s*(.2+k*.5)-z*s*.16) for z in range(5)],max(.5,s*.07*(1-k)))]=WH
def mk_h(im,f,S,cx,cy):grano(im,cx-13,cy,14,f*.45)
def mk_t(im,f,S,cx,cy):
    for i in range(3):m=path([(cx-24-k*5,cy+(i-1)*7+3*sin(k*.8+f*.5+i)) for k in range(9)],2,.5);im[m]=(COF[3],COF[4],COF[3])[i]
def mk_s(im,f,S):
    g=eo(f/8)*(1-cl((f-40)/8));aura(im,g,COF,f=f);taza(im,46,32,19*g+.2,.06*sin(f*.3),f);vapor(im,46,16,20*g,f)
    for i in range(6):a=i*TAU/6+f*.13;grano(im,48+36*g*cos(a),86+11*g*sin(a),6*g+.3,a)
    rain(im,f,10,lambda im,x,y,s,i:im.__setitem__(pm([(x,y-6*s),(x+5*s,y),(x+2*s,y),(x+2*s,y+6*s),(x-2*s,y+6*s),(x-2*s,y),(x-5*s,y)]),GOLD[3]),8,16,80,104,60)
def mk_u(im,f,S):   # dos chorros llenan la taza gigante
    g=gg(f,82,10,10);cx=112
    if g<.03:return
    y=106+60*(1-g)
    for k in range(2):halo(im,cx,146,(40+(f*1.5+k*34)%66)*g,GOLD,2.6,.18)
    for i in range(10):a=i*TAU/10+f*.05;(grano(im,cx+94*g*cos(a),92+30*sin(a),9*g,a*2) if sin(a)<0 else 0)
    sh3(im,np.hypot(X-cx,(Y-y-30)/.2)<62*g,[(120,90,80),(214,196,180),(246,236,222),WH,WH,WH],2);taza(im,cx,y,42*g,0,f)
    if 12<f<40:   # doble chorro
        for d in(-1,1):im[(abs(X-cx-d*12-1.4*np.sin(Y*.2-f))<4)&(Y<y-24)&(Y<(f-12)*20)]=COF[1];im[(abs(X-cx-d*12+1-1.4*np.sin(Y*.2-f))<1.2)&(Y<y-26)&(Y<(f-12)*20)]=COF[3]
        S.p.add(1,cx,y-28,3,4,(10,18),'blob',COF,16,2,.3,(1.4,2.8)) if f>16 else 0
    if f>=40:
        vapor(im,cx,y-30,44,f,4);k=eo((f-40)/6);text(im,'X2',cx,28,5*k*(1+.08*sin(f*.4))+.4,0,GOLD[3],COF[0]) if k>.2 else 0
        for i in range(14):b=i*TAU/14+f*.03;im[line((cx+cos(b)*40,28+sin(b)*22),(cx+cos(b)*(56+6*sin(f*.4+i)),28+sin(b)*(32+4*sin(f*.4+i))),1.2)]=GOLD[3]
    for i in range(10):a=i*TAU/10+f*.05;(grano(im,cx+94*g*cos(a),92+30*sin(a),11*g,a*2) if sin(a)>=0 else 0)
    hit(im,cx,76,f-40,GOLD,2.6,1,10);(S.p.add(24,cx,76,8,5,(12,26),'px',GOLD) if f==40 else 0)
# CORAL
def trid(im,x,y,s,a,p=GOLD):
    T=lambda q:tr(q,a,s,x,y);sh3(im,path(T([(0,2.1),(0,-.1)]),s*.09+.5),p,1);sh3(im,path(T([(-.55,-.7),(-.5,-.15),(0,0),(.5,-.15),(.55,-.7)]),s*.1+.5),p,1)
    for u,v in((-.55,-1.0),(0,-1.25),(.55,-1.0)):poly3(im,[(u-.17,v+.42),(u,v-.12),(u+.17,v+.42)],p,1,a,s,x,y)
    sh3(im,path(T([(0,0),(0,-.9)]),s*.09+.5),p,1);q=cir(*T([(0,.06)])[0],s*.18+.6);sh3(im,q,CORAL,1)
def concha(im,x,y,s,a=0,p=CORAL):
    m=pm(tr([(0,.8)]+[(cos(t)*1.05,sin(t)*1.0+.1) for t in np.linspace(pi*1.05,TAU*.975,11)],a,s,x,y));sh3(im,m,p,max(1,int(s*.12)))
    for t in np.linspace(-1,1,5):im[path(tr([(0,.7),(t*.72,-.66+abs(t)*.3)],a,s,x,y),max(.5,s*.05))]=p[1]
def co_h(im,f,S,cx,cy):trid(im,cx-15,cy,13,pi/2)
def co_t(im,f,S,cx,cy):
    for d in(-1,1):m=path([(cx-24-k*6,cy+d*7+3*sin(k*.9+f*.6)) for k in range(9)],3,.6);im[m]=WATER[3]
    [bubble(im,cx-40-26*((f*.07+i/3)%1),cy+11*sin(i*2.2),6-3*((f*.07+i/3)%1),f,WATER) for i in range(3)]
def co_s(im,f,S):   # burbuja que encierra
    x,y=72,76;o=f-42;R=46*eo((f-4)/9)
    if o<0:
        if f>3:im[cir(x,y,R)&(BAY<.24)]=WATER[3];bubble(im,x,y+2*sin(f*.2),R,f,WATER);[bubble(im,x+(i-2)*14,y+R*.7-((f*2+i*13)%int(R*1.3+2)),4+(i%3),f,WATER) for i in range(5)] if R>30 else 0;concha(im,x,y-R+2,9*R/46);[concha(im,x+d*R*.72,y+R*.72,8*R/46,d*.5,PINK) for d in(-1,1)]
    hit(im,x,y,f-12,WATER,1.8)
    if o==0:S.p.add(34,x,y,7,3,(10,20),'blob',WATER,40,40,.3,(1.6,3.6))
def co_u(im,f,S):   # tsunami con tridente
    HT=[34,46,60];p=(f-6)/62;cx=112
    X0=-70+330*cl(p)*1.0
    lv=(eo((f-10)/16))*(1-cl((f-68)/10));ys=150-20*lv+3*np.sin(X*.07+f*.25);im[Y>ys]=WATER[1];im[(Y>ys)&(Y<ys+2.4)]=WATER[4]
    if 4<f<70:   # ola
        A=[(X0-120,150),(X0-90,120),(X0-54,70),(X0-14,34),(X0+22,26),(X0+46,42),(X0+48,62),(X0+36,54),(X0+16,56),(X0+2,76),(X0+4,108),(X0+22,150)];m=pm(A);sh3(im,m,WATER,3)
        t=np.sin((X-X0)*.10+(Y)*.17-f*.35);im[m&(t>.72)]=WATER[3];im[m&(t<-.8)]=WATER[1]
        for i in range(12):u=i/11;x,y=X0-30+80*u,36-14*sin(u*2.4)+34*max(0,u-.6)*1.6;q=cir(x,y,7+2*sin(f*.7+i*2));im[grow(q)&~m]=WATER[3];im[q]=WH
        S.p.add(3,X0+44,56,4,2,(8,18),'blob',WATER,8,8,.35,(1.4,3.2));[pez(im,X0-46+i*22,96+i*12-6*sin(f*.4+i*2),8,.3*sin(f*.4+i),(ORG,CORAL,GOLD)[i]) for i in range(3)]
    ys=154-14*lv+3*np.sin(X*.09-f*.3);im[Y>ys]=WATER[2];im[(Y>ys)&(Y<ys+2)]=WH
    for i,h in enumerate(HT):
        x=(66,116,170)[i];j=f-h
        if 0<=j:k=eo((j+1)/5)*(1-cl((f-70)/7));trid(im,x,86+70*(1-k),20,0) if k>.05 else 0
        hit(im,x,92,j,(WATER,WATER,CORAL)[i],1.8 if i<2 else 2.7,.9);(S.p.add(20,x,120,7,8,(12,24),'blob',WATER,16,4,.4,(1.6,3.8)) if j==0 else 0)
    orilla(im)
# CLARA
def camara(im,x,y,s,fl=0):
    box(im,x-s*.42,y-s*.92,x+s*.42,y-s*.5,BLK,1);box(im,x-s*1.15,y-s*.62,x+s*1.15,y+s*.72,BLK,2);im[(abs(X-x)<s*1.1)&(Y>y-s*.24)&(Y<y+s*.42)]=COF[2]
    for R,p in((.6,SIL),(.47,BLK),(.34,SKY)):sh3(im,cir(x,y+s*.08,s*R),p,1)
    im[cir(x-s*.13,y-s*.06,s*.09+.4)]=WH;im[cir(x+s*.85,y-s*.42,s*.1+.4)]=RED[3];box(im,x-s*.32,y-s*.86,x+s*.32,y-s*.58,[SIL[1],SIL[2],WH,WH,WH,WH],1)
def foto(im,x,y,s,a,k=0):
    T=lambda q:tr(q,a,s,x,y);sh3(im,pm(T([(-.8,-.95),(.8,-.95),(.8,.95),(-.8,.95)])),[(130,126,140),(220,218,226),(250,250,252),WH,WH,WH],1);im[pm(T([(-.64,-.78),(.64,-.78),(.64,.44),(-.64,.44)]))]=(SKY[2],ORG[3],LAV[2],MAR[2])[k%4];c=T([(0,-.12)])[0]
    (star5(im,*c,s*.36,a,GOLD) if k%3==0 else heart(im,c[0],c[1],s*.3,PINK) if k%3==1 else sun(im,*c,s*.22,a))
def fls(im,x,y,R,k,p=SKY):
    for i in range(16):a=i*TAU/16;L=R*(1.5 if i%2 else 1.1)*k;im[pm([(x+cos(a-.1)*R*.3*k,y+sin(a-.1)*R*.3*k),(x+cos(a)*L,y+sin(a)*L),(x+cos(a+.1)*R*.3*k,y+sin(a+.1)*R*.3*k)])]=p[4] if i%2 else p[3]
    im[cir(x,y,R*.6*k)]=p[4];im[cir(x,y,R*.46*k)]=WH
def ck_h(im,f,S,cx,cy):foto(im,cx-13,cy,15,.25*sin(f*.7),f//13);glint(im,cx-2,cy-8,14+6*(f%2),(SKY[2],WH))
def ck_t(im,f,S,cx,cy):[glint(im,cx-32-38*((f*.08+i/5)%1),cy+12*sin(i*2.3),11*(1-((f*.08+i/5)%1))+2,(SKY[2],WH)) for i in range(5)]
def visor(im,x,y,w,h,g,c=WH):
    for a in(-1,1):
        for b in(-1,1):X1,Y1=x+a*w*g,y+b*h*g;m=line((X1,Y1),(X1-a*13,Y1),1.4)|line((X1,Y1),(X1,Y1-b*13),1.4);im[grow(m)]=BLK[1];im[m]=c
def ck_s(im,f,S):
    x,y=72,72;j=f-12;g=1-cl((f-34)/6)
    if f<34:visor(im,x,y,58-14*eo(f/10),52-12*eo(f/10),1,WH if f<9 else LEAF[3]);im[cir(x+44,y-46,3)&(f//4%2==0)]=RED[3]
    if 0<=j<8:fls(im,x,y,52,(1-j/8)**.6)
    if j>=6:foto(im,x,y+4*sin(f*.2),(30-6*eo((j-6)/8))*g+.1,.12,0)
    hit(im,x,y,j,SKY,1.5);(S.p.add(16,x,y,7,2,(10,20),'px',SKY) if j==0 else 0)
def ck_u(im,f,S):   # camara gigante, 5 flashazos y fotos
    HT=[20,28,36,44,58];g=gg(f,80,10,8);cx,cy=112,66
    if g<.03:return
    for i in range(8):   # fotos
        h=HT[min(3,i//2)]+(i%2)*3;t=f-h;tx,ty=[(32,40),(196,44),(28,96),(200,100),(56,134),(172,136),(92,140),(136,140)][i];a=(-.3,.25,.2,-.25,.15,-.2,-.1,.1)[i]
        if t>=0:u=eo(t/9);foto(im,cx+(tx-cx)*u,cy+10+(ty-cy-10)*u,17*(.4+.6*u)*(1-cl((f-72)/7))+.1,a+(1-u)*3,i)
    rc=max([0]+[1-(f-h)/5 for h in HT if 0<=f-h<5]);camara(im,cx,cy+4*rc,42*g*(1+.06*rc))
    for i,h in enumerate(HT):
        j=f-h;z=1 if i<4 else 2.1
        if 0<=j<(6 if i<4 else 10):fls(im,cx,cy-26*g if i<4 else cy,44*z,(1-j/(6 if i<4 else 10))**.6)
        X_,Y_=((52,100),(172,96),(84,112),(144,114),(112,90))[i];hit(im,X_,Y_,j-1,SKY,1.2 if i<4 else 2.8,.9,8 if i<4 else 12);(S.p.add(10 if i<4 else 44,X_,Y_,7,2,(9,22),'px',SKY) if j==1 else 0)
    if 46<f<58:visor(im,cx,80,100-16*(f-46)/12,68-10*(f-46)/12,1,LEAF[3])
# AMELIA
def aguj(im,x,y,L,a,w=1):
    m=pm(tr([(0,0),(-.12*L/10*w/ L*10*.5,-2.2*w),(-L,-2.6*w),(-L-3*w,0),(-L,2.6*w),(-.0,2.2*w*0)],a,1,x,y));sh3(im,m,SIL,1);q=tr([(-L+3*w,0)],a,1,x,y)[0];im[cir(*q,1.1*w)]=RED[1]
def hilo(im,pts,w=1.3):m=path(pts,w);im[grow(m)]=RED[0];im[m]=RED[3];return m
def ag_h(im,f,S,cx,cy):aguj(im,cx+2,cy,36,0,1.3);glint(im,cx-1,cy,12+4*(f%2),(SIL[1],WH))
def ag_t(im,f,S,cx,cy):hilo(im,[(cx-32-k*4,cy+7*sin(k*.8+f*.6)*min(1,k/3)) for k in range(10)],1.2)
def ag_s(im,f,S):   # puntadas en cruz
    P=[((24,36),(118,112)),((118,38),(24,114))]
    for (a,b),h in zip(P,(4,15)):
        j=f-h;k=eo((j+1)/6)
        if j>=0 and f<36:
            e=(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k);hilo(im,[a,e],1.8);n=7
            for i in range(1,n):
                if i/n<k:x,y=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n;im[line((x-4,y),(x+4,y),1.1)]=RED[4]
            if j<9:an=math.atan2(b[1]-a[1],b[0]-a[0]);aguj(im,e[0]+16*cos(an),e[1]+16*sin(an),32,an,1.4)
        hit(im,72,76,j-3,RED,1.5);(S.p.add(12,72,76,6,2,(9,18),'px',RED) if j==3 else 0)
def ag_u(im,f,S):   # telarana de hilo rojo que se tensa
    A=[(112,8),(202,44),(214,112),(150,150),(74,150),(10,112),(22,44)];O=[0,3,6,2,5,1,4,0];g=1-cl((f-68)/8);cx,cy=112,84;seg_=(f-6)/5.2;ten=f>=52;HT=[22,36,54]
    for i,(x,y) in enumerate(A):   # carretes
        k=eo((f-i)/7)*g
        if k>.1:box(im,x-6*k,y-7*k,x+6*k,y+7*k,RED,1);box(im,x-8*k,y-9*k,x+8*k,y-5*k,WOOD,1);box(im,x-8*k,y+5*k,x+8*k,y+9*k,WOOD,1)
    for q in range(7):
        k=cl(seg_-q)
        if k<=0 or g<.1:continue
        a,b=A[O[q]],A[O[q+1]];w=(2.5*sin(f*.7+q) if not ten else (3*sin(f*3) if f<60 else 0));pts=[(a[0]+(b[0]-a[0])*u*k,a[1]+(b[1]-a[1])*u*k+w*sin(u*pi)) for u in np.linspace(0,1,8)];m=hilo(im,pts,1.5 if not ten else 2.1);(im.__setitem__(path(pts,.7),WH) if ten and f<62 else 0)
        if k<1:an=math.atan2(b[1]-a[1],b[0]-a[0]);aguj(im,pts[-1][0]+22*cos(an),pts[-1][1]+22*sin(an),44,an,2)
    if f>=34 and g>.1:   # corazon cosido en el centro
        k=eo((f-34)/8)*g;heart(im,cx,cy,24*k*(1+.08*sin(f*.5)),RED);[im.__setitem__(line((cx-7+i*7-2,cy-5),(cx-7+i*7+2,cy+3),1),WH) for i in range(3)] if k>.9 else 0
    for q,h in enumerate(HT):
        for z,(x,y) in enumerate(((52,64),(172,64),(70,120),(154,120))):hit(im,x,y,f-h-z,RED,1.2 if q<2 else 1.8,.9);(S.p.add(7,x,y,6,2,(9,18),'px',RED) if f==h+z else 0)
# RENATA
CH=[(110,50,10),(220,120,20),(255,190,40),(255,232,120),(255,250,210),WH]
def sopl(im,x,y,s,a):
    T=lambda q:tr(q,a,s,x,y);sh3(im,path(T([(-1.6,.5),(-.9,.1),(.4,0)]),s*.17),BRZ,1);sh3(im,path(T([(.3,0),(.9,-.1)]),s*.12),SIL,1)
def llama(im,x,y,L,a,f,p=SKY):
    for w,c,l in((.2,p[1],1),(.15,p[2],.85),(.1,p[4],.6),(.05,WH,.4)):d,k=seg((x+cos(a)*L*l*(1+.08*sin(f*2)),y+sin(a)*L*l),(x,y),1);im[d<L*w*k**.6]=c
def ch_h(im,f,S,cx,cy):
    q=cir(cx-10,cy,7);im[grow(grow(q))]=CH[1];im[grow(q)]=CH[2];im[q]=CH[3];im[cir(cx-10,cy,4)]=WH
    for i in range(9):r=random.Random(f*9+i);a=r.random()*TAU;L=r.uniform(11,20);im[line((cx-10+cos(a)*8,cy+sin(a)*8),(cx-10+cos(a)*L,cy+sin(a)*L),.9)]=CH[3 if i%2 else 2]
def ch_t(im,f,S,cx,cy):
    for i in range(12):r=random.Random(f//2*13+i);x=cx-20-r.random()*52;y=cy+r.uniform(-1,1)*(4+(cx-x)*.18);im[line((x,y),(x-r.uniform(3,9),y),.8)]=CH[2+i%3]
def lluv(S,x,y,n,vy=3):S.p.add(n,x,y,7,vy,(12,26),'px',CH,5,5,.3)
def ch_s(im,f,S):   # soplete al enemigo
    x,y=82,74;g=eo(f/5)*(1-cl((f-28)/6));sopl(im,20,96,20*g+.1,-.32)
    if 5<f<28:llama(im,38,89,62 if f>=10 else 14*(f-4)/2,-.33,f);
    if 10<=f<27:lluv(S,x,y-2,6);[im.__setitem__(line((x+cos(a)*9,y+sin(a)*9),(x+cos(a)*r,y+sin(a)*r),1),CH[3]) for a,r in((random.Random(f*7+i).random()*TAU,random.Random(f*5+i).uniform(18,36)) for i in range(9))]
    hit(im,x,y,f-10,CH,1.7);hit(im,x,y,f-20,CH,1.9);(lluv(S,x,y,24,5) if f in(10,20) else 0)
def ch_u(im,f,S):   # viga, sopletes y lluvia de chispas
    g=gg(f,82,9,8);cx=112;HT=[18,25,32,39,46,58];y=44-60*(1-g)
    if g<.03:return
    for d in(-1,1):   # cadenas
        for i in range(5):m=ring(cx+d*66,y-12-i*7,4,2,.8);im[grow(m)]=SIL[0];im[m]=SIL[2]
    box(im,cx-92,y-10,cx+92,y-4,SIL,1);box(im,cx-90,y-4,cx+90,y+6,[(60,60,84),(110,114,140),(150,156,180),WH,WH,WH],1);box(im,cx-92,y+6,cx+92,y+12,SIL,1);[im.__setitem__(cir(cx-80+i*20,y+1,2),SIL[0]) for i in range(9)]
    sw=lambda q:cx+60*sin(f*.13+q)
    if 10<f<60:
        hot=sorted((sw(0),sw(2.6)));im[(X>cx-70)&(X<cx+70)&(abs(Y-y-9)<3)]=CH[2];im[(X>cx-62)&(X<cx+62)&(abs(Y-y-9)<1.4)]=CH[4]
        for q in(0,2.6):x=sw(q);sopl(im,x+6,y+40,17,-pi/2-.2);llama(im,x+2,y+24,16,-pi/2,f);glint(im,x,y+9,30+8*(f%2),(CH[2],WH));lluv(S,x,y+12,5,1)
        for i in range(26):r=random.Random(i);k=(f*.07+r.random())%1;x=cx+r.uniform(-96,96);yy=y+14+100*k;im[line((x,yy),(x+r.uniform(-2,2),yy-5-6*k),1)]=CH[2+i%3]
    for i,h in enumerate(HT):
        X_,Y_=((52,118),(170,122),(92,132),(140,112),(196,130),(cx,104))[i];hit(im,X_,Y_,f-h,CH,1.4 if i<5 else 3.1,.8,8 if i<5 else 12)
        if f==h:S.p.add(12 if i<5 else 60,X_,Y_,7 if i<5 else 10,4,(12,28),'px',CH,6,6,.25)
# PALOMA
MC=[PINK,SKY,GOLD,LAV,ORG,MINT]
def bt(im,x,y,s,f,i=0):butter(im,x,y,s,f*.8+i,MC[i%6])
def mp_h(im,f,S,cx,cy):bt(im,cx-12,cy,16,f,3);glint(im,cx-10,cy,10,(LAV[2],WH))
def mp_t(im,f,S,cx,cy):[bt(im,cx-36-34*((f*.07+i/3)%1),cy+12*sin(i*2.2+f*.15),7,f,i) for i in range(3)];dots(im,f,cx-20,cy,LAV,6,48)
def mp_s(im,f,S):
    g=eo(f/8)*(1-cl((f-40)/8));aura(im,g,LAV,f=f)
    for i in range(7):k=((f*.022+i/7)%1);a=k*9+i*2.1;R=(34-8*k)*g;bt(im,48+R*cos(a),106-84*k,(8+3*(i%2))*min(1,k*6,(1-k)*6)*g+.3,f,i);dots(im,f+i*3,48+R*cos(a),110-84*k,MC[i%6],2,10,4)
    rain(im,f,10,lambda im,x,y,s,i:plus(im,x,y,5*s+.5,LAV),9,14,82,104,40)
def mp_u(im,f,S):   # mariposa gigante hecha de mariposas
    g=gg(f,84,10,8);cx,cy=112,66
    if g<.03:return
    fl=.72+.28*abs(cos(f*.16));k=eo((f-6)/16);dis=cl((f-70)/12)
    if k>.05 and dis<1:
        for d in(-1,1):
            T=lambda q:[(cx+d*u*fl*k,cy+v*k) for u,v in q]
            for q,p in(([(3,6),(30,2),(56,18),(58,38),(40,56),(20,46),(4,18)],PINK),([(3,8),(12,-30),(44,-54),(78,-50),(88,-26),(70,4),(34,14),(4,12)],LAV)):
                m=pm(T(q));sh3(im,m,p,3);c=(sum(u for u,_ in q)/len(q),sum(v for _,v in q)/len(q));im[pm(T([(c[0]+(u-c[0])*.66,c[1]+(v-c[1])*.66) for u,v in q]))]=p[3];im[pm(T([(c[0]+(u-c[0])*.36,c[1]+(v-c[1])*.36) for u,v in q]))]=p[4]
                for u,v in q[2:5]:im[cir(cx+d*(c[0]+(u-c[0])*.84)*fl*k,cy+(c[1]+(v-c[1])*.84)*k,2.6)]=GOLD[4]
            im[path([(cx,cy-16),(cx+d*8,cy-34),(cx+d*15,cy-38)],1)]=PLUM[0]
        sh3(im,np.hypot((X-cx)/4.6,(Y-cy-4)/(26*k))<1,PLUM,1)
    for i in range(20):a=i*2.4+f*.05;R=(46+i*3.4)*g+50*dis;bt(im,cx+R*cos(a),84+R*.55*sin(a)-30*dis,(6+i%4*1.6)*g,f,i)
    for q in range(2):halo(im,cx,144,(30+(f*1.6+q*34)%68)*g,LAV,2.6,.18)
    rain(im,f,20,lambda im,x,y,s,i:(plus(im,x,y,6*s+.5,LAV) if i%2 else heart(im,x,y,5*s+.6)),14,14,210,134,24,22);hit(im,cx,66,f-22,LAV,2.3,1,10)
# CIRCA
def aro(im,x,y,R,f,sq=.42):
    for i in range(22):a=i*TAU/22;h=7+4*sin(f*1.1+i*2.3);X1,Y1=x+R*sq*cos(a),y+R*sin(a);q=pm([(X1-4,Y1+2),(X1+4,Y1+2),(X1+1.6*sin(f+i),Y1-h)]);im[grow(q)]=FIREP[1];im[q]=FIREP[3]
    m=np.abs(np.hypot((X-x)/sq,Y-y)-R)<3.4;im[m]=FIREP[4]
def pista(im,x,y,s,p=(RED,GOLD)):   # pedestal
    m=pm([(x-s*.7,y-s*.5),(x+s*.7,y-s*.5),(x+s,y+s*.5),(x-s,y+s*.5)]);sh3(im,m,p[0],2);im[m&(np.floor((X-x)/(s*.3)+50)%2==0)]=p[1][3];sh3(im,np.hypot((X-x)/(s*.74),(Y-y+s*.5)/(s*.16))<1,p[1],1)
def leon(im,x,y,s,f):
    for i in range(14):a=i*TAU/14+.06*sin(f*.5);petal(im,x+cos(a)*s*.86,y+sin(a)*s*.86,s*.5,a+pi/2,ORG,.7)
    sh3(im,cir(x,y,s*.8),[(120,70,20),(220,150,60),(250,196,96),(255,222,140),WH,WH],2);[sh3(im,cir(x+d*s*.58,y-s*.62,s*.22),GOLD,1) for d in(-1,1)];o=abs(sin(f*.18))
    for d in(-1,1):im[cir(x+d*s*.3,y-s*.16,s*.1+.6)]=(40,20,20)
    im[pm([(x-s*.15,y+s*.04),(x+s*.15,y+s*.04),(x,y+s*.2)])]=(90,40,40);im[np.hypot((X-x)/(s*.3),(Y-y-s*.4)/(s*(.08+.2*o)))<1]=(130,30,40)
def ci_h(im,f,S,cx,cy):star5(im,cx-10,cy,17,f*.4,RED,2);star5(im,cx-10,cy,9,f*.4,GOLD)
def ci_t(im,f,S,cx,cy):
    for i in range(3):im[path([(cx-22-k*6,cy+(i-1)*6+3*sin(k*.8+f*.5)) for k in range(9)],2.4,.6)]=(RED[3],GOLD[3],RED[3])[i]
def ci_s(im,f,S):   # latigo
    x,y=82,72;j=f-9
    if f<24:
        k=eo(f/9);pts=[(-4+u*(x+4)*k,110-u*36*k-34*sin(u*pi)*(1-.8*k)+(9*(1-cl(j/8)) if j>0 else 14)*sin(u*9-f*1.1)*u*(1-u*.6)) for u in np.linspace(0,1,18)];m=path(pts,3.4,1);im[grow(m)]=WOOD[0];im[m]=WOOD[3];im[path(pts,1.2,.4)]=WOOD[4]
    hit(im,x,y,j,GOLD,2.1)
    if 0<=j<8:[im.__setitem__(line((x+cos(a)*(10+4*j),y+sin(a)*(10+4*j)),(x+cos(a)*(20+5*j),y+sin(a)*(20+5*j)),1.6),RED[3]) for a in np.arange(8)*TAU/8+.2]
    if j==0:S.p.add(18,x,y,7,2,(9,20),'px',GOLD)
    if 4<=j<32:[star5(im,x-6+30*cos(i*TAU/4+j*.3),y-40+7*sin(i*TAU/4+j*.3),6,j*.2,(GOLD,RED)[i%2]) for i in range(4)]
def ci_u(im,f,S):   # leon salta aros de fuego con reflectores
    g=gg(f,84,10,8);cx=112
    if g<.03:return
    for d in(-1,1):   # reflectores
        a=pi/2+d*(-.5)+.2*sin(f*.09+d);x0=cx+d*98;m=pm([(x0,0),(x0+cos(a-.13)*190,sin(a-.13)*190),(x0+cos(a+.13)*190,sin(a+.13)*190)]);im[m&(BAY<.42)&(Y<148)]=GOLD[4]
    for d in(-1,1):   # cortinas
        w=34*g;m=(d*(X-cx)>112-w+4*np.sin(Y*.05));b=(X*.5).astype(int)%4;im[m]=RED[2];im[m&(b==0)]=RED[1];im[m&(b==2)]=RED[3];im[m&(d*(X-cx)<112-w+4*np.sin(Y*.05)+2)]=GOLD[3]
    m=np.hypot((X-cx)/(84*g),(Y-146)/12)<1;im[grow(m)]=RED[0];im[m]=BREAD[4] if 0 else (236,206,150);im[ring(cx,146,84*g,5,.15)]=RED[3]
    if f>8:
        k=eo((f-8)/7)*g
        for d in(-1,1):aro(im,cx+d*34,88+40*(1-k),36*k,f) if k>.3 else 0
        [pista(im,cx+d*66,142,13*k+.1) for d in(-1,1)]
        if 20<f<76:
            t=((f-20)%28)/28;dr=1 if (f-20)//28%2==0 else -1;x=cx-dr*(66-132*t);y=118-46*sin(pi*t);leon(im,x,y,15,f)
            for d in(-1,1):   # mitad delantera del aro encima
                if abs(x-cx-d*34)<20:m=(np.abs(np.hypot((X-cx-d*34)/.42,Y-88)-36)<3.4)&(X>cx+d*34);im[m]=FIREP[4]
    rain(im,f,18,lambda im,x,y,s,i:star5(im,x,y,6*s+.6,y*.1,(GOLD,RED,SKY)[i%3]),14,40,184,120,24,22)
    text(im,'SHOW!',cx,18,3.4*eo((f-30)/7)*(1+.06*sin(f*.5)),0,GOLD[3],RED[0]) if f>32 else 0
    hit(im,cx,80,f-32,GOLD,2.4,1,10);(S.p.add(20,cx,60,8,4,(14,28),'st',GOLD,20,sz=(2.6,4.8)) if f==32 else 0)
T_={'girasol':('gi',SUN,'pet',1,82),'disco':('di',PINK,'st',0,80),'curita':('cu',PINK,'ht',1,82),'hogaza':('ho',BREAD,'px',0,82),'cromo':('cm',ORG,'px',0,82),'arcana':('ar',PLUM,'st',0,82),'anzuelo':('nz',WATER,'blob',0,84),'flecha':('fc',LEAF,'leaf',0,82),'reloja':('rj',GOLD,'px',0,82),'paleta':('pa',PINK,'blob',0,82),'moka':('mk',COF,'px',1,82),'coral':('co',WATER,'blob',0,80),'clic':('ck',SKY,'px',0,82),'aguja':('ag',RED,'px',0,78),'chispa':('ch',CH,'px',0,82),'mariposa':('mp',LAV,'px',1,84),'circa':('ci',RED,'st',0,84)}
def gen(w):
    a,p,k,al,n=T_[w];G=globals();shot(w,G[a+'_h'],G[a+'_t'],p,k);n2={'disco':34,'cromo':34,'arcana':54,'flecha':40,'reloja':50,'paleta':36,'coral':52,'clic':42,'aguja':38,'chispa':36,'circa':44,'hogaza':42,'anzuelo':42}.get(w,50)
    (ally if al else lambda i,f,n:E_(i,n,f))(w,G[a+'_s'],n2);U_(w,n,G[a+'_u'])
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
