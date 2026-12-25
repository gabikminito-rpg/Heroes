"""lee un clip de fondo verde y lo deja sin fondo (color exacto en la orilla y en los brillos)"""
import subprocess,glob,json,re
import numpy as np,cv2
U='/mnt/user-data/uploads/'
def lee(n):
    f=glob.glob(f'{U}*-1000111{n}.mp4' if n<1000 else f'{U}*-100011{n}.mp4')[0];p=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if len(p)==72*360*640*3:return np.stack([cv2.resize(x,(1280,720),interpolation=cv2.INTER_CUBIC) for x in np.frombuffer(p,np.uint8).reshape(-1,360,640,3)])   # clip chico
    return np.frombuffer(p,np.uint8).reshape(-1,720,1280,3)
def llave(a,verde=0,um=.62):
    """a: uint8 rgb. verde=1: la heroina es verde (se protege lo de adentro)"""
    f=a.astype(np.float32);bg=np.median(np.concatenate([f[:40,:200].reshape(-1,3),f[:40,-200:].reshape(-1,3)]),0);d0=bg[1]-max(bg[0],bg[2])
    m=np.maximum(f[...,0],f[...,2]);d=(f[...,1]-m);al=1-np.clip((d-6)/(d0-14),0,1)
    if verde:
        sol=(d<d0*um).astype(np.uint8);k=np.ones((3,3),np.uint8);sol=cv2.morphologyEx(sol,cv2.MORPH_OPEN,k);dent=cv2.erode(sol,k,iterations=2)
        al=np.where(dent>0,1,al)
        # verdes solidos y oscuros/claros de ella pegados a la orilla: solo se quita lo que de verdad es fondo
        al=np.where((sol>0)&(d<d0*min(.42,um)),np.maximum(al,1),al)
    al[al<.04]=0;A=np.maximum(al,.04)[...,None];c=np.clip((f-(1-al[...,None])*bg)/A,0,255)
    return np.dstack([c,al*255]).astype(np.float32)
def achica(q,s,dx,dy,W,H):
    """premultiplicado, INTER_AREA, y a su lugar en un lienzo W x H"""
    p=q.copy();p[...,:3]*=p[...,3:]/255;h,w=q.shape[:2];nw,nh=round(w*s),round(h*s);p=cv2.resize(p,(nw,nh),interpolation=cv2.INTER_AREA)
    o=np.zeros((H,W,4),np.float32);x0,y0=round(dx),round(dy);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+nw),min(H,y0+nh);o[Y0:Y1,X0:X1]=p[Y0-y0:Y1-y0,X0-x0:X1-x0]
    a=o[...,3:];o[...,:3]=np.where(a>0,o[...,:3]*255/np.maximum(a,1e-3),0);return np.clip(o,0,255).astype(np.uint8)
def caja(al,u=128):
    ys,xs=np.nonzero(al>u);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
