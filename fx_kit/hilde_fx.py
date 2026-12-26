"""efectos de Hilde, Dark Knight (pixel art por codigo, 1 pixel = 1 pixel del juego).  python3 hilde_fx.py -> game/hx_<k>.webp
   s = charco con manos de sombra que jalan · c = corte grande de la habilidad · u = 6 cortes que crecen y el corte final · g = chispas al pegar"""
import os,sys,subprocess
TAM=dict(s=(150,120,46),c=(260,150,22),u=(300,250,74),g=(90,80,12))
if __name__=='__main__' and sys.argv[1:2]!=['-1']:
    a=os.path.dirname(os.path.abspath(__file__));os.makedirs(a+'/game',exist_ok=True)
    for k in sys.argv[1:] or TAM:subprocess.run([sys.executable,os.path.abspath(__file__),'-1',k],check=True,cwd=a,env={**os.environ,'SZ':'%d,%d'%TAM[k][:2]})
elif __name__=='__main__':
    import math,random
    K=sys.argv[2];exec(open('kit.py').read());size(*TAM[K][:2]);exec(open('tajo.py').read())
    N=TAM[K][2];MOR=[(44,16,96),(96,40,180),(156,84,236),(212,164,255),(250,240,255)];NEG=(8,5,14);FI=(112,58,204)
    def elip(cx,cy,rx,ry):return ((X-cx)/max(.5,rx))**2+((Y-cy)/max(.5,ry))**2<=1
    def charcoo(im,cx,cy,rx,f):
        if rx<3:return
        w=rx*(1+.05*np.sin(np.arctan2(Y-cy,X-cx)*7+f*.35));m=((X-cx)/w)**2+((Y-cy)/(w*.2))**2<=1;im[grow(grow(m))]=MOR[1];im[grow(m)]=MOR[0];im[m]=NEG
        r2=((X-cx)/w)**2+((Y-cy)/(w*.2))**2;im[m&(np.abs(r2-.45-.08*np.sin(f*.3))<.05)]=MOR[0]
    def linea(pts,w):
        m=np.zeros((H,W),bool)
        for (a,b),(c,d),w0,w1 in zip(pts,pts[1:],w,w[1:]):
            n=int(max(2,math.hypot(c-a,d-b)*1.5))
            for i in range(n+1):
                t=i/n;x,y,r=a+(c-a)*t,b+(d-b)*t,w0+(w1-w0)*t;x0,x1,y0,y1=int(max(0,x-r-1)),int(min(W,x+r+2)),int(max(0,y-r-1)),int(min(H,y+r+2))
                if x0<x1 and y0<y1:m[y0:y1,x0:x1]|=np.hypot(X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y)<=r
        return m
    def mano(im,bx,by,h,inc,cierra,sd,f):
        """brazo de sombra que sale del charco con garra; cierra 0 abierta..1 cerrada"""
        if h<4:return
        ond=lambda t:math.sin(t*3+f*.28+sd)*3.2*t;P_=[(bx+inc*h*t*t+ond(t),by-h*t) for t in(0,.25,.5,.75,1)];m=linea(P_,(5.2,4.2,3.6,3.3,3.6));x,y=P_[-1];di=math.atan2(P_[-1][1]-P_[-2][1],P_[-1][0]-P_[-2][0])
        m|=np.hypot(X-x,Y-y)<=4.6
        for q in(-1,-.42,.12,.62,1.15):
            a=di+q*(.95-.35*cierra);l=11 if abs(q)<1.1 else 8;kx,ky=x+math.cos(a)*l*.6,y+math.sin(a)*l*.6;b=a+(1.7 if q>0 else 1.5)*cierra*(-1 if q>0 else 1)*.9;m|=linea([(x,y),(kx,ky),(kx+math.cos(b)*l*.75,ky+math.sin(b)*l*.75)],(2.4,1.8,.5))
        im[grow(m)]=FI;im[m]=NEG;im[m&~np.roll(m,1,1)]=MOR[0]
    fr=[]
    for j in range(N):
        im=new()
        if K=='s':                                  # 0-6 se abre, 5-12 salen las manos, 12-30 jalan hacia la izquierda, 30-40 se hunden
            cx,cy=75,104;a=eo(min(1,j/7))*(1 if j<36 else max(0,1-(j-36)/9));charcoo(im,cx,cy,58*a,j)
            for i,(dx,hh,s0) in enumerate(((-38,46,3),(34,52,5),(-14,66,4),(14,60,6),(-2,40,8))):
                t=(j-s0)/7;h=hh*eo(max(0,min(1,t)))*(1 if j<30 else max(0,1-(j-30)/8));ci=max(0,min(1,(j-13)/4));mano(im,cx+dx,cy+(2 if i%2 else -2),h,-.05*np.sign(dx)-.42*ci,ci,i*1.7,j)
            b=elip(cx,cy+3,58*a,9*a)&(Y>cy+4);
            if a>.2:im[b&((im==np.array(FI)).all(2))]=NEG
            q=random.Random(5)
            for i in range(20):
                t0=q.uniform(2,34);u=(j-t0)/12;x=cx+q.uniform(-56,56);
                z=q.uniform(24,62)
                if 0<=u<1:im[np.hypot(X-x-math.sin(u*5+i)*3,Y-cy+u*z)<=2.2*(1-u)+.6]=MOR[1+i%3]
        elif K=='c':tajo(im,('arc',130,84,96,2.9,-.55,.42),j,N,MOR,w=46,sd=4,hold=.34)
        elif K=='u':                                # 6 cortes que van creciendo y el gigante
            L=[((150,120),-.55,100),((150,120),.6,120),((150,118),-1.15,132),((150,120),.12,146),((150,118),1.05,156),((150,120),-.3,172)]
            for i,((x,y),an,l) in enumerate(L):
                c_,s_=math.cos(an),math.sin(an);d=1 if i%2 else -1
                tajo(im,('line',x-c_*l*.5*d,y-s_*l*.5*d,x+c_*l*.5*d,y+s_*l*.5*d),j-i*6,16,MOR,w=16+i*3.2,sd=i+3,hold=.38,fle=10,chi=12)
            tajo(im,('arc',150,128,112,2.6,-1.5,.86),j-46,28,MOR,w=64,sd=21,hold=.36,fle=26,chi=30)
        else:
            q=random.Random(2);k=j/N
            for i in range(9):
                a=i/9*TAU+q.uniform(-.25,.25);r0=6+30*eo(k*1.3);l=16*(1-k)*q.uniform(.6,1.2);m=linea([(45+math.cos(a)*r0,40+math.sin(a)*r0*.85),(45+math.cos(a)*(r0+l),40+math.sin(a)*(r0+l)*.85)],(2.6*(1-k)+.3,.4));im[grow(m)]=MOR[1];im[m]=MOR[4 if i%2 else 3]
            if j<4:
                m=np.hypot(X-45,(Y-40))<=13-j*3;im[grow(m)]=MOR[2];im[m]=MOR[4]
        fr.append(im)
    game('hx_'+K,fr,10);chk('hx_'+K,fr,10,1);os.replace('ck_hx_'+K+'.png','/tmp/hi/x_'+K+'.png')
