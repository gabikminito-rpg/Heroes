"""cuenta2.py [ids]: manchitas negras que NO estan en el dibujo original (las puso la skin) y pedacitos sueltos en reposo; antes y despues"""
import sys,json
from cuenta import *
ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(D);T=[0,0,0,0]
for i in ids:
    lim=14 if i not in FINAS else 7;r=[];pe=[];su=[];a0=b0=0
    for k in KS(i):
        O=hoja(i,k);f_=meta(i,k);ax,ay=f_[5],f_[6];F,q=skin(i,k);d=json.load(open(f'{SAL}{i}_{k}.json'));S=np.array(Image.open(SAL+d['f']).convert('RGBA'));N=cuad(S,d['w'],d['h'],d['c'],d['n'])
        def nue(P_,sx,sy,o):
            Lo=(o[...,:3].astype(np.float32)@np.array([.3,.59,.11],np.float32))/255;c=0
            for x,y in P_:
                X,Y_=int(x+sx),int(y+sy);z=np.s_[max(0,Y_-2):Y_+3,max(0,X-2):X+3]
                if not (0<=X<o.shape[1] and 0<=Y_<o.shape[0]) or not ((Lo[z]<.32)&(o[z][...,3]>120)).any():c+=1
            return c
        def suel(a):
            n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8),connectivity=8);return int((st[1:,4]<120).sum()) if k=='I' else 0
        A=[nue(man(np.asarray(x),lim)[1],ax-q['ax'],ay-q['ay'],O[j]) for j,x in enumerate(F)];B=[nue(man(x,lim)[1],ax-d['ax'],ay-d['ay'],O[j]) for j,x in enumerate(N)]
        sa=sum(suel(np.asarray(x)) for x in F);sb=[suel(x) for x in N];a0+=sum(A);b0+=sum(B);T[2]+=sa;T[3]+=sum(sb)
        if k=='I':su=(sa,sum(sb),[j for j,x in enumerate(sb) if x][:12])
        pe+=[(b,f'{k}{j}') for j,b in enumerate(B) if b>3]
    T[0]+=a0;T[1]+=b0;print(f'{i:9s} manchitas {a0:5d} -> {b0:4d}  sueltos en reposo {su[0]} -> {su[1]} {su[2]}   peores',' '.join(f'{x}:{b}' for b,x in sorted(pe,reverse=True)[:10]),flush=True)
print('TOTAL',T)
