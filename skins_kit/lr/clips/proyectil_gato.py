"""El gatito de Camila: se recorta de su clip de ataque y reemplaza a la huellita en a/px_bigotes_a.webp (16 cuadros de vuelo + 10 de impacto)"""
import cv2,numpy as np,sys
from PIL import Image
from llave import *
import corta as C
S=180/368;v=C.lee(2079);G=[]
for i in(47,48):
    q=C.llave(v[i],True,.36);a=q[...,3];a[:,:856]=0;a[:350,:905]=0;a[:300]=0;a[:,:876][q[:,:876,:3].max(2)<70]=0
    n,L,E,_=cv2.connectedComponentsWithStats((a>120).astype(np.uint8),connectivity=8);j=1+int(np.argmax(E[1:,4]));a[cv2.dilate((L==j).astype(np.uint8),np.ones((3,3)))==0]=0
    x,y,w,h=E[j,:4];q=q[y-2:y+h+2,x-2:x+w+2].astype(np.float32);A=q[...,3:]/255;W,H=round(q.shape[1]*S),round(q.shape[0]*S)
    p=cv2.resize(np.dstack([q[...,:3]*A,q[...,3:]]),(W,H),interpolation=cv2.INTER_AREA);p[...,:3]/=np.maximum(p[...,3:]/255,1e-3);G.append(np.clip(p,0,255).astype(np.uint8));print(i,x,y,w,h,W,H)
f=sys.argv[1];o=Image.open(f).convert('RGBA')
for k in range(16):
    X,Y=k%9*264,k//9*176;c=o.crop((X,Y,X+264,Y+176));t=np.array(c);t[:,106:]=0;c=Image.fromarray(t)
    g=Image.fromarray(G[k//3%2]);dy=round(4*np.sin(k/16*4*np.pi));c.alpha_composite(g,(192-g.width,88-g.height//2+dy));o.paste(c,(X,Y))
o.save(f,quality=90,alpha_quality=95,method=6)
