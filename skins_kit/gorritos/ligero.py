"""ligero.py [ids] : copia de sal/ a sal_l/ con paleta de 256 colores (libimagequant, sin tramado). Pesa la mitad y no se nota."""
import sys,os,glob,io,shutil,numpy as np,imagequant
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'
def uno(p):
    s=D+'sal_l/'+os.path.basename(p)
    if os.path.exists(s) and os.path.getmtime(s)>os.path.getmtime(p): return
    A=np.array(Image.open(p).convert('RGBA'));A[A[...,3]==0]=0
    imagequant.quantize_pil_image(Image.fromarray(A),dithering_level=0,max_colors=256).convert('RGBA').save(s,'WEBP',lossless=True,quality=80,method=4)
if __name__=='__main__':
    os.makedirs(D+'sal_l',exist_ok=True);L=[p for p in sorted(glob.glob(D+'sal/ga_*.webp')) if len(sys.argv)<2 or p.split('ga_')[-1].rsplit('_',1)[0] in sys.argv[1:]]
    with ProcessPoolExecutor(2,max_tasks_per_child=4) as e: list(e.map(uno,L))
    for p in glob.glob(D+'sal/*.json'): shutil.copy(p,D+'sal_l/')
    print('LISTO',sum(os.path.getsize(x) for x in glob.glob(D+'sal_l/*.webp'))//1048576,'MB')
