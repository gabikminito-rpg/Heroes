"""efectos de Mary "Eclipse": reusa el motor de fx_kit/mr.py con paleta de eclipse. python3 mary_fx.py a|s|b|u [cuadros]
a = orbe negro con orilla dorada · s = rayo de un sol negro · b = cielo del eclipse (escenario) · u = ángel oscuro: 3 tajos y columna negra. Mismos cuadros y golpes que la original"""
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
EC=[(120,14,84),(226,40,150),(255,96,176),(255,206,120),(255,190,90),(60,20,70)]     # corona: magenta a oro
MG=[(66,6,64),(150,18,120),(230,52,168),(255,128,206),(255,214,240),WH]
NG=[(255,196,96),(255,84,172),(158,20,128),(66,10,82),(24,6,36),(10,2,16)]            # rayo negro: orilla de oro, centro negro
CR_=[(74,8,70),(170,22,134),(240,60,172),(255,150,212),(255,238,248)];VI_=[(34,14,84),(82,40,170),(140,84,236),(206,164,255),(250,240,255)]
FEA[:]=[(24,10,40),(86,34,120),(130,52,160),(190,90,206),(236,170,240),WH];AG[:]=[(110,12,88),(206,34,146),(255,110,196),(255,206,236),WH,WH]
CIEL[:]=[(10,4,22),(24,8,44),(46,14,72),(84,20,100),(140,30,116),(214,56,120),(255,132,96),(255,214,140)]
NUB[:]=[(20,10,38),(48,22,78),(82,38,116),(140,66,150),(214,120,180),WH]
LZ[:]=[(255,186,84),(48,18,72),(70,30,100),(28,12,44),(150,70,170)]      # cuerpo oscuro con orilla de oro
AZ[:]=[(232,52,160),(38,16,60),(62,26,92),(98,42,130),(255,150,214)]     # alas oscuras con orilla magenta
CEL,ROS,ORO=CR_,VI_,[(176,60,14),(236,130,32),(255,196,78),(255,236,150),(255,255,234)]
def solnegro(im,x,y,R,f,g=1.,sq=1.,ray=1):   # disco negro con corona viva y picos de luz
    R*=g
    if R<2:return
    dx,dy=X-x,(Y-y)/sq;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);co=fbm(np.cos(a)*2.6+9+f*.05,np.sin(a)*2.6+9-f*.04,3)
    if ray:
        for i in range(12):
            b=i*TAU/12+f*.02;L=R*(1.75+.45*sin(f*.32+i*2.1)) if i%2 else R*(1.42+.2*sin(f*.4+i));w=R*.11;m=pm([(x+cos(b)*L,y+sin(b)*L*sq),(x+cos(b+1.57)*w+cos(b)*R*.9,y+(sin(b+1.57)*w+sin(b)*R*.9)*sq),(x+cos(b-1.57)*w+cos(b)*R*.9,y+(sin(b-1.57)*w+sin(b)*R*.9)*sq)]);im[grow(m)]=EC[0];im[m]=EC[2] if i%2 else EC[3]
    for k,c in((1.62,EC[0]),(1.46,EC[1]),(1.30,EC[2]),(1.17,EC[3])):im[r<R*(1+(k-1)*(.45+1.1*co))]=c
    im[r<R*1.07]=(255,250,226);im[r<R]=NEG;im[(r<R*.97)&(np.hypot(dx+R*.16,dy+R*.16)>R*.90)&(dx+dy>0)]=(70,16,84)
    glint(im,x-R*.72,y-R*.72*sq,max(3,R*.42),(EC[2],GOLD[4]))
# ---- basico: orbe de eclipse
def h_(im,f,S,cx,cy):
    x=cx-6;R=9.5+.7*sin(f*1.4);solnegro(im,x,cy,R,f,1,1,1)
    for i in range(3):a=f*.7+i*TAU/3;px_,py_=x+cos(a)*(R+8),cy+sin(a)*(R+8)*.45;disc(im,px_,py_,3,EC[1]);disc(im,px_,py_,1,GOLD[4])
def t_(im,f,S,cx,cy):
    for z in range(3):
        for i in range(30):
            k=i/30
            if (i+f)%9<7:x=cx-14-62*k;y=cy+(9+5*k)*sin(k*7-f*.55+z*TAU/3)*min(1,k*3);disc(im,x,y,3 if k<.4 else 2 if k<.7 else 1,(MG[2],MG[1],GOLD[2])[z] if k>.35 else (MG[3],MG[2],GOLD[3])[z])
    for i in range(3):k=(f*.09+i/3)%1;pluma(S,1,cx-20,cy,1.2,.2,(8,16),6,10,(2.2,3.8)) if f%5==i else None;glint(im,cx-22-44*k,cy+13*sin(i*2.6+f*.12),9*(1-k)+2,(MG[1],GOLD[4]))
def e_(im,e,S,cx,cy):
    x=cx-6
    if e==1:S.p.add(26,x,cy,7,1.4,(10,22),'px',[None,None,None,MG[3],GOLD[3],WH],3,3,.05);pluma(S,9,x,cy,4,1.2,(12,22),4,4,(3,5.4))
    if e<8:solnegro(im,x,cy,[0,13,20,24,22,17,11,6][e],e,1,1,e<6)
    for z in range(3):
        j=e-1-z*2
        if 0<=j<8:m=ring(x,cy,9+5.4*j,max(1.2,3.6-.45*j));im[grow(m)]=MG[0];im[m]=(GOLD[4],MG[3],GOLD[2])[z]
    if e<3:glint(im,x,cy,[0,40,30][e],(MG[2],GOLD[4]))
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
                if yy>30:xx=cx+(w+9*k)*sin(q*.17+f*.55+(d>0)*pi);(disc(im,xx,yy,3,(GOLD[3],MG[3])[d>0]) if cos(q*.17+f*.55+(d>0)*pi)>0 else None)
        if j<14:
            for d in(-1,1):zap(im,(cx+d*12,24),(cx+d*8,cy),j//2*5+d+7,17,[MG[0],MG[1],MG[2],GOLD[3],GOLD[4],WH],0)
        if j<10:
            for i in range(5):b=pi*(i+.5)/5+.1;r=random.Random(j//2*9+i);zap(im,(cx,cy-3),(cx+cos(b)*r.uniform(34,58),cy-3-sin(b)*r.uniform(8,26)*(1 if i%2 else -.4)),j//2*7+i,7,[MG[0],MG[1],MG[2],MG[3],MG[4],WH])
        for z in range(3):
            q=j-z*3
            if 0<=q<11:m=ring(cx,cy,14+5*q,3.6-.24*q+1,.27);im[grow(m)]=MG[1];im[m]=(GOLD[4],MG[3],GOLD[3])[z]
        if j<8:
            for d in(-1,1):wingA(im,cx+d*4,cy-14,d,54*eo((j+1)/3),1,-.15*j,[EC[1],(40,16,62),(64,26,96),(110,44,140),WH,WH],EC[3])
        if j<6:glint(im,cx,cy-6,[44,62,50,34,20,10][j],(MG[2],GOLD[4]))
        if j==0:S.p.add(30,cx,cy-2,7,7,(12,26),'px',MG,10,2,.3);S.p.add(10,cx,cy,5,6,(16,26),'rock',MG,12,2,.35,(1.6,3));pluma(S,12,cx,cy-80,3,1,(20,30),14,50)
    if g>.04:solnegro(im,cx,26,17*g*(1.18 if 0<=j<3 else 1),f)
# ---- ulti, escenario: el sol se tapa (15 cps, 70 cuadros)
def b_(im,f,S):
    g=eo(f/8);cx,cy=144,62;b=max(0,1-abs(f-47)/7);tap=eo((f-3)/13)   # tap = que tanto cubre la luna
    r=np.hypot((X-cx)/1.5,(Y-cy)*1.05);R=98*g;t2=np.arctan2(Y-cy,X-cx);e=R+5*np.sin(t2*9+f*.1)+3*np.sin(t2*17-f*.13)
    q0=(r<e+5)&(Y<160);im[q0&(BAY<.5)]=CIEL[4];im[(r<e+2)&(Y<160)]=EC[2];m=(r<e)&(Y<168)
    v=.93-(r/150)**.58*1.05-.20*tap+b*.34+.10*np.clip((np.cos(t2*13+f*.05)-.35)*6,0,1)*np.clip(1.15-r/170,0,1)+.06*np.clip((np.cos(t2*7-f*.04)-.5)*6,0,1);grad(im,m,np.clip(v,0,.999),CIEL,.55)
    for i in range(50):
        q=random.Random(i);x,y=q.uniform(4,284),q.uniform(4,120)
        if m[int(y),int(x)] and math.hypot((x-cx)/1.5,y-cy)>44:(glint(im,x,y,(4,8,11,7)[(f//2+i)%4],(CIEL[4],WH)) if i%5==0 else disc(im,x,y,1+(i%4==0),WH if (f//2+i)%4 else CIEL[6]))
    if g>.4:
        RR=44*min(1,g*1.05)*(1+.06*b)
        if f>5:runa(im,cx,cy,78*eo((f-4)/9)*(1+.06*b),1,f*.03,[MG[0],MG[1],MG[2],MG[3],WH,WH],8,1);im[ring(cx,cy,86*eo((f-5)/9)+2*sin(f*.4),2)]=GOLD[3]
        if tap<.97:   # disco de sol que se va tapando
            im[cir(cx,cy,RR*1.05)]=GOLD[3];im[cir(cx,cy,RR)]=GOLD[4];mo=cir(cx+RR*2.1*(1-tap),cy-RR*.5*(1-tap),RR);im[grow(mo)&cir(cx,cy,RR*1.05)]=EC[2];im[mo&m]=NEG
        else:eclipse(im,cx,cy,RR,f,[EC[0],EC[1],EC[2],(255,214,130),EC[1],EC[5]],None,1,4,28,11)
        if 14<=f<18:im[ring(cx,cy,RR+(f-13)*16,7-1.4*(f-14))]=WH;glint(im,cx+RR*.72,cy-RR*.68,[70,54,34,20][f-14],(EC[3],GOLD[4]))   # anillo de diamante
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
    I=Image.fromarray(A);I=I.resize((I.width*z,I.height*z),0) if z>1 else I;p=os.environ.get('SAL','/tmp/sk/fx/')+f'px_mary_eclipse_{CUAL}.webp';I.save(p,lossless=True,quality=90,method=5);print(CUAL,W*z,H*z,n,cols,os.path.getsize(p)//1024,'KB')
    L=list(ver) if ver is not None else list(range(0,n,max(1,n//24)));C=6 if W>200 else 9;O=Image.new('RGB',(W*C,H*-(-len(L)//C)),(74,78,92))
    for i,f in enumerate(L):x,y=f%cols*W,f//cols*H;q=Image.fromarray(A[y:y+H,x:x+W]);O.paste(q,(i%C*W,i//C*H),q);ImageDraw.Draw(O).text((i%C*W+3,i//C*H+2),str(f),fill=(255,255,0))
    O=O.resize((O.width*(2 if W<200 else 1),O.height*(2 if W<200 else 1)),0);O.save(f'/tmp/sk/fx/v_{CUAL}.png');print(O.size)
