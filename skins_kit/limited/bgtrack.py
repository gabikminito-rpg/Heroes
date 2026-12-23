"""Bridget: cabeza, hoja del florete (puntos a mano afinados), moño de la trenza y malla de la careta -> bgP.pkl"""
from vt import *
from vt import _el
import pickle
N={'I':31,'A':60,'S':72,'U':72};BG=(110,150,110);Q=40
g=lambda a:cv2.cvtColor(np.pad(np.where(a[...,3:]>90,a[...,:3],BG).astype(np.uint8),((Q,Q),(Q,Q),(0,0)),constant_values=130),cv2.COLOR_RGB2GRAY)
KB=dict(I={0:(45,148,127,175),30:(45,148,127,175)},
 A={0:(45,148,127,175),7:(45,148,127,175),8:(60,150,158,165),9:(100,135,190,140),10:(121,118,209,114),12:(138,111,225,100),14:(170,109,258,95),16:(169,110,255,100),43:(170,111,258,98),44:(166,110,252,88),46:(160,106,240,76),48:(150,110,229,69),50:(143,110,216,62),52:(136,112,205,58),54:(131,114,196,55),56:(135,115,202,55),59:(135,115,202,55)},
 S={0:(46,164,122,192),5:(46,164,122,192),6:(85,133,131,65),8:(92,117,94,25),10:(115,103,157,25),12:(128,102,189,37),16:(127,99,185,40),22:(128,100,187,38),23:(100,130,150,100),24:(46,164,122,192),29:(46,164,122,192),30:(92,137,158,65),32:(122,123,207,85),34:(138,120,231,119),36:(137,120,222,118),38:(136,120,222,118),40:(129,122,217,98),42:(113,125,188,69),44:(95,131,153,53),46:(90,135,144,44),48:(102,130,160,54),50:(126,127,211,88),52:(141,125,230,125),56:(140,125,228,125),58:(134,127,225,109),60:(122,129,201,78),62:(104,133,183,82),64:(79,153,167,137),65:(60,160,140,165),66:(43,164,122,192),71:(43,164,122,192)},
 U={0:(194,163,272,191),5:(194,163,272,191),6:(216,138,308,112),8:(216,124,278,56),10:(213,101,246,16),12:(202,96,206,6),18:(202,96,206,6),20:(220,123,250,50),22:(228,139,290,78),24:(255,144,313,69),25:(290,125,390,100),26:(311,112,426,112),28:(307,113,426,113),36:(311,116,424,115),48:(311,117,420,115),71:(311,118,420,118)})
P={}
for k in N:
    r0=g(np.array(cel('brigid',k,{'I':0,'A':0,'S':4,'U':0}[k])));pr=None
    # cabeza: plantilla de reposo (pelo de arriba)
    ri=g(np.array(cel('brigid','I',0)));t0=ri[Q+8:Q+52,Q+24:Q+116];K_=sorted(KB[k])
    for j in range(N[k]):
        a=np.array(cel('brigid',k,j));im=g(a);m=cv2.matchTemplate(im,t0,cv2.TM_CCOEFF_NORMED);yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]]
        if pr:ex,ey=pr[0]+Q+24,pr[1]+Q+8;m=np.where((abs(xx-ex)<30)&(abs(yy-ey)<30),m,-1)
        _,s,_,p=cv2.minMaxLoc(m);dx,dy=p[0]-Q-24,p[1]-Q-8;pr=(dx,dy)
        G=[np.interp(j,K_,[KB[k][z][i] for z in K_]) for i in range(4)];h,sa,v=hsv(a);W_=((sa<.2)&(v>.62)&(a[...,3]>150)).astype(np.float32);D_=((v<.35)&(a[...,3]>150)).astype(np.float32);best=None
        # afinar punta y guarda
        def sc(x0,y0,x1,y1):
            n=48;t=np.linspace(.16,.97,n);X_,Y_=x0+(x1-x0)*t,y0+(y1-y0)*t;l=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/l,(x1-x0)/l;f=lambda M,o:M[np.clip((Y_+ny*o).round().astype(int),0,M.shape[0]-1),np.clip((X_+nx*o).round().astype(int),0,M.shape[1]-1)].mean();return f(W_,0)*1.2+f(D_,3.4)*.5+f(D_,-3.4)*.5-f(W_,5.5)*.35-f(W_,-5.5)*.35
        cur=G[:];bs=sc(*cur)
        for st in(4,2,1):
            for _ in range(5):
                mej=0
                for i in range(4):
                    for d in(-st,st):
                        c=cur[:];c[i]+=d
                        if max(abs(c[z]-G[z]) for z in range(4))>12:continue
                        q=sc(*c)
                        if q>bs+1e-4:cur,bs,mej=c,q,1
                if not mej:break
        mo=(a[...,3]>200)&(h>215)&(h<268)&(sa>.22)&(v>.12)&(v<.62);Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]];mo&=(X<dx+62)&(Y>dy+84)&(Y<dy+140);l,c=cc(cv2.morphologyEx(mo.astype(np.uint8),cv2.MORPH_CLOSE,_el(2)),18);q=max(c,key=lambda q:q[5]) if c else None
        P[k,j]=dict(d=(dx,dy,round(s,2)),b=tuple(cur),bs=round(bs,2),m=(q[6],q[7],q[5]) if q else None)
    print(k,' '.join('%d:%d,%d(%.2f)b%d,%d>%d,%d(%.2f)%s'%(j,*P[k,j]['d'],*P[k,j]['b'],P[k,j]['bs'],'m%d,%d'%P[k,j]['m'][:2] if P[k,j]['m'] else 'm-') for j in range(N[k])))
pickle.dump(P,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'bgP.pkl'),'wb'))
