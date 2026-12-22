import sys,importlib
from motorj import *
for m in sys.argv[2].split(','):importlib.import_module(m)
N=[n for n in J_ if n in sys.argv[3].split(',')] if len(sys.argv)>3 else list(J_);F=eval(sys.argv[4]) if len(sys.argv)>4 else [('idle',4)];z=float(sys.argv[5]) if len(sys.argv)>5 else 2;C=int(sys.argv[6]) if len(sys.argv)>6 else 5
Q=[(n,m,f) for n in N for m,f in F];x0,x1=(CX-84,CX+76) if F[0][0]=='idle' and len(F)==1 else (0,W);y0=50 if x0 else 0;w,h=int((x1-x0)*z),int((H-y0)*z);v=Image.new('RGB',(C*w,-(-len(Q)//C)*h),(140,146,140))
for i,(n,m,f) in enumerate(Q):q=cuadro(n,m,f).crop((x0,y0,x1,H)).resize((w,h),0);v.paste(q,(i%C*w,i//C*h),q)
v.save(sys.argv[1]);print(len(N),v.size)
