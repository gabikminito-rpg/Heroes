"""exporta la skin a ../../a/ (ln_luna_*.webp y px_lana_luna_*.webp) y las medidas a skin.json"""
import json,os
from concurrent.futures import ProcessPoolExecutor
from anim import *
import fx
SAL='../../a/'
def hoja(F,cols):w,h=F[0].size;S_=Image.new('RGBA',(w*cols,h*-(-len(F)//cols)));[S_.paste(q,(i%cols*w,i//cols*h)) for i,q in enumerate(F)];return S_
def una(t):
    if t[0]=='fig':
        k=t[1];F=[A[k](f) for f in range(N[k])];B_=[f.getbbox() for f in (F if k in 'su' else [A[q](f) for q in 'ia' for f in range(N[q])])]   # reposo y ataque comparten medidas
        c=(max(0,min(b[0] for b in B_)-1),max(0,min(b[1] for b in B_)-1),min(BW,max(b[2] for b in B_)+1),min(BH,max(b[3] for b in B_)+1));w,h=(c[2]-c[0])*2,(c[3]-c[1])*2;co=N[k] if k=='i' else 10
        S_=hoja([f.crop(c).resize((w,h),0) for f in F],co);p=f'ln_luna_{k}.webp';S_.save(SAL+p,lossless=True,method=6);return k,dict(fw=w,fh=h,ax=(CX-c[0])*2+16,ay=(G2+1-c[1])*2,n=N[k],co=co),os.path.getsize(SAL+p),S_.size
    k=t[1];fn,n=fx.F[k];F=[fn(f) for f in range(n)];z=2 if k=='a' else 1;w,h=F[0].size;S_=hoja([f.resize((w*z,h*z),0) for f in F],9 if k=='a' else 10);p=f'px_lana_luna_{k}.webp';S_.save(SAL+p,lossless=True,method=6);return 'fx_'+k,{},os.path.getsize(SAL+p),S_.size
if __name__=='__main__':
    im=idle(0);l=im.crop((40,98,108,166)).resize((136,136),0);l.save(SAL+'ln_luna_p.webp',lossless=True)
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(una,[('fig',k) for k in 'iasu']+[('fx',k) for k in 'asu']))
    J={k:d for k,d,_,_ in R};[print(k,d,b//1024,'KB',z) for k,d,b,z in R];i,a,s_,u=(J[k] for k in 'iasu')
    E=dict(n='Dulces sueños',nm=['Luna creciente','Canción de cuna','Contar ovejas'],ds=['Gira su cayado y lanza una luna que estalla en nubes y estrellas al enemigo más cercano.','Canción de cuna: se mece en la luna y una lunita con gorro arrulla a cada aliada. Cura 30% de la vida del escuadrón.','Cuenta una, dos y tres ovejas, y a la tercera cae la luna: 3 golpes de 120% a todos y cura 20% de la vida del escuadrón. Se carga con cada turno y se usa con su botón.'],px=1,lk=30,pj='px_lana_luna_a',P='a/ln_luna_p.webp',I='a/ln_luna_i.webp',A='a/ln_luna_a.webp',S='a/ln_luna_s.webp',U='a/ln_luna_u.webp',fw=a['fw'],fh=a['fh'],ax=a['ax'],ay=a['ay'],bxI=1,ni=40,fpsI=20,na=57,fpsA=20,cA=10,fireT=1.27,dur=2.83,ns=55,fpsS=20,cS=10,sfw=s_['fw'],sfh=s_['fh'],sax=s_['ax'],say=s_['ay'],skFireT=1.3,skDur=2.75,nu=60,fpsU=20,cU=10,ufw=u['fw'],ufh=u['fh'],uax=u['ax'],uay=u['ay'],uFireT=1.45,uDur=3.0)
    assert i['fw']==a['fw'] and i['ax']==a['ax'];json.dump(E,open('skin.json','w'),ensure_ascii=False)
