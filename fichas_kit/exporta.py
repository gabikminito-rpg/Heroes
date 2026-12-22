"""python3 exporta.py  -> a/fh_<heroina>.webp (180x280, sin perdida). Mary y Rider no se tocan."""
import os,ver,numpy as np
# heroinas con el dibujo mas bajito: su ficha es mas corta, asi que la escena se sube estos pixeles
SUBE={'centella':13,'lana':13,'lienza':13,'mariposa':19,'tomo':19,'pixie':9}
def arma(i,g):
    f=g();n=SUBE.get(i,0)
    if n:f.a=np.concatenate([f.a[n:],f.a[-n:][::-1]])
    return f
if __name__=='__main__':
    t=0
    for i,g in ver.todas().items():n=f'{ver.R}/a/fh_{i}.webp';arma(i,g).guarda(n);t+=os.path.getsize(n)
    print(len(ver.todas()),'fondos',t//1024,'KB')
