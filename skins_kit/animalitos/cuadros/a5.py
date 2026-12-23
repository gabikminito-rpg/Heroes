from a4 import *
def ojo_g(f,x,y,c1='#1a1622',w=2,h=3):ojos(f,(x,),y,c=c1,w=w,h=h)
def lubu():   # potrilla roja con riendas (Liebre Roja)
    f=Fig('lubu');C=('#f2665c','#d03a3a','#962230','#561220',OL);N='#2a2028';CR='#fff0dc';M,M2='#fff0c8','#dcb070';OR,OR2='#ffc83a','#b87a18'
    traje(f,lambda q:q.mb(7,25,25,43),C,thr=.03,clean=lambda q:q.mb(3,26,30,38)&~q.mb(10,29,11,35)&~q.mb(21,29,22,35)&~q.mb(15.4,37,16.6,43),
        barr=(lambda q:q.me(16,30.6,3.4,4),CR,'#e4c8a4'),pata=(lambda q:q.Y>=38,'#4a3844',N),mano=(lambda q:q.mb(7,31,11,34)|q.mb(21,31,25,34),'#4a3844',N))
    q=f.ly();q.b(10,34,22,35.4,OR).b(15,33.6,17.4,36,'#ffe88a').b(10,27,11,34,'#962230').b(21,28,22,34,'#962230').b(8,26,9,31,'#962230');enropa(f,q)
    capucha(f,C,(15.2,15.6,11.2,12),(16.8,19.2,8.7,7.6),25,trim=None)
    # cabeza de caballo de perfil arriba de la capucha, viendo a la derecha
    q=f.ly();q.p([(6.4,12),(6.6,4),(9.4,-.6),(14,-1.6),(18.6,.4),(25.4,3.2),(29,5.2),(30.2,8),(29,10.6),(25.4,11.2),(20.6,9.8),(16.4,11),(11,13)],C[1])
    q.m(q.on&q.mp([(12,-2),(18.6,.4),(25,3),(24,4.6),(17,1.8),(12,0)]),C[0]);q.som(C[2],'b')
    q.m(q.on&(q.X>25),CR);q.m(q.on&(q.X>25)&(q.Y>9.6),'#e4c8a4');q.p([(14,-1.6),(17.6,-.2),(20.4,3.4),(18.4,3)],CR,solo=1)
    q.b(27,6,28,8,'#7a4438').b(26,9,30,10,'#a86a58',solo=1)
    q.ori(OL);f.pon(q,~((f.X<13)&(f.Y>8.4)))
    q=f.ly();q.l([(23.4,2.6),(22.8,10.6)],OR,.55).l([(23,6.6),(13,7.4)],OR,.5).l([(12.4,-.6),(12.6,9)],OR,.5).b(22,6,24,8,'#ffe88a').b(12,7,14,9,'#ffe88a');f.pon(q,f.up((f.ly().mp([(6.4,12),(6.6,4),(9.4,-.6),(14,-1.6),(18.6,.4),(25.4,3.2),(29,5.2),(30.2,8),(29,10.6),(25.4,11.2),(20.6,9.8),(16.4,11),(11,13)]))))
    ojos(f,(16,),3,w=2,h=3)
    # crin por la nuca
    q=f.ly();q.p([(13,-1),(9.6,-3.4),(6.4,-1),(5,-1.4),(4.4,2.4),(2,3.4),(3,6.6),(.4,8.6),(2,11.4),(-.4,14),(1.8,16),(0,19.4),(2.6,20.4),(2,23.4),(5.6,24),(6.4,19),(5.6,13),(7.4,7),(10.4,2.4)],M);q.som(M2,'b')
    for P in([(9,-1),(5.4,4),(4,9)],[(6.4,5),(3.4,12),(4.4,20)],[(4,7),(1.6,14)]):q.l(P,M2,.42,solo=1)
    q.ori(OL);f.pon(q)
    q=f.ly();q.p([(12,-2.6),(15,-3),(18.4,.4),(17.4,2.4),(15,.6),(13,1)],M);q.som(M2,'b');q.ori(OL);f.pon(q)
    for x,b in((15,'#962230'),(10.8,'#d03a3a')):
        q=f.ly();q.p([(x-2,0),(x-1.8,-3),(x+.2,-8),(x+1.8,-3),(x+2,0)],b);q.som('#962230' if b!='#962230' else '#701626','i')
        if x<12:q.p([(x-.8,0),(x+.2,-5),(x+1,0)],'#ffb0a0')
        q.ori(OL);f.pon(q,f.Y<(-.6 if x<12 else -1.6))
    # cola larga
    q=f.ly();q.l([(10,34),(5,31.6),(.6,33),(-2,37),(-1.4,41)],M,[1.2,2,2.6,2.4,.7]);q.som(M2,'b');q.l([(7,32.4),(2,34),(-.4,39.6)],M2,.45);q.l([(4,31),(-.6,33.4),(-2.6,37)],'#ffffff',.4,solo=1);q.ori(OL);f.atras(q)
    return f
def cipria():   # flamenquita: cuello y cabeza de flamenco arriba de la capucha
    f=Fig('cipria');P,P1,P2,P3='#ff8a9c','#ffb8c0','#dc5a78','#98304e';C=(P1,P,P2,P3,OL)
    traje(f,lambda q:q.mb(4,20,23,40)&~((q.mb(-9,19,7.4,25.4)|q.mb(19.4,19,40,25.4))),C,thr=.14,clean=lambda q:q.mb(9,21,20,34),
        barr=(lambda q:q.me(14.8,25.6,3.2,4),'#ffe0dc','#f8b4b8'),pata=(lambda q:q.Y>=34,P2,'#b03a58'),mano=(lambda q:q.mb(3,26,8,30)|q.mb(20,26,24,30),'#ffe4d6','#ecc0a8'))
    q=f.ly()   # faldita de plumas
    for x in range(7,24,3):q.e(x+.5,31.6,2,1.7,P1)
    q.som(P2,'b');enropa(f,q)
    ro=f.a.copy();ro[~(f.box(3,3,9,10)|f.box(19.6,3,25,10))|((ro[...,0].astype(int)-ro[...,1]<60)&(ro[...,:3].mean(-1)>60))]=0
    capucha(f,C,(14.4,10.2,11.6,11.6),(15.4,13.6,8.5,8.7),20,trim='#ffe0dc')
    q=f.ly()   # plumitas en la capucha
    for x,y in((9,2),(13,.6),(17,.6),(21,2),(6,12),(5,16)):q.b(x,y,x+2,y+1,P1).b(x,y+1,x+1,y+2,P1)
    engorro(f,q);f.pon(ro)
    for s,x in((-1,6),(1,23)):   # alas
        q=f.ly()
        for a,r in((-1.1,8.4),(-.75,8.8),(-.4,8),(-.05,6.4)):q.l([(x,28.4),(x+s*cos(a)*r,28.4+sin(a)*r)],P,[1.6,.8])
        q.m(q.on&(np.hypot(q.X-x,q.Y-28.4)>7),'#3a2438');q.m(q.on&(np.hypot(q.X-x,q.Y-28.4)<4),P1);q.som(P2,'b');q.ori(OL);f.atras(q)
    # cuello en S y cabeza
    q=f.ly();q.l([(13.4,0),(9.6,-2.4),(9.4,-5.6),(12.4,-7.4),(14.4,-9)],P,[1.7,1.4,1.3,1.3,1.5]);q.e(14.6,-9.2,2.5,2.1,P);q.som(P2,'b')
    q.p([(16.4,-10.6),(19.4,-10),(20.8,-8),(20.4,-5.6),(18.6,-5.4),(17.6,-7.4),(16.2,-7.6)],'#fff2e0');q.m(q.on&(q.X>17.6)&(q.Y>-8),'#2a2030');q.ori(OL);f.pon(q)
    q=f.ly();q.b(14,-10,16,-8,'#fff4b0').b(15,-10,16,-8,'#1a1622');f.pon(q)
    q=f.ly();q.p([(10,20.4),(14.4,22.4),(10,24.4)],'#ffffff').p([(19,20.4),(14.6,22.4),(19,24.4)],'#ffffff');q.som('#d8d4e8','b');q.b(14,21,15.4,23.6,'#ffcf4a');q.ori(OL);f.pon(q)
    return f
def susanoa():   # cobrita (Orochi)
    f=Fig('susanoa');C=('#efe6ff','#cdb8f4','#9c80d4','#5c4496',OL);D='#7e5cc4';R='#e0323e';Y1,Y2='#fff2c4','#e8cc88'
    tor=lambda q:q.me(18,28,3.4,8)
    traje(f,lambda q:q.mb(8.4,21,25,40)|q.mb(11,20.4,24,22),C,corte=lambda q:q.mb(-9,20.4,8.4,29.4),keep=lambda q:q.mb(23,20,40,29)|q.mb(-9,29.6,8.8,36),thr=.02,clean=lambda q:q.mb(11.6,20,23,37),
        barr=(lambda q:tor(q)&(q.Y>21),Y1,Y2),pata=(lambda q:q.Y>=36,D,'#5c4496'),mano=(lambda q:q.mb(8,28,12,31),D,'#5c4496'))
    q=f.ly()
    for y in(24,26,28,30,32,34):q.b(14,y,22,y+.9,Y2)
    f.pon(q,f.up(f.fill&f.ly().me(18,28,3.4,8)))
    q=f.ly();e=(((np.floor(q.X)+np.floor(q.Y))%4==0)&(np.floor(q.Y)%2==0))   # escamas
    q.m(e&~tor(q),C[2]);
    for x,y in((13,24),(13,29),(13,34),(23,25),(23,31),(10,25)):q.p([(x-1,y),(x+.5,y-2),(x+2,y),(x+.5,y+2)],D)
    f.pon(q,f.up(f.fill&~tor(q)));q=f.ly();q.b(11,22,12,31,C[3]).p([(17,33),(18.4,33),(18.4,38),(17,38)],OL);enropa(f,q)
    capucha(f,C,(18.4,11.6,11,12.4),(19.2,15.2,8.4,7.4),20.4)
    # cuello abierto de cobra
    q=f.ly();q.p([(9,3),(3,6.4),(1.6,12),(4,17.4),(10,21.4),(27,21.4),(33.4,17.4),(35.6,12),(34,6.4),(28,3)],C[1]);q.som(C[2],'bi')
    q.p([(8,6),(5,8.4),(4,12),(6,16.4),(10,19.4),(27,19.4),(31.4,16.4),(33.2,12),(32,8.4),(29,6)],Y1)
    for y in(8,11,14,17):q.m(q.on&(q.Y>=y)&(q.Y<y+1)&q.mp([(8,6),(5,8.4),(4,12),(6,16.4),(10,19.4),(27,19.4),(31.4,16.4),(33.2,12),(32,8.4),(29,6)]),Y2)
    q.ori(OL);f.atras(q)
    q=f.ly()
    for x,y in((18.5,-1),(13,8),(10,11),(9.4,15),(27,9)):q.p([(x-1.6,y),(x,y-1.9),(x+1.6,y),(x,y+1.9)],D)
    q.m(e&(q.Y<16)&~q.mb(12,0,26,7),C[2]);q.b(18,4,19,5,C[3]).b(20,4,21,5,C[3]);engorro(f,q)
    q=f.ly()
    for x,s in((13,0),(22,1)):q.b(x,1,x+3,4,'#ffd23a').b(x+1,1,x+2,4,'#1a1622').b(x+(2 if s==0 else 0),0.9,x+(3 if s==0 else 1),2,'#ffd23a').b(x-(.0),0,x+3,1,C[3])
    f.pon(q)
    q=f.ly();q.b(14,8,16,9,'#ffffff').b(14,9,15,11,'#ffffff').b(23,8,25,9,'#ffffff').b(24,9,25,11,'#ffffff');f.pon(q)
    q=f.ly();q.b(19,6,20,9,R).b(18,9,19,11,R).b(20,9,21,11,R);f.pon(q)   # lengua
    # cola gruesa enroscada
    q=f.ly();q.l([(18,35.4),(10,36),(3,35.4),(-2,32.6),(-2.4,28),(1.4,25.6),(4.6,27.6),(3.4,30.4)],C[1],[2.2,2.4,2.4,2.2,1.9,1.5,1.1,.4]);q.som(C[2],'b')
    for x,y in((9,35.6),(4.4,35),(0,33.4),(-2.2,29.6),(0,26.4)):q.p([(x-1.3,y),(x,y-1.5),(x+1.3,y),(x,y+1.5)],D)
    q.ori(OL);f.atras(q)
    return f
_mary=mary
def mary():   # ala izquierda completa (en el original viene cortada por la orilla del cuadro)
    f=_mary();ala=f.orig.copy();ala[~(f.box(23.8,15.6,40,32))]=0
    m=ala[:,::-1].copy();k=f.k;x0=int(round((33.4+2*PAD)*k))-f.W;m=np.roll(m,x0,1)
    f.a[f.box(-3,15,3.9,34)&(f.orig[...,3]>0)]=0;t=(m[...,3]>0)&(f.a[...,3]==0)&(f.X<9);f.a[t]=m[t];return f
if __name__=='__main__':
    import sys
    L=sys.argv[1:] or ['lubu','cipria','susanoa','mary'];hojita([(n,globals()[n]()) for n in L],'a5.png',cols=4,z=6)
