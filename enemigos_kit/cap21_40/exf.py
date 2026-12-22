import json
from PIL import Image
import numpy as np
import f21,f27,f31,f36
SAL='../../a/'
R=[]
for n in range(21,41):
    m=[f21,f27,f31,f36][0 if n<27 else 1 if n<31 else 2 if n<36 else 3];f=getattr(m,f'f{n}')();f.guarda(f'{SAL}bgc_{n}.webp');a=f.a
    h=lambda c:'#%02x%02x%02x'%tuple(int(v) for v in c);gr=np.median(a[330:].reshape(-1,3),0);R.append({'f':f'a/bgc_{n}.webp','c1':h(np.median(a[0],0)),'c2':h(np.median(a[150],0)),'gr':h(gr),'fog':','.join(str(int(v)) for v in gr),'px':1});print(n,R[-1],round(float((a[172:]@[.299,.587,.114]).mean())))
json.dump(R,open('bgn.json','w'))
o=Image.new('RGB',(10*200,2*356))
for i in range(20):o.paste(Image.open(f'{SAL}bgc_{i+21}.webp').convert('RGB').resize((198,352),Image.LANCZOS),(i%10*200,i//10*356))
o.save('/tmp/ref/fondos.png')
