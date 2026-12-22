exec(open('./srlib.py').read())
RB=[PINK,ORG,GOLD,LEAF,SKY,LAV]
# MALVA
def mal_h(im,f,S,cx,cy):star5(im,cx-8,cy,16,f*.4,LAV,2);star5(im,cx-8,cy,7,-f*.4,GOLD)
def mal_t(im,f,S,cx,cy):dots(im,f,cx-14,cy,LAV,9,48);ribs(im,f,cx-14,cy,(LAV[3],PINK[3]),2,10)
def baston(im,x,y,s,a):
    m=path(tr([(0,1.4),(0,-.6),(-.25,-.95),(0,-1.25),(.3,-1.05),(.22,-.8)],a,s,x,y),s*.07+.6);im[grow(m)]=WOOD[0];im[m]=WOOD[3];q=tr([(.02,-.95)],a,s,x,y)[0];crystal(im,q[0],q[1]+s*.18,s*.42,s*.26,0,SKY)
def mal_s(im,f,S):   # chispa magica
    x,y=76,76;g=eo(f/6)*(1-cl((f-30)/6));baston(im,26,104,30*g,.5+.35*sin(f*.35)*(f<12))
    if f<14:
        for i in range(8):k=(f*.12+i/8)%1;a=i*2.4;disc(im,42+cos(a)*24*(1-k),72+sin(a)*24*(1-k),2,LAV[3])
    if 6<=f<14:k=(f-6)/8;star5(im,42+(x-42)*k,74+(y-74)*k-10*sin(pi*k),6+9*k,f*.6,GOLD)
    j=f-14
    if 0<=j<20:
        k=eo(j/5)*(1-cl((j-13)/7));halo(im,x,y,34*k,LAV,2.4,1);halo(im,x,y,26*k,LAV,1.4,1);star5(im,x,y,20*k+.1,j*.05,GOLD,2);[glint(im,x+34*k*cos(i*TAU/6+j*.08),y+34*k*sin(i*TAU/6+j*.08),10*k,(LAV[1],WH)) for i in range(6)]
    hit(im,x,y,j,LAV,1.7)
    if j==0:S.p.add(12,x,y,6,2,(12,22),'st',GOLD,sz=(2.6,4.6));S.p.add(16,x,y,7,2,(8,18),'px',LAV)
def mal_u(im,f,S):   # lluvia de estrellas
    g=eo(f/9)*(1-cl((f-66)/8));HT=[24,34,44,58]
    if g>.05:   # nube-noche arriba
        c=np.zeros((H,W),bool)
        for i in range(9):c|=cir(112+(i-4)*22*g,8+5*sin(i*2.1+f*.08),19*g)
        im[grow(c)]=LAV[0];im[c]=(44,32,92);im[c&(Y<8)]=(62,46,122)
        for i in range(12):x,y=112+(i-5.5)*17*g,4+(i*7)%16;(glint(im,x,y,(3,7,10,5)[(f//3+i)%4],(LAV[2],WH)) if c[int(y),int(min(W-1,max(0,x)))] else 0)
        luna=cir(112,14,15*g)&~cir(119,10,13*g);sh3(im,luna,GOLD,2)
    for i in range(26):   # estrellas en diagonal
        r=random.Random(i);t=f-10-i*1.9;x1,y1=r.uniform(16,208),r.uniform(112,146)
        if 0<=t<9:
            k=t/9;x,y=x1+46*(1-k),y1-126*(1-k);p=RB[i%6];comet(im,x,y,.36,-.93,30,5,f,p);star5(im,x,y,8+(i%3)*1.6,f*.4+i,p,1)
        if 9<=t<15:im[ring(x1,y1,4+4*(t-9),2,.4)]=RB[i%6][3];glint(im,x1,y1,16-2.6*(t-9),(RB[i%6][1],RB[i%6][4]))
        if t>=9 and t<10:S.p.add(4,x1,y1,4,3,(8,16),'px',RB[i%6])
    for i,h in enumerate(HT):hit(im,(66,158,100,112)[i],(118,112,130,104)[i],f-h,(LAV,PINK,SKY,GOLD)[i],1.5 if i<3 else 3,.6)
# AURELIA
def au_a(im,f,S):
    slash(im,50,48,44,20,-2.2,1.2,f,AUP,1,2,10)
    if f==1:S.p.add(16,82,48,6,2,(7,14),'px',STEEL)
def escudo(im,x,y,s,sx=1):
    P=[(-1,-1),(0,-1.18),(1,-1),(1,.1),(.62,.85),(0,1.25),(-.62,.85),(-1,.1)];sh3(im,pm(tr(P,0,s,x,y,sx)),STEEL,2);sh3(im,pm(tr(P,0,s*.78,x,y,sx)),BLUE,2);m=pm(tr([(-.1,-.72),(.1,-.72),(.1,.82),(-.1,.82)],0,s,x,y,sx))|pm(tr([(-.55,-.25),(.55,-.25),(.55,-.05),(-.55,-.05)],0,s,x,y,sx));im[m]=STEEL[4]
def au_s(im,f,S):
    g=1-cl((f-40)/8);k=eo(f/8);y=90-46*(1-k);aura(im,g*k,STEEL,f=f);escudo(im,48,y,22*g*k+.1,max(.15,abs(cos((1-k)*7))))
    if f>10:u=(f-10)%16/16;m=cir(48,90,26)&(abs((X-48)+(Y-90)*.6-(-44+88*u))<4);b=im[...,0]!=0;im[m&(np.hypot(X-48,Y-90)<19*g)]=WH
    for i in range(4):a=i*TAU/4+f*.1;(glint(im,48+36*g*cos(a),90+12*g*sin(a),9,(STEEL[1],STEEL[4])) if g>.2 else 0)
    hit(im,48,90,f-9,STEEL,1.1)
def au_u(im,f,S):   # espada de luz colosal
    HT=[24,33,42,51,62];g=eo(f/10)*(1-cl((f-72)/8));P=[SKY[0],SKY[1],SKY[3],WH,WH,WH];cx,cy=112,150
    if g<.03:return
    if f<56:
        A=[-1.0,.95,-.8,.8,-1.0,0];i=sum(f>=h-5 for h in HT[:4]);h=HT[i-1] if i else 0;t=eo((f-h+5)/6) if i else 1;a=(A[i-1] if i else -1.0)+((A[i]-(A[i-1] if i else -1.0))*t)
        for z,h_ in enumerate(HT[:4]):
            b0,b1=(A[z-1] if z else -1.0)-pi/2,A[z]-pi/2
            if abs(b1-b0)>.2:tajo(im,('arc',cx,cy,124,b0-.25*(1 if b1>b0 else -1),b1+.25*(1 if b1>b0 else -1),1),f-h_+3,17,AUP,46,z+4,.3,1.3,4,14,16,.04)
        sword(im,cx,cy-12,122*g,a,P,GOLD)
    else:
        k=cl((f-56)/6)**2;y=-20+66*k
        if 62<=f<76:beam(im,112,40*(1-(f-62)/15)**.6,0,148,f,[SKY[0],SKY[1],SKY[2],SKY[3],SKY[4],WH])
        sword(im,112,y,102,pi,P,GOLD)
    for i,h in enumerate(HT):
        x,y=((158,92),(66,96),(154,100),(74,88),(112,142))[i];(hit(im,x,y,f-h,SKY,3,.4,12) if i==4 else 0)
        if f==h:S.p.add(14 if i<4 else 46,x,y,7 if i<4 else 9,3,(10,22),'px',SKY)
# ROXY
def ro_a(im,f,S):
    if f<8:[im.__setitem__(line((14,34+z*9),(44+min(f,2)*8,38+z*7),1.2),RED[3]) for z in range(4)];glove(im,58+min(f,2)*9-max(0,f-3)*3,48,19,0)
    hit(im,90,48,f-1,RED,1.2)
    if f==1:S.p.add(16,90,48,6,2,(7,14),'px',GOLD);S.p.add(3,90,40,4,3,(10,16),'st',GOLD,sz=(3,4.5))
def ro_s(im,f,S):   # gancho hacia arriba
    j=f-8
    if j<0:glove(im,72,150-6*f*.6-20,26,-pi/2)
    elif j<16:
        y=112-62*eo(j/6)
        for z in range(4):im[line((58+z*9,y+34),(58+z*9,y+34+46*(1-j/16)),1.5)]=RED[3]
        glove(im,72,y,29,-pi/2+.08*sin(j*2))
    hit(im,74,70,j,RED,2)
    if j==0:S.p.add(26,74,70,8,5,(10,22),'px',GOLD)
    if 6<=j<30:[star5(im,74+32*cos(i*TAU/4+j*.3),18+8*sin(i*TAU/4+j*.3),6,j*.2,GOLD) for i in range(4)]
def ro_u(im,f,S):   # ring, combo y KO
    g=gg(f,80);
    if g>.03:
        for i in range(3):yy=104+i*13;q=path([(8,yy),(60,yy+3),(112,yy+4),(164,yy+3),(216,yy)],2);im[grow(q)]=CRIM[0];im[q&(X<8+216*g)]=(RED[2],WH,(66,108,232))[i]
        for x in(10,214):box(im,x-5,92+60*(1-g),x+5,150,STEEL,1);box(im,x-6,90+60*(1-g),x+6,97+60*(1-g),RED,1)
    HT=[14,20,26,32,38,56];XY=[(76,60),(148,54),(100,86),(140,88),(112,58),(112,72)]
    for i in range(14):   # rafaga de golpes
        t=f-12-i*2.1;r=random.Random(i+2);x,y=112+r.uniform(-48,48),68+r.uniform(-34,30);d=-1 if i%2 else 1
        if 0<=t<5:glove(im,x-d*(16-6*min(t,2)),y,15*(1-.08*t),0 if d>0 else pi,RED if d>0 else BLUE);[im.__setitem__(line((x-d*50,y+z),(x-d*28,y+z),1),GOLD[3]) for z in(-6,0,6)]
    for i,h in enumerate(HT):
        hit(im,*XY[i],f-h,GOLD if i<5 else RED,1.3 if i<5 else 3,1,8 if i<5 else 12)
        if f==h:S.p.add(9 if i<5 else 48,*XY[i],6 if i<5 else 10,3,(9,22),'px',GOLD)
    if 46<=f<66:k=cl((f-46)/10)**2;glove(im,-30+128*k if f<56 else 98-(f-56)*3,92,46,0)
    j=f-58
    if j>=0:text(im,'KO!',112,26,6.6*(1+.5*(1-cl(j/4)))*(g if g>.3 else .3),-.1,GOLD[3],RED[0])
# LUMINA
def lu_h(im,f,S,cx,cy):sun(im,cx-10,cy,9,f*.25,SUN,0,8);halo(im,cx-10,cy,18,GOLD,2,1)
def lu_t(im,f,S,cx,cy):dots(im,f,cx-18,cy,SUN,8,44);[im.__setitem__(line((cx-62,cy+d),(cx-34,cy+d*.6),1.3),SUN[3]) for d in(-9,9)]
def esol(im,x,y,s,f):P=[(-1,-1),(0,-1.15),(1,-1),(1,.2),(.6,.85),(0,1.25),(-.6,.85),(-1,.2)];sh3(im,pm(tr(P,0,s,x,y)),GOLD,2);sh3(im,pm(tr(P,0,s*.8,x,y)),[(150,120,90),(232,220,190),WH,WH,WH,WH],1);sun(im,x,y,s*.33,f*.05,SUN,0,10)
def lu_s(im,f,S):
    g=eo(f/8)*(1-cl((f-40)/8));aura(im,g,SUN,f=f)
    for d in(-1,1):wing(im,48,42,24*g,d,sin(f*.25),[SUN[0],SUN[2],SUN[4],WH,WH,WH])
    esol(im,48,32+2*sin(f*.2),13*g+.1,f);rain(im,f,8,lambda im,x,y,s,i:(plus(im,x,y,5*s+.5,SUN) if i%2 else glint(im,x,y,12*s,(SUN[1],SUN[3]))),12,14,82,56,106)
def wing(im,x,y,s,d,fl,p=None):
    p=p or [(60,90,170),(110,170,226),WH,WH,WH,WH]
    for i in range(9):
        a=-1.0+i*.21+fl*.16*(1+i*.12);L=s*(1.25-abs(i-2)*.085);ux,uy=cos(a)*d,sin(a);b0=(x+d*s*.08,y+i*s*.035);m=pm([(b0[0],b0[1]-s*.06),(b0[0]+ux*L*.65-uy*d*s*.1,b0[1]+uy*L*.65-abs(ux)*s*.1),(b0[0]+ux*L,b0[1]+uy*L),(b0[0]+ux*L*.7,b0[1]+uy*L*.7+s*.1),(b0[0],b0[1]+s*.08)]);sh3(im,m,[p[0],p[1],p[3] if i%2 else p[2],WH,WH,WH],1)
def lu_u(im,f,S):   # escudo del sol con vitral
    g=gg(f,82);cx=112
    if g<.03:return
    for i in range(16):b=f*.02+i*TAU/16;L=(92 if i%2 else 74)*g;m=pm([(cx,70),(cx+cos(b-.09)*L,70+sin(b-.09)*L),(cx+cos(b+.09)*L,70+sin(b+.09)*L)]);im[m]=SUN[3] if i%2 else SUN[4]
    for d in(-1,1):wing(im,cx+d*16,62,58*g,d,sin(f*.2),[SUN[0],SUN[2],SUN[4],WH,WH,WH])
    esol(im,cx,70+3*sin(f*.15),40*g,f)
    for k in range(2):halo(im,cx,142,(30+(f*1.6+k*34)%68)*g,SUN,3,.2)
    rain(im,f,14,lambda im,x,y,s,i:(plus(im,x,y,6.4*s+.5,SUN) if i%2 else heart(im,x,y,5*s+.6)),16,12,212,130,16,22);hit(im,cx,70,f-24,SUN,2.4,1,10)
# CRONIA
SAND=[(110,70,20),(190,130,50),(232,186,96),(250,222,150),(255,244,206),WH]
def reloj(im,x,y,s,a,k,f=0):   # reloj de arena
    T=lambda q:tr(q,a,s,x,y);gl=pm(T([(-.62,-.9),(.62,-.9),(.1,0),(.62,.9),(-.62,.9),(-.1,0)]));im[grow(gl)]=PLUM[0];im[gl]=(214,232,250)
    im[pm(T([(-.55*(1-k*.8),-.1-.75*(1-k)),(.55*(1-k*.8),-.1-.75*(1-k)),(.06,-.04),(-.06,-.04)]))]=SAND[2];im[pm(T([(-.58,.88),(.58,.88),(.1,.88-.7*k),(-.1,.88-.7*k)]))]=SAND[2];im[path(T([(0,0),(0,.8)]),max(.5,s*.03))]=SAND[3]
    for d in(-1,1):sh3(im,pm(T([(-.8,d*.9),(.8,d*.9),(.8,d*1.12),(-.8,d*1.12)])),GOLD,1);sh3(im,path(T([(d*.68,-.9),(d*.68,.9)]),s*.05+.4),GOLD,1)
def cr_h(im,f,S,cx,cy):reloj(im,cx-10,cy,14,f*.4,.5)
def cr_t(im,f,S,cx,cy):
    for i in range(12):k=(f*.08+i/12)%1;disc(im,cx-22-46*k,cy+12*sin(i*2.3+k*5)*(.4+k),2 if k<.6 else 1,SAND[3] if i%2 else SAND[2])
    ribs(im,f,cx-18,cy,(SAND[3],PLUM[3]),2,9)
def cr_s(im,f,S):   # arena cae sobre el enemigo
    cx=72;g=eo(f/6)*(1-cl((f-40)/7));reloj(im,cx,32,23*g+.1,.12*sin(f*.3) if f<12 else pi*0,cl((f-8)/26))
    if 10<=f<40:
        for i in range(34):r=random.Random(i);k=(f*.09+r.random())%1;disc(im,cx+r.uniform(-1,1)*(4+26*k)+3*sin(k*8+i),58+66*k,2 if i%3 else 1,SAND[2+i%3])
    h_=26*cl((f-14)/16)*g;m=(np.hypot((X-cx)/38,(Y-126)/max(h_,.1))<1)&(Y<126);sh3(im,m,SAND,2)
    for i in range(12):a=i*TAU/12;(disc(im,cx+48*g*cos(a)-1,122+13*g*sin(a)-1,3,GOLD[3]) if g>.3 else 0)
    hit(im,cx,86,f-16,SAND,1.7)
def clock(im,x,y,R,ah,am,p=PLUM):
    m=cir(x,y,R);sh3(im,m,GOLD,3);m=cir(x,y,R*.86);im[m]=(248,242,226);im[m&(np.hypot(X-x,Y-y)>R*.8)]=p[2]
    for i in range(12):b=i*TAU/12;im[line((x+cos(b)*R*.64,y+sin(b)*R*.64),(x+cos(b)*R*.75,y+sin(b)*R*.75),1.7 if i%3==0 else .8)]=p[1]
    for a,L,w in((ah,.42,2.2),(am,.66,1.4)):q=path([(x-cos(a)*R*.1,y-sin(a)*R*.1),(x+cos(a)*R*L,y+sin(a)*R*L)],w*R/40);im[q]=p[0]
    im[cir(x,y,R*.07+1)]=GOLD[2]
def gear(im,x,y,R,a,p=GOLD,n=8,hole=.38):
    r=np.hypot(X-x,Y-y);t=np.arctan2(Y-y,X-x)-a;m=(r<R*np.where(np.cos(n*t)>0,1.0,.78))&(r>R*hole);sh3(im,m,p,max(1,int(R*.1)));im[(r<R*(hole+.2))&(r>R*(hole+.1))&m]=p[1]
def cr_u(im,f,S):   # tiempo detenido
    g=eo(f/10)*(1-cl((f-70)/7));cx,cy=112,78;fz=f>=44;ff=min(f,44)
    if g<.03:return
    for x,y,R,n,d in((36,38,24,10,1),(190,112,27,10,-1),(40,122,18,8,-1),(186,36,17,8,1)):gear(im,x,y,R*g,ff*.12*d,GOLD if d>0 else BRZ,n)
    clock(im,cx,cy,56*g,-pi/2-ff**1.5*.012,-pi/2-ff**1.7*.05)
    for i in range(30):r=random.Random(i);a=r.random()*TAU+ff*.09;R=(62+26*r.random())*g;disc(im,cx+R*cos(a),cy+R*.8*sin(a),2 if i%3 else 1,SAND[3])
    if fz:
        q=f-44;R=q*17
        if R<130:m=ring(cx,cy,R,5,.8);im[grow(m)]=PLUM[1];im[m]=WH
        if q>2:
            for i in range(9):a=i*TAU/9+.3;L=56*g*(.4+.55*((i*5)%7)/7);pts=[(cx+cos(a+.12*(-1)**z)*L*z/4,cy+sin(a+.12*(-1)**z)*L*z/4) for z in range(5)];im[path(pts,.9)]=PLUM[1]
            if q<26:glint(im,cx,cy,24-.6*q,(PLUM[1],PLUM[4]))
    for i,h in enumerate((20,32,45)):hit(im,cx,cy,f-h,(GOLD,GOLD,PLUM)[i],(1.8,1.8,3)[i],.8,8 if i<2 else 12);(S.p.add(14+18*(i==2),cx,cy,8,2,(10,24),'px',SAND,30,30) if f==h else 0)
# MINERVA (tomo)
def libro(im,x,y,s,op,f=0,p=PLUM):
    for d in(-1,1):
        w=op;sh3(im,pm([(x,y+s*.12),(x+d*s*1.35*w,y-s*.22),(x+d*s*1.35*w,y+s*.62),(x,y+s*.95)]),p,2);sh3(im,pm([(x,y),(x+d*s*.6*w,y-s*.26),(x+d*s*1.22*w,y-s*.3),(x+d*s*1.22*w,y+s*.46),(x+d*s*.6*w,y+s*.5),(x,y+s*.78)]),PAPER,1)
        for i in range(4):q=path([(x+d*s*.16*w,y+s*(.1+i*.15)),(x+d*s*.6*w,y+s*(-.09+i*.15)),(x+d*s*1.06*w,y+s*(-.12+i*.15))],max(.5,s*.02));im[q]=(150,110,90)
RUN='ABXKMZSRW'
def to_h(im,f,S,cx,cy):swirl(im,cx-9,cy,16,f*.35,PLUM,1,3,3);text(im,RUN[f//3%9],cx-9,cy,1.6,0,GOLD[4],PLUM[0])
def to_t(im,f,S,cx,cy):[text(im,RUN[(i*2+1)%9],cx-28-40*((f*.08+i/4)%1),cy+11*sin(i*2.2+f*.15),1,0,PLUM[4],PLUM[0]) for i in range(4)];ribs(im,f,cx-18,cy,(PLUM[3],GOLD[3]),2,9)
def to_s(im,f,S):   # hoja con nota y subrayado
    x,y=74,74;k=eo(f/8)*(1-cl((f-42)/7));P_=lambda q:tr(q,.08*sin(f*.15),34*k,x,y)
    if k>.05:
        sh3(im,pm(P_([(-1,-1.15),(1,-1.15),(1,.85),(.7,1.15),(-1,1.15)])),PAPER,2)
        for i in range(6):v=-.8+i*.3;q=path(P_([(-.75,v),(.75 if i%2 else .5,v)]),.8);im[q]=(150,110,90)
        t=cl((f-10)/7)
        if t>0:q=path(P_([(-.8+1.6*t*z/5,.22+.05*(-1)**z) for z in range(6)]),2.2);im[q]=RED[3]
        if f>=18:text(im,'*',x+30*k,y-36*k,4,0,RED[2],WH);hit(im,x,y,f-18,PLUM,1.7)
        if f<20:q=P_([(-.8+1.6*t,.22)])[0];petal(im,q[0]+7,q[1]-12,15,.5,SKY)
    if f==18:S.p.add(16,x,y,6,2,(10,20),'px',PLUM)
def to_u(im,f,S):   # libro gigante, salen letras y bestias de tinta
    cx=112;g=gg(f,82);op=eo((f-8)/10)
    if g<.03:return
    libro(im,cx,118-30*(1-g),48*g,.15+.85*op,f)
    if op>.3:
        for i in range(5):b=-pi/2+(i-2)*.3;L=100*op*g;m=pm([(cx-16,112),(cx+cos(b-.08)*L,112+sin(b-.08)*L),(cx+cos(b+.08)*L,112+sin(b+.08)*L),(cx+16,112)]);im[m&(BAY<.3)]=GOLD[4]
    for i in range(16):
        r=random.Random(i);k=((f-16)*.032+r.random())%1
        if f>16 and g>.6:text(im,RUN[i%9],cx+r.uniform(-1,1)*(16+80*k)+6*sin(k*7+i),112-104*k,1.2+(i%3)*.5,.5*sin(f*.15+i),(GOLD[3],PLUM[4],PLUM[3])[i%3],PLUM[0])
    for q,h in enumerate((26,38,52)):   # dragones de tinta con forma de rayo de letras
        for z in range(3):
            x1,y1=((40,48),(112,30),(186,52))[z];x1+=(q-1)*10;y1+=q*9;t=f-h+7
            if 0<=t<13:
                pts=[(cx+(x1-cx)*u+14*sin(u*7+f*.8+z),104+(y1-104)*u) for u in np.linspace(max(0,(t-7)/6),min(1,(t+1)/7),14)];m=path(pts,2,6);im[grow(m)]=PLUM[0];im[m]=PLUM[2];im[path(pts,.8,2.4)]=PLUM[4];e=pts[-1];im[cir(*e,2)]=GOLD[3]
            hit(im,x1,y1,f-h,PLUM if q<2 else GOLD,1.2 if q<2 else 1.8);(S.p.add(8,x1,y1,5,1,(9,18),'px',PLUM) if f==h else 0)
# VALERIA (brasa): agua a presion
def br_h(im,f,S,cx,cy):
    m=np.hypot((X-cx+9)/1.5,Y-cy)<10+sin(f);im[grow(m)]=WATER[0];im[m]=WATER[2];im[m&(Y<cy)]=WATER[3];im[np.hypot((X-cx+4)/1.5,Y-cy+2)<4]=WH
def br_t(im,f,S,cx,cy):
    m=(X<cx-12)&(X>0)&(abs(Y-cy-2*np.sin(X*.2+f))<7);im[grow(m)&(X<cx-12)]=WATER[0];im[m]=WATER[2];im[m&(Y<cy)]=WATER[3];im[m&(np.sin(X*.35-f*1.5)>.5)]=WH
    S.p.add(2,cx-20,cy,2,1,(5,9),'blob',WATER,20,6,.3,(1.4,2.6))
def br_s(im,f,S):   # chorro que se congela
    cx,cy=78,74;fz=f>=16;o=f-42
    if f<18:
        L=min(1,(f+1)/6);m=(X<cx*L+6)&(abs(Y-(cy+(cx-X)*.12)-2*np.sin(X*.15-f))<9);im[grow(m)&(X<cx*L+6)]=WATER[0];im[m]=WATER[2];im[m&(np.sin(X*.25-f*1.6+Y*.2)>.3)]=WATER[4];
        if f>5:S.p.add(4,cx,cy,5,2,(8,16),'blob',WATER,3,6,.35,(1.6,3.4))
    if fz and o<0:
        k=eo((f-15)/5)
        for i in range(7):crystal(im,i*11-2,cy+(cx-i*11)*.12+8,(18+(i*7%10))*k,11,.5,ICE)
        for i in range(9):a=i*TAU/9;crystal(im,cx+cos(a)*10,cy+sin(a)*10,(34 if i%2 else 24)*k,14*k,a+pi/2)
    hit(im,cx,cy,f-16,ICE,1.8)
    if o==0:S.p.add(34,cx-20,cy,7,3,(10,22),'rock',ICE,50,18,.35,(2.6,5.5))
def br_u(im,f,S):   # camion de bomberos
    g=eo(f/16);o=cl((f-68)/9);x=-60+118*g-130*o**2;y=116;HT=[30,42,56];on=24<=f<62
    if on:   # chorro en arco
        q=eo((f-23)/6);pts=[(x+22+z*9.2*q,y-46-58*sin(pi*min(1,z/17*1.05))*.72+z*3.0) for z in range(18)];m=path(pts,6,13);im[grow(m)]=WATER[0];im[m]=WATER[2];im[path(pts,3,7)]=WATER[3];im[m&(np.sin(X*.2+Y*.1-f*1.6)>.62)]=WH;e=pts[-1]
        S.p.add(5,e[0],e[1],6,3,(8,18),'blob',WATER,10,8,.4,(1.6,3.8))
    if True:
        T=lambda q:[(x+a,y+b) for a,b in q]
        sh3(im,pm(T([(-60,-30),(14,-30),(14,20),(-60,20)])),RED,3);sh3(im,pm(T([(14,-22),(30,-22),(40,-4),(40,20),(14,20)])),RED,3);sh3(im,pm(T([(19,-17),(28,-17),(35,-4),(19,-4)])),ICE,2);im[pm(T([(-60,4),(40,4),(40,8),(-60,8)]))]=WH
        for i in range(3):sh3(im,pm(T([(-55+i*22,-24),(-38+i*22,-24),(-38+i*22,-4),(-55+i*22,-4)])),STEEL,1)
        for a,b in((-56,-34),(8,-34)):im[line((x-56,y+(-34)),(x+10,y-34),1.2)]=STEEL[3];im[line((x-56,y-40),(x+10,y-40),1.2)]=STEEL[3]
        for i in range(8):im[line((x-54+i*9,y-40),(x-54+i*9,y-34),.8)]=STEEL[4]
        for a in(-42,24):q=cir(x+a,y+22,11);sh3(im,q,[(16,14,22),(36,34,46),(56,54,70),(80,78,96),WH,WH],2);im[cir(x+a,y+22,4.6)]=STEEL[4];b=f*.4*(1-g) if g<1 else 0;im[line((x+a-4*cos(b),y+22-4*sin(b)),(x+a+4*cos(b),y+22+4*sin(b)),.8)]=STEEL[1]
        box(im,x+17,y-29,x+27,y-23,(SKY if f//3%2 else RED),1);sh3(im,path([(x+4,y-32),(x+12,y-44),(x+26,y-48)],4),STEEL,1);im[cir(x+36,y+10,3)]=GOLD[4]
    for i,h in enumerate(HT):
        for z,X_ in enumerate((132,168,204)):
            j=f-h-z;crystal(im,X_+(i-1)*8,150,(38+12*i)*eo((j+1)/4)*(1-o),17,(-.12,.06,.16)[z]) if j>=0 and o<1 else 0;hit(im,X_+(i-1)*8,128,j,ICE,1.1 if i<2 else 1.6,.7)
# FLORA
def fl_h(im,f,S,cx,cy):flower(im,cx-8,cy,15,f*.3,[(120,30,30),(220,70,60),(255,120,96),(255,176,140),(255,226,206),WH])
def fl_t(im,f,S,cx,cy):[leaf(im,cx-24-46*((f*.08+i/7)%1),cy+12*sin(i*2.3+f*.1),6*(1-.5*((f*.08+i/7)%1)),i+f*.4) for i in range(7)]
def regad(im,x,y,s,a):
    T=lambda q:tr(q,a,s,x,y);sh3(im,path(T([(-.6,-.5),(-1.15,-.35),(-1.1,.3),(-.6,.45)]),s*.1),MAR,1);sh3(im,path(T([(.5,.35),(1.0,-.05),(1.35,-.5)]),s*.13),MAR,1);sh3(im,pm(T([(1.12,-.62),(1.5,-.32),(1.62,-.5),(1.24,-.82)])),MAR,1);sh3(im,pm(T([(-.62,-.6),(.62,-.6),(.72,.68),(-.72,.68)])),MAR,2)
def fl_s(im,f,S):
    g=eo(f/8)*(1-cl((f-40)/8));a=.55*eo((f-6)/6);regad(im,30,24,16*g+.1,a);aura(im,g,LEAF,f=f)
    if 10<f<42:S.p.add(2,54,30,1.2,-.6,(16,22),'blob',WATER,5,2,.3,(1.3,2.4))
    for i,(x,h) in enumerate(((16,12),(80,17),(32,22),(66,27))):
        k=eo((f-h)/7)*(1-cl((f-42)/7))
        if k>.05:im[line((x,112),(x+2*sin(f*.2+i),112-20*k),1.2)]=LEAF[2];leaf(im,x+4,106,4*k+.5,1);flower(im,x+2*sin(f*.2+i),112-22*k,6.5*k+.3,i,(PINK,SUN,LAV,ORG)[i],WH)
    rain(im,f,14,lambda im,x,y,s,i:plus(im,x,y,4.4*s+.5,LEAF),7,16,80,100,46)
def fl_u(im,f,S):   # jardin con arcoiris
    g=gg(f,84,10,10);cx=112
    if g<.03:return
    r=np.hypot((X-cx)/1.12,Y-146);t=np.arctan2(146-Y,X-cx);q=eo((f-4)/16)
    for i,c in enumerate(((244,84,90),(255,160,70),(255,226,96),(120,214,110),(96,176,250),(176,130,240))):R=(92-i*6.4);im[(r<R)&(r>R-6.4)&(Y<146)&(t>pi*(1-q))]=c
    m=(np.hypot((X-cx)/102,(Y-150)/18)<g)&(Y<150);sh3(im,m,LEAF,2)
    for i in range(13):
        x=18+i*15.6;k=eo((f-8-abs(i-6)*1.6)/9)*g*(1+.12*sin(pi*cl((f-8-abs(i-6)*1.6)/12)));hgt=(30+22*((i*5)%7)/6)*k;sw=2.4*sin(f*.14+i)
        if k>.05:im[grow(path([(x,146),(x+sw,146-hgt)],1.3))]=LEAF[0];im[path([(x,146),(x+sw,146-hgt)],1.3)]=LEAF[2];leaf(im,x+5,140-hgt*.2,6*k,1.1);leaf(im,x-5,138-hgt*.3,6*k,-1.1);flower(im,x+sw,146-hgt,(9+3*(i%3))*k,i+.1*sin(f*.1),(PINK,SUN,LAV,ORG,SKY,RED)[i%6],(255,236,130) if i%6!=1 else (150,80,30))
    for i in range(4):a=f*.05+i*1.6;butter(im,cx+80*cos(a),60+24*sin(a*1.4),8*g,f*.8+i,(PINK,SKY,GOLD,LAV)[i])
    rain(im,f,20,lambda im,x,y,s,i:(plus(im,x,y,5.6*s+.5,LEAF) if i%2 else petal(im,x,y,5*s+.5,y*.1,PINK)),14,14,210,126,14,22)
# LOLA (confeti)
CIRC=[RED,BLUE,GOLD]
def bola(im,x,y,R,a,p):m=cir(x,y,R);sh3(im,m,p,max(1,int(R*.2)));b=((X-x)*cos(a)+(Y-y)*sin(a));im[m&(abs(b)<R*.24)]=WH;star5(im,x,y,R*.42,a,[p[0]]*6) if R>8 else 0
def lo_h(im,f,S,cx,cy):bola(im,cx-10,cy,13,f*.5,CIRC[f//8%3])
def lo_t(im,f,S,cx,cy):[im.__setitem__(pm(tr([(-1,-.6),(1,-.6),(1,.6),(-1,.6)],f*.4+i,3,cx-26-44*((f*.09+i/9)%1),cy+13*sin(i*2.3+f*.1))),RB[i%6][3]) for i in range(9)]
def lo_s(im,f,S):   # pelota rebota en la cabeza
    x,y=74,76;j=f-9;p=RED
    if j<0:k=(f+1)/10;bola(im,-10+84*k,40+18*k-34*sin(pi*k),13,f*.5,p)
    elif j<16:bola(im,x+j*3.6,y-7*j+.6*j*j,13,j*.6,p)
    hit(im,x,y,j,GOLD,1.6)
    if j==0:S.p.add(10,x,y,6,3,(12,24),'rock',RED,g=.2,sz=(1.6,3));S.p.add(10,x,y,6,3,(12,24),'rock',SKY,g=.2,sz=(1.6,3));S.p.add(6,x,y,5,2,(10,20),'st',GOLD,sz=(3,4.6))
def lo_u(im,f,S):   # carpa y caja sorpresa
    g=eo(f/11)*(1-cl((f-72)/8));cx=112
    if g>.03:   # carpa
        yb=150;top=yb-140*g;m=pm([(cx,top),(cx+70*g,top+46*g),(cx-70*g,top+46*g)]);k=(np.floor((X-cx)/(np.maximum(Y-top,1)/46*70/g+1)*4.5+50)%2)==0;im[grow(m)]=RED[0];im[m]=RED[2];im[m&k]=(255,244,226)
        w=pm([(cx-66*g,top+46*g),(cx+66*g,top+46*g),(cx+76*g,yb),(cx-76*g,yb)]);k=((X-cx+200)//13%2)==0;im[grow(w)]=RED[0];im[w]=RED[1];im[w&k]=(236,214,196);d=pm([(cx-30*g,yb),(cx-22*g,top+62*g),(cx,top+52*g),(cx+22*g,top+62*g),(cx+30*g,yb)]);im[d]=(44,14,34)
        for i in range(11):q=cir(cx+(i-5)*13*g,top+47*g,7*g)&(Y>top+46*g);im[grow(q)]=GOLD[1];im[q]=GOLD[3]
        poly3(im,[(0,0),(0,-14),(15,-10),(0,-6)],BLUE,1,0,g,cx,top)
    op=f>=22;s=26*eo((f-12)/6)*(1-cl((f-72)/8))
    if s>1:   # caja sorpresa
        jy=0 if not op else -34*eo((f-22)/4)*(1+.18*sin((f-22)*.9)*max(0,1-(f-22)/18));
        if op:
            pts=[(cx+5*(-1)**z*(1 if 0<z<7 else 0),126-(z/7)*(18-jy)) for z in range(8)];q=path(pts,2);im[grow(q)]=STEEL[0];im[q]=STEEL[3];hy=112+jy
            for d in(-1,1):sh3(im,cir(cx+d*16,hy-2,9),ORG,2)
            sh3(im,cir(cx,hy,15),[(120,80,70),(240,200,180),(255,228,208),(255,240,226),WH,WH],2);face(im,cx,hy,14);im[cir(cx,hy+3,3.6)]=RED[3];poly3(im,[(-9,-12),(9,-12),(2,-32)],PLUM,1,0,1,cx,hy);im[cir(cx+2,hy-32,3)]=GOLD[3]
        box(im,cx-s*.8,124,cx+s*.8,150,BLUE,2);star5(im,cx,137,9*s/26,0,GOLD)
        if not op:box(im,cx-s*.9,118,cx+s*.9,125,RED,1)
        for d in(-1,1):poly3(im,[(d*s*.8,124),(d*s*1.5,112),(d*s*1.5,117),(d*s*.8,129)],RED,1,0,1,cx,0) if op else 0
    if f==22:S.p.add(20,cx,110,8,5,(18,32),'rock',GOLD,10,0,.16,(1.8,3.4));S.p.add(20,cx,110,8,5,(18,32),'rock',PINK,10,0,.16,(1.8,3.4));S.p.add(20,cx,110,8,5,(18,32),'rock',SKY,10,0,.16,(1.8,3.4))
    for i,h in enumerate((28,34,40,46,52,60)):
        tx,ty=((40,70),(184,64),(70,112),(160,110),(196,112),(112,58))[i];j=f-h+7
        if 0<=j<7:u=j/7;bola(im,cx+(tx-cx)*u,92+(ty-92)*u-34*sin(pi*u),11 if i<5 else 17,j*.7,CIRC[i%3])
        hit(im,tx,ty,f-h,CIRC[i%3] if i<5 else GOLD,1.2 if i<5 else 2.5);(S.p.add(8 if i<5 else 30,tx,ty,6,3,(12,24),'st',GOLD,sz=(2.4,4.4)) if f==h else 0)
# VESPER
def bat(im,x,y,s,f,p=[(14,8,20),(40,18,44),(70,30,66),(110,50,90),(160,90,120),WH]):
    w=sin(f*1.1);m=pm([(x,y-s*.25),(x+s*.5,y-s*(.55*w+.1)),(x+s*1.4,y-s*(.8*w)),(x+s*1.05,y+s*.15-s*.4*w),(x+s*.7,y+s*.05-s*.2*w),(x+s*.4,y+s*.35),(x,y+s*.4),(x-s*.4,y+s*.35),(x-s*.7,y+s*.05-s*.2*w),(x-s*1.05,y+s*.15-s*.4*w),(x-s*1.4,y-s*(.8*w)),(x-s*.5,y-s*(.55*w+.1))])|cir(x,y,s*.34)|pm([(x-s*.3,y-s*.2),(x-s*.22,y-s*.62),(x,y-s*.3),(x+s*.22,y-s*.62),(x+s*.3,y-s*.2)]);im[grow(m)]=p[0];im[m]=p[2]
    if s>5:
        for d in(-1,1):disc(im,x+d*s*.14-.5,y-s*.08,max(1,int(s*.12)),(255,70,80))
def ve_h(im,f,S,cx,cy):arrow(im,cx-1,cy,30,0,STEEL,CRIM,1.25);glint(im,cx-2,cy,13+4*(f%2),(STEEL[1],STEEL[4]))
def ve_t(im,f,S,cx,cy):[bat(im,cx-46-20*((f*.07+i/2)%1),cy+(-10,10)[i]+3*sin(f*.5),6,f+i*2) for i in range(2)];[im.__setitem__(line((cx-60,cy+d),(cx-40,cy+d),1),STEEL[3]) for d in(-3,3)]
def ve_s(im,f,S):
    x,y=82,70;j=f-8
    if j<0:k=(f+1)/9;arrow(im,-16+(x+18)*k,y,42,0,STEEL,CRIM,1.8)
    thrust(im,(0,y),(140,y),j,9,STEEL,12);hit(im,x,y,j,CRIM,1.9)
    if j==0:S.p.add(22,x,y,7,2,(9,20),'px',STEEL)
    if 0<=j<24:[bat(im,x+cos(i*TAU/6+.3)*(8+3*j),y+sin(i*TAU/6+.3)*(6+2.2*j)-j*.6,8*(1-j/28),f+i*2) for i in range(6)]
def ve_u(im,f,S):   # ataud, murcielagos y estaca de plata
    cx=112;g=eo(f/10)*(1-cl((f-72)/7));op=eo((f-14)/6)
    if g>.03:
        m=cir(cx,64,46*g);im[m]=CRIM[2];im[m&cir(cx-6,58,36*g)]=CRIM[3];im[grow(m)&~m]=CRIM[0]
        P=[(-.5,-1),(.5,-1),(.86,-.55),(.5,1),(-.5,1),(-.86,-.55)];y=96+60*(1-g);sh3(im,pm(tr(P,0,48,cx,y)),WOOD,3);sh3(im,pm(tr(P,0,40,cx,y)),[(20,6,16),(70,12,34),(120,20,46),(160,40,66),WH,WH],3)
        lx=cx-62*op;sh3(im,pm(tr(P,-.12*op,48,lx,y+4*op,1-.35*op)),WOOD,3);q=pm(tr([(-.07,-.6),(.07,-.6),(.07,.3),(-.07,.3)],-.12*op,48,lx,y+4*op))|pm(tr([(-.28,-.36),(.28,-.36),(.28,-.22),(-.28,-.22)],-.12*op,48,lx,y+4*op,1-.35*op));im[grow(q)]=GOLD[0];im[q]=GOLD[3]
        if op>.6 and f<54:   # ojos
            for d in(-1,1):e=pm([(cx+d*5,y-22),(cx+d*16,y-27),(cx+d*14,y-19)]);im[e]=(255,70,80)
    for i in range(14):
        t=f-16-i*.9;a=i*2.4
        if 0<=t<40:R=6+4.2*t;bat(im,cx+cos(a+t*.05)*R,84+sin(a+t*.05)*R*.62-t*.5,7+3*(i%3),f+i*3)
    hit(im,cx,84,f-26,CRIM,1.6)
    j=f-52
    if -8<=j<24:
        k=cl((j+8)/8)**2;x=-70+(cx+4+70)*k if j<0 else cx+4;ex=x+30
        poly3(im,[(-96,-7),(8,-9),(34,0),(8,9),(-96,7)],WOOD,2,0,1,x,88);poly3(im,[(4,-10),(40,0),(4,10)],STEEL,2,0,1,x,88);[box(im,x-60+d*22,78,x-55+d*22,98,STEEL,1) for d in(0,1,2)];q=pm([(x-84,85),(x-72,85),(x-72,91),(x-84,91)])|pm([(x-80,79),(x-76,79),(x-76,97),(x-80,97)]);im[q]=GOLD[3]
    if 0<=j:
        hit(im,cx+20,88,j,STEEL,3,.9,12)
        if j<9:t=taper((0,88),(224,88),[16,24,19,14,10,7,4,3,1.6][j]);im[t<1.3]=STEEL[0];im[(t<1)&(t>.5)]=STEEL[3];im[t<.5]=WH
        if j==0:S.p.add(40,cx+20,88,10,3,(12,26),'px',STEEL);S.p.add(16,cx+20,88,8,3,(12,26),'rock',WOOD,sz=(2.4,5))
# ESTELA
NIT=[(12,14,52),(28,34,104),(64,70,176),(130,130,236),(206,206,255),WH]
def es_h(im,f,S,cx,cy):star5(im,cx-6,cy,15,.2*sin(f*.5),NIT,2);glint(im,cx-6,cy,24,(NIT[2],WH))
def es_t(im,f,S,cx,cy):
    comet(im,cx-14,cy,-1,0,52,8,f,NIT);[glint(im,cx-30-30*((f*.07+i/3)%1),cy+11*sin(i*2.4),9*(1-((f*.07+i/3)%1))+2,(GOLD[1],GOLD[4])) for i in range(3)]
OSA=[(-34,-20),(-18,-28),(-4,-20),(8,-10),(12,8),(34,10),(32,-10),(8,-10)]
def es_s(im,f,S):   # osa mayor y polar que cae
    x,y=72,66;g=1-cl((f-42)/7);n=int(cl(f/12)*7)+1
    for i in range(min(n,7)):
        a,b=OSA[i],OSA[i+1];im[line((x+a[0],y+a[1]),(x+b[0],y+b[1]),.9)&(NOI<g)]=NIT[3]
    for i in range(min(n,7)):a=OSA[i];glint(im,x+a[0],y+a[1],(10+3*sin(f*.6+i))*g,(NIT[2],WH))
    j=f-18
    if 12<=f<18:k=(f-12)/6;comet(im,x+50*(1-k),y-66*(1-k),.6,-.8,40,7,f,GOLD)
    if j>=0:halo(im,x,y+2,(22+2*sin(f*.4))*g,GOLD,2.4,1);star5(im,x,y+2,15*g,j*.05,GOLD,2);[im.__setitem__(line((x+cos(b)*17*g,y+2+sin(b)*17*g),(x+cos(b)*30*g,y+2+sin(b)*30*g),1),GOLD[4]) for b in(0,pi/2,pi,pi*1.5)]
    hit(im,x,y,j,GOLD,1.7)
    if j==0:S.p.add(20,x,y,6,2,(9,20),'px',GOLD)
def es_u(im,f,S):   # boveda estelar y cometa azul
    g=eo(f/9)*(1-cl((f-52)/6));HT=[24,32,40,54]
    if g>.03:   # cupula de noche
        m=(np.hypot((X-112)/1.3,Y-104)<84*g)&(Y<104);im[grow(m)&(Y<105)]=NIT[3];im[m]=NIT[0];im[m&(np.hypot((X-112)/1.3,Y-104)<60*g)]=(20,24,76)
        for i in range(30):r=random.Random(i);x,y=r.uniform(10,214),r.uniform(20,100);(disc(im,x,y,1+(i%5==0),WH if (f//4+i)%5 else NIT[3]) if m[int(y),int(x)] else 0)
        planet(im,60,62,9*g,LAV,-.35,GOLD);q=m&cir(168,58,13)&~cir(174,54,12);im[q]=GOLD[4]
        for (a,b) in zip(OSA[:7],OSA[1:]):q=line((116+a[0]*.8,60+a[1]*.8),(116+b[0]*.8,60+b[1]*.8),.6);im[q&m]=NIT[3]
        [glint(im,116+a[0]*.8,60+a[1]*.8,8*g,(NIT[2],WH)) for a in OSA[:7]]
        im[(abs(Y-104)<2)&(abs(X-112)<110*g)]=NIT[3]
    for i,h in enumerate(HT[:3]):
        x1,y1=((60,124),(168,120),(108,130))[i];j=f-h
        if -8<=j<0:k=(j+8)/8;comet(im,x1+70*(1-k),y1-120*(1-k),.5,-.86,44,8,f,SKY);star5(im,x1+70*(1-k),y1-120*(1-k),9,f*.4,NIT)
        hit(im,x1,y1,j,SKY,1.7,.6);(S.p.add(12,x1,y1,6,4,(9,20),'px',SKY) if j==0 else 0)
    j=f-54
    if -16<=j<0:k=((j+16)/16)**1.5;comet(im,220-104*k,-50+158*k,.55,-.83,130,24,f,NIT);star5(im,220-104*k,-50+158*k,26,f*.2,SKY,3)
    if j>=0:
        hit(im,116,108,j,NIT,3.1,.8,12)
        if j<16:[star5(im,116+cos(i*TAU/8+j*.06)*(12+5*j),104+sin(i*TAU/8+j*.06)*(8+3.4*j),11*(1-j/17),j*.3+i,(SKY,NIT,GOLD)[i%3]) for i in range(8)]
        if j==0:S.p.add(50,116,112,9,6,(12,28),'px',SKY,14)
# ALBA (faro)
def linter(im,x,y,s,f):
    sh3(im,path([(x-s*.5,y-s*.9),(x,y-s*1.5),(x+s*.5,y-s*.9)],s*.07+.5),GOLD,1);sh3(im,pm([(x-s*.75,y-s*.9),(x+s*.75,y-s*.9),(x+s*.5,y-s*1.2),(x-s*.5,y-s*1.2)]),GOLD,1);b=pm([(x-s*.6,y-s*.88),(x+s*.6,y-s*.88),(x+s*.68,y+s*.8),(x-s*.68,y+s*.8)]);im[grow(b)]=GOLD[0];im[b]=(255,236,150);im[cir(x,y,s*(.38+.05*sin(f)))&b]=WH
    for u in(-.6,0,.6):im[line((x+u*s,y-s*.88),(x+u*s*1.1,y+s*.8),max(.6,s*.05))]=GOLD[1]
    sh3(im,pm([(x-s*.8,y+s*.8),(x+s*.8,y+s*.8),(x+s*.8,y+s*1.08),(x-s*.8,y+s*1.08)]),GOLD,1)
def fa_h(im,f,S,cx,cy):linter(im,cx-12,cy+1,12,f)
def fa_t(im,f,S,cx,cy):
    m=(X<cx-20)&(X>cx-78)&(abs(Y-cy)<13*np.clip((X-cx+78)/58,0,1));im[m&(BAY<.6)]=GOLD[4];im[m&(abs(Y-cy)<4)]=WH
def fa_s(im,f,S):
    x,y=82,72;j=f-8;g=eo(f/6)*(1-cl((f-28)/6));linter(im,20,86,13*g+.1,f)
    if 0<=j<18:w=(26 if j<3 else 22)*(1-j/20);t=np.clip((X-24)/110,0,1);yy=84-(X-24)*.2;m=(X>24)&(abs(Y-yy)<4+w*t);im[grow(m)]=GOLD[2];im[m]=GOLD[4];im[m&(abs(Y-yy)<(4+w*t)*.55)]=WH
    hit(im,x,y,j,GOLD,2)
    if 5<=j<26:[im.__setitem__(path([(x+cos(i*TAU/3+j*.3)*22+z*cos(j*.3+i+z*.5)*1.3,26+sin(i*TAU/3+j*.3)*6+z*sin(j*.3+i+z*.5)*.8) for z in range(9)],1.1),GOLD[3]) for i in range(3)]
    if j==0:S.p.add(18,x,y,6,2,(9,18),'px',GOLD)
def fa_u(im,f,S):   # faro con olas
    g=eo(f/12)*(1-cl((f-74)/8));bx=62;ty=46+110*(1-g);HT=[28,36,44,52,64]
    if 18<f<74:
        a=.95*sin((f-18)*.12)*.55+.28;fin=62<=f;w=.17+(.16*(1-cl((f-70)/5)) if fin else 0);a=.3 if fin else a;b=(np.arctan2(Y-ty,X-bx)-a+pi)%TAU-pi;r=np.hypot(X-bx,Y-ty);m=(abs(b)<w)&(r>10)&(r<190);im[m&(BAY<1.1-r/230)]=GOLD[4];im[(abs(b)<w*.55)&(r>10)&(BAY<1.15-r/260)]=WH
        b2=(np.arctan2(Y-ty,X-bx)-a)%TAU-pi;m=(abs(b2)<.2)&(r>10)&(r<70);im[m&(BAY<.5)]=GOLD[4]
    for i in range(6):   # torre rayada
        y0,y1=ty+14+i*17,ty+31+i*17;w0,w1=15+i*2.2,15+(i+1)*2.2;sh3(im,pm([(bx-w0,y0),(bx+w0,y0),(bx+w1,y1),(bx-w1,y1)]),RED if i%2==0 else [(120,110,130),(200,196,210),(244,242,248),WH,WH,WH],2)
    sh3(im,pm([(bx-20,ty+10),(bx+20,ty+10),(bx+20,ty+15),(bx-20,ty+15)]),STEEL,1);b=(abs(X-bx)<13)&(Y>ty-10)&(Y<ty+10);im[grow(b)]=STEEL[0];im[b]=(255,240,160);im[cir(bx,ty,8+sin(f))]=WH;[im.__setitem__(b&(abs(X-bx-d)<.9),STEEL[1]) for d in(-7,7)];sh3(im,pm([(bx-17,ty-10),(bx+17,ty-10),(bx,ty-28)]),RED,2);im[cir(bx,ty-29,3)]=GOLD[3]
    im[(abs(X-bx)<5)&(Y>ty+88)&(Y<ty+104)]=WOOD[1]
    for l,(yy,p,amp) in enumerate(((138,WATER[1],4),(146,WATER[2],3))):yw=yy+22*(1-g)+amp*np.sin(X*.075+f*(.26+.06*l)+l*2);im[(Y>yw)]=p;im[(Y>yw)&(Y<yw+2.2)]=WATER[4]
    for i,h in enumerate(HT):hit(im,(150,184,160,196,166)[i],(74,96,112,72,90)[i],f-h,GOLD,1.3 if i<4 else 2.8,1,8 if i<4 else 12);(S.p.add(12 if i<4 else 40,(150,184,160,196,166)[i],90,7,2,(9,20),'px',GOLD,8,16) if f==h else 0)
    orilla(im)
# AKEMI (dojo)
GI=[(90,90,120),(190,194,214),(240,242,250),WH,WH,WH]
def pie(im,x,y,s,a):   # patada: pierna blanca y pie
    T=lambda q:tr(q,a,s,x,y);sh3(im,pm(T([(-2.4,-.62),(-.5,-.4),(-.5,.4),(-2.4,.62)])),GI,2);sh3(im,pm(T([(-.55,-.36),(.35,-.4),(.75,-.75),(1.0,-.6),(1.02,.35),(.7,.5),(-.55,.36)])),[(120,60,50),(230,170,140),(255,214,184),(255,232,212),WH,WH],1)
def do_a(im,f,S):
    if f<8:pie(im,72+min(f,2)*7-max(0,f-3)*3,48,17,0);[im.__setitem__(line((0,36+z*8),(30,38+z*7),1),SKY[3]) for z in range(4)]
    hit(im,94,46,f-1,STEEL,1.2)
    if f==1:S.p.add(16,94,46,6,2,(7,14),'px',STEEL)
def do_s(im,f,S):   # patada voladora
    x,y=84,72;j=f-8
    if j<0:k=((f+1)/9)**1.4;px,py=-20+92*k,18+44*k;comet(im,px-14,py-6,-.88,-.46,70,14,f,SKY);pie(im,px,py,20,.45)
    elif j<10:pie(im,72-j*2,62-j*1.4,20,.45)
    hit(im,x,y,j,SKY,2.1);hit(im,x+6,y+4,j-3,STEEL,1.6)
    if j==0:S.p.add(30,x,y,8,3,(10,22),'px',SKY)
def do_u(im,f,S):   # mil golpes
    global FC
    FC=(240,242,250);cx,cy=112,78;HT=[14,20,26,32,38,56];g=eo(f/7)*(1-cl((f-46)/6))
    if g>.05:   # ki
        for i in range(18):a=i*TAU/18+f*.05;r0=(70+14*sin(f*.7+i*2))*g;m=pm([(cx+cos(a)*108,cy+sin(a)*80),(cx+cos(a-.05)*r0*1.02,cy+sin(a-.05)*r0*.74),(cx+cos(a+.05)*r0*1.02,cy+sin(a+.05)*r0*.74)]);im[m]=SKY[3] if i%2 else WH
    for i in range(20):
        t=f-10-i*1.6;r=random.Random(i+7);x,y=cx+r.uniform(-52,52),cy+r.uniform(-40,40)
        if 0<=t<5:
            for z in range(3):im[line((x-62,y-7+z*7),(x-24,y-7+z*7),1)]=SKY[3]
            (pie if i%4==3 else fist)(im,x-12+min(t,2)*5,y,13*(1-.07*t),0)
    for i,h in enumerate(HT):
        X_,Y_=((74,60),(150,56),(96,98),(146,98),(112,66),(cx,cy))[i];hit(im,X_,Y_,f-h,GOLD if i<5 else SKY,1.2 if i<5 else 3.1,1,8 if i<5 else 12);(S.p.add(8 if i<5 else 50,X_,Y_,6 if i<5 else 10,2,(9,22),'px',GOLD if i<5 else SKY) if f==h else 0)
    if 46<=f<68:k=cl((f-46)/10)**2;q=-40+130*k if f<56 else 90-(f-56)*2;fist(im,q,cy,44,0)
    j=f-56
    if 0<=j<14:
        for z in range(4):R=(j*1.0+1)*(12+z*5);r=np.hypot((X-cx-20)/.42,Y-cy);im[(r<R)&(r>R-3.4)&(X>cx)]=SKY[3] if z%2 else WH
def gen(w):
    if w=='malva':shot(w,mal_h,mal_t,LAV,'st');E_(w,42,mal_s);U_(w,78,mal_u)
    if w=='aurelia':make(w,'a',128,96,18,au_a,5);ally(w,au_s);U_(w,84,au_u)
    if w=='roxy':make(w,'a',128,96,18,ro_a,5);E_(w,44,ro_s);U_(w,80,ro_u)
    if w=='lumina':shot(w,lu_h,lu_t,SUN);ally(w,lu_s);U_(w,82,lu_u)
    if w=='cronia':shot(w,cr_h,cr_t,SAND);E_(w,50,cr_s);U_(w,80,cr_u)
    if w=='tomo':shot(w,to_h,to_t,PLUM);E_(w,52,to_s);U_(w,82,to_u)
    if w=='brasa':shot(w,br_h,br_t,WATER,'blob',sz=(1.8,3.6));E_(w,54,br_s);U_(w,80,lambda im,f,S:(br_u(im,f,S),orilla(im)))
    if w=='flora':shot(w,fl_h,fl_t,LEAF,'leaf');ally(w,fl_s,52);U_(w,84,fl_u)
    if w=='confeti':shot(w,lo_h,lo_t,GOLD,'st');E_(w,36,lo_s);U_(w,82,lo_u)
    if w=='vesper':shot(w,ve_h,ve_t,CRIM);E_(w,36,ve_s);U_(w,80,ve_u)
    if w=='estela':shot(w,es_h,es_t,NIT,'st');E_(w,52,es_s);U_(w,76,es_u)
    if w=='faro':shot(w,fa_h,fa_t,GOLD);E_(w,38,fa_s);U_(w,84,fa_u)
    if w=='dojo':make(w,'a',128,96,18,do_a,5);E_(w,34,do_s);U_(w,76,do_u)
gen(sys.argv[1]);json.dump(META,open(f'lr/{sys.argv[1]}.json','w'))
