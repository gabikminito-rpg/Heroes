"""Bridget "Rosa escarlata": sus mismos cuadros vestidos. Coordenadas relativas a la cabeza (cuadro 0 de reposo)"""
from vt import *
import vt,pickle,os
from vt import _el
NF={'I':31,'A':60,'S':72,'U':72};PL,PT,PR,PB=30,4,0,2
P_=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'bgP.pkl'),'rb'))
MALA={('A',7):(60,144,160,168),('A',9):(98,137,187,145.5),('A',11):(122,116.3,212,114),('A',13):(169,110,256,96),('S',11):(128,102,189,37),('S',6):(82,134,131,66),('S',7):(81,114,94,22),('S',8):(92,117,92,24),('S',9):(102,114,123,17),('S',23):(128,100,188,38),('S',31):(108,130,178,71),('S',33):(137,119,230,119),('U',7):(216,136,308,113),('U',21):(229,137,290,80),('S',47):(91,130,146,44),('S',61):(112,131,191,80),('S',63):(90,143,175,109),('S',64):(108,150,167,137),('U',9):(210,100,246,15),('U',11):(207,98,226,10),('U',19):(220,116,254,47),('U',20):(226,120,255,48),('U',25):(290,125,396,104)}
import re as _re
_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bgtrack.py')).read();exec(_t[_t.index('KB=dict('):_t.index('P={}')])
def clave(D,j):K_=sorted(D);return tuple(float(np.interp(j,K_,[D[q][i] for q in K_])) for i in range(len(D[K_[0]])))
BI={0:(49,149,137,168),4:(49,149,141,167),8:(49,148.5,137,170),12:(48,147,133,173.5),16:(48,147.5,130,177),20:(48,148,126,180),24:(48,148,130,177),28:(48,149,134,173),30:(49,149,137,169)}
def hojaP(k,j):   # linea del florete: direccion afinada, guarda y punta de la tabla proyectadas en ella
    if (k,j) in MALA:return MALA[k,j]
    b=P_[k,j]['b']
    if k=='I':return clave(BI,j)
    g=clave(KB[k],j);l=math.hypot(b[2]-b[0],b[3]-b[1]);ux,uy=(b[2]-b[0])/l,(b[3]-b[1])/l;p=lambda x,y:(lambda t:(b[0]+ux*t,b[1]+uy*t))((x-b[0])*ux+(y-b[1])*uy);return (*p(*g[:2]),*p(*g[2:]))
quieta=lambda k,j:k=='I' or k=='A' and j<8 or k=='S' and (j<6 or 23<j<29 or j>65) or k=='U' and j<6
def abre(k,j):f=V('brigid',k,j,(PL,PT,PR,PB));dx,dy=P_[k,j]['d'][:2];f.dx,f.dy=dx+PL,dy+PT;f.X=f.xx-f.dx;f.Y=f.yy-f.dy;return f
def mascaras(f,k,j):
    X,Y,h,s,v,on=f.X,f.Y,f.h,f.s,f.v,f.on;bx=lambda a,b_,c,d:(X>=a)&(X<c)&(Y>=b_)&(Y<d)
    x0,y0,x1,y1=hojaP(k,j);x0+=PL;x1+=PL;y0+=PT;y1+=PT;l=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/l,(y1-y0)/l;t=(f.xx-x0)*ux+(f.yy-y0)*uy;n=-(f.xx-x0)*uy+(f.yy-y0)*ux
    f.b=(x0,y0,ux,uy,l);f.t=t;f.n=n
    hoja_=(t>5)&(t<l+7)&(abs(n)<4.6)&(v>.42)&(s<.22)&(f.al>60)
    if k=='U' and j>24:hoja_=(t>5)&(t<l+14)&(abs(n)<4.6)&(v>.35)&(s<.22)&(f.al>60)
    if (k,j) in(('S',23),('S',7),('S',8),('S',6),('S',63),('A',8),('U',24),('U',25),('U',8),('U',19),('U',20),('A',7),('S',65)):hoja_&=(t>(46 if k=='A' else 12))&(abs(n)<3.2)
    if quieta(k,j):hoja_&=(t>14)
    if k=='U' and 8<j<20:hoja_&=abs(n)<3.2
    # brillo de la punta y chispas del clip
    r=np.hypot(f.xx-x1,f.yy-y1);cla=(v>.62)&(s<.32);mag=np.zeros_like(on);cab=np.hypot((X-79)/62,(Y-52)/54)<1.02
    if (k=='A' and 14<j<28) or (k=='S' and (11<j<21 or 33<j<42 or 51<j<61)):mag=(f.al>6)&(r<46)&cla&~((abs(n)<5.2)&(t<l-9))&(t>l*.45)
    if k=='U' and j>25:mag=(f.al>6)&cla&(((f.al<214)&~dil(on&(v<.25),1)|(r<30)&~((abs(n)<5.2)&(t<l-12))&(t>l*.6)|(X<-10)&(s<.15)&(Y<136)&~dil(on&(v<.3)&(f.al>230),3)|(dil(f.al<200,3)&(s<.10)&(v>.93)&(Y>8)&~dil(on&(v<.3)&(f.al>230),4))))
    piel=on&(((h<46)|(h>345))&(s>.07)&(s<.46)&(v>.78))&bx(28,38,120,103)&~mag
    iri=on&(bx(57,58,85,86)|bx(91,58,116,86))&(h>235)&(h<292)&(s>.48)&(v>.25)&(not(k=='I' or k=='A' and j<7 or k=='S' and j<3 or k=='U' and j<9));ojo=on&(bx(44,58,118,98)&(v<.55)&(s>.18)|bx(48,58,116,84)&((s<.06)&(v>.95)|(h>220)&(h<300)&(s>.04)&(v>.55))&dil(iri,5))&~mag
    mono=on&((X<14)&(Y<122) if k=='U' and j>24 else True)&(h>205)&(h<258)&(s>.20)&(v>.12)&(v<.62)&(X<64)&(Y>84)&(Y<140)&~ojo;mono=np.isin((q:=cc(cv2.morphologyEx(mono.astype(np.uint8),cv2.MORPH_CLOSE,_el(2)),25))[0],[c[0] for c in q[1] if (c[2]+c[4]>0)])&(mono|(v<.4)&on)
    pelo=on&(h>228)&(h<330)&(s>.045)&(v>.34)&~mono&~ojo&~mag;tz=cv2.morphologyEx((pelo&(s>.07)).astype(np.uint8),cv2.MORPH_OPEN,_el(2))>0
    pelo&=(cab&(Y<108))|(dil(tz,3)&(X<58)&(Y<150))
    pelo|=on&cab&(Y<50)&(v>.34)&~piel&~mag
    lib=on&~pelo&~mono&~piel&~ojo&~mag&~hoja_&((Y>96)|(X>134)|(X<8)&(Y>90)|(t>-26)&(t<8)&(abs(n)<16))
    # malla: zona oscura y tupida
    osc=lib&(v<.56)&(v>.10)&(s<.45)&(Y>98)&((t<-20)|(abs(n)>9)|(t>l));osc&=~((k=='A')&(8<j<13)&(np.hypot(t+10,n)<18));osc&=(X>66) if k=='S' else True;den=cv2.blur(osc.astype(np.float32),(9,9));ml=(den>.40);ml=cv2.morphologyEx(ml.astype(np.uint8),cv2.MORPH_OPEN,_el(3));L_,c=cc(ml,90);f.mc=None;malla=np.zeros_like(on)
    if c:
        q=max(c,key=lambda q:q[5]);malla=dil(L_==q[0],1)&on&(v<.62)&(f.al>150);malla=cv2.morphologyEx(malla.astype(np.uint8),cv2.MORPH_CLOSE,_el(3))>0;cn,_q=cv2.findContours(malla.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);ll=np.zeros(on.shape,np.uint8);cv2.drawContours(ll,cn,-1,1,-1);malla=(ll>0)&on&~hoja_;yy,xx=np.nonzero(malla)
        if len(xx):f.mc=(xx.mean(),yy.mean(),xx.max()-xx.min()+1,yy.max()-yy.min()+1,len(xx))
    fj=(114.4,133.5,12,17) if k=='I' else (113,133,12.5,17) if k=='A' and j<7 else (104.6,148.4,12,17) if k=='S' and quieta(k,j) else (257,146.5 if j<8 else 144.5,12.5,17.5) if k=='U' and j<19 else (52.3,135.6+(2 if 15<j<20 else 0),14,17.5) if k=='A' and 12<j<43 else None
    if fj:
        e=((f.xx-PL-fj[0])/fj[2])**2+((f.yy-PT-fj[1])/fj[3])**2;malla=(malla&(e<1.32))|(lib&(e<.86)&(v<.75)&~hoja_)
        if k=='A' and j>12:malla|=lib&(e<.86)
        f.mc=(fj[0]+PL,fj[1]+PT,24,34,999)
    care=np.zeros_like(on)
    if f.mc:care=dil(malla,5 if quieta(k,j) else 3 if k=='S' else 4 if k=='U' and j<25 else 7)&lib&~malla&(v>.4)
    if quieta(k,j):
        ex,ey=x0-45-f.dx,y0-148-f.dy;ex,ey=(ex+f.dx-PL+P_[k,j]['d'][0],ey+f.dy-PT+P_[k,j]['d'][1]) if 0 else (ex,ey);U_,V_=X-ex,Y-ey;b2=lambda a,b_,c,d:(U_>=a)&(U_<c)&(V_>=b_)&(V_<d)
        puno=lib&(b2(26,136,46,166)|b2(46,144,62,164))&(v>.3)&~malla;gu=lib&~puno&b2(34,124,63,151)
    else:puno=lib&(t>-6)&(t<9)&(abs(n)<13.5)&(v>.28);gu=lib&~puno&((np.hypot(t+13,n)<14)|((t>-34)&(t<-5)&(abs(n)<14) if (k=='A' and 12<j<44) or (k=='U' and j>25) else False))
    if (k,j) in(('S',29),('S',64)):hoja_&=(j==64);puno&=False;gu&=False
    if (k,j) in(('U',24),('A',9)):puno&=False;gu&=False
    malla&=~puno
    if (k,j) in(('S',64),('A',9),('U',24)):malla&=False;care&=False;f.mc=None
    # pedazos sueltos del barrido = hoja
    l_,c=cc(on,1);gr=max(c,key=lambda q:q[5])[0];hoja_|=on&(l_!=gr)&~mag&~pelo&(X>60)
    return dict(ojo=ojo,mag=mag,hoja=hoja_,mono=mono,piel=piel,pelo=pelo,malla=malla,puno=puno,gu=gu,care=care,lib=lib)
# pecho (cx,cy,renglones), cinto (bx,by) y hombro/capa (hx,hy,giro)
PE=dict(A={0:(81,119),7:(80,121),10:(76,114),12:(80,121),13:(86,127),42:(86,127),44:(86,121),46:(89,115),48:(88,115),50:(85,113),52:(86,113),54:(84,118),59:(86,120)},
 S={0:(73,133),5:(73,133),6:(69,137),10:(70,134),12:(73,134),22:(73,134),24:(73,133),29:(73,133),30:(76,134),34:(80,139),39:(80,139),44:(76,134),48:(76,134),52:(81,146),57:(81,146),60:(78,140),64:(73,135),66:(73,133),71:(73,133)},
 U={0:(225,133),6:(225,132),18:(225,131),20:(224,135),22:(225,142),26:(211,133),71:(211,134)})
CI=dict(A={0:(81,137),7:(80,139),10:(80,134),12:(82,140),13:(82,145),42:(82,145),44:(87,143),46:(90,136),48:(88,135),50:(83,134),52:(84,136),54:(82,139),59:(83,140)},
 S={0:(73,151),5:(73,151),6:(70,154),10:(72,153),12:(74,154),22:(74,154),24:(73,151),29:(73,151),30:(75,152),34:(79,158),39:(79,158),44:(75,153),48:(75,153),52:(80,163),57:(80,163),60:(77,157),64:(73,153),66:(73,151),71:(73,151)},
 U={0:(225,151),6:(225,151),18:(225,150),20:(224,154),22:(225,161),26:(207,155),71:(207,156)})
HO=dict(A={0:(60,107,0),6:(60,107,0),8:(60,110,6),10:(58,108,24),12:(60,112,32),14:(64,116,36),18:(64,116,31),24:(64,115,25),42:(64,115,23),44:(66,108,27),47:(68,104,10),50:(66,103,2),54:(63,106,4),59:(62,107,6)},
 S={0:(52,121,0),5:(52,121,0),8:(56,122,8),11:(60,120,18),16:(60,120,10),22:(60,120,8),24:(52,121,2),29:(54,121,2),32:(62,121,14),35:(66,122,20),40:(64,121,13),46:(58,120,6),50:(64,121,14),53:(68,124,22),58:(66,123,14),63:(58,120,8),66:(52,121,2),71:(52,121,0)},
 U={0:(204,121,0),5:(204,121,0),8:(206,118,3),12:(206,118,5),18:(206,118,5),22:(206,130,-4),24:(204,130,16),26:(186,114,52),30:(186,114,46),40:(186,115,36),71:(186,115,34)})
CAPA=[(56,104),(40,112),(28,130),(16,150),(6,176)];HEM=[(18,170),(26,182),(38,172),(48,182),(58,170)];LADO=[(66,150),(70,110)]
ROSA_=["...ddd...","..dpppd..",".dplllpd.","dplpdplpd","dplddpppd","dpplllppd",".dpppppd.","..ddddd.."]
def viste(k='I',j=0,zz=0):
    f=abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;b=B4(H,W);on=f.on;M=mascaras(f,k,j);lib=M.pop('lib');D=lambda:vt.P(W,H,2);w=2*pi*(j/31 if k=='I' else j/24);hd=P_[k,j]['d'];q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    if k=='I':cx,cy,bx_,by_=81,118+.62*hd[1],81,136.5+.4*hd[1];hx,hy,gi=60,106+.7*hd[1],3*sin(w)
    else:(cx,cy),(bx_,by_),(hx,hy,gi)=clave(PE[k],j),clave(CI[k],j),clave(HO[k],j)
    cx+=PL;bx_+=PL;hx+=PL;cy+=PT;by_+=PT;hy+=PT
    traje=lib.copy()
    for n in('mag','hoja','mono','piel','pelo','malla','puno','gu','care','ojo'):traje&=~M[n]
    cu=np.nonzero((traje&(f.al>200)).sum(1)>5)[0];g=cu[-1] if len(cu) else H-6;ub=np.where(traje.any(0),H-1-np.argmax(traje[::-1],0),-1)[None,:];bota=traje&(f.yy>ub-13)&(f.yy>g-19)&(f.yy>PT+158)
    if k=='A' and 9<j<48 or k=='U' and j>25:   # zancada: cada pie por su lado; atrás la bota corta, no toda la pierna
        c_=np.nonzero(traje&(f.yy>g-19)&(f.al>200));xl=c_[1].min();bota=np.zeros_like(on);sp={46:34,47:20}.get(j,50) if k=='A' else 60
        for a_,z_,lar in((xl,xl+sp,1),(xl+sp,W,0)):
            z=traje&(f.xx>=a_)&(f.xx<z_);r_=np.nonzero((z&(f.al>200)).sum(1)>5)[0]
            if len(r_) and r_[-1]>g-34:
                gm=r_[-1];xi=np.nonzero(z[gm-8:gm+1].any(0))[0].min();bota|=z&(f.yy>gm-(19 if lar else 14))&((f.xx<xi+25) if lar else True)
    vu=traje&~bota&dil(bota,2)&(f.yy>PT+140)
    Z=zonas(f,dict(ojo=M['ojo'],mag=M['mag'],hoja=M['hoja'],mono=M['mono'],piel=M['piel'],malla=M['malla'],puno=M['puno'],gu=M['gu'],care=M['care'],bota=bota,vu=vu,pelo=M['pelo'],traje=traje&~bota&~vu),lin=(f.v<.16)&(f.al>60)&~M['malla'],mn=3)
    R1=ramp(f.L,[(.30,'#6a2e26'),(.46,'#a8643e'),(.58,'#d8985a'),(.68,'#f4c480'),(.78,'#fee0a4'),(.88,'#fff4d0'),(1,'#ffffff')]);R2=ramp(f.L,[(.30,'#5c0a24'),(.46,'#a02444'),(.58,'#dc4a68'),(.68,'#ff7a90'),(.78,'#ffa8b4'),(.88,'#ffd4d8'),(1,'#ffffff')])
    u=np.maximum(np.where(X>34,(Y-72)/42,-1),(X<44)*(Y-66)/44) if quieta(k,j) else np.maximum(np.where(X>34,(Y-72)/42,-1),(X<46)*np.maximum((Y-66)/44,(16-X)/30*(Y>70)));f.pin(Z['pelo'],grad(u,R1,R2,b))
    TR=[(.35,'#3a0616'),(.60,'#7a0c24'),(.74,'#a81430'),(.86,'#cc2038'),(.95,'#e43448'),(1,'#f04a58')];NE=[(.3,'#120c18'),(.6,'#2a2030'),(.85,'#40324a'),(1,'#5a4866')]
    f.pin(Z['traje'],TR);f.pin(Z['bota'],NE);f.pin(Z['gu'],NE);f.pin(Z['vu'],[(.4,'#7a3a08'),(.7,'#d08a1c'),(.9,'#ffc83a'),(1,'#fff0a0')])
    f.pin(Z['puno'],[(.25,'#7a3a08'),(.45,'#c87a18'),(.66,'#ffc02e'),(.86,'#ffe88a'),(1,'#fffbe0')]);f.pin(Z['care'],[(.3,'#7a3a08'),(.55,'#d08a1c'),(.8,'#ffc83a'),(1,'#fff0a0')]);f.pin(Z['malla'],[(0,'#1c0812'),(.22,'#3a0e20'),(.42,'#6a1a34'),(.7,'#a03050')])
    f.pin(Z['hoja'],[(.35,'#a0506e'),(.6,'#ff9ab0'),(.85,'#ffe0e6'),(1,'#ffffff')]);f.pin(Z['mono'],[(.1,'#120c18'),(.3,'#2c2236'),(.5,'#4a3a58')]);f.pin(Z['lin'],[(0,'#16080e'),(.16,'#260e18')])
    al=f.al.astype(float)/255;f.pin(Z['mag'],ramp(np.where(f.al<250,al*.8,.45+f.L*.55),[(.05,'#c01840'),(.3,'#f03c60'),(.55,'#ff7a92'),(.78,'#ffc0ca'),(.95,'#ffffff')]))
    su=(f.al>5)&(X>60)&~dil(np.isin((q_:=cc(on,1))[0],[max(q_[1],key=lambda c:c[5])[0]]),1)&~Z['mag']&~Z['pelo'];f.pin(su,[(.1,'#a0506e'),(.4,'#ff9ab0'),(.8,'#ffe0e6')]);al0=f.al.copy();o=f.fin();tr=Z['mag']&(al0<215);o[...,3][tr]=al0[tr];ade=Z['hoja']|Z['puno']|Z['gu']|Z['mag']&(al0>200)|(abs(f.n)<6.5)&(f.t>4)&(f.t<f.b[4]+4)&on&~Z['pelo']&~Z['piel']
    # capa: la del diseño, girada y ondeando desde el hombro
    pw=0 if k=='I' else 1;ga=math.radians(gi)
    def cp(L):
        r=[]
        for x,y in L:
            x-=60;y-=106;d=math.hypot(x,y);e=min(1,d/82);a=ga*e**.7+(.035+.075*min(1,abs(gi)/30))*e*sin(w*1.0*(1 if k=='I' else 2)-e*2.6+x*.01);c_,s_=cos(a),sin(a);X_,Y_=hx+(x*c_-y*s_),hy+(x*s_+y*c_);r.append((X_,min(Y_,g-1.)))
        return r
    c=D().p(cp(CAPA+HEM+LADO),'#241a2e').som('#3c2e4a',cp([(50,108),(36,122),(24,146),(14,168),(30,160),(44,130),(54,112)])).som('#8a1430',cp([(52,150),(44,176),(48,182),(58,172),(66,150)])).ln(cp([(6,175),(18,169),(26,181),(38,171),(48,181),(58,169)]),'#ffc83a').ori('#120810');capa=c.sale(W,H);o=detras(o,capa)
    # alamares, cinto y hebilla
    T=dil(Z['traje'],1)&~Z['malla']&~Z['care']&~Z['piel']&~Z['pelo']&~Z['gu']&~Z['puno']&~Z['hoja']&~Z['bota']&~Z['mono']&~Z['mag']&~ade
    borr=(k,j) in(('A',8),('A',9),('A',11),('S',29),('S',63),('S',64),('U',23),('U',24),('U',25))
    if not borr:
        c=D();sl=(k=='S' and 5<j<65 and not 23<j<29);yy_=(cy,cy+8) if sl else (cy-8,cy,cy+8);aw=11 if not sl else 9
        for y in yy_:c.ln([(cx-aw,y),(cx+aw+1,y)],'#ffc83a').px(cx,y,'#fff6c0').px(cx-aw,y+2,'#c87a18').px(cx+aw+1,y+2,'#c87a18')
        # el cinto sigue el ancho del cuerpo
        r_=int(by_);fila=T[r_-1:r_+2].any(0);x0=x1=int(bx_)
        while x0>1 and fila[x0-1] and bx_-x0<19:x0-=1
        while x1<W-2 and fila[x1+1] and x1-bx_<19:x1+=1
        if x1-x0>12:c.r(x0,by_-2,x1,by_+2,'#241a2e').ln([(x0,by_-2),(x1,by_-2)],'#40324a').bm(["ggg","gkg","ggg"],(x0+x1)/2-3,by_-3,dict(g='#ffc83a',k='#7a0c24'))
        pega(o,c.sale(W,H),T)
        ex_,ey_=hx-10,hy+4
        if not(k=='S' and 5<j<65 and not 23<j<29):c=D().bm([".gyyg..","gyggyg.","g.g.g.g"],ex_+(4 if not quieta(k,j) else 0),ey_,dict(g='#d08a1c',y='#ffe88a')).ori('#16080e');pega(o,c.sale(W,H),T|(Z['lin']&dil(Z['traje'],2)&~dil(Z['pelo'],1)))
    cs=dict(d='#7a0c24',p='#e0304c',l='#ff8a9a',g='#3f8a4a')
    # rosa del escudo de la careta
    if f.mc and f.mc[4]>520 and f.mc[2]>21 and not borr:c=D().bm(["..ddd..",".dplpd.","dplpppd","dpdllpd","dppddpd",".dpppd.","..ddd.."],f.mc[0]-7,f.mc[1]-7,cs);pega(o,c.sale(W,H),dil(Z['malla'],1)&~ade)
    # rosa del pelo y de la trenza
    fr=on|(al0<30);c=D().p(q([(102,40),(94,35),(93,42)]),'#3f8a4a').p(q([(118,40),(127,42),(124,48)]),'#3f8a4a').p(q([(103,45),(97,51),(105,51)]),'#2c6a38').bm(ROSA_,*q([(101,30)])[0],cs).ori('#16080e');pega(o,c.sale(W,H),~ade)
    if Z['mono'].sum()>24:yy,xx=np.nonzero(Z['mono']);c=D().bm([".ddd.","dplpd","dlppd","dpdpd",".ddd."],xx.mean()-5,yy.mean()-5,cs).ori('#16080e');pega(o,c.sale(W,H),dil(Z['pelo']|Z['mono'],3)&~Z['malla']&~Z['care']&~(Z['traje']&(Z['mono'].sum()<60)))
    return (o,Z) if zz else o
COL=dict(ojo=(90,40,255),mag=(255,255,0),hoja=(0,255,255),mono=(0,0,160),piel=(255,200,150),pelo=(200,120,255),malla=(60,60,60),puno=(255,160,0),gu=(0,0,0),care=(255,220,60),traje=(230,30,60),bota=(120,60,0),lin=(0,0,0))
def ver_m(k,j):
    f=abre(k,j);M=mascaras(f,k,j);o=f.o.copy();o[M['lib']]=(230,30,60)
    for n,m in M.items():
        if n!='lib':o[m]=COL[n]
    o=o*.65+f.o*.35;a=np.dstack([o,f.al]).astype(np.uint8);I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for q in range(-40,320,20):d.line([(q+f.dx,0),(q+f.dx,3 if q%100 else 9)],fill=(255,255,255,255));d.line([(0,q+f.dy),(3 if q%100 else 9,q+f.dy)],fill=(255,255,255,255))
    return np.array(I)
if __name__=='__main__':
    from hojas import hoja
    k=sys.argv[1];L=eval(sys.argv[2]);fn=ver_m if os.environ.get('M') else viste;hoja('brigid',k,list(L),float(sys.argv[3]),int(sys.argv[4]),fn=fn,out=f'/tmp/sk/v_{k}.png',crop=eval(sys.argv[5]) if len(sys.argv)>5 else None)
