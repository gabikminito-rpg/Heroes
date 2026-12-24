"""vr.py lista zoom ancho [cla|v2] : igual que cla/v2 pero solo original y limpia, acomodado al ancho. vr.py garra:U:44,garra:U:60 3 2000"""
import sys
from tira import *
L=[a.split(':') for a in sys.argv[1].split(',')];z=int(sys.argv[2]);an=int(sys.argv[3]) if len(sys.argv)>3 else 2000;import os
i0=L[0][0];sel=[]
for i,k,j in L:
    a,b=(j.split('-')+[j])[:2] if '-' in j else (j,j)
    sel+=[(k,q) for q in range(int(a),int(b)+1)]
tira(i0,sel,FOTOS+'x.png',z=z,ancho=an,orig=0 if len(sys.argv)>4 else 1)
