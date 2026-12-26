# ola que revienta hacia la izquierda, en 5 tonos; el juego la pinta con los colores de cada titan (t7Sh). Sale tt7_ola.webp (normal) y tt7_olg.webp (gigante)
import math,sys
from PIL import Image,ImageDraw
G=[(24,)*3,(80,)*3,(136,)*3,(200,)*3,(255,)*3]   # orilla oscura, sombra, color, claro, espuma
def bz(P,n=14):
    o=[]
    for i in range(0,len(P)-3,3):
        a,b,c,d=P[i:i+4]
        for k in range(n+1):
            u=k/n; v=1-u; o.append(tuple(v**3*a[j]+3*v*v*u*b[j]+3*v*u*u*c[j]+u**3*d[j] for j in(0,1)))
    return o
def cuadro(W,H,f,n=8):
    """W x H en pixeles gordos; f = cuadro"""
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); w=f/n*math.tau; X=lambda u:u*W; Y=lambda v:v*H; m=math.sin(w)*.012; m2=math.cos(w)*.012; r=W/84
    p=lambda *L:[(X(a),Y(b)) for a,b in L]
    cres=(.40,.10+m); pun=(.10+m2,.40+m)
    lomo=bz(p((.02,.985),(.20,.97),(.36,.86),(.37,.62),(.37,.45),(.27,.33),(.19+m2,.33),(.15,.33),(.12,.36),pun,(.07,.20+m),(.20,.06+m),cres,(.62,.10),(.70,.40),(.80,.62),(.86,.76),(.93,.90),(.99,.985)))
    d.polygon(lomo,fill=G[2]); 
    # cara de adentro, en sombra
    d.polygon(bz(p((.02,.985),(.20,.97),(.36,.86),(.37,.62),(.37,.45),(.27,.33),(.19+m2,.33),(.32,.30),(.47,.40),(.47,.62),(.47,.84),(.34,.97),(.10,.985))),fill=G[1])
    vt=Image.new('RGBA',(W,H)); d0,d=d,ImageDraw.Draw(vt)
    # vetas que suben por el lomo
    for i in range(7):
        a=(i+f/n)/7; x0=.30+a*.66; h=.985-(1-a)*.62
        L=bz(p((x0,.985),(x0-.02,.985-(.985-h)*.4),(x0-.08*(1-a)-.02,h+.10),(x0-.17*(1-a)-.03,h)),10); d.line(L,fill=G[3] if i%2 else G[1],width=max(1,round((1.6 if i%2 else 1.2)*r)))
    # solo dentro del lomo, no en el hueco
    px,pv=im.load(),vt.load()
    for y in range(H):
        for x in range(W):
            if pv[x,y][3] and px[x,y][:3]==G[2]: px[x,y]=pv[x,y]
    d=d0
    # brillo del labio
    d.line(bz(p((.12+m2,.30+m),(.14,.17+m),(.25,.11+m),(.41,.145+m),(.56,.19),(.63,.40),(.70,.56)),16),fill=G[3],width=max(1,round(2.4*r)))
    # contorno
    S=[(x,y) for x,y in lomo]; d.line(S,fill=G[0],width=max(1,round(1.1*r)))
    # espuma del labio y del pie
    def bol(x,y,q,c=4):
        q=max(1,q*r); x,y=X(x),Y(y); d.ellipse((x-q-1,y-q-1,x+q+1,y+q+1),fill=G[0]) if c==9 else d.ellipse((x-q,y-q,x+q,y+q),fill=G[c])
    F=[(.10,.40,3.4),(.07,.33,3.6),(.09,.25,4.2),(.14,.18,4.4),(.20,.12,4.4),(.27,.085,4),(.35,.075,3.6),(.43,.085,3),(.50,.11,2.2)]
    P=[(.03+i*.052,.965-abs(math.sin(i*1.9+w))*.045,3.1+1.3*math.sin(i*2.3+w)) for i in range(8)]+[(.44+i*.07,.975,1.9+.8*math.sin(i*1.7+w)) for i in range(8)]
    for c in(9,4):
        for i,(x,y,q) in enumerate(F): bol(x+math.sin(w+i)*.008,y+m+math.cos(w+i*1.3)*.012,q+math.sin(w+i*2)*.6,c)
        for x,y,q in P: bol(x,y,q,c)
    for i,(x,y,q) in enumerate(F[1:7]): bol(x+.012,y+.035+m,max(1,q*.45),3)
    # gotas que caen del labio y salpican
    for i in range(7):
        a=(i*.37+f/n)%1; bol(.06+.035*i%.2-.04*a,.44+a*.5,1.5*(1-a*.5),4 if i%2 else 3)
    for i in range(5):
        a=(i*.23+f/n)%1; bol(.12+i*.09-a*.06,.05-math.sin(a*3.1)*.05+.02,1.1,4)
    # fuera del piso: parejo abajo
    return im
def hoja(W,H,out,cols=4,n=8):
    o=Image.new('RGBA',(W*2*cols,H*2*(n//cols)))
    for f in range(n): o.paste(cuadro(W,H,f,n).resize((W*2,H*2),0),(f%cols*W*2,f//cols*H*2))
    o.save(out,lossless=True,quality=80,method=6); return o
if __name__=='__main__':
    D=sys.argv[1]; a=hoja(84,66,D+'/tt7_ola.webp'); b=hoja(124,100,D+'/tt7_olg.webp'); print(a.size,b.size)
