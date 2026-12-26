"""el amiguito sentado en la cabeza: donde va, como rebota y cuando brinca. Lo usan saca_g.py (gorritos) y saca_a.py (animalitos)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from math import sin,pi
from pets import PETS
EXT=100   # renglones de mas arriba, para que quepa el brinco
OJO=dict(pip=90,nori=90,kiko=93,yuzu=64,tama=70,mika=70,sora=117,rin=88,thordis=74,zenobia=86,cipria=94,apolonia=67,adama=85,susanoa=110,centella=71,atena=67,lubu=90,kagura=92,lienza=82,rider=105,astra=116,ovillo=91,brigid=102,mary=88,brisa=72,garra=90,lana=110)   # columna de la cara en el reposo recortado
TOP=dict(kagura=30,mary=32,kiko=9)
def techo(a,cx,exp=None,w=12):   # renglon donde empieza el pelo (o el sombrero) alrededor de cx
    al=a[...,3]>120;c=[int(np.argmax(al[(max(0,int(exp)-8) if exp is not None else 0):,x])+(max(0,int(exp)-8) if exp is not None else 0)) for x in range(int(cx)-w,int(cx)+w+1) if 0<=x<al.shape[1] and al[(max(0,int(exp)-8) if exp is not None else 0):,x].any()]
    return float(np.median(c)) if c else exp
def mov(k,j,n,fps,fire):
    """px que sube y si va aplastado. Reposo: rebote suave. Ataque y Habilidad: brinquito en el golpe. Ultimate: agarra vuelo y salta alto"""
    dur=n/fps;cy=max(1,round(dur/1.05));p=(j/n*cy)%1;y=4.5*sin(pi*p);sq=p<.1 or p>.9
    if k=='I':return y,sq
    y*=.6;t=j/fps;H=[(fire,18,.46)] if k in 'AbeEg' else [(fire,22,.5)] if k in 'Sv' else [(max(.3,fire-.62),9,.3),(fire+.06,36,.72)]
    for c,h,d in H:
        c=max(c,d/2+.12);u=(t-(c-d/2))/d
        if 0<=u<=1:return h*4*u*(1-u),False
        if -.13/d<u<0 or 1<u<1+.12/d:return 0,True
    return y,sq
def pega(a,i,cx,by,u,sq):   # cx = centro, by = renglon donde se sienta
    p,pc=PETS[i]
    if sq:p=np.delete(p,p.shape[0]-3,0)
    g=np.repeat(np.repeat(p,u,0),u,1);x=int(round(cx-(pc+.5)*u));y=int(round(by))-g.shape[0];H,W=a.shape[:2];y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+g.shape[0]),min(W,x+g.shape[1])
    if y1<=y0 or x1<=x0:return
    q=g[y0-y:y1-y,x0-x:x1-x];m=q[...,3]>0;a[y0:y1,x0:x1][m]=q[m]
def halo(a,cx,top,sube):   # Mary: la aureola flota arriba de la abejita
    y0,y1,x0,x1=max(0,int(top)-36),int(top)-1,max(0,int(cx)-46),int(cx)+50;z=a[y0:y1,x0:x1].copy();a[y0:y1,x0:x1]=0;h=int(round(sube));d0=max(0,y0-h);s=z[d0-(y0-h):];r=a[d0:d0+s.shape[0],x0:x1];m=s[...,3]>0;r[m]=s[m]
def monta(i,k,F,base,u,fps,fire):
    """F: lista de (cuadro RGBA con EXT renglones de mas, x de la cabeza, y de la cabeza, escala). base=(dx,dy) del asiento contra la cabeza, medido en el reposo"""
    n=len(F);T=[]
    for a,hx,hy,es in F:
        ex=hy+base[1]*es;t=techo(a,hx+base[0]*es,ex);T.append(float(np.clip(t-ex,-3,12)))
    T=np.array(T);P=np.pad(T,2,mode='edge');S=np.array([np.median(P[q:q+5]) for q in range(n)]);S=np.convolve(np.pad(S,1,mode='edge'),[.25,.5,.25],'valid');o=[]
    for j,(a,hx,hy,es) in enumerate(F):
        a=a.copy();y,sq=mov(k,j,n,fps,fire);cx=hx+base[0]*es;t=hy+base[1]*es+S[j]
        c=a[max(0,int(t)+6):int(t)+66,max(0,int(cx)-26):int(cx)+30,3]   # si ella desaparece (se vuelve rayo), el amiguito tambien
        if c.size and (c>150).mean()<.45:o.append(a);continue
        ue=max(1,int(round(u*es)));y*=es
        if i=='mary':halo(a,cx,t,PETS[i][0].shape[0]*u-14+y)
        pega(a,i,cx,t+ue*1.6-y,ue,sq);o.append(a)
    return o
