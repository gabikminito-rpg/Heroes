"""lam.py salida id[:HOJA:cuadro[-cuadro]],... [paso] [cols] : lamina de cuadros vestidos (sin hoja: muestra de todas)"""
from viste import *
from concurrent.futures import ProcessPoolExecutor
VX,VY=int(os.environ.get('VX','200')),int(os.environ.get('VY','230'))
def uno(t):
    i,k,j=t;b=viste(i,k,j);b=np.pad(b,((60,60),(120,120),(0,0)));ex,ey=ojos(i);dx,dy,_=P[i][k][j];cx,cy=ex+dx+G+120,ey+dy+G+60;b=b[max(0,cy-98):max(0,cy-98)+VY,cx-VX//2:cx-VX//2+VX];b=fondo(b);r=np.full((VY,VX,3),(150,190,160),np.uint8);r[:b.shape[0],:b.shape[1]]=b;return r
if __name__=='__main__':
    L=[];paso=int(sys.argv[3]) if len(sys.argv)>3 else 0;C=int(sys.argv[4]) if len(sys.argv)>4 else 10
    for t in sys.argv[2].split(','):
        q=t.split(':')
        if len(q)>2:a,b=(q[2].split('-')+[q[2]])[:2];L+=[(q[0],q[1],z) for z in range(int(a),int(b)+1)]
        elif paso:L+=[(q[0],k,j) for k in kas(q[0]) for j in range(0,meta(q[0],k)[3],paso*(4 if k=='I' else 1))]
        else:L+=[(q[0],'I',0)]+[(q[0],k,int(meta(q[0],k)[3]*z)) for k in 'ASU' for z in(.25,.42,.6)]
    L.sort(key=lambda t:0)
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(uno,L,chunksize=10))
    Z=[]
    for r,t in zip(R,L):im=Image.fromarray(r);ImageDraw.Draw(im).text((3,2),f'{t[1]}{t[2]}',fill=(110,0,0));Z.append(np.array(im))
    Z+=[np.zeros_like(Z[0])]*(-len(Z)%C);Image.fromarray(np.vstack([np.hstack(Z[q:q+C]) for q in range(0,len(Z),C)])).save(sys.argv[1]);print(len(L))
