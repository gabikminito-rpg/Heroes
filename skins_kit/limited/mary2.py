"""Mary "Eclipse": sus mismos cuadros vestidos (rejilla de 4 px). Coordenadas del cuadro 0 de reposo, sin el margen"""
from vt import *
import vt,pickle,os
from vt import _el
NF={'I':36,'A':24};PT=12;P_=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'maP.pkl'),'rb'))
def viste(k='I',j=0,zz=0):
    f=V('mary',k,j,(0,PT,0,0));hd,cd=P_[k,j][0][1],(P_[k,j][1][1] if k=='I' else P_[k,j][2][1]);X=f.xx;Yh=f.yy-PT-hd;Y=f.yy-PT-cd;W,H=f.W,f.H;b=B4(H,W,4);on=f.on;h,s,v=f.h,f.s,f.v;bx=lambda a,b_,c,d:(X>=a)&(X<c)&(Y>=b_)&(Y<d);n=lambda:P(W,H,4)
    halo=(f.al>60)&(f.yy-PT<31+hd);lib=on&~halo
    oro=lib&(h>=20)&(h<=52)&(s>.33)&(v>.45);piel=lib&(h>=6)&(h<=43)&(s>.09)&(s<.50)&(v>.70);osc=lib&(h>=10)&(h<=42)&(s>.22)&(v>.24)&(v<.80)
    mag=np.zeros_like(on);dis=mag.copy();rng=mag.copy();r2=mag.copy()
    if k=='I':
        cara=bx(66,74,116,134);pc=(piel|lib&(h<=45)&(s>.1)&(s<.6)&(v>.7))&(cara|bx(40,86,52,114)|bx(76,130,96,140))&(Y>70)&~(oro&(s>.40)&(Y<86));pc&=~(oro&(s>.46)&(h>26))
        arm=piel&(Y>143)&((X<62)|(X>106))&(Y<176);pie=piel&(Y>176);ves0=bx(57,126,111,180);zap0=Y>=180;tr0=(Y>=126)&bx(56,120,114,184)&~((Y<135)&(X>99))
    else:
        fuera=(f.al>5)&~on|(f.al>5)&(f.yy-PT<34+cd)&((X<52)|(X>110)|(Yh>31)|(h>42)&(s<.5)&(v>.8));
        lum=((h>=43)&(h<=75)&(v>.90)&(s<.55))|((s<.13)&(v>.95));mag=(fuera|on&(Y<86)&lum&(X>32)&(X<134)|on&((X<44)|(X>120))&(Y<92)&(v>.94)&(s<.30)&(j<4)|on&(j>19)&(X>121)&(X<140)&(Y<100)&(h>40)&(s<.45)&(v>.88))&(j<24)
        if j<20:mag|=on&(Y<96)&lum&(X>40)&(X<118)&((Y<88)|(h>45)&(s<.4))&~(bx(68,86,80,98)|bx(98,86,110,98))
        mag&=~(halo&(h<43)&on)
        if 2<j<20:   # el sol blanco de su frente se vuelve sol negro
            cy=60+(-3 if j>13 else 0);R=np.interp(j,[3,4,5,7,9,11,13,15,17,19],[3,5,8.5,10.5,11,11,9.5,8,6,3]);q=np.hypot(X-86.5,(f.yy-PT-(61+np.interp(j,[3,7,10,15,19],[1,-1,-2,-3,0]))));q4=lambda r:cv2.resize((cv2.resize((q<r).astype(np.uint8),(W//4+1,H//4+1),interpolation=cv2.INTER_AREA)>0).astype(np.uint8),(0,0),fx=4,fy=4,interpolation=0)[:H,:W]>0
            u,v_=(X//4)*4+2-86.5,((f.yy-PT)//4)*4+2-(61+round(np.interp(j,[3,7,10,15,19],[1,-1,-2,-3,0])));qq=np.hypot(u,v_);dis=qq<R;rng=(qq<R+4)&~dis;an=np.arctan2(v_,u);r2=(qq<R+9)&~dis&~rng&(np.abs(np.sin(4*(an+j*.13)))<.42)
        cara=bx(62,86,113,124)|bx(74,78,104,87);A_=(bx(47,78,60,120)|bx(112,72,140,120)) if j<20 else (bx(26,86,60,126)|bx(108,80,146,126)) if j<23 else (bx(12,126,58,146)|bx(106,126,154,146))
        pc=((piel|lib&(s<.8)&bx(66,86,111,120))&cara|piel&(bx(38,90,47,114)|bx(76,120,98,134)))&~mag&~(oro&(s>.44)&(Y<87));arm=piel&A_&~mag&~pc;pie=piel&(Y>170);ves0=bx(66,120,106,153)|bx(48,150,116,178)|bx(60,120,112,134);zap0=Y>=180;tr0=(Y>=122)&bx(50,118,118,182)
    bl=lib&(s<.24)&(v>.55)&~pc&~mag&~arm&(Y>(74 if k=='I' else 62));tr=oro&tr0&~arm;ves=bl&ves0;zap=bl&zap0;al=bl&~ves&~zap
    if k=='A':al&=((X<66)|(X>104))&((Y>92)|(X<34)|(X>132))
    pelo=((oro|osc|piel|(lib&(v>.8)&(Y<74)))&(Y<128))&~pc&~arm&~mag&~al&~(tr&(Y>122))
    Z=zonas(f,dict(mag=mag&~halo,halo=halo&(f.L>.25)&~(mag&~on),pc=pc,arm=arm|pie,tr=tr,ves=ves,zap=zap,al=al,pelo=pelo),lin=(f.L<.22)&(f.al>60),mn=6,suelta=('mag',))
    R1=ramp(f.L,[(.3,'#3a2458'),(.52,'#7a62b0'),(.66,'#b4a4e0'),(.78,'#dcd2fa'),(.92,'#ffffff')]);R2=ramp(f.L,[(.3,'#4a0f4a'),(.52,'#a02a90'),(.66,'#e050b8'),(.78,'#ff8ad8'),(.92,'#ffd0f0')])
    f.pin(Z['pelo'],grad((Y-82)/50,R1,R2,b));f.pin(Z['halo'],[(.2,'#3a1048'),(.6,'#b0207a'),(.72,'#ff4aa8'),(.85,'#ffb84a'),(.95,'#fff0b0')])
    f.pin(Z['al'],[(.3,'#1a0f28'),(.72,'#c0308c'),(.80,'#8a2a90'),(.90,'#43285e'),(.96,'#2c1c44'),(1,'#33204e')]);f.pin(Z['ves'],[(.3,'#120a1c'),(.76,'#5a2a7a'),(.84,'#3a2256'),(.95,'#2a1a40'),(1,'#342050')]);f.pin(Z['zap'],[(.3,'#120a1c'),(.8,'#4a2468'),(.96,'#2a1a40'),(1,'#3a2456')])
    f.pin(Z['tr'],[(.3,'#6a2a10'),(.55,'#d07828'),(.72,'#ffc04a'),(.9,'#fff0b0')]);f.pin(Z['arm'],[(.4,'#1a0f28'),(.7,'#3a2056'),(.85,'#4c2c70'),(.95,'#6a4094')]);f.pin(Z['lin'],[(0,'#140a1e'),(.2,'#1e1230')])
    m_=np.where(f.al<200,f.al/255*.75+v*.2,.25+.75*v*(1-s*.5));f.pin(Z['mag'],ramp(m_,[(.2,'#6a1470'),(.45,'#d0309a'),(.68,'#ff6ac0'),(.84,'#ffc25a'),(.96,'#fff4c8')]))
    al0=f.al.copy();o=f.fin();t_=Z['mag']&(al0<215);o[...,3][t_]=al0[t_]
    if k=='A':   # sol negro con su orilla
        for m,c in((r2,'#ffb0e0'),(rng,'#ffd06a'),(dis,'#140820')):mm=m&(on|(f.al>30));o[mm]=(*K(c),255)
        if dis.any():yy,xx=np.nonzero(dis);i=np.argmin(xx+yy);o[(X//4==(xx.min()+yy.max()*0+3)//4)&(f.yy//4==(yy.min()+4)//4)]=(*K('#ff8ad0'),255)
    # corona del eclipse: rayos que laten atrás del halo
    y0=PT+hd;q=(j*(12 if k=='I' else 20)//30)%4 if k=='I' else j//2%4;c=n();e=lambda i:(i+q)%2
    for x,y,cl,i in((80,6,'#ff4aa8',2),(80,2,'#ffb84a',2),(80,-2,'#fff0b0',0),(80,-6,'#ffb84a',1),(60,10,'#ff4aa8',2),(56,6,'#ffb84a',2),(52,2,'#ff4aa8',0),(100,10,'#ff4aa8',2),(104,6,'#ffb84a',2),(108,2,'#ff4aa8',0),(48,26,'#ff4aa8',2),(44,26,'#ffb84a',2),(40,26,'#fff0b0',1),(112,26,'#ff4aa8',2),(116,26,'#ffb84a',2),(120,26,'#fff0b0',1),(68,6,'#b0207a',2),(92,6,'#b0207a',2),(66,1,'#ff4aa8',1),(94,1,'#ff4aa8',1)):
        if i==2 or e(i):c.px(x,y+y0,cl)
    o=detras(o,c.sale(W,H));lb=~(Z['mag']&(al0>120))&~dis&~rng&~r2;yc=PT+cd
    c=n().bm(["y...y...y","o.y.o.y.o",".oo.k.oo.","...ooo..."],64,46+yc-(0 if k=='I' else 2),dict(y='#fff0b0',o='#ffb84a',k='#ff4aa8'));pega(o,c.sale(W,H),lb&~np.zeros_like(lb) if not dis.any() else np.zeros_like(lb))
    c=n().bm([".pp..","plpd.","pdpdg",".ddg.",".g..."],36,84+yc-(0 if k=='I' else 4),dict(l='#ffb0dc',p='#e0409c',d='#8a1a6a',g='#6a4094')).ori('#140a1e');pega(o,c.sale(W,H),lb&~(Z['arm']&(k=='A')))
    by=144 if k=='I' else 138;c=n().bm(["okmo",".mm.","..q."],76 if k=='I' else 78,by+yc,dict(k='#ffd0f0',m='#ff4aa8',o='#ffc04a',q='#ff4aa8'));pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],2))
    fy=184 if k=='I' else 178;c=n().bm(["m.m.m.m.m.m"],64 if k=='I' else 62,fy+yc,dict(m='#ff4aa8'));pega(o,c.sale(W,H),on)
    return (o,Z) if zz else o
COL=dict(mag=(255,255,0),halo=(255,120,0),pc=(255,200,160),arm=(120,60,0),tr=(255,170,0),ves=(230,30,60),zap=(0,0,255),al=(0,200,255),pelo=(200,120,255),lin=(0,0,0))
def ver_m(k,j):
    o,Z=viste(k,j,1);f=V('mary',k,j,(0,PT,0,0));q=f.o.copy()
    for n,m in Z.items():q[m]=COL[n]
    return np.dstack([q*.7+f.o*.3,f.al]).astype(np.uint8)
if __name__=='__main__':
    from hojas import hoja
    k=sys.argv[1];L=eval(sys.argv[2]);hoja('mary',k,list(L),float(sys.argv[3]),int(sys.argv[4]),fn=ver_m if os.environ.get('M') else viste,out=f'/tmp/sk/v_{k}.png')
