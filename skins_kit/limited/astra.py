from vt import *
PL=(4,14,4,0)
def viste(k='I',j=0):
    f=V('astra',k,j,PL);f.xx=f.xx-PL[0];f.yy=f.yy-PL[1];b=B4(f.H,f.W);bx=f.box;W,H=f.W,f.H;D=lambda:P(W,H,2);X,Y=PL[:2];q=lambda L:[(x+X,y+Y) for x,y in L]
    pun=(f.on|(f.al>20))&(bx(42,6,72,84)&(f.xx+f.yy*.0<70+(f.yy>40)*6))&((f.s<.35)&(f.v>.6)|f.col(150,230,.1,1,.35))&(f.xx<np.where(f.yy<36,72,np.where(f.yy<64,78,82)))
    pun&=~((f.xx>70)&(f.yy<40))
    piel=f.col(0,45,.06,.42,.8)&(bx(92,44,152,100)|bx(64,134,86,154)|bx(142,134,158,152)|bx(98,158,138,172))
    clip=f.col(30,60,.05,.6,.85)&bx(76,30,102,56)
    mar=f.col(212,262,.3,1,.06,.5)&bx(68,92,164,190)&~(bx(146,92,190,134)|bx(150,134,190,146));palo=f.on&(f.v>.075)&(f.v<.5)&(np.abs(f.xx-(66+(f.yy-80)*.035))<5.5)&(f.yy>74)&(f.yy<142);palo|=f.on&(f.v>.075)&(f.v<.42)&bx(64,152,78,192)&(f.xx<74);mar&=~palo
    ver=f.col(150,215,.18,1,.45)&bx(64,96,170,192)&~bx(78,96,106,126)&~bx(140,96,190,136)&((f.yy>122)|bx(106,96,142,118))
    ver|=(f.on&(f.v>.7)&(f.s<.3)&bx(66,122,164,190)&~piel)
    pelo=f.on&(f.v>.32)&(f.h>150)&(f.h<330)&(f.s>.08)&~ver&~pun&~clip&~mar&~palo
    pelo|=f.on&(f.s<.3)&(f.v>.6)&bx(76,14,164,62)&~clip&~piel
    ojo=f.on&(f.v<.5)&(bx(98,60,112,80)|bx(132,60,146,80)|bx(114,82,128,90))
    adj=pelo&bx(80,126,176,192)&~(f.xx>146)&(f.yy>126);ver|=adj&(f.v>.4);pelo&=~adj
    Z=zonas(f,dict(ojo=ojo,pun=pun,clip=clip,piel=piel,palo=palo,ver=ver,mar=mar,pelo=pelo),lin=(f.v<.075)&(f.al>60),mn=4)
    R1=ramp(f.L,[(.2,'#8a3a10'),(.4,'#d8801c'),(.55,'#f6b42e'),(.68,'#ffd85a'),(.8,'#fff0a0'),(.92,'#fffce0')]);R2=ramp(f.L,[(.2,'#7a1030'),(.4,'#d02a4a'),(.52,'#f4504a'),(.64,'#ff8058'),(.78,'#ffb87a'),(.92,'#ffe4c0')])
    mo=(f.h>232)&(f.h<330)&(f.yy>88);u=np.clip((f.yy-86)/46,0,1);f.pin(Z['pelo'],grad(np.maximum(u,mo*.75),R1,R2,b))
    I=ramp(f.L,[(.05,'#a86a3a'),(.10,'#e0b888'),(.15,'#f6e2c0'),(.21,'#fff6e4'),(.32,'#ffffff'),(.6,'#ffffff')]);O_=ramp(f.L,[(.05,'#a83a14'),(.10,'#e07a24'),(.15,'#ffa83a'),(.21,'#ffcc5a'),(.32,'#ffe48a'),(.6,'#fff6c8')])
    f.pin(Z['mar'],grad((f.yy-142)/40,I,O_,b));bo=Z['mar']&(f.yy>170)&(bx(80,170,142,192));f.pin(bo,[(.05,'#7a2010'),(.10,'#b83a1c'),(.16,'#e05a24'),(.25,'#ff8a3a')])
    f.pin(Z['ver'],[(.3,'#b05a10'),(.5,'#f0a020'),(.68,'#ffcc3a'),(.85,'#fff0a0'),(1,'#ffffff')]);f.pin(Z['pun'],[(.3,'#c04a10'),(.5,'#ff8a1e'),(.68,'#ffc02e'),(.84,'#ffe88a'),(.97,'#ffffff')])
    f.pin(Z['palo'],[(.05,'#4a1c10'),(.14,'#8a3a18'),(.22,'#c8702a'),(.32,'#f0b050')]);f.pin(Z['clip'],[(.4,'#c04a10'),(.8,'#ffd84a'),(1,'#fff8d0')])
    f.pin(Z['lin'],[(0,'#2a0e10'),(.2,'#3a1610')])
    o=f.fin()
    # resplandor de sol detrás de la cabeza
    c=D();cx,cy=117,62
    for i in range(11):
        a=pi*(1.02+.96*i/10);r1=68 if i%2==0 else 61;w=.085;c.p(q([(cx+cos(a-w)*50,cy+sin(a-w)*50),(cx+cos(a)*r1,cy+sin(a)*r1),(cx+cos(a+w)*50,cy+sin(a+w)*50)]),'#ffc02e' if i%2==0 else '#ff8a1e')
        c.som('#fff0a0',q([(cx+cos(a)*50,cy+sin(a)*50),(cx+cos(a)*(r1-2),cy+sin(a)*(r1-2)),(cx+cos(a+.02)*50,cy+sin(a+.02)*50)]))
    c.ori('#7a2a10');o=detras(o,c.sale(W,H))
    # sol en la punta del cetro
    c=D();sx,sy=57,50
    for i in range(8):a=i*pi/4+.39;c.p(q([(sx+cos(a-.3)*8,sy+sin(a-.3)*8),(sx+cos(a)*15,sy+sin(a)*15),(sx+cos(a+.3)*8,sy+sin(a+.3)*8)]),'#ff8a1e')
    c.e(sx+X,sy+Y,9,9,'#ffc02e').e(sx+X-1,sy+Y-1,7,7,'#ffe88a').e(sx+X-2,sy+Y-2,3,3,'#ffffff').ori('#7a2a10');pega(o,c.sale(W,H))
    # flor de sol en el broche del pelo
    c=D().bm(["...o...",".o.y.o.","..yyy..","oyywyyo","..yyy..",".o.y.o.","...o..."],81+X,36+Y,dict(o='#ff7a1e',y='#ffd23a',w='#ffffff')).ori('#7a2a10');pega(o,c.sale(W,H))
    # gema del pecho y sol bordado en la falda
    c=D().bm(["..y..",".yry.","yrwry",".yry.","..y.."],114+X,104+Y,dict(y='#ffc02e',r='#ff5a3a',w='#ffffff')).ori('#a85a10');pega(o,c.sale(W,H))
    c=D().bm(["...o...",".o...o.","..yyy..","o.yyy.o","..yyy..",".o...o.","...o..."],112+X,147+Y,dict(o='#ff8a1e',y='#ffb82e'));pega(o,c.sale(W,H),Z['mar'])
    c=D()
    for x in range(88,134,4):c.px(x+X,64+Y-0,'#000000') if 0 else None
    return o
if __name__=='__main__':
    from ver import par;par('astra',viste())
