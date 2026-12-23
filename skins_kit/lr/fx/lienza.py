exec(open('/tmp/fx4/base.py').read())
def mancha(im,x,y,R,c,sd=0,sq=1,got=0,ang=None,o=TIN,pic=.34,n=13):
    """salpicon de pintura con picos redondos y gotas sueltas. got=cuanto escurre"""
    if R<1.5:return
    q=random.Random(sd);m=ell(x,y,R*.62,R*.62*sq)
    for i in range(n):
        a=i*TAU/n+q.uniform(-.18,.18);l=R*q.uniform(.72,1.0+pic);w=R*q.uniform(.09,.19);ex,ey=x+cos(a)*l,y+sin(a)*l*sq
        m|=path([(x+cos(a)*R*.45,y+sin(a)*R*.45*sq),(ex,ey)],w*1.25,w*.7);m|=ell(ex,ey,w*1.25,w*1.25*max(.6,sq))
        if i%3==0:d=l+R*q.uniform(.18,.42);m|=ell(x+cos(a)*d,y+sin(a)*d*sq,w*.9,w*.9*max(.6,sq))
    if got>0:
        for i in range(5):
            gx=x+R*(-.55+.27*i)+q.uniform(-2,2);L=R*q.uniform(.5,1.35)*got;w=R*q.uniform(.06,.11)+.6;m|=path([(gx,y),(gx,y+R*.4*sq+L)],w,w);m|=ell(gx,y+R*.4*sq+L,w*1.5,w*1.8)
    im[grow(grow(m)) if R>14 else grow(m)]=o;im[m]=NEO[c];im[m&~sft(m,-2,-2)]=NEOD[c];im[m&~sft(m,2,2)&sft(m,1,1)]=NEOL[c]
    h=ell(x-R*.24,y-R*.26*sq,R*.17,R*.10*max(.5,sq),-.5);im[h&m]=WH
def gota(im,x,y,r,a,c):
    m=cir(x,y,r)|pm([(x+cos(a+1.5)*r*.9,y+sin(a+1.5)*r*.9),(x-cos(a)*r*2.9,y-sin(a)*r*2.9),(x+cos(a-1.5)*r*.9,y+sin(a-1.5)*r*.9)]);im[grow(m)]=TIN;im[m]=NEO[c];im[cir(x-r*.3,y-r*.35,r*.34)]=WH
def tag(im,x,y,s,a,c,t='estrella',k=1):
    """calcomania de grafiti: estrella, corona, rayo, corazon"""
    if s<2:return
    D=dict(estrella=[(cos(-pi/2+i*pi/5)*(1 if i%2==0 else .45),sin(-pi/2+i*pi/5)*(1 if i%2==0 else .45)) for i in range(10)],corona=[(-1,.6),(-1,-.5),(-.5,.05),(0,-.8),(.5,.05),(1,-.5),(1,.6)],rayo=[(.15,-1),(-.7,.15),(-.1,.15),(-.35,1),(.7,-.25),(.1,-.25),(.5,-1)],
      cora=[(0,.9),(-.95,-.05),(-.85,-.65),(-.4,-.8),(0,-.4),(.4,-.8),(.85,-.65),(.95,-.05)])[t]
    m=pm(tr(D,a,s,x,y));g=grow(grow(m));im[grow(g)]=TIN;im[g]=WH;im[m]=NEO[c];im[m&~sft(m,-1,-2)]=NEOD[c];im[m&~sft(m,1,2)]=NEOL[c]
def gotas(im,x,y,j,T,n,R,sd=0,g=40,r=4):
    q=random.Random(sd);k=j/T
    if not 0<=k<1:return
    for i in range(n):
        a=q.uniform(-3.4,.3);v=R*q.uniform(.45,1);p=lambda k:(x+cos(a)*v*eo(k*1.2),y+sin(a)*v*eo(k*1.2)+g*k*k*1.7)
        A,B=p(k),p(k+.04);rr=r*q.uniform(.5,1.1)*(1-k)**.6
        if rr>.7:gota(im,A[0],A[1],rr,math.atan2(B[1]-A[1],B[0]-A[0]),i%3)
# --- basico: bola de pintura neon (144x144, el golpe es en el cuadro 12, centro 72,84)
def lz_a(im,f,S):
    CX,CY=72,80
    if f<12:
        k=(f+1)/13;x=lerp(-14,CX,k);y=lerp(96,CY,k)-62*sin(pi*k);k2=k+.03;x2=lerp(-14,CX,k2);y2=lerp(96,CY,k2)-62*sin(pi*k2);a=math.atan2(y2-y,x2-x)
        for z in range(9,0,-1):   # chorro de tres colores
            kk=k-z*.032
            if kk<=0:continue
            xx=lerp(-14,CX,kk);yy=lerp(96,CY,kk)-62*sin(pi*kk);r=11*(1-z/11)
            for c in range(3):b=cir(xx+cos(a+1.57)*(c-1)*r*.75,yy+sin(a+1.57)*(c-1)*r*.75,r*.62);im[grow(b)&(im==np.array(G)).all(2)]=TIN;im[b]=NEO[c]
        R=15+1.4*sin(f*1.4);m=ell(x,y,R*1.10,R*.94,a);im[grow(grow(m))]=TIN;im[m]=NEO[0]
        t=np.arctan2(Y-y,X-x)+f*.7;r=np.hypot(X-x,Y-y)/R;w=(t*3/TAU+r*.9)%3;im[m&(w<1)]=NEO[1];im[m&(w>=2)]=NEO[2];im[m&~sft(m,-3,-3)&(BAY<.55)]=TIN;im[ell(x-R*.36,y-R*.42,R*.26,R*.16,-.6)]=WH;disc(im,x-R*.05,y-R*.62,2,WH)
        for i in range(4):q=random.Random(i+f);gota(im,x-cos(a)*(20+i*9),y-sin(a)*(20+i*9)+q.uniform(-10,10),2.4-.3*i,a,i%3)
        im[ell(CX,138,18*k,3.4*k)&(BAY<.5)]=NEOD[0];return
    j=f-12
    if j<2:im[star(CX,CY,(104,80)[j])]=WH;im[star(CX,CY,(70,60)[j],1)]=NEO[2]
    g=eo((j+1)/4);v=1-cl((j-22)/9)
    ch=eo(j/6)*v   # charco
    if ch>.05:
        for c,dx in((1,-26),(2,24),(0,0)):m=ell(CX+dx,134,30*ch,6*ch);im[grow(m)]=TIN;im[m]=NEO[c];im[m&~sft(m,0,-2)]=NEOD[c]
    if v>.1:
        es=cl((j-4)/14)
        mancha(im,CX-19,CY+8,27*g*v**.5,1,3,1,es);mancha(im,CX+20,CY+10,26*g*v**.5,2,8,1,es);mancha(im,CX,CY-8,37*g*v**.5,0,5,1,es,n=16)
        t=cl((j-3)/3)*v;s=16*(t+.35*sin(pi*t));tag(im,CX,CY-8,s,.18*sin(j*.5),2 if j%8<4 else 1,'estrella')
    hit(im,CX,CY,j,[TIN,NEO[0],NEO[2],WH,NEO[1],WH],1.5);gotas(im,CX,CY,j,18,17,62,4,46,5)
# --- habilidad: nube de aerosol (144x144; el golpe es en el cuadro 8)
def lata(im,x,y,s,a,c):
    u=lambda P_:tr(P_,a,s,x,y);b=pm(u([(-.42,-.7),(.42,-.7),(.42,1),(-.42,1)]));im[grow(b)]=TIN;im[b]=(70,60,100);im[b&~sft(b,-2,0)]=(44,36,70);im[b&~sft(b,2,0)]=(150,140,190)
    m=pm(u([(-.42,-.25),(.42,-.25),(.42,.6),(-.42,.6)]));im[m]=NEO[c];im[pm(u([(-.42,.05),(.42,-.2),(.42,.1),(-.42,.35)]))]=WH
    m=pm(u([(-.36,-.7),(.36,-.7),(.2,-.92),(-.2,-.92)]));im[grow(m)&~b]=TIN;im[m]=(200,196,226);m=pm(u([(-.14,-.92),(.14,-.92),(.14,-1.2),(-.14,-1.2)]));im[grow(m)&(im==np.array(G)).all(2)]=TIN;im[m]=NEO[c]
def nube(im,x,y,R,c,f,sd,k=0):
    """nube de spray: bola esponjosa con orilla de punteado"""
    if R<2:return
    a=np.arctan2(Y-y,X-x);r=np.hypot(X-x,Y-y);e=R*(1+.10*np.sin(5*a+sd+f*.13)+.07*np.sin(9*a-sd*2-f*.17))
    im[(r<e*1.30)&(BAY<np.clip((1.30-r/np.maximum(e,.1))/.34,0,.62)*(1-k))]=NEO[c];m=(r<e)&(NOI>k*1.02);im[m]=NEO[c];im[m&(r>e*.60)&((X-x)*.5+(Y-y)*.85>R*.25)&(BAY<.6)]=NEOD[c];im[m&(np.hypot(X-x+R*.28,Y-y+R*.32)<R*.46)&(BAY<.7)]=NEOL[c]
def lz_s(im,f,S):
    CX,CY=72,78
    N=[(-26,10,20,1,0),(26,14,20,2,1),(-14,-20,19,0,2),(20,-18,18,1,3),(0,24,21,0,4),(0,0,27,2,5),(-34,-10,14,2,7),(36,-4,14,0,8)]
    for i,(dx,dy,R,c,t) in enumerate(N):
        j=f-t
        if j>=0:g=eo((j+1)/6)*(1+.012*j);k=cl((f-20-i*.5)/11);nube(im,CX+dx*(1+.02*j),CY+dy*(1+.012*j)-.35*max(0,j-8),R*g,c,f,i*2.1,k)
    for s,c,t0 in((-1,0,0),(1,1,2)):   # dos latas que rocian desde los lados
        j=f-t0
        if 0<=j<13:
            o=(1-eo((j+1)/3))*26+max(0,j-9)*9;x,y=CX+s*(56+o),CY-42+4*sin(j*1.9)
            for z in range(3):P_=[(x-s*8,y+2),(CX+s*(16-z*8),CY-20+z*22)];d,kk=seg(P_[0],P_[1],1);w=2+13*kk;im[(d<w)&(BAY<.62-.38*kk)&(j<10)]=NEO[(c+z)%3]
            lata(im,x,y,13,-s*.55-.0,c)
    j=f-8
    if j>=0:
        if j<2:im[star(CX,CY,(92,70)[j])]=WH
        if j<14:
            v=1-cl((j-9)/5);t=cl((j+1)/3);tag(im,CX,CY,20*(t+.4*sin(pi*t))*v,-.2+.12*sin(j*.7),0,'rayo')
        hit(im,CX,CY,j,[TIN,NEO[0],NEO[2],WH,NEO[1],WH],1.6);gotas(im,CX,CY,j,16,14,58,6,40,4.4)
        for i,(a,b,t,c) in enumerate(((-38,-34,'corona',2),(40,30,'cora',0),(-40,28,'estrella',1))):
            e=j-2-i*2
            if 0<=e<15:k=cl((e+1)/3);tag(im,CX+a,CY+b,8.5*(k+.4*sin(pi*k))*(1-cl((e-10)/5)),.25*(i-1),c,t)
# --- ultimate: un grafiti cobra vida y se traga a todos
def monstruo(im,x,y,R,ab,f,ojo=1,trazo=1,mira=(0,0),kk=1):
    """bicho de grafiti: cuerpo redondo que gotea, corona, ojos y bocota. ab=que tan abierta 0..1. trazo<1: apenas el contorno pintandose"""
    a=np.arctan2(Y-y,X-x);bx=R*1.18;by=R*(.92+.10*ab);e=np.hypot((X-x)/bx,(Y-y)/by);w=1+.05*np.sin(6*a+f*.35)+.035*np.sin(11*a-f*.27)
    m=e<w;co=pm(tr([(-.55,-.62),(-.62,-1.28),(-.28,-.98),(0,-1.42),(.28,-.98),(.62,-1.28),(.55,-.62)],.05*sin(f*.3),R,x,y))
    pat=np.zeros_like(m)
    for i in range(6):   # escurrimientos
        gx=x+R*(-.86+.345*i);L=R*(.16+.13*(i%3)+.06*sin(f*.25+i));y0=y+by*math.sqrt(max(0,1-((gx-x)/bx)**2))*.92;pat|=path([(gx,y0-4),(gx,y0+L)],R*.085,R*.075)|cir(gx,y0+L,R*.11)
    if trazo<1:   # trazo de spray que lo va dibujando
        T=((a+pi/2)%TAU)/TAU;for_=(abs(e-w)<.075)&(T<trazo*1.05);im[(abs(e-w)<.17)&(T<trazo*1.05)&(BAY<.35)]=NEO[0];im[grow(for_)]=TIN;im[for_]=NEO[0]
        if trazo>.55:q=co&~sft(co,2,2)|co&~sft(co,-2,-2);q&=(X<x-R*.7+R*1.4*cl((trazo-.55)/.4));im[grow(q)]=TIN;im[q]=NEO[2]
        t=-pi/2+trazo*TAU*1.05;hx,hy=x+cos(t)*bx,y+sin(t)*by;lata(im,hx+13,hy-12,11,.7,0);im[star(round(hx),round(hy),18)]=WH;return
    im[grow(grow(grow(co)))]=TIN;im[grow(co)]=WH;im[co]=NEO[2];im[co&~sft(co,-3,-3)]=NEOD[2]
    for dx,c in((-.62,0),(0,1),(.62,0)):q=cir(x+R*dx,y-R*(1.28 if dx else 1.42),R*.10);im[grow(q)]=TIN;im[q]=NEO[c]
    M=m|pat;g=grow(grow(grow(M)));im[grow(g)]=TIN;im[g]=WH;im[grow(M)]=TIN;im[M]=NEO[0];im[M&~sft(M,-4,-4)]=NEOD[0];im[M&~sft(M,3,3)&sft(M,1,1)]=NEOL[0]
    dots=((np.floor(X/5)+np.floor(Y/5))%2==0)&(np.hypot(X%5-2.5,Y%5-2.5)<1.4);im[m&dots&((X-x)+(Y-y)*.8>R*.55)]=NEOD[0]   # puntitos de comic
    # ojos
    oy=y-R*(.42+.10*ab)
    for s in(-1,1):
        ox=x+s*R*.42;q=ell(ox,oy,R*.27,R*.27*max(.12,ojo));im[grow(grow(q))]=TIN;im[q]=WH
        if ojo>.3:p=cir(ox+R*.09*mira[0],oy+R*.09*mira[1],R*.13);im[p&q]=TIN;im[cir(ox+R*.09*mira[0]-R*.04,oy+R*.09*mira[1]-R*.05,R*.045)]=NEO[1]
        b=path([(ox-s*R*.30,oy-R*.12+R*.02),(ox+s*R*.24,oy-R*.40)],R*.075);im[grow(b)]=TIN;im[b]=TIN
    # boca
    mw=R*(.74+.10*ab);mh=R*(.05+.58*ab);my=y+R*(.22+.10*ab);t=(X-x)/mw;up=my-mh*.45*np.sqrt(np.clip(1-t*t,0,1))+R*.10*(t*t)*(1-ab)*-1.2;dn=my+mh*np.sqrt(np.clip(1-t*t,0,1));bo=(abs(t)<1)&(Y>up)&(Y<dn+1.5)
    im[grow(grow(bo))]=TIN;im[bo]=(40,8,52)
    if ab>.12:
        r=np.hypot(X-x,(Y-my-mh*.2)*1.2);an=np.arctan2((Y-my-mh*.2)*1.2,X-x);sp=np.cos(an*3+np.log(np.maximum(r,2))*5+f*.75)   # remolino de pintura adentro
        im[bo&(sp>.45)]=NEO[1];im[bo&(sp<-.62)]=NEO[2];im[bo&(sp>.86)]=WH;im[bo&(r<R*.17*ab+1)]=TIN
        le=ell(x,my+mh*.98,mw*.50,mh*.34);im[grow(le&bo)&bo]=TIN;im[le&bo]=(255,92,120);im[path([(x,my+mh*.7),(x,my+mh)],.8)&bo&le]=(170,20,70)
    n=8
    for i in range(n):   # dientes de lata
        tx=x+mw*(-.86+1.72*i/(n-1));w_=mw*.13;ty=np.interp(tx,X[0],up[0]);h=R*(.10+.16*ab)*(1-.4*abs(i-(n-1)/2)/(n/2));q=pm([(tx-w_,ty-2),(tx+w_,ty-2),(tx,ty+h)])&(grow(bo));im[grow(q)&bo]=TIN;im[q]=WH
        if ab>.25 and 0<i<n-1:ty=np.interp(tx,X[0],dn[0]);q=pm([(tx-w_*.8,ty+2),(tx+w_*.8,ty+2),(tx,ty-h*.75)])&grow(bo);im[grow(q)&bo]=TIN;im[q]=NEOL[1]
MB=[16,28,40]
def lz_u(im,f,S):
    cx,cy=112,84;R=44
    # manchas de fondo que entran primero
    fo=eo((f-4)/8)*(1-cl((f-60)/7))
    if fo>.05:
        for i,(dx,dy,r,c) in enumerate(((-62,-20,30,1),(64,-26,30,2),(-60,32,22,2),(62,30,23,1),(0,-54,24,1))):mancha(im,cx+dx,cy+dy,r*fo,c,i+3,.9,cl((f-14)/20)*(1 if dy<0 else .35))
    if f<12:monstruo(im,cx,cy,R,0,f,1,cl((f+1)/11));return
    if f<58:
        ab=.18+.16*sin(f*.5)
        for h in MB:
            j=f-h
            if -5<=j<0:ab=lerp(.25,1,(j+5)/5)
            elif 0<=j<2:ab=0.02
            elif 2<=j<5:ab=.12*j/4
        z=1+.30*max(0,1-abs(f-12)/3)*.5
        for h in MB:
            if 0<=f-h<4:z=1.16-.04*(f-h)
        if f>=43:ab=eo((f-43)/6);z=1+.20*eo((f-43)/8)
        ojo=.1 if f in(22,23,34) else 1;tem=2*sin(f*2.4) if f>=46 else 0
        if f>=43:   # jala pintura hacia la boca
            for i in range(9):
                pts=[]
                for q in range(24):u=q/23;rr=(150-118*u);a=i*TAU/9+u*2.0+f*.23;pts.append((cx+rr*cos(a),cy+12+rr*.62*sin(a)))
                k=eo((f-43)/5);m=path(pts,.8,4.2*k+.4);im[grow(m)]=TIN;im[m]=NEO[i%3];im[m&~sft(m,1,1)]=NEOL[i%3]
        monstruo(im,cx+tem,cy+(5 if f>=43 else 0),R*z,ab,f,ojo,1,(sin(f*.4),.7))
        for h in MB:
            j=f-h
            if 0<=j<12:
                hit(im,cx,cy+18,j,[TIN,NEO[1],NEO[2],WH,NEOL[0],WH],1.7,.6);gotas(im,cx,cy+16,j,12,14,88,h,40,4.6)
                if j<9:k=cl((j+1)/3);tag(im,cx+(-76,78,-74)[MB.index(h)],cy+(-34,-30,-36)[MB.index(h)],15*(k+.4*sin(pi*k))*(1-cl((j-6)/3)),(-.25,.25,-.2)[MB.index(h)],MB.index(h),('rayo','estrella','corona')[MB.index(h)])
        if f>=43:
            for i in range(20):k=(f*.075+i*.383)%1;a=i*2.4+k*2.6;rr=112-92*k;gota(im,cx+rr*cos(a),cy+14+rr*.62*sin(a),3.6*(1-k)+1,a+pi+.8,i%3)
        return
    j=f-58
    if j<9:   # cierra de golpe, se infla y revienta
        z=1.20+.025*j;fl=j<2
        if j<2:im[star(cx,cy,(110,96)[j])]=WH
        if j<6:monstruo(im,cx+3*sin(j*3),cy+5,R*z,.0,f,.12,1)
    if j>=5:
        e=j-5;v=1-cl((e-9)/8)
        if e<2:im[star(cx,cy,(110,90)[e])]=WH;im[star(cx,cy,(84,70)[e],1)]=NEO[2]
        if v>.05:
            for i in range(11):a=i*TAU/11;d=eo((e+1)/6)*(30+24*(i%3));mancha(im,cx+cos(a)*d*1.15,cy+sin(a)*d*.72,(15+7*(i%3))*eo((e+1)/3)*v**.6,i%3,i,1,cl((e-3)/9),pic=.2,n=9)
            k=cl((e-1)/3)
            if e>=1:tag(im,cx,cy-2,30*(k+.35*sin(pi*k))*v**.5,.10*sin(e*.6),0,'corona')
        gotas(im,cx,cy,e,17,34,112,17,56,6)
    hit(im,cx,cy,j,[TIN,NEO[0],NEO[2],WH,NEO[1],WH],2.6,.8,12)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(144,144,44,lz_a,2,8,10),s=(144,144,34,lz_s,1,6,10),u=(224,160,82,lz_u,1,7,10))[k];fr=salva('px_lienza_neon_'+k,*d);Q=dict(a=[2,6,9,11,12,13,15,18,24,30,35,39],s=[1,4,7,8,9,11,14,18,22,25,28,31],u=[2,6,10,12,15,16,18,22,26,28,31,39,40,44,48,54,57,58,61,63,64,66,70,75])[k];ver(fr,Q,dict(a=6,s=6,u=4)[k],2,f'/tmp/fx4/v_{k}.png')
