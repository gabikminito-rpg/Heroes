from vt import *
import pickle
N={'I':20,'A':54,'S':54,'U':69}
g=lambda a:cv2.cvtColor(np.where(a[...,3:]>90,a[...,:3],(110,150,110)).astype(np.uint8),cv2.COLOR_RGB2GRAY)
ref=np.array(cel('garra','I',0));RX,RY=196,22;R1=g(ref)[22:78,196:264]
def busca(k,j):
    im=g(np.array(cel('garra',k,j)));r=cv2.matchTemplate(im,R1,cv2.TM_CCOEFF_NORMED);_,s,_,p=cv2.minMaxLoc(r);return p[0]-RX,p[1]-RY,s
T={(k,j):busca(k,j) for k in N for j in range(N[k])}
for k in N:print(k,' '.join(f'{j}:{T[k,j][0]},{T[k,j][1]}({T[k,j][2]:.2f})' for j in range(N[k])))
pickle.dump(T,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'gT.pkl'),'wb'))
