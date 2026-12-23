"""Hojas de las mini: a/mini_l.webp (heroinas) y a/mini_o.webp (clones). Celda 52x52, piso en y=45, 6 cuadros por heroina: reposo, respira, parpadeo, agachada, ataque, dolor"""
import json
from hacer import *
ids=list(R);C=24;w=52;H_=(len(ids)*6+C-1)//C*w;top=[]
for cl,n in((0,'l'),(1,'o')):
    o=Image.new('RGBA',(C*w,H_))
    for i,k in enumerate(ids):
        for j,f in enumerate(FR):
            a=pinta(k,f,bool(cl));q=i*6+j;o.paste(Image.fromarray(a),(q%C*w,q//C*w))
            if not cl and j==0:top.append(int(np.nonzero(a[...,3].any(1))[0][0]))
    o.save(f'/home/claude/heroes/a/mini_{n}.webp',lossless=True,quality=100,method=6);print(o.size)
json.dump([ids,top],open('/tmp/g/mini/idx.json','w'))
