import numpy as np, math
from PIL import Image,ImageDraw
K=(23,17,10)
PAL=dict(K='#17110a',W='#ffffff',w='#cfe0f4',G='#c4ccd8',g='#5a6070',j='#33343e',Y='#ffd23f',y='#c98a2a',R='#e0322e',r='#8e1c26',B='#3f7fd8',b='#26407e',M='#a8703c',m='#6a4424',P='#ff8fc0',p='#d0508a',V='#6cc24a',v='#2f7a3a',O='#ff8a2a',o='#c85a14',C='#6fe0f0',c='#2aa0b8',U='#9a5ad8',u='#5a2f90',S='#ffd9b8',T='#ecc87a',t='#b98a44',N='#fff0c8')
def hx(c):
    c=c.lstrip('#');c=c if len(c)==6 else ''.join(q*2 for q in c);return tuple(int(c[i:i+2],16) for i in(0,2,4))
def mx(a,b,t):a=hx(a) if isinstance(a,str) else a;b=hx(b) if isinstance(b,str) else b;return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
class L:
    def __init__(s,w=52,h=52):s.w,s.h=w,h;s.a=np.zeros((h,w,4),np.uint8);s.l=None
    def ini(s):s.l=np.zeros_like(s.a);return s
    def fin(s,ol=True):
        l=s.l;m=l[...,3]>0
        if ol:
            e=np.zeros_like(m);e[1:]|=m[:-1];e[:-1]|=m[1:];e[:,1:]|=m[:,:-1];e[:,:-1]|=m[:,1:];e&=~m;l[e]=(*K,255);m=m|e
        s.a[m]=l[m];s.l=None
    def px(s,x,y,c):
        x,y=math.floor(x+.5),math.floor(y+.5)
        if 0<=x<s.w and 0<=y<s.h:s.l[y,x]=(*(hx(PAL.get(c,c)) if isinstance(c,str) else c),255)
    def R(s,x,y,w,h,c):
        for j in range(int(h)):
            for i in range(int(w)):s.px(x+i,y+j,c)
    def E(s,cx,cy,rx,ry,c,f=None):
        for y in range(max(0,int(cy-ry-1)),min(s.h,int(cy+ry+2))):
            for x in range(max(0,int(cx-rx-1)),min(s.w,int(cx+rx+2))):
                if((x-cx)/rx)**2+((y-cy)/ry)**2<=1 and(f is None or f(x,y)):s.px(x,y,c)
    def L(s,x0,y0,x1,y1,c,w=1):
        n=int(max(abs(x1-x0),abs(y1-y0)))or 1
        for i in range(n+1):
            for a in range(w):s.px(x0+(x1-x0)*i/n+a,y0+(y1-y0)*i/n,c)
    def P(s,pts,c):
        im=Image.new('1',(s.w,s.h));ImageDraw.Draw(im).polygon([(round(p[0]),round(p[1])) for p in pts],fill=1);m=np.array(im)
        for y,x in zip(*np.nonzero(m)):s.px(x,y,c)
    def T(s,g,x,y,f=False):
        for j,r in enumerate(g):
            for i,ch in enumerate(r[::-1] if f else r):
                if ch in PAL:s.px(x+i,y+j,ch)
CX,CY,RX,RY,BY,BW,BH=26,25,10.5,9.5,34,9,8
# ---------- pelo de atras ----------
def atras(c,d,q,y0):
    h,hl,hd=d['h'],d['hl'],d['hd'];cx,cy,rx,ry=CX,CY+y0,RX,RY;t=d.get('lz','#c8283c')
    if q=='bob':c.ini();c.E(cx,cy+1,rx+2,ry+2,hd,lambda x,y:y<cy+ry*.98);c.fin()
    elif q=='corto':
        c.ini();c.E(cx,cy+.5,rx+1.7,ry+1.6,hd,lambda x,y:y<cy+ry*.62)
        for s in(-1,1):c.P([(cx+s*rx*.7,cy),(cx+s*(rx+3),cy+ry*.55),(cx+s*rx*.75,cy+ry*.8)],hd)
        c.fin()
    elif q=='picos':
        c.ini();c.E(cx,cy,rx+1.5,ry+1.5,h,lambda x,y:y<cy+ry*.7)
        for a in(5,30,62,95,125,155,178):
            v=math.radians(a);r=1.32;c.P([(cx-math.cos(v-.22)*rx,cy-math.sin(v-.22)*ry),(cx-math.cos(v)*rx*r,cy-math.sin(v)*ry*r),(cx-math.cos(v+.22)*rx,cy-math.sin(v+.22)*ry)],h)
        c.fin()
    elif q=='largo':c.ini();c.E(cx,cy+1,rx+2,ry+2,hd,lambda x,y:y<cy+3);c.P([(cx-rx-1.6,cy),(cx+rx+1.6,cy),(cx+rx+1.4,BY+BH-1),(cx+rx*.6,BY+BH+1),(cx-rx*.6,BY+BH+1),(cx-rx-1.4,BY+BH-1)],hd);[c.L(cx+s*(rx+.4),cy+3,cx+s*(rx+.2),BY+5,h) for s in(-1,1)];c.fin()
    elif q=='onda':
        c.ini();c.E(cx,cy+1,rx+2,ry+2,hd,lambda x,y:y<cy+4)
        for s in(-1,1):
            for i,(a,b,r) in enumerate([(1.02,.35,3.4),(1.2,.75,3.6),(1.12,1.15,3.6),(1.3,1.5,3.2)]):c.E(cx+s*rx*a,cy+ry*b,r,r,h if i%2 else hd)
            c.R(cx-3 if s<0 else cx,cy+4,3,9,hd)
        c.fin()
    elif q=='pony':
        c.ini();c.E(cx,cy+1,rx+1.5,ry+1.3,hd,lambda x,y:y<cy+ry*.6);c.fin();c.ini();x,y=cx-rx*.72,cy-ry*.86
        c.P([(x+2,y-2),(x-3,y-3),(x-8,y+3),(x-10,y+11),(x-7,y+19),(x-4,y+13),(x-1,y+6)],h);c.L(x-4,y,x-7,y+9,hl);c.L(x-5,y+9,x-7,y+16,hd);c.fin();c.ini();c.R(x,y-1,2,4,t);c.fin()
    elif q=='dos':
        c.ini();c.E(cx,cy+1,rx+1.5,ry+1.3,hd,lambda x,y:y<cy+ry*.7);c.fin()
        for s in(-1,1):
            c.ini();x,y=cx+s*(rx+.5),cy-ry*.45;c.P([(x,y-3),(x+s*5,y),(x+s*7,y+9),(x+s*5,y+18),(x+s*2,y+13),(x,y+5)],h);c.L(x+s*3,y+1,x+s*4,y+10,hl);c.fin();c.ini();c.R(x-(s<0),y-2,2,4,t);c.fin()
    elif q=='bunes':
        for s in(-1,1):c.ini();c.E(cx+s*rx*.86,cy-ry*.92,4.6,4.4,h);c.E(cx+s*rx*.86-1,cy-ry*1.08,2,1.4,hl);c.fin()
    elif q=='bunesb':
        for s in(-1,1):c.ini();c.E(cx+s*rx*1.02,cy+ry*.62,3.2,3,h);c.px(cx+s*rx*1.02,cy+ry*.5,hl);c.fin()
    elif q=='mono':c.ini();c.E(cx-1,cy-ry*1.12,4.6,3.8,h);c.E(cx-2,cy-ry*1.2,2,1.2,hl);c.fin()
    elif q=='monol':
        c.ini();bx,by=cx-rx*.62,cy-ry*1.1;c.L(bx-3,by+4,bx+7,by-5,t);c.fin();c.ini();c.E(bx,by,4.4,4,h);c.E(bx-1,by-1,2,1.4,hl);c.fin()
    elif q=='rizos':
        c.ini()
        for a,b,r in[(-1.05,-.3,.5),(-1.15,.35,.48),(-.8,.95,.44),(1.05,-.3,.5),(1.12,.35,.46),(.8,.9,.4),(-.55,-.95,.5),(.55,-.95,.5),(0,-1.15,.5)]:c.E(cx+a*rx,cy+b*ry,rx*r,ry*r,h)
        for a,b in[(-1.2,.6),(-.95,1.1),(1.2,.6),(.95,1.05)]:c.E(cx+a*rx,cy+b*ry,rx*.2,ry*.16,hd)
        c.fin()
    elif q=='salvaje':
        c.ini();c.E(cx,cy,rx+1.5,ry+1.5,h)
        for a in range(-20,201,22):
            v=math.radians(a);r=1.42 if(a//22)%2 else 1.24;c.P([(cx-math.cos(v-.24)*rx,cy-math.sin(v-.24)*ry),(cx-math.cos(v)*rx*r,cy-math.sin(v)*ry*r),(cx-math.cos(v+.24)*rx,cy-math.sin(v+.24)*ry)],h)
        for s in(-1,1):c.P([(cx+s*rx*.6,cy),(cx+s*(rx+2),cy),(cx+s*(rx+2.5),cy+ry*1.35),(cx+s*rx*.95,cy+ry*1.1)],hd)
        c.fin()
def trenzas(c,d,y0,lado=(-1,1)):
    for s in lado:
        c.ini()
        for i in range(3):c.E(CX+s*(RX*.88+i*.3),CY+y0+RY*.72+i*3.3,2.1,2,d['h'] if i%2==0 else d['hl'])
        c.R(CX+s*(RX*.88+.8)-1,CY+y0+RY*.72+9,2,2,d.get('lz','#c8283c'));c.fin()
# ---------- flequillo ----------
FL={'zz':[0,1,1,0,1,2,1,0],'rec':[1,1,1,1,1,1,1,1],'par':[3,2,1,-1,-1,1,2,3],'alto':[1,0,-1,-1,-1,-1,0,1],'pic':[0,2,0,2,0,2,0,2],'lad':[3,2,1,0,0,0,1,1]}
def frente(c,d,y0):
    cx,cy,rx,ry=CX,CY+y0,RX,RY;f=d.get('fl','zz');sd=d.get('sd',.4);base=cy-ry*.24;c.ini()
    for y in range(c.h):
        for x in range(c.w):
            if((x-cx)/(rx+1))**2+((y-cy)/(ry+1))**2>1:continue
            u=(x-(cx-rx-1))/(2*rx+3)
            if f=='sw':lim=base-1+u*4
            elif f=='ojo':lim=base-1+max(0,u-.45)*13
            else:lim=base+FL[f][max(0,min(7,int(u*8)))]
            if y<lim or(abs(x-cx)>rx-1.6 and y<cy+ry*sd):c.px(x,y,d['h'])
    m=c.l[...,3]>0
    for x in range(int(cx-rx*.62),int(cx+rx*.5)):
        yy=int(round(cy-ry*.62-(1-((x-cx)/rx)**2)*ry*.1))
        for q in(0,1):
            if m[yy+q,x]and(x-int(cx))%4!=3:c.px(x,yy+q,d['hl'] if d['h']not in('#fbfaff',) else d['hd'])
    c.fin()
def lazo(c,x,y,col,z=4):c.ini();c.P([(x,y),(x-z,y-3),(x-z,y+2)],col);c.P([(x,y),(x+z,y-3),(x+z,y+2)],col);c.px(x,y,'#fff4ec');c.fin()
def flor(c,x,y,a,b='#ffd23f'):c.ini();[c.R(x+i,y+j,2,2,a) for i,j in((-1,-3),(-3,-1),(1,-1),(-1,1))];c.R(x-1,y-1,2,2,b);c.fin()
# ---------- gorros y adornos de la cabeza ----------
def gorro(c,d,g,y0):
    cx,cy,rx,ry=CX,CY+y0,RX,RY;n,*a=g if isinstance(g,(list,tuple)) else(g,);A=a[0] if a else None;B=a[1] if len(a)>1 else None;t=cy-ry
    def cap(col,lim,ex=1.6,k=1.0):
        c.E(cx,cy-.5,rx+ex,(ry+ex)*k,col,lambda x,y:y<lim)
    if n=='lazo':lazo(c,cx+(B or 0),t+2,A,4)
    elif n=='vincha':
        c.ini()
        for x in range(int(cx-rx),int(cx+rx)+1):
            yy=cy-ry*.5-(1-((x-cx)/rx)**2)*ry*.14;c.px(x,yy,A);c.px(x,yy+1,A)
        c.fin(False)
    elif n=='flor':flor(c,cx+(B if B is not None else -7),t+4,A)
    elif n=='estrella':c.ini();c.T(['..Y..','YYYYY','.YYY.','YY.YY'] if A=='#ffd23f' else ['..W..','.WWW.','WWWWW','.WWW.','..W..'],cx+(B if B is not None else -7)-2,t+2);c.fin()
    elif n=='halo':
        c.ini();c.E(cx,t-4.5,6.6,2.3,'#ffd84a');c.fin();m=np.zeros(c.a.shape[:2],bool)
        for x in range(cx-4,cx+5):m[int(t-5),x]=1
        c.a[m]=(255,255,255,0)
    elif n=='corona':c.ini();c.T(['Y..Y..Y','YY.Y.YY','YYYYYYY','YRYBYRY'],cx-3,t-3);c.fin()
    elif n=='tiara':
        c.ini()
        for x in range(int(cx-rx+1),int(cx+rx)):c.px(x,cy-ry*.42-(1-((x-cx)/rx)**2),'Y')
        c.E(cx,cy-ry*.5,1.4,1.6,'#fff0a0');c.fin(False)
    elif n=='boina':c.ini();c.E(cx-1.5,t+1,rx+1.8,4.6,A);c.E(cx-4,t-1,4,1.3,mx(A,'#fff',.4));c.L(cx-rx,t+5,cx+rx-2,t+4,mx(A,'#000',.3));c.R(cx-2,t-5,2,2,A);c.fin()
    elif n=='gato':c.ini();cap(A,cy-ry*.34);[c.P([(cx+s*rx*.95,cy-ry*.7),(cx+s*rx*.9,t-4),(cx+s*rx*.35,t)],A) for s in(-1,1)];c.R(cx-rx,cy-ry*.44,2*rx+1,2,mx(A,'#fff',.2));c.fin()
    elif n=='gorra':c.ini();c.E(cx,t+1,rx+2,4.4,A);c.R(cx-rx+1,t+4,2*rx-1,2,B);c.fin();c.ini();c.R(cx-6,t+7,13,1,'#17110a');c.R(cx-1,t+3,3,3,'Y');c.fin()
    elif n=='vaquera':c.ini();c.E(cx,t+4,rx+5.5,2.5,A);c.fin();c.ini();c.P([(cx-7,t+3),(cx-6,t-4),(cx-2,t-3),(cx+2,t-5),(cx+6,t-3),(cx+7,t+3)],A);c.R(cx-7,t+1,15,2,B);c.fin()
    elif n=='bruja':c.ini();c.E(cx,t+4,rx+5,2.6,A);c.fin();c.ini();c.P([(cx-8,t+3),(cx-5,t-5),(cx-7,t-11),(cx-2,t-9),(cx+4,t-3),(cx+8,t+3)],A);c.R(cx-7,t+1,15,2,B);c.px(cx+2,t-2,mx(A,'#fff',.35));c.px(cx-2,t-5,mx(A,'#fff',.35));c.fin()
    elif n=='mosq':c.ini();c.E(cx,t+3.6,rx+5,2.8,A);c.fin();c.ini();c.E(cx,t+.5,7.5,4,A,lambda x,y:y<t+4);c.R(cx-7,t+2,15,1,'Y');c.fin();c.ini();[c.E(cx-6-i*1.6,t-1-i*.9,2.6,2,'#ffffff' if i%2==0 else '#dfe6f4') for i in range(4)];c.fin()
    elif n=='panuelo':c.ini();cap(A,cy-ry*.36);c.P([(cx+rx,cy-ry*.6),(cx+rx+5,cy-ry*.85),(cx+rx+4,cy-ry*.3)],A);c.px(cx-3,t+3,'#fff');c.px(cx+3,t+4,'#fff');c.fin();c.ini();c.R(cx-rx-1,cy+4,2,3,'Y');c.fin()
    elif n=='chef':c.ini();c.R(cx-5,t-1,11,4,'#fff4ec');[c.E(cx+i*4,t-3.5,3.6,3.2,'#ffffff') for i in(-1,0,1)];c.L(cx-5,t+2,cx+5,t+2,'#d8d0dc');c.fin()
    elif n=='astro':c.ini();c.E(cx,cy,rx+3.4,ry+3.2,'#f4f6fa',lambda x,y:((x-cx)/(rx+1.6))**2+((y-cy)/(ry+1.4))**2>1);[c.R(cx+s*(rx+2)-1,cy-1,3,5,'#ff8a2a') for s in(-1,1)];c.fin();c.ini();c.L(cx-7,cy-6,cx-4,cy-9,'#ffffff');c.px(cx-8,cy-4,'#fff');c.fin(False)
    elif n=='fedora':c.ini();c.E(cx,t+4,rx+3.5,2.2,A);c.fin();c.ini();c.P([(cx-7,t+3),(cx-6,t-3),(cx-1,t-2),(cx+6,t-4),(cx+7,t+3)],A);c.R(cx-7,t+1,15,2,B);c.fin()
    elif n=='espartano':c.ini();[c.R(cx-7+i,t-4-int(3*math.sin(i/14*3.14)),1,5,'R' if i%2 else 'r') for i in range(15)];c.fin();c.ini();cap('#c8843a',cy-ry*.3);[c.R(cx+s*(rx)-1,cy-ry*.4,3,6,'#c8843a') for s in(-1,1)];c.L(cx-6,t+3,cx+4,t+2,'#ffd08a');c.R(cx-rx,cy-ry*.42,2*rx+1,1,'Y');c.fin()
    elif n=='atena':c.ini();c.P([(cx-8,t+2),(cx-9,t-4),(cx-2,t-6),(cx+3,t-5),(cx+2,t)],'#eef4ff');c.L(cx-6,t-3,cx,t-4,'#9ab8e0');c.fin();c.ini();cap('#f0b83a',cy-ry*.36);c.L(cx-6,t+3,cx+4,t+2,'#fff0b0');c.R(cx-rx,cy-ry*.5,2*rx+1,1,'#b07a1a');c.fin()
    elif n=='lubu':
        for s in(-1,1):c.ini();[c.px(cx+s*(3+i*.75),t-1-7*math.sin(min(1,i/7)*1.57)+max(0,i-7)*1.5,'R' if i%3 else 'r') for i in range(15)];[c.px(cx+s*(3+i*.75)+1,t-1-7*math.sin(min(1,i/7)*1.57)+max(0,i-7)*1.5,'R') for i in range(15)];c.fin()
        c.ini();c.T(['..Y..','.YYY.','YYRYY'],cx-2,t-1);c.fin()
    elif n=='casco':c.ini();c.E(cx,t+5,rx+3.5,2.2,A);c.fin();c.ini();c.E(cx,t+3,rx,7,A,lambda x,y:y<t+5);[c.L(cx+i,t-2,cx+i,t+3,mx(A,'#000',.25)) for i in(-4,0,4)];c.L(cx-6,t,cx-4,t-2,'#fff');c.fin()
    elif n=='paja':c.ini();c.E(cx,t+4,rx+5.5,2.7,'T');c.fin();c.ini();c.E(cx,t+2,7.6,6,'T',lambda x,y:y<t+3);c.R(cx-7,t+1,15,2,A);[c.px(cx-4+i*3,t-2,'t') for i in range(3)];c.fin()
    elif n=='bufon':c.ini();c.P([(cx+1,t+2),(cx+9,t+1),(cx+5,t-6)],A);c.fin();c.ini();c.E(cx+5,t-6,1.6,1.6,'Y');c.fin()
    elif n=='cofia':c.ini();c.R(cx-5,t-2,11,5,'#ffffff');c.R(cx,t-1,1,3,'R');c.R(cx-1,t,3,1,'R');c.fin()
    elif n=='goggles':c.ini();c.R(cx-rx,t+3,2*rx+1,2,'m');c.fin(False);[(c.ini(),c.E(cx+s*4,t+3.5,3,2.7,'Y'),c.E(cx+s*4,t+3.5,1.8,1.6,'#a8e0f0'),c.px(cx+s*4-1,t+3,'#fff'),c.fin()) for s in(-1,1)]
    elif n=='visor':c.ini();c.R(cx-8,t+2,17,4,'j');c.R(cx-7,t+3,15,2,'O');c.L(cx-5,t+3,cx-1,t+3,'#ffd0a0');c.fin()
    elif n=='apic':c.ini();c.E(cx,cy,rx+3.5,ry+3,'#e8e4cc',lambda x,y:abs(x-cx)>rx-.5 and(x+y)%2==0);c.fin(False);c.ini();c.E(cx,t+4,rx+4.5,2.6,'#fff0cc');c.fin();c.ini();c.E(cx,t+2,7.6,5.6,'#fff0cc',lambda x,y:y<t+3);c.R(cx-7,t+1,15,1,'#d8b878');c.fin()
    elif n=='copa':c.ini();c.E(cx-1,t+4,rx+1.5,2,A);c.fin();c.ini();c.P([(cx-7,t+3),(cx-8,t-7),(cx+5,t-8),(cx+5,t+3)],A);c.R(cx-7,t,13,2,'#17110a');c.L(cx-5,t-5,cx-5,t-2,mx(A,'#fff',.4));c.fin()
    elif n=='careta':c.ini();c.P([(cx-rx,t+6),(cx-rx+1,t-1),(cx+3,t-4),(cx+rx+1,t),(cx+rx+1,t+6)],'j');c.R(cx-1,t,9,4,'#2a3a5a');c.L(cx+1,t+1,cx+4,t+1,'#8ab0e0');c.L(cx-7,t,cx-4,t-2,'g');c.fin()
    elif n=='alfil':c.ini();c.E(cx,t-1,5,3.6,'R');c.L(cx-3,t-3,cx-1,t-3,'#ff9a9a');c.fin();[(c.ini(),c.L(cx+x,t-4,cx+x*1.5,t-7,'G'),c.R(cx+x*1.5-.5,t-8,2,2,k),c.fin()) for x,k in((-3,'Y'),(0,'B'),(3,'P'))]
    elif n=='mongol':c.ini();c.E(cx,t+1,6.5,5,'#a83232');c.R(cx-1,t-6,2,3,'R');c.fin();c.ini();c.E(cx,t+3,rx+2.4,3.6,'#8a5a38');[c.px(cx-8+i*3,t+2+(i%2),'#b98458') for i in range(6)];c.fin()
    elif n=='guirnalda':
        for i,(x,k) in enumerate([(-8,'#ffffff'),(-3,A),(2,'#ffffff'),(7,A)]):flor(c,cx+x,t+4-(2 if i in(1,2) else 0),k)
    elif n=='antenas':c.ini();[(c.L(cx+s*3,t,cx+s*6,t-5,'j'),c.R(cx+s*6-1,t-7,2,2,'Y')) for s in(-1,1)];c.fin()
    elif n=='audif':c.ini();c.E(cx,cy-1,rx+2.4,ry+2.6,'j',lambda x,y:y<cy-4 and((x-cx)/(rx+.8))**2+((y-cy+1)/(ry+1))**2>1);[c.R(cx+s*(rx+1)-1,cy-3,3,6,'j') for s in(-1,1)];c.fin()
    elif n=='coral':c.ini();[c.L(cx-4,t+2,cx-4+x,t-6+y,'#ff8a70') for x,y in((-4,1),(0,-1),(4,0))];c.L(cx-6,t-2,cx-9,t-3,'#ff8a70');c.L(cx-2,t-2,cx+1,t-4,'#ffb8a0');c.fin()
    elif n=='luna':c.ini();c.E(cx-6,t+3,3,3,'Y',lambda x,y:((x-cx+4.6)/2.2)**2+((y-t-2.4)/2.2)**2>1);c.fin()
    elif n=='plumas':c.ini();c.P([(cx-6,t+4),(cx-13,t-1),(cx-11,t+4)],'#ffffff');c.P([(cx-6,t+5),(cx-14,t+4),(cx-11,t+7)],'#ffffff');c.px(cx-13,t,'K');c.px(cx-13,t+4,'K');c.R(cx-7,t+4,2,2,'R');c.fin()
    elif n=='antena1':c.ini();c.L(cx-rx,cy-3,cx-rx-1,t-3,'G');c.R(cx-rx-2,t-5,3,3,'P');c.fin();c.ini();c.R(cx-rx-1,cy-3,3,5,'#ffffff');c.fin()
    elif n=='palillos':c.ini();c.L(cx+1,t-2,cx+7,t-6,'Y');c.fin();flor(c,cx+4,t,'P')
    elif n=='oro':c.ini();[(c.L(cx+s*8,t+1,cx+s*11,t+5,'Y'),c.px(cx+s*11,t+7,'R'),c.px(cx+s*9,t+5,'Y')) for s in(-1,1)];c.fin()
    elif n=='rosas':[flor(c,cx+x,t+5,A,'#fff0c0') for x in(-8,8)]
    elif n=='corgold':
        for x,y in((-8,4),(-5,2),(-1,1),(3,1),(7,3)):c.ini();c.E(cx+x,t+y,2.2,2,'Y');c.px(cx+x,t+y,'y');c.fin()
    elif n=='hoja':c.ini();c.P([(cx-8,t+6),(cx-7,t+1),(cx-3,t+3)],'#5a7a3a');c.fin()
    elif n=='engrane':c.ini();c.E(cx-7,t+4,2.6,2.6,'Y');c.px(cx-7,t+4,'U');c.fin()
    elif n=='ancla':c.ini();c.T(['.Y.','YYY','.Y.','YYY'],cx-8,t+3);c.fin()
# ---------- cosas de la espalda ----------
def espalda(c,d,q,y0):
    n,*a=q if isinstance(q,(list,tuple)) else(q,);cx,by=CX,BY;A=a[0] if a else None
    if n=='alas':
        for s in(-1,1):c.ini();x=cx+s*5;W=11;c.P([(x,by+2),(x+s*W,by-7),(x+s*(W+1),by-1),(x+s*W*.8,by+3),(x+s*W*.5,by+6),(x,by+5)],'#f4f8ff');[c.L(x+s*W*t,by+1,x+s*W*(t+.25),by-1,'#b8cbe6') for t in(.35,.6)];c.fin()
    elif n=='hada':
        for s in(-1,1):c.ini();c.P([(cx+s*4,by+1),(cx+s*15,by-7),(cx+s*16,by),(cx+s*8,by+4)],A);c.P([(cx+s*4,by+2),(cx+s*13,by+5),(cx+s*10,by+10),(cx+s*5,by+6)],mx(A,'#fff',.35));c.L(cx+s*5,by,cx+s*13,by-4,'#ffffff');c.fin()
    elif n=='mariposa':
        for s in(-1,1):c.ini();c.P([(cx+s*4,by+2),(cx+s*14,by-6),(cx+s*17,by),(cx+s*9,by+5)],'c');c.P([(cx+s*4,by+3),(cx+s*14,by+5),(cx+s*11,by+11),(cx+s*5,by+8)],'Y');c.R(cx+s*13-1,by-2,2,2,'N');c.R(cx+s*10-1,by+6,2,2,'c');c.fin()
    elif n=='capa':c.ini();c.P([(cx-5,by),(cx+5,by),(cx+10,by+BH+2),(cx-11,by+BH+3)],A);c.L(cx-9,by+BH+1,cx+8,by+BH+1,mx(A,'#000',.35));c.fin()
    elif n=='sombrilla':c.ini();c.P([(cx-3,CY-13),(cx-17,CY-15),(cx-19,CY-3),(cx-8,CY)],'#b04a9a');c.L(cx-15,CY-13,cx-10,CY-2,'#8a2f78');c.L(cx-17,CY-9,cx-5,CY-6,'#e08ac8');c.fin()
    elif n=='carcaj':c.ini();c.P([(cx-11,by-2),(cx-7,by-3),(cx-4,by+6),(cx-7,by+7)],'M');[c.L(cx-11+i*2,by-3,cx-12+i*2,by-6,'#fff4dc') for i in range(3)];c.fin()
    elif n=='mochila':c.ini();c.E(cx-8,by+3,4,4.5,A);c.fin()
# ---------- cuerpo ----------
def cuerpo(c,d):
    cx,by,bh,h=CX,BY,BH,BW/2;k=d.get('b','v');o,o2=d['o'],d['o2'];od=mx(o,'#000',.28);lg=d.get('lg',d['sk']);sh=d.get('sh','#4a3020');sk=d['sk'];mg=d.get('mg',o)
    c.ini()
    for s in(-1,1):x=int(round(cx+s*h*.5-1));c.R(x,by+bh-1,3,2,lg);c.R(x,by+bh+1,3,2,sh)
    c.fin()
    c.ini()
    for s in(-1,1):c.E(cx+s*(h+.7),by+bh*.42,1.7,bh*.3,mg);c.px(cx+s*(h+.7),by+bh*.76,sk);c.px(cx+s*(h+.7)+s*.6,by+bh*.76,sk)
    c.fin()
    c.ini();fl={'v':1.4,'V':1.85,'f':1.18,'p':1.0,'b':1.25,'a':1.12}[k];bot=by+bh-1-(1 if k=='p' else 0)
    c.P([(cx-h*.72,by),(cx+h*.72,by),(cx+h*(1.02 if k in'fp' else (1+fl)/2),by+bh*.5),(cx+h*fl,bot),(cx-h*fl,bot),(cx-h*(1.02 if k in'fp' else (1+fl)/2),by+bh*.5)],o)
    W=lambda y:h*(.72+(fl-.72)*(y/(bh-1)))
    if k=='f':
        q=d.get('o3',o2);[c.L(cx-W(y)-.4,by+y,cx+W(y)+.4,by+y,q) for y in range(5,bh)]
    if k=='p':[c.L(cx-h,by+y,cx+h,by+y,lg) for y in range(5,bh-1)]
    for t in d.get('de','').split():
        if t=='borde':c.L(cx-W(bh-1),bot,cx+W(bh-1),bot,o2)
        elif t=='cinto':c.L(cx-W(4)-.3,by+4,cx+W(4)+.3,by+4,d.get('ci',o2))
        elif t=='zip':c.L(cx,by,cx,by+bh-2,o2)
        elif t=='cruz':c.L(cx-3,by,cx,by+3,o2);c.L(cx+3,by,cx,by+3,o2)
        elif t=='del':c.P([(cx-2,by+1),(cx+2,by+1),(cx+3,bot-1),(cx-3,bot-1)],o2)
        elif t=='rayas':[c.L(cx-W(y),by+y,cx+W(y),by+y,o2) for y in(1,3)]
        elif t=='rayasv':[c.L(cx+x,by,cx+x*1.3,bot,o2) for x in(-3,0,3)]
        elif t=='puntos':[c.px(cx+x,by+y,o2) for x,y in((-2,1),(2,2),(-3,4),(0,5),(3,6),(-1,3),(-4,6))]
        elif t=='cuello':c.R(cx-3,by,7,1,o2)
        elif t=='pelo':c.R(cx-4,by-1,9,2,o2)
        elif t=='corb':c.L(cx,by,cx,by+3,d.get('ci','#e0322e'))
        elif t=='lazo':c.px(cx-2,by,d.get('ci','#e0322e'));c.px(cx+2,by,d.get('ci','#e0322e'));c.px(cx-1,by+1,d.get('ci','#e0322e'));c.px(cx+1,by+1,d.get('ci','#e0322e'));c.px(cx,by+1,d.get('ci','#e0322e'))
        elif t=='bot':c.px(cx-2,by+2,d.get('ci','#ffd23f'));c.px(cx+2,by+2,d.get('ci','#ffd23f'));c.px(cx-2,by+4,d.get('ci','#ffd23f'));c.px(cx+2,by+4,d.get('ci','#ffd23f'))
        elif t=='cora':c.T(['R.R','RRR','.R.'],cx-1,by+3)
        elif t=='panza':c.L(cx-3,by+3,cx+3,by+3,sk);c.L(cx-3,by+4,cx+3,by+4,sk)
        elif t=='abr':[c.L(cx+x,by,cx+x,by+bh-1,o2) for x in(-1,0,1)]
        elif t=='placa':c.L(cx-3,by+1,cx+3,by+1,mx(o,'#fff',.5));c.L(cx-3,by+3,cx+3,by+3,od);c.px(cx,by+2,d.get('ci','#ffd23f'))
        elif t=='reflej':c.L(cx-W(2),by+2,cx+W(2),by+2,'#ffe14a');c.L(cx-W(5),by+5,cx+W(5),by+5,'#ffe14a')
        elif t=='cuad':[c.px(cx+x,by+y,o2) for x in(-4,-2,0,2,4) for y in(0,2,4)]
    if 'borde' not in d.get('de',''):c.L(cx-W(bh-1),bot,cx+W(bh-1),bot,od if k!='p' else lg)
    c.fin()
def cara(c,d,y0,e):
    cx,cy,rx,ry=CX+.5,CY+y0,RX,RY;ex=rx*.42;ey=int(cy+ry*.22);sk=d['sk'];c.ini();z=d.get('ojos','')
    X=[int(round(cx+s*ex-.5)) for s in(-1,1)]
    if e=='clon':
        g=d['e']
        for i,x in enumerate(X):c.R(x-(i==0),ey+1,3,2,g);c.px(x-1 if i==0 else x+2,ey,g);c.px(x,ey+1,'#ffffff')
        c.R(cx-2,ey+5,4,1,'#fff');c.px(cx-2,ey+4,'#fff');c.px(cx+1,ey+4,'#fff');c.fin(False);return
    if e=='clonata':
        g=d['e']
        for i,x in enumerate(X):c.R(x-(i==0),ey,3,3,g);c.px(x-1 if i==0 else x+2,ey-1,g);c.px(x,ey+1,'#ffffff')
        c.R(cx-2,ey+4,4,2,'#fff');c.px(cx-1,ey+5,'#5a1030');c.px(cx,ey+5,'#5a1030');c.fin(False);return
    if e=='clonp':
        for i,x in enumerate(X):c.R(x-(i==0),ey+2,3,1,d['e'])
        c.R(cx-2,ey+5,4,1,'#fff');c.fin(False);return
    if e=='clond':
        for i,x in enumerate(X):c.px(x-1,ey+1,d['e']);c.px(x,ey+2,d['e']);c.px(x-1,ey+3,d['e']) if i==0 else(c.px(x+1,ey+1,d['e']),c.px(x+1,ey+3,d['e']));c.px(x+(1 if i==0 else -1),ey+2,d['e'])
        c.R(cx-1,ey+5,3,1,'#fff');c.fin(False);return
    for i,x in enumerate(X):
        if e=='dolor':
            s=1 if i==0 else -1;a=x if i==0 else x+1;c.px(a-s,ey,K);c.px(a,ey+1,K);c.px(a+s,ey+2,K);c.px(a,ey+3,K);c.px(a-s,ey+4,K)
        elif e=='parp' or z=='cerr' and e!='ata':c.R(x-1,ey+2,4,1,K);c.px(x-1,ey+1,K) if i==0 else c.px(x+2,ey+1,K)
        else:
            c.R(x,ey,2,4,K);c.px(x,ey,'#fff')
            if z=='azul':c.R(x,ey+2,2,2,'#3f8fe8')
            if e=='ata':c.px(x-1 if i==0 else x+2,ey-1,K);c.px(x if i==0 else x+1,ey-1,K)
        c.R(int(round(cx+(-1 if i==0 else 1)*rx*.7-.5)),ey+4,2,1,mx(sk,'#ff6a6a',.5))
    if e=='ata':c.R(cx-1,ey+4,3,2,'#7a2030')
    elif e=='dolor':c.R(cx-1,ey+5,3,1,K)
    else:c.px(cx-1,ey+4,K);c.px(cx,ey+4,K)
    if 'lentes' in d.get('ex',''):
        for x in X:
            for i in range(-1,3):c.px(x+i,ey-1,'#e0a83a');c.px(x+i,ey+4,'#e0a83a')
            for j in range(0,4):c.px(x-2,ey+j,'#e0a83a');c.px(x+3,ey+j,'#e0a83a')
    c.fin(False)
