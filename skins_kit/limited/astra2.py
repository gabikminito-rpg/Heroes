"""Astra "Reina del sol": sus mismos cuadros vestidos. Coordenadas relativas a la cabeza (cuadro 0 de reposo)"""
from vt import *
import vt,pickle
NF={'I':40,'A':65,'S':66,'U':72};PL,PT,PR=4,14,32;C_,T_=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asF.pkl'),'rb'));P_=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asP.pkl'),'rb'))
def abre(k,j):
    f=V('astra',k,j,(PL,PT,PR,0));dx,dy=C_[k,j];f.dx,f.dy=int(round(dx))+PL,int(round(dy))+PT;f.X=f.xx-f.dx;f.Y=f.yy-f.dy;f.k,f.j=k,j;f.tp=(T_[k,j][0]+PL,T_[k,j][1]+PT);return f
def sol(c,x,y,r,gi,n=8,rr=1.):   # sol de la punta del cetro
    for i in range(n):
        a=i*2*pi/n+gi;l=r*(1.72 if i%2==0 else 1.45)*rr;c.p([(x+cos(a-.32)*r*.86,y+sin(a-.32)*r*.86),(x+cos(a)*l,y+sin(a)*l),(x+cos(a+.32)*r*.86,y+sin(a+.32)*r*.86)],'#ff8a1e')
    return c.e(x,y,r,r,'#ffc02e').e(x-1,y-1,r*.78,r*.78,'#ffe88a').e(x-2,y-2,r*.34,r*.34,'#ffffff')
FLOR=["...o...",".o.y.o.","..yyy..","oyywyyo","..yyy..",".o.y.o.","...o..."]
def viste(k='I',j=0,zz=0):
    f=abre(k,j);X,Y,h,s,v=f.X,f.Y,f.h,f.s,f.v;W,H=f.W,f.H;b=B4(H,W);bx=lambda a,b_,c,d:(X>=a)&(X<c)&(Y>=b_)&(Y<d);D=lambda:vt.P(W,H,2);w=2*pi*(j/40 if k=='I' else j/24);on=f.on;ab=k=='I' or (k=='S' and j<4) or (k=='U' and j<5)
    q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    ojb=bx(94,60,119,90)|bx(127,60,153,90)
    ojo=ojb&on&(((h>183)&(h<232)&(s>.47)&(v>.3))|(v<.34)|((s<.13)&(v>.88)))|(bx(112,80,132,96)&on&((v<.55)|((h<20)|(h>345))&(s>.42)))
    if ab:ojo=(bx(97,60,113,81)|bx(131,60,147,81)|bx(114,82,128,90))&on&(v<.45)
    if not ab:cj=cv2.morphologyEx((ojo&ojb).astype(np.uint8),cv2.MORPH_CLOSE,vt._el(4))>0;ojo|=cj&bx(94,64,147,89)&on&(h>150)&(h<240)&((s>.25)|(v>.85))
    if k in 'SU' and not ab:ojo|=(bx(99,66,119,88)|bx(130,66,149,88))&on&(h>140)&(h<240)&((s>.2)|(v>.85))&~((h<186)&(s<.5)&(v<.8)&(Y<70))
    piel=on&(((h<42)|(h>345))&(s>.05)&(s<.48)&(v>.66))&~ojo
    br=np.hypot(X-88,Y-43)<13;clip=br&on&(h>28)&(h<80)&(v>.6)&(Y<54);piel&=~clip
    cruza=(k=='S' and 25<j<30) or (k=='U' and (4<j<9 or 16<j<34));
    if cruza:z_=bx(94,60,153,102)&on&(h>208)&(h<290)&(s>.28)&(v<.5);l,c=cc(z_,80);ojo&=~dil(np.isin(l,[q_[0] for q_ in c]),2)
    mar=on&(((h>200)&(h<282)&(v>.075)&(v<.56)&((s>.46)|((v<.30)&(s>.18))))|((h>230)&(h<312)&(v>.075)&(v<.40)&(s>.12)))&~ojo&~(ojb&(Y>66)&(v<.3));ma=ero(mar,1);mar&=dil(ma,2)
    luz=on|(f.al>8);gen=luz&~ojo&~piel&~clip&~mar&(v>.16)
    # lo teal, blanco y morado: pelo, listones y magia
    R1=ramp(f.L,[(.12,'#6a2410'),(.24,'#a8521a'),(.38,'#d8801c'),(.52,'#f6b42e'),(.66,'#ffd85a'),(.80,'#fff0a0'),(.92,'#fffce0')]);R2=ramp(f.L,[(.12,'#5a0a24'),(.24,'#9a1a3a'),(.38,'#d02a4a'),(.52,'#f4504a'),(.64,'#ff8058'),(.78,'#ffb87a'),(.92,'#ffe4c0')])
    mo=np.clip((h-222)/34,0,1)*(h<335)*(s>.10);u=np.clip((Y-100)/50,0,1)*.45*(h>175)*(h<330)*(s>.16)*(v<.9)*(np.abs(X-116)>24)
    magia=(((h>165)&(h<205)&(s>.52)&(v>.72))|((s<.12)&(v>.93))|(f.al<200))&(mo<.3)
    Z=zonas(f,dict(ojo=ojo,clip=clip,piel=piel,mar=mar,gen=gen),lin=(v<.085)&(f.al>60),mn=2)
    f.pin(Z['gen'],grad(np.where(magia,0,np.maximum(u,mo*.85)),R1,R2,b,5));m=Z['gen']&magia;f.o[m]=ramp(np.maximum(f.L,v*.86),[(.4,'#e05a14'),(.6,'#ff8a1e'),(.72,'#ffb42e'),(.84,'#ffde6a'),(.93,'#fff6c0'),(1,'#ffffff')])[m]
    # vestido marfil con orilla de fuego, botas
    nv=Z['mar']&(np.abs(X-116)<62)&(Y>96);r_=np.where(nv.sum(1)>4)[0];yb=r_[-1] if len(r_) else H-4
    I=ramp(f.L,[(.05,'#8a4a20'),(.09,'#c08848'),(.13,'#eccf9c'),(.18,'#fbecd0'),(.25,'#fff8ea'),(.34,'#ffffff')]);O_=ramp(f.L,[(.05,'#8a2a10'),(.09,'#c85a1c'),(.13,'#f49030'),(.18,'#ffb84a'),(.25,'#ffd67a'),(.34,'#fff2c0')])
    f.pin(Z['mar'],grad((f.yy-(yb-46))/40,I,O_,b,5));bo=Z['mar']&(f.yy>yb-17)&bx(80,140,146,230)&(Y>150 if k in 'IA' else Y>0);f.pin(bo,[(.05,'#7a2010'),(.10,'#b83a1c'),(.16,'#e05a24'),(.25,'#ff8a3a')])
    f.pin(Z['lin'],[(0,'#2a0e10'),(.2,'#3a1610')]);f.pin(Z['clip'],[(.3,'#c04a10'),(.7,'#ffb42e'),(1,'#fff0a0')])
    al0=f.al.copy();o=f.fin()
    # copete: tapa el corte plano de arriba de la cabeza
    c=D();c.p(q([(82,26),(90,19),(100,13),(112,10),(122,10),(134,13),(144,19),(152,26),(140,24),(94,24)]),'#ffd85a').som('#f6b42e',q([(84,26),(92,20),(100,18),(134,18),(142,22),(150,27)])).som('#fff0a0',q([(102,14),(112,11.5),(122,12),(114,14)]));c.ori('#2a0e10');t=c.sale(W,H);efe=(magia&(al0>40))&(k in 'SU')
    libre=((al0<30)|((f.L<.16)&bx(84,8,148,27))|(bx(84,18,150,25)&Z['gen']))&~efe;pega(o,t,libre)
    ex=np.zeros((H,W),bool)
    # corona de rayos detrás de la cabeza
    c=D();cx,cy=117,62
    for i in range(11):
        a=pi*(1.02+.96*i/10);pu=sin(w*(1 if k=='I' else 1)+i*1.26);r1=(68 if i%2==0 else 61)+2.6*pu;wd=.085;c.p(q([(cx+cos(a-wd)*46,cy+sin(a-wd)*46),(cx+cos(a)*r1,cy+sin(a)*r1),(cx+cos(a+wd)*46,cy+sin(a+wd)*46)]),'#ffc02e' if i%2==0 else '#ff8a1e')
        c.som('#fff0a0',q([(cx+cos(a)*46,cy+sin(a)*46),(cx+cos(a)*(r1-2),cy+sin(a)*(r1-2)),(cx+cos(a+.02)*46,cy+sin(a+.02)*46)]))
    c.ori('#7a2a10');cor=c.sale(W,H);ex|=cor[...,3]>0;o=detras(o,cor)
    # flor de sol en el broche, gema del pecho y sol de la falda
    tapa=efe|(np.hypot(f.xx-f.tp[0],f.yy-f.tp[1])<10)
    c=D().bm(FLOR,81+f.dx,36+f.dy,dict(o='#ff7a1e',y='#ffd23a',w='#ffffff')).ori('#7a2a10');cv=(clip|(f.L<.2)&br).sum()>40 or ab;pega(o,c.sale(W,H),~tapa) if cv else 0
    tq=P_[k,j];ok=(k in 'IA') or (k=='S' and j<27) or (k=='U' and (j<5 or 7<j<16 or 19<j<29));tx,ty=int(round(tq[4]))+PL,int(round(tq[5]))+PT
    if ok:
        c=D().bm(["..y..",".yry.","yrwry",".yry.","..y.."],114+tx,104+ty,dict(y='#ffc02e',r='#ff5a3a',w='#ffffff')).ori('#a85a10');pega(o,c.sale(W,H),(Z['mar']|Z['gen']|Z['lin']|(Z['piel']&(Y>94)))&~tapa)
    # sol del cetro
    x,y=f.tp
    if k=='I':x,y=int(x),int(y)
    c=sol(D(),x,y,9 if k!='S' or j<20 else 9.6,w/(8 if k=='I' else 4)*(1 if k=='I' else 1.)+.39);
    if k!='I' and ((k=='A' and 25<j<36) or (k=='S' and 23<j<50) or (k=='U' and 16<j<50)):   # brilla al usarlo
        l=20+5*sin(w*4);c2=D().p([(x-l,y),(x,y-1.6),(x+l,y),(x,y+1.6)],'#fff6c0').p([(x,y-l),(x+1.6,y),(x,y+l),(x-1.6,y)],'#fff6c0');pega(o,c2.sale(W,H),(o[...,3]<200)|(np.hypot(f.xx-x,f.yy-y)<18))
    c.ori('#7a2a10');t=c.sale(W,H);pega(o,t);ex|=t[...,3]>0
    if k=='U' and j>36:   # el resplandor del clip también rodea la corona
        d=cv2.distanceTransform(1-ex.astype(np.uint8),cv2.DIST_L2,5);a_=np.clip(1-d/7,0,1)*150*np.interp(j,[36,40],[0,1])*(~ex);m=a_>o[...,3];o[m]=np.dstack([np.full((1,m.sum(),3),(255,214,110)),a_[m][None,:,None]])[0].astype(np.uint8)
    return (o,Z) if zz else o
if __name__=='__main__':
    from hojas import hoja
    k=sys.argv[1];L=eval(sys.argv[2]);hoja('astra',k,list(L),float(sys.argv[3]),int(sys.argv[4]),fn=viste,out=f'/tmp/sk/v_{k}.png',crop=eval(sys.argv[5]) if len(sys.argv)>5 else None)
