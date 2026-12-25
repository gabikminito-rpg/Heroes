"""efectos de la skin navidena de Claude: cambian los dibujos de claude_dib.py, no los tiempos ni el dano"""
RJ=[(92,8,26),(170,18,38),(226,42,52),(255,120,104),(255,206,190),WH];VD=[(10,58,34),(20,108,56),(44,160,76),(130,214,120),(220,250,200),WH];MR=[(58,28,14),(112,60,30),(160,94,48),(204,140,84),(236,190,140),WH];LN=(40,10,18)
def rot(x,y,a):return lambda u,v:(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
def esfera(im,x,y,r,a=0,p=RJ,q=OR,grieta=0):
    """esfera navidena: franja con picos, casquillo de oro y brillo"""
    if r<3:return
    Q=rot(x,y,a);dx,dy=X-x,Y-y;u=(dx*cos(a)+dy*sin(a))/r;v=(-dx*sin(a)+dy*cos(a))/r;m=cir(x,y,r);z=r*.26;c=pm([Q(-z,-r*.92),Q(z,-r*.92),Q(z*.86,-r*1.24),Q(-z*.86,-r*1.24)]);A,B=Q(0,-r*1.40),r*.17;an=cir(*A,B)&~cir(*A,B*.5)
    M=grow(m|c|an);M=grow(M) if r>24 else M;im[M]=LN;sh3(im,m,p,max(1,int(r*.08)),LN);b=m&(abs(v+.02)<.20);im[b]=q[2];im[m&(abs(v+.02)<.20)&(abs(v+.02)>.14)]=q[4]
    if r>9:zi=np.abs(((u*2.2)%1)-.5)*2;im[b&(abs(v+.02-(zi-.5)*.18)<.05)]=p[1];im[m&(abs(v-.46)<.035)]=q[3];im[m&(abs(v+.50)<.035)]=q[3]
    im[c]=q[2];im[c&(abs(u)<.09)]=q[4];im[an]=q[3];im[cir(x-r*.40,y-r*.46,r*.19)]=WH;im[cir(x-r*.62,y-r*.12,r*.08)]=WH
    if grieta:
        for i in range(7):
            t=i*TAU/7+.3;T=rayo_pts(Q(0,0),(x+cos(t)*r*1.02,y+sin(t)*r*1.02),5,r*.13,i+2);g=cinta_m(T,1+2.6*grieta);im[grow(g)&m]=LU[1];im[g&m]=WH
def copo(im,x,y,R,a=0,g=1,w=1):
    """copo de seis brazos con cuerpo"""
    R*=g
    if R<4:return
    m=np.zeros((H,W),bool);k=np.zeros((H,W),bool);e=R*.075*w
    for i in range(6):
        t=a+i*TAU/6;P_=lambda s,o=0,l=0:(x+cos(t)*R*s+cos(t+o)*R*l,y+sin(t)*R*s+sin(t+o)*R*l);m|=line(P_(0),P_(.96),e);k|=line(P_(.1),P_(.92),e*.34)
        for s,l in((.36,.22),(.60,.27),(.80,.14)):
            for o in(-1,1):m|=line(P_(s),P_(s,o*.95,l),e*.82);k|=line(P_(s),P_(s,o*.95,l*.86),e*.26)
        q=P_(.98);m|=pm([(q[0]+cos(t+z*pi/2)*e*1.9,q[1]+sin(t+z*pi/2)*e*1.9) for z in range(4)])
    h=pm([(x+cos(a+i*TAU/6)*R*.25,y+sin(a+i*TAU/6)*R*.25) for i in range(6)]);m|=h;M=grow(m)
    if R>30:M=grow(M)
    im[M]=HI[0];im[m]=HI[2];im[m&(Y>y+(x-X)*.25)]=HI[1];im[k]=WH;c=pm([(x+cos(a+i*TAU/6)*R*.15,y+sin(a+i*TAU/6)*R*.15) for i in range(6)]);im[c]=WH
def cascabel(im,x,y,r,a=0):
    if r<3:return
    Q=rot(x,y,a);m=cir(x,y,r);A=Q(0,-r*1.12);an=cir(*A,r*.30)&~cir(*A,r*.13);M=grow(m|an);M=grow(M) if r>24 else M;im[M]=LIN;im[an]=OR[3];sh3(im,m,OR,max(1,int(r*.09)),LIN)
    dx,dy=X-x,Y-y;u=(dx*cos(a)+dy*sin(a))/r;v=(-dx*sin(a)+dy*cos(a))/r;im[m&(abs(v+.02-u*u*.12)<.12)]=OR[0];im[m&(abs(v+.02-u*u*.12)<.07)]=OR[4]
    im[m&(abs(u)<.09)&(v>.28)&(v<.92)]=LIN
    for d in(-.34,.34):im[cir(*Q(d*r,r*.34),r*.14)]=LIN
    im[cir(*Q(0,r*.34),r*.17)]=LIN;im[cir(x-r*.40,y-r*.46,r*.18)]=WH
    if r>13:
        for s in(-1,1):h=pm([Q(0,-r*.86),Q(s*r*.55,-r*1.30),Q(s*r*.92,-r*.98),Q(s*r*.50,-r*.72)]);im[grow(h)]=VD[0];im[h]=VD[2];im[line(Q(0,-r*.88),Q(s*r*.78,-r*1.02),.7)]=VD[3]
        for z in(-.13,.13,0):im[grow(cir(*Q(z*r,-r*(.84 if z else .98)),r*.12))]=LN;im[cir(*Q(z*r,-r*(.84 if z else .98)),r*.12)]=RJ[2]
def regalo(im,x,y,s,a=0,p=RJ,q=OR):
    if s<2.5:return
    Q=rot(x,y,a);bx=lambda u0,v0,u1,v1:pm([Q(u0*s,v0*s),Q(u1*s,v0*s),Q(u1*s,v1*s),Q(u0*s,v1*s)]);c=bx(-.9,-.55,.9,1);t=bx(-1.05,-.85,1.05,-.42);L=[pm([Q(0,-.85*s),Q(d*.30*s,-1.5*s),Q(d*.92*s,-1.36*s),Q(d*.66*s,-.90*s)]) for d in(-1,1)];M=c|t|L[0]|L[1];im[grow(M)]=LN
    im[c]=p[1];im[bx(-.9,-.55,.2,1)]=p[2];im[t]=p[2];im[bx(-1.05,-.85,1.05,-.72)]=p[3];im[bx(-.22,-.85,.22,1)]=q[2];im[bx(-.22,-.85,.02,1)]=q[4]
    for l in L:im[l]=q[2]
    for d in(-1,1):im[cir(*Q(d*.5*s,-1.16*s),.16*s)]=q[0]
    im[cir(*Q(0,-.92*s),.2*s)]=q[4]
def estre5(im,x,y,R,a=0,p=OR):
    """estrella de arbol: cinco puntas con dos caras"""
    if R<3:return
    P_=lambda i,r:(x+cos(a-pi/2+i*pi/5)*r,y+sin(a-pi/2+i*pi/5)*r);T=[P_(i,R if i%2==0 else R*.46) for i in range(10)];m=pm(T);M=grow(m);im[grow(M) if R>24 else M]=LIN;im[m]=p[3]
    for i in range(0,10,2):im[pm([(x,y),T[i],T[(i+1)%10]])]=p[2];im[pm([(x,y),T[i],P_(i-.5,R*.6),P_(i-1,R*.30)])]=p[4]
    for i in range(0,10,2):im[line((x,y),P_(i,R*.9),max(.6,R*.02))&m]=WH
    im[cir(x,y,R*.13)]=WH
def menta(im,x,y,r,a):                      # pedazo de baston de dulce
    Q=rot(x,y,a);m=line(Q(-r,0),Q(r,0),r*.34);im[grow(m)]=LN;im[m]=WH;u=(X-x)*cos(a)+(Y-y)*sin(a)+((-(X-x)*sin(a)+(Y-y)*cos(a))*.8);im[m&((u/r*1.3)%1<.5)]=RJ[2]
def vidrios(im,cx,cy,R,t,n,sd,L):
    """pedazos que salen volando y caen girando. L: que dibuja cada uno"""
    q=random.Random(sd)
    for i in range(n):
        a=q.uniform(0,TAU);v=R*q.uniform(.5,1.2);l=q.uniform(.65,1);u=t/l;s=q.uniform(5,11)
        if not 0<=u<1:continue
        x,y=cx+cos(a)*v*eo(u*1.3),cy+sin(a)*v*eo(u*1.3)*.9+R*.8*u*u;z=s*(1-u*.7);r=a+u*7*(1 if i%2 else -1);k=L[i%len(L)]
        if k=='v':T=[(x+cos(r+o)*z*w,y+sin(r+o)*z*w) for o,w in((0,1.3),(2.2,.8),(3.9,.9))];m=pm(T);im[grow(m)]=LN;im[m]=RJ[2];im[pm([T[0],T[1],(x,y)])]=RJ[4]
        elif k=='o':T=[(x+cos(r+o)*z*w,y+sin(r+o)*z*w) for o,w in((0,1.2),(2.2,.8),(3.9,.9))];m=pm(T);im[grow(m)]=LIN;im[m]=OR[3];im[pm([T[0],T[1],(x,y)])]=OR[5]
        elif k=='c':copo(im,x,y,z*1.1,r,1,1.5)
        elif k=='m':menta(im,x,y,z*.8,r)
        elif k=='b':cascabel(im,x,y,z*.66,r)
        elif k=='e':esfera(im,x,y,z*.62,r,VD if i%4 else AZ_)
        elif k=='s':estre5(im,x,y,z*.9,r)
        else:estrella(im,x,y,z,WH,OR[3])
AZ_=[(16,34,96),(34,76,176),(64,130,232),(150,200,255),(214,236,255),WH]
def vuelo(k):
    p=dict(f=FU,h=HI,r=LU,d=LU,n=RJ)[k];F=[]
    for f in range(12):
        im=new();x=92;w=f*TAU/12;cometa(im,x-4,30,{'h':13,'n':11}.get(k,14),f*1.33,p,'luz',k!='n',dict(f=1,h=4,r=7,d=2,n=5)[k])
        for i in range(4):
            u=(f/12+i/4)%1;q=(x-20-u*60,30+13*sin(i*2.4+u*3))
            if k=='h':copo(im,*q,9*(1-u*.6),w+i,1,1.6)
            elif k=='d':estre5(im,*q,7*(1-u*.6),w+i)
            elif k=='f':vidrios(im,*q,1,.2,0,0,'v');estrella(im,*q,8*(1-u),WH,FU[1])
            elif k=='r':estrella(im,*q,8*(1-u),WH,VD[2])
            else:menta(im,*q,5*(1-u*.6),w+i)
        if k=='f':esfera(im,x,31,13,w)
        elif k=='h':copo(im,x,30,23,w/6,1,1.35)
        elif k=='r':cascabel(im,x,31,13.5,.5*sin(w*2))
        elif k=='d':estre5(im,x,30,19,w/5)
        else:regalo(im,x,30,11,w)
        F.append(im)
    return F
def g_f():
    F=[]
    for j in range(34):
        im=new();cx,cy,py=105,128,200
        if j>=1:corona(im,cx,py,76,j-1,FU,.24,.7,3,24)
        if j<2:neg(im,j,FU,60,cx,cy,2)
        elif j<12:g=eo((j-.6)/3);vortice(im,cx,cy,86,j*2.3,FU,1,g,5,False,3);esfera(im,cx,cy,53*g*(1.08 if j%2 and j>6 else 1),.16*sin(j*1.9),RJ,OR,cl((j-4)/6))
        elif j==12:m=limpio(im)&(Y<194);esfera(im,cx,cy,60);m=limpio(im)&(Y<194);im[grow(m)]=FU[2];im[m]=WH
        else:nube(im,cx,cy,72,j-13,FU,5,21,44)
        if j>12:vidrios(im,cx,cy,96,(j-12)/20,26,4,'vovme')
        F.append(im)
    return F
def g_h():
    F=[];q=random.Random(8);C=[(105+(i-4)*19,204-abs(i-4),-pi/2+(i-4)*.17,(40 if i%2 else 62)*(1-.10*abs(i-4)),10 if i%2 else 13,abs(i-4)*.7) for i in range(9)]
    for j in range(34):
        im=new();cx,cy=105,112;fin=j-19
        if fin<0:
            charco(im,cx,203,88*eo((j+1)/4),HI,j*2,40,.17,2)
            if j<2:neg(im,j,HI,50,cx,cy,3)
            else:
                tajo_rayo(im,('arc',cx,cy+14,90,-3.5,.5,.62),j-2,15,HI,20,3)
                for x,y,a,l,w,d in C:cristal(im,x,y,a,l,w,eo((j-1-d)/3.2)*(1.1 if j-d<5 else 1) if j-1>d else 0)
                g=eo((j-1)/3.5)*(1.12 if 3<j<6 else 1);copo(im,cx,cy,88,-1.1*(1-eo((j-1)/9))+pi/2,g,1.15)
                for i in range(6):t=(j*.13+i*.37)%1;estrella(im,cx+cos(i*2.1)*70,cy+sin(i*2.1)*66,12*sin(pi*t),WH,HI[4])
            if j>=16:m=limpio(im)&(Y<192);im[m&(np.sin(X*.9+Y*.35)>.6-(j-16)*.4)]=WH
        else:
            impacto(im,cx,cy,60,fin,HI,5,15);esquirlas(im,cx,cy,104,(fin+1)/15,HI,18,3,1);vidrios(im,cx,cy,104,(fin+1)/15,20,9,'c')
        F.append(im)
    return F
def g_r():
    F=[]
    for j in range(28):
        im=new();cx,cy=100,104
        if j<2:neg(im,j,LU,54,cx,cy,4)
        elif j<12:
            for z in range(3):gira(im,cx,cy,84,j-1-z*3,[LU,VD,LU][z],10,9,3,1,z)
            g=eo((j-1)/2.6);cascabel(im,cx,cy-10*abs(sin(j*1.1)),44*g,.42*sin(j*1.9))
        elif j==12:cascabel(im,cx,cy,50);m=limpio(im);im[grow(m)]=LU[1];im[m]=WH
        else:
            impacto(im,cx,cy,54,j-11,LU,3,17)
            for z in range(3):s=z*TAU/3+j*.12;t=j-12-z;pincel(im,cx,cy,60+z*10,s,s+1.9,t,14,VD,13,5,1,z+11,2) if t>=0 else 0
        if j>12:vidrios(im,cx,cy,86,(j-12)/16,18,6,'b*bm')
        F.append(im)
    return F
def g_d():
    M=monedas(18,5);F=[]
    for j in range(32):
        im=new();cx,cy,py=105,118,202;corona(im,cx,py,74,j-2,LU,.22,.75,7,22)
        for z,(x0,x1) in enumerate(((30,72),(182,140),(96,106))):trueno(im,(x0,0),(x1,py-4),j-z*1,P('rayo'),6 if z<2 else 8,24,z+2)
        if j<2:neg(im,j,LU,58,cx,cy,1)
        else:
            if j<18:
                g=eo((j-1)/3)*(1.14 if j<5 else 1);b=1-j/18
                for i in range(10):a=i*pi/5+j*.05;l=pm([(cx+cos(a-.10)*34,cy+sin(a-.10)*34),(cx+cos(a)*(98 if i%2 else 82),cy+sin(a)*(98 if i%2 else 82)),(cx+cos(a+.10)*34,cy+sin(a+.10)*34)]);im[l]=LU[2] if j%2 else LU[1]
                estre5(im,cx,cy,64*g,.10*sin(j*.8))
            elif j<20:estre5(im,cx,cy,70);m=limpio(im)&(Y<190);im[grow(m)]=LU[1];im[m]=WH
            else:impacto(im,cx,cy,56,j-18,LU,1,14);vidrios(im,cx,cy,96,(j-19)/14,18,4,'so*')
        lluvia(im,M,j,1,cx,cy,212,29);F.append(im)
    return F
def g_g():
    M=monedas(30,12,(110,230),(6,11));F=[]
    for j in range(62):
        im=new();cx,cy,py=150,146,284;R=126
        if j<2:neg(im,j,LU,98,cx,cy,1)
        elif j<10:
            g=eo((j-1)/3);vortice(im,cx,cy,128,j*2,LU,1,g,4,False,2);esfera(im,cx,cy+8,72*g*(1.05 if j%2 else 1),.12*sin(j*2.1),OR,RJ,cl((j-3)/5))
        elif j==10:esfera(im,cx,cy+8,82);m=limpio(im);im[grow(m)]=LU[2];im[m]=WH
        elif j<39:
            k=j-10;g=eo((k+1)/5)*(1+.03*sin(k*.9))*(1-.90*cl((j-32)/7)**2);charco(im,cx,py,124*min(1,g*1.1),[P('vacio')[0],P('vacio')[1],LU[1],LU[3]],j,40,.13,3);hoyo(im,cx,cy,R,j*1.15,g)
            for i in range(6):                                     # esferas que giran alrededor y se las traga
                a=i*TAU/6+j*.13;s=1-cl((j-26)/11);r=132*g*s
                if r>34:esfera(im,cx+cos(a)*r,cy+sin(a)*r*.72,13*min(1,g)*(.4+.6*s),a,[RJ,VD,AZ_][i%3])
            for z in range(6):a=z*2.4+.5;trueno(im,(cx+cos(a)*52,cy+sin(a)*52),(cx+cos(a)*146,cy+sin(a)*140),k-3-z*4,P('vacio') if z%2 else P('rayo'),5,18,z+9)
        else:
            k=j-39
            if k<2:neg(im,k,LU,106,cx,cy,3)
            else:corona(im,cx,py,120,k-2,LU,.18,.8,3,21);impacto(im,cx,cy,84,k,LU,3,22);nube(im,cx,cy,72,k-2,LU,3,20,40);vidrios(im,cx,cy,146,(k-1)/21,30,8,'oevsmo')
        lluvia(im,M,j,40,cx,cy,298,21);F.append(im)
    return F
def g_p():
    F=[]
    for j in range(42):
        im=new();cx,cy=110,104;g=eo((j+1)/5)*(1-cl((j-35)/7)**2)
        if g>.08:dominio(im,cx,cy,96,j,HI,.36,g,3)
        corona(im,cx,cy,86,j,HI,.36,.8,5,20)
        for i in range(7):t=((j/42)*1.6+i*.29)%1;copo(im,cx+(i-3)*27+6*sin(t*6+i),cy-t*84,8*sin(pi*t)*g,t*2,1,1.6) if g>.4 else 0
        F.append(im)
    return F
def g_n():
    F=[]
    for j in range(18):
        im=new();neg(im,j,RJ,30,55,55,3) if j<2 else nube(im,55,57,36,j-2,FU,6,16,26);gira(im,55,55,46,j-1,LU,9,6);vidrios(im,55,55,50,(j-1)/14,13,2,'vom');F.append(im)
    return F
def reno(im,x,y,s,w,nariz=1,lejos=0):
    """reno galopando hacia la derecha; w = fase"""
    p=[tuple(int(c*(.72 if lejos else 1)) for c in q) for q in MR];y+=2.2*sin(w*2)*s;Q=lambda u,v:(x+u*s,y+v*s);L=[]
    for i,(u,f) in enumerate(((-15,0),(-11,.9),(13,2.6),(17,3.5))):
        a=.75*sin(w+f);k=Q(u+sin(a)*9,8+cos(a)*8);t=(k[0]+(sin(a)*8-4*max(0,cos(w+f)))*s,k[1]+(8+2*cos(a))*s);L.append((line(Q(u,5),k,2.3*s)|line(k,t,1.7*s),cir(t[0],t[1],2.1*s),i%2))
    cu=(np.hypot((X-Q(0,0)[0])/(20*s),(Y-Q(0,0)[1])/(9.5*s))<1)|cir(*Q(13,-1),9*s);ne=pm([Q(9,-5),Q(20,4),Q(29,-15),Q(20,-20)]);ca=(np.hypot((X-Q(29,-20)[0])/(9.5*s),(Y-Q(29,-20)[1])/(6.6*s))<1)|cir(*Q(37,-17),4.4*s);co=cir(*Q(-20,-5),3.6*s);or_=pm([Q(20,-23),Q(11,-27),Q(18,-18)])
    an=np.zeros((H,W),bool)
    for d in(0,5):
        for a,b in(((24-d,-25),(19-d,-37)),((19-d,-37),(23-d,-46)),((20-d,-34),(11-d,-38)),((11-d,-38),(10-d,-44)),((22-d,-30),(29-d,-38)),((29-d,-38),(30-d,-44))):an|=line(Q(*a),Q(*b),1.25*s)
    M=cu|ne|ca|co|or_
    for l,c,_ in L:M|=l|c
    im[grow(an)]=LN;im[an]=OR[2] if not lejos else OR[1];im[grow(M)]=LN
    for l,c,z in L:im[l]=p[1] if z else p[2];im[c]=p[0]
    sh3(im,cu|ne,p,max(1,int(2*s)),LN);im[co]=WH;im[or_]=p[1];sh3(im,ca,p[1:],1,LN);im[cir(*Q(30,-21),1.5*s)]=LN;im[line(Q(12,-13),Q(23,-1),1.9*s)]=RJ[2];im[cir(*Q(19,0),2.5*s)]=OR[3];im[pm([Q(-9,-9),Q(8,-9),Q(7,1),Q(-8,1)])&cu]=RJ[2];im[pm([Q(-9,-1),Q(8,-1),Q(7,2),Q(-8,2)])&cu]=OR[3]
    n=Q(41,-18)
    if nariz:im[cir(*n,6*s)&(BAY<.4)]=RJ[3]
    im[grow(cir(*n,2.6*s))]=LN;im[cir(*n,2.8*s)]=RJ[2] if nariz else LN;im[cir(n[0]-1,n[1]-1,1*s)]=WH
def g_u():
    F=[];N=16
    for j in range(N):
        im=new();w=TAU*j/N;bo=3*sin(w);S=lambda u,v:(92+u+(v*.02)*sin(w),146+v+bo)
        # estela de nieve y polvo de oro que va dejando
        for z,(y0,c,a,g) in enumerate(((206,HI[0],6,15),(209,HI[1],5,12),(212,HI[2],4,8),(214,WH,3,3.4))):
            t=y0+a*np.sin(X*TAU/85-w+z*.6)+3*np.sin(X*TAU/42.5-w*2+z)-(X-60)*.10;e=np.clip((X+4)/60,0,1)*np.clip((322-X)/70,0,1);im[(abs(Y-t)<g*e)]=c
        for i in range(16):t=((j/N)+(i*.382)%1)%1;x=300-t*280;y=196-i*47%38+22*sin(t*5+i)-(x-60)*.06;(copo(im,x,y,7*sin(pi*t)+1,t*4,1,1.7) if i%3==0 else estrella(im,x,y,9*sin(pi*t),WH,LU[1]))
        r1=(216,134+bo*.4);r2=(278,120-bo*.4)
        for a,b in((S(52,8),(r1[0]+10,r1[1]-2)),((r1[0]+10,r1[1]-2),(r2[0]+8,r2[1]-2))):l=line(a,b,1.2);im[grow(l)]=LN;im[l]=OR[3]
        reno(im,r1[0]-8,r1[1]-13,1,w+2.4,0,1);reno(im,r2[0]-8,r2[1]-11,1,w+.9,0,1);reno(im,*r1,1.12,w,0);reno(im,*r2,1.12,w+1.5,1)
        # costal con regalos
        cs=(np.hypot((X-S(-26,0)[0])/36,(Y-S(0,-30)[1])/38)<1)|pm([S(-46,-58),S(-4,-58),S(-12,-30),S(-40,-30)])
        for u,v,s,a,p,q in((-46,-66,11,-.35,VD,RJ),(-8,-67,10,.35,AZ_,OR),(-27,-76,13,.05,RJ,OR)):regalo(im,*S(u,v+1.2*sin(w+u)),s,a,p,q)
        im[grow(grow(cs))]=LN;sh3(im,cs,MR,3,LN);l=line(S(-48,-57),S(-3,-57),2.6);im[grow(l)]=LN;im[l]=OR[3]
        # trineo
        cu=pm([S(-66,-34),S(-58,-37),S(-50,-20),S(20,-14),S(34,-20),S(46,-40),S(54,-41),S(56,-32),S(44,-4),S(30,20),S(-44,20),S(-60,2)]);im[grow(grow(cu))]=LN;sh3(im,cu,RJ,3,LN)
        for T in((S(-67,-36),S(-57,-38),S(-49,-21),S(20,-15),S(34,-21),S(46,-41),S(55,-42)),):
            for a,b in zip(T,T[1:]):l=line(a,b,2.6);im[grow(l)&~cu]=LN;im[l]=WH
        for a,b in((S(-54,12),S(34,12)),):im[line(a,b,1.6)]=OR[3]
        estre5(im,*S(-6,-1),10);[copo(im,*S(u,-1),6,.3,1,1.7) for u in(-34,22)]
        ru=[S(-70,34),S(-40,37),S(34,37),S(56,30),S(66,16),S(62,6),S(54,8)]
        for u in(-40,-6,26):l=line(S(u,20),S(u-3,36),1.8);im[grow(l)]=LN;im[l]=OR[2]
        R_=np.zeros((H,W),bool)
        for a,b in zip(ru,ru[1:]):R_|=line(a,b,2.5)
        im[grow(R_)]=LN;im[R_]=OR[3];im[R_&(np.roll(R_,3,0)==0)]=OR[5]
        f=S(56,-26);im[cir(*f,9)&(BAY<.45)]=LU[2];im[grow(cir(*f,4.4))]=LN;im[cir(*f,4.4)]=LU[2] if j//4%2 else LU[3]
        F.append(im)
    return F
