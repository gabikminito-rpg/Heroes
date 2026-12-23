from a1 import *
def sora():   # tiburoncita
    f=Fig('sora');C=('#a8bcd2','#8299b4','#5e738f','#3e4f6a',OL)
    traje(f,lambda q:q.mb(5,20,21.6,40),C,keep=lambda q:q.mb(20.6,19,30,30),thr=.135,clean=lambda q:q.mb(8,21,20,32)&~q.mb(10,22,11,29),
        barr=(lambda q:q.me(15.6,26,3.8,5),'#ffffff','#d2dcea'),pata=(lambda q:q.Y>=34,'#5e738f','#46587a'))
    capucha(f,C,(15.6,11.8,11.6,12.2),(16.8,14.6,8.7,7.8),20)
    suelto(f,lambda f:(f.X<7)&(f.Y>15))
    q=f.ly();q.b(11,6,23,7,'#ffffff')
    for x in(11,13,15,17,19,21):q.b(x,7,x+1,8,'#ffffff')
    for x,y in((9,8),(8,10),(24,8),(25,10)):q.b(x,y,x+1,y+1,'#ffffff')
    f.pon(q)
    q=f.ly()
    for x in(6,8):q.b(x-.4,10,x+.6,14,'#3e4f6a')
    engorro(f,q);ojos(f,(10,21),2)
    q=f.ly();q.p([(10.6,1),(13.4,-5.6),(16,-6.4),(15.6,-3),(18.6,1)],'#8299b4');q.som('#5e738f','i');q.ori(OL);f.atras(q)
    q=f.ly();q.l([(10,31),(5,30.5),(2,28)],'#8299b4',[1.8,1.6,1.1]);q.p([(3.4,28.6),(-2.4,22.4),(-3,26.4),(-1,29)],'#8299b4').p([(3,28),(-3.4,30),(-3.6,33.4),(1,31.6)],'#8299b4');q.som('#5e738f','b');q.ori(OL);f.atras(q)
    return f
def rin():   # zorrita rockera
    f=Fig('rin');C=('#ff9a52','#ee6a26','#bc4414','#7a2610',OL)
    traje(f,lambda q:q.mb(5,20,40,40)|q.mb(24.6,18,40,24),C,thr=.13,clean=lambda q:q.mb(13,21,21,32)|q.mb(22,20,30,26),
        barr=(lambda q:q.me(17.4,25.6,3.2,4.6),'#fff2e4','#ecc8ac'),pata=(lambda q:q.Y>=33,'#3a2430','#24141e'),mano=(lambda q:q.mb(5,27,11,31)|q.mb(25,18,31,24),'#3a2430','#24141e'))
    capucha(f,C,(18.4,11.8,11.4,12.2),(19.3,14.6,8.5,8),20,trim='#fff2e4');
    q=f.ly();q.p([(10,5.4),(13,2.4),(17.4,3.4),(18.6,6)],'#fff2e4').p([(29,5.4),(26,2.4),(21,3.4),(19.6,6)],'#fff2e4').b(18,3,21,4.4,'#1a1622');engorro(f,q);ojos(f,(14,21),1)
    for x,s in((10.6,-1),(26.4,1)):
        q=f.ly();P=[(x-3.6,3),(x+s*2,-7.4),(x+3.6,2)];q.p(P,'#ee6a26');q.som('#bc4414','i');q.m(q.on&(q.Y<-3.4),'#3a2430');q.p([(x-1.6,2),(x+s*1.3,-3.2),(x+1.8,1.6)],'#fff2e4');q.ori(OL);f.atras(q)
    # audifonos
    q=f.ly();q.b(6,10,10,17,'#3c3c4a').b(7,12,9,15,'#ff4a5a').b(6,10,7,17,'#24242e');q.b(28,11,31,16,'#3c3c4a').b(29,12,30,15,'#ff4a5a');q.ori(OL);f.pon(q)
    cola(f,[(13,32),(8.6,33),(4.6,30.4),(3.4,25.4),(5,22)],[1.4,2.6,3.2,2.5,.8],'#ee6a26','#bc4414',ray=lambda q:q.m(q.on&(q.Y<26),'#fff2e4').m(q.on&(q.Y<26)&(q.X<2.6),'#ecc8ac'))
    return f
def thordis():   # cabrita
    f=Fig('thordis');C=('#ffffff','#f6ecdb','#d8c4a6','#a88a68',OL);rojo=lambda q:((q.f.low[...,0].astype(int)-q.f.low[...,1])>75)
    traje(f,lambda q:q.mb(5.6,20,22,40)&~(rojo(q)&(q.mb(-9,19,7,40)|q.mb(18,19,40,40)|q.mb(7,19,12,23.4))),C,thr=.13,clean=lambda q:q.mb(3,21,24,33)&~q.mb(9,24,10,30)&~q.mb(18,24,19,30),
        barr=(lambda q:q.me(14,26.6,3,4.4),'#ffffff','#e8dcc8'),pata=(lambda q:q.Y>=33,'#7a5438','#583a26'),mano=(lambda q:q.mb(5,28,9.2,31)|q.mb(18.6,28,23,31),'#7a5438','#583a26'))
    capucha(f,C,(13.6,10.2,11.8,12.2),(15,13.4,8.8,8.6),20)
    q=f.ly();q.e(14.8,3.4,3.4,1.9,'#ffe6da').b(13,2,14,3,'#a8604a').b(16,2,17,3,'#a8604a').b(14,4,16,5,'#a8604a').e(11.6,-.6,1.4,1.2,'#ffffff').e(14.4,-1,1.8,1.4,'#ffffff').e(17,-.6,1.4,1.2,'#ffffff');engorro(f,q);ojos(f,(9,19),1)
    for x,s in((8.6,-1),(19,1)):   # cuernitos
        q=f.ly();q.l([(x,-1),(x+s*1,-4.6),(x+s*3.8,-6.2)],'#c8a060',[1.7,1.4,.6]);q.som('#94703a','b');q.m(q.on&((q.Y//2)%2==0)&(q.Y<-2),'#a88248');q.ori(OL);f.atras(q)
    for x,s in((1,-1),(26,1)):   # orejas caidas
        q=f.ly();q.e(x,5.4,3.6,1.9,'#f6ecdb',s*.55);q.som('#d8c4a6','b');q.e(x,5.4,2,.8,'#f0a8a0',s*.55);q.ori(OL);f.atras(q)
    q=f.ly();q.b(11,20,19,21,'#c8323a').e(15,22.4,1.6,1.6,'#ffd24a').b(14.4,22.4,15.4,23.4,'#a8741e');q.ori(OL);f.pon(q)
    q=f.ly();q.e(6.4,31.4,2.2,1.5,'#ffffff',.5).e(4.8,30.2,1.4,1.2,'#ffffff');q.som('#d8c4a6','b');q.ori(OL);f.atras(q)
    return f
def zenobia():   # vaquita
    f=Fig('zenobia');C=('#ffffff','#fbf8f4','#d6d0d8','#9a92a2',OL);N='#34303c'
    traje(f,lambda q:q.mb(5,21,26,40),C,thr=.14,clean=lambda q:q.mb(5,22,26,34)&~q.mb(12,26,13,31)&~q.mb(20,26,21,31),
        barr=(lambda q:q.me(16.2,29,3.2,3.4),'#ffd6da','#f0aab4'),pata=(lambda q:q.Y>=34,'#4a4450',N),mano=(lambda q:q.mb(9,27,12.4,31.4)|q.mb(20.4,27,25,31.4),'#4a4450',N))
    q=f.ly();q.e(9.6,24.4,1.8,1.4,N).e(20,31.6,1.8,1.6,N);enropa(f,q)
    capucha(f,C,(17,12.4,11.8,12.2),(18.2,15.2,8.7,7.9),21,trim='#ffd6da');suelto(f,lambda f:(f.X<8)&(f.Y>13))
    q=f.ly();q.e(8.6,5,3.6,4.2,N).e(6.6,15,1.8,3,N).e(27,10,2,3.6,N).e(18.2,4.6,4.4,2.4,'#ffb4bc').b(16,4,17,5,'#b85a6c').b(19,4,20,5,'#b85a6c');engorro(f,q);ojos(f,(11,23),2);ojos(f,(11,),2,c='#1a1622')
    for x,s in((11.6,-1),(22.6,1)):
        q=f.ly();q.l([(x,1.6),(x+s*1.6,-1.4),(x+s*1.4,-3.6)],'#ffe2a8',[1.5,1.2,.7]);q.som('#d8a860','i');q.ori(OL);f.atras(q)
    for x,s,c in((4.2,-1,N),(30,1,'#fbf8f4')):
        q=f.ly();q.e(x,5.6,3.3,1.9,c,s*-.3);q.e(x,5.8,1.8,.9,'#ffb4bc',s*-.3);q.ori(OL);f.atras(q)
    q=f.ly();q.b(14,21,20,22,'#d83a48').b(16,22,18,23,'#ffd24a').b(15,23,19,25,'#ffd24a').b(15,24,19,25,'#d89a24').b(16.6,24,17.6,25,'#7a4a10');q.ori(OL);f.pon(q)
    q=f.ly();q.l([(12,32),(7,31),(4.4,27.6),(4,24.6)],'#fbf8f4',[.9,.8,.7,.7]);q.e(4,22.6,1.6,2,N);q.ori(OL);f.atras(q)
    return f
def cipria():   # flamenquita
    f=Fig('cipria');C=('#ffb4b0','#ff8a90','#dc5a70','#98304e',OL);oro=lambda q:((q.f.low[...,0].astype(int)-q.f.low[...,2])>60)
    traje(f,lambda q:q.mb(4,20,23,40)&~((q.mb(-9,19,7.4,25.4)|q.mb(19.4,19,40,25.4))),C,thr=.14,clean=lambda q:q.mb(9,21,20,34),
        barr=(lambda q:q.me(14.8,26,3.2,4.4),'#ffd8d0','#f6aca8'),pata=(lambda q:q.Y>=34,'#dc5a70','#b03a58'),mano=(lambda q:q.mb(3,26,8,30)|q.mb(20,26,24,30),'#ffe4d6','#ecc0a8'))
    rosas=lambda f:f.box(3,3,9,10)|f.box(19.6,3,25,10)
    ro=f.a.copy();ro[~rosas(f)|((ro[...,0].astype(int)-ro[...,1]<60)&(ro[...,:3].mean(-1)>60))]=0
    capucha(f,C,(14.4,10.2,11.6,12.2),(15.4,13.6,8.5,8.7),20,trim='#ffd8d0')
    q=f.ly();q.p([(12,1),(19,1),(18.4,4),(17,7.4),(14.4,7.4),(12.6,4)],'#fff2e0');q.m(q.on&(q.Y>4),'#2a2030').m(q.on&(q.Y>3)&(q.Y<4),'#ffc0a8').b(14,1,17,2,'#ffffff');q.ori(OL);f.pon(q,f.up(q.Y>0));ojos(f,(9,20),0)
    f.pon(ro)
    for s,x in((-1,5.6),(1,23.4)):   # alas abiertas
        q=f.ly()
        for a,r in((-1.05,9.6),(-.7,9.4),(-.35,8),(0,6)):q.l([(x,28),(x+s*cos(a)*r,28+sin(a)*r)],'#ff8a90',[1.7,.9])
        q.som('#dc5a70','b');q.m(q.on&(np.abs(q.X-14.5)>14.6),'#3a2438');q.ori(OL);f.atras(q)
    q=f.ly();q.p([(10,20.4),(14.4,22.4),(10,24.4)],'#ffffff').p([(19,20.4),(14.6,22.4),(19,24.4)],'#ffffff');q.som('#d8d4e8','b');q.b(14,21,15.4,23.6,'#ffcf4a');q.ori(OL);f.pon(q)
    q=f.ly()
    for x in(12.4,14.4,16.4):q.p([(x-1.6,1),(x,-5.4+abs(x-14.4)*.9),(x+1.4,1)],'#ff8a90')
    q.som('#dc5a70','i');q.ori(OL);f.atras(q)
    return f
def apolonia():   # leoncita
    f=Fig('apolonia');C=('#ffdca6','#eeb878','#c4884c','#80502a',OL)
    pelo=lambda q:q.mb(-9,19,7,24.6)|q.mb(18.6,19,40,24.4)
    traje(f,lambda q:q.mb(3,20,23,40)&~pelo(q),C,thr=.15,clean=lambda q:q.mb(9,21,18.4,33),
        barr=(lambda q:q.me(13.6,25.4,3,4.4),'#fff4d2','#ecd29a'),pata=(lambda q:q.Y>=33,'#fff4d2','#ecd29a'),mano=(lambda q:q.mb(3,26,8.6,31)|q.mb(18,26,23,31),'#fff4d2','#ecd29a'))
    m=f.box(3,3,13,10)&(f.a[...,:3].mean(-1)<70)&(f.a[...,3]>0)&f.up(f.ly().me(14.4,13,8,8.2));f.a[m]=(*K('#dc9a30'),255)
    capucha(f,C,(13,10.6,10.8,11.4),(14.4,13,8.6,8.8),20)
    q=f.ly();q.e(14.4,3.2,2.8,1.7,'#fff4d2').b(13.4,2,15.4,3,'#7a2a1a').b(14,3,15,4,'#7a2a1a').b(13.6,-.6,14.6,.4,'#c4884c').b(11.6,-.6,12.6,.4,'#c4884c').b(15.8,-.6,16.8,.4,'#c4884c');engorro(f,q);ojos(f,(9,17),1)
    for x in(5.4,21.4):
        q=f.ly();q.e(x,-1,2.5,2.5,'#eeb878');q.som('#c4884c','i');q.e(x+.2,-.6,1.3,1.4,'#fff4d2');q.ori(OL);f.pon(q,~f.up(f.A_))
        q=f.ly();q.e(x+(.8 if x<10 else -.8),1.6,2.2,1.6,'#eeb878');engorro(f,q)
    q=f.ly()   # melena
    for i in range(19):
        a=pi*(.86+1.28*i/18);r=1.12 if i%2 else 1.02;q.e(13+cos(a)*11.4*r,10+sin(a)*11.8*r,2.7,2.7,'#c25a1c')
    q.m(q.on&(q.X<4),'#963e10');q.som('#963e10','b');q.ori(OL);f.atras(q)
    cola(f,[(8,31),(3,31.6),(.4,28.6),(1,25)],[1,.9,.9,.8],'#eeb878','#c4884c')
    q=f.ly();q.e(1,23,1.9,2.4,'#c25a1c');q.som('#963e10','bi');q.ori(OL);f.pon(q,(f.a[...,3]==0)|(f.X<3)&(f.Y>21)&(f.Y<27))
    return f
def adama():   # monita
    f=Fig('adama');C=('#b87a4c','#925632','#6a3a20','#442212',OL)
    traje(f,lambda q:q.mb(2,20,22,40),C,thr=.15,clean=lambda q:q.mb(9,20,18,31),
        barr=(lambda q:q.me(13.6,26,3,4.4),'#ffdcb4','#e2b080'),pata=(lambda q:q.Y>=33,'#ffdcb4','#e2b080'),mano=(lambda q:q.mb(2,25.6,8.6,30)|q.mb(18,25.6,22,30),'#ffdcb4','#e2b080'))
    capucha(f,C,(12.8,10.2,11.6,12.2),(14.2,13.8,8.7,8.2),20)
    q=f.ly();q.e(11.4,.9,3.2,2.6,'#ffdcb4').e(17.2,.9,3,2.6,'#ffdcb4').e(14.4,3.6,4.2,2.2,'#ffdcb4').b(13,3,14,4,'#7a4428').b(15,3,16,4,'#7a4428').b(12,4.4,17,5.2,'#7a4428');engorro(f,q);ojos(f,(10,17),0)
    for x in(.6,24.6):
        q=f.ly();q.e(x,6,3,3.2,'#925632');q.som('#6a3a20','bi');q.e(x+.2,6.2,1.7,1.9,'#ffdcb4');q.ori(OL);f.atras(q)
    q=f.ly();q.p([(13,-2),(15.4,-6),(19.6,-6.6),(17.4,-2.6)],'#6cb84a').b(12.4,-3,13.4,-1,'#3a7a2a');q.som('#3f8a30','b');q.ori(OL);f.atras(q)
    q=f.ly();q.l([(8,31),(3.4,33.4),(-.6,31),(-1.4,26),(1.2,22.4),(3.4,24)],'#925632',.95);q.som('#6a3a20','b');q.ori(OL);f.atras(q)
    # platano en la mano
    q=f.ly();q.l([(20,29.4),(23.4,28),(24.8,24)],'#ffdc3a',[1,1.5,.7]);q.som('#e0a81e','b');q.b(24,22.2,25.2,23.4,'#7a5a1a');q.ori(OL);f.pon(q)
    return f
def susanoa():   # viborita blanca (Orochi)
    f=Fig('susanoa');C=('#ffffff','#ece6fa','#bdb0dc','#7a6aa8',OL);R='#d8323e'
    az=lambda q:(q.f.low[...,2].astype(int)-q.f.low[...,0]>14)
    traje(f,lambda q:q.mb(8.4,21,25,40)|q.mb(11,20.4,24,22),C,corte=lambda q:q.mb(-9,20.4,8.4,29.4),keep=lambda q:q.mb(23,20,40,29)|q.mb(-9,29.6,8.8,36),thr=.02,clean=lambda q:q.mb(11.6,20,23,37),
        barr=(lambda q:(q.me(18,28,3.4,8))&(q.Y>21),'#fff6d8','#e6d2a0'),pata=(lambda q:q.Y>=36,'#8a7ab8','#6a5a98'),mano=(lambda q:q.mb(8,28,12,31),'#8a7ab8','#6a5a98'))
    q=f.ly()
    for y in(24,26,28,30,32,34):q.b(14,y,22,y+.9,'#e6d2a0')
    enropa(f,q) if 0 else f.pon(q,f.up(f.fill&f.ly().me(18,28,3.4,8)))
    q=f.ly();q.b(11,22,12,31,'#7a6aa8').p([(17,33),(18.4,33),(18.4,38),(17,38)],OL);enropa(f,q)
    capucha(f,C,(18,11.8,11.4,12.2),(19.2,14.8,8.4,7.8),20.4)
    q=f.ly()
    for x,y in((9,9),(8,13),(12,4),(27,10)):q.p([(x-1.6,y),(x,y-1.9),(x+1.6,y),(x,y+1.9)],'#a48ed8')
    q.b(18,4,19,5,'#7a6aa8').b(20,4,21,5,'#7a6aa8');engorro(f,q)
    q=f.ly()
    for x in(14,21):q.b(x,1,x+3,4,'#ffd23a').b(x+1,1,x+2,4,'#1a1622')
    f.pon(q)
    q=f.ly();q.b(14,7,16,8,'#ffffff').b(14,8,15,10,'#ffffff').b(22,7,24,8,'#ffffff').b(23,8,24,10,'#ffffff');f.pon(q)
    q=f.ly();q.l([(19.6,5.4),(20.4,8.4)],R,.5).b(19,8,20,10,R).b(21,8,22,10,R);f.pon(q) if 0 else None
    q=f.ly();q.l([(15,35.4),(9,36),(3,35.4),(-.4,32.4),(1.6,29.4),(4.4,30.4)],'#ece6fa',[2,1.9,1.8,1.6,1.2,.5]);q.som('#bdb0dc','b');q.m(q.on&(((q.X+q.Y)//2)%3==0)&ero4(q.on),'#a48ed8');q.ori(OL);f.atras(q)
    return f
if __name__=='__main__':
    import sys
    L=sys.argv[1:] or ['sora','rin','thordis','zenobia','cipria','apolonia','adama','susanoa'];hojita([(n,globals()[n]()) for n in L],'a2.png',cols=4,z=6)
