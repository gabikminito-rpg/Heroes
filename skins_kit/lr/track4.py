import cv2,json
from base4 import *
# parte de la cabeza que sirve de guía en el cuadro i0 (x0,y0,x1,y1)
T={'atena':(52,48,126,92),'lubu':(60,48,128,96),'kagura':(128,48,206,96),'lienza':(128,4,200,54)}
def rgb(im):a=np.array(im).astype(np.float32);al=a[...,3:]/255;return a[...,:3]*al+np.array([96,104,126],np.float32)*(1-al)
def sigue(id):
    ref=rgb(cu(id,'i',0));x0,y0,x1,y1=T[id];t=ref[y0:y1,x0:x1];P={}
    for k in H[id]:
        n,w,h,c,N=H[id][k];pv=None
        for i in range(N):
            a=rgb(cu(id,k,i));a=cv2.copyMakeBorder(a,30,30,30,30,cv2.BORDER_CONSTANT,value=(96,104,126));r=cv2.matchTemplate(a,t,cv2.TM_SQDIFF_NORMED)
            if pv is not None:
                yy,xx=np.mgrid[0:r.shape[0],0:r.shape[1]];r=r+.0000012*((xx-pv[0])**2+(yy-pv[1])**2)
            m,_,p,_=cv2.minMaxLoc(r);pv=p;P[f'{k}{i}']=(int(p[0]-30-x0),int(p[1]-30-y0),round(float(m),3))
    return P
if __name__=='__main__':
    R={id:sigue(id) for id in T};json.dump(R,open('/tmp/sk/pos.json','w'))
    for id in T:
        print(id,{k:v for k,v in R[id].items() if v[2]>.03})
        for k in H[id]:
            if k=='i':continue
            x0,y0,x1,y1=T[id]
            def f(id,k,i):
                im=cu(id,k,i).copy();d=ImageDraw.Draw(im);dx,dy,m=R[id][f'{k}{i}'];d.rectangle((x0+dx,y0+dy,x1+dx,y1+dy),outline=(0,255,0,255) if m<.03 else (255,0,0,255));return im
            N=H[id][k][4];tira(id,k,range(0,N,2 if N<40 else 3),1,9 if id!='lienza' and not(id=='kagura' and k=='a') else 7,f,f'/tmp/sk/tr_{id}_{k}.png')
