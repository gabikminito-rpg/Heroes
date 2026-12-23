"""Aurora "Truco o trato": sus mismos cuadros vestidos. Coordenadas relativas a la cabeza (cuadro 0 de reposo)"""
from vt import *
import vt,pickle
NF={'I':36,'A':60,'S':66,'U':72};PT,PR,PL=40,8,0;P_=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'ovP.pkl'),'rb'))
def bola_(k,j):
    q=P_[k,j][3]
    if k=='A' and j==33:q=P_[k,32][3]
    if k=='S' and j>5:return None
    return q
_HA={'I':({0:(64,133)},),'A':({0:(66,130),9:(66,130),12:(57,130),14:(61,131),16:(66,130),17:(87,116),20:(87,116),22:(96,104),23:(110,102),24:(164,96),26:(180,97),28:(176,98),36:(176,100),38:(179,105),40:(177,117),42:(178,114),44:(171,128),46:(170,139),59:(167,141)},{0:(64,133),16:(64,133),17:(87,116)}),
 'S':({0:(64,133),5:(64,133),12:(64,133),14:(58,129),15:(100,126),16:(150,130),18:(147,132),36:(147,130),37:(100,128),38:(69,127),44:(65,129),65:(67,129)},{0:(400,400),5:(400,400),6:(162,139),10:(166,135),14:(170,125),16:(156,104),36:(156,98),38:(157,130),44:(161,138),54:(161,133)}),
 'U':({0:(64,133),3:(66,132),4:(89,127),6:(94,121),10:(85,120),12:(66,147),14:(64,149),16:(50,138),18:(39,123),20:(38,115),22:(39,110),26:(38,106),28:(41,110),30:(39,120),32:(40,121),34:(47,129),36:(73,134),38:(93,115),40:(117,110),42:(148,101),48:(150,100),60:(150,105),64:(152,108),68:(137,127),70:(111,128)},{0:(400,400),4:(400,400),6:(108,124),10:(100,122),12:(142,150),14:(158,146),16:(159,138),18:(169,126),20:(167,114),22:(166,106),28:(165,106),30:(165,108),32:(163,118),34:(159,126),36:(157,129),38:(146,113),40:(152,110),42:(167,102),48:(178,98),60:(177,100),64:(178,104),68:(172,121),70:(164,135)})}
def manos(k,j):
    o=[]
    for d in _HA[k]:K_=sorted(d);o.append(tuple(float(np.interp(j,K_,[d[z][i] for z in K_])) for i in(0,1)))
    return o
def abre(k,j):f=V('ovillo',k,j,(PL,PT,PR,0));dx,dy=P_[k,j][:2];f.dx,f.dy=dx+PL,dy+PT;f.X=f.xx-f.dx;f.Y=f.yy-f.dy;return f
def viste(k='I',j=0,zz=0):
    f=abre(k,j);X,Y,h,s,v=f.X,f.Y,f.h,f.s,f.v;W,H=f.W,f.H;b=B4(H,W);bx=lambda a,b_,c,d:(X>=a)&(X<c)&(Y>=b_)&(Y<d);D=lambda:vt.P(W,H,2);w=2*pi*(j/36 if k=='I' else j/24);on=f.on;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    cara=bx(80,46,150,99 if (k=='S' and 14<j<38) or (k=='U' and j>13) else 104);ojb=bx(84,58,113,88)|bx(116,58,149,88)
    ojo=ojb&on&((v<.50)|((s<.10)&(v>.90))|((h>222)&(h<263)&(s>.24)))|(bx(104,82,126,98)&on&((v<.5)|(((h<18)|(h>345))&(s>.40))))
    if k=='I' or j<(2 if k!='U' else 4):ojo=(bx(90,58,108,80)|bx(124,58,144,80)|bx(104,82,126,92))&on&(v<.45)
    B=bola_(k,j);rosa=on&((h>316)|(h<8))&(s>.33)&(v>.32);boca=bx(84,74,148,100)
    if k in 'SU':rosa&=(X<150) if k=='U' else True
    bola=np.zeros_like(on);hilo=bola.copy();mag=bola.copy()
    if B:
        cx,cy,bw,bh=B[:4];cx+=f.dx;cy+=f.dy;d=np.hypot(f.xx-cx,f.yy-cy);bola=rosa&(d<21)&~(boca&(d>19));hilo=rosa&~bola&~boca&(d<62)&(v>.5)&(Y<172)
    if k=='A' and j>24:mag=(f.al>8)&(((X>146)&((h>316)|((h<5)&(X>186)))&(s>.05)&(v>.5))|((X>(190 if j<46 else 184)) if j>26 else False))
    if k=='S' and j>12:mag=(f.al>8)&~cara&(((h>296)&(h<350)&(s>.10)&(v>.72))|((s<.09)&(v>.94)))|((f.al>8)&(X>150)&(h<75)&(s<.45)&(v>.6)&~(on&(h<40)&(Y>84)&(X<172)&(s>.12)))
    if k=='S' and j>12:mag|=cara&(f.al>8)&(h>305)&(h<350)&(s>.35)&(v>.8)&(j in(16,36,37,38,39,40,41))
    if k=='U' and j>10:mag=(f.al>8)&((f.al<215)|((X>168)&(v>.8)&~((h<40)&(s>.12))&(j>35))|((X>194)&(j>40)&(v>.2))|((X<20)&(s<.2)&(v>.85)))
    if k=='U' and j>20:mag|=on&(h>236)&(h<318)&(v>.82)&(s<.26)&dil(f.al<200,5)&(Y>44)
    mag&=~bola&~hilo
    palo=f.col(6,40,.42,1,.22,.80)&~mag&~cara&(Y>24)
    zm=np.zeros_like(on)
    for q0,q1 in manos(k,j):zm|=np.hypot(X-q0,Y-q1)<(13 if k=='A' and j>23 or k=='U' and j>40 else 10.5)
    if B:zm|=(np.hypot(f.xx-cx-(10 if k!='A' or j<17 else -9),f.yy-cy-10)<10)
    piel=on&(((h<41)|(h>345))&(s>.05)&(s<.44)&(v>.70))&~palo&~mag&~ojo&(cara|zm)
    fal=f.col(160,210,.22,1,.18)&(Y>112)&~mag
    crema=crema_(f)&~piel&~palo&~mag&~(bola|hilo)&(Y>92)
    xs=X[fal];mx=float(np.median(xs)) if len(xs)>60 else 112.
    agu=np.zeros_like(on)
    if B and min(B[2:4])>28:cx,cy=B[0]+f.dx,B[1]+f.dy;d=np.hypot(f.xx-cx,f.yy-cy);dv=(1 if k!='A' or j<17 else -1);agu=on&(h<62)&(s<.5)&(v>.62)&(d>17)&(d<42)&(f.yy<cy-8)&((f.xx-cx)*dv>-4)&((f.yy-cy)<-abs(f.xx-cx)*.45)&~cara
    if k=='A' and j>16:agu&=(X<74)
    agu&=~piel
    crema&=~agu;man=crema&(Y>=129)&(X>mx-31)&(X<mx+(np.where(Y<140,30,42) if k!='U' else 46));blu=crema&~man
    r_=np.where((fal&(v>.28)).sum(1)>8)[0];yb=r_[-1] if len(r_) else H-14;yb=min(yb,PT+176) if k!='U' else yb
    bota=on&(v>.09)&(v<.46)&(s<.62)&((h<60)|(h>300))&(f.yy>yb-3)&(abs(X-mx)<46)&~palo&~bola&~hilo
    if k!='U':bota=on&(f.yy>PT+176)&(abs(X-mx)<46)&~((h>160)&(h<210)&(v>.3)&(s>.3));palo&=~bota;fal&=~bota;man&=~bota;blu&=~bota
    piel|=on&(f.yy>yb+1)&(h>8)&(h<42)&(s<.5)&(v>.62)&(k=='U')&(abs(X-mx)<50);crema&=~piel;blu&=~piel
    lila=on&(h>236)&(h<318)&(v>.34)&(s>.05)&~mag&~ojo&~bola&~hilo
    # copo de lana del bastón
    cp=lila&(h>274)&(s>.30);cp=cv2.morphologyEx(cp.astype(np.uint8),cv2.MORPH_OPEN,vt._el(2))>0;copo=np.zeros_like(on);dp=cv2.distanceTransform(1-palo.astype(np.uint8),cv2.DIST_L2,5);l,c=cc(cp,110)
    ex=None
    if k=='I' or (k in 'AS' and j<13) or (k=='A' and j<17):ex=(43+{'A':np.interp(j,[9,12,16],[0,-6,-10]),'S':np.interp(j,[5,8,10,12],[0,-3,-8,-15]),'I':0}[k],67)
    elif k=='S':ex=(15,75) if j<15 else (np.interp(j,[15,36,37,45],[194,194,208,206]),np.interp(j,[15,36,37,45],[71,71,69,72]))
    elif k=='U':ex=(np.interp(j,[0,10,14,24,34,40],[44,44,40,42,46,46]),np.interp(j,[0,34],[67,66]))
    if ex:
        z=np.hypot((X-ex[0])/21,(Y-ex[1])/(30 if k!='U' else 24))<1;copo=lila&z
        copo&=(X<58+(Y-60)*.1) if (k!='S' or j<15) else (X>174)
    pelo=lila&~copo
    Z=zonas(f,dict(ojo=ojo,mag=mag,bola=bola,hilo=hilo,copo=copo,palo=palo,piel=piel,agu=agu,fal=fal,man=man,blu=blu,bota=bota,pelo=pelo),lin=(v<.12)&(f.al>60),mn=3)
    R1=ramp(f.L,[(.30,'#7a240a'),(.45,'#a83e10'),(.55,'#d0581c'),(.65,'#f07a24'),(.74,'#ff9a3a'),(.82,'#ffb85a'),(.92,'#ffe2a0')]);R2=ramp(f.L,[(.30,'#220c44'),(.45,'#3c1a76'),(.55,'#5a2ca4'),(.65,'#7440c8'),(.74,'#9258e0'),(.82,'#b684f6'),(.92,'#e4ccff')])
    r=np.hypot((X-112)/1.05,(Y-60));u=np.clip((r-62)/40,0,1)*(((Y>74)&(abs(X-112)>26))|(X<54)|(Y>112))
    f.pin(Z['pelo'],grad(u,R1,R2,b,5))
    f.pin(Z['copo'],[(.35,'#1a7a2a'),(.5,'#38b43a'),(.62,'#74ea4a'),(.75,'#c4ff8a')]);f.pin(Z['palo'],[(.15,'#1c1226'),(.3,'#3a2650'),(.45,'#5c4078'),(.62,'#8a68ac')])
    f.pin(Z['bola'],[(.3,'#a03808'),(.45,'#e0641a'),(.58,'#ff8a2a'),(.72,'#ffb04a'),(.85,'#ffd88a')]);f.pin(Z['hilo'],[(.25,'#1a7a2a'),(.45,'#48c83a'),(.6,'#8aff5a'),(.8,'#dcffb0')])
    f.pin(Z['blu'],[(.45,'#2a1648'),(.65,'#4a2a7a'),(.8,'#6a44a4'),(.9,'#8258c0'),(.97,'#9a72d8')]);f.pin(Z['man'],[(.35,'#8a5aa8'),(.6,'#b49ad0'),(.78,'#dcd0ec'),(.9,'#f4eefa'),(1,'#ffffff')])
    f.pin(Z['fal'],[(.2,'#140c22'),(.38,'#241640'),(.5,'#38245e'),(.65,'#543a84')]);f.pin(Z['bota'],[(.08,'#160e1e'),(.18,'#30203e'),(.3,'#543a68')]);f.pin(Z['lin'],[(0,'#120a1a'),(.14,'#1e1028')])
    f.pin(Z['mag'],ramp(f.L*.35+v*.65-s*.35,[(.15,'#14662a'),(.35,'#2aa03a'),(.5,'#54d044'),(.65,'#96f45e'),(.8,'#d2ff9a'),(.93,'#f6ffe4')]))
    al0=f.al.copy();o=f.fin();ef=Z['mag']&(al0>40);al_=o[...,3];tr=Z['mag']&(al0<215);al_[tr]=al0[tr]
    m=Z['fal']&(((X-88)//6)%2==0)&(f.yy>yb-19);o[m,:3]=ramp(f.L,[(.2,'#8a2c0c'),(.38,'#d85a18'),(.5,'#ff8a2a'),(.65,'#ffb85a')]).astype(np.uint8)[m]
    # encaje naranja en la orilla del mandil
    mm=Z['man'];ul=np.where(mm.any(0),H-1-np.argmax(mm[::-1],0),-1)[None,:];m=mm&(f.yy>ul-(2+np.abs((X%8)-4)*.8));o[m]=(*K('#ff8a2a'),255)
    # calabaza
    if B and min(B[2:4])>28:
        ox,oy=B[0]-136+f.dx,B[1]-134+f.dy;p=lambda L:[(x+ox,y+oy) for x,y in L];c=D()
        for u_ in(-10,10):c.ln(p([(134+u_*.6,116),(134+u_,132),(134+u_*.6,148)]),'#c8501a')
        c.p(p([(122,128),(128,122),(130,130)]),'#3a1408').p(p([(138,130),(141,122),(146,128)]),'#3a1408').p(p([(120,134),(124,138),(128,134),(132,139),(136,134),(140,138),(147,133),(142,144),(134,147),(126,144)]),'#3a1408').som('#ffe04a' if sin(w*3)>-.5 else '#ffb42e',p([(124,136),(128,136),(134,142),(140,137),(144,136),(140,143),(134,145),(127,142)]))
        c.px(127+ox,128+oy,'#ffe04a').px(142+ox,128+oy,'#ffe04a');pega(o,c.sale(W,H),Z['bola'])
        c=D().p(p([(130,117),(132,108),(128,104),(134,102),(138,108),(138,117)]),'#3aa03a').som('#8aff5a',p([(130,104),(134,104),(134,114),(132,114)])).ori('#12240e');pega(o,c.sale(W,H),(al0<30)|Z['pelo']|Z['bola']|Z['lin']|Z['man']|Z['copo']|(Z['blu']&(k=='I' or j<9)))
    # moñito
    if not((k=='S' and 14<j<41) or (k=='U' and j>37) or (k=='A' and 13<j<24)):
        c=D().p(q([(114,106),(104,100),(104,114)]),'#ff8a2a').p(q([(114,106),(124,100),(124,114)]),'#ff8a2a').som('#c8501a',q([(104,108),(124,108),(124,116),(104,116)])).r(*q([(112,103)])[0],*q([(116,109)])[0],'#8aff5a').ori('#3a1408');pega(o,c.sale(W,H),~(ef|((Z['copo']|Z['palo'])&(Y<120))|cara&(Y<100)&~Z['piel']))
    # sombrero de bruja
    sw=1.6*sin(w);t_=lambda L:[(x+(sw if y<0 else 0)*min(1,-y/26 if y<0 else 0),y) for x,y in L];Q=lambda L:q(t_(L))
    c=D().p(Q([(70,24),(80,10),(90,-4),(100,-16),(114,-26),(130,-30),(146,-24),(152,-12),(146,-16),(134,-16),(130,-8),(134,6),(142,20),(146,26)]),'#4a2a7a')
    c.som('#6a44a4',Q([(74,24),(84,8),(94,-6),(104,-16),(116,-24),(128,-26),(114,-14),(104,0),(98,14),(94,26)])).som('#2c1650',Q([(146,-24),(152,-12),(146,-16),(134,-16),(130,-8),(134,6),(142,20),(148,28),(130,28),(124,4),(122,-10),(130,-20)]))
    c.p(q([(48,30),(56,20),(70,16),(78,18),(110,24),(140,17),(150,16),(164,20),(172,30),(160,38),(136,42),(110,42),(84,42),(60,38)]),'#4a2a7a').som('#2c1650',q([(50,33),(80,36),(110,38),(140,36),(172,31),(160,40),(110,46),(60,42)])).som('#6a44a4',q([(54,26),(60,20),(74,18),(70,22),(60,26)]))
    c.p(q([(73,16),(92,21),(112,23),(130,21),(141,16),(145,24),(130,29),(110,30),(90,29),(70,24)]),'#ff8a2a').som('#c8501a',q([(72,23),(90,27),(110,29),(130,27),(142,22),(142,30),(72,30)]))
    c.ori('#120a1a');t=c.sale(W,H);t=pega(t,D().bm(["yyyyy","y...y","y...y","yyyyy"],104+f.dx,18+f.dy,dict(y='#ffe04a')).sale(W,H))
    pega(o,t,~(ef&(al0>200)&(k=='S'))&~(((Z['copo']|Z['palo'])&(k=='S')&(j>14))));hat=t[...,3]>0
    # arañita que cuelga y se mece
    a=.16*sin(w+.6);L_=20+3*sin(w*(1 if k=='I' else 1)*1.);x1,y1=164+L_*sin(a),38+L_*cos(a);c=D().ln(q([(164,38),(x1,y1)]),'#dcd0ec').bm(["d..d..d",".dkkkd.","dkrkrkd",".dkkkd.","d..d..d"],x1-6+f.dx,y1+f.dy,dict(d='#2c1650',k='#2c1650',r='#8aff5a'));pega(o,c.sale(W,H),~(ef&(al0>214)))
    if k=='U' and j>15:   # el resplandor también rodea el sombrero
        ex_=(hat|(al0>214)).astype(np.uint8);d=cv2.distanceTransform(1-ex_,cv2.DIST_L2,5);a_=np.clip(1-d/15,0,1)**1.3*170*np.interp(j,[15,24],[0,1])*(ex_==0);m=a_>o[...,3];o[m]=np.dstack([np.full((1,m.sum(),3),(150,244,94)),a_[m][None,:,None]])[0].astype(np.uint8)
    return (o,Z) if zz else o
def crema_(f):return f.on&(f.h>=6)&(f.h<66)&(f.s>.03)&(f.s<.46)&(f.v>.52)
if __name__=='__main__':
    from hojas import hoja
    k=sys.argv[1];L=eval(sys.argv[2]);hoja('ovillo',k,list(L),float(sys.argv[3]),int(sys.argv[4]),fn=viste,out=f'/tmp/sk/v_{k}.png',crop=eval(sys.argv[5]) if len(sys.argv)>5 else None)
