"""Mary "Eclipse", hoja de su pose de habilidad y ulti (a/mary_sk.webp, 36 cuadros de 368x305)"""
from vt import *
import vt,pickle,os
from vt import _el
SK_=np.array(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','a','mary_sk.webp')).convert('RGBA'));BW,BH=368,305;PS=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'maS.pkl'),'rb'));NF=36
cu=lambda j:SK_[j//6*BH:j//6*BH+BH,j%6*BW:j%6*BW+BW]
def brillo_(h,s,v,al,on,X,Y,j):   # el rayo: amarillo, o blanco rodeado de amarillo
    if j<13:return np.zeros_like(on)
    pelo=(X>96)&(X<186)&(Y>124)&(Y<214);yel=(al>12)&(h>=47)&(h<=74)&(s>.13)&(v>.62)&~pelo;yel|=(al>12)&pelo&(h>54)&(h<74)&(s>.52)|(al>12)&pelo&(X>176)&(h>50)&(h<74)&(s>.2)&(j>20);yel&=~((X>108)&(X<174)&(Y>97)&(Y<125)&(h<52));yel&=~((Y>205)&(X<180)&(h<52))
    bla=(al>90)&(s<.24)&(v>.86)&~yel;l,c=cc(bla,3);m=yel.copy()
    for q in c:
        z=l==q[0]
        x0,y0,w,h_=q[1],q[2],q[3],q[4];a,b,c_,d=max(0,x0-3),max(0,y0-3),x0+w+3,y0+h_+3;zz=z[b:d,a:c_];ri=dil(zz,2)&~zz;f=(yel[b:d,a:c_]&ri).sum()/max(1,ri.sum());k=(((v<.35)&(al>90))[b:d,a:c_]&ri).sum()/max(1,ri.sum())
        if f>.30 and f>k*1.4 or (y0+h_<98):m|=z
    m|=(al>5)&(al<90)&dil(yel,4);l,c=cc(m,1);return m
def viste(k='S',j=0,zz=0):
    a=cu(j).copy();f=type('F',(),{})();f.a=a;H,W=BH,BW;f.H,f.W=H,W;h,s,v=hsv(a);f.L=a[...,:3].mean(2)/255;f.al=a[...,3];on=f.al>90;f.on=on;yy,xx=np.mgrid[0:H,0:W];f.o=a[...,:3].astype(float);f.pin=lambda m,R:V.pin(f,m,R);n=lambda:P(W,H,4)
    (hx,hy,_),(dx,dy,_)=PS[j];hy=round(hy/2)*2;X,Y=xx-dx,yy-dy;b=B4(H,W,4);bx=lambda a_,b_,c,d:(X>=a_)&(X<c)&(Y>=b_)&(Y<d)
    mag=brillo_(h,s,v,f.al,on,X,Y,j);halo=(f.al>60)&(xx-hx>106)&(xx-hx<176)&(yy-hy>96)&(yy-hy<125)&~mag&(Y<126);lib=on&~halo&~mag
    piel=lib&((h<=42)|(h>340))&(s>.055)&(s<.46)&(v>.70);oro=lib&(h>=18)&(h<=58)&(s>.27)&(v>.40)
    cara=bx(120,177,171 if j<21 else 172,217)|bx(128,168,166,178);ore=bx(98,176,118,206) if j<5 or j>20 else bx(0,0,0,0)
    pc=(lib&(cara)&~(oro&(s>.42)&(Y<180))&~(oro&(s>.42)&((X<124)|(X>166))))|(piel&ore)|(piel&bx(136,212,158,222))
    if j>20:pc&=~((X>166)&(Y>196))
    pc&=~((s<.07)&(v>.84)&((X<128)|((Y>194)&(j>20))))
    zo=(X>94)&(X<190)&(Y>122)&(Y<220);pelo=zo&(oro|(lib&(Y<166)&(v>.55)&(h>15)&(h<70)&(s>.05)))&~pc
    if 5<j<21:pelo&=~(piel&(s<.36)&((X<112)|(X>172))&(h<34))
    if j>20:pelo&=~((X>172)&(Y>172))
    arm=piel&~pc&~pelo&(Y<268);pie=piel&(Y>=264);tr=oro&~pelo&~pc&(Y>=212);bl=lib&(s<.26)&(v>.52)&~pc&~pelo&~arm;zap=bl&(Y>=276)&(X>110)&(X<190);ves=bl&bx(113,212,176,276)&~((Y<246)&((X<124)|(X>168)));al=bl&~ves&~zap
    Z=zonas(f,dict(mag=mag,halo=halo&(f.L>.25),pc=pc,arm=arm|pie,tr=tr,ves=ves,zap=zap,al=al,pelo=pelo),lin=(f.L<.22)&(f.al>60),mn=5,suelta=('mag',))
    R1=ramp(f.L,[(.3,'#3a2458'),(.52,'#7a62b0'),(.64,'#a898d8'),(.76,'#d4c8f6'),(.90,'#ffffff')]);R2=ramp(f.L,[(.3,'#4a0f4a'),(.52,'#a02a90'),(.66,'#e050b8'),(.78,'#ff8ad8'),(.92,'#ffd0f0')])
    f.pin(Z['pelo'],grad((Y-174)/46,R1,R2,b));f.pin(Z['halo'],[(.2,'#3a1048'),(.60,'#b0207a'),(.77,'#ff4aa8'),(.90,'#ffb84a'),(.985,'#fff0b0')])
    f.pin(Z['al'],[(.3,'#1a0f28'),(.62,'#e048a0'),(.76,'#a83098'),(.88,'#5a2c74'),(.96,'#2c1c44'),(1,'#33204e')]);f.pin(Z['ves'],[(.3,'#120a1c'),(.72,'#5a2a7a'),(.86,'#3a2256'),(.95,'#2a1a40'),(1,'#342050')]);f.pin(Z['zap'],[(.3,'#120a1c'),(.8,'#4a2468'),(.96,'#2a1a40'),(1,'#3a2456')])
    f.pin(Z['tr'],[(.3,'#6a2a10'),(.55,'#d07828'),(.72,'#ffc04a'),(.9,'#fff0b0')]);f.pin(Z['arm'],[(.4,'#1a0f28'),(.7,'#3a2056'),(.85,'#4c2c70'),(.95,'#6a4094')]);f.pin(Z['lin'],[(0,'#140a1e'),(.2,'#1e1230')])
    f.pin(Z['mag'],ramp(np.where(f.al>200,(1-s)*(.35+.65*v),(1-s)*.6),[(.10,'#7a0c78'),(.32,'#d81c9c'),(.52,'#ff4ab8'),(.70,'#ff9ad0'),(.82,'#ffd890'),(.93,'#fff6e8')]))
    al0=f.al.copy();o=V.fin(f);t_=Z['mag']&(al0<230);o[...,3][t_]=al0[t_]
    y0=90+hy;x0=60+hx;q=(j//3)%4;c=n();e=lambda i:(i+q)%2
    for x,y,cl,i in((80,6,'#ff4aa8',2),(80,2,'#ffb84a',2),(80,-2,'#fff0b0',0),(80,-6,'#ffb84a',1),(60,10,'#ff4aa8',2),(56,6,'#ffb84a',2),(52,2,'#ff4aa8',0),(100,10,'#ff4aa8',2),(104,6,'#ffb84a',2),(108,2,'#ff4aa8',0),(48,26,'#ff4aa8',2),(44,26,'#ffb84a',2),(40,26,'#fff0b0',1),(112,26,'#ff4aa8',2),(116,26,'#ffb84a',2),(120,26,'#fff0b0',1),(68,6,'#b0207a',2),(92,6,'#b0207a',2),(66,1,'#ff4aa8',1),(94,1,'#ff4aa8',1)):
        if i==2 or e(i):c.px(x+x0,y+y0,cl)
    o=detras(o,c.sale(W,H));lb=~(Z['mag']&(al0>60))&~Z['arm']
    c=n().bm(["y...y...y","o.y.o.y.o",".oo.k.oo.","...ooo..."],124+dx,136+dy,dict(y='#fff0b0',o='#ffb84a',k='#ff4aa8'));pega(o,c.sale(W,H),lb&~halo)
    c=n().bm([".pp..","plpd.","pdpdg",".ddg.",".g..."],98+dx,170+dy,dict(l='#ffb0dc',p='#e0409c',d='#8a1a6a',g='#6a4094')).ori('#140a1e');pega(o,c.sale(W,H),lb&(dil(Z['pelo'],4)|~on|(Z['al']&(j<5)))&~(Z['al']&(j>4)))
    c=n().bm(["okmo",".mm.","..q."],138+dx,234+dy,dict(k='#ffd0f0',m='#ff4aa8',o='#ffc04a',q='#ff4aa8'));pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],2)&~Z['mag'])
    c=n().bm(["m.m.m.m.m.m"],(124 if j<21 else 120)+dx,(275 if j<21 else 270)+dy,dict(m='#ff4aa8'));pega(o,c.sale(W,H),(on|(j>20))&~Z['mag'])
    return (o,Z) if zz else o
COL=dict(mag=(255,255,0),halo=(255,120,0),pc=(255,200,160),arm=(120,60,0),tr=(255,170,0),ves=(230,30,60),zap=(0,0,255),al=(0,200,255),pelo=(200,120,255),lin=(0,0,0))
def ver_m(k,j):
    o,Z=viste(k,j,1);a=cu(j);q=a[...,:3].astype(float)
    for n,m in Z.items():q[m]=COL[n]
    return np.dstack([q*.7+a[...,:3]*.3,a[...,3]]).astype(np.uint8)
if __name__=='__main__':
    from hojas import hoja
    hoja('mary','S',list(eval(sys.argv[1])),float(sys.argv[2]),int(sys.argv[3]),fn=ver_m if os.environ.get('M') else viste,out='/tmp/sk/v_S.png')
