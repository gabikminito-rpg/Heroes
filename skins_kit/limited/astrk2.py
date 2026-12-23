"""Astra: el broche crema del pelo da la posición de la cabeza; la punta del cetro sale de puntos a mano afinados -> asQ.pkl"""
from vt import *
import pickle
N={'I':40,'A':65,'S':66,'U':72};T=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asP.pkl'),'rb'))
TIP=dict(I={0:(57,49),39:(57,49)},A={0:(62,48),2:(51,43),4:(43,42),6:(42,40),8:(32,56),10:(25,78),12:(22,78),13:(22,78),14:(139,162),15:(139,162),16:(182,150),18:(192,142),20:(201,117),21:(201,117),22:(221,92),64:(221,92)},
 S={k:(x/.9,y/.9) for k,(x,y) in {0:(83,118),12:(80,118),14:(68,100),16:(62,88),18:(50,78),20:(48,71),22:(52,65),24:(54,58),26:(90,46),27:(150,60),28:(208,88),29:(232,130),30:(241,178),32:(243,194),48:(243,193),50:(233,174),52:(226,159),54:(212,147),65:(212,147)}.items()},
 U={k:(x/.8,y/.8) for k,(x,y) in {0:(126,100),5:(126,100),6:(178,95),7:(178,95),8:(236,118),10:(255,132),16:(255,131),17:(255,110),18:(246,76),19:(200,40),20:(156,26),21:(90,50),22:(62,87),28:(66,92),29:(76,70),30:(91,47),31:(130,34),32:(180,32),33:(236,90),34:(270,152),48:(272,148),50:(282,146),71:(282,144)}.items()})
Q={};R={}
for k in N:
    pr=None;K_=sorted(TIP[k])
    for j in range(N[k]):
        a=np.array(cel('astra',k,j));h,s,v=hsv(a);al=a[...,3];ex=(88+(T[k,j][0] if pr is None else pr[0]),43+(T[k,j][1] if pr is None else pr[1]));cr=(al>200)&(h>28)&(h<62)&(s>.10)&(s<.52)&(v>.80);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];cr&=np.hypot(xx-ex[0],yy-ex[1])<26
        l,c=cc(cv2.morphologyEx(cr.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3))),25);c=[q for q in c if q[3]<26 and q[4]<26]
        if c:q=max(c,key=lambda q:q[5]-1.2*math.hypot(q[6]-ex[0],q[7]-ex[1]));o=(q[1]+q[3]/2,q[2]+q[4]/2,q[5])
        else:o=None
        Q[k,j]=o;pr=(o[0]-88,o[1]-43) if o else pr
        x=np.interp(j,K_,[TIP[k][z][0] for z in K_]);y=np.interp(j,K_,[TIP[k][z][1] for z in K_])
        m=(al>100)&(s<.42)&(v>.55)&((h>130)&(h<225)|(s<.1));d=cv2.distanceTransform(np.pad(m.astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1];d=np.minimum(d,7)-np.hypot(xx-x,yy-y)*.22;d[np.hypot(xx-x,yy-y)>13]=-99;_,md,_,p=cv2.minMaxLoc(d);R[k,j]=(p[0],p[1],round(md,1),round(x),round(y))
    b=Q[k,0] if k=='I' else b
    print(k,'broche',' '.join('%d:%s'%(j,'%.1f,%.1f(%d)'%(Q[k,j][0]-b[0],Q[k,j][1]-b[1],Q[k,j][2]) if Q[k,j] else '--') for j in range(N[k])));print('  punta',' '.join('%d:%d,%d(%.1f)'%(j,*R[k,j][:3]) for j in range(N[k])))
pickle.dump((Q,R),open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asQ.pkl'),'wb'))
