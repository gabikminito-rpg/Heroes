"""flaco.py : adelgaza las hojas a/aa_* y a/ga_* (256 colores, sin tramado, mejor compresion). Correr despues de pon81.py"""
import sys,glob,os,io,numpy as np,imagequant
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))+'/../../a/'
def uno(p):
    a=np.array(Image.open(p).convert('RGBA'));a[a[...,3]==0]=0;im=Image.fromarray(a)
    if len(np.unique(a.reshape(-1,4)[::7].view(np.uint32)))>250:im=imagequant.quantize_pil_image(im,dithering_level=0,max_colors=256).convert('RGBA')
    b=io.BytesIO();im.save(b,'WEBP',lossless=True,quality=90,method=4)
    if len(b.getvalue())<os.path.getsize(p):open(p,'wb').write(b.getvalue())
if __name__=='__main__':
    L=sorted(p for g in(sys.argv[1:] or['aa_*','ga_*']) for p in glob.glob(R+g+'.webp') if not p.endswith('_p.webp'));n=sum(map(os.path.getsize,L))
    with ProcessPoolExecutor(2,max_tasks_per_child=6) as e:list(e.map(uno,L))
    print(n>>20,'->',sum(map(os.path.getsize,L))>>20,'MB')
