"""exporta los fondos 41 a 60 a ../../a/ y bgn.json"""
import json,os
from PIL import Image
import numpy as np
import g41,g47,g53
SAL=os.environ.get('SAL','../../a/')
R=[]
for n in range(41,61):
    m=g41 if n<47 else g47 if n<53 else g53;f=getattr(m,f'f{n}')();f.guarda(f'{SAL}bgc_{n}.webp');a=f.a
    h=lambda c:'#%02x%02x%02x'%tuple(int(v) for v in c);gr=np.median(a[330:].reshape(-1,3),0);R.append({'f':f'a/bgc_{n}.webp','c1':h(np.median(a[0],0)),'c2':h(np.median(a[150],0)),'gr':h(gr),'fog':','.join(str(int(v)) for v in gr),'px':1});print(n,R[-1]['gr'],round(float((a[172:]@[.299,.587,.114]).mean())))
json.dump(R,open('bgn.json','w'))
