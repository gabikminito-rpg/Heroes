"""python3 exporta_mary.py -> ../../a/ma_eclipse_{i,a,sk,p}.webp (reposo, ataque y la hoja de su pose de habilidad/ulti)"""
import os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import mary2,mary3
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','a','')
def u(t):k,j=t;return k,j,(mary3 if k=='S' else mary2).viste(k,j)
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(u,[(k,j) for k,n in(('I',36),('A',24),('S',36)) for j in range(n)],chunksize=6))
    for k,c,nm in(('I',36,'i'),('A',24,'a'),('S',6,'sk')):
        F=[Image.fromarray(q[2]) for q in R if q[0]==k];w,h=F[0].size;S=Image.new('RGBA',(w*c,h*-(-len(F)//c)))
        for j,f in enumerate(F):S.paste(f,(j%c*w,j//c*h))
        S.save(D+f'ma_eclipse_{nm}.webp',quality=90,method=5,alpha_quality=100)
        if k=='I':F[0].crop((14,0,148,134)).save(D+'ma_eclipse_p.webp',lossless=True)
