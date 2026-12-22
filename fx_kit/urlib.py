_d='./'
exec(open(_d+'lr1.py').read().split('def gen(')[0])
exec(open(_d+'lr2.py').read().split("exec(open('./lr3.py')")[0].replace("exec(open('./lrlib.py').read())",''))
exec(open(_d+'lr3.py').read().split('def gen(')[0])
STORM=[(20,14,56),(50,40,130),(104,86,214),(160,150,255),(218,214,255),WH]
PLAS=[(14,30,96),(24,90,190),(40,170,240),(130,226,255),(216,248,255),WH]
HON=[(110,54,6),(196,116,14),(244,176,30),(255,214,84),(255,242,176),WH]
CREAM=[(120,80,84),(226,190,180),(250,230,214),(255,246,236),WH,WH]
HEX=[(16,30,40),(20,86,84),(40,160,130),(110,226,170),(210,255,216),WH]
WITCH=[(24,10,40),(74,30,110),(140,60,180),(200,120,236),(238,200,255),WH]
FIREP=[(70,12,16),(160,30,20),(232,90,24),(255,170,50),(255,228,120),(255,250,214)]
def basic(id,head,trail,p,k='px',sz=(3,4.5)):
    def end(im,e,S,cx,cy):
        hit(im,cx,cy,e-1,p)
        if e==1:S.p.add(9,cx,cy,5,1,(6,10),k,p,sz=sz);S.p.add(8,cx,cy,5,1,(5,9),'px',p)
    proj(id,head,trail,end)
def dots(im,f,cx,cy,p,n=9,L=54,amp=13,g=1):
    for i in range(n):
        k=(f*.09+i/n)%1;x,y=cx-10-L*k,cy+amp*sin(i*2.3+k*5)*(.35+.65*k)
        if g and i%3==0:glint(im,x,y,9*(1-k)+2,(p[1],p[3]))
        else:disc(im,x,y,2 if k<.6 else 1,p[3] if i%2 else p[4])
def ribs(im,f,cx,cy,cs,n=2,amp=8,w=1.9):
    for i in range(n):im[path([(cx-6-z*3.2,cy+amp*sin(z*.42-f*.65+i*TAU/n)*(1-z/22)) for z in range(18)],w,.5)]=cs[i%len(cs)]
def poly3(im,pts,p,r=2,a=0,s=1,x=0,y=0,sx=1):m=pm(tr(pts,a,s,x,y,sx));sh3(im,m,p,r);return m
def box(im,x0,y0,x1,y1,p,r=1):m=(X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1);sh3(im,m,p,r);return m
def aura(im,g,p,x=48,y=110,f=0):
    for i in range(2):R=(12+((f*1.3+i*14)%28))*g;m=ring(x,y,R,2.6,.24);im[grow(m)]=p[1];im[m]=p[4]
def rain(im,f,t0,fn,n=10,x0=20,x1=76,y0=36,y1=104,T=16):
    for i in range(n):
        r=random.Random(i*7+1);k=(f-t0-r.uniform(0,22))/T
        if 0<=k<1:fn(im,x0+(x1-x0)*r.random()+3*sin(k*6+i),y0+(y1-y0)*k,sin(pi*min(1,k*1.2+.15)),i)
def face(im,x,y,s,c=(40,26,44),blink=0,smile=1):
    for d in(-1,1):
        im[(abs(X-x-d*s*.42)<max(.6,s*.1))&(abs(Y-y)<(s*.2 if not blink else .6))]=c;im[cir(x+d*s*.72,y+s*.32,s*.16)]=(255,150,170)
    if smile:im[path([(x-s*.18,y+s*.3),(x,y+s*.42),(x+s*.18,y+s*.3)],max(.5,s*.05))]=c
def bee(im,x,y,s,f,flip=1,big=0):
    for d in(-.5,.25):
        w=cir(x+d*s*flip*-.2-s*.1*flip,y-s*(.75+.25*sin(f*2.2)),s*.5,1.25)&~cir(x,y+s*.3,s*.6);im[grow(w)]=(120,150,190);im[w]=(226,244,255)
    m=np.hypot((X-x)/1.25,Y-y)<s*.72;st=pm([(x-flip*s*.8,y-s*.18),(x-flip*s*1.35,y),(x-flip*s*.8,y+s*.18)]);im[grow(st)|grow(m)]=(40,24,16);im[st]=(60,40,30);im[m]=HON[3];im[m&(Y<y-s*.25)]=HON[4]
    for b in(-.35,.12):im[m&(abs((X-x)*flip-b*s)<s*.13)]=(50,30,20)
    if s>4:disc(im,x+flip*s*.55-1,y-s*.15,max(1,int(s*.2)),(30,20,20))
def note(im,x,y,s,p,k=0,a=0):
    m=np.zeros((H,W),bool);h=lambda dx:pm(tr([(-.5+dx,1),(-.2+dx,.68),(.35+dx,.72),(.42+dx,1.05),(0+dx,1.3),(-.42+dx,1.25)],a,s,x,y));st=lambda dx:path(tr([(.36+dx,1),(.36+dx,-1)],a,s,x,y),s*.09+.5)
    if k:m=h(-.6)|h(.7)|st(-.6)|st(.7)|pm(tr([(-.28,-1.05),(1.1,-1.2),(1.1,-.75),(-.28,-.6)],a,s,x,y))
    else:m=h(0)|st(0)|path(tr([(.36,-1),(.8,-.55),(.75,-.1)],a,s,x,y),s*.1+.5)
    im[grow(m)]=p[0];im[m]=p[3];im[m&~sft(m,1,1)]=p[4]
def skull(im,x,y,s,p,op=0):
    m=cir(x,y-s*.15,s*.8,.92)|((abs(X-x)<s*.46)&(Y>y)&(Y<y+s*(.75+op)));sh3(im,m,p,max(1,int(s*.14)))
    for d in(-1,1):e=cir(x+d*s*.33,y-s*.08,s*.23,1.1);im[e]=p[0]
    im[pm([(x,y+s*.18),(x-s*.1,y+s*.36),(x+s*.1,y+s*.36)])]=p[0]
    for d in(-.22,0,.22):im[(abs(X-x-d*s)<max(.5,s*.035))&(Y>y+s*.5)&(Y<y+s*(.75+op))]=p[0]
def hexa(im,x,y,R,p,fill=1):
    m=pm([(x+R*cos(i*pi/3+pi/6),y+R*sin(i*pi/3+pi/6)) for i in range(6)]);n=pm([(x+R*.72*cos(i*pi/3+pi/6),y+R*.72*sin(i*pi/3+pi/6)) for i in range(6)]);im[grow(m)]=p[0];im[m]=p[2];im[n]=p[1] if not fill else p[3]
    if fill:im[n&(Y<y-R*.1)&(X<x)]=p[4]
def anchor(im,x,y,s,a=0,p=STEEL):
    T=lambda q:tr(q,a,s,x,y);c=T([(0,-.82)])[0];m=path(T([(0,-.6),(0,.85)]),s*.11)|path(T([(-.42,-.36),(.42,-.36)]),s*.09)|(cir(*c,s*.24)&~cir(*c,s*.12))|path(T([(.78*cos(z*pi/12),.18+.7*sin(z*pi/12)) for z in range(13)]),s*.12)
    for d in(-1,1):m|=pm(T([(d*1.0,.3),(d*.78,-.08),(d*.52,.34)]))
    sh3(im,m,p,max(1,int(s*.08)))
def paw(im,x,y,s,a,p):
    m=np.hypot(X-x,(Y-y-s*.2)/.85)<s*.52
    for b in(-.95,-.32,.32,.95):q=(x+sin(b+a)*s*.78,y+s*.1-cos(b+a)*s*.78);m|=cir(*q,s*.23,1.15)
    if s>5:sh3(im,m,p,1)
    else:im[m]=p[3]
def claws(im,x,y,s,j,p,fl=1):
    if not 0<=j<11:return
    for i in(-1.5,-.5,.5,1.5):thrust(im,(x+i*s*.36-fl*s*.55,y-s),(x+i*s*.36+fl*s*.55,y+s),j,s*.13,p,11,0)
def ball_s(im,x,y,R,a):
    m=cir(x,y,R);im[grow(m)]=(30,26,40);im[m]=WH;im[m&~sft(m,-max(1,int(R*.2)),-max(1,int(R*.2)))]=(190,196,214)
    for i in range(6):
        if i==0:q=cir(x+R*.12*cos(a),y+R*.12*sin(a),R*.33)
        else:b=a+i*TAU/5;q=cir(x+cos(b)*R*.92,y+sin(b)*R*.92,R*.3);im[line((x+cos(b)*R*.3,y+sin(b)*R*.3),(x+cos(b)*R*.7,y+sin(b)*R*.7),.5)&m]=(60,54,74)
        im[q&m]=(44,38,58)
