"""cuenta.py [ids]: manchitas negras sueltas por cuadro, antes (a/) y despues (sal_limpio/). Mancha = grupo oscuro chico rodeado de color claro, fuera de la cara"""
import sys,json
from motor2 import *
from hojas_c import *
from zo import skin
def cuad(S,w,h,c,n):
    return [S[j//c*h:(j//c+1)*h,j%c*w:(j%c+1)*w] for j in range(n)]
def man(a,cc_):
    op=a[...,3]>200;L=(a[...,:3].astype(np.float32)@np.array([.3,.59,.11],np.float32))/255;d=op&(L<.2)
    n,l,st,ce=cv2.connectedComponentsWithStats(d.astype(np.uint8),connectivity=8);k=0;P=[]
    ring=cv2.dilate(d.astype(np.uint8),np.ones((3,3)))>0
    for q in np.flatnonzero(st[:,4]<=cc_):
        if q==0:continue
        x,y,w,h=st[q,:4];s=np.s_[max(0,y-2):y+h+2,max(0,x-2):x+w+2];z=(l[s]!=q)
        if (op[s]|~z).mean()>.9 and (L[s][z&op[s]]>.32).mean()>.8:k+=1;P.append((x+w//2,y+h//2))
    return k,P
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(D);TA=TD=0
    for i in ids:
        r=[];pe=[];lim=14 if i not in FINAS else 7
        for k in KS(i):
            F,q=skin(i,k);A=[man(np.asarray(x),lim)[0] for x in F]
            d=json.load(open(f'{SAL}{i}_{k}.json'));S=np.array(Image.open(SAL+d['f']).convert('RGBA'));B=[man(x,lim)[0] for x in cuad(S,d['w'],d['h'],d['c'],d['n'])]
            r.append(f'{k} {np.mean(A):.1f}->{np.mean(B):.1f}');m=np.median(B);pe+=[f'{k}{j}:{b}' for j,b in enumerate(B) if b>m+3 and b>4];TA+=sum(A);TD+=sum(B)
        print(i,' | '.join(r),'  peores',pe[:14],flush=True)
    print('TOTAL',TA,'->',TD)
