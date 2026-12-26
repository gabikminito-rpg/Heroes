"""Aligera un webp con perdida limpiando SOLO la transparencia: el dibujo (trozo VP8) queda identico bit por bit.
casi solido -> solido, casi invisible -> invisible, y el resto a pasos de 17 (16 niveles)"""
import io,struct,sys,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
def trozos(b):
    o=12;r=[]
    while o+8<=len(b):
        n=b[o:o+4];l=struct.unpack('<I',b[o+4:o+8])[0];r.append((n,b[o+8:o+8+l]));o+=8+l+(l&1)
    return r
def limpia(a,alto=236,bajo=12,paso=17):
    r=(np.round(a.astype(np.float32)/paso)*paso).astype(np.uint8);r[a>=alto]=255;r[a<=bajo]=0;return r
def aligera(b,**k):
    T=trozos(b);N=[n for n,_ in T]
    if b'ANMF' in N or b'ALPH' not in N or b'VP8 ' not in N: return b
    a=np.array(Image.open(io.BytesIO(b)).convert('RGBA'))[...,3];z=limpia(a,**k);im=np.zeros(z.shape+(4,),np.uint8);im[...,3]=z
    best=None
    for m in(6,):
        o=io.BytesIO();Image.fromarray(im).save(o,'WEBP',quality=10,alpha_quality=100,method=m);q=[d for n,d in trozos(o.getvalue()) if n==b'ALPH']
        if q and(best is None or len(q[0])<len(best)):best=q[0]
    if best is None: return b
    c=b''.join(n+struct.pack('<I',len(d))+d+(b'\0'if len(d)&1 else b'')for n,d in[(n,best if n==b'ALPH'else d)for n,d in T])
    c=b'RIFF'+struct.pack('<I',4+len(c))+b'WEBP'+c;return c if len(c)<len(b) else b
