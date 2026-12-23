exec(open('/tmp/fx4/lrlib.py').read())
import sys
io=lambda k:cl(k)**2
lerp=lambda a,b,k:a+(b-a)*k
NOC=[(16,14,62),(44,42,138),(84,96,212),(146,176,255),(214,230,255),WH]
LUN=[(40,52,140),(96,128,226),(170,204,255),(222,238,255),(248,252,255),WH]
GOLD=[(110,54,10),(190,112,22),(240,172,48),(255,218,104),(255,246,196),WH]
JAD=[(4,46,40),(12,104,80),(26,172,118),(112,232,160),(222,255,214),WH]
JT=[(4,60,48),(16,132,92),(48,204,136),(168,246,178),(244,255,226)]
FAR=[(96,12,20),(176,26,30),(232,72,40),(255,158,62),(255,232,140),WH]
NEO=[(255,62,165),(56,226,232),(158,250,54)];NEOD=[(150,16,104),(12,120,158),(66,150,16)];NEOL=[(255,190,228),(206,255,255),(236,255,186)]
TIN=(20,12,34)
def ell(x,y,rx,ry,a=0):
    c,s=cos(a),sin(a);u=(X-x)*c+(Y-y)*s;v=-(X-x)*s+(Y-y)*c;return (u/max(.3,rx))**2+(v/max(.3,ry))**2<1
def pluma(im,x,y,L,a,p,cu=.12):
    """pluma con canon y muescas; (x,y)=centro, a=hacia donde apunta"""
    if L<4:im[ell(x,y,max(1,L*.6),max(.8,L*.25),a)]=p[3];return
    n=14;S1,S2,R=[],[],[]
    for i in range(n+1):
        t=i/n;w=.17*sin(pi*min(1,t*.86+.06))**.75*(1 if i not in(4,9) else .72);b=cu*sin(t*pi);S1.append((t-.5,b-w));S2.append((t-.5,b+w*.85));R.append((t-.5,b))
    f=lambda P_:tr(P_,a,L,x,y);m=pm(f(S1+S2[::-1]));up=pm(f(S1+R[::-1]));st=path(f([(-.72,-.02)]+R[:-2]),max(.6,L*.016));q=line(*f([(-.74,-.02),(-.46,0)]),max(.8,L*.03))
    im[grow(m|q)]=p[0];im[m]=p[2];im[m&up]=p[3];im[q]=p[4]
    if L>12:
        for i in(3,6,9):im[path(f([R[i],(R[i][0]+.1,R[i][1]+(.13 if i%2 else -.15))]),.5)&m]=p[1]
    im[st&(m|q)]=p[4]
def luna(im,x,y,r,a,p,hueco=.80,dx=.42):
    m=cir(x,y,r)&~cir(x+cos(a)*r*dx,y+sin(a)*r*dx,r*hueco);n=((X-x)*-.5-(Y-y)*.85)/r;im[grow(m)]=p[0];im[m]=p[3];im[m&(n>.34)]=p[4];im[m&(n<-.4)]=p[2];return m
def aro(im,x,y,rx,ry,w,c,o=None):
    m=ell(x,y,rx,ry)&~ell(x,y,max(.4,rx-w),max(.4,ry-w*max(.35,ry/max(1,rx))))
    if o:im[grow(m)]=o
    im[m]=c
def piso(im,y):im[int(y):]=G   # nada debajo del suelo
def polvo(im,x,y,j,T,n,R,C,sd=0,g=16,est=1):
    q=random.Random(sd);k=j/T
    if not 0<=k<1:return
    for i in range(n):
        a=q.uniform(0,TAU);d=R*q.uniform(.35,1)*eo(k*1.2);xx=x+cos(a)*d;yy=y+sin(a)*d*.8+g*k*k;vi=q.uniform(.55,1)
        if k>vi:continue
        s=q.uniform(2.5,6)*(1-k/vi)**.6
        if est and i%3==0:im[star(round(xx),round(yy),s*1.7)]=C[i%len(C)]
        else:disc(im,xx,yy,2 if s>3 else 1,C[i%len(C)])
def humo(im,x,y,k,R,C,o,n=9,sd=0,sq=.62,up=6):
    q=random.Random(sd);B=[]
    if not 0<=k<1:return
    for i in range(n):a=i*TAU/n+q.uniform(-.25,.25);d=R*(.25+.85*eo(k))*q.uniform(.7,1);B.append((x+cos(a)*d,y+sin(a)*d*sq-up*k,R*.36*(1-k)**.75*q.uniform(.7,1.1)+.3))
    B=[z for z in B if z[2]>1.5]
    if not B:return
    M=np.zeros((H,W),bool)
    for a,b,r in B:M|=cir(a,b,r)
    im[grow(M)]=o;im[M]=C[1]
    for a,b,r in B:im[cir(a-r*.2,b-r*.25,r*.66)]=C[0]
def salva(nm,w,h,n,fn,z=1,fade=9,cols=10):
    size(w,h);S=type('S',(),{})();S.p=Sp(sum(map(ord,nm)));S.f=Fire();fr=[]
    for f in range(n):
        im=new();fn(im,f,S);S.p.draw(im);dissolve(im,(f-(n-fade-1))/fade);fr.append(im)
    game(nm,fr,cols,z);return fr
def ver(fr,Q,c,z,o='/tmp/fx4/v.png'):
    h,w=fr[0].shape[:2];O=Image.new('RGB',(w*z*c,h*z*-(-len(Q)//c)),(96,104,126))
    for i,j in enumerate(Q):
        a=np.dstack([fr[j],np.where((fr[j]==np.array(G)).all(2),0,255).astype(np.uint8)]);q=Image.fromarray(a,'RGBA').resize((w*z,h*z),0);O.paste(q,(i%c*w*z,i//c*h*z),q);ImageDraw.Draw(O).text((i%c*w*z+2,i//c*h*z+1),str(j),fill=(255,255,0))
    O.save(o)
