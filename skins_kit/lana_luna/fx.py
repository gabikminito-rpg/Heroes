"""efectos de Lana "Dulces sueños". python3 fx.py ver a|s|u cuadros"""
import sys
from anim import *
class C(L):
    def __init__(s,w,h):s.w,s.h=w,h;s.i=Image.new('RGBA',(w,h));s.d=ImageDraw.Draw(s.i)
    def e(s,x,y,rx,ry,c,rec=None):
        a0=max(0,int(x-rx)-1);b0=max(0,int(y-ry)-1);a1=min(s.w,int(x+rx)+3);b1=min(s.h,int(y+ry)+3)
        if a1<=a0 or b1<=b0:return
        yy,xx=np.mgrid[b0:b1,a0:a1];m=((xx-x)/max(.4,rx))**2+((yy-y)/max(.4,ry))**2<=1;s.i.paste((*c[:3],255),(a0,b0),Image.fromarray((m*255).astype(np.uint8)))
    def px(s,x,y,c):
        x,y=round(x),round(y)
        if 0<=x<s.w and 0<=y<s.h:s.i.putpixel((x,y),(*c[:3],255))
    def sobre(s,im,x=0,y=0):t=Image.new('RGBA',(s.w,s.h));t.paste(im,(round(x),round(y)));s.i.alpha_composite(t)
def crec(w,h,x,y,r,ang,c=ORO):   # luna creciente suelta que puede girar
    l=C(w,h);yy,xx=np.mgrid[0:h,0:w];ox,oy=cos(ang)*r*.5,sin(ang)*r*.5;m=((xx-x)**2+(yy-y)**2<=r*r)&((xx-x-ox)**2+(yy-y-oy)**2>(r*.8)**2);n=(-(xx-x)*.5-(yy-y)*.85)/r;a=np.array(l.i);a[m]=(*c[1],255);a[m&(n>.3)]=(*c[0],255);a[m&(n<-.42)]=(*c[2],255);return orilla(Image.fromarray(a,'RGBA'),(110,62,30))
CO=((150,130,240),(206,120,236),(255,160,214),ORO[1],ORO[0],BL)
def puf(l,x,y,k,s=1,n=9,sd=1):   # nubecitas que revientan
    R=random.Random(sd);P=[]
    for i in range(n):a=i*2*pi/n+R.uniform(-.2,.2);q=(6+22*eo(k))*s*R.uniform(.7,1);r=(6.5*(1-k)**.8+.6)*s*R.uniform(.7,1.1);P.append((x+cos(a)*q,y+sin(a)*q*.62-6*k,r))
    for X,Y,r in P:l.e(X+.6,Y+.8,r,r*.9,HA[1][2])
    for X,Y,r in P:l.e(X-.3,Y-.4,r*.84,r*.74,HA[1][1]);l.e(X-r*.3,Y-r*.35,r*.34,r*.26,BL)
def aroE(l,x,y,r,ry,c,w,cor=None):   # aro elíptico
    yy,xx=np.mgrid[0:l.h,0:l.w];o=((xx-x)/max(1,r))**2+((yy-y)/max(1,ry))**2;i=((xx-x)/max(.6,r-w))**2+((yy-y)/max(.6,ry-w*.7))**2;a=np.array(l.i);a[(o<=1)&(i>1)]=(*c,255);l.i=Image.fromarray(a,'RGBA');l.d=ImageDraw.Draw(l.i)
def chispas(l,x,y,k,n,r,sd=2,g=10):
    R=random.Random(sd)
    for i in range(n):
        a=R.uniform(0,6.28);v=R.uniform(.45,1)*r;X=x+cos(a)*v*eo(k);Y=y+sin(a)*v*.75*eo(k)+g*k*k;c=CO[i%6]
        if k<R.uniform(.6,1):estr5(l,X,Y,3.6*(1-k*.5),c) if i%4==0 else estre(l,X,Y,2 if k<.4 and i%2 else 1,c)
# ---------------------------------------------------------------- básico: luna bumerán. 132x88, punta en x=95, centro y=44
def basico(f):
    W_,H_=132,88;im=Image.new('RGBA',(W_,H_));X,Y=95,44
    if f<16:
        p=(f+1)/16;l=C(W_,H_);LG=18+62*eo(p);n=int(LG)
        for q,(c,w) in enumerate(((CO[0],9.5),(CO[1],7.6),(CO[2],5.4),(CO[3],3),(BL,1.3))):   # estela que crece
            for i in range(n):
                u=i/n;x=X-2-i*(1-.10*q);y=Y+sin(u*5.4-f*.75)*3.6*u;h=w*(1-u)**.62
                if x>1 and h>.5:l.r(x,y-h,x,y+h,c)
        im.alpha_composite(orilla(l.i,NO[3]));l=C(W_,H_)
        for i in range(12):
            v=(i*.0833+f*.07)%1;x=X-10-v*LG;y=Y+sin(i*2.4+v*4)*(5+13*v)
            if x>4:(estr5(l,x,y,3.4,ORO[1]) if i%4==0 else estre(l,x,y,1 if v>.5 else 2,(BL,ORO[0],CO[2])[i%3]))
        im.alpha_composite(orilla(l.i,NO[3]));im.alpha_composite(crec(W_,H_,X,Y,14.5,f*.95));l=C(W_,H_);a=f*.95;estr5(l,X+cos(a)*6,Y+sin(a)*6,4.4,BL);im.alpha_composite(orilla(l.i,(110,62,30)));return im
    k=(f-16)/10;l=C(W_,H_)
    if k<.75:aroE(l,X,Y,10+30*eo(k),(10+30*eo(k))*.94,CO[1],5*(1-k)+1);aroE(l,X,Y,7+24*eo(k),(7+24*eo(k))*.94,CO[3],3.4*(1-k)+1)
    im.alpha_composite(orilla(l.i,NO[3]));l=C(W_,H_);puf(l,X,Y+4,k,1);im.alpha_composite(orilla(l.i,HA[1][4]));l=C(W_,H_);chispas(l,X,Y,k,16,40,4)
    if k<.35:
        for i in range(8):a=i*pi/4+.3;r1=(34 if i%2 else 24)*(1-k);l.p([(X+cos(a+1.57)*3,Y+sin(a+1.57)*3),(X+cos(a)*r1,Y+sin(a)*r1),(X-cos(a+1.57)*3,Y-sin(a+1.57)*3)],BL if i%2 else ORO[0])
    im.alpha_composite(orilla(l.i,NO[3]))
    for d in(-1,1):   # la luna se parte en dos
        if k<.7:im.alpha_composite(crec(W_,H_,X+d*(5+20*k),Y-8*k+18*k*k,8*(1-k*.4),f*.9*d))
    return im
# ---------------------------------------------------------------- habilidad: luna que arrulla y espolvorea sueños. 96x120, pies en (48,112)
def cuna(f):
    W_,H_=96,120;im=Image.new('RGBA',(W_,H_));X,Y=48,112;on=eo(f/8)*(1-io((f-46)/11));sw=sin(f*.2)*5;l=C(W_,H_)
    a=np.array(l.i);yy,xx=np.mgrid[0:H_,0:W_];w=(6+18*np.clip((yy-38)/74,0,1));g=(1-np.abs(xx-X-sw*(1-(yy-38)/74))/w)*on*.27;m=(yy>36)&(yy<Y+1)&(g>0)&(BAY[yy%4,xx%4]<g);a[m]=(*ORO[0],255);m=(yy>36)&(yy<Y+1)&(g>.2)&(BAY[(yy+2)%4,xx%4]<g-.17);a[m]=(255,190,228,255);im.alpha_composite(Image.fromarray(a,'RGBA'))   # luz tramada
    if f>=8:   # aros en el piso
        for t0 in(8,18,30):
            k=(f-t0)/14
            if 0<=k<1:l=C(W_,H_);aroE(l,X,Y-1,6+27*eo(k),2+7*eo(k),CO[2] if t0!=18 else CO[3],2.4*(1-k)+1);im.alpha_composite(orilla(l.i,HA[2][4]))
    l=C(W_,H_)
    for i in range(16):   # polvo que cae
        v=(f*.045+i*.0625*3.7)%1;x=X+sw*(1-v)+(1 if i%2 else -1)*(9+11*v+3*sin(i*2.4+v*6));y=40+v*70
        if on>.4:(estr5(l,x,y,3.4,ORO[1]) if i%5==0 else estre(l,x,y,2 if i%3==0 and v<.8 else 1,(BL,CO[2],ORO[0],HA[1][3])[i%4]))
    im.alpha_composite(disuelve(orilla(l.i,NO[2]),cl(on*1.4)))
    M=crec(W_,H_,X+sw,27-10*(1-on),13,-1.05);l=C(W_,H_)   # luna dormida con gorrito
    mx,my=X+sw,27-10*(1-on);l.ln([(mx-10,my+3),(mx-8,my+4),(mx-6,my+3)],(150,84,40),1);l.px(mx-8,my+7,(230,120,140));M.alpha_composite(l.i);l=C(W_,H_);l.p([(mx-12,my-6),(mx-1,my-11),(mx+3,my-15),(mx-8,my-18),(mx-17,my-10)],NO[1]);l.p([(mx-12,my-6),(mx-7,my-9),(mx-8,my-18),(mx-17,my-10)],NO[2]);l.px(mx-6,my-13,ORO[0]);l.px(mx-10,my-11,BL);M.alpha_composite(orilla(l.i));l=C(W_,H_);l.e(mx-17,my-9,2.2,2.2,BL);[l.e(mx-12+q*3.4,my-6.5-q*1.6,1.9,1.7,NB[1]) for q in range(4)];M.alpha_composite(orilla(l.i));im.alpha_composite(disuelve(M,on))
    l=C(W_,H_)   # notas y cruces de vida
    for i in range(5):
        v=((f-9)*.03+i*.2)%1;x=X+(-1 if i%2 else 1)*(20+8*sin(v*6+i));y=98-v*62
        if 9<f-v*3<48 and v<.88:
            if i%2:nota(l,x,y,(CO[2],ORO[1])[i//2%2],i%3==0)
            else:l.r(x-1,y-4,x+1,y+4,(140,246,196));l.r(x-4,y-1,x+4,y+1,(140,246,196));l.r(x-1,y-4,x,y,(226,255,240))
    im.alpha_composite(orilla(l.i,NO[2]));return im
# ---------------------------------------------------------------- ulti: contar ovejas. 224x160, piso en (112,146); golpes en 18, 38 y 60
DIG={1:["..##..",".###..","####..","..##..","..##..","..##..","..##..","######"],2:[".####.","##..##","....##","...##.","..##..",".##...","##....","######"],3:[".####.","##..##","....##","..###.","....##","....##","##..##",".####."]}
def num(l,x,y,n,k):   # número dorado que salta
    s=4 if k<.12 else 3;w=6*s;x-=w/2;y-=4*s
    for j,r in enumerate(DIG[n]):
        for i,c in enumerate(r):
            if c=='#':l.r(x+i*s,y+j*s,x+i*s+s-1,y+j*s+s-1,ORO[0] if j<3 else ORO[1] if j<6 else ORO[2])
SHC={}
def ovS(l,x,y,f,rot=0,paso=0,ojo='ab'):   # oveja completa pegada en el lienzo de la ulti
    q=oveja(60,120,f,paso=paso,ojo=ojo);q=gira(q,rot,(60,108)).crop((28,80,92,126));l.sobre(q,x-32,y-40)
def lunaU(w,h,x,y,r,f,cara=1):
    g=lunaG(BW/2,BH/2,r,f);t=Image.new('RGBA',(w,h));t.paste(g,(round(x-BW/2),round(y-BH/2)),g);l=C(w,h)
    if cara:
        for d in(-1,1):l.ln([(x+d*r*.42-4,y+1),(x+d*r*.42-2,y+3),(x+d*r*.42+2,y+3),(x+d*r*.42+4,y+1)],(150,84,60),2);l.e(x+d*r*.62,y+r*.3,r*.12,r*.08,(255,150,160))
        l.ln([(x-3,y+r*.34),(x-1,y+r*.40),(x+2,y+r*.40),(x+4,y+r*.34)],(150,84,60),1);t.alpha_composite(l.i)
    return t
SAL=[(18,[112],1),(38,[92,134],2)]
def rebano(f):
    W_,H_=224,160;im=Image.new('RGBA',(W_,H_));G=146;on=eo(f/9)*(1-io((f-70)/14));yy,xx=np.mgrid[0:H_,0:W_]
    # noche tramada: cerrada arriba, abierta abajo para que se vean los enemigos
    d=np.hypot((xx-124)/94,(yy-50)/60);g=(1.12-d)*1.5*on*np.clip(1.25-yy/118,0,1);a=np.array(im);b=BAY[yy%4,xx%4];a[(g>b)]=(*NO[3],255);a[(g>b+.42)]=(*NO[4],255);u=(g>b)&(np.roll(b,2,1)<(yy-40)/70);a[u]=(*NO[2],255);im=Image.fromarray(a,'RGBA');l=C(W_,H_);R=random.Random(9)
    for i in range(40):
        x,y=R.uniform(40,212),R.uniform(4,84)
        if math.hypot((x-124)/92,(y-50)/56)<.95*on:q=(f*.05+R.random())%1;estre(l,x,y,(2 if i%7==0 and q<.3 else 1) if q<.6 else 0,(BL,ORO[0],HA[1][2])[i%3])
    im.alpha_composite(l.i)
    # luna: sube, mira y al final cae
    mx,my,r=112,34+30*(1-eo(f/12)),25
    if f>=48:u=(f-48)/12;my=34-7*sin(pi*cl(u*2.2))+(84*cl((u-.36)/.64)**2.2 if u>.36 else 0);r=25+9*cl(u)
    if f<60:im.alpha_composite(disuelve(lunaU(W_,H_,mx,my,r,f),cl(on*1.3)))
    # cerca blanca
    fk=eo((f-3)/7)*(1-io((f-50)/6))
    if fk>0:
        l=C(W_,H_);y0=G+20*(1-fk)
        for x in range(30,63,8):l.r(x,y0-19,x+4,y0,NB[1]);l.p([(x,y0-19),(x+2,y0-23),(x+4,y0-19)],NB[0]);l.r(x+4,y0-18,x+4,y0,NB[2])
        for y in(y0-14,y0-7):l.r(27,y,69,y+2,NB[0]);l.r(27,y+2,69,y+2,NB[2])
        [estre(l,x,y0-20,1,ORO[1]) for x in(32,48,64)];A=np.array(orilla(l.i));A[G+1:]=0;im.alpha_composite(Image.fromarray(A,'RGBA'))
    # ovejas que brincan la cerca y caen encima
    for hit,XS,n in SAL:
        for i,tx in enumerate(XS):
            t0=hit-15+(i*0);k=f-t0+(-2*i if n>1 else 0)*0
            x0=-18-i*26
            if 0<=k<15:
                if k<5:x=lerp(x0,26,k/5);y=G-abs(sin(k*1.3))*3;rot=0;ps=f*1.6
                else:u=(k-5)/10;x=lerp(26,tx,u);y=G-(sin(pi*u**.86)*(74-22*i) if u<1 else 0)-14*u;rot=26*(1-2*u);ps=2
                l=C(W_,H_);[estre(l,x-10-q*7,y-14+q*2.4*(1 if k<5 else 2),1,CO[(q+f)%6]) for q in range(1,6)] if k>=5 else None;im.alpha_composite(l.i);l=C(W_,H_);ovS(l,x,y,f,rot,ps);im.alpha_composite(l.i)
            elif 15<=k<26:u=(k-15)/11;x=tx+u*62*(1 if i==len(XS)-1 else -1.2);y=G-14-sin(pi*cl(u*1.05))*34+14*u;l=C(W_,H_);ovS(l,x,y,f,-20*sin(pi*u),2);im.alpha_composite(disuelve(l.i,1.6-1.6*u))
            j=(f-hit)/9
            if 0<=j<1:l=C(W_,H_);aroE(l,tx,G-6,8+34*eo(j),4+11*eo(j),CO[3],3*(1-j)+1);im.alpha_composite(orilla(l.i,NO[3]));l=C(W_,H_);puf(l,tx,G-10,j,1.15,sd=hit+i);im.alpha_composite(orilla(l.i,HA[1][4]));l=C(W_,H_);chispas(l,tx,G-22,j,14,44,hit+i);im.alpha_composite(orilla(l.i,NO[3]))
        j=(f-hit+6)/20
        if 0<=j<1:l=C(W_,H_);num(l,168 if n==1 else 58,46-6*eo(j*2),n,j);im.alpha_composite(disuelve(orilla(orilla(l.i,(110,62,30)),NO[4]),2.6-2.6*j))
    # tercera cuenta: tres ovejas montadas en la luna
    if 42<=f<60:
        for i,dx in enumerate((-20,0,20)):
            u=eo((f-42-i)/7);l=C(W_,H_);x=lerp((-20,112,244)[i],mx+dx,u);y=lerp((60,-20,60)[i],my-r+(6 if dx else 0)+3,u);ovS(l,x,y,f+i*7,(12,0,-12)[i],0);im.alpha_composite(l.i) if f-42-i>=0 else None
        j=(f-48)/18
        if 0<=j:l=C(W_,H_);num(l,176,44,3,j);im.alpha_composite(orilla(orilla(l.i,(110,62,30)),NO[4]))
        if f>=54:l=C(W_,H_);[l.ln([(mx+q*8,my-r-34-(q*q)%9),(mx+q*8,my-r-12)],(BL,ORO[0],CO[2])[q%3],2 if q%2 else 1) for q in range(-4,5)];im.alpha_composite(l.i)
    if f>=60:
        j=(f-60)/16;X,Y=112,G-30
        if j<1:
            l=C(W_,H_)
            if j<.2:
                for i in range(14):a=i*2*pi/14+.1;r1=(104 if i%2 else 70)*(1-j*1.5);l.p([(X+cos(a+1.57)*7,Y+sin(a+1.57)*7),(X+cos(a)*r1,Y+sin(a)*r1*.8),(X-cos(a+1.57)*7,Y-sin(a+1.57)*7)],BL if i%2 else ORO[0])
                l.e(X,Y,30*(1-j*2),28*(1-j*2),BL)
            aroE(l,X,G-6,20+86*eo(j),8+20*eo(j),CO[1],7*(1-j)+1);aroE(l,X,G-6,14+74*eo(j),6+17*eo(j),CO[3],5*(1-j)+1);n=np.array(l.i);n[G+13:]=0;im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),NO[3]))
            l=C(W_,H_);puf(l,X,G-14,j,2.3,13,5);puf(l,X,G-26,cl(j*1.15),1.5,9,8) if j<.85 else None;im.alpha_composite(orilla(l.i,HA[1][4]));l=C(W_,H_);chispas(l,X,Y,j,34,96,11,20);im.alpha_composite(orilla(l.i,NO[3]))
            if j<.8:
                for i in range(6):a=i*pi/3+.5;q=(18+66*eo(j));im.alpha_composite(crec(W_,H_,X+cos(a)*q,Y+sin(a)*q*.7+22*j*j,8*(1-j*.5),f*.6+i))
            for i,d in enumerate((-1,0,1)):   # las ovejas salen rodando
                u=cl((f-60)/13);l=C(W_,H_);ovS(l,X+d*(20+74*u),G-6-sin(pi*u)*(52 if d else 78)-(1-u)*22,f,-d*360*u if d else 0);im.alpha_composite(disuelve(l.i,2.2-2.2*u))
        l=C(W_,H_)   # queda polvo de luna y zzz
        for i in range(26):
            v=((f-60)/28+i*.039*2)%1;x=22+(i*47)%180+4*sin(v*7+i);y=30+v*100
            if (f-60)/28>v*.4 and f<86:estre(l,x,y,1 if i%3 else 2,(BL,ORO[0],CO[2],HA[1][3])[i%4])
        im.alpha_composite(disuelve(l.i,2-1.9*(f-60)/28));l=C(W_,H_)
        for i,x in enumerate((78,118,150)):
            v=(f-64-i*3)/20
            if 0<=v<1:s=5+i%2;X2,Y2=round(x+6*sin(v*6)),round(G-36-v*46);l.r(X2,Y2,X2+s,Y2+1,BL);l.r(X2,Y2+s,X2+s,Y2+s+1,BL);[l.r(X2+s-q-1,Y2+q,X2+s-q,Y2+q,BL) for q in range(1,s)]
        im.alpha_composite(disuelve(orilla(l.i,NO[2]),2.4-2.4*(f-64)/24))
    return im
F=dict(a=(basico,26),s=(cuna,58),u=(rebano,88))
if __name__=='__main__' and sys.argv[1]=='ver':
    k=sys.argv[2];Q=[int(x) for x in sys.argv[3].split(',')];z=int(sys.argv[4]);c=int(sys.argv[5]);I=[F[k][0](f) for f in Q];w,h=I[0].size;o=Image.new('RGBA',(w*z*c,h*z*-(-len(I)//c)),(120,96,96,255))
    for i,m in enumerate(I):o.alpha_composite(m.resize((w*z,h*z),0),(i%c*w*z,i//c*h*z))
    o.convert('RGB').save(f'/tmp/t/F{k}.png')
