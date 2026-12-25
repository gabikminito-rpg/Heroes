"""Ulti de Brisa (Limited): huracan de pantalla completa, dibujado a su tamaño real (no es el viejo estirado).
python3 brisa_u.py salida.webp  -> 104 cuadros de 260x300 a 22 por segundo; pega en 1.2 1.62 2.05 2.47 2.9 3.44"""
import numpy as np,sys,math
from PIL import Image
W,H,N,FPS,CO=260,300,104,22,10;CX,YB=130,276
Y,X=np.mgrid[0:H,0:W].astype(np.float32);TAU=2*math.pi
BAY=np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16,(H//4+1,W//4+1))[:H,:W]
rg=np.random.default_rng(7);NOI=rg.random((H,W))
PAL=np.array([(22,30,92),(32,62,158),(46,112,214),(92,172,246),(168,220,255),(232,248,255),(255,255,255)],np.uint8)
LIN=(16,34,110)
def tile(h,w,sy,sx):
    a=rg.random((h,w));F=np.fft.fft2(a);fy=np.fft.fftfreq(h)[:,None];fx=np.fft.fftfreq(w)[None];a=np.fft.ifft2(F*np.exp(-2*math.pi**2*((fy*sy)**2+(fx*sx)**2))).real
    r=np.argsort(np.argsort(a.ravel())).reshape(h,w)/(h*w);return r
T1=tile(256,256,2.6,17);T2=tile(256,256,1.3,7);T3=tile(256,256,7,7)
def smp(T,v,u):
    v=(v*256)%256;u=(u*256)%256;v0=v.astype(int)%256;u0=u.astype(int)%256;return T[v0,u0]
def put(im,m,c):im[m,:3]=c;im[m,3]=255
def ton(im,m,val,lo=0,hi=6):
    n=hi-lo+1;l=np.clip(np.floor(val*n+(BAY-.47)*.9),0,n-1).astype(int)+lo;im[m,:3]=PAL[l[m]];im[m,3]=255
def grow(m):
    o=m.copy();o[1:]|=m[:-1];o[:-1]|=m[1:];o[:,1:]|=m[:,:-1];o[:,:-1]|=m[:,1:];return o
eo=lambda k:1-(1-min(1,max(0,k)))**3
ss=lambda k:(lambda q:q*q*(3-2*q))(min(1,max(0,k)))
HIT=[1.2,1.62,2.05,2.47,2.9,3.44]
BOL=[(rg.uniform(-1,1),rg.uniform(.55,1),rg.uniform(0,TAU)) for _ in range(26)]
DEB=[(rg.random(),rg.uniform(.08,.95),rg.uniform(1.12,1.5),int(rg.integers(2,5))) for _ in range(34)]
def cinta(im,cx,cy,rx,ry,a0,L,w,fr,c=(255,255,255)):
    """cinta de viento sobre una elipse; fr=1 solo la mitad de enfrente, 0 la de atras"""
    n=int(rx*L*1.4)+8
    for i in range(n):
        s=i/n;a=a0+L*s
        if (math.sin(a)>=0)!=bool(fr):continue
        z=w*math.sin(math.pi*s)**.7;x=cx+math.cos(a)*rx;y=cy+math.sin(a)*ry-s*4;h=max(1,round(z))
        x0,y0=int(round(x)),int(round(y-h/2))
        for dy in range(-1,h+1):
            yy=y0+dy
            if 0<=yy<H and 0<=x0<W-1:im[yy,x0:x0+2]=(*(LIN if dy in(-1,h) else c if dy<h*.6 else (168,220,255)),255)
def cuadro(f):
    t=f/FPS;im=np.zeros((H,W,4),np.uint8);g=eo(t/.95);golpe=max([0]+[1-(t-h)/.22 for h in HIT if 0<=t-h<.22]);fin=t-HIT[-1]
    top=YB-238*g;alto=max(8,YB-top);A=(.35+.65*ss(t/1.15))*(1+.04*golpe)*(1+.07*ss(fin/.18) if fin>0 else 1)*.97;spin=t*2.1
    u=np.clip((YB-Y)/alto,0,1)
    eje=lambda q:CX+np.sin(q*2.6-t*3.6)*13*q*(1-.35*q)*(1.25-g*.25)+np.sin(q*5+t*5)*3*q
    ond=smp(T2,u*.9+.13,np.full_like(u,t*.35))-.5
    rad=lambda q:(9+13*q+88*q**2.1)*A
    ax=eje(u);r=rad(u)*(1+.34*ond*(1-u*.55))+2.2*np.sin(u*30-t*13)*(1-u*.5)+1
    mr=float(rad(np.float32(1)));mx=float(eje(np.float32(1)));my=top+0.;ey=mr*.17+3
    # cintas y basura que pasan por atras
    AN=[(.20,1.75,0,2.2,5),(.42,1.5,2.1,2.0,6),(.64,1.32,4.2,1.9,7),(.83,1.16,1.1,1.7,7)]
    def cintas(fr):
        for q,k,p,L,w in AN:
            e=ss((t-.45-q*.5)/.35)*(1-ss((fin-.1)/.35))
            if e<=.05:continue
            R=float(rad(np.float32(q)))*k+10;y=YB-alto*q;x=float(eje(np.float32(q)))
            for o in(0,math.pi):cinta(im,x,y,R*(.7+.3*e),R*.2+3,p+o+t*(9-q*3),L*e,w*e,fr)
    def basura(fr):
        for a,q,k,s in DEB:
            if q>g*1.02 or t<.35 or fin>.5:continue
            w=a*TAU+t*(8.5-q*3.4)+q*5
            if (math.sin(w)>=0)!=bool(fr):continue
            R=float(rad(np.float32(q)))*k+7;x=int(float(eje(np.float32(q)))+math.cos(w)*R);y=int(YB-alto*q+math.sin(w)*R*.2)
            if 1<=x<W-6 and 1<=y<H-6:im[y-1:y+s+1,x-1:x+s+1]=(*LIN,255);im[y:y+s,x:x+s]=(*((232,248,255) if s<4 else (92,172,246)),255);im[y,x:x+s]=(255,255,255,255)
    cintas(0);basura(0)
    # cuerpo
    nx=(X-ax)/np.maximum(r,1);cu=(np.abs(nx)<1)&(Y<=YB)&(Y>=my);ph=np.arcsin(np.clip(nx,-1,1))/TAU
    q=1.35*u**.75;val=.56*smp(T1,q*1.05-ph*.30,ph+spin*.55+q*.5)+.28*smp(T2,q*1.6-ph*.45,ph*1.5+spin*.8)
    luz=np.cos((nx+.38)*1.25);val=val*.95+.36*np.clip(luz,0,1)-.13-.18*np.clip(nx-.45,0,1)
    rot=smp(T2,q*.8-ph*.2+.4,ph+spin*.6);can=np.abs(((u**.72*6.2-ph*2.2-t*2.3+(rot-.5)*.55)%1)-.5);gr=np.clip((smp(T1,q*.7+.2,ph+spin*.55)-.38)*1.9,0,1)   # surcos rotos, de grueso disparejo
    val=np.where(can<.085*gr,val*.22,np.where(can<.085*gr+.10*gr,val+.26,val));val=val+.10*golpe
    ton(im,cu,np.clip(val,0,.999));b=grow(cu)&~cu;put(im,b&(Y<=YB+1),LIN)
    # boca: labio claro y remolino adentro
    ex,yy=(X-mx),(Y-my);ang=np.arctan2(yy/ey,ex/mr);wob=1+.035*np.sin(ang*3+t*7)+.03*np.sin(ang*5-t*9);d=np.hypot(ex/mr,yy/ey)/wob
    lab=d<1.05;put(im,grow(grow(lab))&~lab,LIN);ton(im,lab,np.clip(.78+.3*(smp(T2,d*.2,ang/TAU+spin)-.4)+.08*golpe,0,.999),2)
    de=d<.84;esp=((ang/TAU*3+np.log(np.maximum(d,.03))*1.25+t*2.4)%1);v=.10+.30*(esp<.26)+.16*(esp<.12)+.42*np.clip(d-.45,0,1)*(yy>0);ton(im,de,np.clip(v,0,.999),0,5)
    ojo=d<.13;put(im,ojo,(12,14,52))
    # nubes de polvo en el piso
    k=ss((t-.15)/.5)*(1-ss((fin-.35)/.5))
    if k>0:
        for a,s,p in sorted(BOL,key=lambda z:z[1]):
            R=(5+9*s*(1-.45*abs(a)))*k*(1+.12*math.sin(t*9+p))*(1+.25*golpe);x=CX+a*84*k+math.sin(t*6+p)*4;y=YB+6-R*.35+(1-abs(a))*8;m=np.hypot(X-x,Y-y)
            c=m<R;put(im,(m<R+1.3)&~c,(32,62,158));ton(im,c,np.clip(.78-((X-x)*.45+(Y-y)*.8)/R*.42,0,.999),2,5)
    cintas(1);basura(1)
    # ondas de aire al ras del piso en cada golpe
    for h in HIT:
        e=t-h
        if 0<=e<.36:
            p=e/.36;z=np.hypot((X-CX)/((40+88*eo(p))*(1.15 if h==HIT[-1] else 1)),(Y-YB-4)/(9+13*eo(p)));w=.11*(1-p)+.02;m=(np.abs(z-1)<w)&((p<.55)|(NOI<1.5-p*1.3));put(im,grow(m)&~m,LIN);put(im,m,(255,255,255) if p<.4 else (168,220,255))
    if 0<=fin<.045:m=im[...,3]>0;put(im,m,(255,255,255));put(im,grow(grow(m))&~m,(46,112,214))   # un solo cuadro blanco, al final
    if fin>.38:                                                         # se deshace en girones que suben
        p=(fin-.38)/.85;z=.45*smp(T3,(Y+t*70)/190,(X+Y*.4)/190)+.35*smp(T1,(Y+t*50)/120,X/260+t*.2)+.2*NOI;im[z<p*1.08]=0
    return im
if __name__=='__main__':
    r=math.ceil(N/CO);o=np.zeros((H*r,W*CO,4),np.uint8);F=[]
    for f in range(N):q=cuadro(f);o[f//CO*H:f//CO*H+H,f%CO*W:f%CO*W+W]=q;F.append(q)
    Image.fromarray(o).save(sys.argv[1],lossless=True,quality=90,method=4);import os;print(o.shape,os.path.getsize(sys.argv[1])//1024,'KB')
    if len(sys.argv)>2:
        c=Image.new('RGBA',(W*8,H*2),(90,75,60,255))
        for j,f in enumerate((5,12,20,27,36,46,55,64,70,76,77,80,84,88,94,100)):c.alpha_composite(Image.fromarray(F[f]),(j%8*W,j//8*H))
        c.convert('RGB').save(sys.argv[2])
