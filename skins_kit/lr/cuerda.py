"""la cuerda de pintura de Lienza en colores neon: amarillo/naranja -> verde, rosa y celeste mas encendidos"""
import numpy as np,colorsys
from PIL import Image
im=Image.open('/home/claude/heroes/a/lienza_rope.webp').convert('RGBA');w=220;F=[im.crop((i*w,0,i*w+w,261)) for i in range(14)];F[13]=F[12];o=Image.new('RGBA',im.size)
import matplotlib.colors as mc
def ramp(L,C,lo,hi):
    C=np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in C.split()],float);k=np.clip((L-lo)/(hi-lo),0,.999)*len(C);return C[k.astype(int)]
for i,f in enumerate(F):
    a=np.array(f).astype(float);h=mc.rgb_to_hsv(a[...,:3]/255);H,S,V=h[...,0]*360,h[...,1],h[...,2];L=a[...,0]*.3+a[...,1]*.59+a[...,2]*.11;on=a[...,3]>8;sk=on&(S<.42)&(H<45)&(V>.75);b=a.copy()
    y=on&(S>.38)&(V>.42)&(H>=14)&(H<75);p=on&(S>.34)&(V>.38)&((H>=290)|(H<14));c=on&(S>.25)&(V>.38)&(H>=150)&(H<235)
    for m,C,lo,hi in((y,'3c9a18 7be02a 9cff3a dcff9a',110,225),(p,'8c1468 e0309a ff4cb0 ffb0dc',70,190),(c,'0c7ca4 1cc4dc 48ecec c4ffff',90,215)):b[m,:3]=ramp(L,C,lo,hi)[m]
    if i<11:   # la mano piel del principio se queda; nada mas
        pass
    o.paste(Image.fromarray(b.astype(np.uint8),'RGBA'),(i*w,0))
o.save('/tmp/sk/out/lienza_neon_rope.webp',quality=90,method=6,alpha_quality=100)
q=Image.new('RGB',(w*7,522),(96,104,126))
for i in range(14):t=o.crop((i*w,0,i*w+w,261));q.paste(t,(i%7*w,i//7*261),t)
q.save('/tmp/sk/q2.png')
