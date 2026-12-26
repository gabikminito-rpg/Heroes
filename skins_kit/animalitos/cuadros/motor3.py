"""Gorrito, colita y ropa tenida (25 dic 2026): el cuerpo es el dibujo ORIGINAL de la heroina; solo cambia de color su ropa, sin repintarla.
Reusa motor2.viste para saber que es ropa, piel, pelo, arma y efecto, y para la capucha ya limpia.
tinte.py (TIN) guarda las correcciones por heroina."""
from motor2 import *
import motor2 as Z2
from tinte import TIN
Q3=np.array([.3,.59,.11],np.float32)
_RG={}
def lum(a):return (a[...,:3].astype(np.float32)@Q3)/255
def ropa_(f,T):
    k=f.cla;m=(f.zona|k['ropa']|k['mano']&False)
    m|=k['lin']&dil(k['ropa'],f.c)
    m&=~(k['prop']|k['fx']|k['ks']|f.kpelo)&~f.cab_
    if not T.get('sinpiel'):m&=~(k['piel']|k['brazo'])
    if T.get('piel'):   # piel parecida a la de su cara
        q=f.cla['piel']&f.A_&f.on
        if q.sum()>60:h,s,v=[float(np.median(z[q])) for z in(f.h,f.s,f.v)];m&=~((np.abs(f.h-h)<T['piel'])&(f.s>s*.55)&(f.s<s*2)&(f.v>.6))
    if 'mas' in T:m|=T['mas'](f)&~k['fx']&~f.cab_
    if 'menos' in T:m&=~T['menos'](f)
    return m&(f.o[...,3]>0)
def prep(f):
    hd=f.lz(f.R['hood'])[...,3]>0;f.pz=np.zeros_like(hd)
    from reglas import REG
    from limpia import LIM
    g=dict(REG[f.i]);g.update(LIM.get(f.i,{}))
    for n,o in enumerate(f.R['ops']):
        if o['z']=='h' and not o['orig'] and n not in g.get('quita',()):f.pz|=f.lz(o['a'])[...,3]>0
    f.cab_=(f.A_|f.H_|hd|f.pz)&~(f.zona&~f.pz)&~f.cla['fr']
    pl=np.zeros_like(hd)   # bufandas y monos del traje viejo: ya no van
    for q in f.pie_:pl|=f.e_.up(q)[...,3]>0
    f.pl_=pl;f.hd_=hd
    f.cab_&=~(pl&~f.H_&~hd&~f.pz)
    f.kpelo=f.cla['pelo']
    return g
def rango(i,k):
    if (i,k) not in _RG:
        N=meta(i,k)[3];lo=[];hi=[]
        for j in sorted({int(q*(N-1)/6) for q in range(7)}):
            d=[];Z2.viste(i,k,j,det=d)
            if not d or not hasattr(d[0],'cla'):continue
            f=d[0];prep(f);v=lum(f.o)[ropa_(f,TIN.get(i,{}))&f.on];v=v[v>.1]
            if len(v)>300:lo.append(np.percentile(v,[8,50,93]))
        _RG[i,k]=tuple(np.median(np.array(lo),0).tolist()) if lo else (.15,.4,.8)
    return _RG[i,k]
def viste(i,k,j,fx=True,det=None):
    d=[];tr=Z2.viste(i,k,j,det=d)
    if not d or not hasattr(d[0],'cla') or not hasattr(d[0],'B_'):return tr
    f=d[0];T=TIN.get(i,{});g=prep(f);C=T.get('C',f.R['C']);c=f.c;tp=tr[...,3]>0
    o=f.o.copy();fxm=f.cla['fx'];o[fxm]=f.FX[fxm]
    # ropa: cada punto conserva su luz y su sombra, solo cambia de color
    m=ropa_(f,T);lo,md,hi=rango(i,k);L=lum(f.o);lo=max(min(lo,md-.09),.09);md=max(md,lo+.07);hi=max(hi,md+.14)
    xp=np.array([.03,lo,lo+(md-lo)*.6,md+(hi-md)*.2,hi],np.float32);R=np.array([K(C[4]),K(C[3]),K(C[2]),K(C[1]),K(C[0])],np.float32)
    if 'R' in T:R=np.array([K(q) for q in T['R']],np.float32)
    for q in range(3):o[...,q][m]=np.interp(L[m],xp,R[:,q]).round().astype(np.uint8)
    bo=m&dil((f.al<120)&~fxm,c)&(L<max(lo+.1,T.get('bor',.3)))   # el contorno sigue siendo negro
    for q in range(3):o[...,q][bo]=(R[0][q]*.75+o[...,q][bo]*.25).astype(np.uint8)
    # pelo que ya va dentro del gorrito
    pe=(f.cla['pelo']|f.cla['lin']&dil(f.cla['pelo'],c+1)|(f.al>0)&(f.al<200))&~fxm&~f.cla['prop']&~f.cla['fr'];q=pe&~f.cab_&~tp&(f.Y<f.ych-T.get('corte',7));o[q]=0
    # colita por detras
    a=np.zeros_like(o);t=f.e_.up(f.B_);b=t[...,3]>0;a[b]=t[b]
    al=o[...,3:].astype(np.float32)/255;ab=(a[...,3:]>0).astype(np.float32);ao=al+ab*(1-al);a=np.dstack([((o[...,:3]*al+a[...,:3]*ab*(1-al))/np.maximum(ao,1e-6)).round().astype(np.uint8),(ao*255).round().astype(np.uint8)])
    h=f.cab_&tp;a[h]=tr[h]
    h=f.cab_&~tp;a[h]=0
    h=f.cab_&f.pl_&~f.pz&~f.cla['prop']&~fxm   # adorno viejo encima del gorro: se vuelve a ver el gorro
    if h.any():hh=f.lz(f.R['hood']);q=h&f.hd_;a[q]=hh[q];q=h&~f.hd_&f.A_;a[q]=f.o[q]
    # pedacitos sueltos que no estaban en la version limpia
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>30).astype(np.uint8),connectivity=8);z=np.bincount(l[tp],minlength=n);ch=(st[:,4]<c*c*8)&(z<st[:,4]*.3);ch[0]=0;a[ch[l]]=0
    a[(a[...,3]>0)&~dil(a[...,3]>30,2)]=0
    if 'fin' in T:T['fin'](f,a,tr)
    f.m_=m
    if det is not None:det.append(f)
    return a
