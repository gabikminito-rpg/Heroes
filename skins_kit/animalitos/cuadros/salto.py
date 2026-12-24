"""salto.py [ids]: cuadros que brincan (parpadeo): cambio contra el vecino mucho mayor en la skin que en el dibujo original"""
import sys,json
from cuenta import *
from limpia import CAM
def dif(a,b):
    m=(a[...,3]>120)|(b[...,3]>120);d=np.abs(a[...,:3].astype(np.int16)-b[...,:3]).max(-1)>40;return int(((d|((a[...,3]>120)!=(b[...,3]>120)))&m).sum())
for i in (sys.argv[1].split(',') if len(sys.argv)>1 else D):
    r=[]
    for k in KS(i):
        O=hoja(i,k);d=json.load(open(f'{SAL}{i}_{k}.json'));N=cuad(np.array(Image.open(SAL+d['f']).convert('RGBA')),d['w'],d['h'],d['c'],d['n'])
        n=np.array([dif(N[j],N[j+1]) for j in range(d['n']-1)],float);o=np.array([dif(O[j],O[j+1]) for j in range(d['n']-1)],float)
        # cuadro suelto: distinto a los dos vecinos, y los vecinos parecidos entre si
        for j in range(1,d['n']-1):
            e=dif(N[j-1],N[j+1]);eo=dif(O[j-1],O[j+1]);x=min(n[j-1],n[j])-e;y=min(o[j-1],o[j])-eo
            if x>900 and x>2.2*max(300,y):r.append((int(x),f'{k}{j}'))
    print(i,' '.join(f'{b}:{a}' for a,b in sorted(r,reverse=True)[:14]),flush=True)
