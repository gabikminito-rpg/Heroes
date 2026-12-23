exec(open('/tmp/fx4/base.py').read())
FC=[[(110,14,20),(196,30,34),(246,84,48),(255,176,90),(255,240,170),WH],[(120,56,6),(214,120,16),(255,186,40),(255,226,110),(255,250,200),WH],[(94,16,84),(180,40,140),(240,96,190),(255,168,220),(255,228,246),WH],[(14,60,110),(24,116,190),(64,190,240),(160,232,255),(230,252,255),WH],[(20,80,40),(44,150,70),(120,220,90),(200,250,140),(244,255,210),WH]]
OR=[(120,62,10),(206,130,24),(250,196,64),(255,234,140),(255,252,216),WH]
def farol(im,x,y,s,sw=0,c=0,luz=1,borla=1):
    """farol redondo de papel; (x,y)=centro del cuerpo, sw=balanceo"""
    if s<2:return
    p=FC[c];u=lambda a,b:(x+s*(a*cos(sw)-b*sin(sw)),y+s*(a*sin(sw)+b*cos(sw)))
    if borla:
        for z in(-1,0,1):m=path([u(0,1.05),u(z*.12+sw*.5,1.45),u(z*.2+sw*1.1,1.95)],max(.7,.07*s));im[grow(m)&~cir(x,y,s*.9)]=OR[0] if s>7 else OR[1];im[m]=p[2] if z else OR[2]
        q=cir(*u(0,1.28),max(1.2,.14*s));im[grow(q)]=OR[0];im[q]=OR[3]
    for sg in(-1,1):m=pm([u(-.42,sg*.80),u(.42,sg*.80),u(.36,sg*1.06),u(-.36,sg*1.06)]);im[grow(m)]=OR[0];im[m]=OR[2];im[m&~sft(m,1,1)]=OR[4]
    m=ell(x,y,s,s*.86,sw);im[grow(m)]=p[0];im[m]=p[2]
    lx=((X-x)*cos(sw)+(Y-y)*sin(sw))/s;ly=(-(X-x)*sin(sw)+(Y-y)*cos(sw))/(s*.86);w=np.sqrt(np.clip(1-ly**2,.02,1))
    im[m&(lx>.45*w)]=p[1]
    if luz:im[ell(x,y+s*.05,s*.62,s*.60,sw)]=p[3];im[ell(x,y+s*.08,s*.36,s*.38,sw)]=p[4]
    for k in(-.62,0,.62):im[m&(abs(lx-k*w)<max(.05,.55/s))]=p[1] if luz else p[0]
    im[m&(abs(ly+.42)<.6/s)&(abs(lx)<.8)]=p[3]
def asa(im,x,y,s,sw=0):m=line((x+s*sin(sw),y-s*cos(sw)),(x+s*1.7*sin(sw),y-s*1.7*cos(sw)),.8);im[m]=OR[1]
def cohete(im,x,y,R,j,T,p,n=18,sd=0,forma='bola',p2=None):
    """fuego artificial: destello, rayos que se abren con punta clara, caen y titilan"""
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T
    if j<2:im[star(round(x),round(y),R*(1.1 if j else .8))]=WH;im[star(round(x),round(y),R*.6,1)]=p[4]
    if j<1:im[cir(x,y,R*.16)]=p[2];im[cir(x,y,R*.11)]=WH;return
    for ca,(rr,nn,pp) in enumerate(((1,n,p),(.58,n*2//3,p2 or p))):
        for i in range(nn):
            a=(i+(.5 if ca else 0))*TAU/nn+(q.uniform(-.05,.05) if forma!='sauce' else q.uniform(-.1,.1));v=R*rr*q.uniform(.92,1.04)
            if forma=='estrella':v*=.62+.42*abs(cos(a*2.5))**1.5
            g=(34 if forma=='sauce' else 14)*R/50
            def at(t):e=1-(1-cl(t))**2.6;return x+cos(a)*v*e,y+sin(a)*v*e+g*t*t*(1.4 if forma=='sauce' else 1)
            t=(j+1.4)/T*1.06;co=(.62 if forma=='sauce' else .34)*(1-.25*k);P_=[at(max(0,t-co+co*z/7)) for z in range(8)];vi=1-cl((k-.55)/.45)
            if vi<=0:continue
            if k<.62:m=path(P_,.4,1.9*vi+.5);im[grow(m)&~m]=p[0] if k<.4 else G;im[m]=pp[2];m2=path(P_[4:],.4,1.2*vi+.3);im[m2]=pp[3] if k>.18 else WH
            elif forma=='sauce':m=path(P_[2:],.4,.9*vi+.3);im[m&(BAY<.3+vi*.7)]=pp[2] if k<.8 else pp[1]
            hx,hy=P_[-1]
            if k<.5:disc(im,hx-1,hy-1,3 if R>34 else 2,WH)
            elif (i+j)%2==0:im[star(round(hx),round(hy),5*vi+1.4)]=pp[4] if i%3 else WH
    if j<5:im[cir(x,y,R*.20*(1-j/5)+1)]=pp[3];im[cir(x,y,R*.14*(1-j/5)+.6)]=WH
def subida(im,x,y0,y1,k,p,sd=0):
    """el cohete que sube silbando"""
    y=lerp(y0,y1,1-(1-k)**2);X_=lambda yy:x+2.2*sin(yy*.16+sd)
    P_=[(X_(y+z*4),y+z*4) for z in range(int(3+7*(1-k*.5))) if y+z*4<y0+2]
    if len(P_)>1:m=path(P_,2.0,.4);im[grow(m)]=p[1];im[m]=p[3];im[path(P_[:3],1.1,.5)]=WH
    im[star(round(X_(y)),round(y),9)]=WH
    q=random.Random(sd*7+int(k*20))
    for i in range(5):disc(im,X_(y)+q.uniform(-4,4),y+q.uniform(6,34),1,p[3] if i%2 else OR[3])
# --- basico: farolito que revienta
def kg_a(im,f,S):
    cx,cy=84,44
    if f<16:
        for i in range(12):
            k=(f*.1+i/12)%1;x=cx-14-62*k;y=cy+3*sin(k*7-f*.6)+(-10,8,-3,12,-14,4,0,-7,10,-12,6,2)[i]*(.25+.9*k)
            if i%4==0:petal(im,x,y,4.4*(1-.5*k),i+f*.4,FC[2])
            else:s=7*(1-k)+1;im[star(round(x),round(y),s)]=(OR[3],FC[0][3],WH)[i%3]
        P_=[(cx-12-z*7,cy+2.6*sin(z*.9-f*.8)*z/7) for z in range(8)]
        for w,c in((7,FC[0][1]),(5,FC[0][2]),(3,OR[2]),(1.4,OR[4])):m=path(P_,w,.4);im[grow(m) if w==7 else m]=FC[0][0] if w==7 else c;im[m]=c
        farol(im,cx,cy,15,-.35+.22*sin(f*.9),0);return
    e=f-16
    if e<3:im[star(cx,cy,(70,86,54)[e])]=(WH,OR[4],OR[3])[e]
    cohete(im,cx,cy,40,e,10,FC[0],14,3,'bola',FC[1])
    if e<8:
        q=random.Random(3)
        for i in range(8):   # pedacitos de papel
            a=i*TAU/8+.2;d=8+34*eo(e/7);x,y=cx+cos(a)*d,cy+sin(a)*d*.8+e*e*.3;m=pm(tr([(-1,-.7),(1,-.5),(.8,.8),(-.9,.6)],a+e*.5,4.4*(1-e/11),x,y));im[grow(m)]=FC[0][0];im[m]=FC[0][2] if i%2 else OR[2]
# --- habilidad: lluvia de faroles
XS=[60,164,92,136,40,112];HS=[14,17,20,23,26,29]
def kg_s(im,f,S):
    # guirnalda que baja y de la que se sueltan
    baja=eo(f/7);sube=cl((f-30)/9)
    y0=-16+30*baja-34*sube;cu=lambda x:y0+15*sin(pi*(x+4)/232)
    if y0>-16:
        P_=[(x,cu(x)) for x in range(-4,230,8)];m=path(P_,1);im[grow(m)]=(70,30,20);im[m]=(196,120,60)
        for i in range(13):x=8+i*17.4;c=i%5;b=pm([(x-4,cu(x)),(x+4,cu(x)),(x,cu(x)+7+sin(f*.5+i))]);im[grow(b)]=FC[c][0];im[b]=FC[c][2]
    for i,(x,h) in enumerate(zip(XS,HS)):
        big=i==5;s=(21 if big else 12.5);c=(0,2,1,3,4,0)[i];t0=h-6-(2 if big else 0);Yp=120 if not big else 112
        if f<t0:
            if baja>.2:sw=.22*sin(f*.55+i*1.3)*(1+.8*cl((f-t0+4)/4));xx=x;yy=cu(x)+s*1.5+2;farol(im,xx,yy,s*baja,sw,c);asa(im,xx,yy,s,sw)
        elif f<h:
            k=(f-t0+1)/(h-t0+1);yy=lerp(cu(x)+s*1.5+2,Yp,k**1.9);
            for z in range(1,5):   # estela de fuego
                b=cir(x+2*sin(f+z*2),yy-s*(.5+z*.55)*min(1,k*1.4),s*(.78-.15*z));im[b&(NOI<1.1-.12*z)]=(OR[4],OR[3],FC[c][3],FC[c][2])[z-1]
            farol(im,x,yy,s,.3*sin(f*1.2+i),c)
            im[ell(x,141,s*1.1*k,3*k)&(BAY<.5)]=FC[c][1]
        j=f-h
        if 0<=j<18:
            R=30 if not big else 66;y=Yp
            if j<9:corona_f(im,x,142,R*.8,j,FC[c],i)
            cohete(im,x,y,R*1.05,j,15 if not big else 20,FC[c],12 if not big else 22,i+4,'bola' if i%2 else 'estrella',FC[1])
            if j<10:aro(im,x,142,8+R*1.2*eo(j/8),3+R*.22*eo(j/8),max(1.2,5*(1-j/10)),OR[3],FC[c][0])
            if big and j<2:im[star(112,118,108)]=WH;im[star(112,118,90,1)]=OR[4]
            q=random.Random(i)
            for z in range(7 if j>1 else 0):a=z*TAU/7+q.random();d=R*.9*eo(j/9)*q.uniform(.6,1.1);xx,yy=x+cos(a)*d,y+sin(a)*d*.7+j*j*.16;m=pm(tr([(-1,-.7),(1,-.5),(.8,.8),(-.9,.6)],a+j*.4,4.6*(1-j/20),xx,yy));im[grow(m)]=FC[c][0];im[m]=FC[c][2] if z%2 else OR[2]
    for i in range(7):   # farolitos que se van flotando
        j=f-31-i*1.2
        if 0<=j<24:k=j/22;x=34+i*26+5*sin(j*.25+i);farol(im,x,132-(70+9*(i%3))*k,6.4*min(1,j/4)*(1-.25*k),.15*sin(j*.3+i),i%5,1,0)
    piso(im,157)
def corona_f(im,x,y,R,j,p,sd):
    """llamaradas cortas del piso"""
    q=random.Random(sd);k=j/9
    for i in range(9):
        u=(i-4)/4;h=R*(1.05-.55*abs(u))*q.uniform(.7,1.15)*sin(pi*min(1,k*.75+.25))*(1-k*.5);w=R*.20*(1-k*.7);a=x+u*R*(.55+.5*eo(k));m=pm([(a-w,y),(a-w*.7,y-h*.4),(a+u*5+2*sin(j+i),y-h),(a+w*.7,y-h*.4),(a+w,y)]);im[grow(m)]=p[0];im[m]=p[2]
        m=pm([(a-w*.5,y),(a+u*3,y-h*.6),(a+w*.5,y)]);im[m]=OR[3] if k<.5 else p[3]
# --- ultimate: fuegos artificiales
FU=[(16,58,62,42,2,'bola',3),(24,170,54,44,3,'estrella',1),(32,108,70,48,4,'bola',1),(40,46,82,40,0,'sauce',1),(48,178,84,44,2,'estrella',3)]
def kg_u(im,f,S):
    on=eo(f/10)*(1-cl((f-66)/9))
    for i,x in enumerate((14,46,178,210)):   # faroles de pie a los lados
        if on>.05:y=lerp(-24,18+(i in(1,2))*-8,on);sw=.14*sin(f*.3+i);m=line((x,0),(x,y-9),.7);im[m]=(150,90,50);farol(im,x,y,8.5,sw,(0,2,3,0)[i])
    for h,x,y,R,c,fo,c2 in FU:
        if h-8<=f<h:subida(im,x,150,y,(f-h+8)/8,FC[c],x)
        j=f-h
        if 0<=j<26:
            cohete(im,x,y,R,j,26,FC[c],18,h,fo,FC[c2])
            if j<9:g=ell(x,142,R*(.5+.7*eo(j/5)),6);im[g&(BAY<.62*(1-j/9))]=FC[c][3];hit(im,x,138,j,[FC[c][1],FC[c][2],FC[c][3],FC[c][4],OR[3],WH],1.1,.32)
    if 48<=f<58:   # la gran traca
        k=(f-48)/10;subida(im,112,152,66,k,FC[1],5)
        for s in(-1,1):subida(im,112+s*(20-12*k),152,84,k,FC[0 if s<0 else 2],9+s)
    j=f-58
    if 0<=j:
        if j<3:im[star(112,66,(104,110,84)[j])]=(WH,OR[4],OR[3])[j];im[star(112,66,(84,92,60)[j],1)]=(OR[4],WH,OR[4])[j]
        cohete(im,112,66,96,j,24,OR,30,1,'sauce',FC[0]);cohete(im,112,66,62,j-2,20,FC[2],20,2,'bola',FC[3])
        for z,(dx,dy,c) in enumerate(((-74,22,3),(74,22,4),(-52,-22,0),(52,-22,2))):cohete(im,112+dx,66+dy,30,j-4-z,14,FC[c],12,z+20,'estrella' if z%2 else 'bola',FC[1])
        if j<14:hit(im,112,136,j,[FC[0][1],FC[0][2],OR[3],OR[4],FC[2][3],WH],2.6,.4,12);aro(im,112,142,16+96*eo(j/10),4+14*eo(j/10),max(1.3,7*(1-j/13)),OR[3],FC[0][0])
        q=random.Random(8)
        for i in range(34):   # confeti que cae
            t=j-3-q.uniform(0,6);x=q.uniform(10,214);y=20+q.uniform(-10,60)+t*3.1;c=FC[i%5]
            if t>0 and y<154:m=pm(tr([(-1,-.5),(1,-.5),(1,.5),(-1,.5)],t*.4+i,2.8,x+4*sin(t*.4+i),y,max(.25,abs(cos(t*.7+i)))));im[m]=c[2] if i%2 else c[3]
    piso(im,157)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(132,88,26,kg_a,2,5,9),s=(224,160,54,kg_s,1,9,10),u=(224,160,80,kg_u,1,9,10))[k];fr=salva('px_kagura_farol_'+k,*d);Q=dict(a=[2,8,14,16,18,20,22,24],s=[3,7,10,13,15,17,20,22,25,28,29,30,33,38,44,48],u=[4,11,15,17,20,25,28,33,38,42,46,50,55,58,59,61,64,68,72,76])[k];ver(fr,Q,4,dict(a=3,s=2,u=2)[k],f'/tmp/fx4/v_{k}.png')
