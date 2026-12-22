exec(open('./urlib.py').read())
import sys
# ---------- MORGANA
def mo_h(im,f,S,cx,cy):
    swirl(im,cx-8,cy,15,f*.4,HEX,1,3,4);skull(im,cx-8,cy-1,10,[HEX[0],HEX[2],HEX[4],WH,WH,WH],.12+.1*sin(f*.9))
def mo_t(im,f,S,cx,cy):
    for i in range(8):k=(f*.08+i/8)%1;q=cir(cx-20-48*k,cy+11*sin(i*2.2+k*6),5.5*(1-k)+1);im[grow(q)]=HEX[0];im[q]=(HEX[2],WITCH[2])[i%2];im[cir(cx-21-48*k,cy-1+11*sin(i*2.2+k*6),1.6*(1-k)+.4)]=HEX[4]
def mo_s(im,f,S):   # maldicion: circulo de bruja y calavera
    cx=72;g=eo(f/8)*(1-cl((f-42)/7));a=f*.05
    for R,w in((54,2.4),(45,1.4)):m=ring(cx,122,R*g,w,.28);im[grow(m)]=WITCH[0];im[m]=WITCH[3]
    if g>.1:
        P=[(cx+45*g*cos(a+i*TAU*2/5),122+12.6*g*sin(a+i*TAU*2/5)) for i in range(6)];m=path(P,1.2);im[grow(m)]=WITCH[0];im[m]=HEX[3]
        for i in range(5):   # velitas
            x,y=P[i];im[(abs(X-x)<1.6)&(Y<y)&(Y>y-7)]=WH;disc(im,x-1,y-10+(f+i)%2,2,HEX[3])
    k=eo((f-6)/8)
    if f>=6 and g>.05:
        y=100-46*k+3*sin(f*.25);s=(17+4*max(0,1-abs(f-18)/4))*k*g;
        for i in range(7):b=pi/2+(i-3)*.35;im[path([(cx+cos(b)*s*.6+z*.5*sin(f*.3+i+z*.5),y+s*.6+z*4) for z in range(7)],3.4*g,.6)]=(HEX[2],HEX[1])[i%2]
        skull(im,cx,y,s,[HEX[0],HEX[2],HEX[4],WH,WH,WH],.35*abs(sin(f*.35)) if f>16 else 0)
        for d in(-1,1):im[cir(cx+d*s*.33,y-s*.08,s*.1+.4)]=(255,80,120)
        poly3(im,[(-1.25,0),(1.25,0),(.7,-.22),(.35,-1.3),(-.1,-1.6),(-.6,-.25)],[(14,10,20),(30,24,42),(54,46,70),(84,74,104),(120,108,140),WH],1,-.12,s,cx,y-s*.62)
    hit(im,cx,66,f-18,WITCH,1.7)
    if f==18:S.p.add(20,cx,70,6,2,(10,22),'blob',HEX,8,8,-.05,(2,4))
def ghost(im,x,y,s,f,p):
    m=cir(x,y,s*.8)|((abs(X-x)<s*.8)&(Y>y)&(Y<y+s*(.9+.22*np.sin((X-x)*5/s+f*.7))));sh3(im,m,p,max(1,int(s*.16)))
    for d in(-1,1):im[cir(x+d*s*.3,y-s*.05,s*.14+.4,1.4)]=p[0]
    im[cir(x,y+s*.4,s*.16+.3,1.3)]=p[0]
def mo_u(im,f,S):   # caldero burbujeante
    cx=112;g=eo(f/8)*(1-cl((f-70)/8))
    BL=[(14,12,22),(34,32,50),(58,56,80),(92,90,120),(140,138,168),WH]
    if g<.03:return
    sh_=1.6*sin(f*2.2) if 14<f<62 else 0;x=cx+sh_
    for i in range(5):q=(f*.5+i*2)%7;m=pm(tr([(0,-1.4),(.6,-.2),(.4,.5),(-.4,.5),(-.6,-.2)],.1*sin(f*.8+i),(7+q*.6)*g,cx-30+i*15,150));im[grow(m)]=FIREP[1];im[m]=(FIREP[3],FIREP[4])[i%2]
    m=((np.hypot((X-x)/1.12,Y-116)<37*g)&(Y>98))&(Y<148);sh3(im,m,BL,4)
    for d in(-1,1):sh3(im,path([(x+d*18*g,144),(x+d*23*g,151)],3.6*g),BL,1)
    t=np.hypot(X-x,(Y-97)/.24)<43*g;sh3(im,t,BL,2);l=np.hypot(X-x,(Y-97)/.22)<37*g;im[l]=HEX[2];im[l&(np.sin((X-x)*.22+f*.4)+np.sin((Y-97)*.9-f*.3)>.7)]=HEX[3]
    skull(im,x,122,9*g,GOLD)
    for i in range(7):   # burbujas
        q=(f*.06+i*.37)%1;b=cir(x+(i-3)*10*g,97-26*q,(2+5*q)*g);im[grow(b)]=HEX[1];im[b]=HEX[3];im[cir(x+(i-3)*10*g-1.4,95.5-26*q,1.2)]=WH
        for d in(-1,1):
            if i<3:L=(8+6*i+3*sin(f*.3+i))*g;w=path([(x+d*(40-i*6)*g,99),(x+d*(41-i*6)*g,99+L)],3*g,2.4*g);im[grow(w)]=HEX[1];im[w]=HEX[3]
    for i,h in enumerate((20,24,28,34,38,42,48,50,52)):   # fantasmas que salen y pegan
        j=f-h;tx=(36,190,112,64,164,24,204,88,140)[i];ty=(60,54,30,28,34,96,100,64,66)[i]
        if 0<=j<13:
            u=eo(j/9);xx=cx+(tx-cx)*u+6*sin(j*.9+i);yy=94+(ty-94)*u-10*sin(pi*u);ghost(im,xx,yy,(5+8*u)*(1-cl((j-10)/3)),f,[(HEX[0],HEX[2],HEX[3],HEX[4],WH,WH),(WITCH[0],WITCH[2],WITCH[3],WITCH[4],WH,WH)][i%2])
        hit(im,tx,ty,j-9,HEX if i%2 else WITCH,1 if i<6 else 1.6)
        if j==9:S.p.add(8,tx,ty,5,1,(9,18),'blob',HEX if i%2 else WITCH,sz=(1.6,3.4),g=-.03)
# ---------- NOVA
MEC=[(50,40,80),(150,140,190),(226,224,244),(250,250,255),WH,WH]
def no_h(im,f,S,cx,cy):
    m=np.hypot((X-cx+10)/1.35,Y-cy)<11;im[grow(grow(m))]=PLAS[1];im[grow(m)]=PLAS[2];im[m]=PLAS[4];im[np.hypot((X-cx+8)/1.35,Y-cy)<6.5]=WH
    for i in range(2):r=np.hypot((X-cx+12+i*11)/.4,Y-cy);im[(r<15-i*2)&(r>12.4-i*2)]=(255,120,190) if i else PLAS[3]
def no_t(im,f,S,cx,cy):
    m=(X<cx-18)&(X>cx-68)&(abs(Y-cy)<8*np.clip((X-cx+68)/50,0,1)**1.2*(1+.3*np.sin(X*.7+f*2)));im[grow(m)]=PLAS[1];im[m]=PLAS[2];im[m&(abs(Y-cy)<2.6)]=WH
def misil(im,x,y,s,a):
    poly3(im,[(-1.6,-.42),(.7,-.42),(1.2,-.22),(1.5,0),(1.2,.22),(.7,.42),(-1.6,.42)],MEC,1,a,s,x,y);im[pm(tr([(.7,-.42),(1.2,-.22),(1.5,0),(1.2,.22),(.7,.42)],a,s,x,y))]=(255,110,170)
    for d in(-1,1):poly3(im,[(-1.6,d*.35),(-1.9,d*.95),(-1.0,d*.42)],MAG,1,a,s,x,y)
    im[pm(tr([(-1.6,-.3),(-2.6-random.random()*.8,0),(-1.6,.3)],a,s,x,y))]=FIREP[4]
def no_s(im,f,S):
    j=f-12;x,y=82,78
    if j<0:
        k=(f+1)/13;mx=-20+100*k;my=96-60*sin(pi*k*.8)+34*k;a=math.atan2(-60*cos(pi*k*.8)*pi*.8+34,100);misil(im,mx,my,12,a);S.p.add(3,mx-22*cos(a),my-22*sin(a),1.4,0,(8,16),'blob',[(80,80,100),(130,130,150),(190,190,206),(222,222,234),WH,WH],3,3,-.03,(2,4.5));cross(im,x,y,20-6*k,f*.12)
    else:
        for i in range(7):
            b=i*TAU/7;d=(10+4*j*(.6+.4*(i%2)));r_=(17-1.0*abs(j-4))*(1-cl((j-10)/9))
            if r_>1:q=cir(x+cos(b)*d*.75,y+sin(b)*d*.6-j*.8,r_);im[grow(q)]=(60,54,76) if j>6 else FIREP[1];im[q]=((120,116,140) if j>8 else FIREP[2]) if j>4 else FIREP[3];
        if j<7:q=cir(x,y,[14,26,30,27,20,12,6][j]);im[q]=FIREP[4];im[cir(x,y,[10,20,22,17,10,5,2][j])]=WH
        hit(im,x,y,j,PLAS,2.1)
        if j==0:S.p.add(30,x,y,8,3,(10,24),'px',FIREP);S.p.add(8,x,y,6,4,(12,22),'rock',MEC,sz=(2,4.5))
def no_u(im,f,S):   # canon de plasma
    g=eo(f/9)*(1-cl((f-72)/7));cy=80;ch=cl((f-10)/16);on=26<=f<64;x0=52-70*(1-g)
    if on:   # rayo horizontal
        q=(f-26);w=(26+3*sin(f*1.9)+7*max([0]+[1-(f-h)/4 for h in(28,36,44,52,60) if 0<=f-h<4]))*eo((q+1)/3)*(1-cl((f-60)/4));u=abs(Y-cy)/max(w,1);m=(X>x0+6)&(u<1+.09*np.sin(X*.16-f*1.8));v=1-u*.95+.14*np.sin(X*.12-f*1.4+Y*.3);grad(im,m,np.clip(v,0,.999),PLAS[1:],.4)
        for i in range(6):r=np.hypot((X-x0-20-((f*9+i*34)%200))/.3,Y-cy);b=(r<w*1.3)&(r>w*1.3-2.6);im[b]=(255,150,210) if i%2 else PLAS[4]
        S.p.add(2,x0+30+f*7%160,cy,3,0,(8,16),'px',PLAS,20,22,0)
    if g>.05:
        sh_=2*sin(f*2.7) if on else 0
        poly3(im,[(-1.5,-.62),(.1,-.62),(.35,-.46),(1.1,-.5),(1.1,.5),(.35,.46),(.1,.62),(-1.5,.62)],MEC,3,0,34,x0-16+sh_,cy);poly3(im,[(-.5,.6),(.0,.6),(.15,1.3),(-.4,1.3)],MEC,2,0,34,x0-16+sh_,cy)
        for z in(-.35,0,.35):im[(abs(X-(x0-16+sh_+z*34))<2.6)&(abs(Y-cy)<20)&(abs(Y-cy)>8)]=(255,110,170)
        q=(abs(Y-cy)<5)&(X>x0-60)&(X<x0+10+sh_);im[grow(q)]=MEC[0];im[q&(X<x0-60+72*ch)]=PLAS[3]
        r=np.hypot((X-x0-22-sh_)/.42,Y-cy);im[(r<21)]=MEC[0];im[r<17]=PLAS[1];im[r<17*max(ch*.9,.05)]=PLAS[4]
    if 8<f<26:
        for i in range(9):k=(f*.09+i/9)%1;b=i*2.4;d=48*(1-k);disc(im,x0+24+cos(b)*d,cy+sin(b)*d*.9,2,PLAS[3] if i%2 else (255,150,210))
        q=cir(x0+26,cy,4+13*ch+sin(f*2));im[grow(q)]=PLAS[2];im[q]=WH
    for i,h in enumerate((28,36,44,52,60)):
        hit(im,(150,186,166,196,170)[i],(66,92,104,60,80)[i],f-h,PLAS,1.4 if i<4 else 2.6)
        if f==h:S.p.add(14 if i<4 else 44,(150,186,166,196,170)[i],80,7,2,(9,20),'px',PLAS,4,14)
# ---------- MEI
def fan(im,x,y,R,a,sp=1.15,p=RED,n=9):
    d=np.hypot(X-x,Y-y);t=(np.arctan2(Y-y,X-x)-a+pi)%TAU-pi;e=R*(1+.035*np.cos(t/sp*n*pi));m=(d<e)&(abs(t)<sp)&(d>R*.3);im[grow(m)]=p[0];k=(np.floor((t/sp+1)*n/2+.0001)%2)==0;im[m]=p[1];im[m&k]=p[2];im[m&(d>e*.86)]=GOLD[3];im[m&(d>e*.62)&(d<e*.68)]=GOLD[2]
    for i in range(n+1):b=a-sp+2*sp*i/n;im[line((x+cos(b)*R*.06,y+sin(b)*R*.06),(x+cos(b)*R*.92,y+sin(b)*R*.92),max(.5,R*.014))]=GOLD[3] if i%2==0 else GOLD[1]
    q=cir(x,y,R*.07+1);im[grow(q)]=GOLD[0];im[q]=GOLD[4]
def mi_h(im,f,S,cx,cy):fan(im,cx-22,cy,30,0,.95)
def mi_t(im,f,S,cx,cy):
    for i in range(3):im[path([(cx-22-z*2.6,cy+(i-1)*10+5*sin(z*.45-f*.7+i)) for z in range(17)],2.2,.5)]=(RED[3],GOLD[3],RED[3])[i]
    for i in range(4):k=(f*.1+i/4)%1;petal(im,cx-28-40*k,cy+13*sin(i*2.4+k*4),4*(1-.5*k),i+f*.4,RED)
def mi_s(im,f,S):   # abanico que gira y corta
    x,y=72,72
    if f<8:k=f/8;fan(im,-6+64*k,100-26*k,26,f*1.2,1.0)
    elif f<28:g=1-cl((f-22)/6);fan(im,x,y+18*g,(44+4*sin(f))*g,-pi/2+(f-8)*.9*(1-cl((f-12)/6)),.4+.85*eo((f-8)/5));
    for i,h in enumerate((8,)):slash(im,x,y,52,18,-2.8,1.2,f-h,RED,.9,3,11)
    if f==8:S.p.add(18,x,y,7,2,(10,20),'pet',RED,sz=(3,5),g=.12);S.p.add(14,x,y,7,2,(8,18),'px',GOLD)
def mi_u(im,f,S):   # danza del dragon chino
    HT=[20,28,36,44,52,62];pos=lambda t:(112+88*sin(t*.105+.4),78+44*sin(t*.21+.2)-8*cos(t*.07))
    N_=26;g=eo(f/8)*(1-cl((f-70)/7));t0=f*1.0+4
    if g>.05:
        P=[pos(t0-i*.95) for i in range(N_)]
        for i in range(N_-1,0,-1):
            x,y=P[i];r_=(10.5-6.5*(i/N_)**1.4)*g;a=math.atan2(P[i-1][1]-y,P[i-1][0]-x)
            for d in(-1,):   # crin dorada
                poly3(im,[(-.6,-.5),(-.1,-1.75),(.6,-.5)],GOLD,1,a,r_,x,y)
            m=cir(x,y,r_);im[grow(m)]=RED[0];im[m]=RED[2];im[m&((X-x)*-sin(a)+(Y-y)*cos(a)>r_*.25)]=GOLD[3];im[cir(x-1,y-2,r_*.5)&m]=RED[3];im[ring(x,y,r_*.98,1.1)&((X-x)*cos(a)+(Y-y)*sin(a)<-r_*.3)]=RED[1]
            if i in(7,16):
                for d in(-1,1):q=path([(x,y),(x+cos(a+d*1.9)*r_*1.7,y+sin(a+d*1.9)*r_*1.7)],2.6*g,1.6);im[grow(q)]=RED[0];im[q]=RED[2];glint(im,x+cos(a+d*1.9)*r_*1.9,y+sin(a+d*1.9)*r_*1.9,5,(GOLD[1],GOLD[4]))
        x,y=P[0];q=pos(t0+1);a=math.atan2(q[1]-y,q[0]-x);fl=1 if cos(a)>=0 else -1;a2=a if fl>0 else a+pi;s=15*g;T=lambda pts:[(u*fl,v) for u,v in pts]
        for d,pt in enumerate(([(-.2,-.7),(-1.3,-1.8),(-.8,-1.75),(.3,-.8)],[(-.6,-.5),(-1.8,-1.1),(-1.5,-1.2),(-.2,-.8)])):poly3(im,T(pt),GOLD,1,a2,s,x,y)
        for z in range(5):poly3(im,T([(-.6,-.7+z*.34),(-1.6-.2*sin(f*.6+z),-.5+z*.38),(-.6,-.3+z*.34)]),FIREP[:],1,a2,s,x,y)
        op=.25+.2*sin(f*.5);poly3(im,T([(-.7,.2),(1.0,.25+op),(1.25,.55+op),(-.3,.85)]),[RED[0],RED[1],RED[2],RED[3],RED[4],WH],1,a2,s,x,y);poly3(im,T([(-.8,-.75),(.1,-.95),(.55,-.55),(1.45,-.5),(1.6,-.1),(1.35,.2),(-.7,.35)]),RED,2,a2,s,x,y)
        for z in(.5,.85,1.2):im[pm(tr(T([(z-.1,.15),(z+.1,.15),(z,.45)]),a2,s,x,y))]=WH
        e=tr(T([(.2,-.42)]),a2,s,x,y)[0];im[cir(*e,s*.24)]=GOLD[3];im[cir(*e,s*.15)]=WH;im[cir(e[0]+fl,e[1],s*.08+.4)]=(20,10,20)
        for d in(-1,1):b=tr(T([(1.4,-.2)]),a2,s,x,y)[0];w=path([(b[0]+fl*z*2.2-abs(z-4)*.0,b[1]+d*(z*1.6)+3*sin(z*.7+f*.5)) for z in range(9)],1.2,.5);im[w]=GOLD[4]
        o=tr(T([(2.6,.1)]),a2,s,x,y)[0];q=cir(*o,5*g);im[grow(q)]=GOLD[1];im[q]=WH
        S.p.add(1,x,y,2,0,(10,20),'px',FIREP,10,10,-.04)
        for d in(0,1):   # abanicos guia
            fan(im,(24,200)[d],134,22*g,-pi/2+.4*sin(f*.3+d*pi),.95,RED,7)
    for i,h in enumerate(HT):
        x,y=pos(h+8);x=min(196,max(28,x));j=f-h;(hit(im,x,y,j,GOLD,2.2) if i==5 else 0)
        if 0<=j<14:slash(im,x,y,(30,30,30,30,30,56)[i],(13,13,13,13,13,22)[i],-2.6+i,1+i,j,RED,.8,2,8)
        if j==0:S.p.add(12 if i<5 else 40,x,y,6 if i<5 else 9,2,(10,20),'px',FIREP)
# ---------- CARMIN
def card(im,x,y,s,a,k=0,sx=1):
    poly3(im,[(-.66,-1),(.66,-1),(.66,1),(-.66,1)],[(80,20,40),(206,190,196),(250,246,248),WH,WH,WH],1,a,s,x,y,sx)
    if abs(sx)>.4 and s>5:
        q=s*.5;(heart(im,x,y,q,RED) if k%2==0 else sh3(im,pm(tr([(0,-1),(.7,0),(0,1),(-.7,0)],a,q,x,y)),[(20,16,30),(40,34,54),(60,54,80),(90,84,110),WH,WH],1))
def ca_h(im,f,S,cx,cy):card(im,cx-12,cy,15,pi/2+.25*sin(f*.8),0);heart(im,cx+1,cy,5,PINK)
def ca_t(im,f,S,cx,cy):
    for i in range(3):k=(f*.09+i/3)%1;card(im,cx-30-38*k,cy+11*sin(i*2.3+k*4),7*(1-.4*k),f*.6+i,i+1,cos(f*.5+i))
    ribs(im,f,cx-20,cy,(RED[3],PINK[3]),2,9)
def ca_s(im,f,S):   # corazon que se parte
    cx,cy=72,70;j=f-16;s=30*eo(f/6)*(1+.12*sin(f*1.1)*(f<16))
    if j<0:heart(im,cx,cy,s,RED);thrust(im,(4,10),(cx+34,cy+34),f-10,6,STEEL,12,0) if f>=10 else 0
    elif j<20:
        a,b=(X-cx)/s,(Y-cy)/s;zz=cx+5*np.where(((Y.astype(int)-30)//9)%2==0,1,-1)
        for d in(-1,1):
            dx,dy=d*(3+1.9*j),.16*j*j-1.2*j;sx,sy=int(dx),int(dy);m=((np.hypot(a+.5,b+.35)<.56)|(np.hypot(a-.5,b+.35)<.56)|((abs(a)+b*.95<1.02)&(b>-.2)))&((X<zz) if d<0 else (X>=zz));sh3(im,sft(m,sx,sy),RED,3)
        hit(im,cx,cy,j,PINK,2.2)
    if j==0:S.p.add(16,cx,cy,7,3,(12,24),'ht',RED,10,10,.2,(3,5));S.p.add(18,cx,cy,7,2,(8,20),'px',PINK)
def ca_u(im,f,S):   # guillotina
    cx=112;g=eo(f/9)*(1-cl((f-74)/7));dy=60*(1-g)**2
    for i in range(10):   # cartas que rodean
        a=i*TAU/10+f*.07;R=88*g;y=78+R*.46*sin(a)
        if g>.1 and sin(a)<0:card(im,cx+R*cos(a),y,9*g,.2*sin(f*.3+i),i,cos(f*.16+i))
    if g>.05:
        k=0 if f<54 else cl((f-54)/4)**2;by=30+76*k+(-abs(sin((f-58)*.9))*5*max(0,1-(f-58)/8) if f>58 else 0)
        if f<54:by+=1.5*sin(f*1.4)*(f>44)
        for d in(-1,1):box(im,cx+d*37-5,8-dy,cx+d*37+5,146,WOOD,2)
        box(im,cx-46,3-dy,cx+46,14-dy,WOOD,2);box(im,cx-52,138,cx+52,150,WOOD,2)
        for d in(-1,1):heart(im,cx+d*37,9-dy,5,RED)
        crown(im,cx,-1-dy+4,9*g,GOLD,0) if dy<4 else 0
        im[(abs(X-cx)<.9)&(Y>14-dy)&(Y<by-14)]=WOOD[4];box(im,cx-31,by-16-dy,cx+31,by-6-dy,WOOD,1);b=pm([(cx-31,by-6-dy),(cx+31,by-6-dy),(cx+31,by+6-dy),(cx-31,by+24-dy)]);sh3(im,b,STEEL,3)
        if f<54 and f%9<4:glint(im,cx+10-(f%27),by+10,12,(STEEL[1],STEEL[4]))
        box(im,cx-31,118,cx+31,138,[(60,10,24),(130,18,40),(190,30,56),(230,70,80),(255,150,150),WH],2);
        if f<58:sh3(im,cir(cx,122,9),[(40,60,20),(80,130,40),(140,190,70),(190,230,110),(230,250,170),WH],2);face(im,cx,122,8,blink=f%16<2,smile=0)
    for i in range(10):
        a=i*TAU/10+f*.07;R=88*g;y=78+R*.46*sin(a)
        if g>.1 and sin(a)>=0:card(im,cx+R*cos(a),y,11*g,.2*sin(f*.3+i),i,cos(f*.16+i))
    for i,h in enumerate((22,30,38)):   # cartas cortantes
        x,y=(88,140,112)[i],(70,86,58)[i];j=f-h;card(im,x+(-1,1,-1)[i]*(-j-1)*22,y+(j+1)*8,11,j*1.1,i) if -5<=j<0 else 0;hit(im,x,y,j,RED,1.3)
        if 0<=j<8:t=taper((x-46*(-1,1,-1)[i],y-18),(x+46*(-1,1,-1)[i],y+18),[7,9,7,5,4,3,2,1][j]);im[t<1.3]=RED[1];im[t<.7]=WH
        if j==0:S.p.add(8,x,y,5,2,(9,18),'ht',RED,sz=(2.6,4))
    j=f-58
    if j>=0:
        hit(im,cx,118,j,RED,3,.6,12)
        if j<7:t=taper((0,120),(224,120),[14,20,16,11,7,4,2][j]);im[t<1.3]=RED[0];im[t<1]=RED[3];im[t<.55]=WH
        if j==0:
            S.p.add(26,cx,116,9,5,(14,28),'ht',RED,20,4,.25,(3,6));S.p.add(30,cx,116,10,4,(10,24),'px',PINK)
            for z in(-1,1):S.p.add(1,cx,112,.1,7,(24,25),'blob',[(40,60,20),(80,130,40),(140,190,70),(190,230,110),WH,WH],3,0,.45,(7,7.5))
# ---------- MIEL
def ml_h(im,f,S,cx,cy):bee(im,cx-14,cy,14,f)
def ml_t(im,f,S,cx,cy):
    for i in range(9):k=(f*.08+i/9)%1;disc(im,cx-34-34*k,cy+9*sin(k*8+i*.7-f*.2),2,HON[3] if i%2 else HON[4])
    for y in(-8,9):im[line((cx-60,cy+y),(cx-38,cy+y),1)]=WH
def ml_s(im,f,S):   # abeja pica
    x,y=72,72
    if f<8:k=f/8;bee(im,-8+70*k,20+46*k*k-10*sin(pi*k),17,f)
    elif f<22:bee(im,62-(f-8)*2.5,66-(f-8)*3.2,17-(f-8)*.6,f)
    j=f-8;hit(im,x+8,y,j,HON,1.6);thrust(im,(20,46),(x+34,y+20),j,8,HON,10,0) if j>=0 else 0
    if j==0:S.p.add(16,x+8,y,6,2,(9,18),'blob',HON,sz=(1.6,3.6))
    if 2<=j<14:star5(im,x+26,y-30-j,7*(1-j/16),j*.3,HON)
def panal(im,x,y,s):
    for i in range(6):u=i-2.5;w=s*(1-.08*u*u-(.12 if i==0 else 0));m=(np.hypot((X-x),(Y-(y+u*s*.31))/.34)<w);sh3(im,m,HON,2)
    q=cir(x,y+s*.36,s*.22);im[grow(q)]=HON[0];im[q]=(50,26,16)
def ml_u(im,f,S):   # enjambre
    cx=112;g=eo(f/9)*(1-cl((f-72)/7));sw=.12*sin(f*.35)
    if g>.05:
        x=cx+sin(sw)*30;b=path([(30,8),(80,12),(150,9),(200,14)],5*g,3);sh3(im,b,WOOD,1)
        for i in range(5):leaf(im,48+i*36,14+(i%2)*4,8*g,1.6+i*.8,LEAF)
        im[line((cx,12),(x,22),1.6)]=WOOD[2];panal(im,x,40*g,30*g)
        for d in range(3):L=(8+5*d+3*sin(f*.2+d))*g;q=path([(x-12+d*12,66*g),(x-12+d*12,66*g+L)],2.6,2.2)|cir(x-12+d*12,66*g+L,3.2);im[grow(q)]=HON[1];im[q]=HON[4]
        for i in range(34):   # nube de abejas en 8
            r=random.Random(i);q=eo((f-10-i*.35)/8)
            if q<=0:continue
            t=f*(.10+.05*r.random())+r.random()*TAU;R=(40+58*r.random())*q;bx=cx+R*sin(t)*1.05;by=52+(40*q)+R*.42*sin(2*t+r.random()*2);bee(im,bx,by,(4.4+3.2*r.random())*g,f+i,1 if cos(t)>0 else -1)
    for q,h in enumerate((30,44,60)):
        for i in range(4 if q<2 else 5):
            x,y=((44,96),(100,122),(152,88),(192,118),(112,86))[i];j=f-h-(i%2)
            if -5<=j<0:bee(im,x-14*(-j),y-12*(-j),11,f)
            hit(im,x,y,j,HON,1.1 if q<2 else 1.8)
            if j==0:S.p.add(9,x,y,5,2,(9,18),'blob',HON,sz=(1.6,3.8))
# ---------- MELODIA
def mu_h(im,f,S,cx,cy):note(im,cx-12,cy-2,13,WITCH,1,.12*sin(f*.8))
def mu_t(im,f,S,cx,cy):
    for i in range(4):im[path([(cx-18-z*2.9,cy-10+i*7+5*sin(z*.4-f*.6)) for z in range(17)],1.2,.4)]=MINT[4] if i%2 else WITCH[3]
    for i in range(3):k=(f*.09+i/3)%1;note(im,cx-30-36*k,cy+11*sin(i*2.2+k*4),6*(1-.4*k),(MINT,GOLD,WITCH)[i],i%2)
def mu_s(im,f,S):   # serenata por aliada
    g=eo(f/8)*(1-cl((f-40)/8))
    for i in range(4):   # pentagrama en espiral
        pts=[(48+(38)*cos(z*.3+f*.12)*g,96-i*4-z*2.1+4*sin(z*.3+f*.12)) for z in range(27)];m=path(pts,1);im[grow(m)&~m]=MINT[1];im[m]=MINT[4]
    for i in range(5):z=(f*.35+i*5.2)%27;note(im,48+38*cos(z*.3+f*.12)*g,90-z*2.1+4*sin(z*.3+f*.12),7*g*sin(pi*(z+2)/31),(WITCH,GOLD,MINT)[i%3],i%2)
    aura(im,g,MINT,f=f);rain(im,f,8,lambda im,x,y,s,i:plus(im,x,y,4.2*s+.5,MINT),7)
def violin(im,x,y,s,a):
    T=lambda q:tr(q,a,s,x,y);m=np.zeros((H,W),bool)
    for u,v,r in((0,-.28,.36),(0,.42,.46)):m|=cir(*T([(u,v)])[0],r*s)
    m|=pm(T([(-.27,-.3),(.27,-.3),(.27,.4),(-.27,.4)]))
    for d in(-1,1):m&=~cir(*T([(d*.52,.05)])[0],s*.2)
    nk=pm(T([(-.075,-.5),(.075,-.5),(.06,-1.55),(-.06,-1.55)]));sh3(im,nk,WOOD,1);sh3(im,cir(*T([(0,-1.62)])[0],s*.12),WOOD,1);sh3(im,m,[(70,24,10),(140,58,22),(204,100,40),(240,150,74),(255,210,140),WH],3)
    for d in(-1,1):im[path(T([(d*.2,.0),(d*.15,.12),(d*.22,.26)]),s*.03+.5)]=(60,20,10)
    sh3(im,pm(T([(-.1,.4),(.1,.4),(.13,.82),(-.13,.82)])),[(20,14,20),(40,30,40),(60,46,56),(90,70,80),WH,WH],1);im[pm(T([(-.17,.28),(.17,.28),(.15,.35),(-.15,.35)]))]=GOLD[4]
    for d in(-.045,-.015,.015,.045):im[line(*T([(d,.6),(d,-1.5)]),.45)]=(250,240,220)
def mu_u(im,f,S):   # sinfonia
    cx=112;g=eo(f/10)*(1-cl((f-72)/8))
    if g<.04:return
    for i in range(5):   # pentagrama gigante ondulando
        yy=96+i*9+13*np.sin(X*.032-f*.13)*g;m=(abs(Y-yy)<1.1)&(abs(X-cx)<108*eo(f/14))&(NOI<g*1.4);im[grow(m)&~m]=WITCH[1];im[m]=WITCH[4]
    if f>6:
        q=path([(16+u*12,114+v*30+13*sin((16)*.032-f*.13)) for u,v in((.35,.62),(-.25,.42),(-.2,-.05),(.5,-.1),(.75,.35),(.2,.62),(-.55,.3),(-.35,-.35),(.45,-.95),(.3,-1.35),(0,-1.05),(.25,.9),(-.05,1.1),(-.25,.85))],2.1);im[grow(q)]=GOLD[0];im[q]=GOLD[3]
    for i in range(9):
        x=38+((i*23+f*1.3)%180);yy=112+13*sin(x*.032-f*.13)+((i*7)%5-2)*7-6;note(im,x,yy,(10+2*sin(f*.4+i))*g*eo((f-6-i)/5),(GOLD,MINT,PINK,WITCH)[i%4],i%3==0,.12*sin(f*.4+i))
    violin(im,cx,52+3*sin(f*.15),36*g,.5);b=.5+pi/2+.12*sin(f*.55);ox=16*sin(f*.55);c,s_=cos(b),sin(b);m=line((cx-62*c+ox*c,56-62*s_+ox*s_),(cx+62*c+ox*c,56+62*s_+ox*s_),1.7)
    if g>.6:im[grow(m)]=WOOD[0];im[m]=WOOD[4]
    for i in range(3):   # ondas de sonido
        R=((f*2.4+i*36)%108);m=ring(cx,54,R,2.2,.8)&(NOI<(1-R/108)*g+.1);im[m]=MINT[3] if i%2 else GOLD[4]
    if 10<f<64 and f%3==0:S.p.add(1,cx,60,3.4,2,(20,32),('st','ht')[f//3%2],(GOLD,PINK)[f//3%2],50,14,.03,(3,5))
    hit(im,cx,54,f-26,GOLD,2.4,.8,10)
# ---------- MARINA (ancla)
def an_h(im,f,S,cx,cy):anchor(im,cx-14,cy,17,pi/2*-1+.0)
def an_t(im,f,S,cx,cy):
    for i in range(6):   # cadena
        x=cx-32-i*7;q=ring(x,cy+3*sin(i*.9-f*.7),4.6,1.8,.6 if i%2 else 1);im[grow(q)]=STEEL[0];im[q]=STEEL[3]
    for i in range(7):k=(f*.1+i/7)%1;q=cir(cx-16-46*k,cy+13*sin(i*2.1+k*3),3.4*(1-k)+.8);im[grow(q)]=WATER[1];im[q]=WATER[4]
def an_s(im,f,S):   # catalejo que localiza
    x,y=84,66;g=1-cl((f-42)/7);k=eo(f/8);a=.32
    if g>.05:
        q=(1-k);bx,by=22-40*q,104
        L=np.hypot(X-bx,Y-by);m=(abs((np.arctan2(Y-by,X-bx)+.61))<.26*k*g)&(L<84)&(L>30);im[m&(BAY<.45)]=GOLD[4]
        for i,(r_,l0,l1,p) in enumerate(((11,-6,14,GOLD),(8.6,12,28,WOOD),(6.6,26,40*k+1,GOLD))):poly3(im,[(l0,-r_),(l1,-r_*.94),(l1,r_*.94),(l0,r_)],p,2,-.61,.86*g,bx,by)
    if f>=12 and g>.05:
        R=(24+16*(1-eo((f-12)/6)))*g;m=ring(x,y,R,3);im[grow(m)]=BLUE[0];im[m]=GOLD[3]
        for i in range(4):b=i*pi/2+f*.05;m=pm([(x+cos(b)*R*1.32,y+sin(b)*R*1.32),(x+cos(b+.16)*R,y+sin(b+.16)*R),(x+cos(b-.16)*R,y+sin(b-.16)*R)]);im[grow(m)]=BLUE[0];im[m]=RED[3]
        anchor(im,x,y-1,10*g,0,GOLD) if f>=20 else 0
    hit(im,x,y,f-18,BLUE,1.6)
    if f==18:S.p.add(18,x,y,6,2,(9,18),'px',GOLD)
def an_u(im,f,S):   # ancla cae y canon gigante
    g=eo(f/8)*(1-cl((f-74)/7));HT=[26,36,46,64]
    for l,(yy,p,amp) in enumerate(((139,WATER[1],4),(146,WATER[2],3))):yw=yy+22*(1-g)+amp*np.sin(X*.07+f*(.26+.06*l)+l*2);im[(Y>yw)]=p;im[(Y>yw)&(Y<yw+2.2)]=WATER[4]
    sx=50;rec=max([0]+[1-(f-h+4)/6 for h in HT[:3] if 0<=f-h+4<6])*12
    if g>.05:
        x=sx-60*(1-g)-rec;a=-.16
        BL=[(16,14,26),(40,38,58),(70,68,94),(108,106,136),(160,158,188),WH]
        poly3(im,[(-1.25,-.44),(.9,-.34),(.9,-.42),(1.12,-.42),(1.12,.42),(.9,.42),(.9,.34),(-1.25,.44),(-1.42,0)],BL,3,a,40,x,104);im[pm(tr([(-.75,-.45),(-.62,-.44),(-.62,.44),(-.75,.45)],a,40,x,104))]=GOLD[3];im[pm(tr([(.2,-.4),(.32,-.39),(.32,.39),(.2,.4)],a,40,x,104))]=GOLD[3];sh3(im,cir(x-54,112,5),BL,1)
        poly3(im,[(-44,8),(18,8),(26,26),(-52,26)],WOOD,2,0,1,x,112)
        for d in(-32,8):q=cir(x+d,136,11);sh3(im,q,WOOD,2);im[cir(x+d,136,3.6)]=GOLD[3]
        anchor(im,x-14,126,9,0,GOLD)
        for i,h in enumerate(HT[:3]):
            j=f-h+4;mx,my=x+48,95
            if 0<=j<6:
                if j<3:q=cir(mx+6,my-2,(11,17,12)[j]);im[grow(q)]=FIREP[2];im[q]=FIREP[4];im[cir(mx+6,my-2,(6,10,6)[j])]=WH
            tx,ty=(156,190,136)[i],(106,82,70)[i]
            if 0<=j<4:u=j/4;q=cir(mx+(tx-mx)*u,my+(ty-my)*u-10*sin(pi*u),8);im[grow(q)]=STEEL[2];im[q]=(24,22,36);disc(im,mx+(tx-mx)*u-4,my+(ty-my)*u-10*sin(pi*u)-4,3,WH)
            if j==0:S.p.add(7,mx+8,my,3,1,(12,22),'blob',[(80,80,96),(130,130,146),(186,186,200),(222,222,232),WH,WH],4,4,-.04,(3,6))
            hit(im,tx,ty,f-h,FIREP,2)
            if f==h:S.p.add(20,tx,ty,8,3,(10,20),'px',FIREP);S.p.add(8,tx,ty,5,4,(10,20),'blob',WATER,sz=(2,3.6))
    j=f-64   # ancla gigante
    if -8<=j<16:
        y=70+4 if j>=0 else 74-(-j)*20;im[(abs(X-160)<2.4)&(Y<y-46)]=STEEL[2]
        for z in range(9):q=ring(160,y-52-z*11,6,2.4,1 if z%2 else 1.5);im[grow(q)]=STEEL[0];im[q]=STEEL[3]
        anchor(im,160,y+(-abs(sin(j*.8))*4*max(0,1-j/7) if j>0 else 0),52,0,BLUE if False else STEEL)
        hit(im,160,132,j,WATER,2.8,.36,12)
        if j==0:S.p.add(40,160,136,8,9,(14,28),'blob',WATER,34,4,.42,(2,5));S.p.add(24,160,130,8,4,(10,22),'px',GOLD)
# ---------- DANIELA (chilena)
def ch_h(im,f,S,cx,cy):ball_s(im,cx-11,cy,13,f*.7)
def ch_t(im,f,S,cx,cy):
    for i,(w,p) in enumerate(((10,RED[3]),(6.5,(255,150,90)),(3,WH))):m=(X<cx-14)&(X>cx-66+i*9)&(abs(Y-cy)<w*np.clip((X-cx+66-i*9)/46,0,1)**.8);im[m&(NOI<.9)]=p
def ch_s(im,f,S):   # tiro libre con efecto
    x,y=78,68;j=f-12
    if j<0:
        k=(f+1)/13
        for z in range(6):q=max(0,k-z*.05);im[cir(-10+88*q,112-110*q*(1-q)*1.5-44*q,(9-z*1.3))]=(RED[3],(255,150,90),(255,200,150),WH,WH,WH)[z]
        ball_s(im,-10+88*k,112-165*k*(1-k)-44*k,12,f*.8)
    elif j<16:ball_s(im,x-j*3.4,y-6*j+.62*j*j,12,-j*.6)
    hit(im,x,y,j,RED,2)
    if j==0:S.p.add(22,x,y,7,2,(9,20),'px',GOLD);S.p.add(7,x,y+40,4,3,(9,18),'leaf',LEAF,14,4,.3,(2,3.6))
    if 4<=j<28:
        for i in range(4):a=i*TAU/4+j*.3;star5(im,x+30*cos(a),24+8*sin(a),6 if sin(a)>0 else 4,a,GOLD)
def ch_u(im,f,S):   # gol de chilena
    g=eo(f/9)*(1-cl((f-74)/7));j=f-46;bx,by=150,74;push=(14*max(0,1-abs(j-3)/9) if j>=0 else 0)
    if g>.05:
        m=(Y>143)&(Y<152)&(abs(X-112)<108*g);im[m]=LEAF[2];im[m&((X.astype(int)//14)%2==0)]=LEAF[3];im[m&(Y<145)]=LEAF[4]
        x0,x1,y0=96,212,34+(1-g)*110
        dx=push*np.exp(-((X-bx)**2+(Y-by)**2)/900.)*1.0;net=(X>x0)&(X<x1)&(Y>y0)&(Y<144);G1=((X+dx*(X-bx)*.12+Y*.0).astype(int)%9==0)|((Y+dx*(Y-by)*.12).astype(int)%9==0);im[net&G1]=(210,216,232)
        for a,b in(((x0,144),(x0,y0)),((x0,y0),(x1,y0)),((x1,y0),(x1,144))):q=line(a,b,2.6);im[grow(q)]=(50,50,76);im[q]=WH
    if f<46:
        if 12<=f<30:   # el balon sube girando
            k=(f-12)/18;ball_s(im,34+6*sin(k*3),132-98*sin(pi*k*.62),11,f*.4)
            for z in range(3):R=(6+z*6+f*1.5)%22;im[ring(38,140,R,1.6,.3)]=GOLD[4]
        elif f>=30:
            q=f-30;x,y=36,42
            if q<8:slash(im,40,58,40,19,2.6,-1.2,q,RED,1,3,8);hit(im,46,44,q-2,GOLD,1.7)
            if q>=3:k=((q-3)/13)**1.3;x,y=40+(bx-40)*k,42+(by-42)*k-12*sin(pi*k);S.f.h[cir(x,y,13)]=1
            S.f.step(f,1.3);S.f.draw(im,FIREP);ball_s(im,x,y,12,f*1.2)
    else:
        S.f.step(f,1.5);S.f.draw(im,FIREP);
        if j<26 and g>.1:ball_s(im,bx+(3*sin(j*2) if j<5 else 0),by+min(60,.28*max(0,j-6)**2),12,j*.2)
        hit(im,bx,by,j,GOLD,3,.9,12)
        if j==0:S.p.add(44,bx,by,9,3,(12,26),'px',FIREP)
        if j>=4 and g>.1:
            s=3.6*(1+.35*(1-cl((j-4)/4)));text(im,'GOOOL!',108,26+2*sin(j*.5),s*g,-.06*sin(j*.4),GOLD[3],RED[0])
            if j%2==0 and j<24:S.p.add(2,random.Random(j).uniform(10,214),4,1.5,-1.5,(24,36),'rock',(RED,GOLD,BLUE,LEAF)[j//2%4],0,0,.06,(2.2,3.8))
    if f==33:S.p.add(12,44,46,6,2,(8,16),'px',GOLD)
# ---------- KIARA (ola)
def ol_h(im,f,S,cx,cy):
    m,d,_=cres(cx-18,cy+2,25,15,-1.5,1.25,1,1);im[grow(m)]=WATER[0];im[m]=WATER[2];im[m&(d<.6)]=WATER[3];im[m&(d<.25)]=WH
    q=path([(cx-14,cy-23),(cx-4,cy-26),(cx+4,cy-21),(cx+4,cy-15)],4,2);im[grow(q)]=WATER[1];im[q]=WH
def ol_t(im,f,S,cx,cy):
    for i in range(3):im[path([(cx-12-z*3,cy+(i-1)*12+5*sin(z*.4-f*.7+i)) for z in range(18)],3,.6)]=(WATER[2],WATER[3],WATER[4])[i]
    for i in range(6):k=(f*.1+i/6)%1;q=cir(cx-18-46*k,cy+16*sin(i*2.1+k*3),3*(1-k)+.8);im[grow(q)]=WATER[1];im[q]=WATER[4]
def ol_s(im,f,S):   # remolino de agua
    cx=72;g=eo(f/8)*(1-cl((f-42)/8));swirl(im,cx,122,56*g,f*.24,WATER,.3,3,6)
    for i in range(6):   # tromba
        y=118-i*14*g;R=(15+i*4.6)*g
        for s in range(2):a=f*.6+i*.9+s*pi;m,d,_=cres(cx+3*sin(f*.3+i),y,R,6+i*.5,a,a+2.5,1,.32);im[grow(m)]=WATER[1];im[m]=WATER[3] if s else WATER[2];im[m&(d<.4)]=WH
    if 6<f<42:S.p.add(2,cx,100,4,3,(8,18),'blob',WATER,24,16,.3,(1.4,3.2))
    hit(im,cx,82,f-14,WATER,1.7)
    if f>16 and g>.2:
        for i in range(2):a=f*.17+i*pi;x=cx+44*cos(a);q=pm([(x-7,112+9*sin(a)),(x+2,98+9*sin(a)),(x+6,112+9*sin(a))]);sh3(im,q,[(30,44,70),(70,96,130),(110,140,176),(160,186,214),WH,WH],1)
def tabla(im,x,y,s,a):
    poly3(im,[(-1,0),(-.8,-.2),(-.2,-.28),(.5,-.24),(1.05,0),(.5,.24),(-.2,.28),(-.8,.2)],[(120,40,20),(230,100,60),(255,140,90),(255,186,140),WH,WH],1,a,s,x,y);im[pm(tr([(-.95,-.05),(1,-.05),(1,.05),(-.95,.05)],a,s,x,y))]=(130,220,190)
def ol_u(im,f,S):   # ola gigante
    HT=[30,42,56];g=eo(f/14);o=cl((f-62)/14);hx=-70+230*cl((f-8)/50)**.9
    yb=150+40*(1-g)+60*o
    hgt=104*g*(1-o)*np.exp(-np.clip(hx-X,0,None)/95.)*np.where(X>hx,np.clip(1-(X-hx)/26,0,1)**.55,1)+8+4*np.sin(X*.09-f*.4)
    top=yb-hgt;m=Y>top;u=(Y-top)/90;v=.86-u*.8+.13*np.sin(X*.10+Y*.13-f*.5)+.10*np.sin(X*.23-Y*.2+f*.35);grad(im,m,np.clip(v,0,.999),WATER[:5],.5);im[m&(Y<top+3.4)]=WH;im[m&(np.sin(X*.12+Y*.34-f*.55)>.93)&(Y>top+10)]=WATER[4]
    if g>.5 and o<.6:   # cresta que se enrosca
        cy_=yb-104*g*(1-o);
        q=path([(hx-30,cy_+9),(hx-6,cy_-5),(hx+18,cy_-2),(hx+34,cy_+13),(hx+34,cy_+30),(hx+22,cy_+37),(hx+13,cy_+29)],11,3.4);im[grow(q)]=WATER[0];im[q]=WATER[2];im[q&~sft(q,3,5)]=WH;im[q&~sft(q,-3,-3)]=WATER[1]
        for i in range(7):b=cir(hx-20+i*9+3*sin(f*.7+i),cy_-4+abs(i-2.5)*3.6,5+2*sin(f*.5+i*2));im[grow(b)]=WATER[3];im[b]=WH
        k=(f-14)/44;bx=hx-46;by=yb-hgt[0,int(min(W-1,max(0,bx)))]-8;tabla(im,bx,by,25,-.38+.1*sin(f*.5));flower(im,bx+2,by-1,5,f*.1,[(120,100,40),(220,200,120),(255,250,230),WH,WH,WH])
        S.p.add(3,hx+20,cy_+20,4,2,(10,22),'blob',WATER,10,14,.4,(1.6,3.8))
    for i,h in enumerate(HT):
        x=(96,140,180)[i];hit(im,x,112,f-h,WATER,1.8 if i<2 else 2.8,.8)
        if f==h:S.p.add(24+i*10,x,116,8,7,(12,26),'blob',WATER,16,10,.42,(1.8,4.6))
# ---------- TALA
SPI=[(20,50,70),(40,120,140),(90,200,200),(160,240,226),(224,255,246),WH]
def feather(im,x,y,s,a,p=SPI):
    poly3(im,[(0,-1),(.3,-.5),(.3,.25),(.08,.6),(-.08,.6),(-.3,.25),(-.3,-.5)],p,1,a,s,x,y);im[path(tr([(0,-.9),(0,1.1)],a,s,x,y),.6)]=p[0];im[pm(tr([(-.3,-.35),(.3,-.35),(.3,-.1),(-.3,-.1)],a,s,x,y))&pm(tr([(0,-1),(.3,-.5),(.3,.25),(-.3,.25),(-.3,-.5)],a,s,x,y))]=RED[2]
def ta_h(im,f,S,cx,cy):
    for d in(-.42,.42,0):feather(im,cx-12+abs(d)*-6,cy+d*22,17,pi/2+d*.9)
def ta_t(im,f,S,cx,cy):dots(im,f,cx-20,cy,SPI,8,42);ribs(im,f,cx-20,cy,(SPI[3],(240,120,60)),2,10)
def totem(im,x,y,s,f=0):   # 3 caras apiladas
    for i,(p,w) in enumerate((((60,24,14),(130,56,30),(190,90,50),(226,136,86),(250,200,150),WH),((14,50,56),(30,100,104),(60,160,150),(110,210,190),(200,250,230),WH),((90,50,10),(180,110,24),(230,170,50),(255,214,110),(255,244,190),WH)),1) if 0 else enumerate([([(60,24,14),(130,56,30),(190,90,50),(226,136,86),(250,200,150),WH],1),([(14,50,56),(30,100,104),(60,160,150),(110,210,190),(200,250,230),WH],1),([(90,50,10),(180,110,24),(230,170,50),(255,214,110),(255,244,190),WH],1)]):
        yy=y-s*(.5+i*.95);box(im,x-s*.6,yy-s*.46,x+s*.6,yy+s*.46,p,2)
        for d in(-1,1):e=box(im,x+d*s*.3-s*.15,yy-s*.2,x+d*s*.3+s*.15,yy+s*.02,[p[0],WH,WH,WH,WH,WH],1);disc(im,x+d*s*.3-1,yy-s*.12,max(2,int(s*.1)),(20,14,24))
        box(im,x-s*.36,yy+s*.17,x+s*.36,yy+s*.31,[p[0],(240,230,210),(250,244,230),WH,WH,WH],1)
        for q in(-.18,0,.18):im[(abs(X-x-q*s)<.6)&(Y>yy+s*.17)&(Y<yy+s*.31)]=p[0]
        if i==2:
            for d in(-1,1):poly3(im,[(d*.6,-.3),(d*1.7,-.75),(d*1.5,-.1),(d*1.62,.2),(d*.6,.25)],p,1,0,s,x,yy)
def ta_s(im,f,S):   # totem cae y aturde
    cx=72;k=cl((f-3)/6);y=124-110*(1-k*k);j=f-9;o=cl((f-38)/8)
    if f>=3:totem(im,cx+(2*sin(j*2.3) if 0<=j<6 else 0),y+90*o*o,29*1.0,f)
    hit(im,cx,122,j,SPI,2,.34);cracks(im,cx,126,j+1 if 0<=j<26 else 0,(240,140,70),WOOD,5) if 0<=j<26 else 0
    if j==0:S.p.add(16,cx,122,6,5,(10,22),'rock',WOOD,24,sz=(2,4.5));S.p.add(20,cx,118,7,3,(9,20),'px',SPI,14)
    if 6<=j<30:
        for i in range(4):a=i*TAU/4+j*.28;star5(im,cx+34*cos(a),18+8*sin(a),6 if sin(a)>0 else 4,a,GOLD)
def oso(im,x,y,s,f,op):   # espiritu del oso
    for i in range(9):   # melena de fuego espiritual
        b=-pi+i*pi/8;L=1.28+.16*sin(f*.7+i*1.7);poly3(im,[(cos(b-.24)*.9,sin(b-.24)*.86),(cos(b)*L,sin(b)*L),(cos(b+.24)*.9,sin(b+.24)*.86)],[SPI[1],SPI[1],SPI[2],SPI[3],SPI[4],WH],1,0,s,x,y)
    for d in(-1,1):sh3(im,cir(x+d*s*.7,y-s*.68,s*.3),SPI,2);im[cir(x+d*s*.7,y-s*.66,s*.15)]=SPI[1]
    m=np.hypot((X-x)/1.06,Y-y)<s*.94;sh3(im,m,SPI,4)
    if op>.05:
        q=(np.hypot((X-x)/1.05,(Y-y-s*.62)/max(.2,op*1.05))<s*.44);sh3(im,q,[SPI[0],(90,20,40),(150,30,50),(190,50,60),(190,50,60),WH],1)
        for d in(-1,1):
            im[pm([(x+d*s*.32,y+s*(.62-.40*op)),(x+d*s*.16,y+s*(.62-.42*op)),(x+d*s*.24,y+s*(.62-.05*op))])]=WH;im[pm([(x+d*s*.28,y+s*(.62+.42*op)),(x+d*s*.12,y+s*(.62+.44*op)),(x+d*s*.2,y+s*(.62+.12*op))])]=WH
    z=np.hypot((X-x)/1.25,Y-y-s*.2)<s*.34;sh3(im,z,[SPI[0],SPI[2],SPI[3],SPI[4],WH,WH],2);im[np.hypot((X-x)/1.3,Y-y-s*.05)<s*.13]=SPI[0]
    for d in(-1,1):
        im[pm([(x+d*s*.18,y-s*.2),(x+d*s*.62,y-s*.42),(x+d*s*.56,y-s*.12)])]=SPI[0];im[pm([(x+d*s*.24,y-s*.2),(x+d*s*.55,y-s*.34),(x+d*s*.5,y-s*.15)])]=(255,210,80)
        for i in range(2):q=line((x+d*s*(.62+i*.12),y+s*(.1+i*.16)),(x+d*s*(.86-i*.02),y+s*(.02+i*.2)),s*.04+.5);im[q]=RED[3]
def ta_u(im,f,S):   # espiritu ancestral
    g=eo(f/14)*(1-cl((f-66)/9));HT=[26,34,42,56];cx=112
    if g>.04:
        for i in range(12):   # circulo de plumas
            a=i*TAU/12+f*.05;R=94*g
            if sin(a)<0:feather(im,cx+R*cos(a),92+R*.42*sin(a),12*g,.3*sin(f*.2+i))
        op=max([0]+[1-abs(f-20)/7*1.0 if f<28 else 0]+[1-(f-h)/8 for h in(52,) if 0<=f-h<14]);op=cl(op if f<50 else 1-cl((f-62)/6));oso(im,cx,66+3*sin(f*.16),46*g*(1+.05*op*sin(f*2)),f,op)
        if op>.5:
            for i in range(3):R=(f*5+i*34)%102;m=ring(cx,90,R,2.6,.7)&(Y>86);im[m]=SPI[4]
        for i in range(12):
            a=i*TAU/12+f*.05;R=94*g
            if sin(a)>=0:feather(im,cx+R*cos(a),92+R*.42*sin(a),15*g,.3*sin(f*.2+i))
    for i,h in enumerate(HT):
        x,y=(70,156,112,112)[i],(92,86,104,88)[i];j=f-h;fl=(1,-1,1,1)[i];claws(im,x,y,(38,38,42,66)[i],j,SPI,fl)
        if i==3:claws(im,x,y,66,j-1,SPI,-1)
        hit(im,x,y,j,SPI,1.4 if i<3 else 2.8)
        if j==0:S.p.add(16 if i<3 else 44,x,y,7,2,(10,22),'px',SPI)
# ---------- CAMILA (bigotes)
MED=[(16,80,76),(46,164,146),(110,220,192),(180,244,222),(230,255,248),WH]
CAT=[(110,50,16),(214,120,40),(250,170,80),(255,206,130),(255,238,196),WH]
def gato(im,x,y,s,f,p=CAT,blink=0):
    for d in(-1,1):poly3(im,[(d*.25,-.6),(d*.82,-1.18),(d*.9,-.2)],p,1,0,s,x,y);im[pm(tr([(d*.45,-.65),(d*.74,-.95),(d*.76,-.45)],0,s,x,y))]=PINK[3]
    m=np.hypot((X-x)/1.14,Y-y)<s*.86;sh3(im,m,p,max(1,int(s*.12)))
    for d in(-.28,0,.28):im[pm(tr([(d-.07,-.86),(d+.07,-.86),(d,-.5)],0,s,x,y))&m]=p[1]
    q=np.hypot((X-x)/1.4,Y-y-s*.32)<s*.3;im[q]=p[4]
    for d in(-1,1):
        if blink:im[path([(x+d*s*.56,y-s*.02),(x+d*s*.4,y+s*.08),(x+d*s*.24,y-s*.02)],s*.05+.5)]=(50,26,20)
        else:im[cir(x+d*s*.4,y-s*.02,s*.16,1.25)]=(50,26,20);disc(im,x+d*s*.4-s*.08,y-s*.14,max(1,int(s*.1)),WH)
        for v in(.2,.38):im[line((x+d*s*.6,y+s*v),(x+d*s*1.22,y+s*(v+(v-.29)*.8)),max(.5,s*.025))]=(80,44,30)
        im[cir(x+d*s*.68,y+s*.26,s*.12)]=PINK[3]
    im[pm(tr([(-.1,.12),(.1,.12),(0,.24)],0,s,x,y))]=PINK[1];im[path([(x-s*.16,y+s*.36),(x-s*.06,y+s*.42),(x,y+s*.3),(x+s*.06,y+s*.42),(x+s*.16,y+s*.36)],max(.5,s*.03))]=(80,30,30)
def bi_h(im,f,S,cx,cy):paw(im,cx-12,cy,16,pi/2*0+.2*sin(f*.7),CAT)
def bi_t(im,f,S,cx,cy):
    for i in range(4):k=(f*.075+i/4)%1;paw(im,cx-32-34*k,cy+(-9 if i%2 else 9),6*(1-.4*k),pi/2,MED)
    dots(im,f,cx-18,cy,MED,6,44)
def curita(im,x,y,s,a):
    c=lambda u:tr([(u,0)],a,s,x,y)[0];m=path([c(-.9),c(.9)],s*.36);sh3(im,m,[(150,90,60),(224,160,120),(250,204,164),(255,226,196),WH,WH],1);im[pm(tr([(-.34,-.34),(.34,-.34),(.34,.34),(-.34,.34)],a,s,x,y))]=(255,240,224)
    for u in(-.66,-.52,.52,.66):
        for v in(-.12,.12):q=tr([(u,v)],a,s,x,y)[0];disc(im,q[0],q[1],1,(190,120,90))
def bi_s(im,f,S):
    g=eo(f/7)*(1-cl((f-40)/8));y=25+2.5*sin(f*.2);gato(im,48,y,19*g*(1+.1*sin(pi*cl((f-7)/6))),f,CAT,f%22<3);aura(im,g,MED,f=f)
    k=eo((f-10)/5)*(1-cl((f-40)/8))
    if k>.05:curita(im,48,84,17*k*(1+.4*(1-cl((f-10)/5))),-.6);curita(im,48,84,17*k*(1+.4*(1-cl((f-10)/5))),.6)
    rain(im,f,10,lambda im,x,yy,s,i:(plus(im,x,yy,4.6*s+.5,MED) if i%2 else heart(im,x,yy,4*s+.6)),11,14,82)
    hit(im,48,84,f-14,MED,1)
def bi_u(im,f,S):   # consulta de emergencia: gato gigante y botiquin
    cx=112;g=eo(f/9)*(1-cl((f-74)/8));op=eo((f-14)/7)
    if g<.03:return
    for i in range(12):   # rayos suaves
        b=f*.018+i*TAU/12;L=104*op*g;m=pm([(cx,66),(cx+cos(b-.1)*L,66+sin(b-.1)*L*.8),(cx+cos(b+.1)*L,66+sin(b+.1)*L*.8)]);im[m&(BAY<.5)]=MED[3 if i%2 else 4]
    gy=70+70*(1-op)+3*sin(f*.18)
    if op>.05:
        gato(im,cx,gy,40*g,f,CAT,(f%26)<4 or 40<f<48)
        q=path([(cx-26*g,gy+28),(cx-20*g,gy+40),(cx,gy+46),(cx+20*g,gy+40),(cx+26*g,gy+28)],2.6);im[grow(q)]=(30,40,60);im[q]=(80,100,130);q=cir(cx,gy+50,7*g);sh3(im,q,STEEL,2)   # estetoscopio
        r=cir(cx,gy-38*g,9*g);sh3(im,r,[(120,130,150),(200,210,226),WH,WH,WH,WH],1);plus(im,cx,gy-38*g,6*g,[RED[1],RED[1],RED[2],RED[2],RED[2],WH])
    B=[(110,20,30),(200,40,50),(240,240,248),WH,WH,WH];w=46*g
    m=(abs(X-cx)<w)&(Y>116)&(Y<149);sh3(im,m,[(110,20,30),(206,214,230),(246,248,252),WH,WH,WH],3);plus(im,cx,132,11*g,[RED[0],RED[1],RED[2],RED[2],RED[2],WH]);im[(abs(X-cx)<w)&(Y>116)&(Y<119)]=RED[2]
    if op<.3:poly3(im,[(-1,0),(1,0),(.94,-.3),(-.94,-.3)],[(110,20,30),(206,214,230),(246,248,252),WH,WH,WH],2,0,w,cx,116)
    for d in(-1,1):
        if op>.5:paw(im,cx+d*32*g,113,12*g,0,CAT)
    for i in range(5):
        a=i*TAU/5+f*.06;R=88*op*g;x,y=cx+R*cos(a),78+R*.5*sin(a)
        if op>.3:(curita(im,x,y,10*g,a+f*.05) if i%2 else paw(im,x,y,9*g,.3*sin(f*.3+i),(MED,PINK)[i//2%2]))
    rain(im,f,24,lambda im,x,y,s,i:(plus(im,x,y,6*s+.5,MED) if i%2 else heart(im,x,y,5.4*s+.6)),16,8,216,10,140,22)
    hit(im,cx,90,f-20,MED,2.4,1,10)
# ---------- MELISA (zumbi)
def zu_h(im,f,S,cx,cy):hexa(im,cx-10,cy,14,HON);star5(im,cx-10,cy,7,f*.3,[HON[0],HON[1],HON[4],WH,WH,WH])
def zu_t(im,f,S,cx,cy):
    for i in range(4):k=(f*.08+i/4)%1;hexa(im,cx-30-38*k,cy+11*sin(i*2.3+k*4),6.5*(1-.6*k),HON)
    ribs(im,f,cx-18,cy,(HON[3],HON[2]),2,8,2.6)
def zu_s(im,f,S):   # aguijon real
    x,y=76,72;j=f-9
    if f<9:
        k=eo(f/6);crown(im,x-44+2*sin(f),28,11*k,GOLD,0);poly3(im,[(-1,-.22),(.55,-.2),(1.1,0),(.55,.2),(-1,.22)],HON,2,.45,30*k,x-44,y-22);
        for d in(.2,.55):im[pm(tr([(-1+d,-.22),(-.85+d,-.22),(-.85+d,.22),(-1+d,.22)],.45,30*k,x-44,y-22))]=(50,28,18)
    thrust(im,(6,38),(132,98),j,15,HON,13);hit(im,x+4,y+1,j,HON,1.8)
    if j==0:S.p.add(20,x,y,7,2,(9,20),'blob',HON,sz=(1.8,4))
    if 2<=j<22:
        for i in range(7):b=i*pi/3;r_=0 if i==6 else 17;k=eo((j-2-i*.4)/4)*(1-cl((j-15)/6));(hexa(im,x+4+r_*cos(b),y+r_*sin(b),9*k,HON) if k>.15 else 0)
def zu_u(im,f,S):   # colmena real
    cx,cy=112,78;o=cl((f-68)/8);HT=[28,42,58]
    CE=[(q,r) for q in range(-5,6) for r in range(-3,4) if abs(q+r/2)<=4.6];CE.sort(key=lambda c:math.hypot(c[0]+c[1]/2,c[1]))
    for i,(q,r) in enumerate(CE):
        x,y=cx+(q+r/2)*22.6,cy+r*19.6;d=math.hypot(x-cx,y-cy);k=eo((f-d*.14)/6)*(1-cl((f-66-(130-d)*.05)/5))
        pu=max([0]+[1-abs(d-(f-h)*13)/16 for h in HT if 0<=f-h<11])
        if k>.12:hexa(im,x,y,12.6*k*(1+.12*max(0,pu)),HON if pu<.4 else [HON[1],HON[3],HON[4],WH,WH,WH],(i*7+3)%5!=0)
        if (i*7+3)%5==0 and k>.9:
            L=(5+12*cl((f-16-i*.3)/26));p=path([(x,y),(x,y+L)],4.4,3.4)|cir(x,y+L,4.4);im[grow(p)]=HON[1];im[p]=HON[3];im[cir(x-1.4,y+L-1.4,1.3)]=WH
    g=eo((f-12)/8)*(1-o)
    if g>.05:   # abeja reina
        y=cy-4+3*sin(f*.3);
        for d in(-1,1):
            for z,(a,b) in enumerate(((50,-22),(40,6))):w=np.hypot((X-cx-d*a*.62*g)/1.5,Y-y-b*g)<(16-3*z)*g*(1+.1*sin(f*2));im[grow(w)]=(90,130,170);im[w]=(214,240,255);im[w&~sft(w,2,2)]=WH
        m=np.hypot((X-cx),(Y-y-10*g)/1.25)<25*g;st=pm([(cx-7*g,y+36*g),(cx+7*g,y+36*g),(cx,y+54*g)]);sh3(im,st,[(30,16,12),(60,36,24),(90,60,40),(130,96,60),WH,WH],1);sh3(im,m,HON,3)
        for b in(8,20,31):im[m&(abs(Y-y-b*g)<3.4*g)]=(60,34,22)
        h=cir(cx,y-18*g,17*g);sh3(im,h,HON,3);face(im,cx,y-18*g,15*g,blink=f%24<3);crown(im,cx,y-37*g,11*g)
    for i,h in enumerate(HT):
        j=f-h
        for z in range(3+2*(i==2)):x,y=((46,60),(178,60),(112,132),(60,120),(166,122))[z];hit(im,x,y,j-2,HON,1.2 if i<2 else 1.9)
        if j==0:S.p.add(24+16*(i==2),cx,cy,9,2,(12,26),'blob',HON,50,30,.25,(1.8,4.6))
# ---------- ISABELA (estoque)
SIL=[(24,26,50),(66,74,112),(140,152,190),(204,214,236),(242,246,255),WH]
WR=[(90,80,110),(170,164,190),(226,222,238),(250,248,255),WH,WH]
def is_a(im,f,S):
    thrust(im,(0,50),(126,42),f,8,SIL,13)
    if f==1:S.p.add(12,94,44,5,1,(7,14),'px',SIL);S.p.add(4,94,44,3,2,(10,14),'pet',WR,sz=(3,4.5),g=.06)
def is_s(im,f,S):   # finta: tajo falso y dos estocadas
    if f<7:tajo(im,('line',16,112,120,34),f,9,ESP,15,3,.2,1.5,2,4,6)
    for a,b,h in(((0,88),(142,58),3),((8,44),(140,92),10)):thrust(im,a,b,f-h,10,SIL,14)
    if f in(4,11):S.p.add(16,100,70,6,2,(8,18),'px',SIL);S.p.add(4,100,70,4,2,(14,22),'pet',WR,sz=(3,5),g=.07)
def is_u(im,f,S):   # estocada final: silencio, una linea y todo se quiebra
    cx,cy=112,80;NAV=(18,20,44)
    k=eo((f-4)/9)*(1-cl((f-50)/7))
    if k>.02:   # luna y noche
        m=(abs(Y-cy)<58*k)&(NOI<1);e=np.clip(np.minimum(X,W-1-X)/26,0,1);m&=NOI<e+.03;im[m]=NAV;im[m&(abs(Y-cy)>58*k-2.4)]=SIL[3]
        q=m&cir(150,58,24);im[q]=SIL[3];im[q&cir(143,52,19)]=SIL[4];im[m&cir(158,62,4)]=SIL[2];im[m&cir(146,68,3)]=SIL[2]
        for i in range(18):r=random.Random(i);x,y=r.uniform(8,216),r.uniform(28,130);(disc(im,x,y,1+(i%3==0),SIL[4]) if m[int(y),int(x)] else 0)
        for i in range(9):   # rosas blancas cayendo
            r=random.Random(i+40);x,y=(r.uniform(10,214)+f*.7)%224,(r.uniform(20,140)+f*1.1);y=24+(y-24)%112;(petal(im,x,y,4.6,f*.12+i,WR,max(.35,abs(cos(f*.2+i)))) if abs(y-cy)<54*k else 0)
    j=f-24
    if -8<=j<0:glint(im,30,cy,(j+9)*4.4,(SIL[1],SIL[4]));sword(im,34,cy,46*eo((j+8)/4),pi/2,STEEL,GOLD)
    if 0<=j<30:
        if j>=6:tajo(im,('line',-10,cy,234,cy),8+j%7,60,ESP,7,12,.95,2,1,0,2)
        punta(im,(-20,cy),(226,cy),j,18,ESP,30,5)
        if j==0:S.p.add(24,cx,cy,10,0,(10,20),'px',SIL,80,2,0)
    if 34<=f<50:   # grietas
        q=random.Random(3)
        for z in range(11):
            b=z*TAU/11+.2;L=min(1,(f-33)/9);pts=[(cx,cy)]
            for u in range(5):pts.append((pts[-1][0]+cos(b+q.uniform(-.5,.5))*24,pts[-1][1]+sin(b+q.uniform(-.5,.5))*16))
            n=max(2,int(6*L));p=path(pts[:n],1.1);im[p]=WH
    j=f-50
    if j>=0:
        for a,b in(((0,150),(224,10)),((0,10),(224,150)),((-6,cy),(230,cy))):
            tcorte(im,a,b,j,22,ESP,36,int(a[1]))
        if j==0:S.p.add(34,cx,cy,9,3,(14,30),'rock',[NAV,(34,38,76),(70,80,130),SIL[3],WH,WH],60,34,.3,(3,8));S.p.add(20,cx,cy,7,3,(18,30),'pet',WR,40,24,.08,(4,6.5))
        if 2<j<20:k=eo((j-2)/4)*(1-cl((j-14)/6));rose(im,cx,cy,22*k,j*.04,WR) if k>.1 else 0
exec(open('./ur1.py').read().split('# ---------- CIPRIA\n')[1].split('def ci_h')[0]) 
def gen(w):
    U=lambda n,fn:make(w,'u',224,160,n,fn);B=lambda *a,**k:basic(w,*a,**k);E=lambda n,fn:make(w,'s',144,144,n,fn);A=lambda fn:make(w,'s',96,120,50,fn)
    if w=='morgana':B(mo_h,mo_t,HEX,'blob');E(52,mo_s);U(80,mo_u)
    if w=='nova':B(no_h,no_t,PLAS);E(40,no_s);U(82,lambda im,f,S:(no_u(im,f,S),orilla(im,1,0)))
    if w=='mei':B(mi_h,mi_t,RED,'pet');E(32,mi_s);U(80,mi_u)
    if w=='carmin':B(ca_h,ca_t,RED,'ht');E(40,ca_s);U(84,ca_u)
    if w=='miel':B(ml_h,ml_t,HON,'blob',sz=(1.6,3.4));E(26,ml_s);U(82,ml_u)
    if w=='melodia':B(mu_h,mu_t,WITCH,'st');A(mu_s);U(82,mu_u)
    if w=='ancla':B(an_h,an_t,WATER,'blob',sz=(1.8,3.6));E(52,an_s);U(84,lambda im,f,S:(an_u(im,f,S),orilla(im)))
    if w=='chilena':B(ch_h,ch_t,RED,'st');E(46,ch_s);U(84,ch_u)
    if w=='ola':B(ol_h,ol_t,WATER,'blob',sz=(1.8,3.8));E(52,ol_s);U(80,lambda im,f,S:(ol_u(im,f,S),orilla(im)))
    if w=='tala':B(ta_h,ta_t,SPI);E(48,ta_s);U(78,ta_u)
    if w=='bigotes':B(bi_h,bi_t,MED,'ht');A(bi_s);U(84,bi_u)
    if w=='zumbi':B(zu_h,zu_t,HON,'st');E(34,zu_s);U(80,zu_u)
    if w=='estoque':make(w,'a',128,88,16,is_a,4);E(32,is_s);U(78,is_u)
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
