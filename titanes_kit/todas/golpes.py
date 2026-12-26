# hoja con el cuadro del golpe de los 3 ataques de cada titan: golpes.py id,id salida
import sys
from multiprocessing import Pool
from g_sr import *
import mov
from datos import D
from PIL import ImageDraw
LZG=(680,470,260,310)
def f(a):
    id,st,t=a; U,S,X,Y=mov.sec(st); i=corta(titan(id,lz=LZG,**U[S[t]])).transpose(0); b=i.getbbox(); return i.crop((b[0],b[1],b[2],b[3]))
if __name__=='__main__':
    L=sys.argv[1].split(','); J=[]
    for id in L:
        for st in D[id]['an']:
            h=mov.E[st]['h']; J+= [(id,st,h[0]-3),(id,st,h[-1])]
    with Pool(4) as p: I=p.map(f,J)
    cols=6; W=max(i.width for i in I); Hh=max(i.height for i in I); per=2; o=Image.new('RGB',((W*cols+10)*per,Hh*(-(-len(L)//per))),(70,78,104)); d=ImageDraw.Draw(o)
    for k,i in enumerate(I): n,c=k//6,k%6; x=(n%per)*(W*cols+10)+c*W; y=n//per*Hh; o.paste(i,(x+(W-i.width)//2,y+Hh-i.height),i); d.text((x+3,y+3),f'{J[k][0]} {J[k][1]}',fill=(255,255,255))
    o.save(sys.argv[2]); print(o.size)
