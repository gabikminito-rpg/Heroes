"""correcciones del tinte por heroina (ver motor3.py)
R: 5 colores de oscuro a claro. piel: tolerancia de tono para no tenir la piel. menos/mas: zonas que no / si se tinen."""
import numpy as np
Y=lambda f:f.Y-f.ych
TIN={}
# el traje color arena se confundia con su piel: usa el naranja de la melena
TIN['apolonia']=dict(R=('#161a24','#6b2c0e','#a8481a','#d0692a','#f6b060'),piel=14)
TIN['adama']=dict(piel=16)
TIN['thordis']=dict(piel=14)
TIN['zenobia']=dict(piel=14)
TIN['cipria']=dict(piel=12)
TIN['mary']=dict(piel=12)
TIN['sora']=dict(menos=lambda f:(Y(f)<1.4)&(f.L>.6))
# la hoja de la katana se queda de acero
TIN['rider']=dict(menos=lambda f:(f.L>.52)&(f.s<.3))
TIN['ovillo']=dict(R=('#161a24','#7a5a4a','#d8bfa6','#f3e6d4','#fffaf2'))
TIN['adama'].update(menos=lambda f:(f.s<.34)&(f.v>.58))   # vendas de las manos
_cx=lambda f:f.X-f.R['op'][0]
# pelo cafe detras de los hombros: no es ropa
TIN['garra']=dict(menos=lambda f:(np.abs(_cx(f))>5)&(Y(f)<9.5)&(f.L<.33)&f.col(0,32,.25,1))
def _bambu(f,a,tr):   # el bambu que cargaba la capucha vieja
    from motor import dil
    m=dil(f.lz(f.R['ops'][8]['a'])[...,3]>0,1);vd=lambda q:(q[...,1]>q[...,0].astype(int)+25)&(q[...,1]>q[...,2].astype(int)+25)&(q[...,3]>0)&~f.cla['fx']
    if (m&vd(tr)).sum()<60:return
    z=m;m=m&~(f.cla['prop']|f.cla['fx'])&((a==tr).all(-1)|(a[...,3]==0));hh=f.lz(f.R['hood'])
    for q,s in((m&f.hd_,hh),(m&~f.hd_,f.o)):a[q]=s[q]
    q=m&~f.hd_&~f.A_&f.cla['pelo'];a[q]=0
    q=f.pz&m;a[q]=tr[q]
    v=dil(z,3)&vd(a);q=v&f.hd_;a[q]=hh[q];a[v&~f.hd_]=0
_ks=lambda f:f.k=='B' and f.j>=18   # aqui el pelo le cae sobre los hombros
TIN['kagura']=dict(menos=lambda f:f.col(338,34,.2,1,.2)&(np.abs(_cx(f))>2.6)&(Y(f)<7) if _ks(f) else np.zeros_like(f.on),mas=lambda f:f.col(338,62,.32,1,.2)&(Y(f)>.3)&(Y(f)<9.5)&(np.abs(_cx(f))<(3.4 if _ks(f) else 4.8)),fin=_bambu)
def _guit(f):   # la guitarra al sacarla
    from motor import banda
    if f.k!='B' or not 2<=f.j<=4:return np.zeros_like(f.on)
    c=f.R['op'][0];return (f.L<.5)&~f.cla['piel']&(banda(f,c-6,10.5,c+15.5,-4.4,1.5)|f.e(c-5,f.ych+10.5,5.6,3.6))
TIN['rin']=dict(menos=_guit)
