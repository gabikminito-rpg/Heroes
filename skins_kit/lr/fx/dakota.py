exec(open('/tmp/fx4/base5.py').read())
# --- basico: bala de plasma con estela de estrellas
def at_a(im,f,S):
    cx,cy=83,44
    if f<16:
        for i in range(12):
            k=(f*.09+i/12)%1;x=cx-12-66*k;y=cy+(-14,8,-6,15,3,-17,6,-10,17,-3,11,-12)[i]*(.4+.8*k)
            if i%4==0:star5(im,x,y,6.5*(1-.6*k),f*.4+i,ORA,1)
            else:im[star(round(x),round(y),8*(1-k)+1.5)]=(CIAN[3],MAGE[3],WH)[i%3]
        for s,c in((11,MAGE[1]),(8.4,MAGE[2]),(5.6,CIAN[2]),(3.2,CIAN[4]),(1.5,WH)):
            m=(X<cx)&(X>cx-62)&(abs(Y-cy-2.4*np.sin(X*.16-f*1.1)*np.clip((cx-X)/40,0,1))<s*np.clip((X-cx+62)/62,0,1)**.8);im[grow(m) if s==11 else m]=MAGE[0] if s==11 else c;im[m]=c
        for q in range(3):aro(im,cx-14-q*15+((f*2)%15)*.5,cy,3.2+q*.6,12-q*2.2,2,MAGE[3] if q%2 else CIAN[3],MAGE[0])
        m=ell(cx-3,cy,13,8.4);im[grow(m)]=CIAN[0];im[m]=CIAN[2];im[ell(cx-1,cy-1,9,5.2)]=CIAN[3];im[ell(cx+2,cy-1.5,5,2.6)]=WH;im[star(cx+8,cy,15+5*(f%2))]=WH;return
    e=f-16;supernova(im,cx,cy,e,MAGE,CIAN,.62,10);hit(im,cx,cy,e,[MAGE[1],MAGE[2],CIAN[3],CIAN[4],ORA[4],WH],.95);polvo(im,cx,cy,e,10,16,44,[ORA[3],CIAN[3],MAGE[3],WH],3)
# --- habilidad: lazo de plasma (llega en 16)
def arc_(x,y,rx,ry,a0=0,n=30,w=0,f=0):return [(x+(rx+w*sin(z*2.1+f))*cos(a0+z*TAU/(n-1)),y+(ry+w*.5*sin(z*1.7-f))*sin(a0+z*TAU/(n-1))) for z in range(n)]
def at_s(im,f,S):
    cx,cy=80,72;g=1-cl((f-42)/6)
    if f<16:
        k=eo((f+1)/5);u=cl((f-8)/8)**1.7;y=lerp(18+4*sin(f*.8),cy,u);rx,ry=lerp(34,40,u)*k,lerp(11,13,u)*k;tubo(im,[(0,100),(12,70-10*u),(34,34+18*u),(cx-rx*.95,y)],2.6,CIAN);tubo(im,arc_(cx,y,rx,ry,f*.6,30,1.4,f),3.4,CIAN)
        for i in range(5):a=f*.75+i*TAU/5;im[star(round(cx+rx*cos(a)),round(y+ry*sin(a)),9)]=(WH,ORA[3],MAGE[3])[i%3]
    elif g>.05:
        t=eo((f-15)/5);w=1.6*sin(f*1.2)
        P_=[(z*(cx-20)/14,100-28*z/14*(1.2-.2*z/14)+4*sin(z*.8-f*.9)) for z in range(15)];tubo(im,P_,2.4*g,CIAN)
        for i in range(3):
            y=cy-16+i*15;rx,ry=(38-15*t+(i%2)*2)*(1+.03*sin(f*.7+i)),10-3*t;tubo(im,arc_(cx+w,y,rx,ry,0,30,.8,f+i),3*g,CIAN if i!=1 else MAGE)
        k=eo((f-18)/6)*g   # orbita: el enemigo queda flotando en su propio planeta
        for i in range(3):
            a=f*.16+i*TAU/3;x,y=cx+46*k*cos(a),cy+4+17*k*sin(a)
            if i==0:saturno(im,x,y,7.5*k,-.4)
            else:star5(im,x,y,7*k,f*.12+i,ORA if i==1 else [MAGE[0],MAGE[1],MAGE[2],MAGE[3],MAGE[4],WH],1)
        for i in range(4):   # descargas
            if (f+i*3)%7<2:a=i*TAU/4+f*.3;zap(im,(cx+20*cos(a),cy+22*sin(a)),(cx+34*cos(a+.5),cy+34*sin(a+.5)),f+i,5,CIAN)
    supernova(im,cx,cy,f-16,MAGE,CIAN,.7,10);hit(im,cx,cy,f-16,[MAGE[1],MAGE[2],CIAN[3],CIAN[4],ORA[4],WH],1.25);polvo(im,cx,cy,f-16,14,18,58,[ORA[3],CIAN[3],MAGE[3],WH],6,8)
# --- ultimate: duelo en orbita. 6 tiros = 6 estrellas; al final la constelacion revienta
HT=[24,28,32,36,40,52];cx0,cy0=112,96
PT=[(cx0+a,cy0+b) for a,b in((-20,-14),(17,-20),(25,8),(-2,22),(-26,10),(0,-2))]
def mira(im,x,y,R,a,p,k):
    if k<=.05:return
    aro(im,x,y,R,R,2,p[2],p[0]);aro(im,x,y,R*.62,R*.62,1.4,p[3])
    for i in range(4):b=a+i*pi/2;q=line((x+cos(b)*R*.72,y+sin(b)*R*.72),(x+cos(b)*R*1.24,y+sin(b)*R*1.24),1.3);im[grow(q)]=p[0];im[q]=p[4]
    for i in range(3):b=-a*1.6+i*TAU/3;m=pm(tr([(-3.4,-R*1.36),(3.4,-R*1.36),(0,-R*1.16)],b,1,x,y));im[m]=MAGE[3]
def at_u(im,f,S):
    for i in range(26):   # cielo de estrellas
        q=random.Random(i);x,y=q.uniform(4,220),q.uniform(4,150);on=eo((f-i*.3)/5)*(1-cl((f-56-i*.2)/8))
        if on>.1:im[star(round(x),round(y),(2+4.5*abs(sin(f*.18+i*1.7)))*on)]=(WH,CIAN[3],MAGE[3])[i%3]
    n=sum(f>=h for h in HT);ps=eo(f/10);out=cl((f-52)/4)
    if out<1:saturno(im,112,30+(1-ps)*-60+1.5*sin(f*.2),19*(1-out*.6),-.32+.04*sin(f*.15),MAGE,CIAN,6,n)
    k=eo((f-8)/7)*(1-cl((f-52)/3));R=(62-34*eo((f-9)/8)) if f<24 else 28+1.5*sin(f*.8);mira(im,cx0,cy0,R*(k if f>50 else 1),f*.09,CIAN,k)
    for i in range(1,min(n,6)):   # la constelacion se va uniendo
        a,b=PT[i-1],PT[i];kk=eo((f-HT[i])/3)
        if kk>0 and f<56:q=line(a,(lerp(a[0],b[0],kk),lerp(a[1],b[1],kk)),1);im[grow(q)]=CIAN[1];im[q]=CIAN[4]
    for i,((x,y),h) in enumerate(zip(PT,HT)):
        j=f-h;L=i==5
        if 0<=j<5:
            w=(6 if not L else 17)*(1-j/5);a=(-8,cy0+22-(i%3)*16)
            for z,c in((1.5,MAGE[1]),(1.15,MAGE[2]),(.75,CIAN[2]),(.45,CIAN[4]),(.2,WH)):
                d,kk=seg(a,(x,y),1);im[(d<w*z*(.35+.65*kk))&(kk>j*.16)]=c
        if 0<=j and f<57:star5(im,x,y,(7+5*(1-cl(j/4)))*(1.25 if f>=50 else 1),j*.12+i,ORA,1)
        if not L:hit(im,x,y,j,[MAGE[1],MAGE[2],CIAN[3],CIAN[4],ORA[4],WH],1.05);polvo(im,x,y,j,10,9,36,[ORA[3],CIAN[3],MAGE[3]],i,6)
    if 45<=f<52:   # carga del ultimo tiro
        k=(f-45)/7
        for i in range(8):a=i*TAU/8+f*.3;d=72*(1-k);im[line((cx0+cos(a)*d,cy0+sin(a)*d),(cx0+cos(a)*(d+16*(1-k)),cy0+sin(a)*(d+16*(1-k))),1.3)]=CIAN[3] if i%2 else MAGE[3]
        aro(im,cx0,cy0,60*(1-k)+6,60*(1-k)+6,2.4,WH,CIAN[1])
    j=f-53
    if j>=0:
        supernova(im,cx0,cy0-4,j,MAGE,CIAN,1.75,19)
        if j<15:aro(im,cx0,cy0-4,20+96*eo(j/10),7+30*eo(j/10),max(1.6,8*(1-j/15)),CIAN[3],MAGE[0])
        hit(im,cx0,cy0-4,j,[MAGE[1],MAGE[2],CIAN[3],CIAN[4],ORA[4],WH],2.3,1,10);polvo(im,cx0,cy0-6,j,20,52,116,[ORA[3],CIAN[3],MAGE[3],WH,ORA[4]],9,12)
        q=random.Random(3)
        for i in range(9):
            a=i*TAU/9+.2;d=96*eo(j/14)*q.uniform(.6,1);z=9*(1-j/20)
            if z>2:star5(im,cx0+cos(a)*d,cy0-4+sin(a)*d*.72,z,a+j*.25,ORA if i%3 else MAGE,1)
    piso(im,202)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(132,88,26,at_a,2,6,9),s=(144,144,50,at_s,1,6,10),u=(224,204,76,at_u,1,6,10))[k];fr=salva('px_dakota_galaxia_'+k,*d);Q=dict(a=[2,8,14,16,17,19,21,24],s=[2,6,11,14,16,18,21,26,31,36,43,46],u=[6,14,20,24,25,29,33,37,41,46,50,52,53,55,58,62])[k];ver(fr,Q,4,dict(a=3,s=2,u=2)[k],f'/tmp/fx4/v_{k}.png')
