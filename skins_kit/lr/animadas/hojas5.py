import numpy as np,sys
from PIL import Image,ImageDraw
from base5 import *
for h in sys.argv[1:]:
    T=[]
    for k in 'iasu':
        m=np.load(f'/tmp/s5/out/{h}_{k}.npz')['arr_0'];n=len(m);N=16;w=125;H,W_=m.shape[1:3];b=np.zeros((H,W_),bool)
        for a in m:b|=a[...,3]>60
        ys,xs=np.where(b);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;hh=int(w*(y1-y0)/(x1-x0));hh=min(hh,170);S=Image.new('RGB',(w*N,(hh+2)*(2 if k!='i' else 1)),(96,104,126));d=ImageDraw.Draw(S);R=N*(2 if k!='i' else 1)
        for q in range(R):
            i=round(q*(n-1)/(R-1));z=Image.fromarray(m[i][y0:y1,x0:x1]);z.thumbnail((w,hh));S.paste(z,(q%N*w,q//N*(hh+2)),z);d.text((q%N*w+2,q//N*(hh+2)),f'{k}{i}',fill=(255,255,0))
        T.append(S)
    o=Image.new('RGB',(T[0].width,sum(i.height for i in T)));y=0
    for i in T:o.paste(i,(0,y));y+=i.height
    o.save(f'/tmp/s5/h_{h}.png');print(h,o.size)
