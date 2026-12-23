# arranque común de los efectos de skins: exec(open(fxbase)) con TAM (tamaños), CUAL y FNS definidos por cada heroína
import os,sys
from PIL import ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('FXKIT') or next(p for p in (os.path.join(AQ,'..','..','fx_kit'),'/home/claude/heroes/fx_kit') if os.path.isdir(p))
CUAL=sys.argv[1] if len(sys.argv)>1 else 'a';SZ_=TAM[CUAL];os.environ['SZ']='%d,%d'%SZ_
_cwd,_f=os.getcwd(),__file__;os.chdir(KIT);__file__=os.path.join(os.getcwd(),'kit.py');exec(open('kit.py').read());exec(open('tajo.py').read());os.chdir(_cwd);__file__=_f;size(*SZ_)
pi=math.pi;sin,cos=math.sin,math.cos
def limpia(im,k):
    if k>0:im[_nb()<k]=G
def pica(im,x,y,j,R,p,sd=0,n=10,sy=1.):   # golpe: silueta blanca y luego negra
    if not 0<=j<4:return
    q=random.Random(sd);s=(1,1.25,.8,.45)[j]*R;pinta(im,pm([(x+cos(i*pi/n+.15)*s*(q.uniform(.85,1.25) if i%2==0 else .36),y+sin(i*pi/n+.15)*s*sy*(q.uniform(.8,1.1) if i%2==0 else .34)) for i in range(n*2)]),WH if j==0 else NEG if j==1 else p[3],p[4])
def chispas(im,cx,cy,j,n,v,p,sd=0,T=22,g=.35,up=pi,s=(4,9),vy=0.,r0=0.):   # estrellitas que saltan
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1,1)*up;w=v*q.uniform(.35,1.1);t=j-q.uniform(0,2);z=q.uniform(*s);tt=T*q.uniform(.55,1)
        if 0<=t<tt:e=(1-(1-t/tt)**2)*tt;x,y=cx+cos(a)*(r0+w*e),cy+sin(a)*(r0+w*e)*.9+g*t*t/2+vy*t;estrella(im,x,y,z*(1-t/tt),WH if i%3 else p[3],p[2] if i%2 else p[1],(i+int(t)//4)%2 and z<6)
def _uno(f):return FNS[CUAL][0](f)
def corre(id,skn,cols,vc=dict(a=5,s=8,u=5),res=(110,56,24),nombre=None):
    from concurrent.futures import ProcessPoolExecutor
    fn,n=FNS[CUAL];pru=len(sys.argv)>2;V_=list(eval(sys.argv[2])) if pru else list(range(n))
    with ProcessPoolExecutor(2) as ex:L=list(ex.map(_uno,V_,chunksize=4))
    R=resplandor(L,res)
    if not pru:
        c=cols[CUAL];S=np.zeros((H*-(-n//c),W*c,4),np.uint8)
        for i,q in enumerate(R):S[i//c*H:i//c*H+H,i%c*W:i%c*W+W]=q
        nb=(nombre or {}).get(CUAL) or f'px_{id}_{skn}_{CUAL}';p=os.environ.get('SAL','/tmp/sk/fx/')+nb+'.webp';Image.fromarray(S).save(p,lossless=True,quality=90,method=5);print(CUAL,n,W,H,S.shape,os.path.getsize(p)//1024,'KB')
        k=max(1,n//24);V_=V_[::k];R=R[::k]
    z=2;cc_=vc.get(CUAL,6);O=Image.new('RGB',(W*z*cc_,H*z*-(-len(V_)//cc_)),(86,92,120))
    for i,f in enumerate(V_):q=Image.fromarray(R[i]).resize((W*z,H*z),0);O.paste(q,(i%cc_*W*z,i//cc_*H*z),q);ImageDraw.Draw(O).text((i%cc_*W*z+3,i//cc_*H*z+2),str(f),fill=(255,255,0))
    O.save(f'/tmp/sk/fx/v_{CUAL}.png');print(O.size)
