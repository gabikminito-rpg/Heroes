import sys
from jefes import E_,cuadro,W,H
import jefes2
from PIL import Image
N=list(E_);z=2;F=[('i',6)] if len(sys.argv)<2 or sys.argv[1]=='i' else [('a',9),('a',13),('a',16),('a',19),('a',24)]
if len(F)==1:
    v=Image.new('RGB',(5*W*z,3*H*z),(178,150,120))
    for i,n in enumerate(N):q=cuadro(n,'i',6).resize((W*z,H*z),0);v.paste(q,(i%5*W*z,i//5*H*z),q)
else:
    M=N[int(sys.argv[2]):int(sys.argv[3])];v=Image.new('RGB',(5*W*z,len(M)*H*z),(178,150,120))
    for r,n in enumerate(M):
        for c,(m,f) in enumerate(F):q=cuadro(n,m,f).resize((W*z,H*z),0);v.paste(q,(c*W*z,r*H*z),q)
v.save('vj.png');print(N)
