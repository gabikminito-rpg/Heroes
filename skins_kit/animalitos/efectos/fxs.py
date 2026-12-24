import os,sys
AQ=os.path.dirname(os.path.abspath(__file__))+'/';os.environ['AQFX']=AQ;exec(open(AQ+'fxa.py').read())
Q=lambda s:PA(s)
def cen(*L):   # junta piezas
    def fn(im,j):
        for z in L:z(im,j)
    return fn
A_=lambda fn:(132,88,26,2,fn,9)
OY,UW,UH=44,248,232
ONE=lambda n,fn,w=144,h=144,c=10,ax=None,ay=None:(w,h,n,1,fn,c,ax,ay)
def UNO(n,ay,fn,w=144,h=144):return (w+8,h+OY,n,1,fn,10,None,ay+OY)
def uno(id,p,mo,H_,modo,ay,s=9,sd=1,n=7):   # habilidad a un enemigo
    f_=[F(t) for t in H_];L=f_[-1]
    def fn(im,j):
        x,y=W/2,(ay-34 if ay>100 else 76)+OY;b=(ay-3 if ay>100 else 112)+OY
        if modo=='lluvia':lluvia(im,mo,j,0,max(1,L-10),n,(x-28,x+36),b-4,p,(s*.6,s),sd,min(10,max(2,L)));[pum(im,x,y,j-t,30 if t==L else 20,p,sd+t,mo) for t in f_]
        elif modo=='zarpa':
            for q,t in enumerate(f_):zarpa(im,x,y,j-t+2,44 if t==L else 34,p,1 if q%2==0 else -1);pum(im,x,y,j-t-1,24 if t==L else 16,p,sd+t,mo) if t==L else polvo(im,x,y,j-t,14,10,40,p,sd+t,10,mo)
        elif modo=='muerde':cabeza(im,id,x,b,j,L,p,'muerde',grande='gr',salida=16);[pum(im,x,y,j-t,28,p,sd+t,mo) for t in f_]
        elif modo=='brota':
            q=random.Random(sd)
            for i in range(n):
                a=max(0,L-8)+q.uniform(-3,5);t=j-a;xx=x+(i-(n-1)/2)*62/n;hh=q.uniform(30,58)
                if 0<=t<22:k=eo(t/4)*(1-cl((t-14)/8));yy=b-hh*k*.55;c=im.copy();M_(im,mo,xx,yy,s*1.25,-pi/2+(i-(n-1)/2)*.12,p);im[int(b)+1:]=c[int(b)+1:]
            [pum(im,x,y,j-t,26,p,sd+t,mo,1,20,10) for t in f_]
        elif modo=='gira':
            g=1-cl((j-L-6)/10)
            if g>.05:R=46*g*(1-.45*cl(j/max(1,L)));orbita(im,mo,x,y,R,j,n,p,s*.8,.34,.5,False);orbita(im,mo,x,y,R,j,n,p,s*.8,.34,.5,True)
            [pum(im,x,y,j-t,28,p,sd+t,mo) for t in f_]
        elif modo=='cae':
            if j<=L:cae(im,mo,x,y+10,j,L,s*2.2,p,84,-26,0 if mo=='campana' else .35)
            elif j<L+13 and mo=='campana':M_(im,mo,x,y+6,s*2.2,.5*sin((j-L)*.9)*(1-(j-L)/14),p);[M_(im,'onda',x+q*(18+(j-L)*2),y+4,14+(j-L)*1.5,0 if q>0 else pi,p) for q in(-1,1)] if j<L+10 else 0
            [pum(im,x,y+6,j-t,32,p,sd+t,mo) for t in f_]
        elif modo=='tope':   # la cabeza cae de topetazo
            g=cab(id,'gr',1 if j<=L else 0)
            if j<=L:k=(j/L)**1.8;blit(im,g,x-24*(1-k),b-86*(1-k),1,1,0,1);(estrella(im,x+20,b-90,10,WH,p[2]) if j<2 else 0)
            elif j<L+14:u=j-L;blit(im,g,x,b-(abs(sin(u*.45))*7 if u>2 else 0),1.12 if u<3 else 1,.82 if u<3 else 1,0,1)
            for t in f_:
                pum(im,x,y+8,j-t,30,p,sd+t,mo)
                if 0<=j-t<6:[arco(im,(x+q*30,8+OY//2),(x+q*8,b),j-t,p6(p),8,2.4,t+q,6) for q in(-1,1)]
    return fn
def ulti(id,p,mo,H_,menor,modo,ay=0,s=9,sd=2,n=6,fps=20,suelo_=None,extra=None,ult=None):
    f_=[F(t,fps) for t in H_];L=f_[-1] if ult is None else F(ult,fps);men=[t for t in f_ if t!=L]
    def fn(im,j):
        b=H-30;cx=W/2;q=random.Random(sd);X_=[cx+(-1)**i*(16+ (i//2)*26)*(1 if i else 0)+q.uniform(-6,6) for i in range(max(1,len(men)))]
        if suelo_:g=gg(j,int(L+18),8,10);charco(im,cx,b,100*g,p6(p),j,40,.14,sd) if g>.05 else 0
        if extra:extra(im,j,L,b)
        for i,t in enumerate(men):
            x,y=X_[i],b-26-(i%3)*12
            if menor=='zarpa':zarpa(im,x,y,j-t+2,40,p,1 if i%2 else -1);polvo(im,x,y,j-t,14,9,36,p,sd+i,12,mo)
            elif menor=='cae':
                T=min(11,t)
                if t-T<=j<=t:cae(im,mo,x,y+8,j-t+T,T,s*1.5,p,110,-34)
                pum(im,x,y+8,j-t,24,p,sd+i,mo)
            elif menor=='cabezas':
                T=min(11,t)
                if t-T<=j<=t:k=((j-t+T)/T)**1.7;blit(im,cab(id,'gr',1),x-30*(1-k),y+24-94*(1-k),1,1,0,1)
                if 0<=j-t<8:blit(im,cab(id,'gr' if W>200 else 'ch',0),x,y+24-(8*sin(j-t)*.3 if j-t>2 else 0),1.12 if j-t<3 else 1,.82 if j-t<3 else 1,0,1)
                pum(im,x,y+8,j-t,20,p,sd+i,mo,1,16,8) if not 0<=j-t<2 else 0
            elif menor=='corre':pum(im,x,y+10,j-t,18,p,sd+i,mo,1,14,8)
            elif menor=='pum':pum(im,x,y,j-t,24,p,sd+i,mo)
        if menor=='corre':corre(im,id,j,max(0,f_[0]-14),12,b,p,9.5,sd)
        if menor=='lluvia':lluvia(im,mo,j,max(0,f_[0]-11),(men[-1] if men else L)-9,n*3,(18,W-18),b-2,p,(s*.8,s*1.3),sd,10,130)
        if modo:
            if 0<=j-L<14:pum(im,cx,b-44,j-L,52,p,sd+9,mo,1,24,22) if j-L<2 else 0
            cabeza(im,id,cx,b,L-int(round((L-j)*20/fps)) if j<L else L+int((j-L)*20/fps),L,p,modo,salida=16)
            corona(im,cx,b-2,78,j-L,p6(p),.3,.7,sd,20) if 0<=j-L<20 else 0
            polvo(im,cx,b-44,j-L-1,20,26,96,p,sd+5,30,mo,(4,8))
        else:pum(im,cx,b-40,j-L,54,p,sd+9,mo,1,24,24);corona(im,cx,b-2,80,j-L,p6(p),.3,.9,sd,20) if 0<=j-L<20 else 0
    return fn
def equipo(id,p,mo,at,sd=3):   # ulti de curar o animar: la cabezota sale atras del equipo y suelta cosas
    def fn(im,j):
        b=H-30;cx=W/2;L=F(at);N=80;g=gg(j,84,10,14)
        if g>.05:charco(im,cx,b,104*g,p6(p),j,40,.13,sd)
        k=eo((j-3)/12)*(1-cl((j-62)/12))
        if k>.03:c=im.copy();s=cab(id,'gi',1 if L-8<j<L+14 else 0);o=2*sin(j*.35);blit(im,s,cx,b+s.shape[0]*(1-k)+o,1,1+.02*sin(j*.35),0,1);im[int(b)+2:]=c[int(b)+2:]
        for q in(0,1):anillo(im,cx,b-50,j-L-q*7,15,110,p,.8)
        r=random.Random(sd)
        for i in range(26):
            t=j-r.uniform(6,46);l=r.uniform(18,30);xx=r.uniform(16,W-16);v=r.uniform(50,120);z=r.uniform(4,8)
            if 0<=t<l:k=t/l;M_(im,mo,xx+sin(t*.25+i)*5,b-6-k*v,z*min(1,.4+k*4)*(1 if k<.75 else (1-k)*4),t*.15+i,p)
    return fn
def aliada(p,mo,at,N=50,id=None):return (108,124,N,1,lambda im,j:aura(im,mo,j,N,p,F(at),id=id),10,48,116)
U=lambda n,fn,c=10:(UW,UH,n,1,fn,c,None,UH-26)
MIEL=Q('8a4a0a e8941a ffc93a fff0a8 7a4a1a');MUR=Q('3a1030 b01e4a ff4a5e ffd8dc 8468c8');LOB=Q('3a4a8a 7a92e0 ccdcff ffffff ffd23a');PIN=Q('1e4e9e 4a9ee8 a8dcff ffffff ffb04a');AJO=Q('a82a66 ff6aa0 ffb4d0 fff4f8 8ae4e0');POL=Q('2a5ea8 6ac0f0 c0f0ff ffffff c8323e');GAT=Q('b04a1a ff9a3a ffcf86 fff6e6 e85a86');NAR=Q('1a5a90 3ab4dc a0ecf4 ffffff ffd88a')
GUE=Q('9a4208 ff8a1a ffc83a fff4c0 5a3410');PUL=Q('6a1a5a e04a8a ff9ab0 ffe4e4 3a1250');ERI=Q('5a3018 b8783a f0c078 fff0d0 7ad0b0');CAB_=Q('8a1a0a e8501a ffb03a fff0b0 ffdf9a');PAN=Q('1e5a2a 5ab83a b0ec6a f4ffd8 e23a44')
CRA=Q('2a4ac8 5a9aff b8dcff ffffff c8a060');VAC=Q('8a7ab0 d8d4ec ffffff ffffff ffb4bc');FLA=Q('b02a56 ff7a86 ffb8b8 fff2ea 3a2438');LEO=Q('b0400a ff8a1a ffc04a fff2c0 c25a1c');MON=Q('8a6408 f4c81e ffe86a fffbd0 925632');VIB=Q('1e6a2a 4ac83a b0f45a f4ffd0 a48ed8');TIB=Q('123c8a 2a7ae0 7ac8ff ffffff ff6a7a');ZOR=Q('2a2ab0 4a8aff 9ae0ff ffffff ff9a52');CAP=Q('1e6ab0 5ab8f0 b0e8ff ffffff ffb82e')
KOA=Q('1e6a4e 4eb486 aee8c4 f4fff8 a9a6c2');RAN=Q('1e6a4a 4ac07a b4f09a fbffe0 ff7a9a');MAP=Q('4a5470 8c9ab8 d8e2f0 ffffff ffd24a');CON=Q('c05a7c ff9ab4 ffd4de ffffff ff8a3a');SHI=Q('b0500e ffa03a ffd890 fffbe8 e0363c')
def lengua(im,j,L):   # Mika
    k=eo(j/max(1,L)) if j<=L else 1-cl((j-L)/6)
def rodada(im,id,j,b,p):   # se hace bola y pasa rodando sin salirse de la lamina
    s=cab(id,'gr',0);x=36+min(1,j/24)*(W-72);y=b-abs(sin(j*.45))*20
    if j<2 or j>23:polvo(im,x,y-20,4,9,8,24,p,3,-4);return
    q=np.rot90(s,-(j//2)%4);blit(im,q,x,y,1,1,0,1);polvo(im,x-26,b-3,3,9,5,12,p,j,-6)
S={}
S['pip']=dict(a=A_(tajop(MAP,'lata')),s=UNO(24,68,uno('pip',MAP,'lata',[.2],'zarpa',68)),u=U(78,ulti('pip',MAP,'lata',[1,1.35,1.7,2.05,2.4,2.85],'cae','cae',0,9)))
S['nori']=dict(a=A_(proy('zana',CON,15,rec=1)),s=aliada(CON,'cora',.45,id='nori'),u=U(80,equipo('nori',CON,'zana',1.2)))
S['kiko']=dict(a=A_(proy('hueso',SHI,14,.5,tr_='pata')),s=UNO(50,70,uno('kiko',SHI,'pata',[.75],'lluvia',70,10)),u=U(74,ulti('kiko',SHI,'hueso',[.9,2.15],'cae','pasa',0,11)))
S['yuzu']=dict(a=A_(proy('yuzu',CAP,14,.5,tr_='gota')),s=UNO(54,78,uno('yuzu',CAP,'yuzu',[.6],'gira',78,10)),u=U(80,ulti('yuzu',CAP,'yuzu',[1.2,2.1,3],'cae','cae',0,12,suelo_=1)))
def siesta(im,j):   # basico de Tama: le caen hojas encima (12 de caida + 10 de final)
    x,y=W/2,H/2;q=random.Random(4)
    for i in range(7):
        t=j-i*.55;xx=x+(i-3)*9;yy=y+q.uniform(-10,14)
        if 0<=t<=9:k=(t/9)**1.4;M_(im,'hoja',xx-18*(1-k)+sin(t*.8+i)*5*(1-k),yy-84*(1-k),9,.9+sin(t*.6+i)*.7,KOA)
    zarpa(im,x,y,j-10,38,KOA,1);pum(im,x,y,j-12,28,KOA,3,'hoja')
S['tama']=dict(a=(240,240,22,1,siesta,8,120,120),s=UNO(24,116,uno('tama',KOA,'hoja',[.2],'zarpa',116)),u=U(78,ulti('tama',KOA,'zeta',[1.25,1.95,2.65],'cabezas','cae',0,10)))
S['mika']=dict(a=A_(proy('burb',RAN,14,.2,tr_='gota')),s=aliada(RAN,'nenu',.6,id='mika'),u=U(74,ulti('mika',RAN,'gota',[1.35],'pum','cae',0,9,suelo_=1)))
S['sora']=dict(a=A_(proy('colmi',TIB,14,rec=.1,tr_='gota')),s=UNO(50,122,uno('sora',TIB,'gota',[.8],'muerde',122)),u=U(76,ulti('sora',TIB,'gota',[1.1,1.7,2.2,2.9],'pum','brota',0,9,suelo_=1,extra=lambda im,j,L,b:[M_(im,'aleta',W/2+cos(j*.16+i*TAU/3)*(86-j*1.0),b+sin(j*.16+i*TAU/3)*12,13,0,TIB) for i in range(3)] if 6<j<L-12 else 0)))
S['rin']=dict(a=A_(proy('flama',ZOR,15,.5)),s=UNO(34,72,uno('rin',ZOR,'flama',[.5],'gira',72,10)),u=U(82,ulti('rin',ZOR,'flama',[1.4,1.8,2.2,2.6,3],'cae','muerde',0,11)))
S['thordis']=dict(a=A_(proy('@thordis',CRA,14,cabz='thordis',tr_='rayito')),s=UNO(38,70,uno('thordis',CRA,'rayito',[.36],'tope',70,8)),u=U(72,ulti('thordis',CRA,'rayito',[1.3,1.9,2.5],'cabezas','pasa',0,11)))
S['zenobia']=dict(a=A_(proy('campana',VAC,14,.3,tr_='gota')),s=UNO(36,124,uno('zenobia',MIEL,'campana',[.7],'cae',124,9)),u=U(80,ulti('zenobia',VAC,'gota',[1.4,1.8,2.2,2.6,3.1],'corre','cae',0,10,suelo_=1)))
S['cipria']=dict(a=A_(proy('pluma',FLA,16,rec=1)),s=aliada(FLA,'pluma',.6,id='cipria'),u=U(84,equipo('cipria',FLA,'pluma',1.2)))
S['apolonia']=dict(a=A_(proy('sol',LEO,14,.3)),s=UNO(42,122,uno('apolonia',LEO,'sol',[.52],'zarpa',122)),u=U(80,ulti('apolonia',LEO,'sol',[1,1.5,2,2.6],'zarpa','muerde',0,9)))
S['adama']=dict(a=A_(proy('platano',MON,14,.7)),s=UNO(54,126,uno('adama',MON,'platano',[.6],'lluvia',126,11,n=9)),u=U(78,ulti('adama',MON,'platano',[.6,1.1,1.7],'lluvia','cae',0,10,n=8)))
S['susanoa']=dict(a=A_(tajop(VIB,'colmi')),s=UNO(26,72,uno('susanoa',VIB,'colmi',[.12,.47],'zarpa',72)),u=U(80,ulti('susanoa',VIB,'colmi',[.9,1.25,1.6,1.95,2.3,2.9],'cabezas','muerde',0,9)))
def pulpo(im,j):   # basico de Lienza: tentaculos que salen de un charco de tinta
    b=262-8;g=gg(j,44,5,8)
    if g>.05:charco(im,W/2,b,96*g,p6([PUL[4],PUL[0],PUL[1],PUL[2]]),j,40,.14)
    q=random.Random(4)
    for i in range(7):
        t=j-2-i*.7;k=eo(t/8)*(1-cl((t-26)/9)) if t>0 else 0;xx=W/2+(i-3)*25;hh=q.uniform(88,150)*k
        if hh<4:continue
        P_=[(xx+sin(u*3.2+j*.28+i)*(6+16*u)*(1 if i%2 else -1),b-hh*u) for u in np.linspace(0,1,14)];m=path(P_,11,3);c=im.copy();im[grow(grow(m))]=OS;im[m]=PUL[1];im[m&~sft(m,3,0)]=PUL[2]
        for z in range(1,12,2):x,y=P_[z];im[cir(x-3,y,max(1,3.4-z*.2))&m]=PUL[3]
        im[int(b)+1:]=c[int(b)+1:]
    pum(im,W/2,b-86,j-12,46,PUL,3,'gota')
S['lienza']=dict(a=ONE(44,pulpo,288,288,10,144,262),s=UNO(34,78,uno('lienza',PUL,'gota',[.4],'muerde',78)),u=U(82,ulti('lienza',PUL,'gota',[.8,1.4,2,2.9],'pum','muerde',0,9,suelo_=1)))
S['centella']=dict(a=ONE(34,lambda im,j:[zarpa(im,W/2+(-1)**i*8,H/2+(i%3-1)*8,j-i*5,32,GUE,1 if i%2 else -1,T=9) for i in range(5)] and pum(im,W/2,H/2,j-25,24,GUE,3,'rayito'),136,120,10,68,60),s=UNO(20,122,uno('centella',GUE,'rayito',[.05],'zarpa',122)),u=U(78,ulti('centella',GUE,'rayito',[.6,.9,1.2,1.5,1.8,2.1,2.7],'zarpa','pasa',0,9)))
S['atena']=dict(a=A_(proy('pua',ERI,15,rec=1)),s=U(52,ulti('atena',ERI,'pua',[.3,.55,.8,1.05,1.3],'pum',None,0,9,extra=lambda im,j,L,b:rodada(im,'atena',j,b,ERI) if j<26 else 0)),u=U(84,ulti('atena',ERI,'pua',[1.3,1.6,1.9,2.2,2.8],'lluvia','cae',0,11,n=8)))
S['lubu']=dict(a=A_(tajop(CAB_,'herra')),s=U(60,ulti('lubu',CAB_,'herra',[.2,.4,.6,.8,1,1.5],'cae',None,0,9)),u=U(72,ulti('lubu',CAB_,'herra',[.4,.75,1.1,1.45,1.8,2.45],'corre','pasa',0,9)))
S['kagura']=dict(a=A_(proy('bambu',PAN,14,.6,tr_='hoja')),s=U(54,ulti('kagura',PAN,'bambu',[.7,.85,1,1.15,1.3,1.45],'cae',None,0,9)),u=U(80,ulti('kagura',PAN,'bambu',[.8,1.2,1.6,2,2.4,2.9],'cabezas','cae',0,10)))
def rayo_miel(im,j):   # Mary: chorro de miel
    b=187;L=F(.45);x=W/2
    if j<L+12:
        k=cl((j-L+5)/5);w=17*(1-cl((j-L-2)/11))
        if k>0 and w>1:beam(im,x,w,0,b*k,j,[MIEL[0],MIEL[0],MIEL[1],MIEL[2],MIEL[3],WH])
    if j>L:g=1-cl((j-L-14)/12);charco(im,x,b,54*g,p6(MIEL),j,40,.17) if g>.05 else 0
    if j<L+3:orbita(im,'hex',x,26,20,j,6,MIEL,7,.3,.4)
    q=random.Random(5)
    for i in range(12):t=j-4-q.uniform(0,16);xx=x+q.uniform(-44,44);v=q.uniform(.16,.3);y=30+q.uniform(0,40)+t*3+v*t*t;(M_(im,'gota',xx,y,q.uniform(3,5.5),0,MIEL) if t>0 and y<b-3 else None)
    pum(im,x,b-26,j-L,34,MIEL,3,'hex')
def panal(im,j):   # escenario de Mary (15 cps): panal redondo que late detras de ella
    g=gg(j,70,8,10);q=random.Random(2)
    for a in range(-6,7):
        for c in range(-4,5):
            x,y=W/2+a*24+(c%2)*12,84+c*21;d=np.hypot(x-W/2,(y-84)*1.05)/92;su=q.random();z=cl(g*1.9-d*.9)
            if d>1.18 or d>.86 and su<.55:continue
            if z>.05:
                k=.5+.5*sin(j*.22-d*5);M_(im,'hex',x,y,12.6*z*(1 if d<.86 else .72),0,[(150,84,12),(232,150,28),(255,196,58),(255,240,170)] if k>.72 else [(120,66,10),(206,124,20),(240,166,40),(255,214,110)])
def enjambre(im,j):   # 30 cps
    f_=[F(t,30) for t in(1.32,1.78,2.25,3.28)];q=random.Random(6);b=H-26
    for i in range(16):
        a=q.uniform(6,70);u=(j-a)/34;yy=q.uniform(26,130);d=1 if i%2 else -1
        if 0<=u<1 and j<92:x=W/2-d*(W/2-17)+d*u*(W-34);blit(im,cab('mary','ch',i%3==0),x,yy+sin(u*14+i)*16,1,1,d<0)
    for n,t in enumerate(f_[:3]):zarpa(im,W/2+(n-1)*46,84,j-t+3,48,MIEL,1 if n%2 else -1,1,20,34);pum(im,W/2+(n-1)*46,84,(j-t)//2 if j>=t else -1,26,MIEL,n,'gota')
    L=f_[3];cabeza(im,'mary',W/2,b+4,(j-L)//2+40,40,MIEL,'cae',salida=16)
    e=(j-L)//2 if j>=L else -1
    if 0<=e<20:corona(im,W/2,b,82,e,p6(MIEL),.3,.9,3,20);polvo(im,W/2,b-50,e,20,30,130,MIEL,5,30,'hex',(5,10));pum(im,W/2,b-50,e,60,MIEL,8,'hex') if e<2 else 0
S['mary']=dict(a=A_(proy('gota',MIEL,14,.3,tr_='hex')),s=(128,208,44,1,rayo_miel,10,64,190),b=(288,176,70,1,panal,10,144,92),u=(288,176,140,1,enjambre,12,144,92))
def rs(k):return lambda im,j:(zarpa(im,W/2,H/2,j,50,MUR,1 if k%2 else -1,1 if k<3 else 2,20,40,(.62,-.5,1.1)[k-1]),[M_(im,'murci',W/2+cos(z+k)*(12+j*2.6),H/2+sin(z+k)*(10+j*2.1),7*(1-j/34),j*.35+z,MUR) for z in np.arange(0,TAU,TAU/6)] if 3<j<32 else 0)
def luna_roja(im,j):
    g=gg(j,70,10,10)
    if g>.05:r=62*g;m=cir(W/2,80,r);im[grow(m)]=(60,6,24);im[m]=(150,18,40);im[cir(W/2-4,76,r*.86)]=(204,34,52);[im.__setitem__(cir(W/2+a,80+b,c*g),(150,18,40)) for a,b,c in((-22,-14,9),(18,10,12),(4,-34,6),(-10,26,7))]
    for i in range(14):a=i*TAU/14+j*.05;M_(im,'murci',W/2+cos(a)*118*g,82+sin(a)*46*g,7*g+.1,j*.3+i,[(24,10,34),(64,46,94),(94,70,130),(160,130,200)])
def vampi(im,j):
    f_=[F(t,30) for t in(1.17,1.33,1.5,1.67,1.83,2,2.17,2.33)];L=F(2.97,30)
    for n,t in enumerate(f_):x,y=W/2+(-1)**n*(14+n*11),86+((n*29)%50-25);zarpa(im,x,y,(j-t)*.7+2 if j>=t-2 else -1,46,MUR,1 if n%2 else -1,1,14,30,(.62,-.4,1.0)[n%3]);polvo(im,x,y,(j-t)//2 if j>=t else -1,12,8,34,MUR,n,6,'murci',(5,8))
    cabeza(im,'rider',W/2,H-24,(j-L)//2+40,40,MUR,'muerde',salida=16);e=(j-L)//2 if j>=L else -1
    if 0<=e<24:tajo(im,('line',10,150,278,30),e,24,T5(MUR),62,5,.4,1.4,3,30,30,.1) if e<14 else 0;polvo(im,W/2,90,e,22,30,140,MUR,5,10,'murci',(6,10))
S['rider']=dict(a=A_(tajop(MUR,'murci')),s1=(160,160,33,1,rs(1),11,80,80),s2=(160,160,33,1,rs(2),11,80,80),s3=(160,160,33,1,rs(3),11,80,80),b=(288,176,70,1,luna_roja,10,144,92),u=(288,176,138,1,vampi,12,144,92))
def aullido(im,j,L,b):
    if j<L-10:blit(im,cab('lana','gr',1),34,b-(3 if j%8<4 else 0),1,1,0,1)
    for i in range(9):t=j-4-i*6;(M_(im,'onda',48+t*7,b-46,16+t*1.6,0,LOB) if 0<=t<22 and t+4+i*6<L-8 else 0)
    g=gg(j,86,10,10);m=0
S['lana']=dict(a=A_(proy('luna',LOB,15,.5,tr_='estre')),s=aliada(LOB,'luna',.55,58,'lana'),u=U(88,ulti('lana',LOB,'estre',[.9,1.9,3],'zarpa','muerde',0,9,extra=aullido)))
S['brisa']=dict(a=A_(proy('pez',PIN,15,rec=1,tr_='gota')),s=(136,128,66,1,lambda im,j:([tornado(im,W/2,120,100*gg(j,66,8,10),26,j,[PIN[0],PIN[0],PIN[1],PIN[2],PIN[3],WH],7,gg(j,66,8,10))],orbita(im,'pez',W/2,76,42,j,5,PIN,8,.2,.45),[pum(im,W/2,74,j-F(t,33),20,PIN,k,'copo') for k,t in enumerate((.36,.72,1.08))]),11,None,120),u=(UW,UH,156,1,ulti('brisa',PIN,'pez',[1.2,1.62,2.05,2.47,2.9,3.44],'corre','pasa',0,10,fps=33,suelo_=1),12,None,UH-26))
S['astra']=dict(a=A_(proy('burb',AJO,15,.2)),s=UNO(54,128,uno('astra',AJO,'burb',[.67],'cae',128,9)),u=U(88,ulti('astra',AJO,'burb',[1.9,2.2,2.5,2.8,3.1,3.4],'pum','brota',0,10,extra=lambda im,j,L,b:(vortice(im,W/2,b-34,64,j,[AJO[0],AJO[1],AJO[2],AJO[3],AJO[4],AJO[0]],.6,gg(j,int(L+4),12,6)) ,orbita(im,'burb',W/2,b-36,92,j,7,AJO,9,.12,.5)) if j<L+2 else 0)))
def garras(im,j):zarpa(im,84,66,j,42,POL,1);pum(im,84,66,j-4,26,POL,3,'copo')
S['garra']=dict(a=(144,128,26,1,garras,10,82,66),s=UNO(56,126,uno('garra',POL,'hielo',[.2,.65,1.05],'brota',126,11)),u=U(88,ulti('garra',POL,'copo',[.45,.95,1.45,2.3],'zarpa','brota',0,10)))
S['ovillo']=dict(a=A_(proy('estam',GAT,15,.5)),s=UNO(74,72,lambda im,j:(uno('ovillo',GAT,'estam',[.2,1.15],'zarpa',72)(im,j),[im.__setitem__(grow(m),GAT[0]) or im.__setitem__(m,GAT[4]) for m in [path([(W/2+cos(a*.9+k)*36*(1 if j<60 else 1-(j-60)/14),OY+76+k*11+sin(a*.9+k)*7) for a in range(0,max(2,int(min(9,(j-24)*.8))))],1.3) for k in(-2,-1,0,1,2)] if m.any()] if j>25 else 0)),u=U(88,ulti('ovillo',GAT,'estam',[1.4,2.55],'lluvia','cae',0,10,n=8)))
def estoc(n):   # cuerno de agua
    def fn(im,j):cx,cy=112,64;punta(im,(8,cy+10),(cx+30,cy-4),j,14,T5(NAR),30,3);(M_(im,'cuerno',cx-20+min(j,3)*12,cy-1,19,-.12,NAR) if j<8 else 0);pum(im,cx+18,cy,j-2,24,NAR,2,'gota')
    return fn
S['brigid']=dict(a=(192,128,24,1,estoc(24),8,112,64),s=(208,168,62,1,lambda im,j:[(punta(im,(10,60+k*22),(150,96-k*8),j-F(t)+2,14,T5(NAR),26,k),M_(im,'cuerno',112+min(3,j-F(t)+2)*9,94-k*7,15,(.25,.0,-.2)[k],NAR) if -2<=j-F(t)<6 else 0,pum(im,112,84,j-F(t),30 if k==2 else 20,NAR,k,'gota')) for k,t in enumerate((.1,.97,1.72))],10,112,92),u=U(80,ulti('brigid',NAR,'gota',[.25,.4,.55,.7,.85,1,1.15,1.3,2.25],'zarpa','brota',0,8,suelo_=1)))
RES=(110,56,24)
def rueda(t):
    id,z=t;w,h,n,k,fn,c=S[id][z][:6];ax,ay=(S[id][z]+(None,None))[6:8];size(w,h);fr=[]
    for j in range(n):
        im=new();fn(im,j)
        fr.append(im)
    R=resplandor(fr,RES) if (w,h)!=(132,88) else resplandor(fr,(110,40));A=np.zeros((h*-(-n//c),w*c,4),np.uint8)
    if z!='b':   # se va aclarando completo; antes se deshacia en puntitos
        for j in range(max(0,n-6),n):R[j][...,3]=(R[j][...,3].astype(float)*(n-j)/7).round().astype(np.uint8)
    for i,q in enumerate(R):A[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=q
    im=Image.fromarray(A);im=im.resize((im.width*k,im.height*k),0) if k>1 else im;p=os.environ.get('SAL',AQ+'sal_fx/')+f'px_{id}_animal_{z}.webp';im.save(p,lossless=True,quality=80,method=4)
    if k==1:json.dump([w,h,w//2 if ax is None else ax,h//2 if ay is None else ay,n,c],open(p[:-4]+'json','w'))
    m=8 if w*8<=1900 else 1900//w;o=Image.new('RGB',(w*m,h),(86,92,120))
    ks=[int((q+.6)*n/m) for q in range(m)]
    for q,j in enumerate(ks):g=Image.fromarray(R[min(n-1,j)]);o.paste(g,(q*w,0),g);ImageDraw.Draw(o).text((q*w+2,1),f'{id} {z}{j}',fill='yellow')
    o.save(f'{AQ}../cuadros/fotos/v_{id}_{z}.png');return f'{id} {z} {w*k}x{h*k} n{n} {os.path.getsize(p)//1024}KB'
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='*' else list(S);zs=sys.argv[2] if len(sys.argv)>2 else None;L=[(i,z) for i in ids for z in S[i] if not zs or z in zs.split(',')]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(rueda,L):print(r,flush=True)
