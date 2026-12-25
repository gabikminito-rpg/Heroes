"""poses propias de un heroe de temporada: Entrada (E), Tiro de gracia (G) y Victoria (V).  python3 poses.py claude
   hojas a/nl_<id>_{e,g,v}.webp y o/x.json, que va en ART.<id>.x (la entrada sale mas grande en el clip: lleva su propia escala y su linea del pie)"""
import sys,json,os
from PIL import Image
from corta import *
PO={'claude':dict(
 B=dict(n=2283,s=(180/406)*406/480,x=641,y=649,cuerda=1,L=R(5,16),gr=2),      # en la cuerda, al doble: se ve de cerca
 E=dict(n=2283,s=(180/406)*406/480,x=641,y=649,L=P([15],R(17,28,2),R(28,57))),
 G=dict(n=2285,L=P(R(4,24),R(24,41,2),R(41,70)),flash=40),
 V=dict(n=2284,L=R(14,36),gr=2))}
def corre_p(h):
    d=CF[h];s0=d['s'];ax0=d['x0']+(d['ax']-d['bx'])/s0;r={};rep=cuadro(h,'I',d['I'][0],lee(d['clip'][0]));ap=cuadro(h,'A',27,lee(d['clip'][1]))
    for k,p in PO[h].items():
        v=lee(p['n']);s=p.get('s',s0);fx,fy0=p.get('x',ax0),p.get('y',fy(h));L=[cuadro(h,k,i,v) for i in p['L']];o={}
        # todo a la escala y el pie de las demas hojas
        if s!=s0:
            z=s/s0;M=np.float32([[z,0,ax0-fx*z],[0,z,fy(h)-fy0*z]]);T=[]
            for q in L:
                q=q.copy();q[...,:3]*=q[...,3:]/255;q=cv2.warpAffine(q,M,(1280,720),flags=cv2.INTER_AREA);a=np.maximum(q[...,3:],1e-3);q[...,:3]=q[...,:3]*255/a;T.append(q)
            if p.get('cuerda'):                      # por donde se sale la cuerda del cuadro: el juego la sigue hasta arriba
                c=[]
                for i in p['L']:
                    if i>16:break
                    q=cuadro(h,k,i,v);X=[]
                    for y in(10,70):
                        xs=np.nonzero(q[y,:,3]>150)[0]
                        if not len(xs):break
                        xs=xs[xs>xs.max()-26];X.append((xs.min()+xs.max())/2)
                    if len(X)<2:break
                    c.append([round(((X[0]-fx)*z)*s0,1),round((X[0]-X[1])/60,3)])
                o['cu']=c;o['mv']=[]                  # por donde va el cuerpo en el aire: el juego lo mueve parejo entre cuadro y cuadro
                for j in range(len(L)):
                    q=L[j].copy() if s==s0 else T[j];m=cv2.morphologyEx((q[...,3]>200).astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,13),np.uint8))>0;ys,xs=np.nonzero(m);a=q[...,:3];b=m&(a[...,2]>a[...,0]*1.5)&(a[...,2]>60);ys,xs=np.nonzero(b);o['mv'].append([round((np.median(xs)-ax0)*s0,1),round((np.median(ys)-fy(h))*s0,1)])
            L=T
        if k=='E':L+=[une(L[-1],rep,t) for t in(.25,.5,.75)]
        if k=='G':L=[une(ap,L[0],t) for t in(.35,.7)]+L+[une(L[-1],rep,t) for t in(.35,.7)];o['f']=2+p['L'].index(p['flash'])
        if k=='V' and 'vuelve' in p:
            j=p['L'].index(p['vuelve'])
            for t in R(4):L[len(L)-4+t]=une(L[len(L)-4+t],L[j-4+t],(t+1)/5)
            L=[une(rep,L[0],t) for t in(.35,.7)]+L;o['l']=j+2
        u=np.zeros((720,1280),bool)
        for q in L:u|=cv2.morphologyEx((q[...,3]>12).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
        if h=='claude' and k=='V':                # en 33 a 35 una moneda embarra al monito: se queda el del 32, siguiendo la cara
            b=v[32];Y0,Y1,X0,X1=250,350,590,700;T=b[Y0:Y1,X0:X1];w=np.zeros((720,1280,1),np.float32);w[196:392,706:858]=1;w=cv2.GaussianBlur(w,(9,9),0)[...,None]
            for i in(33,34,35):
                m=cv2.matchTemplate(v[i][Y0-30:Y1+30,X0-30:X1+30],T,cv2.TM_SQDIFF);_,_,(px,py),_=cv2.minMaxLoc(m);A=np.float32([[1,0,px-30],[0,1,py-30]]);q,e=[cv2.warpAffine(z,A,(1280,720),flags=cv2.INTER_NEAREST) for z in(L[32-14],w)];L[i-14]=une(L[i-14],q,e[...,None])
        s1=s0;s0=s0*p.get('gr',1)                # gr=2: al doble, para verla grande y nitida
        ys,xs=np.nonzero(u);x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1;ax=round((ax0-x0)*s0+3,1);ay=round((fy(h)-y0)*s0+4,1);W=int(np.ceil((x1-x0)*s0))+6;H=int(np.ceil((y1-y0)*s0))+7
        c=min(len(L),4096//W);I=np.zeros((H*-(-len(L)//c),W*c,4),np.uint8)
        for j,q in enumerate(L):I[j//c*H:j//c*H+H,j%c*W:j%c*W+W]=achica(q[y0:y1,x0:x1],s0,ax-(ax0-x0)*s0,ay-1-(fy(h)-y0)*s0,W,H)
        I[I[...,3]<10]=0;f=f'../../../a/nl_{h}_{k.lower()}.webp';Image.fromarray(I).save(f,quality=86,alpha_quality=92,method=5)
        r[k.lower()]=dict(o,src=f[9:],fw=W,fh=H,ax=ax,ay=ay,n=len(L),c=c);print(k,r[k.lower()],os.path.getsize(f)//1024,'KB',flush=True);C.clear();s0=s1
    json.dump(r,open('o/x.json','w'),default=float)
if __name__=='__main__':
    for h in sys.argv[1:]:corre_p(h)
