"""Corre los disenos aprobados y guarda cada pieza por separado en px del cuadro (lienzo del cuadro 0 de reposo con margen M)."""
import sys;sys.path.insert(0,'/home/claude/w')
import kg,pickle
from kg import *
from hojas_c import *
M=100
R=None
def nativo(f,t):   # bitmap en trama de la figura -> px del cuadro 0
    i=f.i;h,w=A[i]['fh'],A[i]['fw'];X=np.arange(-M,w+M)+.5;Y=np.arange(-M,h+M)+.5
    if i in kg.D2:
        o,pr,(x0,y0)=kg.D2[i];px,ox,py,oy=pr;ox=ox%px-px;oy=oy%py-py;U=np.floor((X-ox)/(px/2)).astype(int)-x0+f.P;V=np.floor((Y-oy)/(py/2)).astype(int)-y0+f.P
    else:
        a=np.array(cel(i));al=a[...,3]>120;ys,xs=np.where(al);U=np.floor(X).astype(int)-xs.min()+f.P;V=np.floor(Y).astype(int)-ys.min()+f.P
    ok=((V>=0)&(V<t.shape[0]))[:,None]&((U>=0)&(U<t.shape[1]))[None];r=t[np.clip(V,0,t.shape[0]-1)][:,np.clip(U,0,t.shape[1]-1)].copy();r[~ok]=0;return r
P0,A0,T0,C0=Fig.pon,Fig.atras,kg.traje,kg.capucha
def add(f,q,cap,mask,tipo):
    t=q.sale() if isinstance(q,Ly) else q.copy()
    if mask is not None and tipo is None:t[~mask]=0
    al=t[...,3]>0
    if not al.any():return
    b=(f.X[al].min(),f.Y[al].min(),f.X[al].max(),f.Y[al].max());R['ops'].append(dict(cap=cap,m=tipo,orig=not isinstance(q,Ly),b=tuple(round(float(v),1) for v in b),a=nativo(f,t)))
def pon(f,q,mask=None,fig=None):
    if not R.get('mudo'):
        tipo=None
        if mask is not None:
            if hasattr(f,'H_') and np.array_equal(mask,f.up(f.H_)):tipo='hood'
            elif hasattr(f,'fill') and np.array_equal(mask,f.up(f.fill)):tipo='fill'
        add(f,q,'f',mask,tipo)
    return P0(f,q,mask)
def atras(f,q):
    if not R.get('mudo'):add(f,q,'b',None,None)
    return A0(f,q)
def traje(f,reg,C,**k):
    R['mudo']=1;q=T0(f,reg,C,**k);R['mudo']=0;R['C']=C;R['fill']=nativo(f,f.up(f.fill)[...,None])[...,0];R['ropa']=nativo(f,f.up(f.fill|f.inn|f.fue)[...,None])[...,0]
    for z in('pata','mano'):R[z]=k[z][1:] if k.get(z) else None
    b=k.get('barr');
    if b is not None:m=b[0](q);R['barr']=(nativo(f,f.up(m)[...,None])[...,0],b[1],b[2])
    else:R['barr']=None
    return q
def capucha(f,C,out,op,ych=20,trim=None,keep=None,hoyo=None,hueco=None):
    q=C0(f,C,out,op,ych,trim,keep,hoyo,hueco);t=q.sale();R.update(H=nativo(f,f.up(f.H_)[...,None])[...,0],A=nativo(f,f.up(f.A_)[...,None])[...,0],hood=nativo(f,t),out=out,op=op,ych=ych,hueco=hueco or C[3]);return q
Fig.pon,Fig.atras,kg.traje,kg.capucha=pon,atras,traje,capucha
import a4,a5
def corre(i):
    global R
    R=dict(ops=[]);f=(a5.mary if i=='mary' else getattr(a4,i))();R['fin']=nativo(f,f.a);R['k']=f.k
    if i in kg.D2:
        o,pr,(x0,y0)=kg.D2[i];px,ox,py,oy=pr;R['u']=(px,py);R['o']=(ox%px-px+x0*px/2,oy%py-py+y0*py/2)   # celda (0,0) en px
    else:
        a=np.array(cel(i));al=a[...,3]>120;ys,xs=np.where(al);R['u']=(4.85,4.85);R['o']=(float(xs.min()),float(ys.min()))
    y=R['ych']
    for o in R['ops']:o['z']='h' if o['b'][3]<y+1.8 or (o['b'][1]<y*.55) else 't'
    return R
if __name__=='__main__':
    D={}
    for i in sys.argv[1:] or IDS:
        D[i]=corre(i);print(i,D[i]['u'],[round(v,1) for v in D[i]['o']],'ych',D[i]['ych'],[(n,o['z'],o['cap'],o['m'] or '-','ORIG' if o['orig'] else '',o['b']) for n,o in enumerate(D[i]['ops'])])
    pickle.dump(D,open('piezas.pkl','wb'))
