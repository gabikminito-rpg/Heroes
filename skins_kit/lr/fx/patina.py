exec(open('/tmp/fx4/base5.py').read())
def plu(im,x,y,L,a,i=0):pluma(im,x,y,L,a,CIS if i%4 else CRI)
def cristal(im,x,y,h,w,a):crystal(im,x,y,h,w,a,CRI)
def alon(im,x,y,s,sd,ab,al=0,p=CIS):
    """ala de cisne: ab 0..1 = abierta"""
    for fila,(n,l0,wd) in enumerate(((9,1.65,.17),(7,1.05,.16),(5,.62,.15))):
        for i in range(n):
            t=i/(n-1);b=lerp(.9,-1.35+t*1.75,ab)+al*(1-t*.4);L=s*l0*(1-.42*abs(t-.22)**1.1)*(.55+.45*ab);bx=x+sd*s*(.02+.30*(1-t)*ab);by=y-s*.10*(1-t)
            P_=[(bx+sd*cos(b)*L*u,by+sin(b)*L*u+.10*L*u*u) for u in np.linspace(0,1,8)];n_=len(P_);w=s*wd*(1-.25*t);A_,B_=[],[]
            for j,(xx,yy) in enumerate(P_):
                a=P_[max(0,j-1)];c=P_[min(n_-1,j+1)];dx,dy=c[0]-a[0],c[1]-a[1];d=math.hypot(dx,dy)+.01;u=j/(n_-1);z=w*(.4+.6*sin(pi*min(1,u*.86+.08)))*(1 if u<.86 else .55);A_.append((xx-dy/d*z,yy+dx/d*z));B_.append((xx+dy/d*z,yy-dx/d*z))
            m=pm(A_+B_[::-1]);im[grow(m)]=p[0];im[m]=p[1] if (i+fila)%2 else p[2];im[pm(A_+P_[::-1])&m]=p[2] if (i+fila)%2 else p[3];im[path(P_[:-1],.6)&m]=p[4] if fila==0 else p[3]
def cisne(im,x,y,s,ab,al=0,f=0,fl=1):
    """cisne negro de lado con las alas levantadas"""
    T=lambda P_:[(x+s*u*fl,y+s*v) for u,v in P_]
    alon(im,x-.30*s*fl,y-.10*s,s*1.15,-fl,ab,al);alon(im,x+.02*s*fl,y-.12*s,s*1.05,fl,ab*.92,al)
    m=pm(T([(-1.25,-.38),(-.8,-.30),(-.2,-.46),(.42,-.34),(.78,.02),(.62,.36),(.1,.52),(-.6,.44),(-1.0,.10)]));sh3(im,m,CIS,max(1,int(s*.12)))
    P_=[(.58,-.02),(.92,-.30),(.86,-.72),(.62,-1.06),(.60,-1.42),(.84,-1.62),(1.06,-1.56)];Q=[]
    for i in range(len(P_)-1):
        for u in np.linspace(0,1,5)[:-1]:Q.append((lerp(P_[i][0],P_[i+1][0],u),lerp(P_[i][1],P_[i+1][1],u)))
    n=path(T(Q),.17*s,.11*s);im[grow(n)&~m]=CIS[0];im[n]=CIS[1];im[n&~sft(n,1,1)]=CIS[3]
    c=T([(1.02,-1.56)])[0];h=cir(*c,.18*s);im[grow(h)]=CIS[0];im[h]=CIS[1];im[h&~sft(h,1,1)]=CIS[3];b=pm(T([(1.14,-1.66),(1.52,-1.42),(1.12,-1.42)]));im[grow(b)]=CRI[0];im[b]=CRI[2];im[b&~sft(b,0,1)]=CRI[4];disc(im,c[0]+fl*s*.03,c[1]-s*.05,max(1,round(s*.05)),CRI[3])
    k=pm(T([(.86,-1.74),(.84,-2.0),(.94,-1.86),(1.02,-2.06),(1.10,-1.86),(1.20,-2.0),(1.18,-1.74)]));im[grow(k)]=ORA[0];im[k]=ORA[3]
# --- basico: esfera carmesi entre plumas negras
def at_a(im,f,S):
    cx,cy=82,44
    if f<16:
        for i in range(10):
            k=(f*.085+i/10)%1;a=k*8+i*2.1;x=cx-12-62*k;y=cy+(6+13*k)*sin(a)
            if i%3==2:im[star(round(x),round(y),8*(1-k)+1.5)]=(CRI[3],WH)[i%2]
            else:plu(im,x,y,17*(1-.5*k),a*.5+pi*.05,i)
        for z in range(2):
            m=path([(cx-8-q*3.2,cy+10*sin(q*.38-f*.75+z*pi)*(1-q/24)) for q in range(20)],2.4,.5);im[grow(m)]=CRI[0] if z else CIS[0];im[m]=CRI[3] if z else CIS[3]
        for i in range(6):a=f*.35+i*TAU/6;cristal(im,cx+cos(a)*11,cy+sin(a)*11,11,6,a+pi/2)
        m=cir(cx,cy,13);im[grow(m)]=CRI[0];sh3(im,m,CRI,3);flake(im,cx,cy,9.5,f*.25,[CRI[1],CRI[1],CRI[4],WH,WH,WH]);im[star(cx+5,cy-5,11+5*(f%2))]=WH;return
    e=f-16;hit(im,cx,cy,e,[CRI[1],CRI[2],CIS[3],CRI[4],CRI[4],WH],1.05)
    if e<9:
        for i in range(8):a=i*TAU/8+.2;cristal(im,cx+cos(a)*(4+2*e),cy+sin(a)*(4+2*e),19*(1-e/10),8*(1-e/10),a+pi/2)
    q=random.Random(5)
    for i in range(9):a=i*TAU/9+.3;d=(12+32*eo(e/6))*q.uniform(.7,1.1);plu(im,cx+cos(a)*d,cy+sin(a)*d*.9+.4*e*e*.5,max(3,16-e*1.2),a+e*.28,i)
    polvo(im,cx,cy,e,10,10,42,[CRI[3],WH,CIS[4]],3)
# --- habilidad: remolino de plumas, dos alas que se cierran y la prision de cristal (15)
def at_s(im,f,S):
    cx=72;out=f-42
    if f<19:
        k=eo(f/8)
        for i in range(22):
            u=((i/22+f*.035)%1);a=u*TAU*2.2-f*.5;R=(48-26*u)*(1 if f<12 else 1-.5*cl((f-12)/6));plu(im,cx+R*cos(a),126-96*u*k+7*sin(a),15*(1-.3*u)*(1-cl((f-15)/4)),a+pi/2,i) if f<18 else None
    if 4<=f and out<0:   # alas que lo encierran
        ab=1-.72*eo((f-6)/10);g=eo((f-3)/5)
        for sd in(-1,1):alon(im,cx+sd*lerp(6,22,1-ab),92+4*(1-g),40*g,sd,ab,.05*sin(f*.4))
    if f>=12 and out<0:
        for i,(dx,h,w,a) in enumerate(((-34,38,15,-.45),(34,42,16,.42),(-20,60,19,-.2),(22,56,18,.2),(0,80,28,0),(-46,22,11,-.7),(46,24,11,.7),(-9,32,14,-.1),(13,28,13,.12))):cristal(im,cx+dx,128,h*eo((f-12-i%3)/4),w,a)
        if f>18:
            for i in range(3):glint(im,cx+(-18,16,2)[i],(86,72,56)[i],(4,9,15,9,4,0,0,0)[(f+i*3)%8],(CRI[1],CRI[4]))
            for i in range(4):u=(f*.028+i/4)%1;plu(im,cx+(-52,46,-30,56)[i]+8*sin(u*8+i),10+112*u,12*sin(pi*u)+1,.9*sin(u*9+i)+i,i+1)
    j=f-15;hit(im,cx,82,j,[CRI[1],CRI[2],CIS[3],CRI[4],CRI[4],WH],1.8);polvo(im,cx,86,j,15,16,60,[CRI[3],WH,CIS[4]],2,10)
    if out>=0:
        k=out/15;q=random.Random(9)
        for i in range(24):
            a=q.uniform(0,TAU);v=q.uniform(20,72);xx,yy=cx+cos(a)*v*eo(k*1.6),88+sin(a)*v*.8*eo(k*1.6)+40*k*k
            if i%2:cristal(im,xx,yy,13*(1-k),6*(1-k),a+k*3)
            else:plu(im,xx,yy,15*(1-.7*k),a+out*.25,i//2)
        hit(im,cx,88,out,[CRI[1],CRI[2],CIS[3],CRI[4],CRI[4],WH],1.6)
    piso(im,142)
# --- ultimate: el lago del cisne negro
HT=[22,36,50]
def at_u(im,f,S):
    cx=112;g=eo(f/9)*(1-cl((f-70)/8));out=f-68
    if g>.04:
        # luna carmesi
        k=g*eo((f-1)/9);r=36*k;m=cir(cx,48,r);a_=np.hypot(X-cx,Y-48);im[(a_<r*1.28)&(BAY<.34)]=CRI[1];im[(a_<r*1.13)&(BAY<.7)]=CRI[2];im[grow(m)]=CRI[0];im[m]=CRI[3];im[m&~sft(m,4,4)]=CRI[4];im[m&~sft(m,-4,-4)]=CRI[2]
        for u,v,c in((-.34,-.22,.20),(.34,.12,.16),(-.08,.44,.12),(.14,-.5,.10)):q=cir(cx+u*r,48+v*r,c*r);im[q&m]=CRI[2]
        # lago negro
        r2=np.hypot(X-cx,(Y-140)/.23);t=np.arctan2(Y-140,X-cx);R=104*g*(1+.02*np.sin(9*t));w=r2<R;im[grow(w)]=CIS[0];im[w]=(22,16,40);im[w&(r2>R-5)]=CIS[3];im[w&(np.sin(X*.10+Y*1.3-f*.35)>.84)]=CIS[2]
        rf=w&(abs(X-cx)<24*k*(1-.25*np.sin(Y*1.5+f*.5)));im[rf&(np.sin(Y*1.9-f*.5)>-.35)]=CRI[2];im[rf&(abs(X-cx)<13*k)&(np.sin(Y*1.9-f*.5)>.1)]=CRI[3]
        for z in range(2):u=((f*.035+z*.5)%1);aro(im,cx,140,R.mean()*u*.9 if hasattr(R,'mean') else 90*u,20*u*g,1.2,CIS[3])
    if g>.1 and out<0:
        lle=eo((f-5)/9);ab=.30+.12*sin(f*.25)
        for h in HT:
            j=f-h
            if -7<=j<0:ab=lerp(ab,1.05,eo((j+7)/6))
            elif 0<=j<9:ab=lerp(1.05,.45,eo(j/9))
        cisne(im,cx+(1-lle)*-120-8,117+1.5*sin(f*.3),27*(.6+.4*lle),ab,.10*sin(f*.5),f)
    if 6<f<64:
        for i in range(12):
            q=random.Random(i);u=(f*.016*q.uniform(.8,1.3)+q.random())%1;plu(im,q.uniform(8,216)+9*sin(u*9+i),-6+150*u,(9+7*q.random())*min(1,eo((f-6-i)/5)),.9*sin(u*10+i)+i,i)
    for n,h in enumerate(HT):
        XS_=((58,96,160),(38,126,182),(76,112,144,190,28))[n]
        for i,x in enumerate(XS_):
            j=f-h-i
            if 0<=j and out<0:cristal(im,x,144+(i%2)*6,(48,56,80)[n]*(1 if i%2==0 else .78)*eo((j+1)/4),(16,18,23)[n],(-.16,.12,.05,.2,-.2)[i%5]);cristal(im,x+11,146+(i%2)*5,28*eo(j/4),10,.4);cristal(im,x-11,146+(i%2)*5,24*eo(j/4),9,-.42)
            hit(im,x,140,j,[CRI[1],CRI[2],CIS[3],CRI[4],CRI[4],WH],1.25 if n<2 else 1.7,.4)
        j=f-h
        if 0<=j<13:aro(im,cx,140,16+100*eo(j/9),4+20*eo(j/9),max(1.3,6*(1-j/13)),CRI[3],CRI[0])
        polvo(im,cx,112,j,16,18,100,[CRI[3],WH,CIS[4]],n,12)
    if out>=0:
        if out<2:im[star(cx,96,130)]=WH;im[star(cx,96,86,1)]=CRI[4]
        k=out/17;q=random.Random(11)
        if out<9:cisne(im,cx-6,112-out*4,24*(1+.05*out),1.1,-.12*out,f) if out>1 else None
        for i in range(46):
            a=q.uniform(0,TAU);v=q.uniform(26,120);xx,yy=cx+cos(a)*v*eo(k*1.5),98+sin(a)*v*.62*eo(k*1.5)+46*k*k
            if k<q.uniform(.6,1):
                if i%5<2:cristal(im,xx,yy,16*(1-k*.8),7*(1-k*.7),a+k*3)
                else:plu(im,xx,yy,19*(1-.6*k),a+out*.22,i)
        hit(im,cx,98,out,[CRI[1],CRI[2],CIS[3],CRI[4],CRI[4],WH],2.6,.8,11);polvo(im,cx,98,out,17,26,110,[CRI[3],WH,CIS[4]],5,16)
    piso(im,166)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(132,88,26,at_a,2,6,9),s=(144,144,58,at_s,1,5,10),u=(232,168,86,at_u,1,6,10))[k];fr=salva('px_patina_cisne_'+k,*d);Q=dict(a=[2,8,14,16,17,19,21,24],s=[3,7,10,13,15,17,20,28,38,42,45,49],u=[5,12,18,21,23,28,35,38,46,50,54,62,68,70,73,77])[k];ver(fr,Q,4,dict(a=3,s=2,u=2)[k],f'/tmp/fx4/w_{k}.png')
