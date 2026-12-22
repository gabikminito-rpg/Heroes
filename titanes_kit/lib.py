import sys; sys.path.insert(0,'/home/claude/titan')
from eng import *
import math
OL='#17121a'; c='c'
def A(*v): return tuple(v)
class T(Px):
    def __init__(s,W,H,ox,oy):
        super().__init__(W,H); s.ox,s.oy=ox,oy; s.yy=np.arange(H)[:,None]-oy; s.xx=np.arange(W)[None]-ox
    def _m(s,P): return [(p[0]+s.ox,p[1]+s.oy)+tuple(p[2:]) for p in P]
    def poly(s,P,th=.5,t=.5): return Px.poly(s,s._m(P),th,t)
    def taper(s,P,w,th=.45): return Px.taper(s,s._m(P),w,th)
    def line(s,P,closed=False): return Px.line(s,s._m(P),closed)
    def art(s,x,y,rows,pal,clip=None): return Px.art(s,x+s.ox,y+s.oy,rows,pal,clip)
    def dot(s,x,y,col,clip=None):
        i,j=int(round(y))+s.oy,int(round(x))+s.ox
        if 0<=i<s.H and 0<=j<s.W and (clip is None or clip[i,j]): s.rgb[i,j]=hx(col); s.a[i,j]=1
    def disc(s,x,y,r,ry=None):
        ry=(ry or r)+.24; r=r+.24; return ((s.xx-x)/r)**2+((s.yy-y)/ry)**2<=1.0-.6/max(4,r*r)*0
    # volumen: pal = (luz, base, sombra, oscuro)
    def vol(s,m,pal,k=2,ol=OL,rim=1):
        s.part(m,pal[1],ol)
        s.put(m&~sh(m,-k,-k),pal[2]); s.put(m&~sh(m,-1,-1),pal[3])
        s.put(m&~sh(m,k,k),pal[0]) if rim>1 else s.put(m&~sh(m,1,1),pal[0])
        return m
    def crack(s,P,col=('#ff3a44','#ffd0b8'),clip=None):
        l=s.line(P); s.put(l,col[0],clip); n=len(P)
        if n>2:
            h=s.line([lerp(P[0],P[1],.5),P[1],lerp(P[1],P[2],.6)]); s.put(h,col[1],clip); s.put(sh(h,0,1)&~h&~l,col[0],clip)
def lerp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def placas(p,TL,TR,BL,BR,n,pal,cord=None,trim=None,bow=2,ov=1.5):
    """laminas de armadura traslapadas, de abajo hacia arriba"""
    M=np.zeros((p.H,p.W),bool)
    for k in range(n-1,-1,-1):
        a,b=lerp(TL,BL,k/n),lerp(TR,BR,k/n); d,e=lerp(TL,BL,(k+1)/n),lerp(TR,BR,(k+1)/n)
        dx,dy=(BL[0]-TL[0]),(BL[1]-TL[1]); L=math.hypot(dx,dy); ux,uy=dx/L*ov,dy/L*ov
        mid=lerp(d,e,.5); m=p.poly([a+(c,),lerp(a,b,.5),b+(c,),(e[0]+ux,e[1]+uy,c),(mid[0]+ux*(1+bow),mid[1]+uy*(1+bow)),(d[0]+ux,d[1]+uy,c)])
        p.part(m,pal[1]); p.put(m&~sh(m,0,2),pal[0]); p.put(m&~sh(m,0,-1),pal[3]); p.put(m&~sh(m,-2,0),pal[2])
        if cord:
            N=max(3,int(math.hypot(b[0]-a[0],b[1]-a[1])/4))
            for i in range(N):
                u=(i+.5)/N; q0=lerp(a,b,u); q1=lerp(d,e,u); s0=lerp(q0,q1,.45); s1=lerp(q0,q1,.95)
                l=p.line([s0,s1]); p.put(l,cord[i%len(cord)],m)
        if trim and k==n-1: p.put(m&~sh(m,0,-2),trim[1]); p.put(m&~sh(m,0,-2)&sh(m&~sh(m,0,-2),0,-1),trim[0])
        M|=m
    return M
def poner(p,bg=(96,92,112),z=5):
    im=p.img(); o=Image.new('RGB',im.size,bg); o.paste(im,(0,0),im); return o.resize((im.width*z,im.height*z),0)

def contraluz(p,m,col,dx,dy,cond=None):
    e=m&~sh(m,dx,dy)
    if cond is not None: e&=cond
    p.put(e,col)
