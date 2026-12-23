"""fondos de ficha para las SKINS: id = <heroina>_<skin>. El juego lo pone solo cuando la heroina trae esa skin (fhK en index.html)"""
from cosas import *
from fk import _U
from math import sqrt
S={}
def ficha(id):return lambda g:S.setdefault(id,g)
LANA='#f6efff';GOR={'a':('#3a3aa0','#5a5ad0'),'r':('#e0609c','#ff94c0'),'o':('#d89030','#ffc858')}
# ovejitas a mano: W lana w sombra f cara e ojo r cachete c gorro C brillo b borde p pompon l pata n nariz
CAM=[["........cCc....",".......ccCcc...","..WWW.ppbbbbb..",".WWWWWpWfffff..","WWWWWWWWffeff..","WWWWWWWWfffrf..","WWWWWWWWWfff...",".WwWWwWWWw.....","..wwwwwwww....."]+p for p in(["..l..l.l..l....","..l..l.l..l...."],["...l.l..ll.....","...l..l.l......"],[".l..l...l..l...","l..l.....l..l.."])]
DOR=["............ccCCcc.....","..........cccCCCccc....","....WWWW.ppcccCCcccc...","..WWWWWWWppWbbbbbbbbb..",".WWWWWWWWWWWfffffffff..","WWWWWWWWWWWWfffffffff..","WWWWWWWWWWWWfefeffefef.","WWWWWWWWWWWWfffeffffef.","WwWWWWwWWWWWfrrffnffrr.","WWwWWWWwWWWWWffffffff..",".wwwWWWWwwWWWWfffff....","..wwwwwwwwwwwwww.......","...ll......ll.........."]
def sello(l,P,x,y,g='a',d=1):   # x = centro, y = base
    c={'W':LANA,'w':'#c8b8ec','f':'#f4cdb8','e':'#4a3058','r':'#ff9ab0','c':GOR[g][0],'C':GOR[g][1],'b':'#fff','p':'#fff','l':'#4a3a68','n':'#d88a8a'};w=max(map(len,P));x0=round(x-w/2);y0=round(y)-len(P)+1
    for j,q in enumerate(P):
        for i,k in enumerate(q):
            if k!='.':l.px(x0+(i if d>0 else w-1-i),y0+j,c[k])
NUM={1:['.##','###','.##','.##','.##','.##','####'],2:['.###.','##.##','...##','..##.','.##..','##...','#####'],3:['.###.','##.##','...##','..##.','...##','##.##','.###.']}
def num(l,n,x,y):
    for j,q in enumerate(NUM[n]):
        for i,k in enumerate(q):
            if k=='#':l.px(x+i,y+j,'#fff6c8' if j<2 else '#ffd84a' if j<5 else '#f0a83a')
def estre(l,x,y,y0,c='#ffd84a',r=4.4):l.r(x,y0,x,y-r,'#6a5aa8');estrella(l,x,y,r,c);l.px(x-1,y-1,'#fff');l.px(x,y-2,'#fff')
@ficha('lana_luna')
def _():   # el mismo prado de Lana, de noche: la luna duerme y las ovejas saltan la cerca (contar ovejas)
    f=F(20,51,(34,26,78));f.cielo(['#17143f','#1f1a55','#2d236c','#443088','#6a44a0','#a062b4','#e08cc0'],0,54)
    f.estrellas(46,40,('#fff','#c8b8ff','#ffe9b0'),0,0)
    # luna dormida: se asoma arriba de su cabeza
    f.halo(50,18,42,38,'#c8a8ff',.5);luna(f,50,18,16,'#fff0c4',0,0)
    def cara(l):
        for a,b,q in((-9,-8,2.4),(8,-10,2),(11,4,1.6),(-11,5,1.8)):l.e(50+a,18+b,q,q,'#ecd49c')
        for x in(43,54):l.ln([(x,17),(x+1,18),(x+2,18),(x+3,17)],'#8a5a6a')
        l.r(40,20,42,21,'#ffb0a8');l.r(57,20,59,21,'#ffb0a8');l.r(48,21,50,21,'#8a5a6a');l.px(47,20,'#8a5a6a');l.px(51,20,'#8a5a6a')
    f(cara,o=None)
    for x,y,s,c in((6,8,.9,'#4c3a92'),(100,30,.8,'#5a44a0'),(172,40,1.1,'#7a56b0'),(118,8,.7,'#3c3080')):nube(f,x,y,s,c,None,.86)
    # el establo con la luz prendida
    fl=flota(1.4,7.6,2);f(isla,154,18,38,'#4f9a92','#6a5490',15,mov=fl)
    f(lambda l:(l.r(142,6,154,16,'#a84a74'),l.p([(140,6),(144,0),(152,0),(156,6)],'#74306a'),l.r(145,9,151,16,'#ffd76a'),l.r(146,10,150,16,'#fff0a8'),l.r(148,9,148,16,'#c87a4a'),l.r(145,12,151,12,'#c87a4a')),mov=fl)
    f(lambda l:sello(l,CAM[0][:9],165,16,'r'),mov=fl)
    # nubes del horizonte con el amanecer detras
    for x,y,s,c in((0,46,2.4,'#7a5cba'),(60,48,2.6,'#8a68c6'),(120,46,2.5,'#7a5cba'),(178,48,2.4,'#8a68c6')):nube(f,x,y,s,c,None,.9)
    for x,y,s,c in((26,52,1.7,'#a884dc'),(92,52,1.6,'#a07cd6'),(150,53,1.7,'#a884dc')):nube(f,x,y,s,c,None,.9)
    f.r(0,51,W,H,'#3b7a74')
    f.piso(pasto('#3d8078',3,(('#f4ecff',26),('#ff9ad0',16),('#ffe27a',14))),sombra=(.72,.8,.88))
    f.halo(50,86,60,20,'#b0e8e0',.32)   # luz de luna en el pasto
    for x,y,s in((4,60,.9),(176,58,.9),(98,56,.7)):nube(f,x,y,s,'#b89ae6',(70,52,140))
    # estrellas que cuelgan, como movil de cuna
    f(lambda l:estre(l,18,18,0,'#ffd84a',3.8),mov=mece(-2,2,.4,30,1,2));f(lambda l:estre(l,82,24,0,'#ff9ad0',3.8),mov=mece(-2,2,2,26,1,2))
    # contar ovejas: tres cruzan bajo sus pies y brincan la cerca
    X=43;Y=95   # la ventana de la ficha deja ver x11-78
    f(lambda l:([l.r(X+q,Y-8,X+q+1,Y,'#fff') for q in(-5,0,5)],[l.px(X+q,Y-9,'#fff') for q in(-5,0,5)],l.r(X-7,Y-6,X+8,Y-6,'#e4d8ff'),l.r(X-7,Y-3,X+8,Y-3,'#e4d8ff')),som=(1,1,.8))
    n=0
    for i,g in enumerate('aro'):
        u=(_U.u+i/3)%1;x=-10+u*144;d=(x-X)/17;sal=abs(d)<1;y=Y-(round(10*(1-d*d)) if sal else (round(x/3)%2))
        if x<104:
            if sal:f.oscuro(max(0,round(x)-5),Y,round(x)+6,Y+2,.8)
            f(sello,CAM[2] if sal else CAM[round(x/3)%2],x,y,g)
        if -3<=x-X<27:n=i+1;k=(x-X+3)/30
    if n:f(num,{1:1,2:3,3:2}[n],70,round(66-10*min(1,k*2.6)),o=(74,40,96))
    # la dormilona, junto a los botones
    f(sello,DOR,157,97,'a',som=(2,1,.75),mov=respira(94,0,3))
    for q in range(2):
        u=(_U.u*2+q/2)%1
        if u<.46:
            a=172+round(1.4*sin(u*9));b=round(86-u*12)
            f(lambda l:(l.r(a,b,a+3,b,'#fff'),l.px(a+2,b+1,'#fff'),l.px(a+1,b+2,'#fff'),l.r(a,b+3,a+3,b+3,'#fff')),o=(74,60,140))
    f(lambda l:[flor(l,x,y,c,2,5,'#2f6a62') for x,y,c in((13,76,'#ff9ad0'),(85,66,'#fff'))])
    for y,s in((137,1.4),(183,1.6),(231,1.6)):nube(f,2,y,s,'#a88ae0',(70,52,140));nube(f,176,y+20,s,'#a88ae0',(70,52,140))
    def bor(l,x,y,d,i):
        if i%3==1:l.r(x,y-5,x,y+4,'#8a7ac8');estrella(l,x,y-7,4,'#ffd84a');l.px(x-1,y-8,'#fff')
        else:flor(l,x,y,('#ff9ad0','','#f4ecff')[i%3],2.6,0);l.r(x,y+3,x,y+6,'#2c6258')
    u,_U.u=_U.u,0.;orilla(f,bor,y0=109,paso=26);_U.u=u;return f
# ---------- Freya "Dragona de magma"
_T=np.random.default_rng(11).random((64,64))
def ruido(x,y):
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v);g=lambda a,b:_T[(yi+b)%64,(xi+a)%64];return (g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v
def volcan(l,x,y,h,w,c='#3a2030',c2='#241420'):
    l.p([(x-w,y),(x-w*.55,y-h*.45),(x-w*.2,y-h*.96),(x+w*.2,y-h*.96),(x+w*.5,y-h*.5),(x+w,y)],c);l.p([(x+w*.05,y-h*.96),(x+w*.2,y-h*.96),(x+w*.5,y-h*.5),(x+w,y),(x+w*.3,y),(x+w*.12,y-h*.45)],c2);l.e(x,y-h*.95,w*.2,h*.05+1,'#ffb02e')
def rio(l,pts,w,f):   # rio de lava que baja
    n=len(pts)-1
    for i in range(n):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]
        for z in range(7):
            t=z/7;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;q=(i+t)*1.7-f;r=w*(.6+.5*(i+t)/n);l.r(x-r,y-1,x+r,y+2,'#d8320e');l.r(x-r*.55,y-1,x+r*.55,y+2,'#ff7a1e' if sin(q*3)>-.2 else '#ffb02e')
            if sin(q*3)>.75:l.r(x-r*.25,y,x+r*.25,y+1,'#fff0a0')
def pico(l,x,y,d,i):l.p([(x-d*5,y-8),(x+d*5,y-3),(x-d*5,y+3)],'#4a3850');l.p([(x-d*5,y-2),(x+d*5,y-3),(x-d*5,y+3)],'#2c2030');l.p([(x+d*2,y-4),(x+d*6,y-3),(x+d*2,y-1)],'#ff7a1e')
@ficha('garra_magma')
def _():   # el mismo campamento, dentro del volcan: aqui duerme el huevo del dragon
    f=F(31,62,(24,10,18));f.cielo(['#1e0a16','#3a0f1c','#66181e','#a22a1c','#e0521e','#ff8f38'],0,64);fz=2*pi*_U.u
    for x,y,s,c in((20,4,1.5,'#2a1020'),(76,8,1.4,'#341424'),(128,5,1.7,'#2a1020'),(170,14,1.3,'#3e1626'),(104,20,1,'#4a1a26')):nube(f,x+on(1,x*.1)*2,y,s,c,None,.8)
    f.halo(44,20,46,40,'#ff9a3a',.6);f(volcan,142,66,40,38,'#2e1828','#1e101c',o=None);f(volcan,96,66,24,26,'#241220','#1a0c18',o=None);f(volcan,44,68,46,44)
    # erupcion
    l=C()
    for i in range(15):
        t=(_U.u*2+i*.618)%1;a=-1.57+(i%5-2)*.26;v=30+i%4*7;x=44+cos(a)*v*t*1.2;y=25+sin(a)*v*t+34*t*t
        if y<30:l.e(x,y,2.2*(1-t)+.7,2.2*(1-t)+.7,('#fff0a0','#ffb02e','#ff6a1a')[min(2,int(t*3.2))])
    l.p([(38,26),(40+on(2),12),(44,7+on(3)*2),(48+on(2,1),12),(50,26)],'#ff7a1e');l.p([(41,26),(43,14+on(3,1)*2),(46,17),(47,26)],'#ffe27a');f.pon(l,(140,20,14))
    f(rio,[(44,25),(41,34),(45,44),(38,54),(42,68)],3.2,fz*2,o=None);f(rio,[(48,27),(56,38),(58,50),(68,68)],2,fz*2+1,o=None);f(rio,[(142,30),(138,42),(146,54),(142,66)],2.4,fz*2+2,o=None)
    def g(X,Z,x,y,t):
        n=ruido(X/17+40,Z*4.6+9);m=ruido(X/8+11,Z*9+3);k=np.abs(n-.5)+np.abs(m-.5)*.16;o=col(X.shape,'#3a2836');o[m>.62]=K('#463242');o[m<.3]=K('#30202e')
        s=np.sin(X*.05+Z*5-fz);o[k<.062]=K('#1c0e18');o[k<.042]=K('#c02c10');o[(k<.034)&(s>-.6)]=K('#ff7a1e');o[(k<.02)&(s>.35)]=K('#ffd45a');return o
    f.piso(g,sombra=(.7,.8,.9));f.halo(44,80,60,26,'#ff7a2a',.25)
    # huevo de dragon en su nido de roca, junto a los botones
    f.halo(158,90,34,22,'#ff9a3a',.35+.2*(on(2)>0))
    def huevo(l):
        l.e(158,90,8.5,10.5,'#5a3a5e');l.e(156,87,5.4,6.6,'#7a5480');l.e(155,85,2.4,3,'#a884a8')
        for q in([(151,86),(155,89),(153,93),(157,97)],[(160,80),(158,84),(162,88),(160,93)],[(155,89),(160,91)]):l.ln(q,'#ffd45a' if on(2)>0 else '#ff7a1e')
    f(huevo,som=(2,1,.7))
    f(lambda l:(l.e(147,99,5,4,'#4a3850'),l.e(169,99,5,4,'#3a2a40'),l.e(158,101,9,3.6,'#4a3850'),l.e(152,101,4,3,'#5e4a66'),l.e(164,102,4,3,'#2c2030'),l.r(150,99,166,99,'#ff7a1e')))
    f(lambda l:(l.e(16,92,9,4.4,'#c02c10'),l.e(16,92,7,3,'#ff7a1e'),l.e(14+on(1),91.6,3.4,1.4,'#ffd45a'),l.e(20,92+on(2),1.4,1,'#fff0a0')))
    u,_U.u=_U.u,0.;orilla(f,pico,y0=112,paso=15,des=7);_U.u=u;return f
# ---------- Brisa "Capitana del cielo"
def barquito(l,x,y,s=1):   # barco volador a lo lejos
    l.p([(x-14*s,y-3*s),(x-8*s,y-2*s),(x+9*s,y-2*s),(x+15*s,y-4*s),(x+9*s,y+4*s),(x-9*s,y+4*s)],'#7a4a34');l.p([(x-14*s,y-3*s),(x-8*s,y-2*s),(x+9*s,y-2*s),(x+15*s,y-4*s),(x+14*s,y-2.6*s),(x-13*s,y-1.4*s)],'#ffd45a')
    for a,h,w in((-6,13,5),(3,17,6)):l.r(x+a*s,y-h*s,x+a*s+.6,y-2*s,'#5a3426');l.p([(x+(a-w*.6)*s,y-h*s),(x+(a+w*.9)*s,y-h*s),(x+(a+w*1.2)*s,y-(h*.6)*s),(x+(a+w*.9)*s,y-4*s),(x+(a-w*.6)*s,y-4*s)],'#f4fffa');l.r(x+(a-w*.3)*s,y-h*s,x+(a+w*.2)*s,y-4*s,'#3ac0bc')
    a=on(2)*3*s;l.p([(x-6*s,y),(x-20*s,y-5*s-a),(x-22*s,y-1*s-a),(x-19*s,y+3*s-a*.5),(x-10*s,y+3*s)],'#eafffa');l.p([(x-8*s,y+1*s),(x-21*s,y-1*s-a),(x-19*s,y+3*s-a*.5),(x-10*s,y+3*s)],'#6ad8d4')
def timon(l,x,y,r,g):
    for i in range(8):a=g+i*pi/4;l.ln([(x,y),(x+cos(a)*r*1.38,y+sin(a)*r*1.38)],'#8a4e2e',2);l.e(x+cos(a)*r*1.36,y+sin(a)*r*1.36,1.5,1.5,'#ffd45a')
    l.aro(x,y,r,3.2,'#b8733e');l.aro(x,y,r-.4,1,'#e2a45e');l.e(x,y,3.4,3.4,'#ffd45a');l.e(x-.6,y-.8,1.6,1.6,'#fff0a8')
def pluma(l,x,y,a,c='#f4fffa',c2='#6ad8d4',r=8):
    q=lambda u,v:(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a));l.p([q(-r,0),q(-r*.4,-r*.36),q(r*.5,-r*.30),q(r,0),q(r*.4,r*.30),q(-r*.5,r*.30)],c);l.p([q(-r,0),q(r,0),q(r*.4,r*.30),q(-r*.5,r*.30)],c2);l.ln([q(-r*1.35,0),q(r*.7,0)],'#1a7a8c')
@ficha('brisa_cielo')
def _():   # la misma altura de su pista, pero en la cubierta de su barco pirata volador
    f=F(41,64,(22,30,52));f.cielo(['#187a9e','#2f9cb8','#5cc0c8','#a4e0d0','#e8f4cc','#ffe2a0'],0,64);sol(f,42,40,22,'#fff6c8',.5)
    for x,y,s,c in((108,10,1.3,'#dffaf2'),(168,34,1.2,'#f4fff4'),(4,16,1,'#dffaf2'),(76,30,.8,'#f4fff4')):nube(f,x+on(1,x*.07)*2,y,s,c)
    f(barquito,153,30,.85,mov=flota(2,.4))
    f(lambda l:[l.ln([(x-3,y-1+abs(on(3,x))*1.5),(x,y),(x+3,y-1+abs(on(3,x))*1.5)],'#ffffff') for x,y in((96,40),(104,36),(170,12))],o=None)
    for i,(x,y,s,c) in enumerate(((-4,58,1.8,'#cdf2ea'),(50,60,1.7,'#eafff6'),(106,58,1.8,'#cdf2ea'),(166,60,1.8,'#eafff6'))):nube(f,x+on(1,i*1.3)*2.4,y,s,c,None,.92)
    f.r(0,64,W,H,'#eafff6')
    # palo, vela y obenques
    f(lambda l:(l.r(83,0,87,70,'#7a4630'),l.r(83,0,84,70,'#b8784a'),l.r(82,20,88,22,'#ffd45a')))
    l=C();[l.ln([(90+q*10,62),(87,4)],'#4a2c22') for q in range(3)];[l.ln([(88+(62-y)*0+.05*(y-4)*1,y),(87+(y-4)*.40,y)],'#4a2c22') for y in range(16,62,8)];f.pon(l,None)
    def vela_(l):
        for i in range(8):l.p([(i*11-6,0),(i*11+5,0),(i*11+5-2,9+4*sin(i*.8)),(i*11-6-2,9+4*sin(i*.8-.8))],'#f4fffa' if i%2 else '#36bcb8')
    f(vela_,mov=mece(0,1.6,0,12,1))
    # bandera pirata
    f(lambda l:(l.p([(88,6),(116,6),(116,24),(88,24)],'#1e2640'),l.p([(88,20),(116,20),(116,24),(88,24)],'#141a2e'),calaca(l,102,13,1.15)),mov=ondea(88,2.2,14,0,2))
    # barandal y piso
    f(lambda l:(l.r(0,57,W,60,'#8a4e30'),l.r(0,57,W,57,'#d08a4e'),l.r(0,60,W,60,'#ffd45a'),[(l.r(x,61,x+3,66,'#a8623a'),l.r(x+3,61,x+3,66,'#6a3826')) for x in range(3,W,10)],l.r(0,67,W,68,'#5a3022')))
    f.hy=68;f.piso(tablas(('#b87a4c','#b07048','#c48654'),'#74432c',22,1.5),sombra=(.72,.82,.92));f.halo(42,86,44,16,'#ffe9a8',.25)
    # cofre con monedas a un lado y su timón junto a los botones
    f.halo(18,84,16,12,'#ffe27a',.4);f(cofre,19,89,16,13,som=(2,1,.7));f(lambda l:[l.e(x,y,1.7,1.1,c) for x,y,c in((30,88,'#ffd84a'),(33,90,'#ffeb9a'),(28,91,'#ffd84a'))])
    f(lambda l:(l.p([(154,104),(162,104),(160,88),(156,88)],'#6a3826'),l.r(151,103,165,105,'#8a4e30')),som=(2,1,.7));f(timon,158,86,10,.35*on(1))
    q=[(147,73),(170,80),(143,96)]
    for i,(x,y) in enumerate(q):
        if (_U.u*3+i/3)%1<.34:f(brillo,x,y,2,'#fff6c8',o=None)
    for y,s in((140,1.3),(186,1.5),(232,1.5)):nube(f,0,y,s,'#dffaf2',(40,120,140));nube(f,178,y+20,s,'#dffaf2',(40,120,140))
    def bor(l,x,y,d,i):
        if i%2:pluma(l,x+d*1,y,-.9*d)
        else:l.e(x,y,4.4,4.4,'#c8841e');l.e(x-.6,y-.6,3.5,3.5,'#ffcf4a');l.e(x-.6,y-.6,1.8,1.8,'#d8942a')
    u,_U.u=_U.u,0.;orilla(f,bor,y0=114,paso=22);_U.u=u;return f
# ---------- Astra "Reina del sol"
def solcara(l,x,y,r,g=0.,n=16,c=('#a83a14','#ff8a1e','#ffc02e','#ffe88a','#fff8d0'),cara=1):
    for i in range(n):
        a=g+i*2*pi/n;L=r*(1.62 if i%2==0 else 1.36);w=.15 if i%2==0 else .12;P=lambda t,q:(x+cos(t)*q,y+sin(t)*q)
        if i%2==0:l.p([P(a-w,r*.96),P(a,L),P(a+w,r*.96)],c[2]);l.p([P(a-w*.4,r*.96),P(a,L*.96),P(a+w,r*.96)],c[1])
        else:l.p([P(a-w,r*.96),P(a-w*.4,r*1.16),P(a+.10,L),P(a+w,r*1.12),P(a+w,r*.96)],c[1])   # rayito ondulado
    l.e(x,y,r,r,c[1]);l.e(x-r*.04,y-r*.04,r*.92,r*.92,c[2]);l.e(x-r*.1,y-r*.1,r*.74,r*.74,c[3])
    if cara:
        k=r/22
        for s in(-1,1):l.ln([(x+s*5*k,y-3*k),(x+s*7*k,y-1*k),(x+s*10*k,y-1*k),(x+s*12*k,y-3*k)],c[0])
        l.ln([(x,y-2*k),(x+1.4*k,y+3*k),(x-1*k,y+4*k)],'#d8781c');l.ln([(x-5*k,y+8*k),(x-2*k,y+10*k),(x+2*k,y+10*k),(x+5*k,y+8*k)],c[0]);[l.e(x+s*11*k,y+5*k,2.4*k,1.6*k,'#ff9a6a') for s in(-1,1)]
@ficha('astra_sol')
def _():   # su mismo observatorio, pero donde estaba el planeta vive el sol
    f=F(51,66,(44,14,30));f.cielo(['#2a0f3c','#4c1648','#801f4c','#bc3a48','#ec6e3c','#ffb04c'],0,66);f.estrellas(44,40,('#fff0c8','#ffb0a0','#ffd45a'),cruz=5)
    f.halo(42,36,66,54,'#ff8a3a',.55);f.halo(150,20,40,26,'#d04a6a',.3)
    f(solcara,42,35,21,.12*on(1),o=(110,28,24))
    def aros(l):
        for r,w,c,q in((44,2,'#ffd45a',.30),(36,1,'#ff9a3a',.30)):l.aro(42,37,r,w,c,r*q)
    l=C();aros(l);m=(YY<37)&(((XX-42)**2+(YY-35)**2)<30**2);l.borra(m);f.pon(l,None)
    for i,(r,v,s,c) in enumerate(((44,1,3.2,'#7a4ad0'),(44,1,2.4,'#5fd0c8'),(36,2,2,'#ff6a5a'))):   # planetitas que giran en los aros
        a=2*pi*(_U.u*v)+i*2.6;x,y=42+cos(a)*r,37+sin(a)*r*.30
        if sin(a)>-.1 or abs(x-42)>30:f(lambda l:(l.e(x,y,s,s,c),l.e(x-.7,y-.8,s*.5,s*.5,lt(c,.5))))
    E=[(98,14),(108,22),(120,12),(132,22),(146,10),(158,20),(170,8)];l=C();l.ln(E,'#c87a4a');f.pon(l,None);[f(brillo,x,y,2+(on(2,i)>.4),'#fff0b0',o=None) for i,(x,y) in enumerate(E)]
    for x,y,s,c in((-4,62,1.7,'#e8604a'),(54,64,1.5,'#ff9a5a'),(108,62,1.7,'#e8604a'),(168,64,1.7,'#ff9a5a')):nube(f,x+on(1,x*.05)*2,y,s,c,None,.9)
    f.r(0,65,W,67,'#ffe27a');f.r(0,67,W,68,'#a85a1c')
    def g(X,Z,x,y,t):   # marmol rojo con un sol de oro bajo sus pies
        k=(np.floor(X/26)+np.floor(Z*3.2)).astype(int)%2;o=col(X.shape,'#7a2438');o[k==1]=K('#8e2e3e');u=(X+0)/26%1;v=(Z*3.2)%1;o[(u<.04)|(v<.05)]=K('#c8703a')
        return o
    f.piso(g,sombra=(.72,.82,.92))
    d=np.hypot((XX-42)/1.,(YY-85)/.30);a=np.arctan2((YY-85)/.30,XX-42);m=(YY>67)&(d<46);r_=(d<46)&(d>28)&(np.cos(a*12)>.35+(d-28)/28*.6)&m;f.a[r_]=K('#ffb83a');f.a[m&(abs(d-27)<1.8)]=K('#ffe27a');f.a[m&(d<24)]=(f.a[m&(d<24)]*.4+np.array(K('#ffc04a'))*.6).astype(np.uint8);f.halo(42,85,48,16,'#ffd45a',.25)
    # telescopio de oro junto a los botones
    f.halo(158,84,30,20,'#ffb04a',.3)
    f(lambda l:([l.ln([(158,88),(158+q,105)],'#8a4a1c',2) for q in(-9,0,9)],l.p([(140,82),(144,75),(170,88),(167,94)],'#ffb83a'),l.p([(141,80),(144,75),(170,88),(169,90)],'#ffe88a'),l.p([(135,80),(141,70),(146,73),(141,83)],'#e0801c'),l.p([(166,95),(171,87),(176,90),(171,98)],'#c8641c'),l.e(138.5,75.5,2.2,4.4,'#8ff0ff'),l.e(158,88,2.6,2.6,'#a83a14')),som=(2,1,.7))
    if on(1,1)>.6:f(brillo,137,74,3,'#ffffff',o=None)
    # brasero a sus pies
    f(lambda l:(l.p([(10,88),(24,88),(21,94),(13,94)],'#e0901c'),l.r(10,87,24,88,'#ffe27a'),l.r(16,94,18,99,'#a85a1c'),l.r(13,99,21,100,'#e0901c')),som=(1,1,.7));f(fuego,17,87,.72)
    def bor(l,x,y,d,i):
        if i%2:solcara(l,x,y,4.6,.2,8,cara=0)
        else:l.p([(x-d*5,y-7),(x+d*4,y),(x-d*5,y+7)],'#ffb83a');l.p([(x-d*5,y-3),(x+d*1,y),(x-d*5,y+3)],'#a83a14')
    u,_U.u=_U.u,0.;orilla(f,bor,y0=114,paso=21);_U.u=u;return f
# ---------- Aurora "Truco o trato"
def calabaza(l,x,y,r,f=0.,cara=1,luz=1):   # y = piso
    cy=y-r*.86
    for dx,rx,c in((-.62,.46,'#d85a14'),(.62,.46,'#c04a10'),(-.34,.48,'#f07a20'),(.34,.48,'#e06a18'),(0,.44,'#ff9a32')):l.e(x+dx*r,cy,rx*r,(.86-.08*abs(dx))*r,c)
    l.r(x-1-(r>9),cy-r*1.22,x+(r>9),cy-r*.78,'#3f8a3a');l.px(x+1,cy-r*1.22,'#7ad04a')
    if cara:
        c='#fff08a' if (not luz or on(3,f)>-.5) else '#ffb43a';P=lambda L:[(x+a*r,cy+b*r) for a,b in L];l.p(P([(-.58,-.02),(-.34,-.40),(-.14,-.02)]),c);l.p(P([(.58,-.02),(.34,-.40),(.14,-.02)]),c);l.p(P([(-.66,.20),(-.40,.34),(-.26,.20),(-.10,.38),(.06,.22),(.20,.38),(.34,.20),(.48,.34),(.66,.20),(.40,.60),(0,.70),(-.40,.60)]),c)
def telarana(l,x,y,r,a0,a1,c='#d8ccf0',n=5,an=4):   # de esquina
    A=[a0+(a1-a0)*i/(n-1) for i in range(n)];[l.ln([(x,y),(x+cos(a)*r,y+sin(a)*r)],c) for a in A]
    for q in range(1,an+1):
        k=r*q/an
        for i in range(n-1):m=(A[i]+A[i+1])/2;l.ln([(x+cos(A[i])*k,y+sin(A[i])*k),(x+cos(m)*k*.84,y+sin(m)*k*.84),(x+cos(A[i+1])*k,y+sin(A[i+1])*k)],c)
def lapida(l,x,y,w,h,c='#8a86a8'):l.r(x-w/2,y-h+w/2,x+w/2,y,c);l.e(x,y-h+w/2,w/2,w/2,c);l.r(x-w/2,y-h+w/2,x-w/2+1,y,lt(c,.3));l.r(x+w/2-1,y-h+w/2,x+w/2,y,dk(c,.75));l.r(x-w*.25,y-h*.62,x+w*.25,y-h*.62,'#4a4668');l.r(x-w*.18,y-h*.44,x+w*.18,y-h*.44,'#4a4668')
@ficha('ovillo_truco')
def _():   # noche de brujas afuera de su casita de estambre
    f=F(61,66,(22,12,34));f.cielo(['#120a2c','#22104a','#3c1a68','#6a2a7a','#b0466a','#f07a3a'],0,66);f.estrellas(52,42,('#fff6d8','#c8b0ff','#ff9ad0'),cruz=6)
    f.halo(42,36,58,46,'#ffb45a',.5);l=C();l.e(42,36,24,24,'#ffe9a8');l.e(40,34,21,21,'#fff6d0');[l.e(a,b,r,r,'#f4cf86') for a,b,r in((52,44,4),(33,42,3),(47,24,2.6),(30,28,2),(55,32,2.4))];f.pon(l,(130,70,60))
    for x,y,s,c in((8,14,1.1,'#4a2a7a'),(82,24,1,'#5a3288'),(130,8,1.3,'#4a2a7a'),(170,30,1,'#5a3288')):nube(f,x+on(1,x*.06)*2,y,s,c,None,.8)
    for i,(x,y,s) in enumerate(((22,14,1),(66,10,1.2),(74,34,.9),(150,16,1.1))):f(murcielago,x+on(1,i*1.7)*4,y+on(2,i)*2,s,'#1a0c2a',o=None)
    # loma y casa torcida
    l=C();l.p([(84,70),(100,56),(128,50),(158,52),(180,60),(180,70)],'#2c1650');l.p([(0,70),(0,60),(20,56),(44,62),(70,70)],'#2c1650');f.pon(l,None)
    def casa(l):
        l.p([(112,54),(114,32),(142,30),(146,54)],'#3a2258');l.p([(130,54),(130,30),(142,30),(146,54)],'#2c1846');l.p([(106,34),(126,12),(150,31)],'#5a3288');l.p([(126,12),(150,31),(132,32)],'#46256e');l.p([(143,40),(144,22),(158,22),(158,54),(146,54)],'#3a2258');l.p([(140,24),(152,4),(162,23)],'#5a3288');l.r(151,0,151,4,'#5a3288')
        w='#ffd45a' if on(2,.6)>-.75 else '#ff9a3a';l.p([(118,38),(124,37),(124,45),(118,45)],w);l.r(121,37,121,45,'#3a2258');l.p([(134,37),(139,37),(140,44),(134,44)],w);l.e(151.5,31,3,3.6,w);l.r(151,28,151,35,'#3a2258');l.r(126,46,133,54,'#1a0c2a');l.e(129.5,46,3.5,3,'#1a0c2a');l.px(132,50,'#ffd45a')
    f(casa)
    f(lambda l:(l.ln([(170,60),(170,38),(164,28),(158,24)],'#1e1032',2),l.ln([(170,44),(177,34),(178,24)],'#1e1032',2),l.ln([(168,34),(172,24)],'#1e1032'),l.ln([(174,38),(180,40)],'#1e1032')),o=None)
    # reja
    f(lambda l:([(l.r(x,56,x+1,68,'#4a3a6a'),l.p([(x-1,57),(x+.5,53),(x+2,57)],'#7a62a8')) for x in range(2,W,9)],l.r(0,59,W,59,'#5a4680'),l.r(0,65,W,65,'#5a4680')))
    def g(X_,Z,x,y,t):   # camino de losas entre pasto morado
        n=ruido(X_/13+30,Z*5+4);o=col(X_.shape,'#3a2462');o[n>.6]=K('#472c76');o[n<.3]=K('#30205a');u=(X_+10*np.sin(Z*2.4))/58;k=np.abs(u)<1;b=np.floor(Z*6);c_=np.floor((X_+b%2*17)/34);s=((X_+b%2*17)/34)%1;q=k&(s>.07)&(((Z*6)%1)>.12);o[k]=K('#2a1a48');o[q]=K('#7a6a9c');o[q&(((b*3+c_*5)%4)==1)]=K('#8a78ae');o[q&(((b*3+c_*5)%4)==2)]=K('#6c5c8e');return o
    f.piso(g,sombra=(.72,.82,.92));f.halo(42,86,46,16,'#ffb45a',.22)
    # caldero que hierve a sus pies y calabazas junto a los botones
    f.halo(18,84,18,16,'#8aff5a',.35);f(lambda l:(l.e(18,92,9,7,'#2a1c3c'),l.e(15,90,4,4,'#4a3664'),l.e(18,86,10,3,'#3a2850'),l.e(18,85.6,8,2,'#7aea4a'),[l.e(18+q+on(2,q),84-abs(on(1,q*2))*2,1.5,1.5,'#c8ff8a') for q in(-4,0,4)],l.r(11,98,13,100,'#2a1c3c'),l.r(23,98,25,100,'#2a1c3c')),som=(1,1,.7))
    for i in range(4):
        t=(_U.u*2+i/4)%1;x=18+5*sin(t*6+i*2);y=82-t*22
        if t<.85:f(lambda l:l.e(x,y,2.2*(1-t)+.6,2.2*(1-t)+.6,'#a8ff7a' if t<.5 else '#5ab83a'),o=None)
    f.halo(158,94,36,24,'#ffa03a',.45);f(lapida,140,96,13,20,som=(1,1,.7));f(calabaza,161,102,12.5,.3,som=(2,1,.7));f(calabaza,145,104,6.6,1.8,som=(1,1,.7));f(calabaza,175,105,5.4,3.,som=(1,1,.7))
    l=C();telarana(l,0,0,34,.06,1.5);telarana(l,179,0,24,1.62,3.1);f.pon(l,None)
    y=26+on(1)*4;f(lambda l:(l.r(166,0,166,y-3,'#d8ccf0'),l.e(166.5,y,3.4,3,'#1a0c2a'),[l.ln([(166.5+s*2,y+q),(166.5+s*6,y-2+q*2+on(3,q)*.8)],'#1a0c2a') for s in(-1,1) for q in(-1,0,1)],l.px(165,y,'#8aff5a'),l.px(168,y,'#8aff5a')),o=None)
    def bor(l,x,y,d,i):
        if i%3==0:calabaza(l,x,y+4,5,cara=1,luz=0)
        elif i%3==1:l.p([(x-3,y-2),(x+3,y-2),(x,y+4)],'#fff8e0');l.r(x-3,y-3,x+3,y-1,'#ff9a32');l.r(x-3,y-4,x+3,y-4,'#ffd84a')
        else:murcielago(l,x,y,.8,'#4a2a7a')
    u,_U.u=_U.u,0.;orilla(f,bor,y0=114,paso=19);_U.u=u;return f

# ---------- Bridget "Rosa escarlata"
def rosita(l,x,y,r,c=('#7a0c24','#c81e3c','#f0486a','#ff9aac'),h=1):
    if h:l.p([(x-r*1.7,y+r*.2),(x-r*.6,y-r*.5),(x-r*.4,y+r*.9)],'#3f8a4a');l.p([(x+r*1.7,y+r*.2),(x+r*.6,y-r*.5),(x+r*.4,y+r*.9)],'#2c6a38')
    if r>=7:   # grande: petalos por capas
        for n,d,q,a0 in((5,.58,.50,.3),(4,.34,.42,.9),(3,.14,.3,.2)):
            for i in range(n):a=a0+i*2*pi/n;px,py=x+cos(a)*d*r,y+sin(a)*d*r;l.e(px,py,q*r,q*r,c[0]);l.e(px-.5,py-.6,q*r-1,q*r-1,c[1] if d>.5 else c[2]);l.ln([(px-q*r*.5,py-q*r*.55),(px+q*r*.2,py-q*r*.7)],c[3] if d<.5 else c[2])
        l.e(x,y,1.6,1.5,c[0]);l.px(round(x),round(y-1),c[3]);return
    l.e(x,y,r,r*.95,c[0]);l.e(x-r*.08,y-r*.12,r*.84,r*.8,c[1])
    if r>=3:l.e(x-r*.1,y-r*.2,r*.58,r*.52,c[2]);l.e(x-r*.05,y-r*.12,r*.34,r*.3,c[0]);l.px(round(x-r*.3),round(y-r*.45),c[3]);l.px(round(x-r*.3)+1,round(y-r*.45),c[3]);l.px(round(x),round(y-r*.15),c[2])
    else:l.px(round(x),round(y-1),c[3])
def guia(l,L,ros,c='#2f7a44'):   # guia de rosal con hojas y rosas
    l.ln(L,'#1c4a2c',2);l.ln([(x-.4,y-.6) for x,y in L],c)
    for i,((x0,y0),(x1,y1)) in enumerate(zip(L,L[1:])):x,y=(x0+x1)/2,(y0+y1)/2;s=1 if i%2 else -1;l.p([(x,y),(x+s*4,y-3),(x+s*5,y+1),(x+s*1,y+2)],'#4aa05a' if i%2 else '#3a8a4a')
    for x,y,r in ros:rosita(l,x,y,r)
@ficha('brigid_rosa')
def _():   # su mismo salon, vestido de gala: vitral de rosa, cortinas carmesi y rosales
    f=F(21,68,(44,10,26));f.pared('#7a1c34','rayas','#701830',w=14);f.r(0,0,W,4,'#ffd45a');f.r(0,5,W,5,'#a86a1c')
    def vit(l):
        l.r(12,30,72,66,'#e8b04a');l.e(42,34,30,30,'#e8b04a',(0,34));l.r(16,32,68,62,'#4a2a6a');l.e(42,34,26,26,'#4a2a6a',(0,34))
    f(vit);f.halo(42,36,30,30,'#b06ac0',.6,62)
    l=C()   # vitral
    for i in range(12):
        a=i*pi/6+.13;l.p([(42+cos(a-.24)*17,36+sin(a-.24)*17),(42+cos(a-.2)*26,36+sin(a-.2)*26),(42+cos(a+.2)*26,36+sin(a+.2)*26),(42+cos(a+.24)*17,36+sin(a+.24)*17)],('#8a5ab8','#6a3f96')[i%2])
    for n,d,r,c in((6,10.4,6.6,'#c8203e'),(5,6.4,5,'#e8466a'),(3,2.8,3.4,'#ff8aa0')):
        for i in range(n):a=i*2*pi/n+d;l.e(42+cos(a)*d,36+sin(a)*d,r,r,'#5a0a1c');l.e(42+cos(a)*d,36+sin(a)*d,r-.9,r-.9,c)
    l.e(42,36,2,2,'#7a0c24');f.pon(l,None)
    l=C();l.r(16,31,16,62,'#a86a1c');l.r(68,31,68,62,'#a86a1c');l.r(12,63,72,66,'#ffd45a');f.pon(l,None)
    [f(columna,x,70,62,9,'#f4e2d0') for x in(2,86)];f(columna,178,70,62,9,'#f4e2d0')
    em=lambda l,x,y:rosita(l,x,y+3,4.6)
    f(lambda l:(estandarte(l,110,8,18,38,'#241a2e',em,'#ffc83a'),estandarte(l,154,8,18,38,'#241a2e',em,'#ffc83a')))
    f(lambda l:guia(l,[(86,66),(83,56),(89,46),(84,36),(89,26),(85,14)],[(84,54,3),(89,40,3.6),(84,24,3)]),o=None)
    f(lambda l:guia(l,[(178,66),(174,54),(179,42),(174,30),(178,16)],[(175,52,3),(178,36,3.6),(174,22,3)]),o=None)
    f(lambda l:guia(l,[(1,66),(5,54),(0,42),(5,30),(1,16)],[(4,52,3),(1,36,3.4),(4,22,3)]),o=None)
    f.zoclo('#ffd45a',3);f.piso(ajedrez('#8a2440','#e8c8b4',26,5,'#5a1228'));f.haz(42,18,60,60,68,170,'#e0a0ff',.2);f.halo(150,92,34,24,'#ffc87a',.4)
    # pedestal con sus dos floretes cruzados sobre una rosa
    f(lambda l:(l.r(134,100,168,106,'#f4e2d0'),l.r(134,100,168,100,'#fffaf0'),l.r(131,105,171,108,'#c8a890'),l.r(139,92,163,100,'#241a2e'),l.r(139,92,163,92,'#ffc83a'),l.r(139,99,163,99,'#ffc83a')),som=(2,1,.75))
    f(lambda l:(l.ln([(132,72),(168,90)],'#ffe0e6',2),l.ln([(168,72),(132,90)],'#ffe0e6',2),l.e(135,88,4,3.4,'#ffc83a'),l.e(165,88,4,3.4,'#ffc83a'),l.ln([(131,91),(127,94)],'#241a2e',2),l.ln([(169,91),(173,94)],'#241a2e',2)));f(lambda l:rosita(l,150,81,9))
    f(lambda l:(l.r(11,82,12,104,'#ffc83a'),l.r(7,104,16,105,'#ffc83a'),l.r(5,82,18,83,'#ffc83a'),[vela(l,x,82,5,'#ffe4ea') for x in(6,11,17)]),som=(1,1,.75));f.halo(11,76,14,12,'#ffe9a8',.4)
    # petalos en el piso y cayendo
    f(lambda l:[(l.p([(x-2,y),(x,y-1.4),(x+2,y),(x,y+1)],c),l.px(x,y-1,'#ff9aac')) for x,y,c in((26,98,'#c81e3c'),(38,104,'#e0304c'),(60,92,'#c81e3c'),(76,101,'#e0304c'),(118,96,'#c81e3c'),(126,106,'#e0304c'))],o=None)
    for i in range(9):
        t=(_U.u+i/9)%1;x=(i*47+13)%176+6*sin(2*pi*t+i);y=-4+t*112;a=on(2,i*1.9);f(lambda l:l.p([(x-2.2,y+a*.8),(x,y-1.6),(x+2.2,y-a*.8),(x,y+1.4)],('#ff6a84','#e0304c','#ffa8b8')[i%3]),o=None)
    def g(l,x,y,d,i):
        if i%2:l.p([(x,y-8),(x+4,y),(x,y+8),(x-4,y)],'#ffc83a');l.p([(x,y-5),(x+2,y),(x,y+5),(x-2,y)],'#241a2e')
        else:rosita(l,x,y,5)
    u,_U.u=_U.u,0.;orilla(f,g,y0=114,paso=20,des=0);_U.u=u;return f

# ---------- Mary "Eclipse"
def eclip(f,x,y,r,g=0.,cor=('#5a1058','#b01e80','#ff4aa0','#ffb45a','#fff0b8')):   # sol negro con corona que late (bucle exacto)
    f.halo(x,y,r*2.1,r*1.9,'#d0309a',.55);l=C()
    for i in range(16):
        a=i*pi/8+.1;L=r*(1.62+.26*on(1 if i%2 else 2,i*1.9)) if i%2 else r*(1.36+.14*on(2,i*2.3));l.p([(x+cos(a)*L,y+sin(a)*L),(x+cos(a+.13)*r,y+sin(a+.13)*r),(x+cos(a-.13)*r,y+sin(a-.13)*r)],cor[2] if i%2 else cor[3])
    for k,c in((1.24,cor[1]),(1.15,cor[2]),(1.08,cor[3])):
        l.p([(x+cos(a*pi/24)*r*(k+.05*on(1,a*.8)+.03*on(2,a*1.7)),y+sin(a*pi/24)*r*(k+.05*on(1,a*.8)+.03*on(2,a*1.7))) for a in range(48)],c)
    l.e(x,y,r*1.03,r*1.03,cor[4]);l.e(x,y,r-.4,r-.4,'#0c0416');l.e(x+r*.12,y+r*.12,r*.84,r*.84,'#160826');[l.e(x+a*r,y+b*r,q*r,q*r,'#22103a') for a,b,q in((-.3,.3,.16),(.36,-.1,.12),(.1,.5,.1),(-.1,-.4,.1))];f.pon(l,None)
    if on(1)>-.2:f(brillo,x+r*.72,y-r*.72,3,'#fff6d0',o=None)
@ficha('mary_eclipse')
def _():   # su mismo cielo, en el momento en que la luna tapa al sol: atrio de un templo entre nubes
    f=F(67,66,(20,8,34));f.cielo(['#0c0420','#1e0a3a','#3c1258','#7a1c6c','#d03a74','#ff8a5a'],0,66);f.estrellas(60,44,('#ffe8f4','#d8a8ff','#ffd48a'),cruz=8)
    f.rayos(42,36,16,'#ff6ab0',.22,y1=66,r0=26,giro=_U.u*2*pi/16)
    for x,y,s,c in((104,12,1.2,'#4a1c66'),(166,30,1.1,'#5a2274'),(4,14,1,'#4a1c66'),(76,28,.7,'#5a2274')):nube(f,x+on(1,x*.07)*2,y,s,c,None,.8)
    eclip(f,42,36,22)
    # islas rotas que flotan
    def ist(x,y,w):return lambda l:(l.p([(x-w,y),(x+w,y),(x+w*.5,y+w*.7),(x,y+w*1.1),(x-w*.6,y+w*.6)],'#3a2256'),l.p([(x,y),(x+w,y),(x+w*.5,y+w*.7),(x,y+w*1.1)],'#2a1642'),l.r(x-w,y-1,x+w,y,'#8a5ab0'),l.r(x-2,y-8,x+1,y-1,'#cbb4e6'),l.r(x-3,y-9,x+2,y-8,'#e8d8fa'))
    f(ist(112,34,9),mov=flota(2,.3));f(ist(160,18,6),mov=flota(2,2.1))
    for i,(x,y,s,c) in enumerate(((-4,60,1.8,'#5a2070'),(50,62,1.7,'#8a2c80'),(106,60,1.8,'#5a2070'),(166,62,1.8,'#8a2c80'))):nube(f,x+on(1,i*1.3)*2.4,y,s,c,None,.8)
    # columnas del atrio, una rota
    [f(columna,x,72,64,9,'#cbb4e6') for x in(3,)];f(columna,88,72,64,9,'#cbb4e6');f(columna,176,72,64,9,'#cbb4e6');f(columna,132,72,26,9,'#b8a0d8',1)
    f(lambda l:(l.r(0,3,W,8,'#e8d8fa'),l.r(0,8,W,9,'#8a6ab0'),l.r(0,0,W,3,'#b8a0d8'),[l.r(x,4,x+2,6,'#ffc04a') for x in range(4,W,10)]))
    f.zoclo('#ffc04a',2);f.piso(losas('#4a2c6e','#a8449a',36,4,.10),sombra=(.72,.82,.92));f.halo(42,88,46,18,'#ff5ab0',.40)
    # altar con el orbe del eclipse entre dos alas negras
    f.halo(152,86,34,26,'#ff4aa8',.45);f(lambda l:(l.r(136,99,168,106,'#cbb4e6'),l.r(136,99,168,99,'#f4eaff'),l.r(133,105,171,108,'#8a6ab0'),l.r(142,93,162,99,'#2a1642'),l.r(142,93,162,93,'#ffc04a')),som=(2,1,.75))
    def ala(d):
        def g(l):
            for i in range(6):a=-1.15+i*.36;L=17-i*1.7;x0,y0=152+d*5,88;l.p([(x0,y0-1),(x0+d*cos(a)*L*.6,y0+sin(a)*L*.6-2.2),(x0+d*cos(a)*L,y0+sin(a)*L),(x0+d*cos(a)*L*.6,y0+sin(a)*L*.6+1.8)],('#4a2468','#341a50')[i%2])
            l.ln([(152+d*5,87),(152+d*12,74)],'#ff6ab8')
        return g
    f(ala(-1));f(ala(1));y=84+1.6*on(1);f(lambda l:(l.e(152,y,8.6,8.6,'#b01e80'),l.e(152,y,7.6,7.6,'#ffb45a'),l.e(152,y,6.4,6.4,'#0c0416'),l.px(148,round(y-4),'#fff0b8'),l.px(149,round(y-5),'#fff0b8')))
    for i in range(3):a=2*pi*(_U.u+i/3);f(lambda l:l.e(152+cos(a)*13,y+sin(a)*4,1.4,1.4,'#fff0b8'),o=None)
    # candelabro de llama magenta
    f(lambda l:(l.r(11,84,12,104,'#ffc04a'),l.r(7,104,16,105,'#ffc04a'),l.r(6,83,17,84,'#ffc04a'),[(l.r(x-1,78,x+1,83,'#f4eaff'),l.e(x,75+(on(4,x)>0),1.6,2.6,'#ff4aa8'),l.px(x,76,'#ffe0f0')) for x in(7,12,16)]),som=(1,1,.75));f.halo(12,76,15,12,'#ff6ab8',.4)
    # plumas negras que caen
    for i in range(8):
        t=(_U.u+i/8)%1;x=(i*53+21)%176+7*sin(2*pi*t+i);y_=-6+t*118;a=.5+.9*on(1,i*1.7);f(lambda l:(l.p([(x-cos(a)*6,y_-sin(a)*6),(x-sin(a)*2,y_+cos(a)*2),(x+cos(a)*5,y_+sin(a)*5),(x+sin(a)*2,y_-cos(a)*2)],'#2a1642'),l.ln([(x-cos(a)*6,y_-sin(a)*6),(x+cos(a)*6,y_+sin(a)*6)],'#c04aa8')),o=None)
    def g(l,x,y,d,i):
        if i%2:l.p([(x,y-8),(x+3.4,y-2),(x+2,y+5),(x,y+8),(x-2,y+5),(x-3.4,y-2)],'#4a2468');l.r(x,y-7,x,y+8,'#ff6ab8')
        else:l.e(x,y,5.4,5.4,'#b01e80');l.e(x,y,4.6,4.6,'#ffb45a');l.e(x,y,3.6,3.6,'#0c0416');l.px(round(x-2),round(y-2),'#fff0b8')
    u,_U.u=_U.u,0.;orilla(f,g,y0=114,paso=20,des=0);_U.u=u;return f

# ================= Navidad (una por Limited; usan las piezas de abajo)
LZ=('#ff5a5a','#ffd23f','#5fd8ff','#7dff8a','#ff8ad0')
def pinol(l,x,y,h,C=('#3fae5c','#2a8a48','#1a6438'),nv=1,lz=0,est=0):   # pino de pisos con nieve; lz=1 trae luces que parpadean
    N=max(3,round(h/14));m=h*.37;R=random.Random(int(x*7+h));l.r(x-1.5,y-3,x+1.5,y+1,'#5a3420');P=[]
    for k in range(N):
        y0=y-h+k*(h/N)*.86;hh=h/N*1.45;w0=m*k/N*.52;w1=m*(k+1)/N
        for i in range(int(hh)):
            u=i/hh;w=w0+(w1-w0)*u-(0 if i%3==0 else .6);Y=y0+i
            if Y>y-2:break
            l.r(x-w,Y,x+w,Y,C[1]);l.r(x-w,Y,x-w*.25,Y,C[0]);l.r(x+w*.35,Y,x+w,Y,C[2])
            if nv and u>.8:[l.px(round(x+q),round(Y),'#fff' if q<w*.3 else '#cfe4f6') for q in range(-int(w),int(w)+1) if R.random()>.32]
            if nv and k==0 and u<.45:l.r(x-w,Y,x,Y,'#fff')
        if lz:P+=[(x+(q/(k+2)*2-1)*w1*.84,y0+hh*.6+(1-(q/(k+2)*2-1)**2)*3) for q in range(k+3)]
    for i,(a,b) in enumerate(P):
        o=on(1 if i%2 else 2,i*2.1)>-.3;c=LZ[i%5];a=round(a);b=round(b)
        if o:l.r(a,b,a+1,b+1,c);l.px(a,b,'#fff')
        else:l.r(a,b,a+1,b+1,'#1f4a30')
    if est:estrella(l,x,y-h-3,est,'#ffd23f');l.px(round(x),round(y-h-3),'#fff')
def regal(l,x,y,w,h,c,li='#ffd23f'):l.caja(x-w/2,y-h+1,w,h,c);l.r(x+w*.2,y-h+2,x+w/2-1,y,dk(c,.78));l.r(x-w/2-1,y-h,x+w/2,y-h+2,lt(c,.25));l.r(x-1,y-h,x+.4,y,li);l.e(x-2.6,y-h-1.6,2.2,1.6,li);l.e(x+2.2,y-h-1.6,2.2,1.6,li);l.px(round(x),round(y-h-1),'#fff')
def baston(l,x,y,h,d=1,c='#e8384a',w=1.3):
    P=[(x,y-i) for i in range(int(h))]+[(x+d*(4.4+cos(pi*(1-i/9))*4.4),y-h-sin(pi*(1-i/9))*4.4) for i in range(10)]+[(x+d*8.8,y-h+i) for i in(1,2,3)]
    for i,(a,b) in enumerate(P):l.r(a-w,b,a+w,b,c if (i//3)%2 else '#fff')
def mono(l,x,y,s=1.,c='#e8384a'):l.p([(x,y),(x-5*s,y-3*s),(x-5*s,y+3*s)],c);l.p([(x,y),(x+5*s,y-3*s),(x+5*s,y+3*s)],c);l.p([(x,y),(x-3*s,y+6*s),(x-1*s,y+6*s)],dk(c,.8));l.p([(x,y),(x+3*s,y+6*s),(x+1*s,y+6*s)],dk(c,.8));l.r(x-1*s,y-1*s,x+1*s,y+1*s,lt(c,.4))
def guirn(f,x0,y0,x1,y1,ca=8,n=8,sd=0):   # guirnalda de pino con foquitos
    Q=[(x0+(x1-x0)*u,y0+(y1-y0)*u+ca*4*u*(1-u)) for u in np.linspace(0,1,n*5)]
    def g(l):
        for i,(x,y) in enumerate(Q):l.r(x-1,y-1,x+1,y+1,('#2f8a4a','#1f6b3c')[i%2]);l.px(round(x+(i%3)-1),round(y+2),'#3fae5c')
    f(g)
    for i,(x,y) in enumerate(Q[2::5]):
        c=LZ[(i+sd)%5];o=on(2,i*2.1+sd)>-.3
        if o:f.halo(x,y+2,5,5,c,.35)
        f(lambda l:(l.e(x,y+2.4,1.5,1.7,c if o else dk(c,.4)),l.px(round(x-.5),round(y+1.6),'#fff') if o else None),o=None)
def bola(l,x,y,r,c,d=0):
    l.r(x-1,y-r-2,x+1,y-r,'#ffd23f');l.e(x,y,r,r,dk(c,.72));l.e(x-r*.12,y-r*.12,r*.86,r*.86,c)
    if d==1:l.r(x-r*.9,y-.5,x+r*.9,y+.6,'#fff')
    if d==2:[l.px(round(x+q*r),round(y+(.2 if i%2 else -.15)*r),'#ffe27a') for i,q in enumerate((-.7,-.35,0,.35,.7))]
    l.e(x-r*.35,y-r*.4,max(.8,r*.25),max(.8,r*.2),'#fff')
def nievep(f,c='#e8f2ff',s='#bcd2f0'):   # piso de nieve
    f.piso(suelo(c,((.93,.05),(1.04,.05)),None,7));R=random.Random(4)
    for i in range(46):y=f.hy+4+R.random()*(H-f.hy-6);x=R.random()*W;f.r(x,y,x+R.randint(3,10),y,s if i%3 else '#ffffff')
def copoo(l,x,y,r,c='#fff'):
    for i in range(3):a=i*pi/3+pi/6;l.ln([(x-cos(a)*r,y-sin(a)*r),(x+cos(a)*r,y+sin(a)*r)],c)
    if r>3:[l.px(round(x+cos(i*pi/3+pi/6+q)*r*.7),round(y+sin(i*pi/3+pi/6+q)*r*.7),c) for i in range(6) for q in(-.34,.34)]
def rena(l,x,y,d=1,s=1.,c='#b0713f',paso_=None,nr=1):   # renito chibi de perfil
    k=dk(c,.72);q=0 if paso_ is None else paso_
    for i,a in enumerate((-6,-3.6,2.4,4.8)):l.r(x+d*(a+(q if i%2 else -q))*s-.6*s,y-5*s,x+d*(a+(q if i%2 else -q))*s+.6*s,y,k)
    l.e(x,y-7.6*s,8*s,4*s,c);l.e(x-d*8*s,y-10*s,1.7*s,1.5*s,'#f4e2c4');l.e(x,y-5.6*s,5.4*s,1.8*s,lt(c,.35));l.p([(x+d*4*s,y-9*s),(x+d*6*s,y-16*s),(x+d*10*s,y-14*s),(x+d*8*s,y-6*s)],c);l.e(x+d*9*s,y-16*s,4*s,3.4*s,c);l.e(x+d*12*s,y-14.8*s,2.4*s,1.9*s,lt(c,.3))
    l.e(x+d*13.8*s,y-15.6*s,1.4*s,1.3*s,'#ff3b3b' if nr else '#3a2418');l.px(round(x+d*9.6*s),round(y-16.6*s),OUT);l.px(round(x+d*9.6*s),round(y-15.8*s),OUT)
    for a in(-1.4,1.6):l.ln([(x+d*(7.6+a)*s,y-19*s),(x+d*(6.6+a*2)*s,y-25*s)],'#e0b070');l.ln([(x+d*(7.2+a*1.4)*s,y-22*s),(x+d*(4.8+a*2.6)*s,y-24*s)],'#e0b070')
    l.ln([(x+d*4.4*s,y-9.6*s),(x+d*9*s,y-8.4*s)],'#e8384a',2);l.e(x+d*8*s,y-6.6*s,1.3*s,1.3*s,'#ffd23f')
def soldadi(l,x,y,s=1.):   # cascanueces de frente
    z=lambda a,b,c_,d_,k:l.r(x+a*s,y+b*s,x+c_*s,y+d_*s,k)
    z(-4,-3,-.6,0,'#17110a');z(.6,-3,4,0,'#17110a');z(-4,-9,-.6,-3,'#fff');z(.6,-9,4,-3,'#dfe4f4');z(-5,-19,5,-9,'#d82a3c');z(2,-19,5,-9,'#a81a2c');[z(-3,-17.6+i*2.8,3,-16.8+i*2.8,'#ffd23f') for i in range(3)];z(-5,-10,5,-9,'#ffd23f');z(-7,-19,-5.2,-10,'#d82a3c');z(5.2,-19,7,-10,'#a81a2c');z(-7.4,-20,-4,-18.6,'#ffd23f');z(4,-20,7.4,-18.6,'#ffd23f')
    z(-4.4,-28,4.4,-20,'#ffd8bc');z(-4.4,-22,4.4,-19.4,'#fff');z(-2.4,-23.4,2.4,-22.4,'#17110a');z(-2.6,-26.4,-1.6,-24.6,'#17110a');z(1.6,-26.4,2.6,-24.6,'#17110a');z(-4,-24.4,-2.6,-23.6,'#ff9a9a');z(2.6,-24.4,4,-23.6,'#ff9a9a');z(-5.4,-29,5.4,-27.6,'#17110a');z(-4.6,-39,4.6,-29,'#22387e');z(1.8,-39,4.6,-29,'#182860');z(-4.6,-39,4.6,-37.6,'#ffd23f');z(-1.2,-35.6,1.2,-32.6,'#ffd23f');z(-1.2,-43,1.2,-39,'#e8384a')
def menta(l,x,y,r,g=0.,c='#e8384a'):
    l.e(x,y,r,r,'#fff')
    for i in range(6):
        a=i*pi/3+g;l.p([(x,y)]+[(x+cos(a+q*.05+k*.5)*r*k,y+sin(a+q*.05+k*.5)*r*k) for q,k in((0,.5),(0,.98))]+[(x+cos(a+.5+.5+q)*r*.98,y+sin(a+.5+.5+q)*r*.98) for q in(0,)]+[(x+cos(a+.5+.25)*r*.5,y+sin(a+.5+.25)*r*.5)],c)
    l.aro(x,y,r,1,dk(c,.8));l.e(x-r*.4,y-r*.45,r*.18,r*.14,'#fff')
def orn(l,x,y,d,i):   # orilla: esferas, dulces y monos que bajan por los lados
    q=i%4
    if q==0:bola(l,x,y,5,'#e8384a',1)
    elif q==1:mono(l,x,y-2,1.15,'#2f9a54')
    elif q==2:bola(l,x,y,5,'#ffb02e',2)
    else:menta(l,x,y,5)
def fin(f,fn=orn):
    v=np.clip((38-np.arange(H))/10,0,1)[:,None]*np.clip((np.arange(W)-78)/8,0,1)[None];f.a=(f.a*(1-.42*v[...,None])).astype(np.uint8)   # sombra donde va el nombre, para que se lea
    u,_U.u=_U.u,0.;orilla(f,fn,y0=114,paso=20,des=0);_U.u=u;return f

@ficha('astra_navi')
def _():   # la plaza del pueblo la noche del 24: el pino gigante detras de ella
    f=F(31,68,(12,14,40));f.cielo(['#0a1038','#18206a','#3c3490','#7a4a9e','#c8709e','#ffb09a'],0,66);f.estrellas(50,40,('#fff','#c8d4ff','#ffe9b0'),cruz=6)
    f.halo(42,34,56,44,'#ffb87a',.5)
    for i,(x,w,h,c) in enumerate(((-6,20,26,'#5a3a7a'),(16,16,20,'#3a4a7a'),(66,20,24,'#6a3a5a'),(88,17,32,'#3a4a7a'),(107,21,24,'#7a4a4a'),(130,18,34,'#5a3a7a'),(150,20,25,'#6a3a5a'),(171,18,33,'#3a4a7a'))):
        def g(l):
            y=67;l.caja(x,y-h,w,h,c);l.p([(x-3,y-h),(x+w/2,y-h-w*.55),(x+w+2,y-h)],'#f2f7ff');l.p([(x+w*.55,y-h-w*.5),(x+w+2,y-h),(x+w*.55,y-h)],'#c4d4f4')
            for q in range(2):
                for e in range(int(h//11)):
                    if (i*7+q*3+e*5)%4:a=x+2+q*(w/2);b=y-h+3+e*11;pr=on(1,i*1.7+q+e*2)>-.85;l.r(a,b,a+w/2-5,b+5,'#ffcf5a' if pr else '#8a5a4a');l.r(a+(w/2-5)/2,b,a+(w/2-5)/2,b+5,'#a8622a');l.r(a-1,b+6,a+w/2-4,b+6,'#fff')
        f(g)
    f.r(0,66,W,H,'#dfe9ff');f(lambda l:pinol(l,42,72,66,nv=1,lz=1,est=5.4));f.halo(42,3,18,14,'#fff0a8',.4+.2*on(2))
    foquitos(f,46,3,112,14,7,9,LZ,'#1a1c40',1);foquitos(f,112,14,182,4,8,9,LZ,'#1a1c40',1)
    nievep(f)
    l=C();[l.aro(42,90,r,1,'#b4c6ee',r*.24) for r in(30,46,64)];f.pon(l,None)
    f(lambda l:farol(l,92,92,40,'#2a2e52','#ffe08a'),som=(2,1,.8));f.halo(92,56,15,14,'#ffe08a',.45)
    f(lambda l:(mono(l,92,69,.8),)[0])
    f(lambda l:(regal(l,136,104,20,17,'#e8384a'),regal(l,158,105,18,13,'#3a8ae8','#fff'),regal(l,146,88,15,11,'#3aa85a'),regal(l,160,92,11,9,'#ff8ac8','#fff')),som=(2,1,.8))
    f(lambda l:baston(l,119,105,24,-1),som=(1,1,.8));f(lambda l:baston(l,173,106,20,-1),som=(1,1,.8))
    f(lambda l:(regal(l,12,104,13,10,'#ffb02e','#fff'),regal(l,25,107,11,8,'#3aa85a')),som=(1,1,.8))
    return fin(f)

@ficha('mary_navi')
def _():   # el cielo de Mary desde la punta del pino mas alto: la estrella brilla detras de ella
    f=F(32,70,(16,24,60));f.cielo(['#081038','#10286c','#2454ac','#5a94dc','#a8ccf0','#ffe6c0'],0,72);f.estrellas(56,50,('#fff','#c8e0ff','#ffe9a8'),cruz=8)
    for k,c in enumerate(('#7dffc8','#ffd88a','#ff9ad0')):
        for x in range(W):y=round(18+k*11+6*sin(x*pi/60+k*1.7+2*pi*_U.u)+3*sin(x*pi/18+k-2*pi*_U.u));f.tinte(x,y,x+1,y+9,c,.20)
    f.rayos(42,36,16,'#fff0b0',.26,y1=70,r0=18,giro=_U.u*2*pi/16);f.halo(42,36,48,42,'#ffe9a0',.6)
    f(lambda l:(estrella(l,42,37,31+on(2)*.8,'#e8961e'),estrella(l,42,37,29,'#ffc83a'),estrella(l,42,37,21,'#ffe27a'),estrella(l,42,36,12,'#fffbe0')))
    for i,(x,y,s,c) in enumerate(((-2,62,1.7,'#dcebfc'),(88,60,1.6,'#dcebfc'),(130,64,1.9,'#eef6ff'),(172,60,1.7,'#dcebfc'),(104,68,1.5,'#fff'))):nube(f,x+on(1,i*1.3)*2,y,s,c,None,.9)
    f.r(0,70,W,H,'#cfe2fa');R=random.Random(5)
    for i in range(20):x=R.random()*W;y=74+R.random()*34;l=C();l.e(x,y,12,5,'#e4f0fd');l.e(x-2,y-2,8,3,'#ffffff');f.pon(l,None)
    # la punta del pino con sus luces
    def pn(l):
        for y in range(72,H):
            u=min(1,(y-72)/40);w=35+u*26+2.4*sin(y*1.35);l.r(42-w,y,42+w,y,'#1f7440');l.r(42-w,y,42-w*.2,y,'#2f9a54');l.r(42+w*.5,y,42+w,y,'#15542e')
        q=random.Random(3)
        for i in range(110):y=74+q.random()*40;w=32+(y-72)*.6;x=42+(q.random()*2-1)*w;l.r(x,y,x,y+2,('#5fc87a','#154d2c','#eaf6ff')[i%3])
        for x in range(7,78):l.r(x,70,x,72+2*abs(sin(x*.55))+(x*7%3)*.6,'#ffffff')
    f(pn);guirn(f,8,80,76,80,7,7);guirn(f,0,95,84,95,9,8,2)
    f(lambda l:(bola(l,14,97,5,'#e8384a',1),bola(l,69,99,5,'#3a8ae8',2)))
    # campanas con mono
    def cam(x,y,s,g):
        def h(l):
            l.r(x,-4,x,y-6*s,'#c89a3a');l.p([(x-2*s,y-7*s),(x+2*s,y-7*s),(x+4.4*s,y),(x+7*s,y+4.6*s),(x-7*s,y+4.6*s),(x-4.4*s,y)],'#ffc02e');l.p([(x+1*s,y-7*s),(x+2*s,y-7*s),(x+4.4*s,y),(x+7*s,y+4.6*s),(x+2*s,y+4.6*s)],'#d88a1a');l.r(x-7.4*s,y+4.6*s,x+7.4*s,y+6*s,'#ffe27a');l.e(x+on(2,g)*2,y+7.6*s,1.8*s,1.8*s,'#a86a10');l.ln([(x-2.4*s,y-4*s),(x-3.6*s,y+2*s)],'#fff6c8');mono(l,x,y-8*s,.9*s)
        return h
    f(cam(112,22,1.3,0),mov=mece(-2,2.4,0,30,1,1));f(cam(154,15,1.1,1.4),mov=mece(-2,2.4,1.4,26,1,1));guirn(f,88,-1,182,-1,8,9,1)
    # su altar: angelito de papel entre dos velas
    f(lambda l:(l.r(130,98,172,106,'#f4e8d0'),l.r(130,98,172,98,'#fff'),l.r(127,105,175,108,'#d8b878'),l.r(136,101,166,103,'#ffc83a')),som=(2,1,.8));f.halo(151,82,26,22,'#ffe9a0',.6)
    f(lambda l:([l.p([(151+d*3,82),(151+d*17,72+i*4+on(1)*.8),(151+d*14,78+i*4),(151+d*3,88)],('#fff','#e4f0ff','#cfe2fa')[i]) for d in(-1,1) for i in range(3)],l.p([(151,79),(143,97),(159,97)],'#fff'),l.p([(151,79),(155,97),(159,97)],'#d8e8fa'),l.r(145,94,157,95,'#ffc83a'),l.e(151,76,4.4,4.2,'#ffe0c8'),l.p([(147,75),(151,70),(155,75)],'#ffd86a'),l.aro(151,68.5,4.4,1.3,'#ffd23f',1.5)))
    f(lambda l:[vela(l,x,98,h,'#fff2d6') for x,h in((134,13),(168,13))]);[f.halo(x,81,8,8,'#ffd88a',.5) for x in(134,168)]
    return fin(f)

@ficha('lana_navi')
def _():   # el prado de Lana nevado: sus renos cruzan bajo la aurora y brincan la cerca de dulce
    f=F(33,54,(12,20,48));f.cielo(['#060c2c','#0c2050','#164274','#2a6a94','#58a0b4'],0,56);f.estrellas(56,40,('#fff','#a8d0ff','#ffe9a8'),cruz=5)
    for k,c in enumerate(('#5affb4','#7ad8ff','#c88aff')):
        for x in range(W):y=round(12+k*9+6*sin(x*pi/45+k*1.9+2*pi*_U.u)+2.4*sin(x*pi/15-4*pi*_U.u+k));h=round(10+3*sin(x*pi/30+2*pi*_U.u*2+k*2));f.tinte(x,y,x+1,y+h,c,.26);f.tinte(x,y+h,x+1,y+h+1,'#e0fff4',.5)
    f.halo(42,22,32,28,'#fff0c0',.5);luna(f,42,22,14,'#fff4cc',1,0)
    for i in range(17):x=i*11.5+(i*37%7);f(lambda l:pinol(l,x,57,18+(i*53)%13,('#1f6470','#184c5c','#123a4a'),i%2))
    # establo con su luz
    def est(l):
        x=134;y=62;l.caja(x-22,y-24,44,25,'#b8323a');[l.r(x-22+i*4,y-23,x-22+i*4,y,'#8a1e2a') for i in range(11)];l.p([(x-26,y-24),(x,y-42),(x+26,y-24)],'#f4faff');l.p([(x,y-42),(x+26,y-24),(x+4,y-24)],'#c4d8f4');l.r(x-8,y-18,x+8,y,'#ffcf5a');l.r(x-8,y-6,x+8,y,'#e8a83a');l.r(x-10,y-20,x+10,y-18,'#fff');l.r(x-10,y-18,x-9,y,'#fff');l.r(x+9,y-18,x+10,y,'#fff');l.r(x-3,y-34,x+3,y-29,'#ffcf5a');l.r(x,y-34,x,y-29,'#7a2a1a');[l.r(x-7+i*3,y-6+(i%2),x-5+i*3,y-5+(i%2),'#fff0a8') for i in range(5)]
        l.aro(x,y-24,3.4,1.8,'#2f9a54');l.px(x,y-21,'#e8384a')
    f(est);f.halo(134,56,24,14,'#ffcf5a',.35);f(lambda l:rena(l,133,61,1,.62,'#c08450'),mov=respira(52,0,1))
    f.r(0,56,W,H,'#e0ecfc');nievep(f,'#e8f2ff','#b4cef0')
    f(lambda l:([baston(l,x,72,11,1,w=1.) for x in(96,112,160,176)],l.r(98,64,182,65,'#f4e2c4'),l.r(98,69,182,70,'#f4e2c4')))
    # la manada: tres cruzan bajo sus pies y brincan el tronco nevado
    X=46;Y=97;f(lambda l:(l.r(X-8,Y-6,X+7,Y,'#8a5630'),l.r(X-8,Y-6,X+7,Y-5,'#fff'),l.e(X+7,Y-3,2,3,'#e8bc84'),l.px(X+7,Y-3,'#a8703e')),som=(1,1,.85))
    for i,c in enumerate(('#b0713f','#c88a54','#96582e')):
        u=(_U.u+i/3)%1;x=-22+u*222;d=(x-X)/24;sal=abs(d)<1;y=Y+2-(round(15*(1-d*d)) if sal else (round(x/4)%2))
        if x<108 or x>176:
            if sal:f.oscuro(max(0,round(x)-9),Y+1,max(0,round(x)+10),Y+3,.88)
            f(lambda l:rena(l,x,y,1,.86,c,1.2 if round(x/4)%2 else -.8,1))
            if on(2,i)>0:f.halo(x+12,y-13.4,5,5,'#ff4a4a',.5)
    # comedero y termo de chocolate
    f(lambda l:(l.p([(134,96),(170,96),(163,107),(141,107)],'#9a5a30'),l.p([(134,96),(170,96),(169,99),(135,99)],'#c08048'),[l.r(136+i*3,92+(i%2),137+i*3,96,('#ffe27a','#e8b84a')[i%2]) for i in range(11)]),som=(2,1,.85))
    f(lambda l:(l.r(118,96,127,106,'#e8384a'),l.r(118,96,120,106,'#ff7a84'),l.r(128,98,130,103,'#e8384a'),l.r(118,95,127,97,'#5a2c18'),l.r(119,94,122,95,'#fff'),l.r(123,94,126,95,'#ffe0ec')),som=(1,1,.85))
    for q in range(3):
        u=(_U.u*2+q/3)%1;f.halo(122+2*sin(u*7+q),92-u*13,3.4,3,'#fff',.6*(1-u))
    return fin(f)

@ficha('brisa_navi')
def _():   # su mismo cielo, de noche: el trineo cruza la luna sobre los techos
    f=F(34,70,(16,14,44));f.cielo(['#0a0c30','#1a1c5c','#38308a','#6a4aa0','#c078a8'],0,70);f.estrellas(64,56,('#fff','#c8c8ff','#ffe9a8'),cruz=6)
    f.halo(42,34,50,46,'#ffe9c0',.55);luna(f,42,34,27,'#fff6d4',1,0)
    for i,(x,y,s,c) in enumerate(((104,14,1.1,'#5a4a9c'),(160,34,1,'#6a56a8'),(74,56,1.3,'#7a62b0'),(4,54,1.2,'#7a62b0'))):nube(f,x+on(1,i*1.7)*2,y,s,c,None,.8)
    # trineo: da la vuelta completa (bucle exacto)
    u=_U.u;x=-46+u*276;y=24-9*sin(u*pi)+1.4*on(3)
    if x<250:
        for k in range(22):
            q=x-24-k*2.6
            if -4<q<184:l=C();l.px(round(q),round(y+4+2*sin(k*.6+6*pi*u)),'#ffe27a' if k%3 else '#fff');l.px(round(q),round(y+6+3*sin(k*.9+4*pi*u)),'#ffb02e') if k%2 else None;f.pon(l,None)
        def tri(l):
            l.p([(x-24,y-7),(x-20,y-1),(x-5,y-1),(x-3,y-5),(x-1,y-5),(x-4,y+4),(x-21,y+4)],'#e02c40');l.r(x-20,y+2,x-5,y+4,'#a81a2c');l.r(x-23,y+6,x-1,y+7,'#ffc83a');l.r(x-18,y+4,x-17,y+6,'#ffc83a');l.r(x-7,y+4,x-6,y+6,'#ffc83a');l.e(x-15,y-6,5.4,5.4,'#a8703e');l.r(x-17,y-14,x-13,y-10,'#3a8ae8');l.r(x-12,y-10,x-8,y-4,'#3aa85a');l.r(x-15,y-14,x-15,y-10,'#ffd23f')
            for k in range(2):rena(l,x+13+k*21,y+5-k*2,1,.72,'#a8683a',1.6*on(4,k*1.6),k)
            l.ln([(x-2,y-2),(x+13,y-2),(x+34,y-4)],'#c8862a')
        f(tri);f.halo(x+44,y-8,6,6,'#ff4a4a',.5)
    def casa(x,w,h,c,s):
        def g(l):
            y=72;l.caja(x,y-h,w,h,c);l.p([(x-4,y-h),(x+w/2,y-h-w*.5),(x+w+3,y-h)],'#f2f6ff');l.p([(x+w*.52,y-h-w*.46),(x+w+3,y-h),(x+w*.6,y-h)],'#c0ccf0');l.r(x+w*.68,y-h-w*.42,x+w*.68+5,y-h-w*.1,'#a04a3a');l.r(x+w*.68-1,y-h-w*.42-2,x+w*.68+6,y-h-w*.42,'#fff')
            for q in range(int(w//9)):
                for e in range(max(1,int(h//10))):
                    a=x+3+q*9;b=y-h+3+e*10;p=(q*3+e*5+s)%4;l.r(a,b,a+4,b+5,'#ffcf5a' if p else '#241e4a');l.r(a+2,b,a+2,b+5,'#a8622a') if p else None;l.r(a-1,b+6,a+5,b+6,'#fff')
        f(g)
        for q in range(3):
            v=(_U.u*2+q/3+s*.2)%1;f.halo(x+w*.68+2.5+v*6+2*sin(v*6),72-h-w*.42-4-v*16,3+v*3,2.6+v*2,'#e8e4ff',.5*(1-v))
    casa(86,28,14,'#5a3a6a',1);casa(120,24,22,'#3a4a84',2);casa(150,32,15,'#4a3a7a',3);casa(-12,28,14,'#4a3a7a',4)
    f.r(0,70,W,H,'#e0e8ff');f(lambda l:[l.r(x,69-abs(sin(x*.31))*2.2,x,73,'#fff') for x in range(W)],o=None);nievep(f,'#e2eaff','#b4c2ee')
    # pista de aterrizaje con luces que corren
    for d in(-1,1):
        for i in range(5):
            u_=i/4;a=42+d*(22+u_*17);b=76+u_*27;o=(int(_U.u*24)%6)==i;c='#ff5a5a' if d<0 else '#5fff8a'
            if o:f.halo(a,b,9,8,c,.7)
            f(lambda l:(l.e(a,b,1.8,1.6,'#fff' if o else c)))
    def saco(l):
        l.e(126,97,17,10,'#9a6a34');l.e(125,94,16,12,'#b8863e');l.e(121,91,9,8,'#d2a45c');l.r(110,103,142,106,'#9a6a34');l.p([(116,84),(136,84),(131,80),(121,80)],'#b8863e');l.p([(121,81),(115,74),(122,76),(126,73),(131,76),(137,74),(131,81)],'#d2a45c');l.r(119,80,133,82,'#e8384a');l.e(126,81,2.6,2.2,'#ffc83a')
        l.ln([(131,88),(136,97)],'#8a5a2a');l.ln([(117,95),(121,102)],'#9a6a34');l.r(122,93,130,100,'#2f9a54');copoo(l,126,96.5,3.2)
    f(saco,som=(2,1,.85))
    f(lambda l:(regal(l,164,106,17,14,'#3aa85a'),regal(l,163,91,12,10,'#ff8ac8','#fff'),regal(l,148,107,12,9,'#e8384a')),som=(2,1,.85));f(lambda l:regal(l,12,106,12,10,'#ffb02e','#fff'),som=(1,1,.85))
    return fin(f)

@ficha('garra_navi')
def _():   # el bosque de Freya en invierno: fogata, troncos y su hacha de hielo clavada
    f=F(35,66,(18,26,44));f.cielo(['#2c4a86','#4a74ac','#88a8c8','#d0ccc8','#ffd8ac','#ffb080'],0,66);f.halo(42,40,40,34,'#fff0c0',.6);sol(f,42,42,15,'#fff4cc',.4)
    montes(f,64,[(8,30,42),(54,24,40),(104,36,54),(156,30,50)],'#90a2c8','#ffffff')
    for i in range(18):x=i*10.6+(i*31%6);f(lambda l:pinol(l,x,68,24+(i*47)%15,('#5a8a9a','#4a7888','#3c6478'),1))
    f.r(0,66,W,H,'#eaf2fc');nievep(f,'#eef5ff','#b8cfee')
    for x,h in((-2,74),(84,60),(176,78)):f(lambda l:pinol(l,x,76,h,('#3a9a5c','#267a48','#185a36'),1),som=(2,1,.85))
    # pila de troncos
    def tr(l,x,y,L,r):
        l.r(x,y-r*2,x+L,y,'#8a5630');l.r(x,y-r*2,x+L,y-r*2+1,'#ffffff');l.r(x,y-r*.7,x+L,y,'#6a3e20');[l.r(x+4+i*9,y-r*1.2+(i%2)*2,x+8+i*9,y-r*1.2+(i%2)*2,'#54301a') for i in range(int(L//9))];l.e(x+L,y-r,r*.8,r,'#e8bc84');l.e(x+L,y-r,r*.45,r*.6,'#c89458');l.px(round(x+L),round(y-r),'#7a4a28')
    f(lambda l:(tr(l,96,80,26,4.4),tr(l,92,89,32,4.4)),som=(2,1,.85))
    # tocon con el hacha de hielo
    f(lambda l:(l.r(140,92,166,105,'#8a5630'),l.r(158,92,166,105,'#6a3e20'),l.e(153,105,13,3,'#7a4a28'),l.e(153,92,13,4,'#e8bc84'),l.e(153,92,8,2.4,'#c89458'),l.e(153,92,3.4,1,'#e8bc84')),som=(2,1,.85))
    f.halo(148,82,20,18,'#8fdcff',.55)
    def hac(l):
        for i in range(34):l.r(150+i*.62,86-i*1.02,152+i*.62,87-i*1.02,'#fff' if i%8<3 else '#c8323e')
        l.p([(151,80),(155,86),(146,93),(134,92),(131,86),(134,79),(141,75)],'#5fbcf0');l.p([(146,93),(134,92),(131,86),(134,79),(136,82),(135,86),(138,90)],'#e4faff');l.p([(149,80),(152,84),(147,87),(143,80)],'#ffc83a');l.ln([(139,79),(144,78)],'#e4f8ff');l.px(139,86,'#fff')
    f(hac)
    if on(1)>.1:f(brillo,133,80,2.4,'#fff',o=None)
    if on(1,2.4)>.1:f(brillo,146,76,1.8,'#fff',o=None)
    # fogata
    f.halo(24,90,28,20,'#ff9a3a',.5+.1*on(3));f(fogata,24,102,1.15,som=(1,1,.9));f(lambda l:[l.e(24+a,103+b,2.4,1.6,'#a0a8b8') for a,b in((-11,0),(-7,3),(0,4),(7,3),(11,0))])
    # copos grandes de nieve que caen de los pinos
    for i in range(3):
        t=(_U.u+i/3)%1
        if t<.45:x=(84,176,6)[i];f(lambda l:[l.e(x-6+q*4,30+i*6+t*110+(q*5%7),1.6,1.2,'#fff') for q in range(4)],o=None)
    return fin(f)

@ficha('ovillo_navi')
def _():   # su taller de tejido la noche del 24: nieva afuera y la chimenea esta prendida
    f=F(36,70,(44,14,22));f.pared('#8e2838','rayas','#9c3244',w=13)
    f(lambda l:[(l.r(x-1,y,x+1,y,'#d8a850'),l.r(x,y-1,x,y+1,'#d8a850')) for y in range(8,54,13) for x in range(7+(y//13%2)*8,W,17)],o=None)
    # ventana con nieve
    f(lambda l:(l.r(12,10,74,60,'#f4e4c8'),l.r(12,10,74,11,'#fff'),l.r(9,60,77,63,'#e0c8a0')));l=C();l.r(16,14,70,57,'#142858');f.pon(l,None);f.halo(43,30,24,20,'#5a80d0',.5,58)
    f(lambda l:(pinol(l,26,57,26,('#2c6a6a','#22585c','#18444c'),1),pinol(l,58,57,32,('#2c6a6a','#22585c','#18444c'),1)),o=None)
    l=C();R=random.Random(2)
    for i in range(26):x=17+R.random()*52;y=14+((R.random()+_U.u*(1+i%2))%1)*43;l.px(round(x),round(y),'#fff');(l.px(round(x)+1,round(y),'#fff') if i%4==0 else None)
    for x in range(16,71):l.r(x,55-abs(sin(x*.24))*2.4,x,57,'#fff')
    l.r(42,14,44,57,'#f4e4c8');l.r(16,34,70,36,'#f4e4c8');f.pon(l,None)
    cortina(f,8,24,6,66,'#2f8a4a',1);cortina(f,62,78,6,66,'#2f8a4a',-1);guirn(f,6,8,80,8,5,8)
    f.zoclo('#c8925a',6)
    # chimenea con sus botas
    f(lambda l:(l.r(98,26,170,72,'#a8543c'),ladrillitos(l,98,26,73,46,'#b0583e','#8a4230'),l.r(112,40,156,72,'#1c0c0c'),l.e(134,41,22,9,'#1c0c0c'),l.r(92,20,176,26,'#e8d4b4'),l.r(92,20,176,21,'#fff6e0'),l.r(92,25,176,26,'#b89a78'),l.r(94,71,174,75,'#c8b8a4')))
    f.halo(134,62,30,24,'#ff9a3a',.6+.08*on(3));f(lambda l:(l.r(118,67,150,70,'#7a4424'),l.r(122,64,146,67,'#93623e')));f(lambda l:(fuego(l,127,66,1.),fuego(l,141,66,1.),fuego(l,134,65,1.5)),o=None)
    guirn(f,93,22,134,22,6,5);guirn(f,134,22,175,22,6,5,2);f(lambda l:[mono(l,x,23,.8) for x in(93,134,175)])
    def bota(l,x,c):l.r(x-3,33,x+2,42,c);l.r(x-3,40,x+5,44,c);l.r(x+3,40,x+5,44,'#fff');l.r(x-4,30,x+3,33,'#fff')
    f(lambda l:[bota(l,x,c) for x,c in((103,'#e8384a'),(114,'#2f9a54'),(152,'#3a8ae8'),(163,'#ffb02e'))],mov=mece(28,1,0,16,1,1))
    f(lambda l:([vela(l,x,20,h,'#fff2d6') for x,h in((98,9),(105,6),(163,6),(170,9))],regal(l,134,20,12,8,'#2f9a54','#ffd23f')));[f.halo(x,y,7,7,'#ffd88a',.45) for x,y in((98,8),(170,8))]
    f.piso(tablas(('#a86a3c','#9a5e34','#b27444'),'#6a3a1c',24,2.));f.haz(134,20,134,64,74,150,'#ff9a3a',.28)
    l=C();l.e(74,91,58,12,'#6a1020');l.e(74,90,58,12,'#f4e4c8');l.e(74,90,55,10.6,'#c81e3c');l.e(74,90,36,6.6,'#1f7a3c');l.e(74,90,34,5.8,'#d83a50');[l.px(round(74+cos(i*pi/14)*46),round(90+sin(i*pi/14)*8.6),'#fff') for i in range(28)];f.pon(l,None)
    # canasta con estambres y agujas
    def can(l):
        l.ln([(146,96),(136,78)],'#fff',2);l.ln([(152,96),(164,77)],'#fff',2);[l.px(round(146-i*1.1),round(94-i*2),'#e8384a') for i in range(0,8,2)];[l.px(round(152+i*1.2),round(94-i*1.9),'#e8384a') for i in range(0,8,2)];l.e(136,77,2,2,'#ffc83a');l.e(164,76,2,2,'#ffc83a')
        for x,y,r,c in((140,92,7,'#e8384a'),(158,92,7,'#3a8ae8'),(149,89,8,'#2f9a54')):
            l.e(x,y,r,r,c)
            for i in range(-2,3):l.ln([(x-r*.7,y+i*2.4+2),(x+r*.7,y+i*2.4-2)],lt(c,.42))
            l.e(x-r*.4,y-r*.4,1.4,1.2,'#fff')
        l.p([(132,95),(166,95),(162,108),(136,108)],'#c89054')
        for j in range(4):[l.r(134+i*5+(j%2)*2,97+j*3,136+i*5+(j%2)*2,98+j*3,'#96602e') for i in range(6)]
        l.r(130,94,168,96,'#e0b074')
    f(can,som=(2,1,.8));f(lambda l:l.ln([(132,104),(122,107),(112,104),(104,107),(98,105)],'#e8384a',2))
    f(lambda l:(regal(l,13,104,14,11,'#3a8ae8','#fff'),regal(l,26,107,11,8,'#ffb02e','#e8384a')),som=(1,1,.8))
    return fin(f,lambda l,x,y,d,i:orn(l,x,y,d,i+1))

@ficha('brigid_navi')
def _():   # el teatro del Cascanueces: telon, palacio de dulce y sus soldaditos de guardia
    f=F(37,68,(40,8,24));f.cielo(['#141a58','#2c3490','#5a54b8','#b080cc','#ffb4d0'],0,68);f.estrellas(40,40,('#fff','#ffe9a8'),cruz=5)
    f.rayos(42,38,14,'#ffd0e0',.22,y1=68,r0=24,giro=_U.u*2*pi/14)
    def tor(x,w,h,c,k):
        def g(l):
            y=68;l.caja(x-w/2,y-h,w,h,c);[l.r(x-w/2,y-h+i,x+w/2-1,y-h+i,'#fff') for i in range(5,h,8)];l.r(x-w/2-2,y-h-2,x+w/2+1,y-h+1,'#fff');r=w*.62;l.e(x,y-h-r*.8,r,r,'#fff');[l.r(x+q,y-h-r*.8-sqrt(max(0,r*r-q*q))+.6,x+q,min(y-h-2,y-h-r*.8+sqrt(max(0,r*r-q*q))-.6),k) for q in range(-int(r-1),int(r)) if (q+int(r))%5<2];l.r(x-.6,y-h-r*1.8-5,x+.6,y-h-r*1.8,'#ffd23f');l.e(x,y-h-r*1.8-5,1.6,1.6,'#ffd23f')
            for e in range(6,h-6,13):l.r(x-2,y-h+e,x+1,y-h+e+5,'#ffe27a')
        f(g)
    tor(96,14,22,'#ff9ac8','#e8384a');tor(168,14,22,'#ff9ac8','#e8384a');tor(112,16,32,'#a8e0c8','#1f9a5c');tor(152,16,32,'#a8e0c8','#1f9a5c');tor(132,22,36,'#ffd0e0','#e8384a')
    f(lambda l:[l.r(x,64-abs(sin(x*.14))*2.6,x,69,'#fff') for x in range(W)],o=None)
    f.halo(42,38,36,32,'#ffd0e0',.6);R=25+.6*on(2)
    f(lambda l:([l.p([(42+cos(i*pi/10-.09)*R*.96,38+sin(i*pi/10-.09)*R*.96),(42+cos(i*pi/10)*R*(1.24 if i%2 else 1.14),38+sin(i*pi/10)*R*(1.24 if i%2 else 1.14)),(42+cos(i*pi/10+.09)*R*.96,38+sin(i*pi/10+.09)*R*.96)],'#ffc83a') for i in range(20)],menta(l,42,38,R,_U.u*2*pi/6)))
    f.piso(ajedrez('#d83a50','#fff4f6',26,5,'#a81a34'));f.haz(42,10,46,46,66,170,'#fff6d0',.22);f.haz(134,10,134,40,66,170,'#fff6d0',.18)
    # telon
    def tel(d):
        def g(l):
            for i in range(17):
                x=i if d>0 else W-1-i;h=74-(i/17)**2*22;k=i%6;l.r(x,0,x,h,'#7a0c20' if k<1 else '#d82a3c' if k<4 else '#a81a2e');l.r(x,h,x,h+1,'#ffc83a')
            [l.r(i if d>0 else W-1-i,40-i*.3,i if d>0 else W-1-i,43-i*.3,'#ffc83a') for i in range(17)]
        return g
    f(tel(1),mov=ondea(0,1.2,14,0,1,1));f(tel(-1),mov=ondea(179,1.2,14,1,1,-1))
    def cen(l):
        for x in range(W):h=5+6*abs(sin(x*pi/20));l.r(x,0,x,h,('#8a1024','#d82a3c','#d82a3c','#d82a3c','#b01e32','#b01e32')[x%6]);l.r(x,h,x,h+1,'#ffc83a')
        [mono(l,x,4,.8) for x in range(20,W,20)]
    f(cen)
    # la guardia: se cuadran y saludan por turnos
    for i,(x,y) in enumerate(((116,101),(134,106),(152,101))):f.oscuro(x-9,y,x+10,y+3,.78);f(lambda l:(soldadi(l,x,y-(2 if on(2,i*2.1)>.55 else 0),1.),baston(l,x+8.6,y-3-(2 if on(2,i*2.1)>.55 else 0),15,1,w=.8)))
    f(lambda l:baston(l,173,107,22,-1),som=(1,1,.8));f(lambda l:(menta(l,12,99,6.4,.4),menta(l,24,104,4.6,.9,'#2f9a54')),som=(1,1,.8))
    for i in range(9):
        t=(_U.u+i/9)%1;x=(i*47+13)%176+5*sin(2*pi*t+i);y=-4+t*112;f(lambda l:l.r(x,y,x+(2 if i%2 else 1),y+(1 if i%2 else 2),LZ[i%5]),o=None)
    return fin(f,lambda l,x,y,d,i:menta(l,x,y,5.4,.3*i,('#e8384a','#2f9a54')[i%2]) if i%2==0 else mono(l,x,y-2,1.15,'#ffc83a'))
