"""foto.py g|a : retratos (a/ga_<id>_p, a/aa_<id>_p) y laminas de la Sastreria (a/sas2_*.webp) con el amiguito"""
import sys,json,os
E=sys.argv[1]
if E=='g':from saca_g import *
else:from saca_a import *
from amigo import pega,halo,PETS,EXT
from PIL import Image
import re
A_=os.path.abspath(os.path.dirname(os.path.abspath(sys.argv[0]))+'/../../a')+'/' if os.path.isabs(sys.argv[0]) else None
A_=A_ or '/home/claude/heroes/a/'
def quieta(i):
    a,x,y,_=libre(i,'I',0);b=base(i);u=4 if E=='g' else CEL.get(i,5);a=a.copy();cx=x+b[0];t=y+b[1]
    if i=='mary':halo(a,cx,t,PETS[i][0].shape[0]*u-14)
    pega(a,i,cx,t+u*1.6,u,False);a[a[...,3]<10]=0;return a,cx,t+u*1.6-PETS[i][0].shape[0]*u,t
def uno(i):
    a,cx,top,t=quieta(i);top=top-(16 if i=='mary' else 0);im=Image.fromarray(a);y1=int(t+112);w=int(y1-top+4);x0=int(cx+2-w/2);p=np.array(im.crop((x0,y1-w,x0+w,y1)));p[p[...,3]<60]=0;Image.fromarray(p).save(A_+('ga_' if E=='g' else 'aa_')+i+'_p.webp',lossless=True)
    return i,np.array(im.crop(im.getbbox())),w
if __name__=='__main__':
    T=open(A_+'../fx_kit/telas.js',encoding='utf8').read();L=lambda n:re.search(n+r"=\[(.*?)\]",T)[1].replace("'",'').split(',')
    H=[('sas2_frutas','TELF'),('sas2_monstruos','TELM')] if E=='g' else [('sas2_animales','TELO')]
    for f,n in H:
        o=Image.new('RGBA',(1800,756));ids=L(n);assert len(ids)==27,(n,len(ids))
        with ProcessPoolExecutor(2) as ex:
            for q,(i,a,w) in enumerate(ex.map(uno,ids)):
                c=Image.fromarray(a);print(i,c.size,w) if c.width>200 or c.height>251 else 0
                if c.width>200:c=c.crop((c.width-200,0,c.width,c.height))
                z=Image.new('RGBA',(200,252));z.paste(c,((200-c.width)//2,251-c.height));o.paste(z,(q%9*200,q//9*252))
        o.save(A_+f+'.webp',lossless=True,quality=90,method=6);print(f)
