# motor de Titanes con partes que giran: se redibuja en cada cuadro, nunca se estira una imagen
import sys; sys.path[:0]=['/home/claude/titan','/home/claude/rider']
from eng import *
import eng, math, cairocffi as C
from contextlib import contextmanager
OL='#17121a'; c='c'
class T(Px):
    def __init__(s,W,H,ox,oy):
        super().__init__(W,H); s.ox,s.oy=ox,oy; s.M=np.eye(2); s.v=np.array([ox,oy],float); s._xy=None
        s._gy,s._gx=np.mgrid[0:H,0:W].astype(float)
    def _loc(s):
        if s._xy is None:
            I=np.linalg.inv(s.M); X=s._gx-s.v[0]; Y=s._gy-s.v[1]; s._xy=(I[0,0]*X+I[0,1]*Y,I[1,0]*X+I[1,1]*Y)
        return s._xy
    xx=property(lambda s:s._loc()[0]); yy=property(lambda s:s._loc()[1])
    @contextmanager
    def tf(s,piv=(0,0),rot=0,mv=(0,0),esc=1):
        o=(s.M,s.v,s._xy)
        if rot or mv[0] or mv[1] or esc!=1:
            sx,sy=esc if isinstance(esc,tuple) else (esc,esc); a=math.radians(rot); R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])@np.diag([sx,sy])
            q=np.array(piv,float); t=q+np.array(mv,float)-R@q; s.v=s.M@t+s.v; s.M=s.M@R; s._xy=None
        try: yield s
        finally: s.M,s.v,s._xy=o
    def P(s,x,y): r=s.M@np.array([x,y],float)+s.v; return r[0],r[1]
    def _m(s,P): return [tuple(s.M@np.array(p[:2],float)+s.v)+tuple(p[2:]) for p in P]
    def _k(s): return math.sqrt(abs(np.linalg.det(s.M)))
    def _cov2(s,A,dr,th):
        x0=max(0,int(np.floor(A[:,0].min()))-1); y0=max(0,int(np.floor(A[:,1].min()))-1); x1=min(s.W,int(np.ceil(A[:,0].max()))+1); y1=min(s.H,int(np.ceil(A[:,1].max()))+1)
        o=np.zeros((s.H,s.W),bool)
        if x1<=x0 or y1<=y0: return o
        w,h=x1-x0,y1-y0; sf=C.ImageSurface(C.FORMAT_A8,w*S,h*S); k=C.Context(sf); k.scale(S,S); k.translate(-x0,-y0); k.set_antialias(C.ANTIALIAS_NONE); dr(k); sf.flush()
        b=np.frombuffer(sf.get_data(),np.uint8).reshape(h*S,sf.get_stride())[:,:w*S]; o[y0:y1,x0:x1]=(b.reshape(h,S,w,S)>127).mean((1,3))>=th; return o
    def poly(s,P,th=.5,t=.5):
        sg=Px.segs(s._m(P),True,t); A=np.array([q for g in sg for q in g])
        def d(k):
            k.move_to(*sg[0][0])
            for _,b,e,f in sg: k.curve_to(*b,*e,*f)
            k.close_path(); k.fill()
        return s._cov2(A,d,th)
    def taper(s,P,w,th=.45):
        q=Px.pts(s,s._m(P)); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; nr=np.c_[-d[:,1],d[:,0]]
        u=np.linspace(0,1,len(q)); ww=np.interp(u,np.linspace(0,1,len(w)),w)[:,None]/2*s._k(); A=np.vstack([q+nr*ww,(q-nr*ww)[::-1]])
        def d2(k): k.set_fill_rule(C.FILL_RULE_WINDING); k.move_to(*A[0]); [k.line_to(*p) for p in A[1:]]; k.close_path(); k.fill()
        return s._cov2(A,d2,th)
    def line(s,P,closed=False): return Px.line(s,s._m(P),closed)
    def art(s,x,y,rows,pal,clip=None):
        w,h=max(map(len,rows)),len(rows); X,Y=s.P(x+w/2,y+h/2); Px.art(s,int(round(X-w/2)),int(round(Y-h/2)),rows,pal,clip)
    def dot(s,x,y,col,clip=None):
        X,Y=s.P(x,y); i,j=int(round(Y)),int(round(X))
        if 0<=i<s.H and 0<=j<s.W and (clip is None or clip[i,j]): s.rgb[i,j]=hx(col); s.a[i,j]=1
    def disc(s,x,y,r,ry=None): ry=(ry or r)+.24; r=r+.24; return ((s.xx-x)/r)**2+((s.yy-y)/ry)**2<=1.0
    def vol(s,m,pal,k=2,ol=OL,rim=1):
        s.part(m,pal[1],ol); s.put(m&~sh(m,-k,-k),pal[2]); s.put(m&~sh(m,-1,-1),pal[3]); s.put(m&~sh(m,1,1),pal[0]); return m
    def crack(s,P,col=('#ff3a44','#ffd0b8'),clip=None):
        l=s.line(P); s.put(l,col[0],clip)
        if len(P)>2: h=s.line([lerp(P[0],P[1],.5),P[1],lerp(P[1],P[2],.6)]); s.put(h,col[1],clip); s.put(sh(h,0,1)&~h&~l,col[0],clip)
def _art(s,x,y,rows,pal,clip=None):
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch in pal and 0<=y+j<s.H and 0<=x+i<s.W and (clip is None or clip[y+j,x+i]): s.rgb[y+j,x+i]=hx(pal[ch]); s.a[y+j,x+i]=1
Px.art=_art
def lerp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
_s=open('/home/claude/titan/lib.py').read(); _i=_s.index('def placas('); _j=_s.index('def contraluz('); exec(_s[_i:_j].replace('def poner','def _poner'))
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def keys(K,t):
    """interpolacion suave entre poses: K=[(t,{..}),..]"""
    if t<=K[0][0]: return dict(K[0][1])
    for (a,A),(b,B) in zip(K,K[1:]):
        if t<=b:
            u=ease((t-a)/(b-a)); o={}
            for k in set(A)|set(B):
                x,y=A.get(k,B.get(k) if not isinstance(B.get(k),(int,float)) else 0),B.get(k,A.get(k) if not isinstance(A.get(k),(int,float)) else 0)
                o[k]=x+(y-x)*u if isinstance(x,(int,float)) and isinstance(y,(int,float)) and not isinstance(x,bool) else (y if u>=.5 else x)
            return o
    return dict(K[-1][1])
def arco(p,cx,cy,R,a0,a1,w,pal,ol='#2a0610'):
    """tajo: media luna gruesa al centro y afilada en las puntas; pal = (nucleo, claro, base, oscuro)"""
    A=np.radians(np.linspace(a0,a1,26)); n=len(A)
    def banda(k0,k1):
        o=[(cx+math.cos(a)*(R-w*k0*math.sin(math.pi*i/(n-1))**.8),cy+math.sin(a)*(R-w*k0*math.sin(math.pi*i/(n-1))**.8)) for i,a in enumerate(A)]
        q=[(cx+math.cos(a)*(R-w*k1*math.sin(math.pi*i/(n-1))**.8),cy+math.sin(a)*(R-w*k1*math.sin(math.pi*i/(n-1))**.8)) for i,a in enumerate(A)]
        return p.poly([x+(c,) for x in o]+[x+(c,) for x in q[::-1]],.4)
    m=banda(0,1); p.part(m,pal[3],ol); p.put(banda(0,.78),pal[2]); p.put(banda(.04,.5),pal[1]); p.put(banda(.1,.3),pal[0]); return m
