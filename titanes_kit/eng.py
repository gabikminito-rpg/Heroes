# Motor chiquito de pixel art: curvas -> pixeles duros, sin difuminar
import numpy as np, cairocffi as C
from PIL import Image
S=8
class Px:
    def __init__(s,W,H):
        s.W,s.H=W,H; s.rgb=np.zeros((H,W,3),np.uint8); s.a=np.zeros((H,W),bool)
    def _cov(s,draw,th):
        sf=C.ImageSurface(C.FORMAT_A8,s.W*S,s.H*S); c=C.Context(sf); c.scale(S,S); c.set_antialias(C.ANTIALIAS_NONE)
        draw(c); sf.flush()
        b=np.frombuffer(sf.get_data(),np.uint8).reshape(s.H*S,sf.get_stride())[:,:s.W*S]
        return (b.reshape(s.H,S,s.W,S)>127).mean((1,3))>=th
    @staticmethod
    def segs(P,closed=True,t=.5):
        n=len(P); out=[]
        c=[len(p)>2 for p in P]; q=[np.array(p[:2],float) for p in P]
        def tan(i,side):
            if c[i]: return None
            if not closed and (i==0 or i==n-1): return None
            return (q[(i+1)%n]-q[i-1])*t
        for i in range(n if closed else n-1):
            j=(i+1)%n; a,b=q[i],q[j]; L=np.linalg.norm(b-a)+1e-6
            ta,tb=tan(i,1),tan(j,0)
            def lim(v): 
                m=np.linalg.norm(v); return v if m<L*1.1 else v*(L*1.1/m)
            ta=(b-a)*.6 if ta is None else lim(ta); tb=(b-a)*.6 if tb is None else lim(tb)
            out.append((a,a+ta/2.2,b-tb/2.2,b))
        return out
    def poly(s,P,th=.5,t=.5):
        def d(c):
            sg=s.segs(P,True,t); c.move_to(*sg[0][0])
            for _,b,e,f in sg: c.curve_to(*b,*e,*f)
            c.close_path(); c.fill()
        return s._cov(d,th)
    def pts(s,P,closed=False,k=60):
        r=[]
        for a,b,e,f in s.segs(P,closed):
            u=np.linspace(0,1,k)[:,None]; r.append((1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*e+u**3*f)
        return np.vstack(r)
    def taper(s,P,w,th=.45):
        q=s.pts(P); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; nrm=np.c_[-d[:,1],d[:,0]]
        u=np.linspace(0,1,len(q)); ww=np.interp(u,np.linspace(0,1,len(w)),w)[:,None]/2
        A=np.vstack([q+nrm*ww,(q-nrm*ww)[::-1]])
        def dr(c):
            c.set_fill_rule(C.FILL_RULE_WINDING); c.move_to(*A[0]); [c.line_to(*p) for p in A[1:]]; c.close_path(); c.fill()
        return s._cov(dr,th)
    def line(s,P,closed=False):
        q=s.pts(P,closed,120); cells=[]
        for x,y in q:
            k=(int(np.floor(x)),int(np.floor(y)))
            if not cells or cells[-1]!=k: cells.append(k)
        i=1
        while i<len(cells)-1:
            a,b,c=cells[i-1],cells[i],cells[i+1]
            if (a[0]==b[0] or a[1]==b[1]) and (c[0]==b[0] or c[1]==b[1]) and a[0]!=c[0] and a[1]!=c[1]: cells.pop(i)
            else: i+=1
        m=np.zeros((s.H,s.W),bool)
        for x,y in cells:
            if 0<=x<s.W and 0<=y<s.H: m[y,x]=1
        return m
    def put(s,m,col,clip=None):
        if clip is not None: m=m&clip
        s.rgb[m]=hx(col); s.a|=m; return m
    def part(s,m,col,ol='#17121a',clip=None):
        if ol: 
            o=dil(m)&~m
            if clip is not None: o&=clip
            s.put(o,ol)
        return s.put(m,col)
    def art(s,x,y,rows,pal,clip=None):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch in pal:
                    if clip is None or clip[y+j,x+i]: s.rgb[y+j,x+i]=hx(pal[ch]); s.a[y+j,x+i]=1
    def img(s):
        return Image.fromarray(np.dstack([s.rgb,s.a.astype(np.uint8)*255]),'RGBA')
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def dil(m,k=1,diag=False):
    for _ in range(k):
        r=m.copy(); r[1:]|=m[:-1]; r[:-1]|=m[1:]; r[:,1:]|=m[:,:-1]; r[:,:-1]|=m[:,1:]
        if diag: r[1:,1:]|=m[:-1,:-1]; r[:-1,:-1]|=m[1:,1:]; r[1:,:-1]|=m[:-1,1:]; r[:-1,1:]|=m[1:,:-1]
        m=r
    return m
def ero(m,k=1): return ~dil(~m,k)
def sh(m,dx,dy):
    r=np.zeros_like(m); H,W=m.shape
    r[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]=m[max(0,-dy):H+min(0,-dy),max(0,-dx):W+min(0,-dx)]; return r
