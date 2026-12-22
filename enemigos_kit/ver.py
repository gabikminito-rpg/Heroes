import sys,importlib
from motor import *
for m in sys.argv[2].split(','):importlib.import_module(m)
N=[n for n in E_ if len(sys.argv)<4 or n in sys.argv[3].split(',')];F=[('i',4),('i',14),('w',5),('a',8),('a',13),('a',16),('a',19),('a',24)];z=3
v=Image.new('RGB',(W*z*len(F)//2,H*z*len(N)*1//1*2//2),(178,150,120));v=Image.new('RGB',(W*z*len(F),H*z*len(N)),(178,150,120))
for r,n in enumerate(N):
    for c,(m,f) in enumerate(F):q=cuadro(n,m,f).resize((W*z,H*z),0);v.paste(q,(c*W*z,r*H*z),q)
v.save(sys.argv[1]);print(N,v.size)
