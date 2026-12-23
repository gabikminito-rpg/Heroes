"""fondos de ficha para las SKINS: id = <heroina>_<skin>. El juego lo pone solo cuando la heroina trae esa skin (fhK en index.html)"""
from cosas import *
from fk import _U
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
