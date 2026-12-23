"""Freya "Dragona de magma": sus mismos cuadros vestidos. Coordenadas relativas a la cabeza (cuadro 0 de reposo)"""
from vt import *
import pickle,os
NF={'I':20,'A':54,'S':54,'U':69};PT=8
def _cara():   # en U28-40 el fuego tapa el pelo: se sigue la cara
    P=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'gP.pkl'),'rb'));g=lambda a:cv2.cvtColor(np.where(a[...,3:]>90,a[...,:3],(110,150,110)).astype(np.uint8),cv2.COLOR_RGB2GRAY)
    dx,dy=P['U',26];t=g(np.array(cel('garra','U',26)))[74+dy:110+dy,206+dx:260+dx]
    for j in range(28,41):
        im=g(np.array(cel('garra','U',j)));r=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED);_,s,_,p=cv2.minMaxLoc(r);P['U',j]=(p[0]-206,p[1]-74)
    return P
PF=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'gP2.pkl')
if not os.path.exists(PF):pickle.dump(_cara(),open(PF,'wb'))
P=pickle.load(open(PF,'rb'))
def pol(f,L):t=Image.new('L',(f.W,f.H));ImageDraw.Draw(t).polygon([(x+f.dx,y+f.dy) for x,y in L],fill=1);return np.array(t)>0
def cuerpo(f,k,j):   # donde lo café es ropa o mango, no pelo
    X,Y=f.X,f.Y;m=lambda a,b,c:((X>a)&(Y>b))|(Y>c);B=lambda x0,y0,x1,y1:(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
    alto_=(k=='S' and 1<j<7) or (k=='U' and 1<j<6);ID=[(248,90),(274,90),(280,126),(264,170),(236,178),(214,152),(212,126),(240,118)] if alto_ else [(250,104),(286,100),(288,128),(264,170),(236,178),(214,152),(212,126),(240,120)]
    if k=='I' or (k=='A' and (j<2 or j>45)) or (k=='S' and j<7) or (k=='U' and j<6):q=m(198,140,166)|pol(f,ID)
    elif k=='A' and j<6:q=m(196,143,160)|pol(f,[(188,112),(262,112),(262,144),(196,146)])|pol(f,[(160,55),(190,55),(200,112),(176,112)])
    elif k=='A' and j<9:q=m(192,143,156)|pol(f,[(188,104),(232,104),(232,142),(194,142)])|pol(f,[(166,52),(192,52),(202,112),(178,114)])
    elif k=='A' and j<17:q=m(194,143,154)|pol(f,[(192,20),(224,26),(214,58),(206,74),(184,74),(188,54)])|pol(f,[(176,94),(206,90),(216,120),(246,122),(246,142),(200,142),(196,122),(178,114)])
    elif k=='A' and j==19:q=m(192,143,154)|B(206,108,248,143)|(X<150)
    elif k=='A' and j<19:q=m(192,143,154)|pol(f,[(120,80),(180,100),(222,106),(246,124),(246,142),(176,148),(120,150)])
    elif k=='A':q=m(172,142,150)|pol(f,[(246,106),(300,92),(345,64),(345,152),(246,152)])|B(204,120,248,143)
    elif k=='S' and j<11:q=m(198,142,160)|B(206,122,246,143)|B(224,72,262,120)|B(204,14,232,46)
    elif k=='S' and j<23:q=(m(198,142,160) if j<21 else m(178,142,152))|B(206,124,246,143)|pol(f,[(126,38),(180,42),(214 if j<13 else 236,47),(214 if j<13 else 236,65),(214,66),(213,93),(187,93),(186,69),(126,67)])
    elif k=='S' and j<25:q=m(176,142,152)|B(200,124,246,143)|pol(f,[(150,10),(190,18),(190,48),(150,50)])|B(198,58,222,84)
    elif k=='S' and j<47:q=m(190,138,147)|B(204,122,246,143)|((X>262)&(Y>128))|(B(262,76,330,130) if j==25 else B(0,0,0,0))
    elif k=='S' and j<50:q=m(202,140,158)|B(204,112,250,146)
    elif k=='S':q=m(202,140,158)|((np.abs((Y-95)-(X-150)*.62)<12)&(X<252))|B(208,122,250,146)|B(120,80,170,112)
    elif k=='U' and j<23:q=m(198,141,158)|B(206,124,246,143)|(pol(f,[(60,76),(150,104),(181,108),(183,136),(150,146),(60,176)]) if j<12 or j>17 else B(-60,60,150,150))|((X>262)&(Y>104))
    elif k=='U' and j<30:q=m(198,141,158)|B(206,120,246,143)|((X>238)&(Y>108)&(Y<140))|((X>276)&(Y>70))
    elif k=='U' and j<38:q=m(196,138,152)|B(202,120,246,143)|(pol(f,[(60,90),(150,104),(200,112),(200,146),(150,156),(60,180)]) if 32<j<37 else B(-60,80,140,170))
    else:q=(m(186,140,162)&~((X>250)&(Y<150)&(X<272)))|B(208,124,244,143)
    return q|(X<128)|(X>300)
def rell(V):V=np.array([np.nan if v is None else v for v in V],float);n=np.arange(len(V));m=~np.isnan(V);return np.interp(n,n[m],V[m])
def abre(k,j):
    f=V('garra',k,j,(0,PT,0,0));dx,dy=P[k,j];f.dx,f.dy=dx,dy+PT;f.X=f.xx-f.dx;f.Y=f.yy-f.dy;return f
_H={}
def hebilla(k):   # centro de la hebilla en cada cuadro
    if k not in _H:
        U=[]
        for j in range(NF[k]):
            f=abre(k,j);w=f.on&(f.s<.22)&(f.v>.72)&(f.X>192)&(f.X<244)&(f.Y>138)&(f.Y<166);l,c=cc(w,8);c=[q for q in c if q[3]<20 and q[4]<20];q=max(c,key=lambda q:q[5]) if c else None;U.append((q[1]+q[3]/2-f.dx,q[2]+q[4]/2-f.dy) if q else None)
        md=lambda A:[float(np.median(A[max(0,i-2):i+3])) for i in range(len(A))];_H[k]=list(zip(md(rell([u and u[0] for u in U])),md(rell([u and u[1] for u in U]))))
    return _H[k]
def cadera(k,j):   # de donde sale la cola, y hacia donde va
    if k=='A':
        a=np.interp(j,[0,5,20,45,53],[206,204,190,192,206]);return a,160,0.
    if k=='S':
        return np.interp(j,[0,6,8,20,25,44,48,53],[206,204,206,206,186,186,198,200]),np.interp(j,[0,6,8,20,25,44,48],[164,158,156,156,150,150,158]),np.interp(j,[0,6,9,20,24,28,44,48],[0,0,.55,.55,.2,.34,.34,0])
    if k=='U':return np.interp(j,[0,5,8,30,38,44],[206,204,206,204,190,188]),np.interp(j,[0,5,8,30,38],[164,156,156,156,150]),np.interp(j,[0,5,9,30,37,42],[0,0,.5,.4,.3,.3])
    return 206,164,0.
def cola(f,k,j):
    W,H=f.W,f.H;bx,by,bi=cadera(k,j);w=2*pi*(j/20 if k=='I' else j/24);x,y=bx+f.dx,by+f.dy;an=pi-.60+bi*.9;C=[(x,y)];n=9;g=[.16,.14,.02,-.10,-.26,-.42,-.46,-.40,-.3]
    # ang medido hacia la izquierda: + baja, - sube
    a=.62-bi*.85
    for i in range(n):
        a+=-[.05,.10,.16,.24,.34,.38,.34,.26,.18][i]+.10*sin(w-i*.55)*(i+1)/n
        C.append((C[-1][0]-9.4*cos(a),C[-1][1]+9.4*sin(a)))
    c=P_(W,H)
    for i in range(n):
        for z in range(5):t=z/4;r=(9-i*.72)*(1-t)+(9-(i+1)*.72)*t;c.e(C[i][0]*(1-t)+C[i+1][0]*t,C[i][1]*(1-t)+C[i+1][1]*t,r,r,'#43303f')
    s=P_(W,H)
    for i in range(n):
        for z in range(4):t=z/3;r=(9-i*.72);s.e(C[i][0]*(1-t)+C[i+1][0]*t+1,C[i][1]*(1-t)+C[i+1][1]*t-2,r*.6,r*.52,'#fff')
    c.som('#6a5068',m=np.array(s.i)[...,3]>0)
    for i in(2,4,6):qx,qy=C[i];c.som('#ff6a1a' if (j//3+i)%5 else '#ffc03a',[(qx-4,qy+7),(qx,qy+1),(qx+4,qy+7)])
    # flama de la punta
    tx,ty=C[-1];h=1+.12*sin(w*3);s1=3*sin(w*2);s2=3*sin(w*2+1.6)
    c.p([(tx-3,ty+7),(tx-12,ty+2),(tx-11,ty-8),(tx-16+s2*.4,ty-17*h),(tx-7,ty-13),(tx-1+s1,ty-27*h),(tx+4,ty-13),(tx+12+s2*.4,ty-18*h),(tx+10,ty-6),(tx+9,ty+3),(tx+3,ty+7)],'#ff5a14').som('#ffb02e',[(tx-2,ty+5),(tx-7,ty),(tx-6,ty-8),(tx-2+s1*.6,ty-17*h),(tx+3,ty-9),(tx+7,ty-8),(tx+5,ty+3)]).som('#fff0a0',[(tx-1,ty+3),(tx-3,ty-3),(tx+s1*.3,ty-9),(tx+3,ty-3),(tx+2,ty+3)]);c.ori('#14060c');return c.sale(W,H)
def P_(W,H):return globals()['PZ'](W,H,2)
import vt;PZ=vt.P
def cuernos(f):
    W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];c=P_(W,H).p(q([(190,52),(180,40),(172,24),(174,6),(184,-4),(182,10),(188,22),(200,32),(206,42)]),'#3a2c40').som('#5e4a66',q([(196,48),(184,32),(180,16),(183,0),(182,10),(188,22),(200,32),(206,42)])).som('#ff6a1a',q([(170,12),(170,-6),(190,-6),(186,8)])).som('#ffd05a',q([(174,4),(182,-6),(188,-4),(182,4)]))
    c.p(q([(252,40),(262,30),(272,20),(276,8),(272,-4),(284,6),(286,20),(280,36),(268,48)]),'#3a2c40').som('#5e4a66',q([(252,40),(262,30),(272,20),(276,8),(280,12),(276,24),(266,36),(258,44)])).som('#ff6a1a',q([(268,-6),(288,-2),(288,10),(272,8)])).som('#ffd05a',q([(268,-6),(280,0),(280,5),(272,4)]))
    for L in([(176,28),(184,26)],[(182,38),(192,32)],[(274,24),(284,26)],[(266,34),(276,40)]):c.ln(q(L),'#241a2a')
    return c.ori('#14060c').sale(W,H)
def viste(k='I',j=0,zz=0):
    f=abre(k,j);X,Y,h,s,v=f.X,f.Y,f.h,f.s,f.v;W,H=f.W,f.H;b=B4(H,W);bx=lambda x0,y0,x1,y1:(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);cuer=cuerpo(f,k,j);O=np.zeros((H,W),bool)
    hayf=(k=='S' and j>24) or (k=='U' and j>11);hayc=k=='A' and 14<j<47
    ojb=bx(202,72,228,100)|bx(236,72,264,100);cara=bx(200,60,264,114)
    ojo=ojb&f.on&(((h>28)&(h<60)&(s>.42)&(v>.35))|((s<.24)&(v>.55)&~((h>28)&(h<48)&(s>.14)))|(v<.26))|(bx(218,96,246,110)&f.on&(v<.62))
    if k=='A' and j in(2,3,4):ojo&=~(bx(200,70,232,110) if j>2 else O)
    piel=f.col(6,32,.40,.72,.64)
    cy=O.copy()
    if hayc:
        q=f.col(155,222,.10,1,.5)|(f.on&(s<.16)&(v>.90)&~cara)|((f.al<200)&(f.al>8)&(h>150)&(h<230)&(v>.4));l,c=cc(q,3);azu=(h>158)&(h<205)&(s>.24)&(v>.55);ok=[p[0] for p in c if azu[l==p[0]].mean()>.22 or p[5]<60 and not (bx(190,100,262,190)[l==p[0]].any())];cy=np.isin(l,ok)
    fu=O.copy()
    if hayf:fu=(f.al>8)&~ojo&(((s>.72)&(v>.72)&(h<62))|((h>38)&(h<85)&(s>.30)&(v>.42))|((v>.985)&(h>30)&(h<75))|((f.al<200)&(h>8)&(h<90)&(v>.5)&(s>.5)));piel&=~fu
    met=f.on&~cy&~fu&~ojo&(((h>195)&(h<345)&(s<.52)&(v>.22)&~((h>320)&(v<.36)))|((s<.12)&(v>.3)&~(cara&(v<.9))&~bx(192,136,244,168)));met&=~bx(192,136,244,168)|(v<.0)
    l,c=cc(met,14);met=np.isin(l,[p[0] for p in c])
    hb=f.on&(s<.24)&(v>.6)&bx(192,136,244,168)
    fur=f.col(20,56,.08,.46,.70)&~ojo&~fu&~met&~cy
    caf=f.on&~piel&~fur&~met&~fu&~cy&~ojo&~hb&((h<50)|(h>320))&(v>.12)&(v<.72)
    if k=='U' and j>38:caf&=Y<226
    if k=='A' and j in(2,3,4):ojo|=caf&bx(204,74,262,112);caf&=~ojo
    if k=='S' and j in(7,8,9,10,23,24,47,48):ojo|=caf&bx(206,78,258,112);caf&=~ojo
    cue=caf&cuer;l,c=cc(caf,1)
    for p in c:
        if p[5]<900:
            m=l==p[0];cue[m]=cuer[m].mean()>.5
    pelo=caf&~cue;roc=f.on&(v<.35)&(Y>=226) if k=='U' and j>38 else O
    Z=zonas(f,dict(ojo=ojo,cy=cy,fu=fu,piel=piel,fur=fur,met=met,hb=hb,cue=cue,pelo=pelo,roc=roc),lin=(v<.12)&(f.al>60),mn=3)
    r=np.hypot(X-228,(Y-74)/1.05);u=np.clip((r-38)/46,0,1)
    R1=ramp(f.L,[(.10,'#2a0a14'),(.18,'#5a1018'),(.25,'#9a1e1a'),(.32,'#d83c1a'),(.42,'#ff7a26')]);R2=ramp(f.L,[(.10,'#7a1410'),(.18,'#d83c14'),(.25,'#ff7a1e'),(.32,'#ffb02e'),(.42,'#ffe478')]);f.pin(Z['pelo'],grad(u,R1,R2,b,5))
    f.pin(Z['cue'],[(.10,'#15101c'),(.18,'#2a2236'),(.26,'#433850'),(.36,'#655676'),(.5,'#8a7aa0')]);f.pin(Z['fur'],[(.45,'#c03a12'),(.62,'#ff7a1e'),(.78,'#ffb43a'),(.92,'#ffec9a')])
    f.pin(Z['met'],[(.2,'#120d18'),(.42,'#2c2438'),(.52,'#4a3c56'),(.62,'#a02c18'),(.72,'#ff6a1a'),(.85,'#ffc03a'),(.95,'#fff4b0')]);f.pin(Z['lin'],[(0,'#14060c'),(.14,'#22101a')])
    f.pin(Z['hb'],[(.3,'#8a2c0c'),(.7,'#ff9a2a'),(.95,'#ffe27a')]);f.pin(Z['roc'],[(0,'#14060c'),(.3,'#3a2230')])
    f.pin(Z['cy'],[(.35,'#7a1008'),(.52,'#b8200a'),(.66,'#e83e0e'),(.78,'#ff6a18'),(.87,'#ff9a2a'),(.94,'#ffc844'),(1,'#fff0a8')]);f.pin(Z['fu'],[(.2,'#7a1008'),(.38,'#c8280c'),(.5,'#f04a12'),(.6,'#ff7a1e'),(.72,'#ffae2e'),(.84,'#ffe06a'),(.95,'#fffbe0')])
    if hayc:
        e=Z['cy']&~ero(Z['cy'],2);f.o[e]=ramp(f.L,[(.4,'#7a1008'),(.8,'#d02c0a'),(1,'#ff5a14')])[e]
    al0=f.al.copy();o=f.fin()
    if hayc or hayf:m=(Z['cy']|Z['fu'])&(al0<200);o[...,3][m]=np.where(((al0/255.)>b*.9+.1)[m],255,0)
    q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    ti=(j//2)%8
    # grietas de lava en hacha y botas: van pegadas a cada pieza
    c=P_(W,H);l,C=cc(Z['met'],420)
    for p in C:
        if p[5]>420:cx,cy_=p[6],p[7];c.ln([(cx-10,cy_-8),(cx-3,cy_-2),(cx-7,cy_+5),(cx+1,cy_+12)],'#ff7a1e').ln([(cx-3,cy_-2),(cx+5,cy_-4)],'#ff7a1e').px(cx-3,cy_-2,'#ffe27a').px(cx-7,cy_+5,'#ffe27a')
    pega(o,c.sale(W,H),Z['met']&(f.L<.62))
    c=P_(W,H);bo=Z['cue']&(Y>150)&(X>140)&(X<290);yb=np.where(bo.any(1))[0];yb=yb[-1] if len(yb) else 0;bo&=f.yy>yb-(27 if k!='S' or j<7 or j>24 else 46);bo=cv2.morphologyEx(bo.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;l,C=cc(bo,220)
    for p in C:
        x,y,w,g=p[1:5]
        if 16<w<46 and 12<g<44:c.ln([(x+w*.22,y+g*.18),(x+w*.42,y+g*.42),(x+w*.34,y+g*.72)],'#ff6a1a').ln([(x+w*.62,y+g*.2),(x+w*.78,y+g*.46)],'#ff6a1a').px(x+w*.42,y+g*.42,'#ffc03a')
    pega(o,c.sale(W,H),Z['cue'])
    c=P_(W,H)
    for x,y in((204,92),(208,96),(204,100),(258,92),(254,96),(258,100)):c.px(x+f.dx,y+f.dy,'#d83c1a')
    pega(o,c.sale(W,H),Z['piel']&cara)
    # brasitas que suben por el pelo
    for n,(x0,y0) in enumerate(((160,120),(176,150),(270,96),(150,96),(262,60),(190,60))):
        t=((j/(20 if k=='I' else 24))+n*.37)%1;x=int(x0+f.dx+3*sin(t*9+n))//2*2;y=int(y0+f.dy-t*26)//2*2
        if t<.8 and 0<=y<H-2 and 0<=x<W-2 and not cuer[y,x]:
            m=(f.xx>=x)&(f.xx<x+2)&(f.yy>=y)&(f.yy<y+2);o[m]=(*K('#fff0a0' if t<.35 else '#ffb02e'),255)
    # cuernos detrás de hacha, manos y fuego
    alto=(k=='A' and 4<j<20) or (k=='S' and 6<j<25);fu_=(Z['cy']|Z['fu'])&(al0>120);l,C=cc(fu_,40);tapa=dil(Z['met'],2)|dil(np.isin(l,[p[0] for p in C]),1)
    if alto:tapa|=dil((Z['piel']|Z['cue'])&(Y<72),2)
    pega(o,cuernos(f),~tapa)
    t=cola(f,k,j)
    o=np.where((o[...,3:]<128)&(t[...,3:]>0),t,o) if 1 else o
    return (o,Z) if zz else o
if __name__=='__main__':
    from hojas import hoja
    if sys.argv[1]=='ver':
        k=sys.argv[2];L=eval(sys.argv[3]);hoja('garra',k,list(L),float(sys.argv[4]),int(sys.argv[5]),fn=viste,out=f'/tmp/sk/v_{k}.png',crop=eval(sys.argv[6]) if len(sys.argv)>6 else None)
