"""Viste cada cuadro pintando el traje en la CUADRICULA del dibujo (celda completa), no punto por punto.
Reusa la clasificacion de motor.py (que es ropa, piel, pelo, objeto, efecto) y cambia como se pinta."""
from motor import *
import motor as M0
C4=np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8)
d4=lambda m:cv2.dilate(m.astype(np.uint8),C4)>0
d8=lambda m:cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0
def comp(m,mn,con=8):
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=con);ok=np.zeros(n,bool);ok[1:]=st[1:,4]>=mn;return ok[l]
class Re:   # rejilla de la figura en este cuadro
    def __init__(s,f,u,v,px,py):
        s.f=f;s.u,s.v,s.px,s.py=u,v,px,py;ix=np.floor((np.arange(f.W)+.5-px)/u).astype(int);iy=np.floor((np.arange(f.H)+.5-py)/v).astype(int);s.x0,s.y0=ix[0],iy[0];s.ix=ix-ix[0];s.iy=iy-iy[0]
        s.a0=np.flatnonzero(np.r_[1,np.diff(iy)]);s.b0=np.flatnonzero(np.r_[1,np.diff(ix)]);s.n=np.diff(np.r_[s.a0,f.H])[:,None]*np.diff(np.r_[s.b0,f.W])[None];s.sh=s.n.shape
        s.Y=(((np.arange(s.sh[0])+s.y0+.5)*v+py)-G-f.R['o'][1]-f.dy)/f.uv;s.X=(((np.arange(s.sh[1])+s.x0+.5)*u+px)-G-f.R['o'][0]-f.dx)/f.u;s.X,s.Y=np.meshgrid(s.X,s.Y)
    def c(s,m):return np.add.reduceat(np.add.reduceat(m.astype(np.int32),s.a0,0),s.b0,1)/s.n
    def up(s,q):return q[s.iy][:,s.ix]
    def pieza(s,a,ox,oy):   # dibujo del diseno (lienzo M) -> celdas, corrido ox,oy px; muestrea el centro de cada celda del diseno
        f=s.f;u,v=s.u,s.v;cx=int(round((G+f.R['o'][0]+ox-s.px)/u));cy=int(round((G+f.R['o'][1]+oy-s.py)/v))   # celda del diseno 0,0 -> celda de aqui
        o=np.zeros(s.sh+(4,),np.uint8);r=np.arange(s.sh[0])+s.y0-cy;q=np.arange(s.sh[1])+s.x0-cx;yy=np.floor(M+f.R['o'][1]+(r+.5)*v).astype(int);xx=np.floor(M+f.R['o'][0]+(q+.5)*u).astype(int)
        ky=(yy>=0)&(yy<a.shape[0]);kx=(xx>=0)&(xx<a.shape[1]);A_=a if a.ndim==3 else a[...,None]
        t=A_[np.clip(yy,0,a.shape[0]-1)][:,np.clip(xx,0,a.shape[1]-1)].copy();t[~ky]=0;t[:,~kx]=0
        return t if a.ndim==3 else t[...,0]
def casco(m,mn,mx,f):   # rellena cada pieza chica con su casco convexo (taza, telefono, consola)
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);o=m.copy()
    for q in range(1,n):
        if not mn<=st[q,4]<=mx:continue
        x,y,w,h=st[q,:4];s=np.s_[y:y+h,x:x+w];z=np.zeros((h,w),np.uint8);p=np.argwhere(l[s]==q)[:,::-1].astype(np.int32);cv2.fillConvexPoly(z,cv2.convexHull(p),1);o[s]|=(z>0)&f.on[s]
    return o
_CO={}
def cabo(f):   # silueta de la cabeza original (de reposo), puesta en este cuadro
    i=f.i
    if i not in _CO:
        q=Cu(i,'I',0);m=q.on&(q.Y<q.ych-.6)&(((q.X-f.R['op'][0]+.6)/11.2)**2+((q.Y-q.ych+9.6)/11)**2<1);m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,el(6));_CO[i]=(m>0,q.dx,q.dy)
    m,dx,dy=_CO[i];return mueve(m,f.dx-dx,f.dy-dy,f.H,f.W)
def liso(m,r1,r2,v=None):   # alisa una mascara de celdas
    q=np.pad(m.astype(np.uint8),9);q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,el(r1));q=cv2.morphologyEx(q,cv2.MORPH_OPEN,el(r2));return q[9:-9,9:-9]>0
FINAS=('lana','brisa','astra','garra','ovillo','brigid')
def viste(i,k,j,fx=True,det=None):
    from reglas import REG
    try:
        from limpia import LIM
    except ImportError:LIM={}
    from limpia import CAM
    j=CAM.get(i,{}).get(k,{}).get(j,j)
    f=Cu(i,k,j);R=f.R;C=R['C'];g=dict(REG[i]);g.update(LIM.get(i,{}));c=f.c=g.get('c',f.c);ych=f.ych;fina=i in FINAS
    if f.ov.get('vacio'):return f.a
    if 'pre' in g:g['pre'](f)   # quita del original algo que estorba (liston suelto, etc.)
    # ---- clases (igual que antes)
    if g.get('solofx') and g['solofx'](f):
        f.FX=f.o.copy();return g['tinte'](f,f.FX) if 'tinte' in g else f.o
    enc=(g['enc'](f)&(f.al>60)) if 'enc' in g else np.zeros_like(f.on);on0=f.on.copy();f.on=f.on&~enc
    f.piel=f.col(8,40,.1,.52,.74) if 'piel' not in g else g['piel'](f)
    semi=(f.al>0)&(f.al<=150);ori=semi&dil(f.on,2)&~g['semi'](f) if 'semi' in g else semi&dil(f.on,2);fxm=(g['fx'](f) if 'fx' in g else np.zeros_like(f.on))|semi&~ori
    n,l,st,_=cv2.connectedComponentsWithStats((f.al>40).astype(np.uint8),connectivity=8)
    if n>2 and not g.get('noaisla'):ch=st[:,4]<c*c*g.get('aisla',9);ch[0]=0;ch[1+st[1:,4].argmax()]=0;fxm|=ch[l]&(f.al>0)
    gl=fxm&(f.al<215);gr_=cc(gl,int(g.get('glo',90)))[0];qu=gl&~gr_&dil(f.on&~fxm,2);fxm&=~qu;ori|=qu
    if 'fx2' in g:fxm=g['fx2'](f,fxm)
    if fxm.sum()>200:   # corazon blanco de los efectos: lo encerrado entre efecto tambien es efecto
        r=f.on&~fxm;n,l,st,_=cv2.connectedComponentsWithStats(r.astype(np.uint8),connectivity=4);bd=dil(fxm,1);fu=~f.on
        nb=np.bincount(l[r&bd],minlength=n);fo=np.bincount(l[r&dil(~r&~fxm,1)],minlength=n);z=(nb>0)&(fo<=nb*.6)&(st[:,4]<g.get('nucleo',2600));z[0]=0
        Lm=np.bincount(l.ravel(),(f.L*r).ravel(),minlength=n)/np.maximum(st[:,4],1);z&=Lm>g.get('nucL',.55);fxm|=z[l]&r
    if not g.get('chispas'):   # punto de brillo pegado a la figura = ruido, no efecto
        n,l,st,_=cv2.connectedComponentsWithStats(fxm.astype(np.uint8),connectivity=8);nb=np.bincount(l[fxm&dil(f.on&~fxm,1)],minlength=n);z=(st[:,4]<c*c*g.get('chis',1.6))&(nb>=st[:,4]*.3);z[0]=0;fxm&=~z[l]
    fxm&=~enc
    if 'nofx' in g:fxm&=~g['nofx'](f)
    f.fxm=fxm
    prop=(g['prop'](f) if 'prop' in g else np.zeros_like(f.on))&~fxm
    if 'prop2' in g:prop=g['prop2'](f,prop)&~fxm
    if not fina and not (g.get('propcab') and g['propcab'](f)):f.co_=cabo(f);prop&=~(f.co_&f.on)
    if g.get('cprop'):prop=(cv2.morphologyEx(prop.astype(np.uint8),cv2.MORPH_CLOSE,el(int(c*g['cprop'])))>0)&f.on&~fxm&~(f.A_&~prop)
    if 'casco' in g and g['casco'](f):prop=casco(prop,c*c*2,c*c*g.get('cascomax',70),f)&~fxm
    prop=cc(prop,int(c*c*g.get('pmin',1.5)))[0] if prop.any() else prop
    pelo=g['pelo'](f)&~fxm&~prop;piel=f.piel&~fxm&~prop&~pelo
    FX=f.o.copy();FX[~fxm]=0;f.a[fxm]=0;f.FX=FX
    ropa=g['ropa'](f)&f.on&~fxm&~prop&~pelo&~piel
    if enc.any():
        q=(cv2.morphologyEx((ropa|piel&(f.Y>ych+1)).astype(np.uint8),cv2.MORPH_CLOSE,el(int(c*g.get('renc',1.7))))>0)&enc&(f.Y>ych-1);ropa|=q;f.on|=q
    if 'ropa2' in g:q=g['ropa2'](f)&f.on&~fxm;ropa|=q;prop&=~q;pelo&=~q;piel&=~q
    osc=f.on&~fxm&~prop&~pelo&~piel&~ropa&(f.L<g.get('osc',.24))
    r=max(1,int(round(c*g.get('gr',.42))));gr=ero(osc,r);gr=dil(gr,r+1,el)&osc
    go=g.get('grueso')
    if go is not None:a_ropa=gr&go(f);ropa|=a_ropa;osc&=~a_ropa;q=gr&~a_ropa&(g['gpelo'](f) if 'gpelo' in g else False);pelo|=q;osc&=~q
    res=f.on&~(fxm|prop|pelo|piel|ropa|osc)
    lab,dist=cerca([ropa,piel,pelo,prop,fxm]);cl=np.zeros_like(lab);cl[ropa]=1;cl[piel]=2;cl[pelo]=3;cl[prop]=4;cl[fxm]=5
    cl[res]=lab[res];lin=osc;llab=np.where(lin,lab,0);ropa,piel,pelo,prop=[cl==n for n in(1,2,3,4)]
    if (ropa|piel).sum()<g.get('minimo',900):return f.o
    # ---- frente de la capucha
    A,H=f.A_,f.H_;O=A|H
    if 'frente' in g:fr=g['frente'](f,dict(ropa=ropa,piel=piel,pelo=pelo,prop=prop,lin=lin,llab=llab))
    else:
        rg=max(1,int(round(c*.4)));rr=ropa&((f.Y>=ych)|dil(ero(ropa,rg),rg+1,el));fr=(rr|prop)&~(A&(f.Y<ych-1.2));fr=cc(fr,int(c*c*2.2))[0];fr|=lin&dil(fr,c)&~A&~dil(pelo,1)
    if 'frenteA' in g:fr|=g['frenteA'](f,dict(ropa=ropa,piel=piel,pelo=pelo,prop=prop,lin=lin))
    pl=(pelo|(lin&(llab==3)));lim=g.get('suelto');ks=(lim(f)&pl&(~A if g.get('sueltoH') else ~O)) if lim else np.zeros_like(pl)
    if lim:ks=cc(ks,int(c*c*g.get('kmin',4)))[0]
    if g.get('sueltoH'):fr|=ks
    pierna=piel&~A&(g['pierna'](f) if 'pierna' in g else (f.Y>ych+g.get('ypier',9)));brazo=piel&~A&~pierna&(f.Y>ych-1.5 if 'brazo' not in g else g['brazo'](f));brazo=cc(brazo,int(c*c*1.1))[0]
    S=(ropa|pierna)&~(A&~fr);mano=np.zeros_like(S)
    if g.get('brazos'):S|=brazo
    elif R['mano'] and not g.get('manopiel'):   # la mano lleva guante: es traje
        mano=brazo&(~O|(g['alzada'](f) if g.get('alzada') else (f.Y>ych-1)|dil(prop,c)));mano=cv2.morphologyEx(mano.astype(np.uint8),cv2.MORPH_CLOSE,el(max(1,int(c*.6))))>0;mano&=f.on&~prop&~fxm&~ks;S|=mano;brazo=brazo&mano if g.get('solomano',1) else brazo
    if g.get('alzada'):fr|=brazo&g['alzada'](f);fr|=lin&dil(brazo&g['alzada'](f),c)&~A&~dil(pelo,1)
    if 'solo' in g:fr=fr&~g['solo'](f)
    f.fr=fr;S=cc(S,int(c*c*.8))[0]
    rz=max(2,int(c*.8));cie=cv2.morphologyEx(S.astype(np.uint8),cv2.MORPH_CLOSE,el(rz))>0;S|=cie&f.on&~(prop|ks|fxm|osc)&~(A&~fr)&~(piel&(g.get('brazos',0)==0)&~pierna)
    zona=S|(lin&(np.isin(llab,(1,2)))&dil(S,c+1)&~(A&~fr))
    if 'debajo' in g:zona|=g['debajo'](f)&fxm   # el traje sigue por debajo del efecto
    # ---- lo que se conserva del original
    kbr=(brazo&~zona) if not g.get('sinbrazo') else np.zeros_like(zona)
    kp=prop|ks|kbr;kp|=lin&~zona&np.isin(llab,(2,3,4))&dil(kp,c+1)&~(pelo_corte(f,lin,llab,ks,prop,kbr,c))
    cu=piel&~zona&(f.Y>ych-1)&(f.Y<ych+4.5)&~brazo;kp|=cc(cu,int(c*c*1.2))[0]   # cuello
    kp&=~(A&~fr)|prop
    # ---- rejilla
    u,v=(2.,2.) if fina else (f.u,f.uv);px=G+R['o'][0]+f.dx;py=G+R['o'][1]+f.dy
    if fina:px,py=round(px),round(py)
    q=np.where((zona&(f.Y>ych+4)).sum(1)>=max(3,c))[0];pies=f.ov.get('py') or (int(q.max()) if len(q) else int(f.dy+G+R['o'][1]+35*f.uv));f.pies=pies
    if not fina:py=pies+1-round((pies+1-py)/v)*v if True else py
    e=f.e_=Re(f,u,v,px,py);es=e.sh;n2=1 if not fina else 5   # n2: celdas chicas por celda de diseno
    nz,nk,npr=e.c(zona),e.c(kp),e.c(prop);nfx=e.c(fxm&(f.al>150))
    fig=(nz+nk+nfx*(nz>0))>=.5;Pc=(npr>=g.get('pv',.42));Sc=fig&(nz>=nk)&(nz>=.2)&~Pc;Kc=fig&~Sc&(nk>0)
    # piel suelta de una celda dentro del traje = ruido
    m=Kc&~Pc;m2=comp(m,2 if not fina else 8,8);Sc|=m&~m2&(nz>0);Kc&=~(m&~m2)
    def vec(m):z=np.zeros(m.shape,np.uint8);z[1:]+=m[:-1];z[:-1]+=m[1:];z[:,1:]+=m[:,:-1];z[:,:-1]+=m[:,1:];return z
    hdn=f.lz(R['hood'])[...,3]>0;Hc=e.c((hdn|A)&~fr)>.5
    for _ in range(2):
        full=Sc|Kc|Hc;Sc|=~full&(vec(full)>=3)&(vec(Sc)>=2)&(nz>.15);Sc&=~((vec(Sc|Kc|Hc)<=1)&(nz<.9))
    # hoyitos de adentro y orilla dentada
    ho=~(Sc|Kc|(Hc&~(nz>.3)))&(nfx<.5);n,l,st,_=cv2.connectedComponentsWithStats(ho.astype(np.uint8),connectivity=4);bo=np.zeros(n,bool);bo[np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]])]=1;z=(st[:,4]<=(g.get('hoyo',4) if not fina else g.get('hoyo',30)))&~bo;z[0]=0;hz=z[l]
    if hz.any():n2_=np.bincount(l[d4(Sc)&hz],minlength=n);n3_=np.bincount(l[d4(Kc&Pc)&hz],minlength=n);Sc|=hz&(n2_>n3_)[l]
    if fina:
        kk=Kc&(Pc|(e.c(ks)>.3)|(e.c(brazo)>.3));kk=comp(kk,g.get('kfin',14));s2=liso(Sc|Kc&~kk&d8(Sc),g.get('r1',3),g['r2'](f) if callable(g.get('r2')) else g.get('r2',2))&~kk&(nfx<.5);Sc=s2|Sc&d4(kk)&False;Kc&=~Sc
        Kc=comp(Kc,g.get('kfin',14))|Kc&Pc
    else:
        kk=comp(Kc,g.get('kcel',3))|Kc&Pc;q=Kc&~kk&d8(Sc)&~Hc;Sc|=q;Kc&=kk
    Sc=comp(Sc,g.get('celmin',3 if not fina else 14))
    # agujeritos sueltos dentro del traje (salian como puntitos negros)
    for _ in range(2):
        n,l,st,_c=cv2.connectedComponentsWithStats((~(Sc|Kc|Hc)).astype(np.uint8),connectivity=4);z=st[:,4]<=(g.get('hoyo2',3) if not fina else g.get('hoyo2',16));z[0]=0;hz=z[l]
        if not hz.any():break
        n2_=np.bincount(l[d4(Sc)&hz],minlength=n);n3_=np.bincount(l[d4(Kc&Pc)&hz],minlength=n);hz&=(n2_>n3_)[l];Sc|=hz;q=e.up(hz);fxm=fxm&~q;f.fxm=fxm;f.FX[q]=0
        if fina:Sc=liso(Sc,1,2)&~Kc|hz&False
    fc=e.c(fr&zona)>.5;fc&=Sc   # celdas del traje que van enfrente de la capucha
    # ---- contorno
    vis=Sc|Kc|(Hc&~fc)|(nfx>.5);E=~vis;dl=e.c(lin&zona)
    ring=Sc&d4(E);ring|=Sc&d4(Kc)&((dl>=.45)|fina)
    if fc.any():
        hh=Hc&~Sc&~Kc;b=fc&d4(hh);ring|=b&((dl>=.25)|~d8(ring)|True)
    ring|=Sc&~d4(E)&d8(E)&(vec(ring)>=2)&(dl>=.5)*bool(g.get('esq',0))
    # ---- lineas de adentro: solo las que de verdad separan (lejos de la orilla)
    fue=(~f.on)|fxm|(f.on&~zona&~kp);dd=cv2.distanceTransform((~fue).astype(np.uint8),cv2.DIST_L2,3)
    li=lin&zona
    if g.get('ilin'):
        w=zona.astype(np.float32);Lm=cv2.blur(f.L*w,(c*3,c*3))/(cv2.blur(w,(c*3,c*3))+1e-6);li=(S&(f.L<Lm-g['ilin']))
    li&=dd>1.45*c
    if 'limpia' in g:li&=~g['limpia'](f)
    inn=Sc&~ring&(e.c(li)>=g.get('ln',.5));inn=comp(inn,g.get('lmin',3 if not fina else 9)) if not g.get('sinlin') else np.zeros_like(inn)
    # ---- barriga
    if 'tor' in g:tx,ty=g['tor'](f)
    else:
        t=(ropa|lin)&(f.Y>ych+1)&(f.Y<ych+6)&(np.abs(f.X-R['op'][0])<9);cx0=R.get('tx0');tx=0.
        if t.sum()>c*c*6:tx=float(np.clip((np.median(f.X[t])-(cx0 if cx0 is not None else R['op'][0]-.6))*f.u*.6,-2.2*f.u,2.2*f.u))
        ty=0
    tx=int(round(tx));f.tx=tx;Cc=np.zeros(es+(4,),np.uint8)
    def pn(m,col):Cc[m]=(*K(col),255)
    bar=np.zeros(es,bool)
    if R['barr'] and not f.ov.get('sinpanza'):
        b=e.pieza(R['barr'][0].astype(np.uint8)[...,None].repeat(4,2),f.dx+tx,f.dy+ty)[...,3]>0;bar=b&Sc&~ring&~d4(Kc&~(e.Y<ych+4))
    inn&=~bar;fill=Sc&~ring&~inn
    ob=ring|inn|E;sh=np.zeros(es,bool);sh[:-1]|=ob[1:];sh[:,1:]|=ob[:,:-1];lu=np.zeros(es,bool);lu[1:]|=ob[:-1];lu[:,:-1]|=ob[:,1:]
    if fina:   # sombra de mas de una celdita, como en el diseno
        sh=fill&sh
    pn(fill,C[1]);pn(fill&lu&~sh,C[0]) if not fina else 0;pn(fill&sh,C[2]);pn(inn,C[3])
    if bar.any():
        pn(bar,R['barr'][1]);yb=e.Y[bar].max();low=np.zeros(es,bool);low[:-1]|=~bar[1:];pn(bar&(low|(sh&(ob|~bar)))&(e.Y>yb-(1.2 if not fina else .6)),R['barr'][2])
    # manos y patas
    def ext(m,cols):pn(m,cols[0]);q=np.zeros(es,bool);q[:-1]|=(~m|ring)[1:];pn(m&q,cols[1])
    if R['mano'] and not g.get('manopiel'):
        mm=mano if not g.get('brazos') else punta(f,brazo,g);mc=(e.c(mm)>=.4)
        mc=comp(mc&Sc&~ring&~bar,1 if not fina else 5);ext(mc,R['mano']);inn&=~mc
    if 'guante' in g:mc=(e.c(g['guante'](f)&zona)>=.5)&Sc&~ring&~bar;mc=comp(mc,2);inn&=~mc;ext(mc,R['pata'] or R['mano'])
    pie=g['pie'](f) if 'pie' in g else None
    if R['pata'] and pie is not None:
        mc=(e.c(pie&zona)>=.5)&Sc&~ring;inn&=~mc;ext(mc,R['pata'])
    pn(ring,C[4]);f.fill=e.up(Sc&~ring&~inn);f.zona=e.up(Sc)
    f.Sc,f.Kc,f.ring=Sc,Kc,ring
    if 'pies0' not in R:R['pies0']=np.where(R['ropa'].any(1))[0].max()-M
    dyp=int(pies-G-R['pies0']);f.dyp=dyp
    # ---- capas
    B_=np.zeros(es+(4,),np.uint8);pieles=[];man=None
    for n,o in enumerate(R['ops']):
        if o['orig'] or n in g.get('quita',()) or o['z']!='t':continue
        if 'oculta' in g and g['oculta'](f,n):continue
        at=g.get('ancla',{}).get(n);oy=(dyp if (o['b'][1]>ych+2 and o['cap']=='b') else f.dy+ty) if at is None else (dyp if at=='pie' else f.dy+ty)
        if o['cap']=='b' and at is None:oy=int(round((oy+f.dy)/2)) if o['b'][1]<ych+4 else oy
        ox=f.dx+tx
        if 'mueve' in g:
            q=g['mueve'](f,n)
            if q is not None:ox,oy=q
        else:q=None
        if n in g.get('enmano',{}) and q is None:
            q=enmano(f,brazo,g['enmano'][n])
            if q is None:continue
            ox,oy=q
        if o['cap']=='b' and n in g.get('colas',COLA(R,n)):
            s_=COL.get((i,k,j,n))
            if s_ is None:s_=busca(f,f.lz(o['a'],ox,oy)[...,3]>0,f.zona,c);f.sh=getattr(f,'sh',{});f.sh[n]=s_
            ox+=s_[0];oy+=s_[1]
        t=e.pieza(o['a'],ox,oy);m=t[...,3]>0
        if o['cap']=='b':m&=B_[...,3]==0;B_[m]=t[m]
        elif o['m']=='fill' or n in g.get('tela',()):m&=Sc&~ring&~inn;Cc[m]=t[m]
        elif n in g.get('enmano',{}):man=e.up(t)
        else:pieles.append(t)
    f.B_=B_;f.pie_=pieles
    # ---- armado
    a=np.zeros_like(f.a);T=e.up(B_);m=T[...,3]>0;a[m]=T[m]
    ku=e.up(Kc);Kn=kp&~e.up(Sc)|ku&f.on&~fxm&~(A&~fr&~prop);ot=ku&zona&~lin&~kp   # celda completa del original
    f.k_=f.o
    if ot.any() and kp.any():
        _,lb=cv2.distanceTransformWithLabels((~kp).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yk,xk=np.nonzero(kp);mp=np.zeros((lb.max()+1,2),int);mp[lb[yk,xk]]=np.c_[yk,xk];q=mp[lb[ot]];f.k_=f.o.copy();f.k_[ot]=f.o[q[:,0],q[:,1]]
    Kn|=ori&dil(Kn,2)&~e.up(Sc)   # con su orilla suave
    if 'kfin' in g:Kn=g['kfin'](f,Kn)
    kf=Kn&fr|prop&Kn
    m=Kn&~kf;a[m]=f.k_[m]
    T=e.up(Cc);sc=e.up(Sc);fcu=e.up(fc);m=sc&~fcu;a[m]=T[m]
    # orilla negra donde el pelo se corto
    kc2=Kc&~Pc;co=d4(kc2)&~(Sc|Kc|Hc|(B_[...,3]>0))&(e.c(f.on&~kp&~zona&~fxm)>=.3);q=e.up(co)&~kp;a[q]=(*K(C[4]),255);f.co=co
    # cara
    ca=(g.get('cara') or {}).get(k,{}).get(j)
    if ca is not None:
        q=Cu(i,k,ca);cr_=mueve(q.o,f.dx-q.dx,f.dy-q.dy,f.H,f.W);m=A&~sc&(cr_[...,3]>0);a[m]=cr_[m];fxm&=~m;f.FX[m]=0
    else:m=A&~sc&(f.o[...,3]>0)&~fxm;a[m]=f.o[m]
    for t in pieles:T2=e.up(t);m=(T2[...,3]>0)&~(prop&Kn)&~fcu;a[m]=T2[m]
    m=kf&~fcu;frn=kf|fcu
    hd=f.lz(R['hood']);m=(hd[...,3]>0)&~frn;a[m]=hd[m];f.a=a
    hu=A&(a[...,3]==0)&(f.Y<ych+g.get('hueY',99));pinta(f,hu,R['hueco'])
    for n,o in enumerate(R['ops']):
        if o['orig'] or o['z']!='h' or n in g.get('quita',()):continue
        t=f.lz(o['a']);m=t[...,3]>0
        if o['cap']=='b':m&=(a[...,3]==0)
        elif o['m']=='hood':m&=H&~frn
        else:m&=~frn
        a[m]=t[m]
    a[kf]=f.k_[kf];m=fcu&~(prop&Kn);a[m]=T[m]
    if pieles:
        an=e.up(d8(Sc)|Kc)
        for t in pieles:T2=e.up(t);m=(T2[...,3]>0)&~(prop&Kn)&~fxm&(an|A)&(sc|(a[...,3]==0)|~H)&~enc;a[m]=T2[m]
    for n in g.get('usa',()):   # piezas del dibujo original pegadas a la capucha
        t=f.lz(R['ops'][n]['a']);m=(t[...,3]>0)&~frn;a[m]=t[m]
    if man is not None:m=(man[...,3]>0)&~(mano|e.up(comp(Sc&(e.c(punta(f,brazo,g))>.5),1)));a[m]=man[m]
    if enc.any():a[enc]=f.o[enc]
    if 'fin' in g:g['fin'](f)
    # pedacitos sueltos
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>0).astype(np.uint8),connectivity=8);ch=np.zeros(n,bool);ch[1:]=st[1:,4]<c*c*g.get('isla',6);a[ch[l]&~prop]=0
    f.cla=dict(ropa=ropa,piel=piel,pelo=pelo,prop=prop,lin=lin,fx=fxm,ks=ks,mano=mano,brazo=brazo,fr=fr)
    if fx and 'tinte' in g:f.FX=g['tinte'](f,f.FX)
    cap=(hd[...,3]>0)|H
    for n,o in enumerate(R['ops']):
        if o['z']=='h' and not o['orig'] and n not in g.get('quita',()):cap|=f.lz(o['a'])[...,3]>0
    baj=(cap|(sc&(a[...,3]>0)))&(f.al<g.get('velo',225))
    if 'fxbajo' in g:baj|=cap&g['fxbajo'](f)
    if 'fxatras' in g:baj|=(cap|sc|e.up(Kc))&g['fxatras'](f)
    fxm=fxm&~(baj&(a[...,3]>0))
    if 'relle' in g and fxm.any():   # hueco que deja la ropa quitada dentro de un efecto
        q=g['relle'](f)&(f.o[...,3]>0)&(a[...,3]==0)&~fxm
        if q.any():
            _,lb=cv2.distanceTransformWithLabels((~(fxm&(f.FX[...,3]>200))).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yk,xk=np.nonzero(fxm&(f.FX[...,3]>200))
            if len(yk):mp=np.zeros((lb.max()+1,2),int);mp[lb[yk,xk]]=np.c_[yk,xk];w=mp[lb[q]];f.FX[q]=f.FX[w[:,0],w[:,1]];fxm=fxm|q
    F=f.FX.astype(np.float32);af=F[...,3:]/255;B=a.astype(np.float32);ab=B[...,3:]/255;ao=af+ab*(1-af);co=(F[...,:3]*af+B[...,:3]*ab*(1-af))/np.maximum(ao,1e-6);m=fxm;a[m]=np.dstack([co,ao*255]).round().clip(0,255).astype(np.uint8)[m]
    if not g.get('sinhoyos'):   # rendijas de un punto entre capucha, cara y efecto: se cierran con el color de al lado
        n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]==0).astype(np.uint8),connectivity=4);ch=np.zeros(n,bool);ch[1:]=st[1:,4]<=max(6,c*c*2);q=ch[l]
        if q.any():
            _,lb=cv2.distanceTransformWithLabels(q.astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yk,xk=np.nonzero(~q);mp=np.zeros((lb.max()+1,2),int);mp[lb[yk,xk]]=np.c_[yk,xk];w=mp[lb[q]];a[q]=a[w[:,0],w[:,1]]
    # puntitos flotando: basura del recorte, no efecto
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>40).astype(np.uint8),connectivity=8);ch=np.zeros(n,bool);lim=120 if k=='I' and i not in('centella','cipria','adama') else 9;ch[1:]=st[1:,4]<lim
    if k=='I' and i=='centella':
        Lz=np.bincount(l.ravel(),(a[...,:3].astype(np.float32)@np.array([.3,.59,.11],np.float32)/255).ravel(),minlength=n)/np.maximum(st[:,4],1);ch|=(st[:,4]<120)&(Lz<.72)
    a[ch[l]]=0;a[(a[...,3]>0)&(a[...,3]<=40)&~dil(a[...,3]>40,2)]=0
    motas(f,a,g.get('mota',14 if not fina else 7))
    if det is not None:det.append(f)
    return a
def pelo_corte(f,lin,llab,ks,prop,kbr,c):   # lineas de pelo que ya no esta
    return lin&(llab==3)&~dil(ks,c+1)

def motas(f,a,lim):   # puntito negro rodeado de color claro que no viene en el dibujo original: se tapa con el color de al lado
    op=a[...,3]>200;Q=np.array([.3,.59,.11],np.float32);L=(a[...,:3].astype(np.float32)@Q)/255;d=op&(L<.2);n,l,st,_=cv2.connectedComponentsWithStats(d.astype(np.uint8),connectivity=8)
    ch=np.flatnonzero(st[:,4]<=lim);ch=ch[ch>0]
    if not len(ch):return
    osc=dil((f.o[...,3]>120)&((f.o[...,:3].astype(np.float32)@Q)/255<.32),2)
    for q in ch:
        x,y,w,h=st[q,:4];s=np.s_[max(0,y-2):y+h+2,max(0,x-2):x+w+2];k=l[s]==q
        if (osc[s]&k).any() or (f.A_[s]&k).any() or not op[s].all() or (L[s][~k]>.3).mean()<.75:continue
        c=a[s][~k][:,:3];v,z=np.unique(c,axis=0,return_counts=True);b=a[s];b[k,:3]=v[z.argmax()]
