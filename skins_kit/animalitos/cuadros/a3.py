from a2 import *
def lienza():   # pulpita
    f=Fig('lienza');C=('#ffb8c0','#f4849c','#c85480','#8a2e5a',OL)
    kp=lambda q:(q.mb(1,23.4,12.4,30.6)&~((q.f.low[...,0]>150)&(q.f.low[...,2]<130)&(q.X>4.6)))|q.mb(22.4,8,40,24)
    traje(f,lambda q:q.mb(4.6,23,7,30)|q.mb(7,20,27,40),C,keep=kp,thr=.12,clean=lambda q:q.mb(12,21,18,33),
        barr=(lambda q:q.me(15.4,26,2.8,4)&(q.X>12.4),'#ffe8e4','#f0c0c4'),pata=(lambda q:q.Y>=33,'#c85480','#9a3a6a'))
    capucha(f,C,(13,9.8,11.4,12.2),(14.6,13.6,8.6,7.6),20,trim='#ffd8d8');suelto(f,lambda f:f.box(20,9,40,20)&(f.X>23.4))
    q=f.ly();q.e(14.6,3.2,1.6,1.2,'#8a2e5a').e(14.6,3.2,.8,.7,'#ffd8d8');engorro(f,q);ojos(f,(9,18),0,h=3);rub(f,(6.6,20),3.6,'#ff5a88')
    # boina de siempre, chiquita
    q=f.ly();q.e(8.6,-2.6,6.2,2.5,'#ffc24a',-.3);q.som('#e08a30','bi');q.b(7,-6,8.2,-4.4,'#e08a30');q.ori(OL);f.pon(q)
    # tentaculos
    for P in([(4,19),(1,21.4),(-2,20.8),(-2.6,18.6)],[(23,19),(26,21),(28.6,20),(28.6,18.4)]):
        q=f.ly();q.l(P,'#f4849c',[1.7,1.5,1.2,.7]);q.som('#c85480','b');q.ori(OL);f.atras(q)
    for P in([(9,31),(5.4,34.6),(2.4,34.4),(2,32)],[(17,31),(20.6,34.6),(23.6,34.4),(24,32)],[(8,29.6),(3.4,32),(-.6,31),(-1,28.8)],[(18,28.6),(22.4,30.6),(26.4,29.4),(26.6,27)]):
        q=f.ly();q.l(P,'#f4849c',[1.7,1.5,1.2,.7]);q.som('#ffd8d8','b');q.ori(OL);f.atras(q)
    return f
def centella():   # guepardo
    f=Fig('centella');C=('#ffe27a','#fcc23c','#d08a1c','#8a5010',OL);N='#4a2a14'
    traje(f,lambda q:q.mb(5,20,24,40),C,thr=.13,clean=lambda q:q.mb(10,21,20,33),
        barr=(lambda q:q.me(16,27,3.2,4),'#fff6dc','#ecd49c'),pata=(lambda q:q.Y>=34,'#fff6dc','#ecd49c'),mano=(lambda q:q.Y<0,'#fff6dc','#ecd49c'))
    q=f.ly()
    for x,y in((8,24),(9,27),(11,30),(20,25),(12,33),(18,33),(20,29),(10,22)):q.b(x,y,x+1,y+1,N)
    enropa(f,q)
    capucha(f,C,(15.8,11.6,11.6,12.2),(16.8,14.6,8.7,7.9),20,trim='#fff6dc')
    q=f.ly()
    for x,y,w in((6,9,2),(5,13,1),(8,5,2),(7,16,1),(11,1,2),(21,1,2),(25,5,1),(26,9,1),(16,0,1),(6,6,1)):q.b(x,y,x+w,y+1,N)
    q.e(16.8,3.8,3,1.8,'#fff6dc').b(16,2,18,3,'#1a1622').b(11,4,12,6,N).b(21,4,22,6,N);engorro(f,q);ojos(f,(11,21),2)
    for x in(7.2,24.4):
        q=f.ly();q.e(x,-.6,3,2.9,'#fcc23c');q.som('#d08a1c','i');q.e(x+.2,0,1.6,1.7,N);q.ori(OL);f.atras(q)
    # cinta roja con moño
    q=f.ly();q.b(10,20,21,21.8,'#e6383c').p([(20,20),(26,17.4),(25,21),(26.6,24),(20.6,22)],'#e6383c');q.som('#a81e2c','b');q.ori(OL);f.pon(q)
    cola(f,[(11,33),(5,34),(1.4,30.6),(1.6,25.4),(4,22)],[1.1,1.3,1.4,1.4,1.2],'#fcc23c','#d08a1c',ray=lambda q:q.m(q.on&((np.floor(q.Y*.5+q.X*.12))%2==0)&(q.X<9),N).m(q.on&(q.Y<24),'#fff6dc'))
    # rayito
    q=f.ly();q.p([(30.4,2),(27,8),(29.4,8),(27.6,13),(32.6,6.4),(30,6.4),(32.4,2)],'#fff04a');q.ori(OL);f.pon(q)
    return f
def atena():   # erizo
    f=Fig('atena');C=('#c08a58','#976440','#6c4228','#422616',OL);CR='#ffe6c0'
    traje(f,lambda q:q.mb(4,23,21,41)&~q.mb(-9,20,5,28),C,thr=.14,keep=lambda q:q.mb(17,21,30,24.6)|(q.mb(-2,29,6.4,36)),clean=lambda q:q.mb(4,24,21,36)&~q.mb(9,27,10,33)&~q.mb(17,27,18,33),
        barr=(lambda q:q.me(13.4,30,3.3,4.8),CR,'#e2bc8c'),pata=(lambda q:q.Y>=36,CR,'#e2bc8c'),mano=(lambda q:q.mb(4,29,9.4,33)|q.mb(18,28.6,22,32.4),CR,'#e2bc8c'))
    capucha(f,C,(12.8,13.4,11,11.8),(14.2,16.8,8.6,7.9),23,trim=CR)
    q=f.ly();q.p([(6.6,9.6),(8.4,4.8),(14.4,3.6),(20,4.8),(22,9.6),(14,8)],CR).b(13,5,15,7,'#1a1622');engorro(f,q);ojos(f,(9,18),5);rub(f,(7.4,20),7.6,'#ffb0a0')
    for x in(5,22):
        q=f.ly();q.e(x,5,2.3,2.3,'#976440');q.som('#6c4228','i');q.e(x+.1,5.2,1.2,1.2,'#f0b09a');q.ori(OL);f.pon(q)
    q=f.ly();n=17   # puas
    for i in range(n):
        a=pi*(.9+1.2*i/(n-1));w=.13;r=16.4 if i%2 else 15;cx,cy=12.8,13.4;q.p([(cx+cos(a-w)*10,cy+sin(a-w)*10.6),(cx+cos(a)*r,cy+sin(a)*(r+.4)),(cx+cos(a+w)*10,cy+sin(a+w)*10.6)],'#6c4228')
    q.m(q.on&~q.me(12.8,13.4,13.6,14.2),'#f0d0a0');q.ori(OL);f.atras(q)
    q=f.ly()
    for y in(26,29,32,35):q.p([(8,y-2),(1.4-(y>27)*.6,y+.8),(8,y+2)],'#6c4228').p([(19,y-2),(24.6,y+.8),(19,y+2)],'#6c4228')
    q.m(q.on&((q.X<3.4)|(q.X>22.8)),'#f0d0a0');q.ori(OL);f.atras(q)
    return f
def lubu():   # potrilla roja (Liebre Roja)
    f=Fig('lubu');C=('#f0605a','#cc3438','#94202e','#561220',OL);N='#2a2028';CR='#fff0dc'
    traje(f,lambda q:q.mb(7,25,25,43),C,thr=.03,clean=lambda q:q.mb(3,26,30,38)&~q.mb(10,29,11,35)&~q.mb(21,29,22,35)&~q.mb(15.4,37,16.6,43),
        barr=(lambda q:q.me(16,30.4,3.4,4),CR,'#e4c8a4'),pata=(lambda q:q.Y>=38,'#4a3844',N),mano=(lambda q:q.mb(7,31,11,34)|q.mb(21,31,25,34),'#4a3844',N))
    q=f.ly();q.b(10,34,22,35.4,'#ffc83a').b(15,33.6,17.4,36,'#ffe88a');enropa(f,q)
    capucha(f,C,(15.2,16,11.2,12),(16.8,18.8,8.7,8),25)
    q=f.ly();q.b(10,27,11,34,'#94202e').b(21,28,22,34,'#94202e').b(8,26,9,31,'#94202e');f.pon(q,f.up(f.fill))
    q=f.ly();q.e(17,8.8,3.4,2.4,CR).b(15,8,16,9,'#8a5a4a').b(18,8,19,9,'#8a5a4a');engorro(f,q);ojos(f,(11,21),6)
    for x,s in((6.6,-1),(25,1)):
        q=f.ly();q.p([(x-2.4,8),(x+s*1.2,.4),(x+2.6,7.4)],'#cc3438');q.som('#94202e','i');q.p([(x-1,7),(x+s*.8,3),(x+1.2,7)],'#ffb0a0');q.ori(OL);f.pon(q)
    M,M2='#ffdf9a','#d89c4c'
    q=f.ly();q.p([(12.6,4.6),(13,1),(15.6,-.6),(19.4,.4),(20.4,4),(18.6,3.4),(16.8,6.4),(15,4)],M);q.som(M2,'i');q.b(15,1,16,3,M2).b(18,1,19,3,M2);q.ori(OL);f.pon(q)   # copete
    q=f.ly();q.p([(7,5.4),(2.4,6.6),(4,8.6),(.4,11),(3.4,12.4),(-.6,16),(3,16.6),(.4,20.6),(3.6,20.6),(3.4,23),(6.4,20),(6,12)],M);q.som(M2,'b');q.l([(6,8),(4,12),(3.6,18)],M2,.5);q.ori(OL);f.pon(q)   # crin
    q=f.ly();q.l([(9,35),(4.6,34),(1,36.4),(-1.4,40.6)],M,[1.4,2.6,2.6,.8]);q.som(M2,'b');q.l([(6,35),(2.4,36),(.4,40)],M2,.5);q.ori(OL);f.atras(q)
    return f
def kagura():   # panda
    f=Fig('kagura');C=('#ffffff','#fbf9f6','#d2ccd6','#8e8698',OL);N='#38343f';N2='#24202a'
    kp=lambda q:q.mb(20.6,22,24.4,26)&0>0
    traje(f,lambda q:q.mb(7,22,28,41),C,thr=.14,clean=lambda q:q.mb(9,23,20.4,35)&~q.mb(12.4,26,13.6,32),
        barr=(lambda q:q.me(17.4,29,3.2,5),'#ffffff','#ece6ee'),pata=(lambda q:q.Y>=34,N,N2),mano=(lambda q:(q.X<13)&(q.Y<34)|(q.X>=21)|(q.Y<25),N,N2))
    par=lambda f:(f.Y<19)&((f.X<9.6)|(f.Y<6.4))
    capucha(f,C,(18,15,11,11.8),(19.2,17.8,8.6,7.6),22,trim=None)
    q=f.ly();q.e(14.4,7.4,2,2.4,N,.4).e(24,7.4,1.9,2.3,N,-.4).b(18,7,20.4,8,'#1a1622').b(18.8,8,19.6,9,'#1a1622');engorro(f,q);ojos(f,(14,23),6,c='#0c0a10');rub(f,(11.4,25.2),9.4,'#ffa8b4')
    for x in(10.4,25.8):
        q=f.ly();q.e(x,4.6,3,2.9,N);q.som(N2,'bi');q.b(x-.6,3,x+.6,4,'#5a5464');q.ori(OL);f.atras(q)
    suelto(f,par)
    # moño rojo con broche dorado
    q=f.ly();q.p([(12,21.6),(17.6,23.8),(12,26.4)],'#e23a44').p([(23.4,21.6),(17.8,23.8),(23.4,26.4)],'#e23a44');q.som('#a81e30','b');q.b(17,22.6,18.6,25,'#ffcf4a');q.ori(OL);f.pon(q)
    q=f.ly();q.e(11,34.6,2,1.8,'#fbf9f6');q.ori(OL);f.atras(q)
    # bambu
    q=f.ly();q.l([(25.4,30.4),(27.6,17)],'#6cb44a',.8);q.m(q.on&(np.floor(q.Y)%4==0),'#3f7a2a');q.p([(27.6,19),(31.6,15.4),(31,19.4)],'#8ad060').p([(26.6,23.6),(31,21.6),(29.6,25)],'#8ad060');q.ori(OL);f.pon(q)
    return f
def mary():   # abejita
    f=Fig('mary');C=('#ffe88a','#ffc82e','#dc921a','#7a4410',OL);N='#4a2c1a';N2='#33190f'
    traje(f,lambda q:q.mb(8,26,26,43)&~q.mb(-9,20,8.6,33)&~(q.mb(24,20,40,33)),C,thr=.16,keep=lambda q:q.mb(0,18,9.4,32)|q.mb(23.8,16,40,32),clean=lambda q:q.mb(12,27,23,38),
        pata=(lambda q:q.Y>=38,N,N2),mano=(lambda q:q.mb(8,31,12,36)|q.mb(21.6,31,26,36),N,N2))
    q=f.ly()
    for y in(28,32,36):q.b(12,y,23,y+2,N)
    f.pon(q,f.up(f.fill&f.ly().mb(12,27,22,38)))
    capucha(f,C,(15.8,16.6,12,12),(17.2,20,9,7.8),26,trim='#fff6d8',keep=lambda f:f.Y<4.8)
    q=f.ly();q.p([(3,12),(16,7.4),(29,12),(29,9),(16,4),(3,9)],N) if 0 else None;q.e(12,8.6,2,2.6,'#1a1622').e(22.4,8.6,2,2.6,'#1a1622').b(16,10,18.4,11,'#7a4410');engorro(f,q)
    q=f.ly();q.b(12,7,13,8,'#ffffff').b(22,7,23,8,'#ffffff');f.pon(q);rub(f,(9.4,24),11,'#ff9a6a')
    q=f.ly();q.b(4,14,7.6,17,N).b(4.6,20,7.4,23,N).b(26,14,29,17,N);engorro(f,q)
    for s,x in((-1,10.6),(1,22)):
        q=f.ly();q.l([(x,6),(x+s*2.4,1.4),(x+s*5,-.4)],N,.55);q.e(x+s*5.8,-1,1.5,1.5,'#ffc82e');q.ori(OL);f.pon(q,(f.a[...,3]==0)|(f.Y>4.8)&(f.Y<5.4)) 
    suelto(f,lambda f:(f.Y>15)&((f.X<11)|(f.X>22))&(f.Y<33))
    q=f.ly();q.p([(12,34),(6.4,38.4),(12,38.6)],N);q.ori(OL);f.atras(q)
    return f
def rider():   # murcielaguita
    f=Fig('rider');C=('#8468a8','#5e4682','#40305e','#231838',OL);R='#e03a4a'
    esp=lambda q:q.ml([(11,24.4),(29,35)],1.5)&((q.f.low[...,:3].mean(-1)>118)|q.mb(22,28,24,33))
    traje(f,lambda q:q.mb(2.6,20.6,26,40),C,corte=lambda q:q.mb(-3,32,6.6,40)|q.mb(-3,20,3,40),keep=lambda q:esp(q)|q.mb(25,30,40,40)|q.mb(-3,14,4.4,21.4),thr=.02,clean=lambda q:q.mb(3,21,25,36)&~q.mb(8,24,9,31)&~q.mb(14.6,36,16.4,40),
        barr=(lambda q:q.me(15,29,3.8,5.2),'#cdb8e6','#a288c4'),pata=(lambda q:q.Y>=36,R,'#a01e34'),mano=(lambda q:q.mb(4,26,8,30)|q.mb(20,29,24,33),R,'#a01e34'))
    es=f.orig.copy();L=es[...,:3].mean(-1);t=((f.X-11)*18+(f.Y-24.4)*10.6)/(18**2+10.6**2);ds=np.hypot(f.X-11-18*np.clip(t,0,1),f.Y-24.4-10.6*np.clip(t,0,1));me=(es[...,3]>0)&(ds<1.6)&(L>105);es[~me]=0
    capucha(f,C,(14.4,12.8,11.4,12.2),(15.8,15.6,8.6,7.8),21)
    q=f.ly();q.e(15.6,3.2,2.6,1.6,'#a288c4').b(14.6,2,16.6,3,'#231838');engorro(f,q)
    q=f.ly()
    for x in(10,19):q.b(x,2,x+3,4,'#ffd23a').b(x+1,2,x+2,4,'#1a1622').b(x+(0 if x<15 else 2),2,x+(1 if x<15 else 3),3,'#5e4682')
    f.pon(q)
    q=f.ly();q.b(12,8,13,10,'#ffffff').b(18,8,19,10,'#ffffff');f.pon(q)
    for x,s in((5.4,-1),(23,1)):
        q=f.ly();q.p([(x-4,5),(x+s*2.6,-6.6),(x+4,3.4)],'#5e4682');q.som('#40305e','i');q.p([(x-1.8,4),(x+s*1.8,-3),(x+2,3)],R);q.ori(OL);f.atras(q)
    for s,x in((-1,7),(1,21)):   # alas
        q=f.ly();P=[(x,24),(x+s*4,18.6),(x+s*10.6,16.6),(x+s*10,21.4),(x+s*11,26),(x+s*7.6,25),(x+s*7,29.4),(x+s*4,27),(x+s*2.6,31),(x,30)];q.p(P,R);q.som('#a01e34','b');q.l([(x,24),(x+s*4,19),(x+s*10,17)],'#5e4682',.7).l([(x+s*4,19.4),(x+s*7.4,28)],'#5e4682',.5).l([(x+s*4,19.4),(x+s*10.4,25)],'#5e4682',.5);q.ori(OL);f.atras(q)
    f.pon(es);return f
if __name__=='__main__':
    import sys
    L=sys.argv[1:] or ['lienza','centella','atena','lubu','kagura','mary','rider','susanoa'];hojita([(n,globals()[n]()) for n in L],'a3.png',cols=4,z=6)
