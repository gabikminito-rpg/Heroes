"""viste(id,hoja,cuadro): el cuerpo es el dibujo ORIGINAL; le pone gorro y pieza de atras, y tine la ropa sin repintarla.
Ajustes por heroina en ajustes.py (AJ)."""
from g0 import *
from disenos import capas,TODOS,CX,CY,hx
try:P=pickle.load(open(DAT+'pista.pkl','rb'))
except Exception:P={}
from ajustes import AJ
Q3=np.array([.3,.59,.11],np.float32);G=110
lum=lambda a:(a[...,:3].astype(np.float32)@Q3)/255
def lab(a):q=cv2.cvtColor((a[...,:3].astype(np.float32)/255),cv2.COLOR_RGB2LAB);return q
def hsv(a):q=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32);return q[...,0]*2,q[...,1]/255,q[...,2]/255
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
dil=lambda m,r=1:cv2.dilate(m.astype(np.uint8),el(r))>0
ero=lambda m,r=1:cv2.erode(m.astype(np.uint8),el(r))>0
def comp(m,mn):
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);ok=st[:,4]>=mn;ok[0]=False;return ok[l]
def pal(px,k=12,mn=.012):   # colores principales (Lab) y cuanto pesan
    if len(px)<60:return np.zeros((0,3),np.float32),np.zeros(0)
    cv2.setRNGSeed(3);_,l,c=cv2.kmeans(px.astype(np.float32),min(k,len(px)//8),None,(3,30,.5),2,cv2.KMEANS_PP_CENTERS);w=np.bincount(l.ravel(),minlength=len(c))/len(px);return c[w>mn],w[w>mn]
W_=np.array([.5,1,1],np.float32)
def dist(L,C):   # distancia al color mas cercano; la luz pesa la mitad
    if not len(C):return np.full(L.shape[:2],99.,np.float32)
    o=np.full(L.shape[:2],1e9,np.float32)
    for c in C:o=np.minimum(o,(((L-c)*W_)**2).sum(-1))
    return np.sqrt(o)
_m={}
def modelo(i):   # paletas de la heroina, sacadas del reposo
    if i in _m:return _m[i]
    T=AJ.get(i,{});ex,ey=ojos(i);H=[];R=[];K=[];TT=[];S=[]
    N=meta(i,'I')[3]
    for j in sorted({int(q*(N-1)/3) for q in range(4)}):
        a=hoja(i,'I')[j];dx,dy,_=P[i]['I'][j];h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];X=xx-ex-dx;Y=yy-ey-dy;L=lab(a);on=a[...,3]>200;hh,s,v=hsv(a)
        cara=on&(abs(X)<22)&(abs(Y-6)<14);sk=cara&(hh>6)&(hh<42)&(s>.1)&(s<.62)&(v>.62);S.append(np.stack([hh[sk],s[sk],v[sk]],-1))
        cab=on&(abs(X)<56)&(Y<-14)&(Y>-80);b=T.get('nocab')
        if b:cab&=~b(hh,s,v,X,Y)
        H.append(L[cab]);rp=on&(Y>28)&(abs(X-T.get('cx',0))<T.get('an',26))&(lum(a)>.1);b=T.get('noropa')
        if b:rp&=~b(hh,s,v,X,Y)
        R.append((L[rp],np.stack([hh[rp],s[rp],v[rp]],-1)));TT.append(L[on])
    a=hoja(i,'I')[0];h,w=a.shape[:2];z=np.zeros((CY*2+20,CX*2),bool);col=np.zeros((*z.shape,3),np.float32);yy,xx=np.nonzero(a[...,3]>200);y_,x_=yy-ey+CY,xx-ex+CX;k=(y_>=0)&(y_<z.shape[0])&(x_>=0)&(x_<z.shape[1]);L0=lab(a);z[y_[k],x_[k]]=1;col[y_[k],x_[k]]=L0[yy[k],xx[k]];l0=lum(a);lz=np.ones(z.shape);lz[y_[k],x_[k]]=l0[yy[k],xx[k]]
    S=np.median(np.concatenate(S),0) if sum(map(len,S)) else np.array([24,.3,.95])
    h0=lambda q:(np.abs(q[:,0]-S[0])<11)&(q[:,1]>S[1]*.6)&(q[:,1]<S[1]*1.9)&(q[:,2]>.62)
    R=np.concatenate([l[~h0(q)] for l,q in R]);cb=np.concatenate(H);ch,wh=pal(cb,10);cr,wr=pal(R,12,.02);ct,_=pal(np.concatenate(TT)[::3],28,.002)
    big=ch[wh>.1];Yz,Xz=np.mgrid[0:z.shape[0],0:z.shape[1]];Yz-=CY;Xz-=CX;or_=z&(Yz<T.get('ory',-12))&(np.abs(Xz)<72)&(dist(col,big)>9)&(lz>.16)
    if 'orn' in T:or_&=T['orn'](Xz,Yz) if callable(T['orn']) else bool(T['orn'])
    or_=comp(or_,25);co_,_=pal(col[or_],8,.02)
    _m[i]=dict(orm=dil(or_,9),orc=co_,piel=S,cab=ch,cabw=wh,ropa=cr,todo=ct,cp=capas(i));return _m[i]
class F_:pass
def clases(i,k,j):
    M=modelo(i);T=AJ.get(i,{});a0=hoja(i,k)[j];a=np.pad(a0,((G,G),(G,G),(0,0)));a[a[...,3]<14]=0;f=F_();f.i,f.k,f.j=i,k,j;f.o=a;f.H,f.W=a.shape[:2];ex,ey=ojos(i);dx,dy,_=P[i][k][j];z=(T.get('pos') or {}).get((k,j))
    if z:dx,dy=dx+z[0],dy+z[1]
    f.ex,f.ey=ex+dx+G,ey+dy+G;yy,xx=np.mgrid[0:f.H,0:f.W];ES=(T.get('esc') or {}).get(k,1);f.X=((xx-f.ex)/ES).astype(np.float32);f.Y=((yy-f.ey)/ES).astype(np.float32);f.al=a[...,3];f.on=f.al>150;f.L=lab(a);f.l=lum(a);f.h,f.s,f.v=hsv(a);S=M['piel']
    f.piel=(f.al>120)&(np.abs(f.h-S[0])<T.get('ph',11))&(f.s>S[1]*.55)&(f.s<S[1]*T.get('ps',2.1))&(f.v>.6)
    c=M['cp'];x0,y0=int(f.ex-CX*ES),int(f.ey-CY*ES)
    def pon(q):
        if ES!=1:q=q[(np.arange(int(q.shape[0]*ES))/ES).astype(int)][:,(np.arange(int(q.shape[1]*ES))/ES).astype(int)]
        o=np.zeros((f.H,f.W)+q.shape[2:],q.dtype);a_,b_=max(0,y0),max(0,x0);c_,d_=min(f.H,y0+q.shape[0]),min(f.W,x0+q.shape[1])
        if c_>a_ and d_>b_:o[a_:c_,b_:d_]=q[a_-y0:c_-y0,b_-x0:d_-x0]
        return o
    f.gor,f.cara,f.dome,f.atr=pon(c['G']),pon(c['cara']),pon(c['dome']),pon(c['B']);f.gm=f.gor[...,3]>0
    f.orn=pon(M['orm'])&(dist(f.L,M['orc'])<12)&~f.piel if len(M['orc']) else np.zeros_like(f.on)
    f.osc=(f.l<.16)&(f.al>100)
    f.dc=dist(f.L,M['cab']);f.dr=dist(f.L,M['ropa']);f.dt=dist(f.L,M['todo'])
    ch=M['cab'][M['cabw']>.1];f.dcm=dist(f.L,ch)
    return f,M,T
def viste(i,k,j,det=None):
    f,M,T=clases(i,k,j);o=f.o.copy();on=f.al>0;cen=((f.X/27)**2+((f.Y-3)/21)**2<1);bajo=f.cara&~cen&((f.Y>18)|(f.dcm>14));car=f.cara&~bajo;lejos=np.hypot(f.X,f.Y-50)
    # efecto pintado en el clip: colores que no son de ella
    fx=on&~car&~f.piel&~f.osc&((f.dt>T.get('fu',15))|(f.al<200)&(f.dt>7));fx=comp(fx,30)
    fx|=dil(fx,2)&on&(f.al<235)&(f.dt>7)&~car
    if 'fx' in T and callable(T['fx']):fx=T['fx'](f)
    f.fx=fx
    # ropa
    ro=on&~fx&~f.piel&~car&~f.orn&(f.dr<T.get('dr',9))&(f.l>.085)&((f.Y>18)|(f.Y>-60)&(f.dcm>14))&(lejos<T.get('lej',108))
    ch_=f.dcm<T.get('dh',9)   # pelo: a los lados no se tine
    if not T.get('pelotinte'):ro&=~(ch_&((np.abs(f.X-T.get('cx',0))>T.get('an',26)+2)|(f.Y<30)))
    if 'noropa' in T:ro&=~T['noropa'](f.h,f.s,f.v,f.X,f.Y)
    if 'menos' in T:ro&=~T['menos'](f)
    if 'mas' in T:ro|=T['mas'](f)&on&~fx&~f.piel&~car&~f.orn&(f.l>.07)
    ro=comp(ro,14);ce=cv2.morphologyEx(ro.astype(np.uint8),cv2.MORPH_CLOSE,el(2))>0;ro|=ce&on&~f.piel&~fx&~car&(f.l>.085)&(f.dt<12)&~ch_
    if 'noropa' in T:ro&=~T['noropa'](f.h,f.s,f.v,f.X,f.Y)
    f.ro=ro;lo,md,hi=rango(i,k) if det!='rango' else (0,0,0)
    if det=='rango':return f
    L=f.l;lo=max(min(lo,md-.09),.09);md=max(md,lo+.07);hi=max(hi,md+.14);R=np.array([hx('#161a24')]+[hx(q) for q in M['cp']['ropa']],np.float32);xp=[.03,lo,lo+(md-lo)*.6,md+(hi-md)*.2,hi]
    for q in range(3):o[...,q][ro]=np.interp(L[ro],xp,R[:,q]).round().astype(np.uint8)
    if fx.any() and T.get('tfx',1):   # el brillo del clip toma los colores de la skin
        R2=R[1:];l=np.clip(L[fx]*.55+f.v[fx]*.45,0,1);xp2=[.25,.5,.75,.97]
        for q in range(3):o[...,q][fx]=np.interp(l,xp2,R2[:,q]).round().astype(np.uint8)
    # lo que pasa por enfrente del gorro: manos, armas, mangas
    zg=f.gm|f.dome;ex_=zg&~f.cara&(f.al>120)&~fx
    fr=ex_&~f.osc&((f.dc>T.get('df',13))|f.piel&(f.dcm>8));fr|=ex_&ro&(f.Y>-70)&(f.dcm>12)
    fr2=ex_&~f.osc&(f.dcm>T.get('dg',15));fr|=comp(fr2,T.get('gde',420))
    fr&=~f.orn
    if 'frente' in T:fr=T['frente'](f,fr)
    fr&=(f.al>247)
    fr=cv2.morphologyEx(fr.astype(np.uint8),cv2.MORPH_OPEN,el(T.get('ga',1)))>0
    # tiene que venir de fuera del gorro o ser grande: si no, es pelo raro
    cuer=on&~zg&~f.cara&~(f.dcm<9)&~fx;n,l,st,_=cv2.connectedComponentsWithStats((cv2.morphologyEx(fr.astype(np.uint8),cv2.MORPH_CLOSE,el(2))),connectivity=8);toca=np.bincount(l[dil(cuer,3)&zg],minlength=n);tf=np.bincount(l[(f.Y>16)],minlength=n);ok=(st[:,4]>=T.get('fmin',90))&((toca>=8)|(st[:,4]>=260));ok[0]=False;fr&=ok[l]
    fr|=dil(fr,4)&f.osc&zg&~f.cara;fr|=dil(fr,1)&ex_&(f.dcm>9)
    # abajo, el gorro va por detras del cuello y los hombros
    f.fr=fr
    # pelo y sombrero originales que se asoman
    qu=on&~zg&~f.cara&~fx&~ro&~f.piel&(f.Y<T.get('corte',-2))&((f.dc<T.get('dq',11))|f.osc|(f.al<200));pel=qu&~f.osc
    ob=on&~zg&~f.cara&~qu&~fx;qu&=~(dil(ob&~f.osc,4)&f.osc&~dil(pel,3))
    qu|=dil(f.orn,2)&on&~zg&(f.Y<0)&~f.piel&~ro
    if T.get('cola',1):   # pelo suelto que vuela por detras del gorro: se queda completo
        n,l,st,_=cv2.connectedComponentsWithStats((on&~zg&~f.cara&~fx&~ro&~f.piel&~f.orn&(f.Y>T.get('cima',-62))&~(T['mono'](f) if 'mono' in T else False)).astype(np.uint8),connectivity=8);hp=np.bincount(l[pel],minlength=n);ex2=np.maximum(np.abs(st[:,0]-f.ex),np.abs(st[:,0]+st[:,2]-f.ex));kq=(hp>T.get('hp',220))&(ex2>T.get('vuela',88));kq[0]=False;vu=kq[l];pel&=~vu;qu&=~vu
    # orillas negras sueltas que quedaron del peinado
    re=on&~zg&~f.cara&~fx&~qu&(f.Y<16);n,l,st,_=cv2.connectedComponentsWithStats((on&~zg&~f.cara&~fx&~qu).astype(np.uint8),connectivity=8);cl=np.bincount(l[on&~f.osc&(f.al>150)],minlength=n);z=(cl<st[:,4]*.3)|(st[:,4]<60);z[0]=False;qu|=z[l]&(f.Y<30)
    qq=dil(pel|f.orn,6);qu|=fx&qq&(f.al<250)&(f.Y<T.get('corte',-2)+4)&~zg&bool(T.get('halo',1))
    if T.get('halo',1):   # rayita de brillo que contorneaba el peinado viejo
        gr=cv2.morphologyEx(fx.astype(np.uint8),cv2.MORPH_OPEN,el(4))>0;qu|=fx&~dil(gr,2)&(f.Y<22)&(np.hypot(f.X,f.Y+8)<108)&~zg&(np.hypot(f.X,f.Y+8)<T.get('rh',108))
    if 'deja' in T:qu&=~T['deja'](f)
    if 'quita' in T:qu|=T['quita'](f)&~zg&~f.cara
    o[qu]=0;f.qu=qu
    # armado
    a=np.zeros_like(o);b=f.atr[...,3]>0;a[b]=f.atr[b];al=o[...,3:].astype(np.float32)/255;ab=(a[...,3:]>0).astype(np.float32);ao=al+ab*(1-al);a=np.dstack([((o[...,:3]*al+a[...,:3]*ab*(1-al))/np.maximum(ao,1e-6)).round().astype(np.uint8),(ao*255).round().astype(np.uint8)])
    # transparencia del cuadro (algunos clips cruzan dos poses): la figura se queda firme
    hu=f.cara&f.dome&(a[...,3]<200);a[hu]=(*hx(M['cp']['ropa'][0]),255)
    fxg=fx&zg&(f.al>248);fxg&=cv2.morphologyEx(fxg.astype(np.uint8),cv2.MORPH_OPEN,el(3))>0
    m=f.gm&~fr;a[m]=f.gor[m]
    if fxg.any() and T.get('fxsobre',1):   # el brillo pasa por encima del gorro
        u=(f.al[fxg].astype(np.float32)/255*np.clip((f.dt[fxg]-10)/16,0,1)*(f.gor[fxg][:,:3].sum(-1)>130))[:,None]*.6;a[fxg,:3]=(o[fxg,:3]*u+a[fxg,:3]*(1-u)).round().astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>30).astype(np.uint8),connectivity=8);ch=st[:,4]<T.get('sue',26);ch[0]=False;q=ch[l]&~fx;a[q]=0
    if 'fin' in T:T['fin'](f,a)
    if det is not None:det.append(f)
    return a
_r={}
def rango(i,k):
    if (i,k) not in _r:
        N=meta(i,k)[3];V=[]
        for j in sorted({int(q*(N-1)/6) for q in range(7)}):
            f=viste(i,k,j,'rango');v=f.l[f.ro&f.on];v=v[v>.1]
            if len(v)>250:V.append(np.percentile(v,[8,50,93]))
        _r[i,k]=tuple(np.median(np.array(V),0).tolist()) if V else (.2,.45,.8)
    return _r[i,k]
def fondo(a,c=(150,190,160)):q=a[...,3:]/255.;return (a[...,:3]*q+np.array(c)*(1-q)).astype(np.uint8)
