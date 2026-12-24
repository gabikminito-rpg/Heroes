"""linea de la espada en cada cuadro (Bridget y Rider), limpia de errores"""
import numpy as np
from rutas import carga
T=carga('lin0.pkl');ES={}
def med(i,k,js,ok,ext=0):
    L=[T[i,k,j] for j in js if T.get((i,k,j)) and ok(T[i,k,j])];return tuple(np.median(np.array(L),0)) if L else None
ida=lambda l:l[2]>l[0] and l[3]>l[1] and .2<(l[3]-l[1])/(l[2]-l[0])<.85
def pon(i,k,j,l,a=0,b=0,g=None):
    d=np.array([l[2]-l[0],l[3]-l[1]]);d=d/np.hypot(*d);ES[i,k,j]=((l[0]-a*d[0],l[1]-a*d[1]),(l[2]+b*d[0],l[3]+b*d[1]),g)
def rest(i,k,js,a,b,lim):   # espada en reposo: linea propia si es buena, si no la mediana de vecinos
    js=list(js)
    for j in js:
        V=[q for q in js if abs(q-j)<=4];l=T.get((i,k,j));m=med(i,k,V,ida) or med(i,k,js,ida)
        if m is None:continue
        d=np.array(m[2:])-np.array(m[:2]);d/=np.hypot(*d);c=(np.array(m[2:])+np.array(m[:2]))/2;p0=c-d*lim[0];p1=c+d*lim[1];ES[i,k,j]=(tuple(p0),tuple(p1),'r')
# Bridget: reposo de (4.5,28) a (27,35.5)
for k,js in dict(I=range(31),A=range(0,7),S=list(range(0,6))+list(range(24,29))+list(range(66,72)),U=range(0,6)).items():rest('brigid',k,js,0,0,(10.5,12.4) if k!='I' else (10.5,12.4))
GX=dict(A={10:21.6,11:23,12:24.4,**{j:29.4 for j in range(13,21)},**{j:30.8 for j in range(21,44)},44:28.2,45:27.4,46:27,47:26.6,**{j:25.8 for j in range(48,60)}},S={**{j:23.5 for j in range(10,24)},32:23.6,**{j:25.2 for j in range(33,40)},40:24,41:22.5,42:21,50:23.2,**{j:25.2 for j in range(51,58)},58:24,59:23.8,60:23})   # donde queda la guarda
for k,js,x in(('A',range(10,60),22.5),('S',list(range(10,24))+list(range(32,43))+list(range(50,61)),23.5),('U',range(27,72),30)):
    for j in js:
        if k!='U':x=GX[k].get(j,x)
        l=T.get(('brigid',k,j))
        if not l or l[2]-l[0]<7 or l[2]<30:
            l=next((T['brigid',k,q] for d in(1,-1,2,-2,3,-3) for q in[j+d] if q in js and T.get(('brigid',k,q)) and T['brigid',k,q][2]>30),None)
            if l is None:continue
        d=np.array([l[2]-l[0],l[3]-l[1]]);q=(x-l[0])/d[0] if d[0] else 0;p=(l[0]+d[0]*q,l[1]+d[1]*q) if q>0 or l[0]>x+4 else l[:2];d=d/np.hypot(*d);ES['brigid',k,j]=(tuple(p),(l[2]+d[0]*1.2,l[3]+d[1]*1.2),'g')
for j in(6,29,30,31,43,44,45,46,47,48,49):ES['brigid','S',j]=((21,20.5),(33.4,6),'g') if j!=6 else ((21.5,20.5),(33,5),'g')
for j in(61,62,63,64,65):ES['brigid','S',j]=((20.6,22.6),(36,11),'g')
for j in(7,8,9):ES['brigid','S',j]=((18,18.5),(19.4,1),'g')
for j in(6,7):ES['brigid','U',j]=((14.6,22.8),(32,18.6),'g')
for j in range(8,21):ES['brigid','U',j]=((10.6,15.5),(12.4,-3) if j<14 else (10.6,-3),'g')
for j in(21,22,23,24):ES['brigid','U',j]=((14,22.4),(28.4,9.4),'g')
ES['brigid','U',25]=((26,21),(38.4,9.6),'g');ES['brigid','U',26]=((30.5,20.5),(47,20.5),'g')
for j in(33,37,44):ES['brigid','U',j]=ES['brigid','U',j-1]
# Rider: reposo de la empunadura (1.6,17.5) a la punta (28.7,35.2)
for k,js in dict(I=range(36),A=list(range(4,8))+[16,17,18,23],U=list(range(0,7))+list(range(63,72)),B=range(0,3)).items():rest('rider',k,js,0,0,(15.8,17.2))
ES['rider','U',7]=ES['rider','U',6]
for j in(3,4):ES['rider','B',j]=((1.6,19.8),(28.6,34),'r')
P_=lambda *a:a
ES['rider','A',0]=((15.5,22),(20,20),(27,14),(31.8,7.6));ES['rider','A',1]=((15.5,23.4),(20.5,21),(27.5,16),(33.4,11));ES['rider','A',2]=((15.5,25.6),(21,23),(33.5,15.6));ES['rider','A',3]=((12,25),(33.5,24.4))
ES['rider','A',13]=((21,22),(32,31.6));ES['rider','A',14]=((20,23),(33,31.6));ES['rider','A',15]=((15.5,25),(33.5,26))
for j in range(16,25):ES['rider','B',j]=((-.6,14),(29.5,31.6))
ES['rider','B',16]=((-1,13),(18.5,25))
ES['rider','B',25]=((0,15),(9,12),(17,9.4),(27,6.4),(30.6,7));ES['rider','B',26]=((3,16.5),(8,9),(14,1),(20.6,-7))
for j in range(27,36):ES['rider','B',j]=((6,17),(9.4,6.6),(12.4,-.4),(18.6,-10.6))
for j in range(20,57):
    l=T.get(('rider','U',j))
    if l and l[2]<4:ES['rider','U',j]=((l[0],l[1]),(l[2]+5.6,l[3]+(l[3]-l[1])/(l[2]-l[0])*5.6))
for j in(57,58):ES['rider','U',j]=((-14.6,19.8),(-4,24.8),(15,29))
for j in(59,60):ES['rider','U',j]=((-14.2,19),(-4,23.4),(19,31))
for j in(61,62):ES['rider','U',j]=((-4,18.6),(5,23.4),(26,34.2))
ES['rider','A',8]=((0,19.6),(9,20.8),(31,25.8));ES['rider','A',22]=((14,25.8),(31.4,33.2))
def espada(f,w=1.05,wg=2.2):
    """mascara de la espada del cuadro"""
    q=ES.get((f.i,f.k,f.j));m=np.zeros_like(f.on)
    if q is None:return m
    P=[p for p in q if isinstance(p,tuple)]
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        dx,dy=x1-x0,y1-y0;t=np.clip(((f.X-x0)*dx+(f.Y-y0)*dy)/(dx*dx+dy*dy),0,1);m|=np.hypot(f.X-x0-t*dx,f.Y-y0-t*dy)<=w
    if q[-1]=='g':m|=(np.hypot(f.X-P[0][0],f.Y-P[0][1])<wg)&(f.s<.3)&(f.v<.86)
    return m
