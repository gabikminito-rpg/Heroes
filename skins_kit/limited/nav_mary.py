"""efectos de Mary "Ángel del árbol": reusa el motor de fx_kit/mr.py con paleta de Navidad. python3 nav_mary.py a|s|b|u [cuadros]
a = estrella con nieve · s = rayo de la estrella de Belén · b = Nochebuena (escenario) · u = ángel de luz: 3 tajos (rojo, verde y oro) y columna dorada. Mismos cuadros y golpes que la original"""
import os,sys
AQ=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('FXKIT') or next(p for p in (os.path.join(AQ,'..','..','fx_kit'),'/home/claude/heroes/fx_kit') if os.path.isdir(p));CUAL=sys.argv[1]
_a=sys.argv;sys.argv=sys.argv[:1];os.chdir(KIT)
exec(open('mr.py').read().split("if __name__=='__main__':")[0]);_K=open('kit.py').read();NEG=(12,4,20)
i=_K.index('def estrella(');exec(_K[i:_K.index('def rayo_pts(')]);exec(_K[_K.index('def ruido('):_K.index('def suave(')].replace('_T[','_TT[')) if 0 else None
_TT=np.random.default_rng(11).random((64,64))
def ruido(x,y,sd=0):
    x=x+sd*7.31;y=y+sd*3.77;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v);g=lambda a,b:_TT[(yi+b)%64,(xi+a)%64]
    return (g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v
fbm=lambda x,y,sd=0:.64*ruido(x,y,sd)+.36*ruido(x*2.1,y*2.1,sd+5)
exec(_K[_K.index('def eclipse('):_K.index('def _ala(')]);sys.argv=_a
GOLD0=GOLD
exec(open(os.path.join(AQ,'navfx.py')).read())
EC=[(120,56,8),(214,128,24),(255,190,52),(255,234,140),(255,216,96),(90,70,60)]
MG=[(110,14,34),(196,34,56),(240,86,92),(255,196,120),(255,240,206),WH]
NG=[(255,176,52),(255,214,96),(255,238,160),(255,250,214),WH,WH]
CR_=[(96,8,28),(196,28,48),(246,78,86),(255,190,170),(255,246,236)];VI_=[(8,56,36),(22,118,68),(60,184,104),(170,240,170),(240,255,232)]
FEA[:]=[(70,90,150),(150,178,226),(210,228,250),(246,250,255),WH,WH];AG[:]=[(130,14,36),(214,44,60),(255,110,110),(255,226,206),WH,WH]
CIEL[:]=[(8,12,40),(14,24,70),(22,42,104),(34,72,142),(52,116,176),(96,176,206),(170,226,214),(255,240,190)]
NUB[:]=[(40,58,120),(92,122,188),(158,190,234),(222,238,255),WH,WH]
LZ[:]=[(206,128,34),(255,206,104),(255,236,176),(255,250,232),WH]
AZ_=[(120,60,20),(236,190,110),(255,232,176),(255,250,232),WH]
AZ[:]=AZ_
CEL,ROS,ORO=CR_,VI_,[(150,70,10),(230,140,26),(255,200,70),(255,240,160),(255,255,240)]
_halo=halo
def halo(im,x,y,r_,p,w=2.6,sq=.32):   # corona de acebo en vez de aureola
    for i in range(18):a=i*TAU/18;q=cir(x+cos(a)*r_,y+sin(a)*r_*sq,max(1.6,r_*.20));im[grow(q)]=VD[0];im[q]=VD[1]
    for i in range(18):a=i*TAU/18+.15;disc(im,x+cos(a)*r_,y+sin(a)*r_*sq-1,1,VD[2] if i%3 else (240,60,80))
def solnegro(im,x,y,R,f,g=1.,sq=1.,ray=1):   # estrella de Navidad con destellos
    R*=g*1.35
    if R<2:return
    if ray:
        for i in range(12):
            b=i*TAU/12+f*.03;L=R*(1.65+.35*sin(f*.32+i*2.1)) if i%2 else R*(1.40+.2*sin(f*.4+i));w=R*.10;m=pm([(x+cos(b)*L,y+sin(b)*L*sq),(x+cos(b+1.57)*w+cos(b)*R*.5,y+(sin(b+1.57)*w+sin(b)*R*.5)*sq),(x+cos(b-1.57)*w+cos(b)*R*.5,y+(sin(b-1.57)*w+sin(b)*R*.5)*sq)]);im[grow(m)]=EC[1];im[m]=EC[2] if i%2 else EC[3]
    est5(im,x,y,R*1.18,.16*sin(f*.35),OO,.48)
    glint(im,x-R*.4,y-R*.45*sq,max(3,R*.36),(EC[2],GOLD[4]))
# ---- basico: orbe de eclipse
def h_(im,f,S,cx,cy):
    x=cx-6;R=9.5+.7*sin(f*1.4);solnegro(im,x,cy,R,f,1,1,1)
    for i in range(3):a=f*.7+i*TAU/3;px_,py_=x+cos(a)*(R+8),cy+sin(a)*(R+8)*.45;copo(im,px_,py_,4.4,f*.2,WH,NV[1])
def t_(im,f,S,cx,cy):
    for z in range(3):
        for i in range(30):
            k=i/30
            if (i+f)%9<7:x=cx-14-62*k;y=cy+(9+5*k)*sin(k*7-f*.55+z*TAU/3)*min(1,k*3);disc(im,x,y,3 if k<.4 else 2 if k<.7 else 1,(NV[1],GOLD[1],GOLD[2])[z] if k>.35 else (WH,GOLD[2],GOLD[3])[z])
    for i in range(3):k=(f*.09+i/3)%1;pluma(S,1,cx-20,cy,1.2,.2,(8,16),6,10,(2.2,3.8)) if f%5==i else None;copo(im,cx-22-44*k,cy+13*sin(i*2.6+f*.12),6*(1-k)+2,f*.15+i,WH,NV[1])
def e_(im,e,S,cx,cy):
    x=cx-6
    if e==1:S.p.add(26,x,cy,7,1.4,(10,22),'px',[None,None,None,MG[3],GOLD[3],WH],3,3,.05);pluma(S,9,x,cy,4,1.2,(12,22),4,4,(3,5.4))
    if e<8:solnegro(im,x,cy,[0,13,20,24,22,17,11,6][e],e,1,1,e<6)
    for z in range(3):
        j=e-1-z*2
        if 0<=j<8:m=ring(x,cy,9+5.4*j,max(1.2,3.6-.45*j));im[grow(m)]=GOLD[1];im[m]=(GOLD[4],NV[2],GOLD[2])[z]
    rocio(im,x,cy,e,12,3.4,5,11,(2.6,5),pi,.05,4)
    if e<3:glint(im,x,cy,[0,40,30][e],(GOLD[2],GOLD[4]))
# ---- habilidad: el sol negro se asoma y cae su rayo (128x208, suelo 190; golpe en el cuadro 9)
def s_(im,f,S):
    cx,cy=64,190;j=f-9;g=eo(f/6)*(1-cl((f-33)/9))
    if g>.04:runa(im,cx,cy,50*g,.27,-f*.07,[MG[0],MG[1],MG[2],GOLD[3],WH,WH],8,0);[glint(im,cx+50*g*cos(i*TAU/6+f*.1),cy+13*g*sin(i*TAU/6+f*.1),8,(MG[2],GOLD[4])) for i in range(6)]
    if j<0:
        for i in range(14):k=(f*.10+i/14)%1;b=i*2.4;disc(im,cx+cos(b)*34*(1-k),26+sin(b)*24*(1-k),2,(MG[3],GOLD[3])[i%2])
        if f>3:im[(abs(X-cx)<1)&(Y>26)&(Y<cy)&(BAY<.6)]=MG[3]
    elif j<21:
        k=(1-j/21)**.75;w=(27 if j<2 else 22)*k;beam(im,cx,w+5*k,24,cy,f,NG[:1]+NG)
        for d in(-1,1):
            for q in range(58):
                yy=cy-q*2.9
                if yy>30:xx=cx+(w+9*k)*sin(q*.17+f*.55+(d>0)*pi);(disc(im,xx,yy,3,((255,255,255),MG[2])[d>0]) if cos(q*.17+f*.55+(d>0)*pi)>0 else None)
        if j<14:
            for d in(-1,1):zap(im,(cx+d*12,24),(cx+d*8,cy),j//2*5+d+7,17,[MG[0],MG[1],MG[2],GOLD[3],GOLD[4],WH],0)
        if j<10:
            for i in range(5):b=pi*(i+.5)/5+.1;r=random.Random(j//2*9+i);zap(im,(cx,cy-3),(cx+cos(b)*r.uniform(34,58),cy-3-sin(b)*r.uniform(8,26)*(1 if i%2 else -.4)),j//2*7+i,7,[MG[0],MG[1],MG[2],MG[3],MG[4],WH])
        for z in range(3):
            q=j-z*3
            if 0<=q<11:m=ring(cx,cy,14+5*q,3.6-.24*q+1,.27);im[grow(m)]=MG[1];im[m]=(GOLD[4],MG[3],GOLD[3])[z]
        if j<8:
            for d in(-1,1):wingA(im,cx+d*4,cy-14,d,54*eo((j+1)/3),1,-.15*j,FEA,EC[3])
        if j<6:glint(im,cx,cy-6,[44,62,50,34,20,10][j],(MG[2],GOLD[4]))
        if j==0:S.p.add(30,cx,cy-2,7,7,(12,26),'px',MG,10,2,.3);S.p.add(10,cx,cy,5,6,(16,26),'rock',MG,12,2,.35,(1.6,3));pluma(S,12,cx,cy-80,3,1,(20,30),14,50)
        rocio(im,cx,cy-8,j,16,4.2,7,20,(3,7),1.9,.12)
    if g>.04:solnegro(im,cx,26,17*g*(1.18 if 0<=j<3 else 1),f)
# ---- ulti, escenario: el sol se tapa (15 cps, 70 cuadros)
def b_(im,f,S):
    g=eo(f/8);cx,cy=144,62;b=max(0,1-abs(f-47)/7);tap=eo((f-3)/13)   # tap = que tanto cubre la luna
    r=np.hypot((X-cx)/1.5,(Y-cy)*1.05);R=98*g;t2=np.arctan2(Y-cy,X-cx);e=R+5*np.sin(t2*9+f*.1)+3*np.sin(t2*17-f*.13)
    q0=(r<e+5)&(Y<160);im[q0&(BAY<.5)]=CIEL[5];im[(r<e+2)&(Y<160)]=EC[3];m=(r<e)&(Y<168)
    v=.93-(r/150)**.58*1.05-.20*tap+b*.34+.10*np.clip((np.cos(t2*13+f*.05)-.35)*6,0,1)*np.clip(1.15-r/170,0,1)+.06*np.clip((np.cos(t2*7-f*.04)-.5)*6,0,1);grad(im,m,np.clip(v,0,.999),CIEL,.55)
    for i in range(50):
        q=random.Random(i);x,y=q.uniform(4,284),q.uniform(4,120)
        if m[int(y),int(x)] and math.hypot((x-cx)/1.5,y-cy)>44:(glint(im,x,y,(4,8,11,7)[(f//2+i)%4],(CIEL[4],WH)) if i%5==0 else disc(im,x,y,1+(i%4==0),WH if (f//2+i)%4 else CIEL[6]))
    if g>.4:
        RR=44*min(1,g*1.05)*(1+.06*b)
        if f>5:runa(im,cx,cy,78*eo((f-4)/9)*(1+.06*b),1,f*.03,[GOLD[0],GOLD[1],GOLD[2],GOLD[3],WH,WH],8,1);im[ring(cx,cy,86*eo((f-5)/9)+2*sin(f*.4),2)]=GOLD[3]
        for k_,(L_,w_) in enumerate(((150,9),(118,6))):   # cruz de luz de la estrella de Belen
            for hv in(0,1):
                l=L_*g*(1+.06*b)*(.86 if hv else 1)*(1 if hv==0 else 1);w1=w_*(1+.4*b);mm=(np.abs(X-cx)/w1+np.abs(Y-cy)/l<1) if hv else (np.abs(Y-cy)/w1+np.abs(X-cx)/l<1);im[mm&m]=(GOLD[3],WH)[k_]
        est5(im,cx,cy,RR*(.62+.45*tap),.05*sin(f*.3),OO,.44)
        if 14<=f<18:im[ring(cx,cy,RR+(f-13)*16,7-1.4*(f-14))]=WH;glint(im,cx,cy,[90,70,44,26][f-14],(EC[3],GOLD[4]))
    q=random.Random(77)
    for i in range(46):   # nieve
        x=(q.uniform(0,288)+4*sin(f*.15+i)-f*.6)%288;y=(q.uniform(0,170)+f*q.uniform(1.4,3))%170
        if m[int(y),int(x)%W]:(copo(im,x,y,4.4,f*.08+i,WH,CIEL[4]) if i%5==0 else disc(im,x,y,1 if i%2 else 0,WH))
    for side in(-1,1):
        P_=[]
        for i in range(8):q=random.Random(i*3+(side>0));u=i/7;P_.append((cx+side*(28+66*eo(f/16)+u*62+3*sin(f*.08+i)),10+u*u*46+q.uniform(-7,7)+14*(1-g),(12+q.uniform(0,8))*min(1,g*1.2)))
        puff(im,[p for p in P_ if p[2]>2],NUB,3)
    for lay,(yy,p) in enumerate(((146,[CIEL[0],CIEL[2],CIEL[3],CIEL[4],CIEL[5],WH]),(160,NUB))):
        P_=[(i*19-10+((f*(.3+.25*lay))%19)*(1 if lay else -1),yy+5*sin(i*2.1+lay)+34*(1-g),(17+5*sin(i*1.7+lay*2)))for i in range(17)];puff(im,P_,p,3)
    im[Y>168+3*np.sin(X*.3+f*.2)]=G;k=cl((f-60)/8);im[(NOI<k)]=G;im[(Y>158)&(BAY<(Y-158)/12)]=G;orillas(im,22)
# ---- ulti: el mismo ángel sin rostro, ahora oscuro
_beam=beam
def u_(im,f,S):
    global beam,GOLD
    beam=lambda im,x,w,y0,y1,f_,p:_beam(im,x,w,y0,y1,f_,NG[:1]+NG)
    try:m_u(im,f,S)
    finally:beam=_beam
JB=dict(a=(132,88,26,6,9,2),s=(128,208,44,7,10,1),b=(288,176,70,3,10,1),u=(288,176,140,8,12,1))
def pr_(im,f,S):
    cx,cy=W-49,H/2;e=f-FN+1
    if e<=0:t_(im,f,S,cx,cy);h_(im,f,S,cx,cy)
    else:e_(im,e,S,cx,cy)
if __name__=='__main__':
    w,h,n,fade,cols,z=JB[CUAL];size(w,h);S=type('S',(),{})();S.p=Sp(sum(map(ord,'mary'+CUAL)));S.f=Fire();fn=dict(a=pr_,s=s_,b=b_,u=u_)[CUAL];fr=[]
    ver=eval(sys.argv[2]) if len(sys.argv)>2 else None
    for f in range(n):
        im=new();fn(im,f,S);S.p.draw(im);dissolve(im,(f-(n-fade-1))/fade);fr.append(im)
    A=np.zeros((H*-(-n//cols),W*cols,4),np.uint8)
    for i,q in enumerate(fr):m=~((q[...,0]==0)&(q[...,1]==255)&(q[...,2]==0));y,x=i//cols*H,i%cols*W;A[y:y+H,x:x+W,:3][m]=q[m];A[y:y+H,x:x+W,3]=m*255
    I=Image.fromarray(A);I=I.resize((I.width*z,I.height*z),0) if z>1 else I;p=os.environ.get('SAL','/tmp/sk/fx/')+f'px_mary_navi_{CUAL}.webp';I.save(p,lossless=True,quality=90,method=5);print(CUAL,W*z,H*z,n,cols,os.path.getsize(p)//1024,'KB')
    L=list(ver) if ver is not None else list(range(0,n,max(1,n//24)));C=6 if W>200 else 9;O=Image.new('RGB',(W*C,H*-(-len(L)//C)),(74,78,92))
    for i,f in enumerate(L):x,y=f%cols*W,f//cols*H;q=Image.fromarray(A[y:y+H,x:x+W]);O.paste(q,(i%C*W,i//C*H),q);ImageDraw.Draw(O).text((i%C*W+3,i//C*H+2),str(f),fill=(255,255,0))
    O=O.resize((O.width*(2 if W<200 else 1),O.height*(2 if W<200 else 1)),0);O.save(f'/tmp/sk/fx/v_{CUAL}.png');print(O.size)
