import numpy as np
from PIL import Image,ImageDraw
import os
AQ=os.path.dirname(os.path.abspath(__file__));D=os.path.join(AQ,'..','..','a','');TMP=os.environ.get('TMP_LN','/tmp/ln/');os.makedirs(TMP,exist_ok=True)
H=dict(i=('nl_lana_i',222,188,31),a=('nl_lana_a',222,188,68),s=('nl_lana_s2',362,324,66),u=('nl_lana_u2',283,233,72))
_c={}
def fr(k,i):
    n,w,h,N=H[k]
    if k not in _c:_c[k]=Image.open(D+n+'.webp').convert('RGBA')
    im=_c[k];c=im.width//w;return np.array(im.crop((i%c*w,i//c*h,i%c*w+w,i//c*h+h)))
def hoja(k,L,z=1,C=6,fn=None,out=TMP+'o.png',crop=None,bg=(96,104,126)):
    n,w,h,N=H[k];x0,y0,x1,y1=crop or (0,0,w,h);W,Hh=(x1-x0)*z,(y1-y0)*z;o=Image.new('RGB',(W*C,Hh*-(-len(L)//C)),bg);d=ImageDraw.Draw(o)
    for j,i in enumerate(L):
        q=Image.fromarray((fn or fr)(k,i)).crop((x0,y0,x1,y1)).resize((W,Hh),0);o.paste(q,(j%C*W,j//C*Hh),q);d.text((j%C*W+4,j//C*Hh+2),f'{k}{i}',fill=(255,255,0))
    o.save(out);print(o.size)
