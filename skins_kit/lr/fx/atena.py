exec(open('/tmp/fx4/base.py').read())
# ------------------------------------------------ buho de medianoche
def buho(im,x,y,s,al,til=0,ojo=1,p=NOC,garra=0,pico=0):
    """al: -1 alas arriba .. 1 abajo. til: inclinacion"""
    T=lambda P_:tr(P_,til,s,x,y);u=lambda a,b:T([(a,b)])[0]
    for sd in(-1,1):
        for fila,(n,le,wd) in enumerate(((7,1.75,.20),(5,1.05,.18))):
            for i in range(n):
                t=i/(n-1);an=(-.95+t*1.5)*(1 if fila==0 else .9)+al*.75;bx,by=.34+.42*(1-t)*.6,-.18+.30*t-.12*fila;L=le*(1-.28*abs(t-.25)-.1*t)
                ux,uy=cos(an)*sd,sin(an);nx,ny=-uy,ux;b=(bx*sd,by);w=wd*(1.1-.2*t)
                Q=[(b[0]-nx*w*.5,b[1]-ny*w*.5),(b[0]+ux*L*.6-nx*w,b[1]+uy*L*.6-ny*w),(b[0]+ux*L,b[1]+uy*L),(b[0]+ux*L*.72+nx*w*.8,b[1]+uy*L*.72+ny*w*.8),(b[0]+nx*w*.6,b[1]+ny*w*.6)]
                m=pm(T(Q));im[grow(m)]=p[0];im[m]=p[1] if (i+fila)%2 else p[2]
                e=pm(T([(b[0]+ux*L*.6-nx*w,b[1]+uy*L*.6-ny*w),(b[0]+ux*L,b[1]+uy*L),(b[0]+ux*L*.72+nx*w*.8,b[1]+uy*L*.72+ny*w*.8)]));im[e&m]=p[3] if fila==0 else p[2];
                if fila==0:im[path(T([b,(b[0]+ux*L*.9,b[1]+uy*L*.9)]),.5)&m]=p[3]
    for i in(-1,0,1):   # cola
        m=pm(T([(i*.16-.1,.55),(i*.26-.12,1.12),(i*.3,1.24),(i*.26+.12,1.12),(i*.16+.1,.55)]));im[grow(m)]=p[0];im[m]=p[2] if i else p[1]
    m=ell(*u(0,.22),.50*s,.62*s,til);im[grow(m)]=p[0];im[m]=p[1];pe=ell(*u(0,.32),.34*s,.46*s,til);im[pe]=(226,206,170)
    for r in range(3):
        for z in range(-1+r%2*0,2):
            c=u(z*.2+(r%2)*.1,.14+r*.18);q=cir(*c,max(1,.09*s));im[q&pe&~sft(q,0,-max(1,int(s*.05)))]=(168,128,86)
    if garra:
        for sd in(-1,1):
            for z in(-1,0,1):a,b=u(sd*.24,.74),u(sd*.24+z*.13,1.02+.06*(z==0));q=line(a,b,max(1,s*.05));im[grow(q)]=GOLD[0];im[q]=GOLD[3]
    for sd in(-1,1):   # orejas
        m=pm(T([(sd*.16,-.70),(sd*.52,-1.12),(sd*.52,-.46)]));im[grow(m)]=p[0];im[m]=p[1];im[pm(T([(sd*.28,-.72),(sd*.46,-.98),(sd*.46,-.6)]))]=(214,176,120)
    m=ell(*u(0,-.42),.56*s,.46*s,til);im[grow(m)]=p[0];im[m]=p[2];im[m&~sft(m,2,2)]=p[3];im[m&~sft(m,-2,-2)]=p[1]
    fr=pm(T([(-.2,-.86),(.2,-.86),(0,-.5)]));im[fr&m]=p[1]
    for sd in(-1,1):
        c=u(sd*.25,-.42);e=cir(*c,.25*s);im[grow(e)]=p[0];im[e]=GOLD[4];im[cir(*c,.21*s)]=GOLD[2];im[cir(*c,.16*s)]=GOLD[3]
        if ojo>.3:im[ell(*c,.10*s,.13*s*ojo)]=(20,16,40);disc(im,c[0]-.1*s,c[1]-.12*s,max(1,round(s*.06)),WH)
        else:im[cir(*c,.25*s)]=p[2];im[path([(c[0]-.18*s,c[1]),(c[0],c[1]+.08*s),(c[0]+.18*s,c[1])],.8)]=p[0]
    m=pm(T([(-.09,-.36),(.09,-.36),(0,-.12)]));im[grow(m)]=GOLD[0];im[m]=(255,150,44)
# --- basico: pluma de luz
def at_a(im,f,S):
    cx,cy=84,44
    if f<16:
        for i in range(9):
            k=(f*.085+i/9)%1;x=cx-14-62*k;y=cy+(-13,9,-5,14,2,-17,6,-9,17)[i]*(.5+.7*k)
            if i%3==0:luna(im,x,y,4.6*(1-.4*k),f*.4+i,LUN)
            elif i%3==1:pluma(im,x,y,13*(1-.45*k),pi*.06*sin(f*.5+i),NOC)
            else:im[star(round(x),round(y),6*(1-k)+1)]=GOLD[4]
        for s,c in((8,NOC[2]),(5,NOC[3]),(2.4,WH)):
            m=(X<cx)&(X>cx-54)&(abs(Y-cy-2.6*np.sin(X*.13-f*.8)*np.clip((cx-X)/40,0,1))<s*np.clip((X-cx+54)/54,0,1)**.9);im[grow(m) if s==8 else m]=NOC[1] if s==8 else c;im[m]=c
        pluma(im,cx-6,cy,46,.05*sin(f*1.3),[NOC[0],LUN[1],LUN[2],LUN[4],GOLD[3]],.05);im[star(cx+14,cy,13+5*(f%2))]=WH;return
    e=f-16
    if e<8:luna(im,cx,cy,12+3.1*e,-.9+e*.05,LUN,.80+.02*e,.36-.03*e)
    hit(im,cx,cy,e,[NOC[1],NOC[2],GOLD[3],GOLD[4],LUN[3],WH],1.05)
    q=random.Random(5)
    for i in range(9):
        a=i*TAU/9+.3;d=(10+30*eo(e/6))*q.uniform(.7,1.1);pluma(im,cx+cos(a)*d,cy+sin(a)*d*.9+.35*e*e*.5,max(3.2,15-e*1.2),a+e*.28,NOC if i%3 else LUN)
    polvo(im,cx,cy,e,10,16,42,[GOLD[4],LUN[3],GOLD[3],WH],3)
# --- habilidad: buho en picada, pasa por cada punto que pega
XS=[70,152,112,44,180];HS=[6,11,16,21,26]
def pos(f):
    K=[(-1,112,30)]+[(h,x,104-(i%2)*10) for i,(h,x) in enumerate(zip(HS,XS))]+[(38,214,46)]
    for a,b in zip(K,K[1:]):
        if a[0]<=f<b[0]:
            k=(f-a[0])/(b[0]-a[0]);kk=k*k*(3-2*k) if a[0]>=6 and b[0]<=26 else (k**1.35 if a[0]<6 else eo(k));y=lerp(a[2],b[2],kk)-(52*sin(pi*k) if a[0]>=6 and b[0]<=26 else 0);return lerp(a[1],b[1],kk),y
    return K[-1][1:]
def at_s(im,f,S):
    if f<24:   # luna que mira de fondo
        g=eo((f+1)/7)*(1-cl((f-19)/5));r=30*g
        if r>2:m=cir(112,30,r);im[grow(grow(m))]=NOC[1];im[m]=LUN[3];im[m&~sft(m,3,3)]=WH;im[m&~sft(m,-3,-3)]=LUN[2];[im.__setitem__(cir(112+a*g,30+b*g,c*g)&m,LUN[2]) for a,b,c in((-9,-7,6),(10,3,4.5),(-3,12,3.4))]
    for i,(x,h) in enumerate(zip(XS,HS)):   # zarpazos que deja
        j=f-h;y=112-(i%2)*10
        if 0<=j<16:
            for z in(-1,0,1):
                k=cl((j-4)/11);d=1 if i%2 else -1;P_=[(x+z*11+d*(26*(1-t)-13)+d*5*sin(t*pi),y-34+58*t) for t in np.linspace(k*.9,min(1,(j+1.4)/2.2),12)]
                if len(P_)>1 and P_[-1][1]-P_[0][1]>3:
                    for w,c in((5.4,NOC[0]),(4.3,NOC[2]),(2.9,LUN[2]),(1.5,WH)):im[path(P_,0,None,w*(1-k*.6))]=c
            hit(im,x,y,j,[NOC[1],NOC[2],GOLD[3],GOLD[4],LUN[3],WH],1.15,.8);polvo(im,x,y-4,j,15,12,40,[GOLD[4],LUN[3],GOLD[3]],i)
        if 0<=j<30:
            q=random.Random(i+9)
            for z in range(4):
                a=q.uniform(-2.9,-.2);v=q.uniform(14,34);k=j/30;xx=x+cos(a)*v*eo(k*2)+5*sin(j*.35+z*2);yy=y-14+sin(a)*v*eo(k*2)+44*k*k
                pluma(im,xx,min(139,yy),12*(1-.35*k),.9*sin(j*.3+z)+z,NOC if z%2 else LUN)
    if f>=35 and f<50:
        q=random.Random(6)
        for z in range(10):a=z*TAU/10;k=(f-35)/15;pluma(im,212+cos(a)*30*eo(k*1.6)-6*k,48+sin(a)*22*eo(k*1.6)+46*k*k,12*(1-.4*k),a+f*.3,NOC if z%3 else LUN)
    if f<39:
        x,y=pos(f);x2,y2=pos(f+.6);x0,y0=pos(f-.8);til=max(-.75,min(.75,(x2-x0)*.02));d=min(abs(f-h) for h in HS)
        for t in range(1,5):   # estela
            a,b=pos(f-t*.55);m=ell(a,b,15-2.6*t,12-2*t);im[m&(BAY<.62-.1*t)]=NOC[3] if t<3 else NOC[2]
        vy=y2-y0;sz=23*eo((f+2)/5)*(1-cl((f-34)/5));buho(im,x,y,sz,(-.95 if vy>3 else .55*sin(f*1.7)+.2),til,1,NOC,1 if d<=2 else 0)
        if f in HS:im[star(round(x),round(y+26),30)]=WH
    j=f-26
    if 0<=j<22:
        aro(im,XS[4],132,8+58*eo(j/9),3+12*eo(j/9),max(1.3,6*(1-j/12)),LUN[3],NOC[1]) if j<12 else None
# --- ultimate: lanza de luna
def lanza(im,x,y,L,a,z=1):
    u=lambda P_:tr(P_,a,L,x,y)
    m=pm(u([(-.028*z,-.5),(.028*z,-.5),(.02*z,1),(-.02*z,1)]));im[grow(grow(m))]=NOC[1];im[grow(m)]=LUN[2];im[m]=WH
    c=u([(0,-.56)])[0];r=.26*L*z;b=a+pi*1.5   # media luna abrazando la punta
    k=cir(*c,r)&~cir(c[0]+cos(b)*r*.55,c[1]+sin(b)*r*.55,r*.86);im[grow(k)]=GOLD[0];im[k]=GOLD[2];im[k&~sft(k,2,2)]=GOLD[4]
    h=pm(u([(0,-1.08),(.115*z,-.72),(.05*z,-.5),(-.05*z,-.5),(-.115*z,-.72)]));im[grow(grow(h))]=NOC[1];im[grow(h)]=LUN[2];im[h]=WH;im[pm(u([(0,-1.0),(.075*z,-.72),(0,-.55)]))]=LUN[3]
    g=cir(*u([(0,-.46)])[0],max(1.5,.05*L*z));im[grow(g)]=GOLD[0];im[g]=(90,220,255)
def lunota(im,x,y,r,f):
    m=cir(x,y,r);a=np.arctan2(Y-y,X-x);h=np.hypot(X-x,Y-y)
    im[(h<r*(1.34+.05*np.cos(a*12+f*.25)))&(BAY<.34)]=NOC[2];im[(h<r*1.17)&(BAY<.72)]=NOC[3];im[grow(grow(m))]=NOC[1];im[m]=LUN[3];im[m&~sft(m,4,4)]=WH;im[m&~sft(m,-4,-4)]=LUN[2]
    for u,v,c in((-.34,-.22,.22),(.34,.10,.17),(-.10,.42,.13),(.12,-.50,.10),(-.55,.25,.08)):q=cir(x+u*r,y+v*r,c*r);im[q&m]=LUN[2];im[q&m&~sft(q,1,1)]=NOC[3]
UX=(50,174,84,142)
def at_u(im,f,S):
    for i in range(20):   # estrellas
        q=random.Random(i);x,y=q.uniform(6,218),q.uniform(4,84);on=eo((f-2-i*.4)/5)*(1-cl((f-60-i*.4)/8))
        if on>.1:im[star(round(x),round(y),(3+5*abs(sin(f*.16+i*1.7)))*on)]=(WH,GOLD[4],LUN[2])[i%3]
    sube=eo(f/14);cae=cl((f-47)/7);r=34*sube*(1-cae**1.4)
    if r>2 and f<55:lunota(im,112,40+(1-sube)*30,r,f)
    if 14<=f<47:   # el buho cruza frente a la luna y avienta las lanzas
        k=eo((f-13)/6);buho(im,112,44+2*sin(f*.4),19*k,.85*sin(f*.62),0,1 if f%19 else 0)
    for i,x in enumerate(UX):
        j=f-(26+i*6)
        if -6<=j<0:k=(j+6)/6;lanza(im,lerp(112+(x-112)*.4,x,k**1.4),lerp(34,104,k**2.1),34,pi+(x-112)*-.004*(1-k),1.15)
        if 0<=j<18:
            if j<10:beam(im,x,12*(1-j/10),0,142,f,NOC)
            hit(im,x,140,j,[NOC[1],NOC[2],GOLD[3],GOLD[4],LUN[3],WH],1.35,.34);lanza(im,x,108,34,pi,1.15) if j<14 else None;polvo(im,x,134,j,16,14,38,[GOLD[4],LUN[3],WH],i,10)
        if 0<=j<12:aro(im,x,140,6+34*eo(j/7),2+8*eo(j/7),max(1.2,4*(1-j/12)),LUN[2],NOC[1])
    if 49<=f<56:   # la luna se vuelve lanza y cae
        k=(f-49)/7;lanza(im,112,lerp(14,72,k**2.2),66,pi,1.5)
        for q in range(4):im[line((96+q*11,0),(96+q*11,lerp(10,70,k)),.8)]=LUN[3]
    j=f-56
    if 0<=j:
        if j<15:beam(im,112,42*(1-j/15)**.7,0,146,f,NOC)
        if j<16:aro(im,112,140,16+98*eo(j/10),5+18*eo(j/10),max(1.4,9*(1-j/14)),GOLD[3],NOC[0]);aro(im,112,140,8+78*eo(j/12),3+14*eo(j/12),max(1.2,6*(1-j/14)),LUN[3])
        if j<2:im[star(112,120,110)]=WH;im[star(112,120,84,1)]=LUN[3]
        if j<20:lanza(im,112,74,66,pi,1.5)
        hit(im,112,136,j,[NOC[1],NOC[2],GOLD[3],GOLD[4],LUN[3],WH],2.7,.42,12);polvo(im,112,122,j,24,60,112,[GOLD[4],LUN[3],WH,GOLD[3]],7,24)
        if j<12:cracks(im,112,144,j+1,LUN[3],NOC,8)
        q=random.Random(4)
        for z in range(16):
            a=q.uniform(-3.0,-.14);v=q.uniform(40,110);k=j/28;xx=112+cos(a)*v*eo(k*1.8)+7*sin(j*.3+z*2);yy=118+sin(a)*v*.9*eo(k*1.8)+60*k*k;pluma(im,xx,yy,(17 if z%3 else 22)*(1-.3*k),.9*sin(j*.26+z)+z,NOC if z%2 else LUN)
    piso(im,157)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(132,88,26,at_a,2,6,9),s=(224,160,52,at_s,1,9,10),u=(224,160,84,at_u,1,9,10))[k];fr=salva('px_atena_buho_'+k,d[0],d[1],d[2],d[3],d[4],d[5],d[6]);Q=dict(a=[2,8,14,16,17,19,22,24],s=[3,6,9,11,14,16,21,24,26,28,34,42],u=[6,12,18,22,26,30,33,38,44,48,52,55,56,57,60,66,72,78])[k];ver(fr,Q,dict(a=4,s=4,u=4)[k],dict(a=3,s=2,u=2)[k],f'/tmp/fx4/v_{k}.png')
