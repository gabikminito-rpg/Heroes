import json,numpy as np
from PIL import Image,ImageDraw
D='/home/claude/heroes/a/'
# hoja, ancho, alto, columnas, cuadros
H={'atena':dict(i=('72c209c8c3',177,216,36,36),a=('ed426a837b',177,216,30,30),b=('4fe5fdb54a',173,197,6,36)),
 'lubu':dict(i=('92d28c5c28',177,248,36,36),a=('2eb7c85856',177,248,24,24),b=('f4001b3a0c',177,262,6,36)),
 'kagura':dict(i=('c37766df1a',386,237,36,36),a=('6b6e51a350',386,237,31,31),b=('560bc0a70e',169,233,6,36)),
 'lienza':dict(i=('lienza_i',325,244,32,32),a=('lienza_a',325,244,33,65),s=('lienza_s2',470,261,18,33),u=('lienza_u',284,256,36,36))}
_c={}
def cu(id,k,i):
    n,w,h,c,N=H[id][k]
    if n not in _c:_c[n]=Image.open(D+n+'.webp').convert('RGBA')
    return _c[n].crop((i%c*w,i//c*h,i%c*w+w,i//c*h+h))
def tira(id,k,L=None,z=1,C=9,fn=None,out=None,crop=None,bg=(96,104,126)):
    n,w,h,c,N=H[id][k];L=L or range(N);L=list(L);x0,y0,x1,y1=crop or (0,0,w,h);W,Hh=(x1-x0)*z,(y1-y0)*z;o=Image.new('RGB',(W*C,Hh*-(-len(L)//C)),bg);d=ImageDraw.Draw(o)
    for j,i in enumerate(L):q=(fn or cu)(id,k,i).crop((x0,y0,x1,y1)).resize((W,Hh),0);o.paste(q,(j%C*W,j//C*Hh),q);d.text((j%C*W+3,j//C*Hh+2),f'{k}{i}',fill=(255,255,0))
    if out:o.save(out)
    return o
if __name__=='__main__':
    import sys
    for id in sys.argv[1].split(','):
        I=[tira(id,k,z=1,C=9 if id not in('kagura','lienza') or k=='b' else 6) for k in H[id]];o=Image.new('RGB',(max(i.width for i in I),sum(i.height for i in I)));y=0
        for i in I:o.paste(i,(0,y));y+=i.height
        o.save(f'/tmp/sk/t_{id}.png');print(id,o.size)
