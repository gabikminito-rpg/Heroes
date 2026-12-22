exec(open('./lrlib.py').read())
import sys
# ---------- DAKOTA
def dk_h(im,f,S,cx,cy):
    m=pm([(cx-16,cy-4.5),(cx-3,cy-4.5),(cx+5,cy-2),(cx+8,cy),(cx+5,cy+2),(cx-3,cy+4.5),(cx-16,cy+4.5)]);sh3(im,m,GOLD,2);im[(abs(X-cx+13)<1.2)&(abs(Y-cy)<4.5)]=GOLD[1]
def dk_t(im,f,S,cx,cy):
    for i,(w,p) in enumerate(((7,(200,60,20)),(5,(250,140,40)),(3,(255,220,120)))):
        L=54-i*12;m=(X<cx-14)&(X>cx-14-L)&(abs(Y-cy)<w*np.clip((X-cx+14+L)/L,0,1)*(1+.25*np.sin(X*.6+f*2)));im[m]=p
    for i in range(4):k=(f*.14+i/4)%1;q=cir(cx-20-46*k,cy+(-6,5,-3,7)[i]*(1+k),4.2*(1-k)+1);im[grow(q)]=(120,100,92);im[q]=(206,190,176)
def dk_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,[(120,30,10),(200,70,20),(250,150,50),(255,220,120),(255,246,206),WH],1.1)
    if e==1:S.p.add(16,cx,cy,6,2,(5,10),'px',GOLD);S.p.add(4,cx,cy,4,3,(6,10),'rock',WOOD,sz=(2,3))
def rop(im,m,f=0):im[grow(m)]=WOOD[0];im[m]=WOOD[4];im[m&(((X+Y).astype(int)+f)%6<2)]=WOOD[2]
def dk_s(im,f,S):   # lazo
    cx,cy=80,72
    def ring_(x,y,rx,ry,w=2.2):return path([(x+rx*cos(z*TAU/28),y+ry*sin(z*TAU/28)) for z in range(29)],w)
    if f<10:
        k=eo(f/6);x,y=cx,16+4*sin(f);rop(im,ring_(x,y,30*k,9*k),f*3);rop(im,path([(0,96),(14,60),(38,28),(x-28*k,y)],1.8),f)
    elif f<16:
        k=(f-9)/6;y=16+(cy-16)*k**1.6;rop(im,path([(0,96),(20,70-10*k),(cx-30,y)],1.8),f);rop(im,ring_(cx,y,34,10),f*3)
    elif f<42:
        t=eo((f-16)/5);w=1.5*sin(f*1.1)
        for i in range(3):rop(im,ring_(cx+w,cy-12+i*12,34-14*t+i%2*2,9-3*t,2.4),i*2)
        rop(im,path([(0,96),(30,88-6*t+3*sin(f)),(cx-20+w,cy)],1.8),f)
        kn=cir(cx-18+w,cy,5);im[grow(kn)]=WOOD[0];im[kn]=WOOD[3]
    hit(im,cx,cy,f-16,GOLD,1.5)
    if f==16:S.p.add(20,cx,cy+36,6,3,(8,18),'blob',[(90,70,60),(130,104,90),(190,170,150),(214,196,176),WH,WH],16,sz=(2,4.5))
def cross(im,x,y,R,a,c=(240,50,40)):
    m=ring(x,y,R,2.2)|ring(x,y,R*.55,1.6)
    for i in range(4):b=a+i*pi/2;m|=line((x+cos(b)*R*.7,y+sin(b)*R*.7),(x+cos(b)*R*1.25,y+sin(b)*R*1.25),1.2)
    im[grow(m)]=(70,6,10);im[m]=c;q=cir(x,y,1.8);im[q]=WH
def dk_u(im,f,S):   # duelo al mediodia: sol, mira y 6 tiros
    cx,cy=112,96;g=eo(f/10)*(1-cl((f-60)/8))
    if g>.05:
        sx,sy=112,44;R=25*g;t=np.arctan2(Y-sy,X-sx);r=np.hypot(X-sx,Y-sy)
        m=r<R*(1.42+.24*np.cos(12*t+f*.25));im[grow(m)]=(150,50,10);im[m]=(250,130,30);im[r<R*1.12]=(255,190,60);im[r<R]=(255,232,130);im[ring(sx,sy,R,2.4)]=(150,50,10)
        a=-pi/2-(1-cl(f/20))*2.2;h=line((sx,sy),(sx+cos(a)*R*.55,sy+sin(a)*R*.55),1.6)|line((sx,sy),(sx+cos(-pi/2)*R*.8,sy-R*.8),1.1)|cir(sx,sy,2.4);im[h]=(110,30,10)
        for i in range(12):b=i*TAU/12;disc(im,sx+cos(b)*R*.84-1,sy+sin(b)*R*.84-1,2,(110,30,10))
        # planta rodadora
        bx=-10+f*4.6;by=140-abs(sin(f*.22))*16;q=cir(bx,by,10);im[grow(q)]=WOOD[0];im[q&(np.sin((X-bx)*.9+(Y-by)*.5+f)+np.sin((Y-by)*1.1-(X-bx)*.4-f)>.1)]=WOOD[3]
    HS=[24,28,32,36,40,52]
    if 10<=f<58:
        k=eo((f-10)/8);jx=0 if f<24 else 3*sin(f*2.3);cross(im,cx+jx,cy,60-32*k+(6 if any(f==h for h in HS) else 0),(1-k)*2)
    for i,h in enumerate(HS):
        j=f-h;x,y=cx+(-14,12,-6,16,2,0)[i],cy+(-10,8,16,-14,2,0)[i];z=1 if i<5 else 2.4
        if j==0 or j==1:thrust(im,(0,y+18),(x+20,y),j,5*z**.6,[(120,30,10),(220,90,20),(250,150,50),(255,220,120),WH,WH],8,0)
        hit(im,x,y,j,[(120,30,10),(210,70,20),(250,150,50),(255,220,120),(255,246,206),WH],z)
        if j>=2 and f<66:q=cir(x,y,3.2 if i<5 else 6);im[grow(q)]=(150,120,90);im[q]=(24,16,18)
        if j==0:S.p.add(10 if i<5 else 40,x,y,5*z**.5,3,(8,18),'px',GOLD);S.p.add(1,20,y+16,1,5,(10,16),'coin',GOLD,sz=(2.5,3))
# ---------- SOLENNE
SUN=[(140,70,10),(224,140,24),(255,196,52),(255,230,120),(255,250,212),WH]
def sun(im,x,y,R,a,p=SUN,face=0,rays=10):
    if R<2:return
    for i in range(rays):
        b=a+i*TAU/rays;L=R*(1.75 if i%2==0 else 1.45);m=pm([(x+cos(b)*L,y+sin(b)*L),(x+cos(b+.22)*R*1.04,y+sin(b+.22)*R*1.04),(x+cos(b-.22)*R*1.04,y+sin(b-.22)*R*1.04)]);im[grow(m)]=p[0];im[m]=p[2]
    m=cir(x,y,R);sh3(im,m,p,max(1,int(R*.16)))
    if face:
        for s in(-1,1):im[path([(x+s*R*.36-R*.14,y-R*.05),(x+s*R*.36,y+R*.05),(x+s*R*.36+R*.14,y-R*.05)],max(.6,R*.05))]=p[0];im[cir(x+s*R*.55,y+R*.22,R*.13)]=(255,160,110)
        im[path([(x-R*.14,y+R*.28),(x,y+R*.36),(x+R*.14,y+R*.28)],max(.6,R*.05))]=p[0]
def so_t(im,f,S,cx,cy):
    for i in range(8):
        k=(f*.1+i/8)%1;x,y=cx-16-54*k,cy+12*sin(i*2.1+k*4)*(.4+k)
        if i%2:glint(im,x,y,9*(1-k)+2,(SUN[1],SUN[3]))
        else:disc(im,x,y,2,SUN[3])
    for r,c in((9,SUN[2]),(5,SUN[4])):m=(X<cx)&(X>cx-46)&(abs(Y-cy)<r*np.clip((X-cx+46)/46,0,1)**1.3);im[m]=c
def so_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,SUN)
    if e<8:sun(im,cx,cy,11*(1-e/9),e*.3)
    if e==1:S.p.add(14,cx,cy,5,1,(6,10),'px',SUN)
def so_s(im,f,S):   # por aliada: 96x120
    g=eo(f/8)*(1-cl((f-36)/9));beam(im,48,24*g,26,110,f,[SUN[0],SUN[2],SUN[3],SUN[4],SUN[4],WH] )
    if g>.05:
        k=f*.7
        for q in range(2):R=(14+(k+q*13)%26)*g;m=ring(48,110,R,2.6,.24);im[grow(m)]=SUN[1];im[m]=SUN[4]
    if 6<f<40 and f%3==0:S.p.add(1,48,106,1.2,3.4,(16,24),'gl',SUN,18,3,-.02,(2.4,4))
    for i in range(6):
        k=(f-9-i*4)/18
        if 0<=k<1:plus(im,20+i*11,106-70*k,4.4*sin(pi*min(1,k+.15)),SUN)
    sun(im,48,22,13*g,f*.09,SUN,1)
def so_u(im,f,S):   # amanecer: sol gigante sale y baña al equipo
    g=eo(f/6);up=eo(f/26);out=cl((f-66)/10);cx,cy=112,150-74*up;R=38
    for i in range(14):
        b=-pi+(i+.5)*pi/14*1+0.0;b=f*.02+i*TAU/14;L=150*eo((f-8)/14)*(1-out);w=.10
        if L>8:
            m=pm([(cx,cy),(cx+cos(b-w)*L,cy+sin(b-w)*L),(cx+cos(b+w)*L,cy+sin(b+w)*L)])&(Y<148);r=np.hypot(X-cx,Y-cy);im[m&(r<L*(1-.35*BAY))]=SUN[3] if i%2 else SUN[4]
    tmp=im.copy();sun(im,cx,cy,R*g*(1-out*.6),f*.05,SUN,1,14);im[Y>148]=tmp[Y>148]
    hz=(abs(Y-148)<2)&(abs(X-cx)<104*eo(f/10)*(1-out));im[grow(hz)]=SUN[1];im[hz]=SUN[4]
    for i in range(18):
        r=random.Random(i);k=(f-24-r.uniform(0,24))/20
        if 0<=k<1:x=112+r.uniform(-92,92);y=20+116*k;(plus if i%2 else heart)(im,x+4*sin(k*7+i),y,(4+2.5*r.random())*sin(pi*min(1,k*1.2+.12)),SUN if i%2 else PINK)
    if 20<f<62 and f%2==0:S.p.add(1,112,140,1.5,2.4,(16,26),'gl',SUN,90,4,-.02,(2.5,5))
    hit(im,cx,cy,f-26,SUN,2.4,1,10)
# ---------- HIEDRA
def vine(im,pts,w,p=LEAF,th=0):
    m=path(pts,w,max(.8,w*.45));sh3(im,m,[p[0],p[1],p[2],p[3],p[4],WH],1)
    for i in range(3,len(pts)-1,4):
        a=math.atan2(pts[i+1][1]-pts[i][1],pts[i+1][0]-pts[i][0]);s=1 if (i//4)%2 else -1;leaf(im,pts[i][0]+cos(a+s*1.4)*(w+4),pts[i][1]+sin(a+s*1.4)*(w+4),w*1.5+2.4,a+s*1.4+pi/2,p)
def hi_t(im,f,S,cx,cy):
    for i in range(11):
        k=(f*.075+i/11)%1;leaf(im,cx-10-58*k,cy+(16*(.3+k))*sin(i*2.2+k*6+f*.1),6.4*(1-.45*k),i+f*.5,LEAF,max(.35,abs(cos(f*.4+i))))
    for i in range(3):im[path([(cx-14-z*3,cy+(i-1)*9+4*sin(z*.5-f*.6+i)) for z in range(16)],1.6,.5)]=LEAF[4]
def hi_h(im,f,S,cx,cy):
    m,d,_=cres(cx-16,cy,24,9,-1.2,1.2,1);im[grow(m)]=LEAF[1];im[m]=LEAF[3];im[m&(d<.4)]=LEAF[5]
    for i in range(3):leaf(im,cx-1,cy-13+i*13,7.5,pi/2+(i-1)*.7,LEAF)
def hi_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,[LEAF[0],LEAF[1],LEAF[2],LEAF[3],LEAF[5],WH])
    if e==1:S.p.add(16,cx,cy,5,1,(6,11),'leaf',LEAF,sz=(3,5))
def hi_s(im,f,S):   # enredadera
    cx=72;out=cl((f-42)/8)
    for i in range(4):   # raices del suelo
        k=eo((f-i)/5)*(1-out);x=cx+(-46,-20,22,46)[i]
        if k>0:vine(im,[(x+(cx-x)*(z/12)**1.6*.7*k+3*sin(z*.8+i),126-z*4.4*k) for z in range(13)],3.4)
    n=eo((f-6)/12)
    if n>0 and out<1:
        pts=[]
        for z in range(int(56*n)+2):
            u=z/57;pts.append((cx+(34-10*eo((f-16)/6))*cos(u*17),118-u*82+5*sin(u*17)))
        b=[p for p in pts];vine(im,b,3.6*(1-out*.6))
    for i,(x,y) in enumerate(((46,96),(98,84),(54,60),(94,48),(72,36),(74,112))):
        k=eo((f-18-i*2)/5)*(1-out)
        if k>.1:flower(im,x,y,8*k,i+f*.03,PINK if i%2 else [(120,100,40),(220,200,120),(250,240,200),WH,WH,WH])
    hit(im,cx,80,f-18,[LEAF[0],LEAF[1],LEAF[2],LEAF[3],LEAF[5],WH],1.7)
    if f in(18,44):S.p.add(18,cx,80,6,2,(12,22),'leaf',LEAF,10,20,.12,(3,5.5))
def hi_u(im,f,S):   # bosque despierto
    out=cl((f-66)/8)
    cracks(im,112,148,f if f<60 else 0,WOOD[3],WOOD,8) if f<66 else 0
    T=[(112,14,1.25),(56,6,.95),(168,10,1.0),(20,20,.6),(204,22,.6)]
    for n,(x,h,s) in sorted(enumerate(T),key=lambda q:q[1][2]):
        k=eo((f-h)/8)*(1-out)*(1+.1*sin(pi*cl((f-h)/10)))
        if k<=.02:continue
        sw=2*sin(f*.12+n);H_=78*s*k
        tk=pm([(x-9*s,148),(x-5*s,148-H_*.5),(x-6*s+sw,148-H_*.8),(x+6*s+sw,148-H_*.8),(x+5*s,148-H_*.5),(x+10*s,148)])
        for q in(-1,1):tk|=path([(x+q*4*s,144),(x+q*16*s,146),(x+q*26*s,150)],3.4*s,1);tk|=path([(x,148-H_*.6),(x+q*14*s*k+sw,148-H_*.86)],3*s,1.6)
        sh3(im,tk,WOOD,2);c=np.zeros((H,W),bool);v=np.zeros((H,W))
        for dx,dy,r in((0,-1.05,20),(-19,-.88,15),(19,-.88,15),(-10,-1.2,15),(11,-1.2,15),(0,-.78,14)):
            a,b,R=x+dx*s*k+sw*1.4,148+dy*78*s*k,r*s*k;q=np.hypot(X-a,Y-b);e=R*(1+.08*np.sin(9*np.arctan2(Y-b,X-a)+n));c|=q<e;v=np.where(q<e,np.maximum(v,.93-np.hypot(X-a+.35*R,Y-b+.4*R)/(R+.1)*.6),v)
        im[grow(c)]=LEAF[0];grad(im,c,np.clip(v,0,.999),LEAF[1:5],.45)
        for z in range(5):
            r=random.Random(n*9+z);q=eo((f-h-10-z)/4)*(1-out)
            if q>.1:flower(im,x+r.uniform(-24,24)*s,148-78*s*(.8+.45*r.random()),5.6*q,z,PINK if z%2 else [(120,100,40),(220,200,120),(250,240,200),WH,WH,WH])
        hit(im,x,146,f-h,LEAF[1:]+[WH],1.4*s,.32)
        if f==h:S.p.add(int(16*s),x,144,6,6,(10,20),'rock',WOOD,14,sz=(2,4.5))
        if f==h+6:S.p.add(int(12*s),x,148-80*s,4,1,(18,30),'leaf',LEAF,20,10,.06,(3,5))
# ---------- PERLA
def crown(im,x,y,s,p=GOLD,gem=1):
    pts=[(-1,.55),(-1.12,-.5),(-.58,-.02),(0,-.85),(.58,-.02),(1.12,-.5),(1,.55)];m=pm(tr(pts,0,s,x,y));b=pm(tr([(-1,.35),(1,.35),(1,.72),(-1,.72)],0,s,x,y))
    sh3(im,m,p,max(1,int(s*.12)));sh3(im,b,p,1)
    for u,v in((-1.12,-.55),(0,-.92),(1.12,-.55)):q=cir(x+u*s,y+v*s,s*.13+.6);im[grow(q)]=p[0];im[q]=PINK[3]
    if gem and s>9:
        for u,c in((-.6,(90,170,255)),(0,(240,60,120)),(.6,(90,170,255))):q=pm(tr([(0,-.16),(.13,0),(0,.16),(-.13,0)],0,s,x+u*s,y+.53*s));im[q]=c
def pe_t(im,f,S,cx,cy):
    for i in range(3):im[path([(cx-10-z*3.2,cy+(i-1)*8+5*sin(z*.4-f*.7+i*2)) for z in range(17)],2,.5)]=(PINK[2],PINK[4],GOLD[3])[i]
    for i in range(5):k=(f*.1+i/5)%1;heart(im,cx-18-50*k,cy+13*sin(i*2.5+k*3),4.4*(1-k)+1.6)
def pe_h(im,f,S,cx,cy):star5(im,cx-4,cy,15,f*.4,PINK,2);star5(im,cx-4,cy,7,f*.4,GOLD)
def pe_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,PINK)
    if e==1:S.p.add(8,cx,cy,5,1,(6,10),'ht',PINK,sz=(3,4.5));S.p.add(7,cx,cy,5,1,(6,10),'st',GOLD,sz=(3,4.5))
def pe_s(im,f,S):   # corona sobre cada aliada
    g=1-cl((f-38)/8);k=cl((f)/10);y=4+22*(k*k)+(-6*abs(sin((f-10)*.45))*max(0,1-(f-10)/10) if f>10 else 0)
    if f>=10:
        for i in range(2):R=(12+((f*1.2+i*14)%28))*g;m=ring(48,110,R,2.6,.24);im[grow(m)]=PINK[1];im[m]=GOLD[4]
        for i in range(7):
            u=(f*.05+i/7)%1;x=48+30*cos(i*TAU/7+f*.09);yy=104-66*u
            if g>.4:(glint(im,x,yy,10*sin(pi*u),(PINK[1],PINK[3])) if i%2 else star5(im,x,yy,5*sin(pi*u)+.5,f*.2+i,GOLD))
        for i in range(3):   # flechas de poder
            u=((f-10)*.045+i/3)%1;yy=96-54*u;m=path([(38,yy+6),(48,yy),(58,yy+6)],2);
            if g>.4 and .08<u<.9:im[grow(m)]=PINK[0];im[m]=PINK[3]
    crown(im,48,y,17*g*eo(f/5));hit(im,48,26,f-10,GOLD,1)
    if f==10:S.p.add(14,48,30,4,2,(10,18),'st',GOLD,10,sz=(2.5,4.5))
def pe_u(im,f,S):   # decreto real: corona gigante, pergamino y fuegos artificiales
    g=1-cl((f-66)/8);op=eo((f-6)/12)*g
    if op>.03:   # pergamino
        w=78*op;m=(abs(X-112)<w)&(abs(Y-104)<26);sh3(im,m,[(110,70,40),(214,180,124),(246,226,178),(255,244,212),WH,WH],3)
        for i in range(4):q=(abs(Y-(90+i*8))<1)&(abs(X-112)<(w-16)*(1 if i<3 else .55));im[q]=(190,150,100)
        for s in(-1,1):
            x=112+s*w;q=(abs(X-x)<5)&(abs(Y-104)<31);sh3(im,q,GOLD,2);
            for v in(-1,1):b=cir(x,104+v*33,5);sh3(im,b,GOLD,1)
        q=eo((f-26)/4)
        if f>=24:sq_=cir(112,122,12*(1+.8*(1-q)));sh3(im,sq_,[(80,6,30),(170,20,60),(224,40,90),(250,110,150),WH,WH],2);heart(im,112,122,6,[(120,10,40)]*3+[WH]*3)
        hit(im,112,122,f-26,PINK,1.6)
    y=42+4*sin(f*.14)-60*(1-eo(f/10));crown(im,112,y,34*g)
    if 10<f<66:glint(im,112+(-34,34,0)[(f//6)%3],y-(18,18,32)[(f//6)%3],(6,12,18,12,8,4)[f%6],(GOLD[1],GOLD[4]))
    for i,(x,yy,h) in enumerate(((36,40,20),(188,44,26),(58,100,36),(170,104,42),(112,64,50))):   # fuegos
        j=f-h;p=(PINK,GOLD,BLUE,MAG,GOLD)[i]
        if -8<=j<0:k=(j+8)/8;im[line((x,150-(150-yy)*k+14),(x,150-(150-yy)*k),1.2)]=p[4]
        if 0<=j<14:
            for z in range(14):
                a=z*TAU/14;d=(8+30*eo(j/9))*(1 if z%2 else .7);d0=d*max(0,(j-3)/14);im[line((x+cos(a)*d0,yy+sin(a)*d0+.08*j*j),(x+cos(a)*d,yy+sin(a)*d+.08*j*j),1.3 if j<8 else .7)]=p[3] if z%2 else p[4]
                if j<11:disc(im,x+cos(a)*d-1,yy+sin(a)*d+.08*j*j-1,2,WH)
        if j==0:S.p.add(6,x,yy,4,1,(14,24),'st' if i%2 else 'ht',p,sz=(3,5))
# ---------- ARAMIS
def sword(im,x,y,L,a,p=STEEL,h=GOLD):
    m=pm(tr([(0,-1),(.045,-.9),(.045,0),(-.045,0),(-.045,-.9)],a,L,x,y));im[grow(m)]=p[0];im[m]=p[4];im[path(tr([(.02,-.9),(.02,0)],a,L,x,y),.6)]=p[2]
    g=path(tr([(-.17,-.02),(0,.03),(.17,-.02)],a,L,x,y),L*.03+.6)|path(tr([(0,.02),(0,.2)],a,L,x,y),L*.028+.6)|path(tr([(.14,-.02),(.15,.12),(.02,.2)],a,L,x,y),L*.015+.4);im[grow(g)]=h[0];im[g]=h[3]
def ar_a(im,f,S):
    thrust(im,(2,58),(124,38),f,9,BLUE,12)
    if f==1:S.p.add(14,92,43,5,1,(6,12),'px',GOLD)
    for i in range(4):   # plumitas
        if f>1:petal(im,92+(i-1.5)*13+2*sin(f*.6+i),36+f*2.2+i*3,4.4*(1-f/18),f*.2+i,STEEL)
def ar_s(im,f,S):   # doble estocada cruzada en X
    for i,(a,b,h) in enumerate((((2,104),(142,40),2),((2,40),(142,104),9))):thrust(im,a,b,f-h,11,GOLD if i else BLUE,14)
    for h in(3,10):
        if f==h:S.p.add(18,100,74,6,2,(8,16),'px',GOLD if h>5 else BLUE);S.p.add(5,100,74,4,2,(12,20),'pet',STEEL,sz=(3,5),g=.08)
    j=f-13
    if 0<=j<14:   # flor de lis
        k=eo(j/4)*(1-cl((j-9)/5));m=pm(tr([(0,-1),(.28,-.3),(.14,.35),(-.14,.35),(-.28,-.3)],0,17*k,72,70))
        for s in(-1,1):m|=path([(72+s*3*k,78),(72+s*11*k,66),(72+s*17*k,64),(72+s*17*k,73)],3*k+.2,1.5)
        m|=(abs(X-72)<12*k)&(abs(Y-79)<2);sh3(im,m,GOLD,1)
def ar_u(im,f,S):   # todos para una
    cx,cy=112,82;AN=[-.9,.2,1.2,2.3,3.4,4.5];HT=[14,19,24,29,34,39]
    for i in range(3):   # tres espadas llegan y chocan en alto
        k=eo((f-i*2)/7);
        if f<13 and k>0:sword(im,cx+(-1+i)*56*(1-k*.75),150-52*k,84,(-.45+i*.45)*k)
    hit(im,cx,36,f-9,GOLD,1.6)
    for i,h in enumerate(HT):
        a=AN[i];d=(cos(a),sin(a));A=(cx-d[0]*96,cy-d[1]*66);B=(cx+d[0]*66,cy+d[1]*46);thrust(im,A,B,f-h,13,BLUE if i%2 else [GOLD[0],GOLD[1],GOLD[2],GOLD[3],WH,WH],13)
        if f==h+1:S.p.add(12,cx,cy,7,2,(8,16),'px',BLUE if i%2 else GOLD)
    j=f-46
    if 0<=j<24:
        k=eo((j+1)/4)*(1-cl((j-18)/6))
        for i in range(3):
            a=(-.95,.95,0)[i];sword(im,cx-sin(a)*34*1,cy+cos(a)*34+6,78*k,a)
        hit(im,cx,cy-4,j,GOLD,2.6,.8,12)
        if j==0:S.p.add(30,cx,cy,9,3,(12,24),'px',GOLD);S.p.add(12,cx,cy,6,3,(16,28),'pet',[STEEL[0],STEEL[2],STEEL[3],STEEL[4],WH,WH],g=.08,sz=(4,6))
# ---------- SAKURA
def sk_t(im,f,S,cx,cy):
    for i in range(12):k=(f*.08+i/12)%1;petal(im,cx-8-60*k,cy+15*(.35+k)*sin(i*2.4+k*7),5.6*(1-.45*k),i+f*.5,PINK,max(.35,abs(cos(f*.35+i))))
def sk_h(im,f,S,cx,cy):flower(im,cx-6,cy,15,f*.35);
def sk_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,PINK)
    if e==1:S.p.add(18,cx,cy,5,1,(6,11),'pet',PINK,sz=(3,5))
def sk_s(im,f,S):   # petalo gigante que corta a un enemigo
    j=f-7
    if f<7:
        k=f/7;x,y=10+58*k,16+54*k*k;petal(im,x,y,17,f*1.3,PINK)
        for z in range(4):petal(im,x-10-z*9,y-12-z*7,6-z,f+z,PINK)
    slash(im,72,74,48,20,-2.5,.95,j,PINK,.9,3,11)
    if j==0:S.p.add(26,76,74,6,2,(12,24),'pet',PINK,8,8,.1,(3.5,6))
def sk_u(im,f,S):   # cerezo gigante + tormenta de petalos
    out=cl((f-68)/8);k=eo(f/12)*(1-out);x=112
    if k>.03:
        sw=2.4*sin(f*.13);tk=pm([(x-12*k,150),(x-6,128-10*k),(x-10+sw,110-30*k),(x+sw+2,108-30*k),(x+8,126-10*k),(x+14*k,150)])
        for a,b in(((x-4,96),(-44,62)),((x+4,92),(44,56)),((x,90),(-10,42))):tk|=path([(a[0],150-(150-a[1])*k),(x+b[0]*.55*k+sw,150-(150-b[1]-14)*k),(x+b[0]*k+sw,150-(150-b[1])*k)],5*k,2)
        sh3(im,tk,WOOD,2);c=np.zeros((H,W),bool);v=np.zeros((H,W))
        for dx,yy,r in((-52,60,19),(-30,44,22),(0,32,25),(30,40,22),(54,56,19),(-66,72,13),(68,70,13),(-14,54,18),(16,56,18)):
            a,b,R=x+dx*k+sw,150-(150-yy)*k,r*k;q=np.hypot(X-a,Y-b);e=R*(1+.09*np.sin(8*np.arctan2(Y-b,X-a)+dx));c|=q<e;v=np.where(q<e,np.maximum(v,.95-np.hypot(X-a+.3*R,Y-b+.4*R)/(R+.1)*.6),v)
        im[grow(c)]=PINK[0];grad(im,c,np.clip(v,0,.999),PINK[1:5],.45)
        for i in range(12):r=random.Random(i);flower(im,x+r.uniform(-62,62)*k+sw,150-(150-r.uniform(24,74))*k,4.6*eo((f-10-i*.6)/4)*(1-out),i,[PINK[1],PINK[2],PINK[4],WH,WH,WH])
    g=eo((f-14)/8)*(1-cl((f-62)/8))   # torbellino alrededor
    if g>0:
        for i in range(74):
            r=random.Random(i+50);a=r.random()*TAU+f*(.2+.1*r.random());h=((r.random()+f*.012)%1);R=(26+70*h**.8)*g;xx,yy=x+R*cos(a),144-112*h+R*.22*sin(a)
            petal(im,xx,yy,r.uniform(3,5.8)*(1 if sin(a)>0 else .7),a*2,PINK if sin(a)>-.2 else [PINK[0],PINK[0],PINK[1],PINK[2],PINK[3],WH],max(.35,abs(cos(f*.3+i))))
    for i,h in enumerate((26,36,46,58)):
        j=f-h;z=1 if i<3 else 1.5;slash(im,(84,140,112,112)[i],(96,88,100,88)[i],(42,42,48,66)[i],(17,17,18,26)[i],(-2.7,5.8,-3,-2.9)[i],(.6,2.5,.4,.7)[i],j,PINK,.85,3,11)
        if j==0:S.p.add(14+i*8,112,92,8,2,(12,24),'pet',PINK,30,20,.08,(4,6.5))
# ---------- MAREA
def me_a(im,f,S):   # sablazo con salpicon
    slash(im,52,60,46,22,-2.3,1.25,f,AGP,1,3,10)
    if f==1:S.p.add(22,84,60,6,4,(8,17),'blob',WATER,4,8,.4,(1.6,3.4))
def chest(im,x,y,s,op):
    b=pm(tr([(-1,0),(1,0),(.92,.8),(-.92,.8)],0,s,x,y));sh3(im,b,WOOD,2);im[b&(abs(Y-y-.4*s)<1)]=WOOD[0]
    a=-op*.9;l=pm([(x-s*1.03,y),(x-s*.95,y-s*(.55+.5*op)),(x-s*.5,y-s*(.78+.6*op)),(x+s*.5,y-s*(.78+.6*op)),(x+s*.95,y-s*(.55+.5*op)),(x+s*1.03,y)])
    if op>.3:
        sh3(im,l,WOOD,2);q=pm([(x-s*.8,y-1),(x-s*.7,y-s*.7),(x+s*.7,y-s*.7),(x+s*.8,y-1)]);im[q]=(60,24,20)
        for i in range(9):c=cir(x-s*.7+i*s*.175,y-s*(.1+.18*(i%2)),s*.17);im[grow(c)]=GOLD[0];im[c]=GOLD[3+(i%2)]
        sh3(im,b,WOOD,2)
    else:sh3(im,l,WOOD,2)
    for u in(-.72,.72):q=(abs(X-x-u*s)<s*.1)&(Y>y-(0 if op>.3 else s*.7))&(Y<y+s*.8)&(b|l);im[q]=GOLD[2]
    q=(abs(X-x)<s*.15)&(abs(Y-y-s*.12)<s*.19);im[grow(q)]=GOLD[0];im[q]=GOLD[4]
def me_s(im,f,S):   # cofre cae, abre y sale la X del tesoro
    j=f-8;y=100 if j>=0 else 100-(8-f)*16;sc=20
    if f<38:chest(im,72,y+(-abs(sin(j*.7))*7*max(0,1-j/9) if j>0 else 0),sc,eo((j-3)/4) if j>3 else 0)
    hit(im,72,112,j,GOLD,1.5,.4)
    if j==0:S.p.add(12,72,116,5,3,(8,16),'blob',[(90,70,50),(150,124,90),(200,176,130),(226,206,164),WH,WH],16,sz=(2,4))
    if j in(4,6,8,10,12):S.p.add(6,72,94,4,8,(16,28),'coin',GOLD,8,0,.55,(3,4.6),(-2.6,-.5),1)
    if j>=9:
        k=eo((j-8)/4)*(1-cl((f-38)/7));m=line((72-20*k,48-20*k),(72+20*k,48+20*k),4.2*k+.2)|line((72+20*k,48-20*k),(72-20*k,48+20*k),4.2*k+.2)
        if k>.1:sh3(im,m,RED,1);im[ring(72,48,(34+2*sin(f*.5))*k,2)]=RED[3]
        hit(im,72,48,j-9,RED,1.3)
def ship(im,x,y,s,f):
    u=lambda q:tr(q,.05*sin(f*.25),s,x,y)
    m=pm(u([(-1.15,-.42),(-.8,-.36),(-.72,-.18),(.72,-.18),(1.3,-.42),(1.02,.2),(.7,.42),(-.72,.42),(-1.02,.1)]))
    for px,h in((-.45,1.35),(.25,1.55),(.78,1.1)):mm=path(u([(px,-.2),(px,-h)]),s*.03+.5);im[grow(mm)]=WOOD[0];im[mm]=WOOD[3]
    for px,h,w in((-.45,1.25,.36),(.25,1.45,.42),(.78,1.02,.26)):
        q=pm(u([(px-w,-h),(px+w,-h),(px+w*1.15,-h*.62),(px+w*.95,-.34),(px-w*.8,-.34),(px-w*.75,-h*.62)]));sh3(im,q,[(50,30,50),(196,176,170),(236,222,206),(250,242,230),WH,WH],3)
        im[q&((X.astype(int)-int(x))//5%2==0)&(Y<y-h*s*.0)&False]=RED[2]
    sk=u([(.25,-1.02)])[0];q=cir(sk[0],sk[1],s*.17)|((abs(X-sk[0])<s*.1)&(Y>sk[1])&(Y<sk[1]+s*.25));im[q]=(40,30,50)
    for d in(-1,1):im[cir(sk[0]+d*s*.07,sk[1]+1,s*.045+.4)]=WH
    fl=u([(.25,-1.55),(.72,-1.66+.05*sin(f*.6)),(.25,-1.36)]);sh3(im,pm(fl),RED,1)
    sh3(im,m,WOOD,3);im[path(u([(-.98,-.06),(1.06,-.06)]),1.1)&m]=GOLD[3]
    for i in range(5):q=cir(*u([(-.62+i*.32,.12)])[0],s*.06+.5);im[grow(q)]=GOLD[1];im[q]=(24,14,20)
def me_u(im,f,S):   # abordaje
    k=eo(f/22);out=cl((f-64)/12);x=-60+148*k+90*out**1.5;g=eo(f/8)*(1-cl((f-72)/8))
    ship(im,x,106,46,f)
    for l,(yy,p,amp) in enumerate(((132,WATER[1],5),(139,WATER[2],4.5),(147,WATER[3],3.5))):
        yw=yy+26*(1-g)+amp*np.sin(X*.075+f*(.3+.07*l)+l*2)+2*np.sin(X*.19-f*.4);e=np.clip(np.minimum(X,W-1-X)/22,0,1);m=(Y>yw)&(NOI<e+.02);im[m]=p;im[m&(Y<yw+2.4)]=WATER[4] if l else WATER[3]
    if f<60 and f%2==0:S.p.add(3,x+50,132,3,4,(8,16),'blob',WATER,8,2,.4,(1.6,3.2))
    HT=[26,32,38,44,50,58]
    for i,h in enumerate(HT):
        tx,ty=(186,150,196,164,180,172)[i],(112,96,84,120,70,100)[i];sx,sy=x-26+i%5*15,110;j=f-h+6
        if 0<=j<6:
            u=j/6;q=cir(sx+(tx-sx)*u,sy+(ty-sy)*u-34*sin(pi*u),4.6 if i<5 else 8);im[grow(q)]=(90,80,110);im[q]=(30,26,40);disc(im,sx+(tx-sx)*u-2,sy+(ty-sy)*u-34*sin(pi*u)-2,2,WH)
            if j<3:q=cir(sx+6,sy,(5,9,7)[j]);im[grow(q)]=(230,110,30);im[q]=(255,236,170)
        FP=[(90,20,10),(200,60,20),(250,140,40),(255,210,90),(255,246,200),WH];hit(im,tx,ty,f-h,FP,1.3 if i<5 else 2.2)
        if f==h:S.p.add(12 if i<5 else 34,tx,ty,6 if i<5 else 9,3,(10,20),'px',FP);S.p.add(3 if i<5 else 8,tx,ty,5,3,(12,20),'rock',WOOD,sz=(2.5,4.5));S.p.add(5,tx,ty,3,1,(10,18),'blob',[(50,46,60),(90,86,100),(140,136,150),(180,176,190),WH,WH],g=-.05,sz=(3,6))
def orilla(im,l=1,r=1):
    e=np.ones_like(X)
    if l:e=np.minimum(e,X/20)
    if r:e=np.minimum(e,(W-1-X)/20)
    im[NOI>e+.02]=G
exec(open('./lr3.py').read())
