"""hj.py id[,id] HOJA[:a-b[:paso]] ... : hoja numerada de cuadros ya limpios, para revisar. Sale en fotos/h_<id>_<n>.png"""
import sys,os
from tira import *
def main():
    ids=sys.argv[1].split(',');an=int(os.environ.get('ANCHO','2000'));z=int(os.environ.get('Z','1'));og=int(os.environ.get('ORIG','0'))
    with ProcessPoolExecutor(2) as ex:
        for i in ids:
            sel=[]
            for t in sys.argv[2:] or KS(i):
                q=t.split(':');k=q[0]
                if not meta(i,k):continue
                n=meta(i,k)[3];a,b=(0,n-1)
                if len(q)>1 and q[1]:p=q[1].split('-');a=int(p[0]);b=int(p[-1])
                st=int(q[2]) if len(q)>2 else 1;sel+=[(k,j) for j in range(a,min(n,b+1),st)]
            tira(i,sel,f'{FOTOS}h_{i}.png',z=z,ancho=an,orig=og,ex=ex)
main()
