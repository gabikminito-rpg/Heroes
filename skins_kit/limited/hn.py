"""python3 hn.py astra navi A 'range(0,65,2)' 1 8 [crop]  -> /tmp/sk/v_A.png"""
import sys,importlib
from vt import *
from concurrent.futures import ProcessPoolExecutor
def u(t):m,id,k,j=t;return getattr(importlib.import_module(m),'mary_s' if (id,k)==('mary','S') else id)(k,j)
if __name__=='__main__':
    id,m,k=sys.argv[1:4];L=list(eval(sys.argv[4]));z=float(sys.argv[5]);C=int(sys.argv[6])
    with ProcessPoolExecutor(2) as ex:I=[Image.fromarray(a) for a in ex.map(u,[(m,id,k,j) for j in L],chunksize=3)]
    w,h=I[0].size;cr=eval(sys.argv[7]) if len(sys.argv)>7 else (0,0,w,h);print('cuadro',(w,h));w,h=int((cr[2]-cr[0])*z),int((cr[3]-cr[1])*z);O=Image.new('RGB',(w*C,h*-(-len(I)//C)),(92,110,150));d=ImageDraw.Draw(O)
    for n,im in enumerate(I):q=im.crop(cr).resize((w,h),0);O.paste(q,(n%C*w,n//C*h),q);d.rectangle((n%C*w,n//C*h,n%C*w+w-1,n//C*h+h-1),outline=(120,140,190));d.text((n%C*w+4,n//C*h+2),f'{k}{L[n]}',fill=(255,255,0))
    O.save(f'/tmp/sk/v_{k}.png');print(O.size)
