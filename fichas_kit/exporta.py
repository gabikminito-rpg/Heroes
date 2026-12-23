"""python3 exporta.py [ids]  -> a/fh_<id>.webp (escena 180x280) y a/fm_<id>.webp (tira con lo que cambia en cada cuadro)
y mov.json {id:[cuadros,y0,alto]}. Mary y Rider no se tocan."""
import os,sys,json,ver,numpy as np
from PIL import Image
from fk import _U
# heroinas con el dibujo mas bajito: su ficha es mas corta, asi que la escena se sube estos pixeles
SUBE={'centella':13,'lana':13,'lienza':13,'mariposa':19,'tomo':19,'pixie':9}
NF={'confeti':32,'girasol':32,'lana_luna':48,'garra_magma':24,'brisa_cielo':24,'astra_sol':32,'ovillo_truco':24,'brigid_rosa':24,'mary_eclipse':32,'astra_navi':24,'mary_navi':32,'lana_navi':48,'brisa_navi':48,'garra_navi':24,'ovillo_navi':24,'brigid_navi':32}   # cuadros del bucle (8 por segundo); los demas 16
def arma(i,g,u=0.):
    _U.u=u;f=g();n=SUBE.get(i,0);_U.u=0.
    if n:f.a=np.concatenate([f.a[n:],f.a[-n:][::-1]])
    return f
def tira(i,g):
    n=NF.get(i,16);b=arma(i,g).a;L=[]
    for k in range(n):
        a=arma(i,g,k/n).a;m=(a!=b).any(2);m[110:,9:171]=False;m[226:]=False;L.append((a,m))   # abajo solo asoman las orillas
    u=np.any([m for _,m in L],0)
    if not u.any():return b,None,None
    ys=np.where(u.any(1))[0];y0,y1=ys[0],ys[-1]+1;o=np.zeros((n*(y1-y0),180,4),np.uint8)
    for k,(a,m) in enumerate(L):q=o[k*(y1-y0):(k+1)*(y1-y0)];s=m[y0:y1];q[s,:3]=a[y0:y1][s];q[s,3]=255
    return b,o,[n,int(y0),int(y1-y0)]
if __name__=='__main__':
    S=ver.todas();ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(S);J=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mov.json');M=json.load(open(J)) if os.path.exists(J) else {};t=0
    for i in ids:
        b,o,m=tira(i,S[i]);n=f'{ver.R}/a/fh_{i}.webp';Image.fromarray(b).save(n,lossless=True,quality=100,method=6);z=os.path.getsize(n)
        if m:q=f'{ver.R}/a/fm_{i}.webp';Image.fromarray(o,'RGBA').save(q,lossless=True,quality=90,method=5);k=os.path.getsize(q);M[i]=m;z+=k;print(i,m,k//1024,'KB',int((o[...,3]>0).sum()/m[0]),'px/cuadro')
        else:M.pop(i,None);print(i,'SIN MOVIMIENTO')
        t+=z
        json.dump(M,open(J,'w'),separators=(',',':'))   # se guarda en cada una: si algo falla a medias no se pierden las anteriores
    json.dump(M,open(J,'w'),separators=(',',':'));print('total',t//1024,'KB')
