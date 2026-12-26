"""mini de Hilde para la Cruzada: 6 cuadros de 52x52 en el lugar vacio 33 de las hojas mini (hoja nueva con huella en el nombre)"""
import numpy as np,json,os
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
J=json.load(open(R+'fx_kit/hilde.json'))
def cu(k,n):a=J[k];im=Image.open(R+a['src']).convert('RGBA');x,y=n%a['c']*a['fw'],n//a['c']*a['fh'];return im.crop((x,y,x+a['fw'],y+a['fh'])),a['ax'],a['ay']
def cel(k,n,z=.19,dx=0,sq=1,ojos=1):
    im,ax,ay=cu(k,n);w,h=round(im.width*z),round(im.height*z*sq);q=np.array(im.resize((w,h),Image.LANCZOS)).astype(int);o=np.zeros((52,52,4),np.uint8);X,Y=round(26-ax*z+dx),round(45-ay*z*sq)
    for y in range(h):
        for x in range(w):
            r,g,b,a=q[y,x];u,v=X+x,Y+y
            if a<120 or not(0<=u<52 and 0<=v<52):continue
            L=max(r,g,b);o[v,u]=(*((246,236,255) if L>150 and ojos else (74,40,140) if b>62 and b>r+20 else (14,9,24)),255)
    A=o[...,3]>0;P=np.zeros_like(A)
    for s,ax_ in((1,0),(-1,0),(1,1),(-1,1)):P|=np.roll(A,s,ax_)
    o[P&~A]=(122,72,214,255);return o
def ojos(o,on):
    B=(o[...,:3].min(2)>180)&(o[...,3]>0);o[B]=(14,9,24,255)
    if on:
        for x in(24,29):o[25:29,x:x+2]=(255,255,255,255)
    return o
C=[ojos(cel('I',0),1),ojos(cel('I',0,sq=.97),1),ojos(cel('I',0),0),ojos(cel('I',0,sq=.88),1),cel('A',21,dx=-3),ojos(cel('I',0,dx=-2,sq=.94),0)]
def hojas():
    for v in('l','o'):
        f=R+f'a/mini_{v}.webp';im=Image.open(f).convert('RGBA')
        for i,c in enumerate(C):n=33*6+i;im.paste(Image.fromarray(c),(n%24*52,n//24*52))
        yield v,im
if __name__=='__main__':
    o=Image.new('RGBA',(52*6*4,208),(120,140,120,255))
    for i,c in enumerate(C):q=Image.fromarray(c).resize((208,208),0);o.paste(q,(i*208,0),q)
    o.save('/tmp/hi/mini.png')
