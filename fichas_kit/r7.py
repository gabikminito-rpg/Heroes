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
