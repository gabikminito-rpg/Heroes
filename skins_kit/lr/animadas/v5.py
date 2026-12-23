"""Viste cuadro por cuadro a Aramis, Dakota, Helena, Hiedra y Nieves. python3 v5.py ver aramis a 0,5,9 3 5 [x0,y0,x1,y1]"""
import sys,os
sys.path.insert(0,'/tmp/s5')
from base5 import *
from kit import *
from s1 import star,dest,W
from s2 import ero,dil,rosa
RAD=dict(patina=(46,62))
def arregla(R):
    """un cuadro que se sale de sus vecinos toma el promedio"""
    R=[list(r) for r in R];n=len(R)
    for v in range(3):
        for i in range(n):
            a=[R[j] for j in range(max(0,i-3),min(n,i+4)) if j!=i];mx,my=np.median([q[0] for q in a]),np.median([q[1] for q in a])
            if abs(R[i][0]-mx)+abs(R[i][1]-my)>26:R[i][0],R[i][1]=mx,my
    return R
_p={}
def cab(h,k,i):
    if (h,k) not in _p:_p[h,k]=arregla(sigue(h,k,rad=RAD.get(h,(46,40))))
    r=_p[h,k][i];return int(r[0]),int(r[1])
def comps(q,con=8):return cv2.connectedComponentsWithStats(q.astype(np.uint8),connectivity=con)
def caja5(f,x0,y0,x1,y1):return (f.X>=x0)&(f.X<=x1)&(f.Y>=y0)&(f.Y<=y1)
def rp(f,q,C,lo=None,hi=None,g=1):f.ramp(q,R(*C.split()),lo,hi,g)
def fig(h,k,i):
    f=Fig(fr5(h,k)[i]);f.al=f.o[...,3];f.op=f.al>20;f.Fx,f.Fy=(round(v) for v in off(h,k));return f
def abre(q,n):return cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)))>0
# ------------------------------------------------------------------ Aramis · Rosa negra
def aramis(k,i):
    h='aramis';f=fig(h,k,i);dx,dy=cab(h,k,i);B=lambda x0,y0,x1,y1:caja5(f,x0+dx,y0+dy,x1+dx,y1+dy);A=k!='i';sol=f.al>200
    cara=B(60,66,124,113)&~f.m((190,250),(.45,1),(.05,.45));piel=f.m((5,36),(.08,.46),(.72,1));suelo=f.Fy+168
    ojos=B(60,68,124,101)&~f.m((190,250),(.45,1),(.05,.45));az=f.m((203,246),(.3,1),(.1,1))&~(ojos&(f.V>.3));tab=az&(f.Y>104+dy)
    efe=np.zeros_like(f.op)
    if A:efe=(f.m((160,204),(.1,1),(.45,1))|f.m(sa=(0,.2),v=(.45,1))&(f.al<236))&~(cara&sol)
    pin=f.m(sa=(0,.24),v=(.5,1))&~B(60,66,124,101)&~efe&~piel
    plu=pin&B(0,2,60,46)&abre(pin,3);bl=pin&~plu
    if A:   # destello blanco pegado al tajo
        n,L,S,_=comps(efe|bl&~B(44,100,128,176));cer=dil(efe,2)
        for c in range(1,n):
            q=L==c
            if (q&efe).sum()>30:efe|=q&bl
        bl&=~efe
    man=abre(bl,3);man=dil(man,1)&bl&(f.Y>98+dy)&(f.Y<160+dy);hoja=bl&~man
    if A and efe.any():
        n,L,S,_=comps(man)
        for c in range(1,n):
            q=L==c;b=dil(q,1)&~q
            if (b&efe).sum()>.22*b.sum() or (S[c][2]>46 and S[c][4]>300 and k=='s' and 16<=i<=22):efe|=q;man&=~q
    cu=man&B(66,100,96,120) if k=='i' else np.zeros_like(man)
    pel=f.m((4,32),(.42,1),(.12,.86))&~piel;ys,xs=np.where(tab)
    if len(xs)>60:x0,x1=np.percentile(xs,4),np.percentile(xs,96)
    else:x0,x1=60+dx,98+dx
    cint=pel&caja5(f,x0-1,118+dy,x1+1,suelo-12)&(f.Y>120+dy);bot=pel&(f.Y>suelo-9)&caja5(f,x0-22,0,x1+26,999);pel&=~cint&~bot
    rp(f,az,'140e1a 221828 36283e 504058',34,128);rp(f,tab,'16101c 261a2c 3a2a42',34,125);rp(f,plu,'5a0a1e 9a1430 d82a48 ff6a78',120,245)
    rp(f,pel,'4a0c20 7e1630 b82844 e4505e ff9a92',34,132);rp(f,man,'5a0a1e 8e1430 c8284a ee5a6a',130,248);rp(f,cu,'d8ccd8 ffffff',150,240);rp(f,cint|bot,'2a1420 4a2030 74303e',28,100);rp(f,hoja,'7a1230 d83a58 ffb0b4 ffffff',95,235)
    if A:
        rp(f,efe,*(('8a0e2a c01a3c e83e5c ff8a98 ffdcdc',110,252,1.35) if k=='u' else ('7a0a24 c01a3c f0506a ffb4ba ffffff',95,250,1.25)))
        rp(f,f.m((44,84),(.12,1),(.35,1))&~efe&~cara&~caja5(f,56+dx,30+dy,130+dx,suelo),'c8861c ffc83a ffe9a0 ffffff',110,245)
    f.limpia((200,250),(.3,1),(.08,.5),no=cara,osc=60)
    # espinas de oro, hoja y rosas del sombrero
    som=az&(f.Y<92+dy);T=lambda P:[(x+dx,y+dy) for x,y in P]
    l=C(f.w,f.h);l.ln(T([(28,52),(44,46),(58,42),(74,40),(94,40),(110,40),(128,44)]),hx('e8b040'),1);[l.px(x+dx,y+dy,hx('e8b040')) for x,y in((40,45),(52,41),(66,38),(84,38),(102,38),(120,40))];f.put(l,recorte=som)
    lib=~efe
    l=C(f.w,f.h);l.p(T([(56,44),(46,50),(50,40)]),hx('3a7a3a'));l.p(T([(72,42),(84,48),(76,36)]),hx('3a7a3a'));rosa(l,62+dx,38+dy,10);l.ori();f.put(l,recorte=lib)
    l=C(f.w,f.h);rosa(l,46+dx,46+dy,6,'7a0e28','c0243e');l.ori();f.put(l,recorte=lib)
    if len(xs)>60 and not(k=='u' and 21<=i<=49):l=C(f.w,f.h);rosa(l,(x0+x1)/2,min(112+dy,ys.min()+5),4.6);l.ori();f.put(l,recorte=lib)
    return f.a
# ------------------------------------------------------------------ Dakota · Vaquera galactica
def dakota(k,i):
    h='dakota';f=fig(h,k,i);dx,dy=cab(h,k,i);B=lambda x0,y0,x1,y1:caja5(f,x0+dx,y0+dy,x1+dx,y1+dy);A=k!='i';fy=f.Fy;fx=f.Fx;P_=lambda P:f.pol([(x+dx,y+dy) for x,y in P])
    baja=k=='u' and 2<=i<=22
    if baja:som=f.pol([(x+dx-11,y+dy-17) for x,y in((12,12),(152,12),(152,92),(112,92),(100,94),(66,82),(50,71),(34,63),(12,52))])
    else:som=P_([(-2,-2),(148,-2),(148,48),(108,52),(80,52),(50,48),(36,54),(26,66),(-2,62)])
    cara=(B(58,54,122,100) if not baja else f.pol([(x+dx-11,y+dy-17) for x,y in((56,80),(112,90),(130,120),(60,122))]))
    piel=f.m((0,36),(.06,.42),(.78,1));ojo=B(60,68,122,97)&f.m((24,50),(.5,1),(.4,1)) if A and not baja else np.zeros_like(f.op);ojo|=dil(ojo,3)&B(60,68,122,97)&f.m((6,50),(.55,1),(.1,1)) if ojo.any() else ojo
    tron=caja5(f,fx+20,fy+102,fx+118,fy+190)
    fog=np.zeros_like(f.op)
    if k=='a' and i>=18 or k=='u' and i>=29:   # fogonazo y chispas
        br=(f.X>fx+104)&(f.Y<fy+150)&f.op&(f.m((18,70),(.18,1),(.8,1))|f.m(sa=(0,.18),v=(.93,1)));br&=~B(20,-4,124,104)&~caja5(f,fx+14,fy+100,fx+104,fy+192);n,L,S,_=comps(br)
        for c in range(1,n):
            q=L==c
            if (q&f.m((30,64),(.4,1),(.85,1))).sum()>5 or S[c][4]<12:fog|=q
        if fog.any():fog|=dil(fog,3)&f.m((6,70),(.3,1),(.4,1))&~B(20,-4,124,104)&~caja5(f,fx+14,fy+100,fx+104,fy+192)
    caf=f.m((6,48),(.3,1),(.12,1))&~piel&~ojo&~fog
    caf|=f.m((0,8),(.3,.72),(.12,.62))&~fog
    # abajo: el lazo colgado (grupo alto) y las botas (grupos bajos)
    zb=caf&(f.Y>fy+133);laz=np.zeros_like(f.op);bot=laz.copy();n,L,S,_=comps(dil(f.op&~f.m((190,232),(.2,1),(.2,1))&~f.m((340,12),(.5,1),(.4,1))&~piel&(f.Y>fy+133),0)&(caf|(f.lum<70))&f.op)
    ta=f.m((24,50),(.2,1),(.45,1));lz=ta&(f.Y>fy+128)&(f.Y<fy+192)&~fog
    if lz.sum()>60 and not(k=='u' and i>=23):
        n2,L2,S2,_=comps(dil(lz,3));c=max(range(1,n2),key=lambda c:(lz&(L2==c)).sum());x0,y0,w_,h_=S2[c][:4];coil=caja5(f,x0-1,y0-1,x0+w_,y0+h_);laz=zb&coil&(dil(ta&coil,4)|(f.Y<fy+168))
    else:coil=np.zeros_like(f.op)
    bot=caf&(f.Y>fy+168)&~laz
    pz=B(-26 if k=='a' else 20,38,136,140)&~som
    pelo=caf&~som&~laz&~bot&pz
    if k=='s':
        cu=caf&~laz&~bot;fuera=cu&~(P_([(24,48),(130,48),(134,92),(130,140),(96,140),(96,100),(66,100),(64,140),(44,140),(27,110)])|som)
        if i<28:   # aro que gira sobre el sombrero
            n3,L3,S3,_=comps(f.op&(f.lum>40)&~piel&(f.Y<30+dy));fuera|=cu&(f.Y<9+dy)|cu&B(-90,-60,14,60)&~som
        lejos=~P_([(3,26),(34,17),(44,7),(107,7),(113,27),(143,25),(143,50),(134,60),(26,66),(3,60)])&~B(20,44,136,145)&~caja5(f,fx+22,fy+44,fx+134,fy+192);fuera|=(f.m((6,85),(.2,1),(.15,1))|f.m((330,6),(.2,1),(.15,1)))&(lejos|(f.X<fx+27)&(f.Y>62+dy))&~piel
        fuera|=f.m((38,90),(.3,1),(.18,.85))&~coil&~ojo&~piel
        laz|=fuera;pelo&=~fuera
    ropa=caf&~som&~laz&~bot&~pelo          # fundas y cinto
    rp(f,caf&som&~laz,'5a6a98 a4b4d8 dce6fa ffffff',44,134,.9);rp(f,pelo,'5a1a7a 8c2aa8 c83ec8 f56ad8 ffaef0',44,128);rp(f,bot,'5a1a7a a83ac8 f56ad8',34,100);rp(f,ropa,'1c1640 3a3084 5a4ab0',30,120)
    rj=f.m((338,12),(.24,1),(.22,1))&~piel&~fog&~ojo;ban=rj&som&f.m((340,10),(.6,1),(.4,1));rp(f,ban,'12a0cc 2ad4f4 a4fbff',44,110);cam=rj&~ban&~B(62,60,100 if baja else 120,92)&(f.a[...,:3]==f.o[...,:3]).all(-1);rp(f,cam,'140f30 201a4c 32287a 5044b4',50,176)
    cu2=f.m(sa=(0,.3),v=(.7,1))&caja5(f,fx+50,fy+98,fx+98,fy+142)&~piel&~fog&(f.X<fx+96);f.a[cu2,:3]=hx('5af0ff')
    jn=f.m((188,232),(.2,1),(.26,1))&(f.Y>fy+128)&~fog;gr=np.zeros_like(f.op)
    if A:   # pistolas y humo
        gr=(f.m((190,300),(0,.42),(.1,1))|f.m(sa=(0,.24),v=(.12,1)))&~jn&~piel&~cu2&~fog&~B(58,54,122,86)&~som
        gr&=~(f.m((195,232),(.22,.6),(.35,1))&caja5(f,fx+44,fy+136,fx+118,fy+182))
        hum=gr&((f.al<225)|(f.S<.2)&(f.V>.4)&(f.Y<fy+84))
        gr&=(f.lum>40)
        if k!='s':rp(f,gr&~hum,'3a2a86 6a78c0 b4c8f4 ffffff',50,205)
        rp(f,hum if k!='s' else (gr|f.m((130,200),(.1,1),(.3,1)))&~caja5(f,fx+30,fy+60,fx+124,fy+190),'9a5af0 c894ff f0d8ff',90,220)
    alt=fy+164;rp(f,jn&(f.Y<=alt),'8a9ac8 c4d0ee f0f4ff',70,150);rp(f,jn&(f.Y>alt),'12b8e0 8af6ff',90,165)
    if A and fog.any():rp(f,fog,'b428c0 f04ad0 5af0ff c8fcff ffffff',110,250,1.15)
    if laz.any():rp(f,laz,'0e6aa4 12b8e0 5af0ff d8ffff',56,190);f.a[dil(laz,1)&(f.lum<52)&f.op&(f.a[...,:3]==f.o[...,:3]).all(-1),:3]=hx('14143c')
    f.limpia((8,48),(.36,1),(.12,.8),no=cara|piel|ojo|fog,osc=60)
    l=C(f.w,f.h)
    # luces del traje y estrella del cinto
    l.r(fx+60,fy+136,fx+94,fy+141,hx('2a2260'));l.ori();star(l,fx+77,fy+139,6,hx('ffe14d'));f.put(l,recorte=f.op&~gr&~coil&~fog&~piel) if k in'is' or baja else None
    l=C(f.w,f.h);l.r(fx+54,fy+150,fx+57,fy+163,hx('f56ad8'));l.r(fx+92,fy+150,fx+95,fy+163,hx('f56ad8'));f.put(l,recorte=jn)
    # estrella y luces del sombrero
    ex,ey=(88+dx,26+dy) if not baja else (92+dx-11,46+dy-17);l=C(f.w,f.h);star(l,ex,ey,9,hx('ffe14d'));l.px(ex-2,ey-3,W);l.ori();f.put(l,recorte=~laz)
    if not baja:l=C(f.w,f.h);l.ln([(20+dx,44+dy),(34+dx,38+dy),(50+dx,36+dy)],hx('5af0ff'),1);l.ln([(108+dx,44+dy),(122+dx,42+dy),(132+dx,36+dy)],hx('5af0ff'),1);f.put(l,recorte=som&caf&~laz)
    return f.a
# ------------------------------------------------------------------ Helena · Fenix
FX5=["..r.....r..",".rr..r..rr.","rrr.rrr.rrr","rrrrrorrrrr",".rrrrorrrr.","..rrroorr..","....rrr....","...rrorr...","..rr.o.rr..","..r..o..r.."]
def llama(l,x,y,s_,a,C=('ff5a14','ffb02e','fff2b4')):
    u,v=math.cos(a),math.sin(a)
    for c,z in zip(C,(1,.62,.3)):
        q=s_*z;l.p([(x+u*q*1.5,y+v*q*1.5),(x-v*q*.62+u*q*.2,y+u*q*.62+v*q*.2),(x-u*q*.6-v*q*.3,y-v*q*.6+u*q*.3),(x-u*q*.6+v*q*.3,y-v*q*.6-u*q*.3),(x+v*q*.62+u*q*.2,y-u*q*.62+v*q*.2)],hx(c))
def hoplita(k,i):
    h='hoplita';f=fig(h,k,i);dx,dy=cab(h,k,i);B=lambda x0,y0,x1,y1:caja5(f,x0+dx,y0+dy,x1+dx,y1+dy);A=k!='i';fy=f.Fy;fx=f.Fx;P_=lambda P:f.pol([(x+dx,y+dy) for x,y in P]);sol=f.al>236
    cara=B(58,66,110,108);piel=f.m((6,36),(.06,.42),(.8,1))
    ojo=B(58,70,112,96)&f.m((20,52),(.5,1),(.5,1)) if A else np.zeros_like(f.op)
    if ojo.any():ojo|=dil(ojo,2)&B(58,70,112,96)&f.m((6,52),(.5,1),(.2,1))
    yel=P_([(42,18),(94,18),(112,32),(122,70),(100,72),(80,64),(54,70),(44,52)])
    efe=np.zeros_like(f.op)
    if A:
        efe=f.op&~sol&(f.lum>34);br=f.m((28,64),(.06,1),(.86,1))|f.m(sa=(0,.2),v=(.9,1));br&=~piel&~yel|f.m((36,60),(0,1),(.9,1))&(f.S<.5);br&=~ojo&~cara
        n,L,S,_=comps(br)
        for c in range(1,n):
            q=L==c
            if S[c][4]>14 and (dil(q,2)&efe).any() or S[c][4]>220:efe|=q
        efe&=~(piel&caja5(f,fx+20+dx,fy+60,fx+130+dx,fy+190)&sol&(f.S>.2))
    osc=f.op&sol&(f.lum<58)&~efe&~((f.S>.5)&((f.H>338)|(f.H<16))&(f.V>.16));blob=abre(osc,3);ran=P_([(80,42),(114,42),(114,64),(84,62)]);pel=ero(blob,2)&(f.Y<fy+142+dy)&~ran&~(yel&(f.X>76+dx));pel|=ero(blob,1)&P_([(48,54),(122,54),(122,82),(48,82)])&~(yel&(f.lum>60));pel&=~(B(60,72,78,96)|B(90,72,108,96)) if not A else True
    pel|=ero(osc,1)&B(103,60,122,118)&~cara
    bz=f.m((12,44),(.42,1),(.13,1))&~piel&~efe&~ojo&sol
    rj=f.m((340,13),(.45,1),(.16,1))&~piel&~efe&sol;bv=bz&~yel;n,L,S,Ce=comps(bv,4);esc=np.zeros_like(f.op);sc=None;me=0
    for c in range(1,n):
        if S[c][4]<90:continue
        q=(L==c).astype(np.uint8);P=np.vstack(cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]);hu=cv2.convexHull(P);ah=cv2.contourArea(hu);w_,h_=S[c][2],S[c][3];el=ah/max(1,math.pi/4*w_*h_);cx_=Ce[c][0]-dx;lado=(cx_>98 or cx_<52) and 88<Ce[c][1]-dy<180
        if el<.8 or el>1.13 or max(w_,h_)<24 or S[c][4]<.34*ah:continue
        v=ah*(1.6 if lado else 1)
        if v>me and lado:
            me=v;m=np.zeros(f.op.shape,np.uint8);cv2.fillConvexPoly(m,hu,1);esc=dil(m>0,1)&(bv|rj);sc=S[c]
    if k=='s' and i>=17:   # con el destello encima: el escudo ya no se mueve
        m=np.zeros(f.op.shape,np.uint8);cv2.ellipse(m,(int(fx+138),int(103+dy)),(33,44),0,0,360,1,-1);esc=(m>0)&(bv|rj)&~cara;sc=None
    elif sc is None and k in'au' and i>=(15 if k=='a' else 17):esc=bv&B(98,96,182,188)
    # asta: cafe oscuro largo y delgado
    lz=f.m((4,26),(.35,1),(.1,.62))&~yel&~efe&~piel&sol;n,L,S,_=comps(lz&~esc);ast=np.zeros_like(f.op)
    for c in range(1,n):
        w_,h_,ar=S[c][2],S[c][3],S[c][4]
        if max(w_,h_)>26 and ar<max(w_,h_)*9.5 and ar/(w_*h_)>.0:
            ys,xs=np.where(L==c);ev=np.linalg.eigvalsh(np.cov(np.stack([xs,ys]).astype(float))) if ar>12 else (1,1)
            if ev[1]/max(.3,ev[0])>22:ast|=L==c
    eje=None;n,L,S,_=comps(ast)
    if n>1:
        c=max(range(1,n),key=lambda c:max(S[c][2],S[c][3]));ys,xs=np.where(L==c);w_,V_=np.linalg.eigh(np.cov(np.stack([xs,ys]).astype(float)));eje=(xs.mean(),ys.mean(),V_[0,1],V_[1,1]);t=(f.X-eje[0])*eje[2]+(f.Y-eje[1])*eje[3];q=abs(-(f.X-eje[0])*eje[3]+(f.Y-eje[1])*eje[2]);z=(bz|lz)&(q<4.2);pr=t[ast&(q<4.2)];ast=z&(t>pr.min()-46)&(t<pr.max()+46)&~(esc&~ast)
    esL=np.zeros_like(f.op)
    if sc is not None:esL=rj&caja5(f,sc[0]+2,sc[1]+2,sc[0]+sc[2]-2,sc[1]+sc[3]-2)&dil(esc,6)
    cre=rj&B(30,-2,110,62);cap=rj&~cre&~esL&~ast
    cas=bz&yel;gre=bz&~cas&~esc&~ast&(f.Y>fy+160);arm=bz&~cas&~esc&~ast&~gre
    rp(f,cas,'9a6a2a e8b84a fff0b0 ffffff',52,150);rp(f,esc,'9a5a18 e8b040 ffdc7a fff4c4',44,166);rp(f,arm,'8a90b4 c4cce6 f0f4ff ffffff',44,140,.8);rp(f,gre,'9a6a2a e8b84a fff0b0',34,110)
    rp(f,cap,'a81c10 e04a14 ff8a24 ffc84a',22,72);rp(f,cre,'d83a10 ff7a1c ffb83a fff0a0',28,84);rp(f,esL,'d83a10 ff7a1c',26,80);rp(f,ast,'7a1a12 c0341a f07a34',22,84)
    if pel.any():
        cx=(f.X-dx-fx)//5;cy=(f.Y-dy-fy)//5;n_=((cx*7+cy*3)%5)/5*.26+np.sin(cx*1.1+cy*.45+i*.25)*.17;u=np.clip(f.lum/60*.4+.36+n_*1.15-(f.Y-dy-fy-30)/430,0,.999);T=np.array(R('c42c0c','f0601a','ff9a2c','ffd05a','fff2b4'));f.a[pel,:3]=T[(u*5).astype(int)][pel]
    gp=f.m((200,280),(0,.4),(.2,1))|f.m(sa=(0,.22),v=(.24,.97));gp&=~piel&~efe&~cara&sol&(~yel|f.m((200,280),(.04,.4),(.25,.85)));n,L,S,Ce=comps(gp);tip=None
    if n>1:
        c=max(range(1,n),key=lambda c:S[c][4])
        if S[c][4]>40:
            tip=Ce[c];q=dil(L==c,3)&gp;rp(f,q,'ff9a2c ffd05a fff6d0 ffffff',70,190)
            if eje and abs(-(tip[0]-eje[0])*eje[3]+(tip[1]-eje[1])*eje[2])>8:tip=None
    if A and efe.any():rp(f,efe,'e0400e ff8020 ffb83a ffe89a ffffff',90,248,1.2)
    f.limpia((8,46),(.42,1),(.1,.8),no=piel|ojo|cara|efe,osc=58)
    if tip is not None:   # la punta arde
        x,y=tip;ys,xs=np.where(ast);an=-math.pi/2 if len(xs)<30 else math.atan2(y-ys.mean(),x-xs.mean());l=C(f.w,f.h);j=i%4
        for a,b,s_ in((-8,6,9),(8,5,9.5),(-6,-7,8),(7,-8,7.5)):
            u,v=math.cos(an),math.sin(an);px=x+(-v)*a+u*-b;py=y+u*a+v*-b;llama(l,px,py,s_*(1+.22*math.sin(j*1.57+a)),an+(-.35 if a<0 else .35)*-1*.8)
        l.ori(hx('7a1c10'));f.put(l,atras=1)
    # fenix en el escudo cuando se ve de frente
    if sc is not None and esL.sum()>20 and sc[2]>.62*sc[3] and esL.sum()<.32*sc[2]*sc[3] and np.median(f.V[esc])>.5 and np.hypot(*[np.mean(v)-c_ for v,c_ in zip(np.where(esL),(sc[1]+sc[3]/2,sc[0]+sc[2]/2))])<.2*sc[3]:
        mx,my=sc[0]+sc[2]/2,sc[1]+sc[3]/2;z=max(1,round(min(sc[2],sc[3])/19));q=esL|dil(esL,1)&(f.lum<70)&dil(esc,2);f.a[q,:3]=hx('ffdc7a')
        l=C(f.w,f.h,2 if min(sc[2],sc[3])<46 else 3);l.mapa(mx-5.5*l.z,my-5*l.z-1,FX5,{'r':hx('d83a10'),'o':hx('ffb83a')});f.put(l,recorte=dil(esc,2)&~efe)
    # alitas del yelmo
    T_=lambda P:[(x+dx,y+dy) for x,y in P];l=C(f.w,f.h);l.p(T_([(62,54),(48,50),(36,38),(48,40),(42,26),(54,34),(54,22),(66,40),(68,52)]),W);l.p(T_([(62,52),(52,47),(46,41),(56,43),(52,34),(62,44)]),hx('ffd05a'));l.ori();f.put(l,recorte=~efe&~dil(ast,2))
    # brasas que suben
    l=C(f.w,f.h);N_=31 if k=='i' else 36
    for z,(x,c) in enumerate(((22,'ffb83a'),(140,'ff7a1c'),(12,'ffd05a'),(128,'ff7a1c'),(34,'fff2b4'),(150,'ffd05a'))):
        u=(i/N_+z/6)%1;x+=fx+(dx-fx if k!='i' else 0)+5*math.sin(u*9+z);y=fy+176-124*u;q=3.4*math.sin(u*math.pi)
        if q>1:l.p([(x,y-q*1.5),(x+q*.8,y),(x,y+q),(x-q*.8,y)],hx(c))
    f.put(l,atras=1);return f.a
# ------------------------------------------------------------------ Hiedra · Reina del otono
MP5=["....a....","...aba...",".a.aba.a.",".aaabaaa.","aabababaa",".aabbbaa.","aaaababaa","..a.b.a..","....b....","....c...."]
def maple(l,x,y,P):l.mapa(x-9,y-9,MP5,{'a':hx(P[0]),'b':hx(P[1]),'c':hx('7a3a1a')})
def calabaza(f,x,y,i,rec=None,z=1):
    g=('fff2a0','ffe070','fff6c4','ffd860')[(i//2)%4];l=C(f.w,f.h);l.r(x-2,y-19*z,x+2,y-10*z,hx('4a7a2a'));l.e(x,y,15*z,11*z,hx('d8601e'));l.e(x,y,9*z,11*z,hx('f58a2c'));l.e(x,y,4*z,11*z,hx('ffab3e'))
    l.p([(x-9*z,y-3*z),(x-3*z,y-3*z),(x-6*z,y-7*z)],hx(g));l.p([(x+3*z,y-3*z),(x+9*z,y-3*z),(x+6*z,y-7*z)],hx(g));l.p([(x-9*z,y+2*z),(x+9*z,y+2*z),(x+5*z,y+6*z),(x-5*z,y+6*z)],hx(g));l.r(x-2*z,y+2*z,x+1*z,y+4*z,hx('ffab3e'));l.ori();l.ori();f.put(l,recorte=rec)
def hiedra(k,i):
    h='hiedra';f=fig(h,k,i);dx,dy=cab(h,k,i);B=lambda x0,y0,x1,y1:caja5(f,x0+dx,y0+dy,x1+dx,y1+dy);A=k!='i';fy=f.Fy;fx=f.Fx;P_=lambda P:f.pol([(x+dx,y+dy) for x,y in P]);sol=f.al>228;T_=lambda P:[(x+dx,y+dy) for x,y in P]
    der=k=='i' or k=='u' and i<11                      # baston a su derecha
    if k=='u' and i==10 or k=='u' and i>=52 or k=='s' and i>=60 or k=='a' and i>=45:der=True
    ve=f.m((52,172),(.1,1),(.1,1));cara=B(58,64,116,106)
    ojo=B(60,66,118,98)&f.m((62,150),(.36,1),(.2,1)) if A else np.zeros_like(f.op);ojo&=~B(60,66,64,98)
    if A:ojo&=~(f.m((62,150),(0,.44),(.45,.8)))
    cuerpo=B(4,2,146,120)|caja5(f,fx+2,fy+96,fx+162,fy+176)
    tor=B(48,100,116,172)&caja5(f,fx+44,fy+96,fx+122,fy+172);ves=ve&tor&(f.S>.4)&sol&(f.V<.66)
    zar=ve&(f.S>.5)&(f.V>.4)&(f.Y>fy+(128 if k=='s' else 150))&~ves if k in'su' else np.zeros_like(f.op)
    if k=='s' and i>=14:zar|=ve&(f.S>.56)&(f.V>.5)&(f.Y>fy+118);ves&=~zar
    # hoja del baston
    lx=ve&(f.S>.4)&(f.V<.72)&(f.Y<112+dy)&~ojo&~zar&((f.X>118+dx) if der else (f.X<46+dx));n,L,S,Ce=comps(lx);bx=None
    if n>1 and not(k=='a' and i<5):
        c=max(range(1,n),key=lambda c:S[c][4])
        if S[c][4]>50:bx=Ce[c];hj=dil(L==c,4)&(ve|(f.lum<66))&f.op
    pelo=ve&~ves&~ojo&~zar&cuerpo&sol&(f.S<.56);luz=ve&~ves&~ojo&~zar&~pelo
    if A:br=ve&(f.V>.86)&(f.S>.16)&~cara&~B(28,6,126,64);pelo&=~br;luz|=br
    hoj=luz&(f.S>.2)&(f.V<.72)&sol&(f.X>104+dx) if k=='a' else np.zeros_like(f.op)
    if k=='a' and 16<=i<=30:hoj|=ve&~ves&~ojo&(f.X>126+dx)&(f.V<.74)&(f.al>60);hoj|=dil(hoj,1)&ve&(f.X>120+dx)&(f.V<.74)
    pelo&=~hoj;luz&=~hoj
    ori_=luz&((k=='i')|(dil(f.op&(f.lum<46),2)&(f.lum<150)&~br&(f.X<128+dx if k=='a' else True))) if A else luz
    if k=='u':ori_|=luz&(f.lum<120)&cuerpo
    luz&=~ori_;f.a[ori_,:3]=OL
    for y0,y1,Rm in((-20,62,'a83a1a d8601e f58a2c ffb850 ffe08a'),(62,104,'9a2a1c cc4a20 ee7228 ffa040 ffd070'),(104,400,'7a1a22 aa2c22 d84c26 f27a30 ffb050')):rp(f,pelo&(f.Y>=y0+dy)&(f.Y<y1+dy),Rm,84,238)
    rp(f,ves,'4a1016 7a1a1e a82a22 d8482a f58c3a',36,138);rp(f,zar,'6a2a12 b03a1a e8742a ffb23a ffe48a',52,222);rp(f,hoj,'7a1a14 c8361a f0742a ffbe4a',50,170);rp(f,luz,'e07a1a ffb02e ffe07a fff6d0',90,245);rp(f,ojo,'9a4214 e8921e ffd860 fff2b0',60,215)
    if A:
        cy_=f.m((150,205),(.12,1),(.4,1))&~cara;rp(f,cy_,'ffb02e ffe07a fff6d0',110,240)
    f.limpia((56,176),(.1,1),(.08,1),no=ojo|cara&(f.S<.3),osc=84)
    # flores blancas -> hojas de maple
    fl=(f.m(sa=(0,.22),v=(.8,1))|f.m((44,66),(.4,1),(.6,1)))&(B(20,14,84,60)|B(18,72,50,112))&sol&(f.a[...,:3]==f.o[...,:3]).all(-1);f.a[fl,:3]=hx('f58a2c')
    rs=f.op&(f.a[...,:3]==f.o[...,:3]).all(-1)&(f.V>.5)&(f.S<.5)&(B(24,14,84,58)|B(18,72,48,112))&~f.m((8,36),(.1,.5),(.82,1),box=(56+dx,0,999,999));f.a[rs,:3]=hx('f58a2c')
    no_=~hoj
    n,L,S,Ce=comps(fl&B(18,72,50,112))
    if n>1:
        c=max(range(1,n),key=lambda c:S[c][4])
        if S[c][4]>24:l=C(f.w,f.h);maple(l,*Ce[c],('ffb52a','fff0a0'));l.ori();f.put(l,recorte=no_)
    for x,y,P in((43,43,('e8431f','ffb03a')),(65,29,('ffb52a','fff0a0'))):l=C(f.w,f.h);maple(l,x+dx,y+dy,P);l.ori();f.put(l,recorte=no_)
    l=C(f.w,f.h)
    for x,y in((80,37),(86,32),(86,40)):l.e(x+dx,y+dy,3.2,3.2,hx('d81e3a'));l.px(x-1+dx,y-2+dy,hx('ff9aa4'))
    l.ori();f.put(l,recorte=no_)
    l=C(f.w,f.h)
    for x,s_ in((60,-1),(106,1)):
        l.ln(T_([(x,20),(x+8*s_,10),(x+14*s_,2)]),hx('9a5a30'),3);l.ln(T_([(x+8*s_,10),(x+20*s_,12)]),hx('9a5a30'),2);l.ln(T_([(x+3*s_,14),(x+2*s_,4)]),hx('9a5a30'),2);l.ln(T_([(x+1*s_,17),(x+8*s_,8)]),hx('d89a5c'),1)
    l.ori();f.put(l,recorte=no_)
    if bx is not None:
        f.a[hj]=0;x,y=bx;calabaza(f,x,y,i,no_)
    l=C(f.w,f.h);[l.px(x+fx,y+fy,hx('ffd070')) for x,y in((70,146),(66,154),(88,160),(94,152),(104,150),(84,118),(94,114))];f.put(l,recorte=ves);return f.a
# ------------------------------------------------------------------ Nieves · Cisne negro
def ala(l,x,y,s_,ab,al,z=1):
    """ala de cisne: ab = que tan abierta (0..1), al = aleteo en radianes"""
    P=((-66,78),(-50,78),(-33,72),(-14,64),(6,54),(24,42))
    for k_,(a,r_) in enumerate(P):
        t=math.radians(a)+al*(1-k_*.12);q=lambda an,d:(x+s_*(8+math.cos(an)*d*ab*z),y+math.sin(an)*d*z);l.p([(x+s_*6,y-8),q(t-.14,r_*.72),q(t,r_),q(t+.17,r_*.76),(x+s_*6,y+8)],hx(('2a2036','40305a')[k_%2]))
        l.ln([q(t,r_*.25),q(t,r_*.93)],hx('7a62a8'),1)
def patina(k,i):
    h='patina';f=fig(h,k,i);dx,dy=cab(h,k,i);B=lambda x0,y0,x1,y1:caja5(f,x0+dx,y0+dy,x1+dx,y1+dy);A=k!='i';fy=f.Fy;fx=f.Fx;sol=f.al>225
    piel=f.m((4,40),(.07,.5),(.8,1));cara=B(78,60,124,95);n_=len(fr5(h,k));gira=k=='a' and 4<=i<=15 or k=='s' and 3<=i<=31
    ojo=B(61,63,128,97)&f.m((186,232),(.3,1),(.12,1)) if A and not(k=='a' and 6<=i<=12 or k=='s' and 6<=i<=27) else np.zeros_like(f.op)
    efe=np.zeros_like(f.op)
    if A:
        hie=f.m((195.5,202.6),(.05,1),(.25,1))&~ojo&~B(60,96,124,134);hie|=f.m((178,214),(.12,1),(.4,1))&~B(2,0,182,192) if k=='s' else False;efe=hie|f.op&~sol&(f.lum>70);bla=f.m(sa=(0,.13),v=(.93,1))
        n,L,S,Ce=comps((hie|bla)&~piel);cen=B(40,4,146,190)
        for c in range(1,n):
            q=L==c;ar=S[c][4];hh=(hie&q).sum();b_=dil(q,1)&~q
            if (b_&~sol).sum()<.14*b_.sum() and (cen&q).sum()>.6*ar:efe&=~(q&bla);continue
            if hh>.1*ar and not (cen&q).sum()>.7*ar:efe|=q
        efe&=~ojo
    az=f.m((202.7 if A else 186,240),(.17,1),(.2,1))&~ojo&~efe&~piel
    if A:az|=f.m((196,203),(.2,1),(.3,1))&B(60,96,124,134)&sol
    ves=az&B(48,94,136,124);tz=B(40,120,144,155)&~piel&sol&(f.lum>62)&~(efe&((f.S>.2)|(f.V<.8)));efe&=~tz;mono=az&~ves&~tz&(f.Y<112+dy)
    gris=f.op&(f.S<.32)&(f.lum>66)&~efe&~piel&~ojo&~ves&~tz&~mono&~(cara&(f.V>.93)&A)
    pie=gris&caja5(f,fx+(20 if A else 60),fy+150+(dy-fy if k=='u' and 24<=i<=48 else 0),fx+(190 if A else 126),fy+200)&B(52,146,162,999);pie&=~(gris&~B(58,146,150,999)&(f.S>.05)&(f.V<.86)) if A else True
    gua=(gris|ves)&B(48,94,136,124)&(f.S<.2)&(f.V>.82);gris&=~gua&~pie;ves&=~gua;pelo=gris&~pie
    pt=pelo&(f.Y>104+dy);rp(f,pelo,'16101e 2a2036 43345a 66528a 9a86c4',84,232,.95)
    rp(f,pt&(f.Y>118+dy),'2a0e24 551a3a 8c2648 c83a5a',84,226);rp(f,pt&(f.Y<=118+dy)&((f.X//4+f.Y//4)%2==0)&(f.Y>110+dy),'2a0e24 551a3a 8c2648 c83a5a',84,226)
    rp(f,mono,'6a0e1e a8182c e0304a ff7a86',60,190);rp(f,ves,'120e18 221a2c 3a2c48',70,190);rp(f,gua,'a01a30 e0405a ffb0b8',150,250)
    rp(f,tz,'140f1c 2a2036 4a3a62 8a72b4',96,246,1.5)
    med=pie&(f.Y<fy+168+(dy-fy if k=='u' and 24<=i<=48 else 0));rp(f,pie&~med,'6a0e1e a8182c e0304a ff7a86',90,245);rp(f,med,'241a30 3a2c4a 56446e',90,245)
    if A and efe.any():
        rp(f,efe,'5a0e34 b01c44 ea3c5a ff9aa4 ffe6e8',84,250,1.15);hal=efe&(f.al<170);rp(f,hal,'6a2a9a a04ae0 e0a0ff',90,230)
    f.limpia((190,240),(.16,1),(.08,.85),no=ojo|efe|piel,osc=70)
    T_=lambda P:[(x+dx,y+dy) for x,y in P]
    if k=='i':
        l=C(f.w,f.h)
        for j,x in enumerate(range(56,132,9)):y=141+6*math.sin((x-52)/80*math.pi);l.p(T_([(x-4,y-9),(x+4,y-9),(x+3,y+3),(x,y+9),(x-3,y+3)]),hx('221a2c' if j%2 else '34284a'));l.ln(T_([(x,y-8),(x,y+6)]),hx('7a62a0'),1);l.px(x+dx,y+8+dy,hx('e0405a'))
        l.ori(hx('0c0812'));f.put(l,recorte=dil(tz,3)&~piel)
    # corona
    l=C(f.w,f.h);l.p(T_([(76,24),(74,12),(82,17),(86,7),(92,15),(97,3),(102,15),(108,7),(112,17),(120,12),(118,24)]),hx('d8def4'));l.ln(T_([(76,23),(118,23)]),hx('8a94bc'),1);l.e(97+dx,16+dy,3.4,4,hx('e0304a'));l.px(95+dx,14+dy,hx('ffb0b8'));l.px(84+dx,19+dy,hx('e0304a'));l.px(109+dx,19+dy,hx('e0304a'));l.ori();f.put(l,recorte=~(efe&sol))
    if not gira:l=C(f.w,f.h);l.e(98+dx,104+dy,3.4,3.6,hx('e0304a'));l.px(96+dx,102+dy,hx('ffb0b8'));f.put(l)
    # alas negras: se cierran al girar y se abren en el salto
    ab=1.;alt=.10*math.sin(i*2*math.pi/35);z=1.
    if k=='a':ab=.42 if 4<=i<=11 else min(1,.42+(i-11)*.1) if i>11 else 1-.14*i
    if k=='s':ab=.4 if 4<=i<=28 else min(1,.4+(i-28)*.1) if i>28 else 1-.15*i
    if k=='u':ab=.85+.15*min(1,i/20);alt=.5*math.sin((i-22)*.42)*(1 if 24<=i<=52 else .25);z=1.16 if 26<=i<=48 else 1.06
    l=C(f.w,f.h)
    for s_ in(-1,1):ala(l,96+dx+s_*4,112+dy,s_,max(.3,ab),alt,z)
    l.ori(hx('0c0812'));l.ori(hx('0c0812'));f.put(l,atras=1);return f.a
F5=dict(aramis=aramis,dakota=dakota,hoplita=hoplita,hiedra=hiedra,patina=patina)
def tira5(h,k,L,z,Cc,out,cr=None,orig=0,bg=(96,104,126)):
    m=fr5(h,k);w,hh=m.shape[2],m.shape[1];x0,y0,x1,y1=cr or (0,0,w,hh);WW,HH=(x1-x0)*z,(y1-y0)*z;o=Image.new('RGB',(WW*Cc,HH*-(-len(L)//Cc)),bg);d=ImageDraw.Draw(o)
    for j,i in enumerate(L):
        a=fr5(h,k)[i] if orig else F5[h](k,i);q=Image.fromarray(a.astype(np.uint8)).crop((x0,y0,x1,y1)).resize((WW,HH),0);o.paste(q,(j%Cc*WW,j//Cc*HH),q);d.text((j%Cc*WW+3,j//Cc*HH+2),f'{k}{i}',fill=(255,255,0))
    o.save(out);return o
if __name__=='__main__' and sys.argv[1]=='ver':
    h,k=sys.argv[2:4];n=len(fr5(h,k));L=range(0,n,int(sys.argv[4][1:])) if sys.argv[4][0]=='/' else [int(x) for x in sys.argv[4].split(',')];cr=tuple(int(x) for x in sys.argv[7].split(',')) if len(sys.argv)>7 else None
    print(tira5(h,k,list(L),int(sys.argv[5]),int(sys.argv[6]),f'/tmp/s5/q_{k}.png',cr,len(sys.argv)>8).size)
