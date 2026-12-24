# caja del cuerpo de cada jefe durante su entrada (desde poco antes del titulo) y en reposo, en px del juego desde su punto de apoyo
import json,numpy as np,os
from PIL import Image
from scipy.ndimage import label,binary_dilation
G=json.load(open('/tmp/t/dgs.json'));import re
t=open('/home/claude/heroes/index.html',encoding='utf8').read()
import subprocess
from twb import *
with sync_playwright() as p:
    b,pg,er,bad=abre(p);pg.goto('http://localhost:8766/_t.html');pg.wait_for_timeout(1000)
    X=pg.evaluate("()=>JSON.parse(__t.ev('JSON.stringify(Object.fromEntries(Object.entries(DGS).map(([k,g])=>[k,[g.X.tt,g.X.cin||g.X.dur.in,g.X.dur.in,g.zm,g.zy]])))'))");b.close()
out={}
def ext(A,m,i):
    w,h=m['fw'],m['fh'];c=A[i//m['cols']*h:(i//m['cols']+1)*h,i%m['cols']*w:(i%m['cols']+1)*w]
    L,n=label(binary_dilation(c,iterations=1))
    if not n:return None
    s=np.bincount(L.ravel());s[0]=0;c=(L==s.argmax())&c;col=np.where(c.sum(0)>max(2,h*.02))[0];row=np.where(c.sum(1)>2)[0]
    return ((m['ax']-col[0])*m['k'],(col[-1]+1-m['ax'])*m['k'],(m['fy']-row[0])*m['k'])
for k,g in G.items():
    if 'in' not in g['M'] or 'idle' not in g['M']:continue
    r={}
    for a in('in','idle'):
        m=g['M'][a];A=np.array(Image.open('/home/claude/heroes/a/'+(m.get('src') or g['p']+'_'+a)+'.webp').convert('RGBA'))[...,3]>120
        i0=int(X[k][0]/X[k][1]*m['n']) if a=='in' else 0
        v=[ext(A,m,i) for i in range(max(0,i0),m['n'])];v=np.array([q for q in v if q]);r[a]=[round(float(np.percentile(v[:,j],88))) for j in range(3)]
    out[k]=r;print(k,g['name'],r['in'],r['idle'],X[k])
json.dump(out,open('/tmp/t/cuerpo.json','w'))
