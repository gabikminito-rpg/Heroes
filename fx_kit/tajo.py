# tajo de llama: mismo principio que el tajo de fuego original de Rider (campo de profundidad + muescas de gancho que corren + ruptura en pedazos)
FUE=[(150,18,24),(220,56,26),(243,122,38),(252,196,72),(255,248,166)]
CAR=[(112,8,26),(196,22,40),(240,66,50),(255,140,88),(255,236,196)]
CEL=[(24,84,170),(44,150,222),(112,216,240),(190,246,244),(255,255,246)]
ROS=[(150,40,110),(226,84,150),(255,140,186),(255,200,220),(255,250,244)]
CARF=[(128,10,26),(212,34,28),(244,96,42),(255,178,76),(255,247,180)]
ORO=[(176,92,14),(236,156,32),(252,206,78),(255,238,150),(255,255,234)]
def tajo(im,Ge,j,T,pal,w=26,sd=0,hold=.36,flow=1.1,inn=4,fle=20,chi=22,gr=.16,rom=1):
    """Ge=('arc',cx,cy,R,a0,a1,sq) o ('line',x0,y0,x1,y1). j=cuadro, T=vida"""
    if not 0<=j<T:return
    j=float(j)
    wb=min(w,36+.12*w);q=random.Random(sd);k=j/T;brk=cl((k-hold)/max(1e-6,1-hold))*rom;g=1+gr*eo(k*1.3);p=eo((j+1)/inn)
    if Ge[0]=='arc':
        _,cx,cy,R,a0,a1,sq=Ge;R*=g*(1+.07*brk);sp=a1-a0;dx,dy=X-cx,(Y-cy)/sq;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);s=((a-a0)%TAU if sp>0 else (a0-a)%TAU)/abs(sp);L=abs(sp)*R
        s=np.where(s>(1+TAU/abs(sp))/2,s-TAU/abs(sp),s)
        P=lambda u,n:(cx+(R+n)*cos(a0+sp*u),cy+(R+n)*sin(a0+sp*u)*sq)
    else:
        _,x0,y0,x1,y1=Ge;mx,my=(x0+x1)/2,(y0+y1)/2;x0,x1=mx+(x0-mx)*g,mx+(x1-mx)*g;y0,y1=my+(y0-my)*g,my+(y1-my)*g;L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L;t0=(X-x0)*ux+(Y-y0)*uy;s=t0/L
        P=lambda u,n:(x0+ux*L*u-uy*n,y0+uy*L*u+ux*n)
    W2=w*.5*(1+.3*eo(k*1.6));prof=lambda u:W2*np.clip(np.sin(pi*np.clip(u/p,0,1)),0,1)**(.72 if Ge[0]=='arc' else .85)
    hw=prof(s)
    n=(r-(R-hw)) if Ge[0]=='arc' else (-(X-x0)*uy+(Y-y0)*ux)
    t=s*L;D=hw-abs(n);D=np.where((s<0)|(s>1),-9,D)
    D=D+W2*.07*np.sin(t*TAU/(w*1.05)+j*.75+n*.16)*np.clip(hw/W2,0,1)
    NB=max(5,int(L/(wb*.60)))
    for i in range(NB):   # muescas de gancho en los dos bordes
        sd_=1 if i%2 else -1;ti=((i+.5+q.uniform(-.25,.25))/NB*L-flow*j*(1.25 if sd_>0 else .85))%L;h=float(prof(ti/L));rb=(wb*q.uniform(.10,.19)*(1.25 if w>50 else 1)*min(1,(j+1)/5)+wb*.24*brk**1.2*q.uniform(.6,1.3))*min(1,.35+h/W2)
        if h<W2*.16:continue
        dn=(n-sd_*h)*-sd_;dt=t-ti+.55*dn+.45*dn*abs(dn)/wb*3;d=np.hypot(dt/1.35,(dn-rb*.25)/1.25)-rb;D=np.minimum(D,d*1.05)
    if brk>0:   # hoyos que se abren y parten el cuerpo
        for i in range(int(NB*(1.15 if w<50 else 1.9))):
            ti=q.uniform(.04,.96)*L-flow*j*.5;dl=q.uniform(0,.45);b=cl((brk-dl)/(1-dl));sz=q.uniform(.55,1.05);h=float(prof(cl(ti/L)));ni=q.uniform(-.55,.55)*h
            if b>0:dt=t-ti+.5*(n-ni);D=np.minimum(D,np.hypot(dt/1.35,n-ni)-wb*.46*sz*b**.85)
        D=D-W2*.75*max(0,brk-.5)**1.4/.38
    c=W2*np.array([0,.09,.185,.28,.37])*(1-.6*brk)+np.array([0,.7,1.4,2.1,2.8])*.45
    for i in range(fle):   # llamitas que se desprenden de las puntas y del cuerpo
        b=q.uniform(.08,.72);lf=q.uniform(.22,.42);u=(k-b)/lf;tip=q.random();uu=q.uniform(0,.16) if tip<.4 else q.uniform(.84,1) if tip<.65 else q.uniform(.15,.85);nn=q.uniform(-1.6,-.4)*w;vx=q.uniform(.5,1.3)*w;an=q.uniform(-.5,.5);z=wb*q.uniform(.12,.25)
        if not 0<=u<1:continue
        A=P(uu*(1 if uu>.5 else 1),(-W2 if Ge[0]=='arc' else 0)+(nn if tip>=.65 else 0)*.6);B_=P(max(0,uu-.03),-W2 if Ge[0]=='arc' else 0);tx,ty=B_[0]-A[0],B_[1]-A[1];m=math.hypot(tx,ty)+.01
        if m<.1:tx,ty,m=-1,0,1
        di=math.atan2(ty,tx)+an;x,y=A[0]+cos(di)*vx*u,A[1]+sin(di)*vx*u;ss=z*sin(pi*min(1,u*1.15+.18))**.8*(1-.4*u)
        if ss<.8:disc(im,x,y,1,pal[2]);continue
        xa,xb,ya,yb=int(max(0,x-ss*3-3)),int(min(W,x+ss*3+4)),int(max(0,y-ss*3-3)),int(min(H,y+ss*3+4))
        if xa>=xb or ya>=yb:continue
        xx,yy=X[ya:yb,xa:xb]-x,Y[ya:yb,xa:xb]-y;c_,s_=cos(di),sin(di);l_=xx*c_+yy*s_;m_=-xx*s_+yy*c_+.16*l_*l_/ss*(1 if i%2 else -1);d=ss*np.clip(1-np.where(l_>0,l_/(ss*1.5),-l_/(ss*3)),0,1)**.75-abs(m_)
        rg=im[ya:yb,xa:xb]
        for v,h in((1,0),(2,.24),(3,.48),(4,.74)):rg[d>ss*h]=pal[v]
        rg[(d>0)&(d<=max(.7,ss*.16))]=pal[0]
    for z in range(5):im[D>c[z]]=pal[z]
    for i in range(chi):   # chispas finas
        b=q.uniform(.05,.8);lf=q.uniform(.15,.34);u=(k-b)/lf;uu=q.uniform(.05,.95);an=q.uniform(-1.1,1.1);v=q.uniform(.8,2.4)*w;ln=q.uniform(2,5)
        if not 0<=u<1:continue
        A=P(uu,(-W2 if Ge[0]=='arc' else 0));B_=P(uu-.04,-W2*1.8 if Ge[0]=='arc' else 0);di=math.atan2(B_[1]-A[1],B_[0]-A[0])+an;x,y=A[0]+cos(di)*v*u,A[1]+sin(di)*v*u;e=ln*(1-u)
        im[line((x,y),(x+cos(di)*e,y+sin(di)*e),.6)]=pal[3 if i%3==0 else 4]
BRO=[(110,44,20),(190,98,36),(240,164,76),(255,218,140),(255,248,220)]
ESP=[(60,66,116),(118,130,184),(186,198,230),(230,238,252),(255,255,255)]
def punta(im,a,b,j,T,pal,w=16,sd=0,brillo=1):
    """estocada de llama: delgada y rapida, gorda cerca de la punta; las muescas corren hacia atras y la cola se deshilacha"""
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T;dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);ux,uy=dx/L,dy/L;fw=.74 if j==0 else 1;ta=.92*cl((j-3)/(T*.9))**1.5
    t=(X-a[0])*ux+(Y-a[1])*uy;n=-(X-a[0])*uy+(Y-a[1])*ux;s=t/L;W2=w*.5*(1.12 if j==1 else 1)*(1-.4*k**1.5);A=lambda u:max(1e-3,fw-ta)*u+ta
    prof=lambda u:W2*np.clip(u,0,1)**1.05*np.clip((1-u)*7.5,0,1)**.75
    u=(s-ta)/max(1e-3,fw-ta);hw=prof(u);D=np.where((u<=0)|(u>=1),-9,hw-abs(n)+W2*.10*np.sin(t*.42+j*2.3+n*.3)*(1-np.clip(u,0,1)))
    NB=max(6,int(L/(w*.85)))
    for i in range(NB):   # muescas largas
        sd_=1 if i%2 else -1;ti=((i+q.uniform(.1,.9))/NB*L-3.6*j)%L;h=float(prof((ti/L-ta)/max(1e-3,fw-ta)))
        if h<W2*.12:continue
        rb=w*(q.uniform(.10,.18)+.17*k)*min(1,(j+1)/3)*(1.25-.5*ti/L);dn=(n-sd_*h)*-sd_;D=np.minimum(D,(np.hypot((t-ti+1.6*dn)/3.0,(dn-rb*.2)/1.15)-rb)*1.05)
    if k>.35:   # se rompe desde la cola
        for i in range(NB+3):
            ti=q.uniform(0,1)*L;b_=cl((k-.35-.35*ti/L)/.45);h=float(prof((ti/L-ta)/max(1e-3,fw-ta)));D=np.minimum(D,np.hypot((t-ti)/2.2,n-q.uniform(-.6,.6)*h)-w*.36*b_) if b_>0 else D
    for i in range(12):   # llamitas y rayas de velocidad que se quedan atras
        b0=q.uniform(.02,.5);lf=q.uniform(.25,.45);v=(k-b0)/lf;p0=q.uniform(.25,.98);of=q.uniform(-.9,.9)*w;bk=q.uniform(.1,.35)*L;z=w*q.uniform(.08,.17)
        if not 0<=v<1:continue
        c=p0*L-bk*v;x,y=a[0]+ux*c-uy*of*(.4+.8*v),a[1]+uy*c+ux*of*(.4+.8*v)
        if i%3==0:e=w*.9*(1-v);im[line((x,y),(x-ux*e,y-uy*e),.7)]=pal[3];continue
        ss=z*(1-v)**.6
        if ss<.8:disc(im,x,y,1,pal[2]);continue
        l_=(X-x)*ux+(Y-y)*uy;m_=-(X-x)*uy+(Y-y)*ux;d=ss*np.clip(1-np.where(l_>0,l_/(ss*1.6),-l_/(ss*3.6)),0,1)**.8-abs(m_)
        for g_,h in((0,0),(1,.2),(2,.42),(4,.7)):im[d>ss*h]=pal[g_]
    c=W2*np.array([0,.12,.25,.38,.5])*(1-.5*k)+np.array([0,.6,1.2,1.8,2.4])*.4
    for z in range(5):im[D>c[z]]=pal[z]
    if brillo:
        for sg in(-1,1):   # dos llamas que abren desde la punta hacia atras, como la proa de un barco
            if 1<=j<11:o=w*(.32+.13*j);l0=w*(.1+.12*j);l1=w*(1.5+.22*j);P_=lambda l,m:(a[0]+dx*fw-ux*l-uy*m*sg,a[1]+dy*fw-uy*l+ux*m*sg);p0,p1=P_(l0,o*.35),P_(l1,o*1.5);tajo(im,('line',*p1,*p0),j+1,14,pal,w*.30,sd+sg+5,.35,1.5,2,2,3,0)
        if j<4:glint(im,a[0]+dx*fw*.95,a[1]+dy*fw*.95,[7,14,10,5][j]*max(.8,w/16),(pal[1],pal[4]))
