# motor de los 72 titanes: el mismo pixel art de lib2 (curvas -> pixeles duros), con el lienzo empacado para que dibuje rapido
import sys,math,os
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.dirname(AQ),'/home/claude/titan']
import numpy as np, cairocffi as C, colorsys
from PIL import Image
from contextlib import contextmanager
import eng
from eng import dil,ero,sh
S=5; OL='#17121a'; c='c'; SU=147; TAU=2*math.pi
_h={}
def h32(s):
    v=_h.get(s)
    if v is None: v=_h[s]=np.uint32(int(s[1:3],16)|int(s[3:5],16)<<8|int(s[5:7],16)<<16)
    return v
def lerp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
_T={}
def _u60(k):
    if k not in _T:
        u=np.linspace(0,1,k)[:,None]; _T[k]=np.hstack([(1-u)**3,3*(1-u)**2*u,3*(1-u)*u*u,u**3])
    return _T[k]
class T:
    def __init__(s,W,H,ox,oy):
        s.W,s.H,s.ox,s.oy=W,H,ox,oy; s.px=np.zeros((H,W),np.uint32); s.a=np.zeros((H,W),bool); s.M=np.eye(2); s.v=np.array([ox,oy],float)
    @contextmanager
    def tf(s,piv=(0,0),rot=0,mv=(0,0),esc=1):
        o=(s.M,s.v)
        if rot or mv[0] or mv[1] or esc!=1:
            sx,sy=esc if isinstance(esc,tuple) else (esc,esc); a=math.radians(rot); R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])@np.diag([sx,sy])
            q=np.array(piv,float); t=q+np.array(mv,float)-R@q; s.v=s.M@t+s.v; s.M=s.M@R
        try: yield s
        finally: s.M,s.v=o
    def esp(s,cx=80): return s.tf((cx,0),0,(0,0),(-1,1))      # espejo
    def P(s,x,y): r=s.M@np.array([x,y],float)+s.v; return r[0],r[1]
    def inv(s,x0,y0,x1,y1):
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(float); I=np.linalg.inv(s.M); X=xx-s.v[0]; Y=yy-s.v[1]; return I[0,0]*X+I[0,1]*Y,I[1,0]*X+I[1,1]*Y
    @property
    def xx(s): return s.inv(0,0,s.W,s.H)[0]
    @property
    def yy(s): return s.inv(0,0,s.W,s.H)[1]
    def _m(s,P): return [tuple(s.M@np.array(p[:2],float)+s.v)+tuple(p[2:]) for p in P]
    def _k(s): return math.sqrt(abs(np.linalg.det(s.M)))
    def _cov(s,A,dr,th):
        x0=max(0,int(np.floor(A[:,0].min()))-1); y0=max(0,int(np.floor(A[:,1].min()))-1); x1=min(s.W,int(np.ceil(A[:,0].max()))+1); y1=min(s.H,int(np.ceil(A[:,1].max()))+1); o=np.zeros((s.H,s.W),bool)
        if x1<=x0 or y1<=y0: return o
        w,h=x1-x0,y1-y0; sf=C.ImageSurface(C.FORMAT_A8,w*S,h*S); k=C.Context(sf); k.scale(S,S); k.translate(-x0,-y0); k.set_antialias(C.ANTIALIAS_NONE); dr(k); sf.flush()
        b=np.frombuffer(sf.get_data(),np.uint8).reshape(h*S,sf.get_stride())[:,:w*S]; o[y0:y1,x0:x1]=(b.reshape(h,S,w,S)>127).mean((1,3))>=th; return o
    def poly(s,P,th=.5,t=.5):
        sg=eng.Px.segs(s._m(P),True,t); A=np.array([q for g in sg for q in g])
        def d(k):
            k.move_to(*sg[0][0])
            for _,b,e,f in sg: k.curve_to(*b,*e,*f)
            k.close_path(); k.fill()
        return s._cov(A,d,th)
    def cur(s,P,k=24,closed=False):
        U=_u60(k); return np.vstack([U@np.array(g) for g in eng.Px.segs(P,closed)])
    def taper(s,P,w,th=.45):
        q=s.cur(s._m(P)); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; nr=np.c_[-d[:,1],d[:,0]]
        u=np.linspace(0,1,len(q)); ww=np.interp(u,np.linspace(0,1,len(w)),w)[:,None]/2*s._k(); A=np.vstack([q+nr*ww,(q-nr*ww)[::-1]])
        def d2(k): k.set_fill_rule(C.FILL_RULE_WINDING); k.move_to(*A[0]); [k.line_to(*p) for p in A[1:].tolist()]; k.close_path(); k.fill()
        return s._cov(A,d2,th)
    def line(s,P,closed=False):
        M_=s._m(P); L=max([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(M_,M_[1:]+M_[:1])]+[1]); q=np.floor(s.cur(M_,min(400,max(40,int(L*1.6)//20*20+20)),closed)).astype(int); q=q[np.r_[True,(np.diff(q,axis=0)!=0).any(1)]].tolist(); i=1
        while i<len(q)-1:
            a,b,e=q[i-1],q[i],q[i+1]
            if (a[0]==b[0] or a[1]==b[1]) and (e[0]==b[0] or e[1]==b[1]) and a[0]!=e[0] and a[1]!=e[1]: q.pop(i)
            else: i+=1
        m=np.zeros((s.H,s.W),bool)
        for x,y in q:
            if 0<=x<s.W and 0<=y<s.H: m[y,x]=1
        return m
    def disc(s,x,y,r,ry=None):
        ry=(ry or r)+.24; r=r+.24; q=s._m([(x-r,y-ry),(x+r,y-ry),(x-r,y+ry),(x+r,y+ry)]); X=[a[0] for a in q]; Y=[a[1] for a in q]
        x0,y0,x1,y1=max(0,int(min(X))-1),max(0,int(min(Y))-1),min(s.W,int(max(X))+2),min(s.H,int(max(Y))+2); o=np.zeros((s.H,s.W),bool)
        if x1>x0 and y1>y0: xx,yy=s.inv(x0,y0,x1,y1); o[y0:y1,x0:x1]=((xx-x)/r)**2+((yy-y)/ry)**2<=1.0
        return o
    def caja(s,x0,y0,x1,y1): return s.poly([(x0,y0,c),(x1,y0,c),(x1,y1,c),(x0,y1,c)])
    def put(s,m,col,clip=None):
        if clip is not None: m=m&clip
        np.copyto(s.px,h32(col),where=m); s.a|=m; return m
    def part(s,m,col,ol=OL,clip=None):
        if ol:
            o=dil(m)&~m
            if clip is not None: o&=clip
            s.put(o,ol)
        return s.put(m,col)
    def vol(s,m,pal,k=2,ol=OL):
        s.part(m,pal[1],ol); s.put(m&~sh(m,-k,-k),pal[2]); s.put(m&~sh(m,-1,-1),pal[3]); s.put(m&~sh(m,1,1),pal[0]); return m
    def dot(s,x,y,col,clip=None):
        X,Y=s.P(x,y); i,j=int(round(Y)),int(round(X))
        if 0<=i<s.H and 0<=j<s.W and (clip is None or clip[i,j]): s.px[i,j]=h32(col); s.a[i,j]=1
    def ln(s,P,col,clip=None,w=None): return s.put(s.taper(P,w) if w else s.line(P),col,clip)
    def cambia(s,m,D):
        """cambia colores dentro de la mascara (degradados del pelo)"""
        q=s.px.copy()
        for a,b in D.items(): s.px[m&(q==h32(a))]=h32(b)
    def arr(s):
        o=np.zeros((s.H,s.W,4),np.uint8); o[...,0]=s.px&255; o[...,1]=(s.px>>8)&255; o[...,2]=(s.px>>16)&255; o[...,3]=s.a*255; o[~s.a]=0; return o
    def img(s): return Image.fromarray(s.arr(),'RGBA')
# ---- colores: de un color base saca (luz, base, sombra, linea) con el tono corrido, como a mano
def R4(b,k=1.,frio=.03):
    r,g,bb=[int(b[i:i+2],16)/255 for i in(1,3,5)]; h,l,s=colorsys.rgb_to_hls(r,g,bb)
    def m(dl,dh,ds):
        H=(h+dh)%1; L=max(.04,min(.985,dl)); q=colorsys.hls_to_rgb(H,L,max(0,min(1,s*ds))); return '#%02x%02x%02x'%tuple(int(round(v*255)) for v in q)
    d=frio if .08<h<.7 else -frio
    return (m(l+(1-l)*.45*k,-d*.6,1.05),b,m(l*.70,d*.7,1.0),m(l*.40,d*1.3,1.0))
def mz(a,b,u): A=[int(a[i:i+2],16) for i in(1,3,5)]; B=[int(b[i:i+2],16) for i in(1,3,5)]; return '#%02x%02x%02x'%tuple(int(round(x+(y-x)*u)) for x,y in zip(A,B))
def keys(K,t):
    if t<=K[0][0]: return dict(K[0][1])
    for (a,A),(b,B) in zip(K,K[1:]):
        if t<=b:
            u=ease((t-a)/(b-a)); return {k:A.get(k,0)+(B.get(k,0)-A.get(k,0))*u for k in set(A)|set(B)}
    return dict(K[-1][1])
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
