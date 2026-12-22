# el tajo de fuego original de Rider (30 cuadros: 0-19 nace chico y crece, 20-29 se rompe), pasado a pixel nitido
import numpy as np
from PIL import Image
FUE=[(150,18,24),(220,56,26),(243,122,38),(252,196,72),(255,248,166)]
CAR=[(112,8,26),(196,22,40),(240,66,50),(255,140,88),(255,236,196)]
CW,CH=463,259; _im=Image.open('/home/claude/gabikminito-rpg/heroes/a/f0aa05ad02.webp').convert('RGBA'); _F=[_im.crop((i%8*CW,i//8*CH,i%8*CW+CW,i//8*CH+CH)) for i in range(30)]; FX,FY=365,130   # punto que pega
def _lim(a):
    """quita el humo verdoso del borde y deja solo llama"""
    r,g,b=[a[...,k].astype(int) for k in range(3)]; al=a[...,3]; m=(al>110)&~((g>=r-6)&(r<150)); return m
_C={}
def cuadro(j,esc=1.0,giro=0,pal='FUE'):
    """devuelve (arreglo RGBA, ax, ay) con el frente del tajo en (ax,ay)"""
    k=(j,esc,giro,pal)
    if k in _C: return _C[k]
    f=_F[j]; a=np.array(f); m=_lim(a); L=(a[...,0].astype(float)*.35+a[...,1]*.65); 
    # nivel por color: rojo oscuro -> nucleo claro
    ref=np.array([64,110,164,205,250.]); lv=np.interp(L,ref,np.arange(5)); lv[~m]=0
    M=Image.fromarray((m*255).astype(np.uint8)); V=Image.fromarray((np.where(m,lv,0)*60).astype(np.uint8))
    w,h=max(1,round(CW*esc)),max(1,round(CH*esc)); M=M.resize((w,h),Image.BOX); V=V.resize((w,h),Image.BOX); ax,ay=FX*esc,FY*esc
    if giro:
        D=int(np.hypot(w,h))+4; o=Image.new('L',(D,D)); o2=Image.new('L',(D,D)); q=(int(D/2-ax*.86),int(D/2-ay)); o.paste(M,q); o2.paste(V,q); c=(ax+q[0],ay+q[1]); M=o.rotate(-giro,Image.BICUBIC,center=c); V=o2.rotate(-giro,Image.BICUBIC,center=c); ax,ay=c
    M=np.array(M).astype(float); V=np.array(V).astype(float); s=M>118; v=np.where(s,V/60/np.maximum(M/255,.2),0); n=np.clip(np.round(v),0,4).astype(int)
    b=s.copy(); b[1:-1,1:-1]=s[1:-1,1:-1]&s[:-2,1:-1]&s[2:,1:-1]&s[1:-1,:-2]&s[1:-1,2:]; n[s&~b]=0
    P=np.array(globals()[pal],np.uint8); o=np.zeros(s.shape+(4,),np.uint8); o[...,:3]=P[n]; o[...,3]=s*255; o[~s]=0; _C[k]=(o,ax,ay); return _C[k]
if __name__=='__main__':
    o=Image.new('RGB',(280*6,160*5),(70,64,86))
    for i in range(30): a,_,_=cuadro(i,.6); im=Image.fromarray(a); o.paste(im,(i%6*280,i//6*160),im)
    o.save('/tmp/v/tj2.png'); q=Image.new('RGB',(1200,560),(70,64,86))
    for n,j in enumerate((4,12,19,24)): im=Image.fromarray(cuadro(j,.6)[0]).resize((278*2,155*2),0).crop((100,0,540,280)); q.paste(im,(n%2*600,n//2*280),im)
    q.save('/tmp/v/tj3.png')
