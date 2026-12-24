"""hoja_fx.py ids... : muestra de los efectos de cada animalito (basico, habilidad, ultimate) sacados de a/ (o de la carpeta FXD) en fotos/fx_<n>.png"""
import re,sys,os,json
from PIL import Image,ImageDraw
import numpy as np
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/';FXD=os.environ.get('FXD',R+'a/');OUT=R+'skins_kit/animalitos/cuadros/fotos/'
t=open(R+'index.html').read();M={}
for m in re.finditer(r'\["(px_[a-z]+_animal_\w+)",(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)\]',t):M[m[1]]=(int(m[2]),int(m[3]),int(m[6]),int(m[7]))
def med(n):
    if n in M:return M[n]
    if n=='px_lienza_animal_a':return 288,288,44,10
    if n=='px_tama_animal_a':return 240,240,12,8
    return 264,176,26,9
def cuadros(n,k):
    w,h,fn,c=med(n);im=Image.open(FXD+n+'.webp').convert('RGBA');F=[im.crop((j%c*w,j//c*h,j%c*w+w,j//c*h+h)) for j in range(fn) if j//c*h+h<=im.height]
    v=[np.array(f)[...,3].astype(bool).sum() for f in F];o=[j for j in range(len(F)) if v[j]>60];return [(j,F[j]) for j in ([o[int((q+.6)*len(o)/k)] for q in range(k)] if o else [])]
if __name__=='__main__':
    ids=sys.argv[1].split(',');por=int(sys.argv[2]) if len(sys.argv)>2 else 7
    for g in range(0,len(ids),por):
        rows=[]
        for i in ids[g:g+por]:
            L=[]
            for n,k in ((f'px_{i}_animal_a',2),(f'px_{i}_animal_s',2),(f'px_{i}_animal_u',5)):
                if os.path.exists(FXD+n+'.webp'):L+=[(f'{i} {n[-1]}{j}',f) for j,f in cuadros(n,k)]
                elif os.path.exists(FXD+n+'1.webp'):L+=[(f'{i} {n[-1]}1 {j}',f) for j,f in cuadros(n+'1',k)]
            rows.append(L)
        W=max(sum(f.width+4 for _,f in L) for L in rows);H=sum(max(f.height for _,f in L)+4 for L in rows);o=Image.new('RGB',(W,H),(74,92,104));d=ImageDraw.Draw(o);y=0
        for L in rows:
            x=0
            for t_,f in L:o.paste(f,(x,y),f);d.text((x+2,y+2),t_,fill='yellow');x+=f.width+4
            y+=max(f.height for _,f in L)+4
        o.save(f'{OUT}fx_{g//por}.png');print(o.size)
