"""efectos de Lana "Renita de Nochebuena". python3 nav_lana.py a|s|u
a = cascabel dorado con listones (16 + 10) · s = chocolate caliente que cura (58) · u = pasa la manada de renos: 3 golpes (18, 38, 60) y nevada de estrellas"""
TAM=dict(a=(264,176),s=(144,168),u=(280,200))
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fxbase.py')).read());exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'navfx.py')).read())
def bas(f):
    im=new();cx,cy=172,88
    if f<16:
        w=f*TAU/16;os_=.45*sin(w)
        for i,(A,ph,p,wd) in enumerate(((18,0,RJ,12),(18,pi,VD,10))):
            S=[(cx-10-126*t,cy-6+A*(.3+.9*t)*sin(t*5.6-w+ph)) for t in np.linspace(0,1,130)];M=cinta_m(S,lambda t,wd=wd:wd*(1-t)**.7*(.75+.3*sin(t*9-w*2+ph))+.3);im[grow(M)]=p[0];im[M]=p[2];im[cinta_m([(x,y-wd*.25) for x,y in S],lambda t,wd=wd:wd*.36*(1-t)**.8,0,.85)&M]=p[3]
        for z in range(3):   # ondas de sonido
            k=(f/16+z/3)%1;r=30+34*k;aa=np.arctan2(Y-cy,X-cx);m=(abs(np.hypot(X-cx,Y-cy)-r)<2.2*(1-k)+.3)&((np.abs(aa)<.62)|(np.abs(aa)>2.75)&(k<.4));im[grow(m)]=OO[1];im[m]=OO[3] if k<.5 else OO[2]
        q=random.Random(4)
        for i in range(12):t=(f/16+q.random())%1;estrella(im,cx-16-118*t,cy+q.uniform(-26,26),q.uniform(5,9)*(1-t),WH,OO[2])
        cascabel(im,cx,cy+2*sin(w*2),25,os_,1);return im
    j=f-16
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,FDO,5,22)
    pica(im,cx,cy,j,78,FDO,2,12)
    for i in range(9):   # cascabelitos
        a=i*TAU/9+.2;v=9*j*(1-j*.03);R=7.5*(1-j/12)
        if R>2.4:cascabel(im,cx+cos(a)*(10+v),cy+sin(a)*(10+v)+.4*j*j,R,j*.7+i)
    if j>=1:rocio(im,cx,cy,j*1.7,12,6,4,20,(4,8),pi,.12,10);chispas(im,cx,cy,j*1.8,14,5.4,OO,6,18,.25,pi,(6,12),0,14)
    for z in range(3):
        t=j-z*1.6
        if 0<=t<8:m=abs(np.hypot(X-cx,Y-cy)-(18+10*t))<3.6*(1-t/8)+.5;im[grow(m)]=OO[1];im[m]=(WH,OO[3],WH)[z]
    if j>6:limpia(im,(j-6)/5)
    return im
def taza(im,x,y,s,f,vac=0.,inc=0.):   # taza roja con copo, chocolate, malvaviscos y baston
    T=lambda L:P2(x,y,L,inc,s);h=cir(x+rot2(s*.92,s*.08,inc)[0],y+rot2(s*.92,s*.08,inc)[1],s*.46)&~cir(x+rot2(s*.92,s*.08,inc)[0],y+rot2(s*.92,s*.08,inc)[1],s*.25);im[grow(h)]=RJ[0];im[h]=RJ[2]
    baston(im,*T([(.34,-.95)])[0],s*.82,inc+.28,RJ,.14)
    c=pm(T([(-.88,-.55),(.88,-.55),(.80,.62),(.58,.86),(-.58,.86),(-.80,.62)]));im[grow(c)]=RJ[0];im[c]=RJ[1];im[pm(T([(-.88,-.55),(.42,-.55),(.40,.62),(.30,.86),(-.58,.86),(-.80,.62)]))]=RJ[2];im[pm(T([(-.72,-.4),(-.55,-.4),(-.50,.5),(-.64,.5)]))]=RJ[3]
    copo(im,*T([(-.04,.16)])[0],s*.42,inc,WH,RJ[1],max(1.,s*.05))
    e=lambda k,dy=0:(((X-x-rot2(0,-s*.55+dy,inc)[0])/(s*.92*k))**2+((Y-y-rot2(0,-s*.55+dy,inc)[1])/(s*.26*k))**2<1);im[grow(e(1))]=RJ[0];im[e(1)]=WH;im[e(.86)]=CA[1];im[e(.80,1)]=CA[2]
    for i in range(3):px_,py_=T([((-.42,-.05,.18)[i],-.60-.05*sin(f*.25+i*2))])[0];m=pm(P2(px_,py_,[(-.17,-.12),(.17,-.12),(.17,.10),(-.17,.10)],inc+.3*sin(i*2.),s));im[grow(m)]=(206,190,196);im[m]=WH
def hab(f):   # cura: sale la taza, humea en corazones y suelta calorcito. centro 72, piso 156
    im=new();cx,cy=72,156;g=eo((f+1)/7)*(1+.16*sin(f*.9)*max(0,1-f/16));vi=1 if f<42 else cl(1-(f-42)/9)
    if f<48:   # corona de pino en el piso
        k=min(1,f/7)*vi;r=np.hypot(X-cx,(Y-cy)/.28);a=np.arctan2((Y-cy)/.28,X-cx);R=46*k;m=(abs(r-R)<4.6+1.5*np.sin(a*18+f*.1));im[grow(m)]=VD[0];im[m]=VD[1];im[m&(np.sin(a*18+f*.1)>.2)]=VD[2]
        for i in range(9):an=i*TAU/9+f*.06;x,y=cx+cos(an)*R,cy+sin(an)*R*.28;im[grow(cir(x,y,2.6))]=(30,24,40);im[cir(x,y,2.6)]=LUZ[i%5] if (i+f//4)%3 else WH
    if 8<=f<46:   # columna tibia
        d=abs(X-cx);wd=34*min(1,(f-8)/5)*vi;z=fbm(X*.10,Y*.05+f*.16,4);y1=cy-118*min(1,(f-8)/8);m=(d<wd)&(Y>y1)&(Y<cy)&(z>.50+.18*(d/np.maximum(wd,1))**2);im[m]=OO[2];im[m&(z>.60)]=OO[3];im[m&(z>.70)]=WH
    s=25*g*(vi if f>=42 else 1)
    if s>3:
        by=92+2.4*sin(f*.22)
        for i in range(3):   # vapor
            Q=[(cx+(i-1)*13+5*sin(t*6-f*.28+i*2),by-22-34*t) for t in np.linspace(0,1,40)];M=cinta_m(Q,lambda t:3.4*sin(pi*min(1,t+.08))*(1-t*.4)*min(1,g));im[grow(M)]=NV[1];im[M]=WH
        taza(im,cx,by,s,f,0,.05*sin(f*.18))
    if f in(6,7,8):estrella(im,cx,92,(44,58,30)[f-6],WH,OO[2])
    for z in range(2):
        t=f-7-z*4
        if 0<=t<12:m=abs(np.hypot(X-cx,(Y-cy)/.32)-(14+5.6*t))<4.4*(1-t/12)+.5;im[grow(m)]=RJ[1];im[m]=WH if t<5 else RJ[3]
    q=random.Random(5)
    for i in range(13):   # corazones que suben
        t0=8+q.uniform(0,26);t=(f-t0)/20;x=cx+q.uniform(-52,52)+4*sin(f*.2+i)
        if 0<t<1:corazon(im,x,140-104*t,(4.5+4*q.random())*sin(pi*min(1,t*1.1+.08))+1,RJ if i%3 else OO,.25*sin(f*.2+i))
    for i in range(12):
        t0=6+q.uniform(0,30);t=(f-t0)/16;x=cx+q.uniform(-56,56)
        if 0<t<1:estrella(im,x,144-88*t,9*sin(pi*t),WH,OO[2]) if i%2 else copo(im,x,144-88*t,6*sin(pi*t)+1,f*.1,WH,NV[1])
    if f>49:limpia(im,(f-49)/8)
    return im
HR=(18,38,60)
def uls(f):   # 280x200: cruzan tres manadas; piso 168, objetivo al centro (140)
    im=new();cy=168;cx=140
    q=random.Random(3);k_=min(1,f/8)*(1 if f<70 else cl(1-(f-70)/12))
    for lay in(0,1):   # nieve del piso
        yy=cy+6+lay*9;hh=(9+5*np.sin(X*.05+lay*2)+3*np.sin(X*.13+lay))*k_;m=(Y>yy-hh)&(Y<yy+10*k_)&(abs(X-cx)<132*k_-(Y-yy)**2*.10);im[grow(m)]=NV[0] if lay else NV[1];im[m]=NV[2] if lay==0 else WH
    nieve(im,f,46,5,0,W,0,cy+4,k_,1.9)
    def fila(t0,n,y0,s,v,x0,jefe,dy=0,sal=0):   # manada que cruza
        for i in range(n-1,-1,-1):
            x=x0+(f-t0)*v-i*s*2.05;y=y0+(i%2)*s*.42-s*.05*0
            if sal:y-=sal*sin(pi*cl((x-20)/240))
            if -s*2.4<x<W+s*2.4:
                for z in range(3):puf_=(x-s*(1.3+.6*z),y+s*(.98-.12*z)-2*((f+z*2+i)%4));m=cir(*puf_,s*(.30-.07*z)*(1-((f+z*2+i)%4)*.16));im[grow(m)]=NV[1];im[m]=WH
                reno(im,x,y,s,f,i*1.7,jefe and i==0)
    # primera: tres renos por atras · segunda: por adelante · tercera: Rodolfo jala el trineo de estrellas por el aire
    if 2<=f<48:fila(18,3,cy-24,20,8.4,cx-26,0)
    if 22<=f<66:fila(38,3,cy-24,25,9.2,cx-32,0)
    if 34<=f<86:
        t0=60;v=8.6;x=cx-18+(f-t0)*v;S=[(x-30-3.4*t,cy-62-26*sin(pi*cl((x-3.4*t-20)/250))+6*sin(t*.09-f*.4)) for t in range(90)]
        for w_,c in((15,OO[1]),(10,OO[2]),(5.5,OO[3]),(2.4,WH)):m=cinta_m(S,lambda t,w_=w_:w_*(1-t)**.7);im[m]=c
        for i in range(12):t=q.random();a=S[int(t*88)];(est5(im,a[0],a[1]+q.uniform(-20,20),6*(1-t)+2,f*.2+i,OO) if i%2 else copo(im,a[0],a[1]+q.uniform(-22,22),6,f*.1+i,WH,NV[1]))
        fila(60,2,cy-58,30,v,cx-18,1,0,26)
    for i,h in enumerate(HR):
        j=f-h;yy=cy-(34,30,44)[i];R=(66,74,112)[i]
        if j<0:continue
        pica(im,cx,yy,j,R,(FF,FF,FDO)[i],i+4,(10,11,14)[i])
        if 1<=j<16:impacto(im,cx,yy,(34,38,62)[i],j+1,(FF,FR,FDO)[i],i+2,18)
        if j<22:corona(im,cx,cy,(40,48,78)[i],j,FF,.24,(.8,.9,1.0)[i],i+3,22)
        rocio(im,cx,yy,j,(14,16,34)[i],(6,6.6,9.4)[i],i+20,26,(4,9),1.9,.17,8);chispas(im,cx,yy,j,(10,12,30)[i],(5,5.4,7.6)[i],OO,i+30,22,.2,pi,(6,13),0,10)
        for z in range((5,6,12)[i]):   # cascabeles que saltan
            a=-pi/2+(z-(5,6,12)[i]/2+.5)*.42;v_=(6,6.5,8.5)[i];x,y=cx+cos(a)*(8+v_*j),yy+sin(a)*(8+v_*j)+.32*j*j;R_=(6.5,7,9)[i]*(1-j/26)
            if R_>2.6 and y<H+8:cascabel(im,x,y,R_,j*.5+z)
        for z in range(2):
            t=j-z*3
            if 0<=t<12:m=abs(np.hypot((X-cx),(Y-cy)/.30)-(20+(8,9,12)[i]*t))<5*(1-t/12)+.5;im[grow(m)]=(AZ[1],RJ[1],OO[1])[i];im[m]=WH if t<6 else (AZ[3],RJ[3],OO[3])[i]
    if f>76:limpia(im,(f-76)/11)
    return im
FNS=dict(a=(bas,26),s=(hab,58),u=(uls,88))
if __name__=='__main__':corre('lana','navi',dict(a=9,s=10,u=10),dict(a=5,s=9,u=5))
