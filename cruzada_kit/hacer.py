import json,sys
from lib import *
from armas import arma,palo,G,pal
from datos import H
R={r['id']:r for r in json.load(open('/tmp/g/ros.json'))}
FR=['i0','i1','parp','agac','ata','dolor']
def brillo(c):
    import colorsys
    r,g,b=[v/255 for v in hx(c)];h,l,s=colorsys.rgb_to_hls(r,g,b);v=colorsys.hls_to_rgb(h,max(.62,min(.72,l)),1 if s>.12 else .9);return tuple(int(x*255) for x in v)
def pinta(k,fr,clon=False):
    d=dict(H[k]);d['e']=brillo(R[k]['c']);c=L();y0={'i0':0,'i1':1,'parp':1,'agac':2,'ata':-1,'dolor':1}[fr];at=fr=='ata'
    e={'i0':'clon','i1':'clon','parp':'clonp','agac':'clonp','ata':'clonata','dolor':'clond'}[fr] if clon else {'i0':'','i1':'','parp':'parp','agac':'parp','ata':'ata','dolor':'dolor'}[fr]
    for q in d.get('es',[]):espalda(c,d,tuple(q.split(':')) if ':' in q else q,y0)
    for q in d['at']:atras(c,d,q,y0)
    cuerpo(c,d)
    c.ini();c.E(CX,CY+y0,RX,RY,d['sk']);c.fin()
    frente(c,d,y0);cara(c,d,y0,e)
    if d.get('trz'):trenzas(c,d,y0)
    if d.get('trl'):trenzas(c,d,y0,(-1,))
    if d.get('trl2'):trenzas(c,d,y0,(1,))
    for g in d.get('go',[]):gorro(c,d,g,y0)
    for q in d.get('ar',[]):
        if isinstance(q,str) and ':' in q:q=(q.split(':')[0],int(q.split(':')[1]))
        n=q if isinstance(q,str) else q[0]
        if n=='sol_':
            for i,(x,y) in enumerate(((-15,-12),(14,-12),(15,2))):c.ini();c.E(CX+x,BY+y,1.4,1.4,'Y');c.fin()
        elif n=='espadaiz':c.ini();x,y=CX-9,BY+4+(-3 if at else 0);c.L(x,y,x,y+(8 if not at else -10),'#e8eef6');c.L(x-1,y,x-1,y+(8 if not at else -10),'#a8b4c8');c.fin();c.ini();c.R(x-2,y-1,4,1,'Y');c.fin()
        else:arma(c,d,q,at)
    a=c.a
    if not clon:return a
    d3=a[...,:3].astype(float);m=a[...,3]>0;l=d3.mean(-1,keepdims=True);n=(d3*.42+l*.16)*np.array([.86,.6,1.2])+np.array([24,6,44]);o=a.copy();o[...,:3][m]=np.clip(n,0,255)[m].astype(np.uint8)
    # la cara que brilla no se oscurece
    c2=L();cara(c2,d,y0,e);f=c2.a[...,3]>0;vis=f&(np.abs(a[...,:3].astype(int)-c2.a[...,:3].astype(int)).sum(-1)==0);o[vis]=c2.a[vis]
    # filo morado claro por fuera para que se vean en fondos oscuros
    M=o[...,3]>0;r=np.zeros_like(M);r[1:]|=M[:-1];r[:-1]|=M[1:];r[:,1:]|=M[:,:-1];r[:,:-1]|=M[:,1:];r&=~M;o[r]=(168,104,240,255);return o
if __name__=='__main__':
    ids=[k for k in R if k in H];print('faltan',[k for k in R if k not in H],len(ids))
    C=11;z=3;CW,CH=52*z,52*z;W=C*CW
    for cl in(0,1):
        o=Image.new('RGB',(W,((len(ids)+C-1)//C)*CH),(104,110,136));dr=ImageDraw.Draw(o)
        for i,k in enumerate(ids):
            im=Image.fromarray(pinta(k,'i0',bool(cl))).resize((CW,CH),Image.NEAREST);o.paste(im,(i%C*CW,i//C*CH),im);dr.text((i%C*CW+3,i//C*CH+2),R[k]['n'] if R[k]['n'].isascii() else k,fill=(255,233,150))
        o.save(f'todas{cl}.png');print(o.size)
