"""Brisa "Capitana del cielo": sus mismos cuadros vestidos. Coordenadas relativas a la cabeza (cuadro 0 de reposo)"""
from vt import *
import vt,pickle,os
NF={'I':40,'A':60,'S':66,'U':72};PL,PT=26,22
P=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'brP2.pkl'),'rb'));BG=vt.P
VI={'I':0,'A':1,'S':2,'U':3}
def viento(k,j):   # 0 = quieto, 1 = capa y pluma jaladas hacia atrás
    if k=='I':return 0.
    if k=='A':return float(np.interp(j,[0,12,17,24,50,59],[0,.05,.75,.9,.55,.35]))
    if k=='S':return float(np.interp(j,[0,8,20,26,65],[0,.05,.55,1,1]))
    return float(np.interp(j,[0,5,9,16,24,31,34,43,48,71],[0,.1,.15,.4,.6,.75,.95,.8,1,1]))
def abre(k,j):
    f=V('brisa',k,j,(PL,PT,0,0));dx,dy,an=P[k,j][:3];f.dx,f.dy=dx+PL,dy+PT;f.X=f.xx-f.dx;f.Y=f.yy-f.dy;f.an=math.radians(an);ca,sa=cos(f.an),sin(f.an);u,v=f.X-84,f.Y-28;f.XR=u*ca+v*sa+84;f.YR=-u*sa+v*ca+28
    f.tx,f.ty=P[k,j][4]-dx,P[k,j][5]-dy;f.k,f.j=k,j;return f
def zon(f):
    k,j,X,Y,XR,YR,h,s,v=f.k,f.j,f.X,f.Y,f.XR,f.YR,f.h,f.s,f.v;bx=lambda a,b,c,d:(X>=a)&(X<c)&(Y>=b)&(Y<d)
    ojb=bx(60,60,86,88)|bx(96,60,123,88);brazo=k=='U' and j>43
    ojo=ojb&f.on&(((h>185)&(h<235)&(v>.3)&(s>.2))|((s<.14)&(v>.86))|(v<.34)&~((h<20)&(s>.5)&(v>.2)))|(bx(78,86,104,97)&f.on&((v<.6)|((h<20)&(s>.45)&(v>.5))))
    if (k=='I') or j<5:ojo|=(bx(70,64,82,82)|bx(102,64,113,82))&f.on&(v<.45)
    cy=np.zeros_like(f.on)
    if k!='I':cy=(f.al>8)&~ojo&(((h>140)&(h<215)&(v>.5)&(s>.05))|((s<.16)&(v>.62)&((h>120)&(h<260))));cy&=~(bx(70,100,104,118)&(s<.10)) if k!='A' or not 14<j<17 else True
    lb=np.where(XR<62,53-(XR-36)*.2,48.5)+np.where(XR>122,(XR-122)*.25,0)
    pelc=f.col(0,34,.28,.9,.27)|f.col(345,360,.28,.9,.27)
    gorra=f.on&(YR<lb)&(XR>14)&(XR<146)&(YR>-6)&~(pelc&(YR>42+(XR<80)*2-(XR<44)*3))&~cy
    vid0=f.col(36,72,.14,1,.72)&(f.al>=215)&~gorra&~ojb;vid=cv2.morphologyEx(vid0.astype(np.uint8),cv2.MORPH_OPEN,vt._el(4))>0
    l,c=cc(vid,30);c=[q for q in c if q[5]<900 and q[3]<34] or c;F=max(c,key=lambda q:q[5]) if c else None;lt=np.zeros_like(f.on);f.lam=None
    if F is not None:
        vid=l==F[0];lx,ly=F[6],F[7];f.lam=(lx,ly);lt=np.hypot(f.xx-lx,(f.yy-ly)*.8)<27
    halo=(f.al>4)&(f.al<215)&(h>18)&(h<110)&(np.hypot(f.xx-f.lam[0],f.yy-f.lam[1])<(58 if k!='I' else 0) if f.lam else False)
    rojo=(f.col(340,360,.55,1,.42)|f.col(0,9,.62,1,.42))&~gorra&~lt
    l,c=cc(rojo,1);rojo&=np.isin(l,[q[0] for q in c if q[5]>40 or f.dx+44<q[6]<f.dx+112])
    met=f.on&lt&~vid&f.col(18,66,.32,1,.26)&~((h<24)&(v<.6))
    if f.lam and k in 'IAS' and (k!='A' or j<9):met&=np.abs(f.xx-f.lam[0])<(13 if k=='I' else 15)
    if k=='I' or (k!='U' and j<13):met|=f.on&lt&~vid&f.col(24,66,.18,1,.3)&(f.xx>f.lam[0]-13)&(f.xx<f.lam[0]+13) if f.lam else False
    if k=='I' and f.lam:met&=(f.xx<f.lam[0]+9)|(v>.52)&(f.xx<f.lam[0]+14)
    tr=(f.col(34,64,.12,.95,.55)|f.col(26,34,.52,.95,.55))&~met&~vid&~halo&~gorra&~ojb&(Y>84)
    piel=((f.col(0,34,.06,.45,.74)|f.col(0,34,.06,.34,.62)|f.col(34,44,.06,.2,.8)|f.col(345,360,.06,.46,.72)))&~ojo&~gorra&~tr|(bx(58,56,120,100)&f.col(0,44,.06,.5,.66));piel&=~cy&~vid&~met
    ha,hb,hc=hem(k,j);xl,xr=lado(f);xh=np.clip(X,xl,xr);yh=ha*(xh-75)**2+hb*(xh-75)+hc;azul=f.col(203,264,.30,1,.09,.72)&~gorra&(Y>86)&(Y<yh+1)
    if k=='U' and 8<j<44:azul|=bx(114,48,152,118)&f.on&~cy&~gorra&~met&~tr&~vid&~piel&(v>.09)&(v<.42)&(s<.40)
    bl=f.on&(s<.12)&(v>.66)&bx(68,100,106,118)&~piel&~cy
    kk=dict(I=0,S=.35).get(k,0) if k in 'IS' else (.35 if j<13 else .65) if k=='A' else np.interp(j,[8,9,31,32,43,44],[.5,.65,.65,1,1,1.25]);re=(Y>yh-2)&(X>xl-5-np.clip(Y-f.ty-141,0,99)*kk)&(X<132);pan=re&f.on&(v>.055)&~met&~vid&~cy&~rojo&(((v<.34)&((s<.42)|(v<.16)))|((v<.55)&(h>14)&(h<75)&(f.xx>(f.lam or (0,0))[0]+8)))&~(lt&(f.xx<(f.lam or (0,0))[0]+(9 if k=='I' else 13)))
    pelo=(f.col(0,34,.28,.92,.13,.86)|f.col(345,360,.28,.92,.13,.6))&~rojo&~ojo&~met&~gorra&~piel&~vid&~halo&~re&~((Y>150)&(X>58))
    Z=zonas(f,dict(ojo=ojo,cy=cy,gorra=gorra,rojo=rojo,vid=vid,met=met,piel=piel,bl=bl,tr=tr,azul=azul,pan=pan,pelo=pelo),lin=(v<.075)&(f.al>60),mn=3);Z['halo']=halo;return Z
def _hem(k,j):   # curva del filo del saco (donde va el fajín)
    f=abre(k,j);tx,ty=f.tx,f.ty;m=f.col(24,64,.12,.95,.5)&(f.X>tx+52)&(f.X<tx+118)&(f.Y>ty+130)&(f.Y<ty+156)
    if k=='U' and j>43:m=f.col(24,64,.3,.95,.4)&(f.X>38)&(f.X<100)&(f.Y>130)&(f.Y<150)
    if k=='U' and 31<j<44:m=f.col(24,64,.3,.95,.4)&(f.X>42)&(f.X<104)&(f.Y>130)&(f.Y<150)
    xs=np.where(m.any(0))[0]
    if len(xs)<16:return None
    ys=np.array([np.where(m[:,x])[0][-1] for x in xs],float);w=np.ones(len(xs),bool)
    for _ in range(5):
        if w.sum()<14:return None
        q=np.polyfit(xs[w]-f.dx-75,ys[w]-f.dy,2);e=np.abs(np.polyval(q,xs-f.dx-75)-(ys-f.dy));w=e<max(2.6,np.median(e[w])*1.6)
    return (*q,w.sum())
_HE={}
def hem(k,j):
    if not _HE:
        pf=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'brH.pkl')
        if os.path.exists(pf):_HE.update(pickle.load(open(pf,'rb')))
        else:
            for kk in NF:
                R={}
                for jj in range(NF[kk]):
                    if (kk=='U' and 43<jj<58) or (kk=='A' and 14<jj<17):continue
                    r=_hem(kk,jj)
                    if r is not None and abs(r[0])<.02 and abs(r[1])<.4:R[jj]=r
                K_=sorted(R);G=[(0,20,60)] if kk=='I' else []
                for jj in range(NF[kk]):
                    f=abre(kk,jj);cr=[q for q in K_ if abs(q-jj)<=3 and P[kk,q][6]==P[kk,jj][6]] or [min(K_,key=lambda q:abs(q-jj) if not(kk=='U' and jj>43) else (0 if q>57 else 99)+abs(q-jj)*.01)]
                    _HE[kk,jj]=tuple(float(np.median([R[q][i]-(0 if i<2 else P[kk,q][5]-P[kk,q][1]) for q in cr])) for i in range(3))
            pickle.dump(_HE,open(pf,'wb'))
    a,b,c=_HE[k,j];return a,b,c+P[k,j][5]-P[k,j][1]
def lado(f):   # extremos izquierdo y derecho de la cintura
    tx=f.tx
    if f.k=='U' and f.j>43:return 41,95
    if f.k=='U' and f.j>31:return 47,102
    if f.k=='U' and f.j>8:return tx+61,tx+107
    return tx+62,tx+108
_C=[]
def capref(f):   # distancia a la gorra original (0 = adentro): lo cercano es su resplandor, no un rayo que cruza
    if not _C:
        g=abre('U',64);z=zon(g)['gorra'];z=cv2.morphologyEx(z.astype(np.uint8),cv2.MORPH_CLOSE,vt._el(6));_C.append((cv2.distanceTransform(1-z,cv2.DIST_L2,5),g.dx,g.dy))
    d,x,y=_C[0];return cv2.warpAffine(d,np.float32([[1,0,f.dx-x],[0,1,f.dy-y]]),(f.W,f.H),flags=0,borderValue=99)
def viste(k='I',j=0,zz=0):
    f=abre(k,j);X,Y,XR,YR=f.X,f.Y,f.XR,f.YR;W,H=f.W,f.H;b=B4(H,W);Z=zon(f);al0=f.al.copy();vi=viento(k,j);w=2*pi*(j/40 if k=='I' else j/24);D=lambda:BG(W,H,2);N=0 if k=='I' else 1
    q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];ca,sa=cos(f.an),sin(f.an);qr=lambda L:[((x-84)*ca-(y-28)*sa+84+f.dx,(x-84)*sa+(y-28)*ca+28+f.dy) for x,y in L]
    # pelo rubio con puntas turquesa
    r=np.hypot(X-60,(Y-85));m=Z['pelo']&(X<56);r1=max(np.percentile(r[m],98) if m.sum()>50 else 90,80)
    R1=ramp(f.L,[(.08,'#5a2a0c'),(.18,'#a45c18'),(.28,'#dc942c'),(.38,'#f8c04a'),(.48,'#ffe48a'),(.65,'#fff8d0')]);R2=ramp(f.L,[(.08,'#0a4a5a'),(.16,'#128a9a'),(.24,'#28c4c8'),(.34,'#6af0e4'),(.5,'#d0fff4')])
    f.pin(Z['pelo'],grad((r-r1*.56)/(r1*.40)*((X<58)&(Y>56)),R1,R2,b,5))
    f.pin(Z['azul'],[(.03,'#063028'),(.12,'#0a5444'),(.20,'#0f7c60'),(.30,'#26ac80'),(.45,'#7ae8b4')]);f.pin(Z['tr'],[(.3,'#a86410'),(.6,'#f0b030'),(.85,'#ffe27a'),(1,'#fff6c0')])
    f.pin(Z['rojo'],[(.1,'#5a0a1a'),(.25,'#c0182c'),(.4,'#f03a44'),(.7,'#ff8a80')]);f.pin(Z['vid'],[(.4,'#1a8ac0'),(.65,'#4ad8f0'),(.85,'#b8fbff'),(1,'#ffffff')])
    f.pin(Z['met'],[(.15,'#5a2c0c'),(.35,'#a86a1c'),(.55,'#e8a838'),(.8,'#ffe08a')])
    # pantalón rayado que sigue cada pierna, y botas
    pz=Z['pan']&(Y>f.ty+140);ha,hb,hc=hem(k,j);xl,xr=lado(f);xm=(xl+xr)/2+(4 if k!='I' else 0);st=np.zeros((H,W));bo=np.zeros((H,W),bool)
    if k=='U' and 8<j<32:
        iz=pz&((X<90)|(Y>186));de=pz&~iz;st=np.where(iz,X-(-.62*(Y-145)),X+(np.abs(Y-162))*.5);bo=(iz&(Y>f.ty+168))|(de&(Y>f.ty+158)&(X<f.tx+112))
    else:
        for m in(pz&(X<xm),pz&(X>=xm)):
            if m.sum()<40:continue
            yy=np.where(m.sum(1)>4)[0];yb=yy[-1];c=[(y,np.mean(np.where(m[y])[0])) for y in yy if yb-6>y>yb-34];sl=np.polyfit([a[0] for a in c],[a[1] for a in c],1)[0] if len(c)>8 else 0;sl=np.clip(sl,-1.1,1.1);st[m]=(X-sl*(Y-145))[m];bo|=m&(f.yy>yb-21)
    ra=(np.floor((st+200)/5)%2)==0;sh=np.clip((f.L-.05)/.16,0,1);C1=ramp(sh,[(0,'#9a8468'),(.5,'#e8d8b4'),(1,'#fff4d8')]);C2=ramp(sh,[(0,'#5a1424'),(.5,'#a82a38'),(1,'#d04a50')]);f.pin(pz,np.where(ra[...,None],C1,C2))
    f.pin(bo,ramp(sh,[(0,'#3a1c0c'),(.4,'#7a4420'),(.8,'#b87838'),(1,'#e0a860')]));e=bo&~np.roll(bo,3,0)&np.roll(pz,3,0)&(np.roll(pz&~bo,3,0));f.o[e]=K('#ffd04a')
    # luz del farol: turquesa
    ha_=Z['halo']&(al0<215);f.o[ha_]=ramp(f.L,[(.2,'#2ab8c8'),(.6,'#7af4ec'),(.9,'#e0fffa')])[ha_]
    g=Z['gorra'];f.pin(g,[(0,'#070810'),(.1,'#0e1120'),(.3,'#1c2238')])
    o=f.fin();X_,Y_=0,0
    gy=g&(YR<30);o[g&((YR<34)|(XR<30)|(XR>138))]=0;o[dil(g,2)&(YR<26)&(XR>12)&(XR<146)&~Z['cy']&~Z['pelo']&~Z['piel']]=0
    aura=float(np.interp(j,[15,19],[0,1])) if k=='U' else 0.
    # --- piezas de atrás: faldones del abrigo y pluma
    hy=lambda x:ha*(x-75)**2+hb*(x-75)+hc
    c=D();sw=3.2*sin(w*(1 if k=='I' else 2));s2=3.2*sin(w*(1 if k=='I' else 2)+1.5);yl,yr=hy(xl),hy(xr)
    def faldon(x,y,an,L,a,tipo):   # tira de tela que cuelga y ondea
        C=[(x,y)];
        for i in range(8):t=(i+1)/8;aa=an+a*sin(w*(1 if k=='I' else 2)-i*.7)*t;C.append((C[-1][0]+L/8*cos(aa),C[-1][1]+L/8*sin(aa)))
        nx,ny=cos(an+pi/2),sin(an+pi/2);A=[(p[0]+nx*(5+9*i/8),p[1]+ny*(5+9*i/8)) for i,p in enumerate(C)];B=[(p[0]-nx*(5+7*i/8),p[1]-ny*(5+7*i/8)) for i,p in enumerate(C)]
        pt=[(C[-1][0]+cos(an)*v,C[-1][1]+sin(an)*v) for v in(-5,)];c.p(q(A+[pt[0]]+B[::-1]),'#0a5444').som('#0f7c60',q([(a_[0]*.7+c_[0]*.3,a_[1]*.7+c_[1]*.3) for a_,c_ in zip(A,C)]+C[::-1]));c.ln(q([A[-1],pt[0],B[-1]]),'#ffd04a')
        return A,B
    ang=pi/2
    faldon(xl+8,yl-2,ang+.22+vi*1.02,40+6*vi,.10+.16*vi,0);faldon(xr-9,yr-2,ang-.26+vi*1.0,38+4*vi,.10+.16*vi,1)
    c.ori('#04120e');fa=c.sale(W,H);fa[f.yy>PT+(190 if k!='U' else 277)]=0
    # pluma
    c=D();S=[(56,22)];n=13;a=-2.62+.10*sin(w)-.0*vi
    for i in range(n):
        t=i/n;a+=-(.045+.05*t)*(1-vi*.55)+(.05+.035*vi)*sin(w*(1 if k=='I' else 2)-i*.5)*(.3+t);S.append((S[-1][0]+5.2*cos(a),S[-1][1]+5.2*sin(a)))
    up=[];dn=[]
    for i,(x,y) in enumerate(S):
        t=i/n;x2,y2=S[min(i+1,n)];x1,y1=S[max(i-1,0)];l=math.hypot(x2-x1,y2-y1) or 1;nx,ny=(y2-y1)/l,-(x2-x1)/l;wd=12.5*sin(pi*min(1,t*.86+.12))**.8
        if ny>0:nx,ny=-nx,-ny
        up.append((x+nx*wd*.72,y+ny*wd*.72));k_=1 if i%3 else .55;dn.append((x-nx*wd*1.02*k_,y-ny*wd*1.02*k_))
    c.p(qr(up+dn[::-1]),'#eafffa').som('#8af0e4',qr([(p[0]*.55+s_[0]*.45,p[1]*.55+s_[1]*.45) for p,s_ in zip(dn,S)]+dn[::-1])).som('#5ad0d0',qr(dn[8:]+[S[-1]]+S[8:][::-1])).ln(qr(S[:-1]),'#5ac8d0');c.ori('#0a2a34');plu=c.sale(W,H)
    # --- piezas de adelante: sombrero
    A=[(18,24),(22,38),(36,50),(60,48),(84,44),(108,46),(134,50),(142,37),(140,20),(128,24),(120,12),(104,2),(84,-2),(64,2),(46,14),(34,26)]
    c=D().p(qr(A),'#1e2438').som('#2c3654',qr([(46,14),(64,2),(84,-2),(104,2),(120,12),(126,24),(104,16),(84,13),(62,17),(38,28)])).som('#141828',qr([(20,32),(36,43),(60,41),(84,36),(108,38),(136,43),(136,52),(34,52),(20,40)]))
    c.ln(qr([(18,26),(34,29),(48,20),(66,14),(84,11),(104,14),(124,25),(140,22)]),'#ffd04a',2).ln(qr([(34,30),(48,21),(66,15),(84,12)]),'#fff0a0',1);c.ori('#070810');som=c.sale(W,H)
    x,y=qr([(95,29)])[0];c=D().bm(["....www....","g..wwwww..g","gg.wkwkw.gg","ggggwwwgggg",".gg.wkw.gg.","....w.w...."],x-10,y-7,dict(w='#fff8e8',k='#101018',g='#ffc83a'));c.ori('#070810');som=pega(som,c.sale(W,H))
    # --- fajín pegado al filo del saco
    cu=(Z['azul']|Z['tr']|Z['pan']|((Z['lin']|Z['bl']|Z['rojo'])&(X>xl)&(X<xr)))&(X>=xl-3)&(X<=xr+3);yh=hy(X);ban=cu&(Y>yh-7)&(Y<yh+3.5);o[ban]=(*K('#d8243a'),255);o[ban&(Y>yh-1)]=(*K('#a01428'),255);o[ban&(Y<yh-5)]=(*K('#f04a56'),255);bd=cu&(((Y>=yh+3.5)&(Y<yh+5.5))|((Y<=yh-7)&(Y>yh-9)));o[bd]=(*K('#2a0a14'),255)
    xb=xl+(xr-xl)*.50;yb=hy(xb)-2;c=D();sk=-10*vi+2*sin(w*(1 if k=='I' else 2)+.8)
    xc=xr-9;yc=hy(xc);c.p(q([(xc-3,yc),(xc+5,yc),(xc+9+sk,yc+17),(xc+3+sk,yc+21),(xc-1+sk,yc+13),(xc-5+sk,yc+17)]),'#d8243a').som('#a01428',q([(xc+1,yc+2),(xc+5,yc+2),(xc+10+sk,yc+19),(xc+5+sk,yc+19)])).ori('#2a0a14')
    c2=D().r(*q([(xb-5,yb-4)])[0],*q([(xb+4,yb+4)])[0],'#ffd04a').r(*q([(xb-2,yb-2)])[0],*q([(xb+1,yb+1)])[0],'#6a1020').ori('#2a0a14')
    fj=pega(c.sale(W,H),c2.sale(W,H))
    # --- charreteras
    c=D();ho=[".ggg.","ggygg","g.g.g"];co=dict(g='#f0b030',y='#fff0a0');xs=((38,100),) if k=='U' and j>43 else ((44+f.tx+8,101+f.ty),(100+f.tx,102+f.ty)) if k=='U' and j>31 else ((62+f.tx,108+f.ty),(104+f.tx,108+f.ty))
    for x,y in xs:c.bm(ho,x+f.dx,y+f.dy,co)
    pega(o,c.sale(W,H),Z['azul'])
    # --- armar por capas. Los efectos del clip que cruzan por delante se quedan adelante
    ef=np.zeros((H,W),bool)
    if k=='U' and j>43:rf=capref(f);ef=Z['cy']&(al0>30)&~((rf>0)&(rf<10));l_,c_=cc(ef&(rf==0),1);ef&=~((rf==0)&~np.isin(l_,[q[0] for q in c_ if q[5]>120 and j<60]))
    elif k=='A' and 14<j<44:ef=Z['cy']&(al0>30)&~((YR<52)&(XR<138))
    man=Z['piel']&(Y>84)|Z['met']|Z['vid'];nada=al0<8
    pega(o,fj,~ef&~dil(man,1)&(cu|(Y>hy(X)+2)))
    pega(o,som,~ef&~(man&(Y<70)))
    if ef.any():
        q_=ef&(som[...,3]>0);a_=al0[q_][:,None]/255.;o[q_]=np.dstack([(f.o[q_]*a_+som[q_][:,:3]*(1-a_))[None],np.full((1,q_.sum(),1),255)])[0].astype(np.uint8)
    q0=o[...,3].copy();o=detras(o,plu);o=detras(o,fa)
    if aura>0:   # el resplandor también rodea sombrero, pluma y faldones
        ex=((som[...,3]>0)|(plu[...,3]>0)|(fa[...,3]>0)).astype(np.uint8);d=cv2.distanceTransform(1-ex,cv2.DIST_L2,5);a_=np.clip(1-d/8,0,1)*170*aura*(ex==0);m=a_>o[...,3];o[m]=np.dstack([np.full((1,m.sum(),3),(96,232,226)),a_[m][None,:,None]])[0].astype(np.uint8)
    return (o,Z) if zz else o
if __name__=='__main__':
    from hojas import hoja
    k=sys.argv[1];L=eval(sys.argv[2]);hoja('brisa',k,list(L),float(sys.argv[3]),int(sys.argv[4]),fn=viste,out=f'/tmp/sk/v_{k}.png',crop=eval(sys.argv[5]) if len(sys.argv)>5 else None)
