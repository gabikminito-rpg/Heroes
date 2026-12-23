from a3 import *
def frente(f,m):t=f.orig.copy();t[~(m(f)&(t[...,3]>0))]=0;return t   # pieza original que vuelve al frente
def seg(f,P,w):
    r=np.zeros(f.X.shape,bool)
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        dx,dy=x1-x0,y1-y0;t=np.clip(((f.X-x0)*dx+(f.Y-y0)*dy)/(dx*dx+dy*dy),0,1);r|=np.hypot(f.X-x0-t*dx,f.Y-y0-t*dy)<=w
    return r
def lana():   # lobita feroz con su oveja
    f=Fig('lana');C=('#b2b8cc','#878ea6','#5e647c','#3c4156',OL)
    cay=frente(f,lambda f:f.box(28.7,8.4,36,14.8)|f.box(27.6,14,33.6,20.8)|seg(f,[(29,20),(24.4,36.6)],1.15)|f.box(26,21.6,30,25.6));ove=frente(f,lambda f:f.box(25.2,27,37,37)&~seg(f,[(29,20),(24.4,36.6)],1))
    az=(cay[...,2].astype(int)-cay[...,0]>18)&~f.box(28.8,14,34,21);cay[az]=0
    pel=lambda q:(q.X<15.6)&(q.Y<26)&(q.f.low[...,:3].min(-1)>175)&(q.f.low[...,2].astype(int)-q.f.low[...,0]<22)
    traje(f,lambda q:q.mb(4,20,27,40)&~((q.X<8)&(q.Y<26))&~((q.X<14.6)&(q.Y<21.6)),C,keep=pel,thr=.17,
        barr=(lambda q:q.mp([(15.4,20),(21,20),(21,25),(24,31),(24,32.4),(12.6,32.4),(13,30),(15.6,25)]),'#f6eee0','#d8c8b4'),pata=(lambda q:q.Y>=34.4,'#4a4f66','#34384c'),mano=(lambda q:q.mb(7.6,26.6,12.6,30.6),'#4a4f66','#34384c'))
    capucha(f,C,(18.2,10.4,11.8,12.4),(19.2,14,8.8,8.3),20,trim='#e6e8f2',hueco='#5e647c');suelto(f,lambda f:(f.X<11)&(f.Y>8.6))
    q=f.ly();q.e(19.4,3.8,3.6,2,'#f0ecea').e(12.6,3.4,2.4,2.6,'#f0ecea').e(26,3.4,2.2,2.6,'#f0ecea').e(19.4,2.6,1.4,.9,'#1a1622').l([(19.4,3),(19.4,4.8)],'#3c4156',.25);engorro(f,q)
    q=f.ly()
    for x,s in((12.6,1),(24,-1)):q.e(x+.6,1.7,1.5,1.3,'#ffd23a').e(x+.8,1.8,.55,1.2,'#1a1622').p([(x-1.6,-.6+(s<0)*1),(x+2.8,-.6+(s>0)*1),(x+2.8,.4+(s>0)*1),(x-1.6,.4+(s<0)*1)],'#5e647c')
    engorro(f,q)
    q=f.ly();q.p([(14.4,6.6),(16.4,6),(15.8,8.8)],'#ffffff').p([(22.6,6),(24.6,6.7),(23.4,8.9)],'#ffffff');q.ori('#3c4156');f.pon(q)
    for x,s in((10.6,-1),(26,1)):
        q=f.ly();q.p([(x-3.4,3),(x+s*1.6,-6.6),(x+3.6,2)],'#878ea6');q.som('#5e647c','i');q.p([(x-1.6,2),(x+s*1.1,-3.4),(x+2,1.6)],'#f0c8cc');q.ori(OL);f.atras(q)
    q=f.ly();q.l([(8,32),(2.4,34),(-1.6,31),(-3.4,26.6)],'#878ea6',[1.6,2.4,2.5,.7]);q.som('#5e647c','b');q.m(q.on&(q.Y<29.4),'#eceef6');q.ori(OL);f.atras(q)
    f.pon(cay);f.pon(ove)
    for x in(28.8,32.6):   # la oveja tambien se disfraza
        q=f.ly();q.p([(x-1.2,28.4),(x+.2,25),(x+1.4,28.2)],'#878ea6');q.p([(x-.4,28),(x+.2,26.4),(x+.7,28)],'#f0c8cc');q.ori(OL);f.pon(q)
    return f
def brisa():   # pinguina capitana
    f=Fig('brisa');C=('#5a70ac','#34467e','#22305c','#141c3a',OL)
    rojo=lambda q:(q.f.low[...,0].astype(int)-q.f.low[...,2]>70)&(q.f.low[...,1]<80)&(q.Y<24.4)&(q.X>8)
    far=frente(f,lambda f:f.box(3.8,26.6,9.9,36.6)&(f.orig[...,3]>0))
    ca=lambda q:q.mb(-1,19,5.6,33)|((q.X<8.6)&(q.Y<22.6))|((q.X>18.4)&(q.Y<22.4))
    # fleco: el de abajo se refleja hacia arriba donde estaba la gorra
    a=f.a;yy=lambda y:int(round((y+PAD)*f.k));y0=yy(9.9)
    for d in range(1,yy(9.9)-yy(5)):
        r=a[y0+d//1%int(1.6*f.k)].copy();h,s_,v=hsv(r);pi_=(v>.75)&(s_<.5);r[pi_]=(*K('#7a4630'),255);r[r[:,3]==0]=(*K('#5a3020'),255);a[y0-d]=r
    f.low[...]=f.low
    traje(f,lambda q:q.mb(4.6,19.6,21,40)&~ca(q),C,keep=lambda q:rojo(q)|q.mb(3,27,9.9,36.6),thr=.02,clean=lambda q:q.Y>0,
        barr=(lambda q:q.me(14,28.4,4.2,6.6)&(q.Y>22),'#ffffff','#d4def0'),pata=(lambda q:q.Y>=36,'#ffa03a','#d8701c'),mano=(lambda q:q.mb(5,25.4,8.6,27),'#34467e','#22305c'))
    q=f.ly();q.l([(9.4,22),(8.8,26.6)],'#141c3a',.25).l([(18.2,23),(18,28)],'#141c3a',.25).l([(13.6,31.6),(13.6,37)],'#141c3a',.4);f.pon(q,f.up(f.fill))
    capucha(f,C,(12.8,11,11.8,12),(13.8,15.4,8.6,7.2),20,trim=None);suelto(f,lambda f:(f.X<6)&(f.Y>16))
    q=f.ly();q.e(9.8,4.6,3.6,3.4,'#ffffff',.2).e(17.8,4.6,3.4,3.4,'#ffffff',-.2).b(8,6,20,8.2,'#ffffff');engorro(f,q)
    q=f.ly();q.p([(11.4,5),(13.8,3.6),(16.2,5),(13.8,7.4)],'#ffa83a').som('#d8701c','b');q.ori('#8a4410');engorro(f,q);ojos(f,(8.8,17),3.2,h=2);rub(f,(7,18.8),5.6,'#ff9aa8',h=.8)
    # gorra de capitana chiquita
    q=f.ly();q.p([(5.6,-1),(5,-4.4),(12,-7),(20,-5.4),(20.6,-1.6)],'#2c3a78').som('#1c2654','bi');q.b(6,-2,20.4,-1,'#ffd25a');q.p([(8,-1),(21.4,-1.2),(22,.6),(9,.8)],'#161c36');q.ori(OL);f.pon(q)
    q=f.ly();q.e(13.6,-3.8,1.2,1.2,'#ffd25a').l([(10.4,-4.4),(12.6,-3.6)],'#ffd25a',.35).l([(16.8,-4.4),(14.6,-3.6)],'#ffd25a',.35).b(13.2,-4.2,13.8,-3.6,'#fff6c8');f.pon(q)
    f.pon(far);return f
def astra():   # ajolota
    f=Fig('astra');C=('#ffd6e2','#ffabc6','#e67aa2','#a84472',OL);M='#e8407c'
    var=frente(f,lambda f:(f.box(2.4,-1,8.2,15.6)|(f.box(6.7,14.6,8.9,37.6)&((f.Y<30)|(f.orig[...,:3].max(-1)<90)))|f.box(6.6,26,10.2,30))&~((f.X>7.6)&(f.Y<4)))
    def pel(q):
        m=(q.f.low[...,:3].max(-1)>112)&(q.f.low[...,2].astype(int)-q.f.low[...,0]>8)&(((q.X<15.6)&(q.Y<25.6))|((q.X>22.4)&(q.Y<24.6))|((q.X>24.6)&(q.Y<30.2)))
        for _ in range(3):
            n=sum(np.roll(np.roll(m,a,0),b,1).astype(int) for a in(-1,0,1) for b in(-1,0,1));m=n>=5
        return m
    R=[(9,18.6),(24,18.6),(25.6,26),(24.8,29.6),(28,33),(27,36),(25.6,38),(7,38),(5,36.4),(5,32.6),(8,30),(8.6,26)]
    traje(f,lambda q:q.mp(R),C,keep=lambda q:pel(q)|q.mb(6,26,10.2,30),thr=.05,clean=lambda q:q.Y>0,
        barr=(lambda q:q.me(17.2,28,3.3,6.4),'#fff2f4','#f8ccd8'),pata=(lambda q:q.Y>=34.4,'#e67aa2','#b85480'),borde=1)
    q=f.ly();q.l([(22,21.4),(22.4,26),(21.6,30)],'#a84472',.25).l([(12.4,24.6),(12,29)],'#a84472',.25).l([(9,33.4),(13,34.6)],'#e67aa2',.4).l([(21,34),(25,32.4)],'#e67aa2',.4);enropa(f,q)
    capucha(f,C,(17,10,11.8,12.2),(17.8,13.2,8.8,8.3),18.6)
    suelto(f,lambda f:((f.X<8)|(f.X>25))&(f.Y>13.4))
    q=f.ly();q.l([(12.6,1.6),(14.4,3.2),(17.8,3.8),(21.2,3.2),(23,1.6)],'#a84472',.28).e(17,.9,.4,.35,'#a84472').e(18.8,.9,.4,.35,'#a84472')
    for x,y in((8,8),(9.6,5.6),(7.2,12),(26.6,8.4),(27,11),(8.8,15)):q.e(x,y,.55,.5,'#e67aa2')
    engorro(f,q);ojos(f,(10,23.6),.6);rub(f,(8.8,24.6),3,'#ff7aa8',w=2.2)
    for s,x in((-1,6.6),(1,27.6)):   # branquias
        for y,dx,dy in((4,4.6,-5.4),(8,6.6,-2.6),(12,6,1.6)):
            q=f.ly();P=[(x,y),(x+s*dx*.55,y+dy*.7),(x+s*dx,y+dy)];q.l(P,'#ff8ab4',[1,.8,.5])
            for t in(.3,.5,.7,.9):
                px,py=x+s*dx*t,y+dy*(t*.9+.1);q.e(px-s*.2,py-1,.6,1,M).e(px+s*.2,py+1.1,.6,1,M)
            q.l(P,'#ff9cc0',[.6,.5,.4]);q.ori(OL);f.atras(q)
    q=f.ly();q.p([(9,34),(3,36.4),(-4,33),(-6,27.6),(-1,29.4),(4,29.6),(10,30)],M);q.som('#b02a60','b');q.l([(9,32.6),(3,33),(-4.6,28.8)],'#ffabc6',[1.7,1.4,.5]);q.ori(OL);f.atras(q)
    f.pon(var);return f
def garra():   # osita polar (berserker)
    f=Fig('garra');C=('#ffffff','#eef4fa','#bccbe0','#7e90b0',OL)
    h,s_,v=hsv(f.low);piel=(h>14)&(h<34)&(s_>.38)&(s_<.72)&(v>.62)
    ma=lambda q:q.ml([(15.6,32),(20.4,26),(27,18)],1.35)
    hac=frente(f,lambda f:f.box(21.8,16.8,34,29)&~((f.X<23.6)&(f.Y<19.4)))
    traje(f,lambda q:q.mb(9.4,19.6,23.4,40),C,keep=lambda q:piel&(q.Y<30)&(q.Y>22.6)&(q.X>19.4)|ma(q)&(q.Y<33)|q.mb(21.8,17,34,28.4),thr=.12,clean=lambda q:q.Y<35,
        barr=(lambda q:q.mb(12,27.4,20,28.4),'#c8323e','#94202e'),pata=(lambda q:q.Y>=35,'#eef4fa','#bccbe0'),borde=1)
    q=f.ly();q.l([(13,22),(12.4,26),(15,27)],'#7e90b0',.25).l([(15.2,30.6),(15.6,35)],'#7e90b0',.3).l([(17,21),(18.4,24)],'#7e90b0',.25);enropa(f,q);q=f.ly();q.p([(10.4,19.6),(23,19.6),(21,22.6),(19.6,21.6),(17.6,23.4),(15.4,21.8),(13,23.4),(12,21.6)],'#c8323e').som('#94202e','b');q.ori(OL);f.pon(q,f.up(f.low[...,3]>0)&~f.up(q.Y<19.6))
    q=f.ly()
    for x in(11,12.6,18.4,20,21.4):q.b(x,37,x+.5,38,'#34384c')
    f.pon(q,f.up(f.fill))
    capucha(f,C,(16.8,10,12,12.2),(17.8,13.8,9,8.2),20);suelto(f,lambda f:(f.X<9)&(f.Y>8.6))
    q=f.ly();q.e(17.8,3.4,3.4,2.1,'#ffffff').e(17.8,2.3,1.4,.9,'#1a1622').l([(17.8,2.6),(17.8,4)],'#34384c',.25).l([(16.4,4.4),(17.8,4),(19.2,4.4)],'#34384c',.25);q.e(17.8,3.6,3.4,2.1,'#dce6f2') if 0 else None;engorro(f,q);ojos(f,(11.6,22.4),1);rub(f,(9.8,23.6),3.2,'#ffb0bc',w=2)
    for x in(8,26):
        q=f.ly();q.e(x,-.4,3.1,3,'#eef4fa');q.som('#bccbe0','i');q.e(x+.2,.1,1.7,1.7,'#9ab0d0');q.ori(OL);f.atras(q)
    q=f.ly();q.b(12.6,16.6,15,17.1,'#d8323e').b(12.8,17.7,14.8,18.2,'#d8323e').b(21,16.6,23.2,17.1,'#d8323e').b(21.2,17.7,23,18.2,'#d8323e');f.pon(q,f.up(piel))
    q=f.ly();q.e(8.6,33,2.4,2.1,'#eef4fa');q.som('#bccbe0','bi');q.ori(OL);f.atras(q)
    f.pon(hac);return f
def ovillo():   # gatita calico
    f=Fig('ovillo');C=('#ffffff','#fff6ec','#e2ccc0','#a88478',OL);NA='#f49a3e';NG='#4a3a44'
    bas=frente(f,lambda f:f.box(0,6,7.9,35.4)&~((f.X<6.4)&(f.Y>16.6)&~f.box(5,16,8,27))|f.box(6.6,24.6,11.4,27.4))
    bola=frente(f,lambda f:f.box(18.6,19,31.4,32.4)&~f.box(27.4,19.6,34,27.6)&~f.box(29,10,34,30.6)|f.box(17.8,28,20,30.6))
    R=[(11,19.4),(25,19.4),(25.4,31),(24.6,34.6),(23.4,37.6),(12,37.6),(11,34.6),(11,28),(9.4,27),(9.6,22)]
    lil=lambda q:(q.f.low[...,2].astype(int)-q.f.low[...,1]>22)&(q.f.low[...,2]>150)&(q.f.low[...,0].astype(int)-q.f.low[...,2]<6)
    traje(f,lambda q:q.mp(R),C,keep=lambda q:lil(q)|q.mb(6.6,24.6,11.4,27.4),thr=.14,clean=lambda q:q.mb(12,24,25,34),
        barr=(lambda q:q.me(16.8,28,3.2,5),'#ffffff','#f0dcd0'),pata=(lambda q:q.Y>=35.2,'#fff6ec','#e2ccc0'))
    q=f.ly();q.e(12.4,32,2.6,2.4,NA).e(22.4,33.6,2.8,1.8,NG).e(12,23,1.8,1.8,NG);enropa(f,q)
    capucha(f,C,(17.2,10.2,11.6,12.2),(18.4,13.6,8.9,8.4),19.4,trim='#ffc8d2');suelto(f,lambda f:((f.X<8)|(f.X>25.6))&(f.Y>15))
    q=f.ly();q.e(10.6,2.6,4.6,4.6,NA).e(25.6,3,4,4.4,NG).e(7,13,2.4,4,NG).e(28,12,2,3,NA).e(18.4,3.6,2.6,1.6,'#ffffff').p([(17.6,2.4),(19.2,2.4),(18.4,3.4)],'#ff7a94').l([(17,4.2),(18.4,3.8),(19.8,4.2)],'#a86a6a',.25);engorro(f,q);ojos(f,(12.4,22.6),1)
    q=f.ly()
    for s,x in((-1,11.6),(1,25.2)):q.l([(x,3.8),(x+s*2.6,3.4)],'#7a5a58',.22).l([(x,4.8),(x+s*2.4,5)],'#7a5a58',.22)
    engorro(f,q)
    for x,s,c,c2 in((9.6,-1,NA,'#cc6e1e'),(25,1,NG,'#30242c')):
        q=f.ly();q.p([(x-3.6,2.6),(x+s*1.8,-5.6),(x+3.6,1.6)],c);q.som(c2,'i');q.p([(x-1.6,1.8),(x+s*1.3,-2.6),(x+2,1.4)],'#ffc8d2');q.ori(OL);f.atras(q)
    q=f.ly();q.b(14.4,19.2,21.6,20.4,'#2aa0a0').e(18,21.4,1.4,1.4,'#ffd24a').b(17.7,21.4,18.3,22.6,'#8a5a14');q.ori(OL);f.pon(q)
    q=f.ly();q.l([(23,33),(28,34.4),(32.6,32.6),(34,28),(32.6,24)],'#fff6ec',[1.4,1.4,1.4,1.3,1.1]);q.som('#e2ccc0','b');q.m(q.on&(((q.Y>30)&(q.X>30))|(q.Y<26)),NA);q.ori(OL);f.atras(q)
    f.pon(bola);f.pon(bas);return f
def brigid():   # narval
    f=Fig('brigid');C=('#c8e6fa','#8cc0e6','#5c90c0','#365e90',OL)
    esp=lambda f:seg(f,[(7,29.4),(27,33.2)],.62)|f.box(3.4,26.6,9.4,31.4)
    es=frente(f,esp);car=frente(f,lambda f:f.box(18.4,21.4,25,31.2)&~((f.X<19.4)&(f.Y<22.6)))
    traje(f,lambda q:q.mb(6.2,18.8,21,40)&~q.mb(-2,18,6.8,27)&~((q.X>20)&(q.Y<21)),C,keep=lambda q:q.ml([(7,29.4),(27,33.2)],.62)|q.mb(3.4,26.6,9.4,31.4)|q.mb(18.6,21.4,25,31.2),thr=.16,clean=lambda q:q.mb(12.6,19.6,18.4,30),
        barr=(lambda q:q.me(15.2,24.6,2.9,5.2),'#ffffff','#d2e4f4'),pata=(lambda q:q.Y>=34,'#5c90c0','#40709e'))
    capucha(f,C,(14,10.2,11.8,12.2),(15.2,13.6,8.9,8.5),19.6);suelto(f,lambda f:(f.X<6.4)&(f.Y>14))
    q=f.ly()
    for x,y,r in((5.6,6,.8),(4,10,.7),(7,3,.6),(3.6,14,.8),(6,9,.5),(24,7,.7),(25,11,.6),(9.4,.6,.6),(20.6,-.4,.6)):q.e(x,y,r,r*.9,'#5c90c0')
    q.e(15.2,3.8,4.2,1.9,'#ffffff').l([(12.6,3.2),(15.2,4.2),(17.8,3.2)],'#365e90',.25);engorro(f,q);ojos(f,(8.8,20),1.2);rub(f,(7.2,21.2),3.6,'#ff9ab4')
    q=f.ly();q.p([(13.2,1),(18.6,-12.6),(17.4,1)],'#fff0c4')   # cuerno en espiral
    for k in range(5):y=-.8-k*2.4;x=15.4+(-y)*.235;q.l([(x-1.8+k*.3,y+.4),(x+1.7-k*.3,y-1)],'#d8a850',.3,solo=1)
    q.som('#e8c880','i');q.ori(OL);f.pon(q)
    q=f.ly();q.b(20.6,-12,21.2,-9.4,'#ffffff').b(19.6,-11,22.2,-10.4,'#ffffff').b(12.6,-7.6,13.1,-5.8,'#ffffff').b(12,-7,13.7,-6.5,'#ffffff');f.pon(q)
    q=f.ly();q.l([(8,33.6),(3,34),(-.6,31),(-1.6,27.6)],'#8cc0e6',[1.9,1.9,1.5,1]);q.p([(-1.6,29),(-7.4,27.6),(-7.8,24.4),(-4,24),(-1.6,26.2),(.8,24),(4.6,24.4),(4,27.6)],'#8cc0e6');q.som('#5c90c0','b');q.ori(OL);f.atras(q)
    f.pon(car);f.pon(es);return f
if __name__=='__main__':
    import sys
    L=sys.argv[1:] or ['lana','brisa','astra','garra','ovillo','brigid'];hojita([(n,globals()[n]()) for n in L],'a4.png',cols=3,z=None)
