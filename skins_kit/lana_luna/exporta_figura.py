"""exporta las hojas de la figura: ../../a/ln_luna_*.webp"""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from viste import *
from concurrent.futures import ProcessPoolExecutor
SAL=D
CO=dict(i=31,a=17,s=22,u=24)
def uno(t):
    k,i=t;P=pickle.load(open(TMP+'P.pkl','rb'));return k,i,viste(k,i,P)
if __name__=='__main__':
    P=prep();pickle.dump(P,open(TMP+'P.pkl','wb'))
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(uno,[(k,i) for k in 'iasu' for i in range(H[k][3])],chunksize=20))
    J={}
    for k in 'iasu':
        F=[Image.fromarray(q[2]) for q in R if q[0]==k];w,h=F[0].size;c=CO[k];S=Image.new('RGBA',(w*c,h*-(-len(F)//c)));[S.paste(f,(j%c*w,j//c*h)) for j,f in enumerate(F)];p=SAL+f'ln_luna_{k}.webp';S.save(p,quality=90,method=6,alpha_quality=100,exact=False);J[k]=(w,h);print(k,S.size,os.path.getsize(p)//1024,'KB','| original',os.path.getsize(D+H[k][0]+'.webp')//1024)
        if k=='i':F[16].crop((48,0,184,136)).save(SAL+'ln_luna_p.webp',lossless=True)
    pickle.dump(R,open(TMP+'F.pkl','wb'))
