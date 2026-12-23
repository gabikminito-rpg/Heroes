from kg import *
OL='#161a24'
def ojos(f,xs,y,c='#1a1622',b='#ffffff',w=2,h=2,br=1):
    q=f.ly()
    for x in xs:q.b(x,y,x+w,y+h,c)
    f.pon(q)
    if br:
        q=f.ly(1)
        for x in xs:q.b(x+(.5 if f.k==2 else .35),y+.02,x+(1 if f.k==2 else .85),y+.52,b)
        f.pon(q)
def oreja(f,x,y,rx,ry,a,c,s,dn=None,ol=OL,dx=0,dy=.6,k=.55):
    q=f.ly();q.e(x,y,rx,ry,c,a);q.som(s,'i')
    if dn:q.e(x+dx,y+dy,rx*k,ry*k,dn,a)
    q.ori(ol);f.atras(q)
def cola(f,P,W,c,s,ol=OL,ray=None,pun=None,luz=None):
    q=f.ly();q.l(P,c,W);q.som(s,'b')
    if luz:q.m(q.on&~dil4(~q.on)&(np.roll(q.on,1,0))&~np.roll(ero4(q.on),1,0)&0>0,luz)
    if ray:ray(q)
    if pun:pun(q)
    q.ori(ol);f.atras(q);return q
def rub(f,xs,y,c='#ff9aa8',w=2,h=1):   # rubor en los cachetes
    q=f.ly()
    for x in xs:q.b(x,y,x+w,y+h,c)
    f.pon(q)
def pip():   # mapache
    f=Fig('pip');C=('#b9c0d0','#949cb0','#6f768c','#4a4f64',OL)
    traje(f,lambda q:(q.Y>=19)&~q.mb(-9,14,4,27)|q.mb(3,21,9,31),C,keep=lambda q:q.mb(17,20,30,29)|q.mb(0,16,4,27)|q.mb(18,16,24,22),thr=.13,
        barr=(lambda q:q.me(12.6,25.6,3.4,4.6)&(q.X>9.3),'#eef0f6','#c9cedd'),clean=lambda q:q.mb(5,21,17,33)&~q.mb(9,29,20,40)&~q.mb(8,21,9,28),pata=(lambda q:q.Y>=33,'#3c4154','#2a2e3e'),mano=(lambda q:q.mb(3,28,8,30),'#3c4154','#2a2e3e'))
    capucha(f,C,(11.6,10,12.4,12.4),(12.7,13.2,9.1,8.7),20,trim='#dfe3ee')
    # antifaz, cejas y hocico
    q=f.ly();q.e(9.6,1.2,3,1.9,'#3c4154',-.25).e(17,1.2,2.8,1.9,'#3c4154',.25).e(13.3,2.6,2.7,1.8,'#f4f6fb').b(8,-1,11,0,'#f4f6fb').b(15.5,-1,18.5,0,'#f4f6fb').b(12.5,1.4,14.5,2.4,'#1a1622');f.pon(q,f.up(f.H_))
    ojos(f,(9,16),1)
    for x,a in((4.6,-.5),(19.6,.5)):oreja(f,x,-1.6,2.9,3.2,a,'#949cb0','#6f768c','#3c4154',k=.6,dy=.5)
    cola(f,[(5,32),(1,31.5),(-2.6,28.5),(-4,24.6)],[1.6,2.3,2.7,1.7],'#949cb0','#6f768c',ray=lambda q:[q.m(q.on&q.me(5,32,r,r)&~q.me(5,32,r-1.9,r-1.9),'#3c4154') for r in(4.6,8.4,12.4)])
    return f
def nori():   # conejita
    f=Fig('nori');C=('#ffffff','#fbeef2','#e6c6d2','#c08aa0',OL)
    traje(f,lambda q:q.mb(6,20,25,40),C,keep=lambda q:q.mb(16.5,24,20,27.2)|q.mb(24.6,14,40,30)|q.mb(-9,9,6.6,30),thr=.125,clean=lambda q:q.mb(9,20,22,32)&~q.mb(9,27,22,28),
        barr=(lambda q:q.me(15.5,28.5,3.6,3)&(q.Y>27),'#ffc9d6','#f0a4b8'),pata=(lambda q:q.Y>=34,'#ffb0c4','#e888a4'),mano=(lambda q:q.mb(14,23,16.6,28)|q.mb(20,22,23,28),'#ffb0c4','#e888a4'))
    col=lambda f:(f.X<9)&(f.Y>3)|(f.X>23.6)&(f.Y>3)
    capucha(f,C,(16.3,9.6,10.4,11.6),(16.9,12.6,7.6,8),20,trim='#ffc9d6',keep=col)
    q=f.ly();q.b(16.6,2.2,18.2,3.2,'#ff8aa6');f.pon(q,f.up(f.H_));ojos(f,(12.6,20),1);rub(f,(10.6,21.8),3,'#ffb0c4')
    for x,a,t in((11.4,-.16,0),(21.2,.22,1)):
        q=f.ly();q.e(x,-5.6,2.3,6.4,'#fbeef2',a);q.som('#e6c6d2','i');q.e(x+.1,-4.8,1.1,4.6,'#ffa6bc',a);q.ori(OL);f.atras(q)
    q=f.ly();q.e(6.4,30.4,2.9,2.9,'#ffffff').e(3.9,30,1.5,1.5,'#ffffff').e(5.6,27.9,1.6,1.4,'#ffffff').e(5.4,32.6,1.6,1.4,'#ffffff');q.som('#e6c6d2','bi');q.ori(OL);f.atras(q)
    return f
def kiko():   # shiba
    f=Fig('kiko');C=('#ffc070','#f0983c','#c86c22','#8a4416',OL)
    traje(f,lambda q:q.mb(3,20,20,40),C,keep=lambda q:q.mb(19,19,30,31)|q.mb(-9,14,6.2,25.5)|q.mb(11,23.9,15.2,26.1)&(q.f.low[...,0]>150)&(q.f.low[...,1]<90),thr=.12,clean=lambda q:q.mb(6,21,19,33)&~q.mb(8,21,9,29),
        barr=(lambda q:q.me(13,26,3.5,5.2),'#fff4e0','#ecd2ac'),pata=(lambda q:q.Y>=34,'#fff4e0','#ecd2ac'),mano=(lambda q:q.mb(3,28,7,31),'#fff4e0','#ecd2ac'))
    capucha(f,C,(12.4,10.6,11.6,12.6),(13.6,13.8,8.5,8.2),20,trim='#fff4e0')
    q=f.ly();q.e(9.2,3.6,3,2,'#fff4e0').e(18.6,3.6,2.8,2,'#fff4e0').e(14,3.6,3,2.1,'#fff4e0').b(9.6,-.6,11.2,.4,'#fff4e0').b(16.8,-.6,18.4,.4,'#fff4e0').b(13.2,2.2,15,3.4,'#1a1622');f.pon(q,f.up(f.H_));ojos(f,(9,17),1)
    for x,s in((5.6,-1),(19.6,1)):
        q=f.ly();q.p([(x-3,1.5),(x+s*1.4-.2,-5.4),(x+3.4,1.5)],'#f0983c');q.som('#c86c22','i');q.p([(x-1.3,1),(x+s*1-.1,-2.8),(x+1.7,1)],'#fff4e0');q.ori(OL);f.atras(q)
    # moño rojo de siempre, ahora en la oreja
    q=f.ly();q.p([(-1.4,2.6),(2.4,5),(-1.4,7.6)],'#e0363c').p([(6.4,2.6),(2.6,5),(6.4,7.6)],'#e0363c');q.som('#a81e2c','b');q.b(2,4,4,6,'#ff7a78');q.ori(OL);f.pon(q)
    # cola enroscada
    q=f.ly();q.l([(6,31),(2.5,31.5),(-.6,29.6),(-.4,26.6),(2.4,26.2),(3,28.4)],'#f0983c',[1.4,2,2.1,2,1.7,1.1]);q.som('#c86c22','b');q.e(2.6,27.4,1.3,1.1,'#fff4e0');q.ori(OL);f.atras(q)
    return f
def yuzu():   # capibara con un yuzu en la cabeza
    f=Fig('yuzu');C=('#c99a68','#a8764a','#825434','#573520',OL)
    traje(f,lambda q:q.mb(3,20,20,40),C,keep=lambda q:q.mb(11.2,23,18,28)&(q.X<17.6),thr=.115,clean=lambda q:q.mb(4,21,18,34)&~q.mb(9,22,10,29)&~q.mb(9,31.8,12,40),
        barr=(lambda q:q.me(12,28.2,3.8,3.4)&(q.Y>27.4),'#dcb78a','#b98e60'),pata=(lambda q:q.Y>=35,'#5c3a26','#432818'),mano=(lambda q:q.mb(9.6,24,11.4,28)|q.mb(16.8,24,19,28),'#5c3a26','#432818'))
    capucha(f,C,(11.4,10.6,11.8,11.8),(12,14.6,8.4,7),20,trim=None)
    # hocico ancho de capibara
    q=f.ly();q.e(13,4.6,4.8,2.9,'#c99a68').b(10,2.6,11.2,3.6,'#573520').b(14.8,2.6,16,3.6,'#573520').b(12.4,4.8,13.6,6.8,'#573520').b(10.6,6,15.4,6.9,'#573520');f.pon(q,f.up(f.H_));ojos(f,(6,18),1,c='#2a1a14')
    for x,a in((3.4,-.6),(18.8,.6)):oreja(f,x,.2,1.7,1.9,a,'#a8764a','#825434','#573520',k=.5,dy=.2)
    # el yuzu
    q=f.ly();q.e(11.4,-2.6,3.6,3.1,'#ffd23a').som('#e8a01e','bi').b(9.4,-4.4,10.4,-3.4,'#fff4a0').b(12.6,-2,13.6,-1,'#e8a01e').b(10.4,-1.4,11.4,-.4,'#e8a01e');q.ori(OL);f.pon(q)
    q=f.ly();q.p([(11.4,-5),(13,-8),(16.6,-8),(15,-5.2)],'#5cb84a').b(10.6,-6.6,11.7,-5,'#6a4a20');q.som('#38883a','b');q.ori(OL);f.pon(q)
    return f
def tama():   # koala
    f=Fig('tama');C=('#d3d0e4','#a9a6c2','#807c9e','#565272',OL)
    traje(f,lambda q:q.mb(3,20,20,40)&(q.X<19),C,keep=lambda q:q.mb(18.5,20,30,30),thr=.115,clean=lambda q:q.mb(4,21,18,33)&~q.mb(8,22,9,30),
        barr=(lambda q:q.me(13.4,26,3.3,4.6),'#f6f4fc','#cfcbe2'),pata=(lambda q:q.Y>=34,'#565272','#403c5a'),mano=(lambda q:q.mb(4,28,8,30),'#565272','#403c5a'))
    capucha(f,C,(12.4,11.2,11.4,11.8),(13.4,14,8.6,8),20,trim=None)
    q=f.ly();q.e(13.6,2.9,1.7,2.4,'#3a3650');q.b(13,1.2,14,2.2,'#7a769a');f.pon(q,f.up(f.H_));ojos(f,(9,17),2);rub(f,(7.4,18.6),4.4,'#f0a8c8')
    for x,s in((2.2,-1),(22.4,1)):
        q=f.ly();q.e(x,2,4.6,4.4,'#a9a6c2').e(x-s*.3-1.6,5,1.8,1.6,'#a9a6c2').e(x+1.8,5,1.6,1.6,'#a9a6c2');q.som('#807c9e','bi');q.e(x+.2,2.4,2.7,2.7,'#f6d6ec').e(x+.4,3,1.6,1.6,'#e8a8d0');q.ori(OL);f.atras(q)
    return f
def mika():   # ranita
    f=Fig('mika');C=('#a4e070','#6cc048','#449234','#286428',OL)
    traje(f,lambda q:q.mb(3,20,22,40),C,keep=lambda q:q.mb(4,27.4,9,30.2),thr=.125,clean=lambda q:q.mb(5,21,20,33)&~q.mb(8,22,9,27)&~q.mb(17,22,18,30),
        barr=(lambda q:q.me(13.4,28.4,3.8,2.7)&(q.Y>25.6),'#f2fbd0','#c8e09a'),pata=(lambda q:q.Y>=33,'#ffb84a','#d8862a'),mano=(lambda q:q.mb(18,28,20,31),'#ffb84a','#d8862a'))
    capucha(f,C,(12,10.8,12,12),(13.3,13.8,9,8.3),20,trim='#d8f4a0')
    q=f.ly();q.b(9,3,18,4,'#286428').b(8,2,9,3,'#286428').b(18,2,19,3,'#286428').b(12,1,13,2,'#286428').b(15,1,16,2,'#286428');f.pon(q,f.up(f.H_));rub(f,(6,19.4),2.6,'#ff9a9a')
    for x in(6.4,19.4):
        q=f.ly();q.e(x,-1.6,3.5,3.5,'#6cc048');q.som('#449234','bi');q.e(x+.2,-1.8,2.3,2.3,'#ffffff').e(x+.5,-1.6,1.4,1.7,'#1a1622');q.b(x,-3,x+1,-2,'#ffffff');q.ori(OL);f.pon(q)
        q=f.ly();q.e(x,1.4,3.2,1.6,'#6cc048');f.pon(q,f.up(f.H_))
    q=f.ly();q.l([(17,21.4),(7,28.6)],'#9a5a34',.62);enropa(f,q)
    # estrella de siempre
    q=f.ly();q.bm(3,5,["..y..",".yyy.","yyyyy",".yyy.",".y.y."],dict(y='#ffe25a'));q.ori(OL);f.pon(q)
    return f
if __name__=='__main__':hojita([(n,globals()[n]()) for n in('pip','nori','kiko','yuzu','tama','mika')],'a1.png',cols=3)
