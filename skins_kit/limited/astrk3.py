"""junta todo: C[k,j]=(dx,dy) de la cabeza, T[k,j]=(x,y) de la punta del cetro -> asF.pkl"""
from vt import *
import pickle
N={'I':40,'A':65,'S':66,'U':72};P=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asP.pkl'),'rb'));Q,R=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asQ.pkl'),'rb'));BG=(110,150,110)
g=lambda k,j:cv2.cvtColor(np.pad(np.where((lambda a:a)(np.array(cel('astra',k,j)))[...,3:]>90,np.array(cel('astra',k,j))[...,:3],BG).astype(np.uint8),((30,30),(30,30),(0,0)),constant_values=130),cv2.COLOR_RGB2GRAY)
KU={0:(99,78),5:(99,78),6:(101,83),7:(101,83),8:(104,94),9:(105,97),10:(106,104),15:(106,104),16:(106,96),17:(100,70),18:(97,56),20:(97,44),22:(97,37),26:(96,37),28:(97,39),30:(96,52),31:(96,58),32:(97,67),33:(100,86),34:(103,98),36:(103,97),40:(102,94),48:(102,92),71:(102,93)}
C={};T={}
def ref(k,j,x,y,tk,tj,tx,ty,r):   # afina con el broche y el fleco de otro cuadro del mismo clip
    t=g(tk,tj)[30+ty+20:30+ty+62,30+tx+72:30+tx+130];im=g(k,j);m=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED);yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];ex,ey=30+x+72,30+y+20;m=m-np.hypot(xx-ex,yy-ey)*.004;m[np.hypot(xx-ex,yy-ey)>r]=-9;_,s,_,p=cv2.minMaxLoc(m);return p[0]-102,p[1]-50,s
for j in range(40):C['I',j]=(0,round(Q['I',j][1]-43))
for j in range(65):C['A',j]=(round(Q['A',j][0]-Q['I',0][0]) if Q['A',j] else P['A',j][0],P['A',j][1])
for j in range(66):
    x,y=P['S',j][:2]
    if j in(27,28,29):x,y={27:(38,67),28:(43,70),29:(48,77)}[j]
    C['S',j]=(x,y)
for a,r in((32,range(30,49)),(64,range(49,66))):
    for j in r:x,y,s=ref('S',j,*C['S',j],'S',a,*C['S',a],6);C['S',j]=(x,y)
K_=sorted(KU)
for j in range(72):
    x=round(np.interp(j,K_,[KU[z][0] for z in K_]));y=round(np.interp(j,K_,[KU[z][1] for z in K_]));a=0 if j<6 else 12 if j<17 else 24 if j<33 else 60
    X,Y,s=ref('U',j,x,y,'U',a,*(KU[a] if a in KU else (105,104) if a==12 else (97,37) if a==24 else (102,93)),9);C['U',j]=(X,Y) if s>.42 else (x,y);print(j,(x,y),(X,Y),round(s,2),end=' | ')
print()
t=g('I',0)[30+26:30+78,30+40:30+74]
for j in range(40):
    m=cv2.matchTemplate(g('I',j)[30:30+100,30+30:30+90],t,cv2.TM_CCOEFF_NORMED);_,s,_,p=cv2.minMaxLoc(m);T['I',j]=(57+p[0]-10,50+p[1]-26)
print([T['I',j] for j in range(40)])
for k in 'ASU':
    for j in range(N[k]):T[k,j]=R[k,j][:2]
for j in range(22,65):T['A',j]=(222+C['A',j][0]-1,92)
T['A',21]=(212,104);T['A',13]=(24,82)
for j in range(33,49):T['S',j]=(272,T['S',j][1]);
for j in range(54,66):T['S',j]=(241,157)
for a,b in((30,49),(50,72)):
    for j in range(a,b):
        if a>30:T['U',j]=(355,182)
        elif j>33:T['U',j]=(341,T['U',j][1])
def suav(k,a,b,D):   # quita brincos de 1-2 px en cuadros sostenidos
    v=[D[k,j] for j in range(a,b)];return {(k,a+i):tuple(float(np.median([q[z] for q in v[max(0,i-2):i+3]])) for z in(0,1)) for i in range(len(v))}
C.update(suav('S',31,49,C));C.update(suav('U',35,72,C));T.update(suav('S',31,49,T));T.update(suav('U',35,72,T));C.update(suav('A',22,65,C));T.update(suav('A',22,65,T))
pickle.dump((C,T),open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asF.pkl'),'wb'))
