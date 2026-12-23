import sys;sys.path.insert(0,'/home/claude/w/an')
from motor import *
from concurrent.futures import ProcessPoolExecutor
def uno(t):
    i,k,j=t
    try:return k,j,viste(i,k,j)
    except Exception as e:
        import traceback;traceback.print_exc();return k,j,Cu(i,k,j).o
def hojav(i,L,z=1,cols=12,out='v.png',m=(75,60,85,20)):
    with ProcessPoolExecutor(4) as ex:R=list(ex.map(uno,[(i,k,j) for k,j in L],chunksize=4))
    I=[]
    r=D[i]
    for k,j,a in R:
        dx,dy,_=P[i][k][j];cx=int(G+r['o'][0]+r['op'][0]*r['u'][0]+dx);im=Image.fromarray(a);bg=Image.new('RGB',im.size,(92,150,110));bg.paste(im,(0,0),im);b=bg.crop((cx-m[0]-20,G-m[1]+20,cx+m[2]+25,a.shape[0]-G+m[3]));I.append((f'{k}{j}',b.resize((int(b.width*z),int(b.height*z)),0)))
    w=max(q.width for _,q in I);h=max(q.height for _,q in I);o=Image.new('RGB',(w*cols,h*-(-len(I)//cols)),(60,60,70));d=ImageDraw.Draw(o)
    for q,(n,r_) in enumerate(I):o.paste(r_,(q%cols*w,q//cols*h));d.text((q%cols*w+2,q//cols*h),n,fill='yellow')
    o.save(out);print(o.size)
if __name__=='__main__':
    i=sys.argv[1];paso=int(sys.argv[2]) if len(sys.argv)>2 else 4;z=float(sys.argv[3]) if len(sys.argv)>3 else 1
    ks=sys.argv[4] if len(sys.argv)>4 else 'IASUB';cols=int(sys.argv[5]) if len(sys.argv)>5 else int(1900//(205*z))
    if paso<0:L=[(ks[0],int(x)) for x in sys.argv[6].split(',')]
    else:L=[(k,j) for k in ks if k in KS(i) for j in range(0,len(hoja(i,k)),paso)]
    hojav(i,L,z,cols,f'v_{i}.png')
