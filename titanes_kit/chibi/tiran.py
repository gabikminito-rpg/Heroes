import sys; from an_nuevas import *; from ver import junta; from multiprocessing import Pool
def f(a): h,k,i=a; return corta(NU[h](**ANN[h][k][0](i)))
if __name__=='__main__':
    h=sys.argv[1]; J=[(h,q.split(':')[0],int(i)) for q in sys.argv[2:-1] for i in q.split(':')[1].split(',')]
    with Pool(2) as P: L=P.map(f,J)
    xs=[l.getbbox() for l in L if l.getbbox()]; b=(min(x[0] for x in xs),min(x[1] for x in xs),max(x[2] for x in xs),max(x[3] for x in xs)); junta([l.crop(b) for l in L],z=1,cols=6,out=sys.argv[-1])
