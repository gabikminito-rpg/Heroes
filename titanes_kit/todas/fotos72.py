# hoja de muestra: fotos72.py id,id salida cols
import sys
from multiprocessing import Pool
from g_sr import *
from PIL import ImageDraw,ImageFont
def f(k): return k,foto(k,1)
if __name__=='__main__':
    L=sys.argv[1].split(','); 
    with Pool(4) as p: D=dict(p.map(f,L))
    cols=int(sys.argv[3]); W=max(i.width for i in D.values())+6; Hh=max(i.height for i in D.values())+20; n=-(-len(L)//cols); o=Image.new('RGB',(W*cols,Hh*n),(70,78,104)); d=ImageDraw.Draw(o)
    for k,id in enumerate(L): i=D[id]; x,y=k%cols*W,k//cols*Hh; o.paste(i,(x+(W-i.width)//2,y+Hh-i.height-4)); d.text((x+4,y+2),id,fill=(255,255,255))
    o.save(sys.argv[2]); print(o.size)
