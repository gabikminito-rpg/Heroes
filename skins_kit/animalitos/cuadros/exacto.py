"""exacto.py [ids] : la hoja guardada debe ser igual a lo que pinta motor2 (2 cuadros por hoja). Una heroina por proceso si falta memoria."""
import sys,json,os,numpy as np
from PIL import Image
from rutas import SAL
from motor2 import viste
def rec(a):
    a=a.copy();a[a[...,3]<10]=0;m=a[...,3]>0
    if not m.any():return a[:0,:0]
    y=np.nonzero(m.any(1))[0];x=np.nonzero(m.any(0))[0];a=a[y[0]:y[-1]+1,x[0]:x[-1]+1];a[a[...,3]==0]=0;return a
n=mal=0
for i in sys.argv[1].split(','):
    for k in 'IASUB':
        f=f'{SAL}{i}_{k}.json'
        if not os.path.exists(f):continue
        d=json.load(open(f));H=np.array(Image.open(SAL+d['f']).convert('RGBA'));w,h,c=d['w'],d['h'],d['c']
        for j in {d['n']//3,2*d['n']//3}:
            a=rec(viste(i,k,j));b=rec(H[j//c*h:j//c*h+h,j%c*w:j%c*w+w]);n+=1
            if a.shape!=b.shape or np.abs(a.astype(int)-b).max(initial=0)>0:mal+=1;print('dif',i,k,j,a.shape,b.shape)
print(sys.argv[1],'cuadros',n,'distintos',mal)
