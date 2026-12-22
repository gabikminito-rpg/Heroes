import sys,importlib
from motor import *
for m in sys.argv[2].split(','):importlib.import_module(m)
N=[n for n in E_ if len(sys.argv)<4 or n in sys.argv[3].split(',')];F=[('i',4),('w',5),('a',9),('a',14),('a',18),('a',22)];z=2;C=2
if len(sys.argv)>4:F=[('i',4),('a',9),('a',18)];C=4
R=-(-len(N)//C);v=Image.new('RGB',(W*z*len(F)*C,H*z*R),(150,140,132))
for r,n in enumerate(N):
    for c,(m,f) in enumerate(F):q=cuadro(n,m,f).resize((W*z,H*z),0);v.paste(q,((r%C*len(F)+c)*W*z,r//C*H*z),q)
v.save(sys.argv[1]);print(len(N),v.size)
