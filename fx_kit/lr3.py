# ---------- PIXIE
def butter(im,x,y,s,ph,p=MINT):
    w=abs(sin(ph))*.8+.25
    for d in(-1,1):
        a=pm([(x,y),(x+d*s*w,y-s*.95),(x+d*s*1.35*w,y-s*.5),(x+d*s*.9*w,y+s*.05)])|pm([(x,y),(x+d*s*.9*w,y+s*.1),(x+d*s*.8*w,y+s*.75),(x+d*s*.3*w,y+s*.6)])
        if s>5:sh3(im,a,p,1)
        else:im[a]=p[3]
    im[(abs(X-x)<max(.7,s*.09))&(abs(Y-y)<s*.5)]=(60,40,50)
def px_t(im,f,S,cx,cy):
    for i in range(16):
        k=(f*.07+i/16)%1;x,y=cx-10-60*k,cy+(5+14*k)*sin(i*2.6+k*8)
        if i%3==0:glint(im,x,y,10*(1-k)+2,(MINT[1],MINT[3]))
        else:disc(im,x,y,2 if k<.6 else 1,(GOLD[3],MINT[3],PINK[3])[i%3])
    for i in range(2):im[path([(cx-8-z*3,cy+8*sin(z*.42-f*.6+i*pi)*(z/18)) for z in range(19)],2,.6)]=MINT[3] if i else GOLD[3]
def px_h(im,f,S,cx,cy):star5(im,cx-4,cy,16,f*.3,GOLD,2);butter(im,cx-24,cy-8,9,f*.9)
def px_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,MINT)
    if e==1:S.p.add(10,cx,cy,5,1,(6,10),'st',GOLD,sz=(2.6,4.4));S.p.add(12,cx,cy,5,1,(6,10),'px',MINT)
def bubble(im,x,y,R,f,p):
    r=np.hypot(X-x,Y-y);t=np.arctan2(Y-y,X-x);e=R*(1+.02*np.sin(4*t+f*.3));m=(r<e)&(r>e-3);im[grow(m)&(r<e+1)]=p[1];im[m]=p[3];im[(r<e-4)&(r>e-7)&(t<-1.7)&(t>-2.7)]=WH;im[(r<e-4)&(r>e-6)&(t>.5)&(t<1.1)]=p[4];im[(r<e-3)&(BAY<.13)&(r>e*.55)]=p[4]
def px_s(im,f,S):   # deseo: burbuja con estrella
    g=eo(f/8)*(1-cl((f-40)/6));cx,cy=48,72
    if f<8:star5(im,cx,8+f*4,8,f*.4,GOLD);S.p.add(2,cx,8+f*4,2,0,(8,14),'px',GOLD)
    if f>=6:
        k=eo((f-6)/6)*(1-cl((f-40)/6));bubble(im,cx,cy,40*k*(1+.05*sin(pi*cl((f-6)/10))),f,MINT)
        star5(im,cx,cy-40*k,8*k,.2*sin(f*.2),GOLD,1)
        for i in range(3):a=i*TAU/3+f*.13;x,y=cx+44*k*cos(a),cy+4+15*k*sin(a);(butter(im,x,y,7*k,f*.8+i,(MINT,PINK,GOLD)[i]) if k>.4 else 0)
    if f==40:S.p.add(20,cx,cy,5,1,(8,14),'px',MINT,24,24)
    hit(im,cx,cy-38,f-9,GOLD,.9)
def px_u(im,f,S):   # polvo de hadas
    cx=112;g=eo(f/10)*(1-cl((f-66)/8))
    if g>.05:
        for R,s,p in((92,1,MINT),(74,-1,GOLD)):   # circulo magico en el piso
            m=ring(cx,138,R*g,2.6,.22);im[grow(m)]=p[1];im[m]=p[4]
            for i in range(8):a=i*TAU/8+s*f*.05;star5(im,cx+R*g*cos(a),138+R*.22*g*sin(a),5.5*g,a,p)
        wx,wy=cx+58*cos(f*.09-1.57),44+12*sin(f*.18)   # varita que riega polvo
        wa=.6+.25*sin(f*.3);st=line((wx,wy),(wx+sin(wa)*-34*g,wy+cos(wa)*34*g),2);im[grow(st)]=WOOD[0];im[st]=WOOD[4];star5(im,wx,wy,17*g,f*.06,GOLD,2)
        if f<62:
            S.p.add(3,wx,wy+8,2.4,-1.2,(22,36),'px',(GOLD,MINT,PINK)[f%3],14,4,.05)
            if f%2==0:S.p.add(1,wx,wy+8,2,-1,(22,34),'gl',(MINT,GOLD)[f//2%2],16,4,.04,(2.6,4.6))
            if f%4==0:S.p.add(1,wx,wy+10,1.5,-1,(24,34),('ht','st')[f//4%2],(PINK,GOLD)[f//4%2],18,4,.05,(3.4,5))
        for i in range(6):
            a=i*TAU/6+f*.07;R=78+10*sin(f*.1+i);butter(im,cx+R*g*cos(a),92+R*.4*g*sin(a)+5*sin(f*.3+i),(10 if sin(a)>0 else 7.5)*g,f*.75+i,(MINT,PINK,GOLD)[i%3])
    for i in range(10):
        r=random.Random(i);k=(f-22-r.uniform(0,26))/20
        if 0<=k<1:plus(im,cx+r.uniform(-84,84),134-84*k,5*sin(pi*min(1,k+.15)),MINT)
# ---------- NIEVES (patina)
def ni_t(im,f,S,cx,cy):
    for i in range(8):k=(f*.09+i/8)%1;(flake if i%2 else lambda im,x,y,s,a:disc(im,x,y,2,ICE[4]))(im,cx-14-54*k,cy+13*sin(i*2.3+k*4),6.5*(1-.5*k),i+f*.2)
    for i in range(2):im[path([(cx-6-z*3.2,cy+9*sin(z*.4-f*.7+i*pi)*(1-z/20)) for z in range(18)],1.9,.5)]=ICE[4] if i else ICE[3]
def ni_h(im,f,S,cx,cy):
    m=cir(cx-6,cy,13);sh3(im,m,ICE,3);flake(im,cx-6,cy,10,f*.25)
def ni_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,ICE)
    if e<9:
        for i in range(7):a=i*TAU/7;crystal(im,cx+cos(a)*(3+1.5*e),cy+sin(a)*(3+1.5*e),14*(1-e/11),6*(1-e/11),a+pi/2)
    if e==1:S.p.add(9,cx,cy,5,1,(6,10),'fl',ICE,sz=(3,5))
def ni_s(im,f,S):   # pirueta: espiral de hielo y prision
    cx=72;out=f-42
    if f<16:
        for s in range(2):
            pts=[(cx+(52-34*(z/26))*cos(z*.42+f*.7+s*pi),124-z*3.6*eo(f/7)+6*sin(z*.42+f*.7+s*pi)) for z in range(27)];m=path(pts,3,1);im[grow(m)]=ICE[1];im[m]=ICE[4];im[path(pts,1.3,.4)]=WH
        S.p.add(2,cx,90,4,1,(8,16),'fl',ICE,30,24,.05,(3,5))
    if f>=12 and out<0:
        for i,(dx,h,w,a) in enumerate(((-34,38,15,-.45),(34,42,16,.42),(-20,62,19,-.2),(22,58,18,.2),(0,84,30,0),(-46,22,11,-.7),(46,24,11,.7),(-9,32,14,-.1),(13,28,13,.12))):crystal(im,cx+dx,126,h*eo((f-12-i%3)/4),w,a)
        if f>18:
            for i in range(3):glint(im,cx+(-18,16,2)[i],(84,70,54)[i],(4,9,15,9,4,0,0,0)[(f+i*3)%8],(ICE[1],ICE[4]))
    hit(im,cx,80,f-15,ICE,1.8)
    if f==15:S.p.add(20,cx,90,7,3,(10,20),'px',ICE,16,20)
    if out==0:S.p.add(30,cx,88,7,4,(10,22),'rock',ICE,24,30,.4,(3,6));S.p.add(12,cx,88,5,2,(14,22),'fl',ICE,20,30,.08,(4,6))
def ni_u(im,f,S):   # vals de escarcha
    cx=112;g=eo(f/9)*(1-cl((f-70)/8));out=f-68
    if g>.04:   # pista de hielo
        r=np.hypot(X-cx,(Y-138)/.23);t=np.arctan2(Y-138,X-cx);R=100*g*(1+.02*np.sin(9*t));m=r<R;im[grow(m)]=ICE[0];im[m]=ICE[3];im[m&(r>R-5)]=ICE[1];im[m&(r<R-8)&(np.sin(X*.16+Y*.5)>.82)]=WH
        for q in range(2):p=path([(cx+(30+z*2)*cos(z*.3+f*.2+q*pi)*g,138+(30+z*2)*.21*sin(z*.3+f*.2+q*pi)*g) for z in range(28)],1.1);im[p&m]=WH
        a=f*.12;y=62+4*sin(f*.15);k=g*(1+.1*sin(f*.3));flake(im,cx,y,50*k,a);flake(im,cx,y,24*k,-a*1.6)
        q=cir(cx,y,8*k);sh3(im,q,ICE,2)
    if 6<f<64:S.p.add(1,cx,16,1.5,-1.6,(26,40),'fl',ICE,100,8,.03,(3.4,6))
    for n,h in enumerate((22,36,50)):
        XS=((60,96,150),(40,120,178),(74,112,140,186,28))[n]
        for i,x in enumerate(XS):
            j=f-h-i
            if 0<=j and out<0:crystal(im,x,142+(i%2)*6,(48,56,78)[n]*(1 if i%2==0 else .78)*eo((j+1)/4),(16,18,22)[n],(-.16,.12,.05,.2,-.2)[i%5]);crystal(im,x+11,144+(i%2)*5,28*eo(j/4),10,.4);crystal(im,x-11,144+(i%2)*5,24*eo(j/4),9,-.42)
            hit(im,x,140,j,ICE,1.2 if n<2 else 1.6,.34)
            if j==0:S.p.add(8,x,136,5,6,(8,18),'px',ICE,8)
    if out==0:S.p.add(56,cx,110,8,5,(12,24),'rock',ICE,84,24,.38,(3,6.5));S.p.add(20,cx,90,6,3,(16,28),'fl',ICE,70,30,.07,(4,7))
    hit(im,cx,110,out,ICE,2.6,.6,10)
# ---------- VICTORIA (lupa)
PAPER=[(96,70,48),(206,176,124),(240,220,176),(252,240,212),WH,WH]
def lens(im,x,y,R,a,f=0):
    h=path([(x+cos(a)*R*1.02,y+sin(a)*R*1.02),(x+cos(a)*R*2.3,y+sin(a)*R*2.3)],R*.17+.8);sh3(im,h,WOOD,1)
    m=cir(x,y,R);im[m&(BAY<.3)]=(196,232,250);t=np.arctan2(Y-y,X-x);r=np.hypot(X-x,Y-y);im[(r<R*.8)&(r>R*.64)&(t<-1.6)&(t>-2.7)]=WH;im[(r<R*.72)&(r>R*.62)&(t<1.2)&(t>.5)]=WH
    q=ring(x,y,R*1.12,R*.2+1.4);im[grow(q)]=GOLD[0];im[q]=GOLD[2];im[q&(X+Y<x+y)]=GOLD[4]
def vi_h(im,f,S,cx,cy):lens(im,cx-10,cy,12,pi*.8);glint(im,cx+1,cy-3,14+4*(f%2),(GOLD[1],GOLD[4]))
def vi_t(im,f,S,cx,cy):
    m=(X<cx-12)&(X>cx-62)&(abs(Y-cy)<11*np.clip((X-cx+62)/50,0,1));im[m&(BAY<.55)]=GOLD[4]
    for i in range(4):k=(f*.11+i/4)%1;text(im,'?',cx-22-44*k,cy+(-9,7,-4,11)[i],1,0,GOLD[4],GOLD[0])
def vi_e(im,e,S,cx,cy):
    hit(im,cx,cy,e-1,GOLD)
    if e<8:text(im,'!',cx,cy-2*e,2,0,RED[3],WH if e<6 else None)
    if e==1:S.p.add(12,cx,cy,5,1,(6,10),'px',GOLD)
def foot(im,x,y,s,a,c):im[pm(tr([(-.32,-1),(.3,-1),(.42,-.3),(.24,.2),(-.26,.2),(-.42,-.4)],a,s,x,y))|pm(tr([(-.24,.42),(.24,.42),(.24,.95),(-.24,.95)],a,s,x,y))]=c
def vi_s(im,f,S):   # huellas, lupa y punto debil
    g=1-cl((f-42)/7)
    for i in range(6):
        if f>i*2 and f<34+i:foot(im,10+i*13,122-(i%2)*10-i*2,7,pi/2-.2,(70,44,36))
    k=eo((f-6)/8);x,y=72+34*cos(f*.35)*(1-k),66+24*sin(f*.35)*(1-k)
    if f>4 and g>.05:
        lens(im,x,y,26*eo((f-4)/5)*g*(1.12 if 18<=f<21 else 1),.85)
        if f>=18:
            q=(ring(72,66,(13+1.5*sin(f*.6))*g,2)|line((72,48),(72,56),1.1)|line((72,76),(72,84),1.1)|line((54,66),(62,66),1.1)|line((82,66),(90,66),1.1))&(NOI<g);im[grow(q)]=RED[0];im[q]=RED[3]
            text(im,'!',72,28-3*abs(sin(f*.4)),3*g+.01 if g>.4 else 1,0,(255,220,60),RED[0])
    hit(im,72,66,f-18,GOLD,1.6)
    if f==18:S.p.add(18,72,66,6,2,(9,18),'px',GOLD)
def vi_u(im,f,S):   # caso cerrado
    cx,cy=112,84;g=1-cl((f-70)/8)
    PH=[(48,44,-.3),(176,40,.26),(44,118,.2),(182,120,-.24),(112,26,.04)]
    if g>.05:
        for i,(x,y,a) in enumerate(PH):   # pistas unidas por hilo rojo
            k=eo((f-3-i*4)/4)
            if k<=0:continue
            if i:
                q=line((PH[i-1][0],PH[i-1][1]-8),(PH[i-1][0]+(x-PH[i-1][0])*k,PH[i-1][1]-8+(y-PH[i-1][1])*k),1.1);im[grow(q)]=RED[0];im[q]=RED[3]
        for i,(x,y,a) in enumerate(PH):
            k=eo((f-3-i*4)/4)*g*(1+.3*(1-cl((f-3-i*4)/5)))
            if f<3+i*4 or k<=0:continue
            sh3(im,pm(tr([(-1,-1.15),(1,-1.15),(1,1.15),(-1,1.15)],a,19*k,x,y)),PAPER,1);im[pm(tr([(-.8,-.95),(.8,-.95),(.8,.55),(-.8,.55)],a,19*k,x,y))]=[(90,110,140),(140,110,90),(100,130,110),(130,100,130),(110,110,120)][i]
            if k>.6:
                (lambda:foot(im,x,y-3,9*k,a+.4,(40,34,50)),lambda:text(im,'?',x,y-3,2,a,WH,(40,34,50)),lambda:star5(im,x,y-3,8*k,a,GOLD),lambda:text(im,'!',x,y-3,2,a,(255,220,60),(40,34,50)),lambda:(im.__setitem__(cir(x,y-6,5*k),(40,34,50)),im.__setitem__(cir(x,y+6,8*k,.8)&(Y<y+7),(40,34,50))))[i]()
            q=cir(x,y-19*k,2.6);im[grow(q)]=RED[0];im[q]=RED[3]
    if 22<=f<44:t=(f-22)/22;lens(im,112+70*cos(t*TAU*1.0+2.6),82+38*sin(t*TAU*1.0+2.6),19,.85)
    for h,x,y in((28,78,72),(38,146,92)):
        hit(im,x,y,f-h,GOLD,1.5)
        if f==h:S.p.add(14,x,y,5,2,(8,16),'px',GOLD)
    j=f-50
    if -5<=j<0:   # sello cae
        s=1+(-j)*.35;m=pm(tr([(-1,-.3),(1,-.3),(1,.3),(-1,.3)],-.16,64*s,cx,cy-(-j)*9));im[grow(m)]=RED[0];im[m]=WOOD[2];q=pm(tr([(-.2,-.3),(.2,-.3),(.26,-.95),(-.26,-.95)],-.16,64*s,cx,cy-(-j)*9));sh3(im,q,WOOD,3)
    if j>=0 and g>.05:
        b=lambda k:pm(tr([(-1,-.36),(1,-.36),(1,.36),(-1,.36)],-.16,k,cx,cy));sx=3*sin(j*2.4)*max(0,1-j/6);o=b(76);im[grow(o)]=RED[0];im[o]=(255,240,226);im[b(74)&~b(70)]=RED[2];text(im,'CASO',cx-4+sx,cy-11,2.4,-.16,RED[2]);text(im,'CERRADO',cx+3+sx,cy+11,2.2,-.16,RED[2])
        hit(im,cx,cy,j,RED,3,.7,12) if j>1 else 0
        if j==0:S.p.add(40,cx,cy,9,3,(12,24),'px',RED,40,14);S.p.add(10,cx,cy,7,4,(16,26),'rock',PAPER,40,14,.2,(3,6))
# ---------- HELENA (hoplita)
def shield(im,x,y,R,sq=1,p=BRZ):
    if R<3:return
    m=cir(x,y,R,1/1) if sq==1 else (np.hypot((X-x)/sq,Y-y)<R);sh3(im,m,p,max(1,int(R*.13)));r=np.hypot((X-x)/sq,Y-y);im[(r<R*.84)&(r>R*.76)]=p[1]
    q=path([(x-R*.38*sq,y+R*.44),(x,y-R*.5),(x+R*.38*sq,y+R*.44)],max(.8,R*.10));im[grow(q)]=RED[0];im[q]=RED[2]
def spr(im,x,y,L,a,p=BRZ):
    m=path(tr([(0,-.72),(0,1)],a,L,x,y),L*.022+.8);im[grow(m)]=WOOD[0];im[m]=WOOD[3];b=pm(tr([(0,-1),(.09,-.84),(.055,-.68),(-.055,-.68),(-.09,-.84)],a,L,x,y));sh3(im,b,STEEL,1);im[grow(path(tr([(-.05,-.67),(.05,-.67)],a,L,x,y),1))]=p[3]
def he_a(im,f,S):
    thrust(im,(0,56),(126,46),f,11,BRZ,12,0)
    if f<9:spr(im,58+min(f,2)*10-max(0,f-4)*6,51,50,pi/2-.08)
    if f==1:S.p.add(16,100,48,6,2,(7,14),'px',GOLD)
def he_s(im,f,S):   # muro de escudos frente a cada aliada
    g=1-cl((f-40)/7)
    for i,(x,h) in enumerate(((24,2),(72,5),(48,8))):
        k=cl((f-h)/4);y=97-80*(1-k*k)
        if f>=h and g>.05:shield(im,x,y+(-abs(sin((f-h-4)*.8))*4*max(0,1-(f-h-4)/6) if f>h+4 else 0),(14,14,18)[i]*g)
        hit(im,x,108,f-h-4,GOLD,.8,.3)
        if f==h+4:S.p.add(6,x,108,4,2,(6,12),'px',GOLD)
    if f>14:
        u=((f-14)%14)/14;q=cir(48,97,18*g)&(abs((X-48)+(Y-97)*.6-(-44+88*u))<4);im[q]=WH
        m=ring(48,110,(38+2*sin(f*.4))*g,2.4,.24);im[grow(m)]=BRZ[1];im[m]=GOLD[4]
    if 14<=f<20:hit(im,48,97,f-14,GOLD,1)
def he_u(im,f,S):   # falange avanza
    HT=[18,28,38,48,60];g=eo(f/8)*(1-cl((f-70)/8));st=sum(eo((f-h)/4) for h in HT);bx=-6+10*st
    for r_ in range(3):   # filas de lanzas y escudos
        y=58+r_*34;ph=max([0]+[1-abs(f-h-1.5-r_*.6)/3 for h in HT]);x=bx+(-16,0,-10)[r_]+ (1-eo(f/10))*-70
        if g>.05:
            spr(im,x+58+44*ph,y-6,62*g,pi/2)
            shield(im,x+26+6*ph,y,20*g)
            hl=cir(x+18,y-23*g,9*g);sh3(im,hl,BRZ,2);cr=path([(x+8,y-26*g),(x+12,y-36*g),(x+22,y-38*g),(x+30,y-33*g)],3.4*g);sh3(im,cr,RED,1);im[(abs(X-x-22)<4*g)&(abs(Y-y+22*g)<1.4)]=(20,10,10)
    for i,h in enumerate(HT):
        j=f-h;z=1 if i<4 else 1.7
        for r_ in range(3):thrust(im,(bx+20,52+r_*34),(214,52+r_*34+(r_-1)*-3),j,7*z,BRZ if r_!=1 else GOLD,11,0)
        if j==1:S.p.add(14 if i<4 else 44,(150,172,160,180,166)[i],84,7 if i<4 else 10,3,(9,20),'px',GOLD,6,26)
    if f%3==0 and 4<f<66:S.p.add(3,bx+20,138,2.5,1,(8,14),'blob',[(90,66,46),(150,120,86),(196,168,126),(222,200,160),WH,WH],30,2,-.02,(2,4))
def gen(w):
    U=lambda n,fn,**k:make(w,'u',224,160,n,fn,**k)
    if w=='dakota':proj(w,dk_h,dk_t,dk_e);make(w,'s',144,144,50,dk_s);U(76,dk_u)
    if w=='solenne':proj(w,lambda im,f,S,cx,cy:sun(im,cx-8,cy,11,f*.2),so_t,so_e);make(w,'s',96,120,50,so_s);U(82,so_u)
    if w=='hiedra':proj(w,hi_h,hi_t,hi_e);make(w,'s',144,144,56,hi_s);U(80,hi_u)
    if w=='perla':proj(w,pe_h,pe_t,pe_e);make(w,'s',96,120,50,pe_s);U(80,pe_u)
    if w=='aramis':make(w,'a',128,88,16,ar_a,4);make(w,'s',144,144,32,ar_s);U(76,ar_u)
    if w=='sakura':proj(w,sk_h,sk_t,sk_e);make(w,'s',144,144,34,sk_s);U(82,sk_u)
    if w=='marea':make(w,'a',128,104,18,me_a,5);make(w,'s',144,144,50,me_s);U(84,lambda im,f,S:(me_u(im,f,S),orilla(im)))
    if w=='pixie':proj(w,px_h,px_t,px_e);make(w,'s',96,120,50,px_s);U(82,px_u)
    if w=='patina':proj(w,ni_h,ni_t,ni_e);make(w,'s',144,144,58,ni_s);U(86,ni_u)
    if w=='lupa':proj(w,vi_h,vi_t,vi_e);make(w,'s',144,144,52,vi_s);U(82,vi_u)
    if w=='hoplita':make(w,'a',128,88,16,he_a,4);make(w,'s',96,120,50,he_s);U(82,lambda im,f,S:(he_u(im,f,S),orilla(im,1,0)))
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
