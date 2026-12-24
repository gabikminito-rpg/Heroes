# Mapas de la Cruzada en pixel art por código. Lienzo 240x470, sin niebla (la niebla la pinta el juego).
# python3 cruzada_kit/mapas.py  ->  a/crm_1..4.webp (mapas), a/crp_*.png (piezas) y cruzada_kit/mapas.json (lugares de cada etapa)
import math,random,sys
import numpy as np
from PIL import Image,ImageDraw
W,H=240,470;OL=(38,24,20,255)
def hx(c):c=c.lstrip('#');return tuple(int(c[i:i+2],16) for i in(0,2,4))
def noise(w,h,s,seed):
    r=np.random.RandomState(seed);gw,gh=int(w/s)+3,int(h/s)+3;g=r.rand(gh,gw)
    y,x=np.mgrid[0:h,0:w]/s;xi,yi=x.astype(int),y.astype(int);fx,fy=x-xi,y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
    return (g[yi,xi]*(1-fx)+g[yi,xi+1]*fx)*(1-fy)+(g[yi+1,xi]*(1-fx)+g[yi+1,xi+1]*fx)*fy
def spr(w,h):
    i=Image.new('RGBA',(w,h),(0,0,0,0));return i,ImageDraw.Draw(i)
def out(i,c=OL):
    a=np.array(i);m=a[...,3]>0;p=np.pad(m,1);d=p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:];e=d&~m;a[e]=c;return Image.fromarray(a)
def curve(P,n=26):
    P=[P[0]]+P+[P[-1]];o=[]
    for k in range(1,len(P)-2):
        a,b,c,d=map(np.array,P[k-1:k+3])
        for t in np.linspace(0,1,n,endpoint=False):o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[P[-2]]
class Map:
    def __init__(s,seed=3):s.im=Image.new('RGBA',(W,H));s.L=[];s.r=random.Random(seed)
    def put(s,sp,x,y,sh=0):s.L.append((y,sp,x-sp.width//2,y-sp.height+1,sh,x))
    def flush(s):
        d=Image.new('L',(W,H),0);q=ImageDraw.Draw(d)
        for y,sp,X,Y,sh,x in s.L:
            if sh:q.ellipse([x-sh,y-sh*.36-1,x+sh+2,y+sh*.36],fill=255)
        a=np.array(s.im).astype(float);m=np.array(d)>0;a[m,:3]*=.74;s.im=Image.fromarray(a.astype('uint8'))
        for y,sp,X,Y,sh,x in sorted(s.L,key=lambda e:e[0]):s.im.alpha_composite(sp,(max(0,X),max(0,Y)),(max(0,-X),max(0,-Y))) if X<W and Y<H and X+sp.width>0 and Y+sp.height>0 else None
        s.L=[]
def tree(r,P,trunk='#7a4a2a',pine=False):
    if pine:
        i,d=spr(2*r+3,int(r*3.1)+4);cx=r+1;h=i.height
        d.rectangle([cx-1,h-5,cx+1,h-2],fill=hx(trunk))
        for k,(w0,y0) in enumerate(((r*.5,1),(r*.78,int(r*.8)),(r,int(r*1.6)))):
            y1=y0+int(r*1.15);d.polygon([(cx,y0),(cx-w0,y1),(cx+w0,y1)],fill=hx(P[1]));d.polygon([(cx,y0),(cx-w0,y1),(cx-1,y1-1)],fill=hx(P[2]));d.line([(cx-w0+1,y1),(cx+w0-1,y1)],fill=hx(P[0]))
        return out(i)
    i,d=spr(2*r+5,2*r+9);cx=r+2;cy=r+1
    d.rectangle([cx-1,cy+r-2,cx+1,cy+r+5],fill=hx(trunk));d.point([(cx-1,cy+r+2),(cx-1,cy+r+4)],fill=hx('#a86c3c'))
    d.ellipse([cx-r,cy-r+1,cx+r,cy+r],fill=hx(P[0]));d.ellipse([cx-r,cy-r+1,cx+r-1,cy+r-3],fill=hx(P[1]));d.ellipse([cx-r+2,cy-r+2,cx+r-5,cy+1],fill=hx(P[2]))
    for _ in range(r):
        a=random.random()*6.28;q=random.random()*r*.8;d.point((cx+math.cos(a)*q,cy+math.sin(a)*q),fill=hx(P[random.randrange(3)]))
    return out(i)
def bush(c=('#3f8a3a','#5fae46','#86cf5a')):
    i,d=spr(13,9);d.ellipse([1,2,7,8],fill=hx(c[1]));d.ellipse([5,1,11,8],fill=hx(c[1]));d.line([(2,8),(10,8)],fill=hx(c[0]));d.line([(3,3),(5,3)],fill=hx(c[2]));d.line([(7,2),(9,2)],fill=hx(c[2]));return out(i)
def rock(w,P=('#6d6a78','#94909e','#c0bcc6')):
    h=int(w*.72);i,d=spr(w+2,h+2);d.polygon([(1,h),(2,h*.4),(w*.4,1),(w*.8,h*.25),(w,h)],fill=hx(P[1]));d.polygon([(w*.55,h),(w*.6,h*.35),(w*.8,h*.25),(w,h)],fill=hx(P[0]));d.line([(3,h*.45),(w*.4,2)],fill=hx(P[2]));return out(i)
def mount(w,h,P=('#5d5266','#8a7c8c','#b3a5ae'),snow=True):
    i,d=spr(w+2,h+2);cx=int(w*.48);R=random.Random(w*h)
    d.polygon([(1,h),(cx,1),(w,h)],fill=hx(P[1]))
    z=[(cx,1)]+[(cx+R.randint(-3,4)+int(k*.03*w),1+int(h*k/6)) for k in range(1,6)]+[(cx+int(w*.1),h),(w,h)];d.polygon(z,fill=hx(P[0]))
    for _ in range(int(w*.4)):
        y=R.randint(int(h*.4),h-2);x0=cx-(cx-1)*y/h;x=R.randint(int(x0)+3,max(int(x0)+4,cx-1));d.line([(x,y),(x+2,y-1)],fill=hx(P[2]))
    if snow:
        t=h*.36;L=cx-(cx-1)*t/h;Rr=cx+(w-cx)*t/h;pts=[(cx,1),(L,t)];n=5
        for k in range(1,n):pts.append((L+(Rr-L)*k/n,t+(5 if k%2 else -1)))
        pts+=[(Rr,t)];d.polygon(pts,fill=hx('#f4f2fa'));d.polygon([(cx,1),(cx+1,t+1),(Rr,t)],fill=hx('#c3bfdc'))
    return out(i)
def house(roof='#d2473a',wall='#f1ddb4'):
    i,d=spr(24,24);d.rectangle([4,11,19,22],fill=hx(wall));d.rectangle([13,11,19,22],fill=hx('#d9bd8c'));d.polygon([(1,12),(6,3),(17,3),(22,12)],fill=hx(roof));d.line([(3,10),(20,10)],fill=hx('#a3322a'));d.line([(5,7),(18,7)],fill=hx('#a3322a'));d.line([(6,4),(16,4)],fill=hx('#f07a5c'))
    d.rectangle([7,15,10,22],fill=hx('#7a4a2a'));d.rectangle([14,14,17,17],fill=hx('#ffd86a'));d.rectangle([15,1,17,4],fill=hx('#8a5a3a'));return out(i)
def tower(w,h,P,flag=None,win='#ffd86a'):
    i,d=spr(w+8,h+14);x0,y0=4,12;d.rectangle([x0,y0+4,x0+w-1,y0+h],fill=hx(P[1]));d.rectangle([x0+int(w*.62),y0+4,x0+w-1,y0+h],fill=hx(P[0]));d.rectangle([x0,y0+4,x0+1,y0+h],fill=hx(P[2]))
    d.rectangle([x0-2,y0+2,x0+w+1,y0+6],fill=hx(P[1]));d.rectangle([x0+int(w*.62),y0+2,x0+w+1,y0+6],fill=hx(P[0]))
    for x in range(x0-2,x0+w+1,4):d.rectangle([x,y0-1,x+1,y0+2],fill=hx(P[1] if x<x0+w*.6 else P[0]))
    for y in range(y0+11,y0+h-1,6):
        for x in range(x0+2+(y%4),x0+w-2,7):d.line([(x,y),(x+2,y)],fill=hx(P[0]))
    m=x0+w//2;d.rectangle([m-1,y0+10,m+1,y0+15],fill=hx(win))
    if flag:d.line([(m,0),(m,y0)],fill=hx('#5a3a22'));d.polygon([(m+1,0),(m+8,2),(m+1,6)],fill=hx(flag))
    return out(i)
def castle():
    P=('#2e2340','#4a3a63','#6e5a8c');i=Image.new('RGBA',(118,104),(0,0,0,0));d=ImageDraw.Draw(i)
    def tw(x,w,y,h,cone,hh):
        d.rectangle([x,y,x+w,y+h],fill=hx(P[1]));d.rectangle([x+int(w*.6),y,x+w,y+h],fill=hx(P[0]));d.line([(x,y),(x,y+h)],fill=hx(P[2]))
        d.polygon([(x-3,y),(x+w/2,y-hh),(x+w+3,y)],fill=hx(cone));d.polygon([(x+w/2,y-hh),(x+w+3,y),(x+w*.6,y)],fill=hx('#6a1a3a'));d.line([(x-1,y-2),(x+w/2-1,y-hh+2)],fill=hx('#e0567a'))
        for q in range(y+8,y+h-6,13):d.rectangle([x+w//2-1,q,x+w//2+1,q+4],fill=hx('#c884ff'));d.point((x+w//2-1,q),fill=hx('#f3dcff'))
    tw(30,14,40,50,'#a32a52',20);tw(74,14,40,50,'#a32a52',20);tw(49,20,28,62,'#a32a52',27);tw(6,15,56,40,'#a32a52',19);tw(97,15,56,40,'#a32a52',19)
    d.rectangle([14,70,104,98],fill=hx(P[1]));d.rectangle([14,70,104,71],fill=hx(P[2]))
    for x in range(14,104,7):d.rectangle([x,66,x+3,70],fill=hx(P[1]))
    for y in range(76,98,6):
        for x in range(18+(y%4)*2,100,11):d.line([(x,y),(x+4,y)],fill=hx(P[0]))
    d.ellipse([49,76,69,96],fill=hx(P[0]));d.rectangle([49,86,69,98],fill=hx(P[0]));d.ellipse([51,78,67,94],fill=hx('#7a2ad0'));d.rectangle([51,86,67,98],fill=hx('#7a2ad0'));d.ellipse([54,82,64,94],fill=hx('#c884ff'));d.rectangle([54,88,64,98],fill=hx('#c884ff'));d.ellipse([57,86,61,94],fill=hx('#f8eaff'));d.rectangle([57,90,61,98],fill=hx('#f8eaff'))
    return out(i)
def tent(c='#e8452f'):
    i,d=spr(26,20);d.polygon([(1,18),(12,2),(24,18)],fill=hx(c));d.polygon([(12,2),(24,18),(16,18)],fill=tuple(int(q*.68) for q in hx(c)));d.polygon([(12,6),(8,18),(16,18)],fill=hx('#3a1a14'));d.polygon([(5,13),(8,8),(9,10),(6,18),(3,18)],fill=hx('#fff4dc'));return out(i)
def stone(col,rim,w=23,ok=False):
    h=13;i,d=spr(w+2,h+6);d.ellipse([1,5,w,h+4],fill=hx(rim));d.ellipse([1,1,w,h],fill=hx(col[1]));d.ellipse([3,2,w-2,h-2],fill=hx(col[0]))
    if ok:
        for q,c in((1,'#fff4c0'),(0,'#8a4a10')):d.line([(8,7+q),(11,9+q),(16,4+q)],fill=hx(c),width=2)
    return out(i)
def chest(op=False,g=False):
    a=('#7a4422','#a8622f','#c9824a') if not g else ('#5a2a8a','#7d44b8','#a26ae0');i,d=spr(21,19 if not op else 23);y=0 if not op else 4
    if op:d.rectangle([2,1,18,7],fill=hx('#4a2814'));d.rectangle([4,5,16,8],fill=hx('#ffd23f'));d.point([(6,3),(12,2)],fill=hx('#fff4b0'))
    else:d.pieslice([1,1,19,15],180,360,fill=hx(a[2]));d.rectangle([13,3,19,8],fill=hx(a[1]))
    d.rectangle([1,8+y,19,17+y],fill=hx(a[1]));d.rectangle([13,8+y,19,17+y],fill=hx(a[0]));
    for x in(1,18):d.rectangle([x,8+y,x+1,17+y],fill=hx('#ffc93f'))
    d.rectangle([1,8+y,19,9+y],fill=hx('#ffc93f'));d.rectangle([8,7+y,12,12+y],fill=hx('#ffe27a'));d.rectangle([9,9+y,11,11+y],fill=hx('#6b3a14'));return out(i)
def shade(im,poly,k):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(poly,fill=255);a=np.array(im).astype(float);a[np.array(m)>0,:3]*=k;return Image.fromarray(a.astype('uint8'))
def road(im,P,w,edge,fill,lite,seed=5):
    C=curve(P);d=ImageDraw.Draw(im);R=random.Random(seed)
    for c,q in((edge,w/2+1.6),(fill,w/2)):
        for x,y in C:d.ellipse([x-q,y-q*.8,x+q,y+q*.8],fill=hx(c))
    for x,y in C[::2]:
        if R.random()<.8:
            a,b=x+R.uniform(-w*.35,w*.35),y+R.uniform(-w*.28,w*.28);d.line([(a,b),(a+R.choice([0,1,2]),b)],fill=hx(R.choice([lite,edge,lite])))
    return C

SOMB=('#2e2340','#493a60','#655380')
VALLE=dict(bio=[(-999,('#4a3b5c','#574768','#655477')),(168,('#b5895a','#c49a66','#d3ac77')),(248,('#4c8a40','#5a9a48','#6aab52')),(334,('#7cba4a','#8bc956','#9dd766'))],
 tuft=[('#6aa83e','#b4e67c'),('#3f7a36','#7fbd60'),('#9a7046','#e2c08c'),('#3a2d4a','#7a688e')],flor=['#ff8fb0','#ffe27a','#ffffff'],rio=('#3f6a36','#e6d29a','#2f7fc4','#4aa0e0','#9ad6ff','#d8f2ff'),
 camino=('#a9743f','#e8c184','#f7dca8'),G1=('#3f8a3a','#5fae46','#8bd15e'),G2=('#2a6338','#3c8044','#5a9f50'),roca=('#8a6238','#b98a54','#dcb27a'),bush=('#3f8a3a','#5fae46','#86cf5a'),mt=('#5d5266','#8a7c8c','#b3a5ae'),techo=('#d2473a','#3f7fc4'))
NEVADO=dict(bio=[(-999,('#4a3b5c','#574768','#655477')),(168,('#8496b4','#9aacc8','#b4c4da')),(248,('#b4cbe0','#c8dcec','#dcebf6')),(334,('#d2e4f2','#e4f0f8','#f6fbff'))],
 tuft=[('#b4cce0','#ffffff'),('#9ab4cc','#f2faff'),('#6e80a0','#d4e0ee'),('#3a2d4a','#7a688e')],flor=['#ffffff','#bfe0f6','#ffffff'],rio=('#8aa8c4','#ffffff','#7fbfe4','#a8dcf4','#ffffff','#e4f6ff'),
 camino=('#8a7a6c','#cdbba4','#e6dac8'),G1=('#4a86a0','#7fb8c8','#f4fbff'),G2=('#2f6272','#4c8a94','#eef8ff'),roca=('#6d7a94','#94a4bc','#e8f2fa'),bush=('#6fa0b4','#b4d8e4','#ffffff'),mt=('#5a6684','#8494b0','#c4d2e4'),techo=('#a83a5a','#4a6ac4'))
def bandera(c='#ffc93f'):
    i,d=spr(13,22);d.line([(2,2),(2,20)],fill=hx('#8a5529'));d.polygon([(3,2),(11,5),(3,9)],fill=hx(c));return out(i)
def valle(nom,Q,mx=False,seed=4):
    fx=(lambda x:W-x) if mx else (lambda x:x);F=lambda L:[(fx(a),b) for a,b in L]
    N=F([(46,362),(114,374),(186,358),(172,296),(100,304),(34,276),(56,214),(128,222),(196,190),(120,134)]);ini=(fx(70),436)
    random.seed(seed);m=Map(seed);n1=noise(W,H,34,seed-3);n2=noise(W,H,9,2);y,x=np.mgrid[0:H,0:W];v=y+(n1-.5)*52+(n2-.5)*12
    a=np.zeros((H,W,4),'uint8');a[...,3]=255;t=noise(W,H,15,7)*.6+noise(W,H,5,8)*.4
    for y0,P in Q['bio']:
        k=v>=y0
        for lo,c in((0,P[0]),(.4,P[1]),(.62,P[2])):a[k&(t>=lo),:3]=hx(c)
        e=(v>=y0)&(np.roll(v,1,0)<y0)&(y0>0);a[e,:3]=hx(P[0])
    m.im=Image.fromarray(a);d=ImageDraw.Draw(m.im);R=m.r
    for _ in range(420):
        X,Y=R.randrange(W),R.randrange(H);vv=v[Y,X];z=0 if vv>334 else 1 if vv>248 else 2 if vv>168 else 3;c=R.choice(Q['tuft'][z])
        if z<2:d.line([(X,Y),(X,Y-1)],fill=hx(c));z or d.point((X+1,Y),fill=hx(c))
        else:d.line([(X,Y),(X+R.randrange(3),Y)],fill=hx(c))
    for _ in range(40):
        X,Y=R.randrange(W),R.randrange(344,H);c=R.choice(Q['flor']);d.point([(X-1,Y),(X+1,Y),(X,Y-1),(X,Y+1)],fill=hx(c));d.point((X,Y),fill=hx('#f5a623') if Q is VALLE else hx('#d8ecfa'))
    RV=F([(-14,318),(40,334),(96,336),(150,328),(206,330),(256,316)]);C=curve(RV);r=Q['rio']
    for c,q in((r[0],11.5),(r[1],10),(r[2],8.2),(r[3],6.6)):
        for X,Y in C:d.ellipse([X-q,Y-q*.85,X+q,Y+q*.85],fill=hx(c))
    for X,Y in C[::3]:
        yy=Y+R.uniform(-4,4);d.line([(X,yy),(X+R.randint(2,5),yy)],fill=hx(R.choice([r[4],r[5],r[2]])))
    for _ in range(9):
        X,Y=R.randrange(8,W-8),R.randrange(60,150);p=[(X,Y)]
        for _k in range(5):X+=R.randint(-7,7);Y+=R.randint(-3,4);p.append((X,Y))
        d.line(p,fill=hx('#2a1c3a'),width=2);d.line(p,fill=hx('#a45cff'))
    P=[ini,(fx(24),404)]+N[:3]+F([(208,330)])+N[3:9]+F([(178,150),(132,146)])+[(120,140)];road(m.im,P,14,*Q['camino'])
    b,q=spr(24,30);q.rectangle([4,1,19,28],fill=hx('#b5793f'))
    for k in range(2,28,4):q.line([(4,k),(19,k)],fill=hx('#7a4a24'));q.line([(5,k+1),(18,k+1)],fill=hx('#d79c5c'))
    for X in(2,20):q.rectangle([X,0,X+1,29],fill=hx('#8a5529'))
    m.im.alpha_composite(out(b),(fx(208)-12,315));C=curve(P);cr=curve(RV)[::4]
    fij=F([(16,344),(84,344),(150,192),(214,276),(112,428),(20,440)]);U=[(a,b,20) for a,b in fij]
    def free(X,Y,r):return all((X-a)**2+((Y-r*.3-b)*1.2)**2>(r+11)**2 for a,b in C[::3]) and all((X-a)**2+(Y-b)**2>(r+20)**2 for a,b in N) and all((X-a)**2+(Y-b)**2>(r+12)**2 for a,b in cr)
    def pl(n,y0,y1,r,mk,sh,gap,tall=0):
        c=0
        for _ in range(n*30):
            X,Y=R.randrange(-2,W+2),R.randrange(y0,y1)
            if any(abs(X-a)<(26 if tall>20 else 17) and Y-tall-6<b<Y+4 for a,b in N):continue
            if free(X,Y,r) and all((X-a)**2+(Y-b)**2>(gap+g)**2/2 for a,b,g in U):U.append((X,Y,gap));m.put(mk(),X,Y,sh);c+=1
            if c>=n:break
    m.put(house(Q['techo'][0]),fx(16),350,9);m.put(house(Q['techo'][1]),fx(84),350,9)
    pl(4,66,196,12,lambda:mount(R.randint(38,52),R.randint(30,40),SOMB,False),14,34,38)
    pl(6,176,262,8,lambda:mount(R.randint(32,46),R.randint(28,38),Q['mt']),13,26,38)
    pl(7,170,258,3,lambda:rock(R.randint(8,13),Q['roca']),5,12)
    pl(26,250,330,3,lambda:tree(R.randint(6,8),Q['G2'],pine=Q is NEVADO or R.random()<.6),6,13,16)
    pl(18,336,H+6,4,lambda:tree(R.randint(7,9),Q['G1'],pine=Q is NEVADO and R.random()<.7),7,18)
    pl(9,340,H,2,lambda:bush(Q['bush']),5,12);pl(8,56,170,2,lambda:tree(6,('#3a2050','#5b3580','#8052ac'),trunk='#2a1c34'),5,16)
    m.put(castle(),120,134,46);m.put(tower(20,26,('#6d6a78','#9b97a6','#c9c5d2'),'#8a3ae0','#c884ff'),fx(100),300,12)
    m.put(tent(),fx(112),438,11);m.put(bandera(),fx(94),440,3);m.put(tent('#3f7fc4'),fx(214),284,11);m.put(tent('#5aa84a'),fx(150),196,11);m.flush()
    m.im.convert('RGB').save(f'{OUT}/crm_{nom}.webp',lossless=True,quality=100,method=6);return dict(n=N,i=ini)
def isl(rx,ry,dep,P,seed):
    R=random.Random(seed);i,d=spr(2*rx+6,ry*2+dep+6);cx=rx+2;cy=ry+2
    pts=[(cx-rx,cy)]
    for k in range(1,12):
        u=k/12;pts.append((cx-rx+2*rx*u,cy+math.sin(math.pi*u)**.8*dep+R.randint(-4,4)+ry*.4))
    pts.append((cx+rx,cy));d.polygon(pts,fill=hx('#8a5f42'))
    p2=[(x if x>cx else cx+(x-cx)*.1,y) for x,y in pts];d.polygon([(cx+rx*.15,cy)]+[q for q in pts if q[0]>cx+rx*.1],fill=hx('#6a4532'))
    for _ in range(rx):
        x=R.randint(cx-rx+6,cx+rx-6);y=R.randint(cy+ry,cy+ry+dep//2);
        if i.getpixel((x,min(y,i.height-1)))[3]:d.line([(x,y),(x+R.randint(1,4),y)],fill=hx(R.choice(['#b58358','#50321f'])))
    d.ellipse([cx-rx,cy-ry+3,cx+rx,cy+ry+4],fill=hx(P[0]));d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=hx(P[1]))
    for x in range(cx-rx+2,cx+rx-1,3):
        yy=cy+ry*math.sqrt(max(0,1-((x-cx)/rx)**2));d.line([(x,yy),(x,yy+R.randint(2,5))],fill=hx(P[0]))
    for _ in range(rx*2):
        a=R.random()*6.28;q=math.sqrt(R.random())*.86;X,Y=cx+math.cos(a)*rx*q,cy+math.sin(a)*ry*q;d.line([(X,Y),(X+1,Y)],fill=hx(R.choice([P[2],P[2],P[0]])))
    return out(i),cy

AZUL=dict(cielo=['#4a2a86','#6a3aa4','#9a4fb8','#d0699e','#f59a86','#ffc98a','#ffe3a8'],nube=[('#7a48b0','#9560c8'),('#a05cb4','#bd7ac8'),('#b064b0','#cc84c0'),('#e08a9a','#f7aca4'),('#f0a08c','#ffc4a4'),('#ffd9a0','#fff4d8')],luna=('#fff0c4','#fffbe6','#ffe9b0'),
 t=[('#3f8a3a','#6cbc4a','#98dc68'),('#b04a80','#e07aa8','#ffb0d0'),('#4a8ab8','#a6dcf2','#e8faff'),('#b58a4a','#ecc67c','#ffe6ac'),('#3a2458','#5c4080','#8262ac')],
 a=[('#3f8a3a','#5fae46','#8bd15e'),('#c05a90','#f08ab8','#ffc4dc'),('#5a9ac0','#bfe8f6','#ffffff'),('#9a6c34','#d8a860','#ffe0a0')],roca=('#6aa6cc','#b8e4f6','#ffffff'),roc2=('#9a6c34','#d8a860','#ffe0a0'))
NOCHE=dict(cielo=['#1a1040','#221a58','#2c2a78','#3a4296','#4a62b0','#5c8ac4','#7ab4d4'],nube=[('#2e2868','#3e3a84'),('#343a84','#465aa0'),('#3e4a94','#5670b4'),('#4a6ab0','#6890c8'),('#6494c4','#84b8dc'),('#8cc4dc','#b4e0ee')],luna=('#ffd9ec','#fff2fa','#f4bcd8'),
 t=[('#c05a90','#f29ac4','#ffd0e6'),('#5a2a9a','#8a4ad0','#b884f4'),('#8a2a1c','#d85a2c','#ffb04a'),('#1f7a80','#3cb8b0','#9cf0dc'),('#3a2458','#5c4080','#8262ac')],
 a=[('#d86aa0','#ffb8d8','#fff0f8'),('#6a3ab4','#a86cf0','#dcb8ff'),('#7a2418','#e8702c','#ffd05a'),('#2a8a90','#6ae0d0','#d4fff4')],roca=('#5a2018','#a8402a','#ff9a4a'),roc2=('#2a8a90','#6ae0d0','#e4fff8'))
def islas(nom,Q,mx=False,seed=8):
    fx=(lambda x:W-x) if mx else (lambda x:x);F=lambda L:[(fx(a),b) for a,b in L]
    N=F([(48,372),(124,362),(196,338),(152,292),(66,296),(38,238),(112,226),(194,232),(176,168),(98,140)]);ini=(fx(120),432)
    random.seed(seed);m=Map(seed);y,x=np.mgrid[0:H,0:W];G=Q['cielo'];B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
    v=np.clip(y/440.*6,0,5.999);i0=v.astype(int);k=((v-i0)>B4[y%4,x%4]*.9+.05);C=np.array([hx(c) for c in G]);a=np.zeros((H,W,4),'uint8');a[...,3]=255;a[...,:3]=C[np.clip(i0+k,0,6)]
    m.im=Image.fromarray(a);d=ImageDraw.Draw(m.im);R=m.r
    for _ in range(70 if Q is AZUL else 190):
        X,Y=R.randrange(W),R.randrange(170 if Q is AZUL else 380);d.point((X,Y),fill=hx(R.choice(['#ffffff','#ffe3f2','#c9a4ff'])))
        if R.random()<.12:d.point([(X-1,Y),(X+1,Y),(X,Y-1),(X,Y+1)],fill=hx('#e8c9ff'))
    lx=fx(40);d.ellipse([lx-22,52,lx+22,96],fill=hx(Q['luna'][0]));d.ellipse([lx-22,52,lx+20,94],fill=hx(Q['luna'][1]));d.ellipse([lx-12,62,lx-4,69],fill=hx(Q['luna'][2]));d.ellipse([lx+2,76,lx+8,81],fill=hx(Q['luna'][2]))
    def cloud(X,Y,w,c):
        L=[(R.uniform(-.5,.5)*w,R.uniform(.12,.24)*w) for _ in range(7)]
        for q,o in((c[0],2),(c[1],0)):
            for dx,r in L:d.ellipse([X+dx-r,Y-r*.8+o,X+dx+r,Y+r*.55+o],fill=hx(q))
        d.rounded_rectangle([X-w*.62,Y+w*.02,X+w*.62,Y+w*.14],3,fill=hx(c[0]));d.rounded_rectangle([X-w*.6,Y,X+w*.6,Y+w*.1],3,fill=hx(c[1]))
    for X,Y,w,c in((214,96,60,0),(20,170,56,1),(110,188,40,2),(226,276,60,3),(6,330,60,4),(30,448,110,5),(214,440,120,5),(120,462,130,5)):cloud(fx(X),Y,w,Q['nube'][c])
    def bridge(p,q):
        (x0,y0),(x1,y1)=p,q;n=int(math.hypot(x1-x0,y1-y0)/3.4)
        S=[(x0+(x1-x0)*t,y0+(y1-y0)*t+math.sin(math.pi*t)*7) for t in np.linspace(0,1,n+1)];nx,ny=-(y1-y0),(x1-x0);l=math.hypot(nx,ny);nx,ny=nx/l*5,ny/l*4
        for X,Y in S:d.line([(X-nx,Y-ny+1),(X+nx,Y+ny+1)],fill=OL,width=4)
        for X,Y in S:d.line([(X-nx,Y-ny),(X+nx,Y+ny)],fill=hx('#c98a4c'),width=2)
        for X,Y in S[::2]:d.line([(X-nx*.8,Y-ny*.8),(X+nx*.8,Y+ny*.8)],fill=hx('#8a5529'))
        for sg in(-1,1):
            d.line([(X+nx*sg*1.1,Y+ny*sg*1.1-4) for X,Y in S],fill=OL,width=1)
            for X,Y in S[::4]:d.line([(X+nx*sg*1.1,Y+ny*sg*1.1-4),(X+nx*sg*1.1,Y+ny*sg*1.1)],fill=OL)
    Z=[ini]+N
    for k in range(10):bridge(Z[k],Z[k+1])
    T=Q['t'];TT=[T[0],T[0],T[0],T[0],T[1],T[1],T[2],T[2],T[3],T[3],T[4]]
    for k,(X,Y) in enumerate(Z):
        rx,ry,dp=(54,21,44) if k==10 else (38,17,30) if k==5 else (40,16,24) if k==0 else (34,15,26);sp,cy=isl(rx,ry,dp,TT[k],k+3);X0,Y0=X-rx-3,Y-cy-1
        m.im.alpha_composite(sp,(max(0,X0),Y0),(max(0,-X0),0))
    P=Q['a']
    def t(sp,X,Y,s=5):m.put(sp,fx(X),Y,s)
    t(tree(8,P[0]),24,366,7);t(bush(P[0]),70,366,4);t(tree(7,P[0],pine=True),148,352,5);t(tree(8,P[0]),100,354,6);t(tree(9,P[0]),222,332,7);t(bush(P[0]),172,338,4)
    t(tree(9,P[1]),130,286,7);t(tree(7,P[1]),176,284,6);t(tree(8,P[1]),96,290,6)
    t(rock(11,Q['roca']),16,240,4);t(tree(7,P[2],pine=True),62,230,5);t(tree(8,P[2],pine=True),86,220,5);t(rock(9,Q['roca']),138,230,4)
    t(rock(13,Q['roc2']),218,232,5);t(rock(9,Q['roc2']),170,234,4);t(rock(12,Q['roc2']),200,166,5)
    t(tower(17,20,('#7a4a7a','#b07aa8','#dcaad0'),'#8a3ae0','#c884ff'),50,292,9);t(tent(),146,432,10);t(bandera(),92,430,2);t(tent('#3f7fc4'),132,292,9) if False else None
    m.put(castle(),fx(98),136,0);m.flush()
    m.im.convert('RGB').save(f'{OUT}/crm_{nom}.webp',lossless=True,quality=100,method=6);return dict(n=N,i=ini)
if __name__=='__main__':
    import json,os
    AQ=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(AQ,'..','a')
    J=[valle(1,VALLE),islas(2,AZUL),valle(3,NEVADO,True,6),islas(4,NOCHE,True,11)];json.dump(J,open(AQ+'/mapas.json','w'));print(J)
    for k,s in dict(ok=stone(('#ffd95e','#f0b02c'),'#a86c1c',ok=True),no=stone(('#efe6d6','#c8bba6'),'#7a6c5a'),dk=stone(('#8a78a8','#6a588a'),'#3a2c54'),ch=chest(),cho=chest(True),chg=chest(False,True),chgo=chest(True,True)).items():s.save(f'{OUT}/crp_{k}.png',optimize=True)
