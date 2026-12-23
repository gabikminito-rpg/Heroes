"""Viste un cuadro cualquiera con las piezas del diseno aprobado."""
import sys;sys.path.insert(0,'/home/claude/w');sys.path.insert(0,'/home/claude/w/an')
from hojas_c import *
import cv2,pickle,math
from kg import K,mix
OL='#161a24';M=100;G=90
D=pickle.load(open('/home/claude/w/an/piezas.pkl','rb'));P=pickle.load(open('/home/claude/w/an/pista.pkl','rb'))
try:
    from ajustes import AJ
except ImportError:AJ={}
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
cr=lambda r:cv2.getStructuringElement(cv2.MORPH_CROSS,(2*r+1,2*r+1))
def dil(m,r=1,k=None):return cv2.dilate(m.astype(np.uint8),(k or cr)(r) if r>1 else cr(1))>0
def ero(m,r=1):return cv2.erode(m.astype(np.uint8),el(r) if r>1 else cr(1),borderValue=1)>0
def cc(m,mn=1):
    n,l,st,c=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);ok=np.zeros(n,bool);ok[1:]=st[1:,4]>=mn;return ok[l],l,st,c
def mueve(a,sx,sy,h,w,fill=0):   # pega a (lienzo) con su esquina en (sx,sy) dentro de h,w
    o=np.full((h,w)+a.shape[2:],fill,a.dtype);y0,x0=max(0,sy),max(0,sx);y1,x1=min(h,sy+a.shape[0]),min(w,sx+a.shape[1])
    if y1>y0 and x1>x0:o[y0:y1,x0:x1]=a[y0-sy:y1-sy,x0-sx:x1-sx]
    return o
def hsv(a):q=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32);return q[...,0]*2,q[...,1]/255,q[...,2]/255
def cerca(L):   # L = lista de mascaras; regresa indice de la mas cercana y distancia
    b=np.zeros(L[0].shape,np.uint8)
    for n,m in enumerate(L):b[m&(b==0)]=n+1
    if not b.any():return b,np.full(b.shape,99.,np.float32)
    d,lb=cv2.distanceTransformWithLabels((b==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);mp=np.zeros(lb.max()+1,np.uint8);mp[lb[b>0]]=b[b>0];return mp[lb],d
class Cu:   # cuadro
    def __init__(s,i,k,j):
        s.i,s.k,s.j=i,k,j;R=s.R=D[i];o=hoja(i,k)[j];s.h0,s.w0=o.shape[:2];a=np.pad(o,((G,G),(G,G),(0,0)));a[a[...,3]<14]=0;s.o=a;s.a=a.copy();s.H,s.W=a.shape[:2]
        s.h,s.s,s.v=hsv(a);s.L=(a[...,:3]@np.array([.3,.55,.15]))/255;s.al=a[...,3];s.on=s.al>150;s.u,s.uv=R['u'];s.c=int(round(s.u))
        dx,dy,_=P[i][k][j];ov=AJ.get((i,k,j)) or {};dx+=ov.get('dx',0);dy+=ov.get('dy',0)
        from reglas import REG
        q=REG[i].get('aj')
        if q:z=q(k,j);dx+=int(z[0]);dy+=int(z[1])
        if 'pos' in ov:dx,dy=ov['pos']
        s.dx,s.dy=dx,dy;s.ov=ov;yy,xx=np.mgrid[0:s.H,0:s.W];s.X=(xx+.5-G-R['o'][0]-dx)/s.u;s.Y=(yy+.5-G-R['o'][1]-dy)/s.uv;s.ych=R['ych'];s.yy,s.xx=yy,xx;s.A_,s.H_=s.lz(R['A']),s.lz(R['H'])
        s.dyo=32.4
        if i=='lana':
            z=s.on&(s.X>24)&(s.X<44)&(s.Y>20);q=np.where(z.any(1))[0];s.dyo=(q.max()-G-R['o'][1]-dy)/s.uv-5 if len(q) else 32.4
    def lz(s,t,dx=None,dy=None):dx=s.dx if dx is None else dx;dy=s.dy if dy is None else dy;return mueve(t,G-M+dx,G-M+dy,s.H,s.W)
    def col(s,h0,h1,s0=0,s1=1.01,v0=0,v1=1.01):h=((s.h>=h0)&(s.h<=h1)) if h0<=h1 else ((s.h>=h0)|(s.h<=h1));return s.on&h&(s.s>=s0)&(s.s<=s1)&(s.v>=v0)&(s.v<=v1)
    def gri(s,s1=.2,v0=0,v1=1.01):return s.on&(s.s<=s1)&(s.v>=v0)&(s.v<=v1)
    def b(s,x0,y0,x1,y1):return (s.X>=x0)&(s.X<x1)&(s.Y>=y0)&(s.Y<y1)
    def e(s,x,y,rx,ry):return ((s.X-x)/rx)**2+((s.Y-y)/ry)**2<=1
def pinta(f,m,c):f.a[m]=(*K(c),255)
def banda(f,x0,y0,x1,y1,w):   # y relativa a la barbilla
    y0+=f.ych;y1+=f.ych;dx,dy=x1-x0,y1-y0;t=np.clip(((f.X-x0)*dx+(f.Y-y0)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(f.X-x0-t*dx,f.Y-y0-t*dy)<=w
def cuad(f,m,pct=.5):   # redondea una mascara a la rejilla de la celda de esta figura
    u,v=f.u,f.uv;ix=np.floor((f.xx[0]+.5-G-f.R['o'][0]-f.dx)/u).astype(int);iy=np.floor((f.yy[:,0]+.5-G-f.R['o'][1]-f.dy)/v).astype(int);ix-=ix.min();iy-=iy.min();a0=np.flatnonzero(np.r_[1,np.diff(iy)]);b0=np.flatnonzero(np.r_[1,np.diff(ix)]);s=np.add.reduceat(np.add.reduceat(m.astype(np.int32),a0,0),b0,1);n=np.diff(np.r_[a0,len(iy)])[:,None]*np.diff(np.r_[b0,len(ix)])[None];q=s/n>=pct;return q[iy][:,ix]
def punta(f,b,g):
    if 'mano' in g:return b&g['mano'](f)
    n,l,st,_=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=8);o=np.zeros_like(b);d=np.hypot(f.X-f.R['op'][0]+1,(f.Y-f.ych-3)*.9)
    for q in range(1,n):
        if st[q,4]<f.c**2*2:continue
        m=l==q;t=d[m].max();o|=m&(d>t-g.get('lmano',3.2))&(d>5.5)
    return o
try:COL=pickle.load(open('/home/claude/w/an/colas.pkl','rb'))
except Exception:COL={}
def COLA(R,n):   # piezas de atras que nacen del cuerpo (colas), no alas
    o=R['ops'][n];return (n,) if o['z']=='t' and o['cap']=='b' else ()
def busca(f,m,z,c):   # corre la cola lo minimo para que siga naciendo del cuerpo
    z=dil(z,2);ys,xs=np.where(m);xs,ys=xs[::7],ys[::7];ar=len(xs)+1;h,w=z.shape;obj=.14*ar;izq=xs.mean()<f.xx[0].mean()*0+(G+f.R['o'][0]+f.dx+f.R['op'][0]*f.u);best=None
    for sy in range(0,-61,-6):
        for sx in range(0,73,4):
            q=sx if izq else -sx;Y_,X_=ys+sy,xs+q;ok=(Y_>=0)&(Y_<h)&(X_>=0)&(X_<w);v=z[Y_[ok],X_[ok]].sum()
            if v>=obj:
                co=sx-sy*1.3
                if best is None or co<best[0]:best=(co,(q,sy))
                if sx==0:return best[1]
                break
    return best[1] if best else (0,0)
def enmano(f,b,p):   # objeto que va en la mano derecha: p=(x,y) de la mano en el diseno, en celdas
    b=b&(f.X>f.R['op'][0]-1);n,l,st,ce=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=8);L=[(st[q,0]+st[q,2],q) for q in range(1,n) if st[q,4]>f.c**2*2]
    if not L:return None
    q=max(L)[1];m=l==q;xm=f.X[m].max();t=m&(f.X>xm-3.2);x,y=f.X[t].mean(),f.Y[t].mean();return int(round(f.dx+(x-p[0])*f.u)),int(round(f.dy+(y-p[1])*f.uv))
def viste(i,k,j,fx=True,det=None):
    from reglas import REG
    f=Cu(i,k,j);R=f.R;C=R['C'];g=REG[i];c=f.c=g.get('c',f.c);ych=f.ych
    if f.ov.get('vacio'):return f.a
    # ---- clases
    f.piel=f.col(8,40,.1,.52,.74) if 'piel' not in g else g['piel'](f)
    semi=(f.al>0)&(f.al<=150);ori=semi&dil(f.on,2)&~g['semi'](f) if 'semi' in g else semi&dil(f.on,2);fxm=(g['fx'](f) if 'fx' in g else np.zeros_like(f.on))|semi&~ori
    n,l,st,_=cv2.connectedComponentsWithStats((f.al>40).astype(np.uint8),connectivity=8)
    if n>2 and not g.get('noaisla'):ch=st[:,4]<c*c*g.get('aisla',9);ch[0]=0;ch[1+st[1:,4].argmax()]=0;fxm|=ch[l]&(f.al>0)
    gl=fxm&(f.al<215);gr_=cc(gl,int(g.get('glo',90)))[0];qu=gl&~gr_&dil(f.on&~fxm,2);fxm&=~qu;ori|=qu
    if 'fx2' in g:fxm=g['fx2'](f,fxm)
    f.fxm=fxm
    prop=(g['prop'](f) if 'prop' in g else np.zeros_like(f.on))&~fxm;pelo=g['pelo'](f)&~fxm&~prop;piel=f.piel&~fxm&~prop&~pelo
    FX=f.o.copy();FX[~fxm]=0;f.a[fxm]=0;f.FX=FX
    ropa=g['ropa'](f)&f.on&~fxm&~prop&~pelo&~piel
    osc=f.on&~fxm&~prop&~pelo&~piel&~ropa&(f.L<g.get('osc',.24))
    r=max(1,int(round(c*g.get('gr',.42))));gr=ero(osc,r);gr=dil(gr,r+1,el)&osc   # oscuro grueso = tela o pelo oscuro
    go=g.get('grueso')
    if go is not None:a_ropa=gr&go(f);ropa|=a_ropa;osc&=~a_ropa;q=gr&~a_ropa&(g['gpelo'](f) if 'gpelo' in g else False);pelo|=q;osc&=~q
    res=f.on&~(fxm|prop|pelo|piel|ropa|osc)
    lab,dist=cerca([ropa,piel,pelo,prop,fxm]);cl=np.zeros_like(lab);cl[ropa]=1;cl[piel]=2;cl[pelo]=3;cl[prop]=4;cl[fxm]=5
    q=res;cl[q]=lab[q];lin=osc;llab=np.where(lin,lab,0)
    ropa,piel,pelo,prop=[cl==n for n in(1,2,3,4)]
    # ---- cabeza
    A,H=f.A_,f.H_;O=A|H;cab=f.Y<ych+g.get('bajo',2.5)
    if 'frente' in g:fr=g['frente'](f,dict(ropa=ropa,piel=piel,pelo=pelo,prop=prop,lin=lin,llab=llab))
    else:
        fr=(ropa|prop)&~A;nf=ropa|prop
        # brazo o arma que pasa por delante: lo de ropa/prop pegado al capuchon, con su contorno
        rg=max(1,int(round(c*.4)));rr=ropa&((f.Y>=ych)|dil(ero(ropa,rg),rg+1,el));fr=(rr|prop)&~(A&(f.Y<ych-1.2));fr=cc(fr,int(c*c*2.2))[0];fr|=lin&dil(fr,c)&~A&~dil(pelo,1)
    if 'frenteA' in g:fr|=g['frenteA'](f,dict(ropa=ropa,piel=piel,pelo=pelo,prop=prop,lin=lin))
    f.fr=fr
    # pelo suelto
    pl=(pelo|(lin&(llab==3)))
    lim=g.get('suelto')
    ks=(lim(f)&pl&(~A if g.get('sueltoH') else ~O)) if lim else np.zeros_like(pl)
    if lim:ks=cc(ks,int(c*c*1.5))[0]
    if g.get('sueltoH'):fr|=ks;f.fr=fr
    bor=pl&~A&~ks&~fr
    f.a[bor]=0;f.a[ori&~dil(ks|prop|fxm,2)]=0
    bor2=(lin&(llab!=5)&~A&dil(bor,2)&~dil(ropa|prop|piel|ks,c));f.a[bor2]=0
    if (ropa|piel).sum()<g.get('minimo',900):return f.o   # la heroina no esta en este cuadro (puro efecto)
    # ---- traje
    pierna=piel&~A&(g['pierna'](f) if 'pierna' in g else (f.Y>ych+g.get('ypier',9)));brazo=piel&~A&~pierna&(f.Y>ych-1.5 if 'brazo' not in g else g['brazo'](f));brazo=cc(brazo,int(c*c*1.1))[0]
    S=(ropa|pierna)&~(A&~fr)
    if g.get('brazos'):S|=brazo
    if g.get('alzada'):fr|=brazo&g['alzada'](f);fr|=lin&dil(brazo&g['alzada'](f),c)&~A&~dil(pelo,1);f.fr=fr
    S=cc(S,int(c*c*.8))[0]
    rz=max(2,int(c*.8));cie=cv2.morphologyEx(S.astype(np.uint8),cv2.MORPH_CLOSE,el(rz))>0;S|=cie&f.on&~(prop|ks|fxm|osc)&~(A&~fr)&~(piel&(g.get('brazos',0)==0)&~pierna)
    zona=S|(lin&(np.isin(llab,(1,2)))&dil(S,c)&~(A&~fr))
    fuera=~f.on|(f.a[...,3]==0)|fxm;otro=(piel&~S&~A)|prop|ks|pelo&~bor
    fue=(lin&zona&(dil(fuera,c)|dil(otro,max(1,c//2))));inn=lin&zona&~fue
    if g.get('ilin'):   # tela oscura: linea interna solo si es claramente mas oscura que su alrededor
        w=S.astype(np.float32);Lm=cv2.blur(f.L*w,(c*3,c*3))/(cv2.blur(w,(c*3,c*3))+1e-6);q=S&(f.L<Lm-g['ilin']);q=cc(q,int(c*c*.9))[0];inn|=q
        w1=S&dil(~f.on|(f.a[...,3]==0)|fxm,c-1)&(f.L<g.get('bor',.45));fue|=w1;inn&=~w1
    if g.get('c'):w2=(S|lin&zona)&dil((f.al<150)|(f.a[...,3]==0)&~A&~(prop|ks|piel|fxm),2);fue|=w2;inn&=~w2
    if 'limpia' in g:inn&=~g['limpia'](f)
    inn=cuad(f,inn,.45)&zona if g.get('cuad',1) else inn
    inn=cc(inn,int(c*c*g.get('mlin',2.6)))[0]
    fill=zona&~fue&~inn
    ob=fue|inn|~(zona);z=np.zeros_like(fill);z[:-c]|=ob[c:]&zona[c:]|(~zona[c:]);z[:,c:]|=(fue|~zona)[:,:-c];lu=np.zeros_like(fill);lu[c:]|=(fue|~zona)[:-c]
    z=cuad(f,z&fill,.5)
    pinta(f,fill,C[1]);pinta(f,fill&lu&~z,C[0]) if not g.get('c') else 0;pinta(f,fill&z,C[2]);pinta(f,inn&zona,C[3]);pinta(f,fue,C[4]);f.fill=fill;f.zona=zona
    if R['mano'] and not g.get('manopiel'):
        mm=brazo if not g.get('brazos') else punta(f,brazo,g);mm=cuad(f,mm,.4)&(brazo|zona)&~fue;pinta(f,mm,R['mano'][0]);q=np.zeros_like(mm);q[:-c]|=~mm[c:];pinta(f,mm&q,R['mano'][1]);f.fill&=~mm;f.manos=mm
    pie=g['pie'](f) if 'pie' in g else None
    if R['pata'] and pie is not None:mm=cuad(f,pie&zona,.4)&zona&~fue;pinta(f,mm,R['pata'][0]);q=np.zeros_like(mm);q[:-c]|=~mm[c:];pinta(f,mm&q,R['pata'][1]);f.fill&=~mm
    # ---- torso: panza y adornos siguen al cuerpo
    tx=f.ov.get('tx',0)*f.u;ty=0
    if 'tor' in g:tx,ty=g['tor'](f)
    else:
        t=(ropa|lin)&(f.Y>ych+1)&(f.Y<ych+6)&(np.abs(f.X-R['op'][0])<9);cx0=R.get('tx0');tx=0.
        if t.sum()>c*c*6:tx=float(np.clip((np.median(f.X[t])-(cx0 if cx0 is not None else R['op'][0]-.6))*f.u*.6,-2.2*f.u,2.2*f.u))
    tx=int(round(tx));f.tx=tx
    if R['barr'] and not f.ov.get('sinpanza'):
        b=f.lz(R['barr'][0],f.dx+tx,f.dy+ty)&f.fill;b|=f.lz(R['barr'][0],f.dx+tx,f.dy+ty)&zona&inn&~dil(prop|fxm|brazo,2)&ero(zona,c);inb=dil(b,1)&inn;pinta(f,b,R['barr'][1]);q=np.zeros_like(b);q[:-c]|=~b[c:];pinta(f,b&q&dil(~b,c),R['barr'][2])
    pies=f.ov.get('py')
    if pies is None:q=np.where((zona|lin&zona).any(1))[0];pies=q.max() if len(q) else 0
    f.pies=pies
    # pies del cuadro 0
    if 'pies0' not in R:R['pies0']=np.where(R['ropa'].any(1))[0].max()-M
    dyp=int(pies-G-R['pies0']);f.dyp=dyp
    for n,o in enumerate(R['ops']):
        if o['orig'] or n in g.get('quita',()):continue
        if o['z']=='t':
            at=g.get('ancla',{}).get(n);oy=(dyp if (o['b'][1]>ych+2 and o['cap']=='b') else f.dy+ty) if at is None else (dyp if at=='pie' else f.dy+ty)
            if o['cap']=='b' and at is None:oy=int(round((oy+f.dy)/2)) if o['b'][1]<ych+4 else oy
            t=f.lz(o['a'],f.dx+tx,oy);m=t[...,3]>0
            if 'oculta' in g and g['oculta'](f,n):continue
            if 'mueve' in g:
                q=g['mueve'](f,n)
                if q is not None:t=f.lz(o['a'],*q);m=t[...,3]>0
            if n in g.get('enmano',{}):
                q=enmano(f,brazo,g['enmano'][n])
                if q is None:continue
                t=f.lz(o['a'],*q);m=t[...,3]>0
            if o['cap']=='b' and n in g.get('colas',COLA(R,n)):
                key=(i,k,j,n);sh=COL.get(key)
                if sh is None:sh=busca(f,m,zona,c);f.sh=getattr(f,'sh',{});f.sh[n]=sh
                if sh!=(0,0):t=f.lz(o['a'],f.dx+tx+sh[0],oy+sh[1]);m=t[...,3]>0
            if o['cap']=='b':m&=f.a[...,3]==0
            elif o['m']=='fill':m&=f.fill
            else:m&=~(prop|fxm|brazo&dil(brazo,1));
            f.a[m]=t[m]
    # ---- capucha encima
    hd=f.lz(R['hood']);m=(hd[...,3]>0)&~fr;f.a[m]=hd[m]
    hu=A&(f.a[...,3]==0);pinta(f,hu,R['hueco'])
    if 'antes' in g:g['antes'](f)
    for n,o in enumerate(R['ops']):
        if o['orig'] or o['z']!='h' or n in g.get('quita',()):continue
        t=f.lz(o['a']);m=t[...,3]>0
        if o['cap']=='b':m&=(f.a[...,3]==0)
        elif o['m']=='hood':m&=H&~fr
        else:m&=~fr|(A&0>0)
        f.a[m]=t[m]
    if 'fin' in g:g['fin'](f)
    # restos sueltos del dibujo original (orillas del pelo que ya no esta)
    ig=(f.a==f.o).all(-1)&(f.a[...,3]>0);fijo=(prop|ks|brazo|A)&ig;rest=ig&~fijo&~zona
    leg=~ig&(f.a[...,3]>0);base=prop|ks|brazo
    q=rest&~dil(base,c)&~dil(leg&~dil(~leg,1)&0>0,1);f.a[q]=0
    sol=(f.a[...,3]>0);n,l,st,_=cv2.connectedComponentsWithStats(sol.astype(np.uint8),connectivity=8);ch=np.zeros(n,bool);ch[1:]=st[1:,4]<c*c*3;q=ch[l]&~prop;f.a[q]=0
    hu=(f.a[...,3]==0)&f.on&~fxm;n,l,st,_=cv2.connectedComponentsWithStats((f.a[...,3]==0).astype(np.uint8),connectivity=4);ch=np.zeros(n,bool);ch[1:]=st[1:,4]<c*c*2.5;q=ch[l]&hu;pinta(f,q,C[3])
    # contorno: nada del traje queda sin orilla
    s0=f.a[...,3]>0;nue=(fill|(f.o[...,:3]!=f.a[...,:3]).any(-1))&s0
    if fx and 'tinte' in g:f.FX=g['tinte'](f,f.FX)
    F=f.FX.astype(np.float32);af=F[...,3:]/255;B_=f.a.astype(np.float32);ab=B_[...,3:]/255;ao=af+ab*(1-af);co=(F[...,:3]*af+B_[...,:3]*ab*(1-af))/np.maximum(ao,1e-6);m=fxm;f.a[m]=np.dstack([co,ao*255]).round().clip(0,255).astype(np.uint8)[m]
    if det is not None:det.append(f)
    return f.a
