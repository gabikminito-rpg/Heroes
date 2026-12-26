JM={k:Q(v) for k,v in dict(dakota='5a3a14 c89a40 f0d080 fff6d0 2a2434',solenne='1e5a34 4ab464 a4ec9a f4ffe0 ffd45a',aramis='343a48 7a8498 b8c2d4 ffffff ffb43c',lupa='24488a 5a90e0 a8ccff ffffff 7a3ac0',hoplita='5a3014 b8743a f0b878 fff0d0 ffb43c',cosmo='1e6a24 5ad048 b4ff84 f8ffe0 ffe14a',morgana='8a3a08 ff8a1e ffc44a fff4b8 5aa83a',melodia='3a1e6a 7a4ac0 b48af0 f4e8ff 8ee05a',ancla='1e4a2a 4a8a50 94cc78 ecffd0 3c9c8c',bigotes='34542a 7aa862 bce09c f8ffe8 e88a9a',estoque='6e5c38 c8b88c f0e6c8 fffdf4 ffd45a',aurelia='1a3a8a 4a8cf0 a0ccff ffffff ffb43c',roxy='6a0c1e e0303c ff8a6a fff0d0 ffb43c',lumina='a8480c ff9a1e ffd84a fffbd0 ff6a2a',cronia='1c1630 5a4a90 a088f0 f4ecff c8d4e8',tomo='6a3a0c e0a020 ffdc50 fffbd0 ff4a5a',vesper='2a1030 8a1e44 f04a6a ffe0e8 4a2c5c',dojo='6a78a8 b8c4e8 e8eeff ffffff ff9ab8',cromo='344054 7a8ca8 c4d4ec ffffff 4af0ff',arcana='4a1e7a 9a4ae0 d09aff fbf0ff f0d8ff',flecha='4a78b0 98c4f0 d8ecff ffffff 8cb4e0',reloja='2a5a1e 68b444 b0ec80 faffe0 ffd24a',coral='7a1c40 e0507c ff9ab4 fff0f4 ffffff',circa='7a1a64 e84aa8 ff9ad8 ffffff ffe14a',brasa='3a2430 e0501a ffa42a fff4a8 4e4450',chispa='24522c 5ab060 b0f090 fbffe0 5ad8ff').items()}
JUG.update(JM);TE.update({i:[p[0],p[1],p[2],p[3]] for i,p in JM.items()});SKD=lambda i:'monstruo' if i in JM else 'fruta'
def m_cuervo(im,x,y,s,a,p):
    f=.2+.9*abs(sin(a*2.5+x*.1));c=(38,32,48);l=(84,76,110)
    for q in(-1,1):m=pm([(x-s*.15,y),(x+q*s*.7,y-s*f),(x+q*s*1.35,y-s*f*.55),(x+q*s*.9,y-s*.05),(x+q*s*.4,y+s*.22)]);im[grow(m)]=OS;im[m]=c;im[m&~sft(m,0,2)]=l
    m=cir(x,y,s*.42,.8)|cir(x+s*.42,y-s*.2,s*.27);im[grow(m)]=OS;im[m]=c;im[pm([(x+s*.6,y-s*.3),(x+s*1.05,y-s*.1),(x+s*.6,y-s*.02)])]=(255,180,60);im[cir(x+s*.46,y-s*.26,max(.7,s*.08))]=(255,90,80)
def m_paja(im,x,y,s,a,p):
    for k in(-.5,0,.5):q=line(*[tuple(z) for z in tr([(-1,k),(1,k*.4+.1)],a,s,x,y)],max(.7,s*.12));im[grow(q)]=p[0];im[q]=p[2] if k else p[3]
def m_vibora(im,x,y,s,a,p):
    c=x-s*.9
    P_=[tr([(u,sin(u*3.4+a*2)*.42)],0,s,x,y)[0] for u in np.linspace(-1.3,.9,12)];m=path(P_,s*.34,s*.2);h=cir(*P_[-1],s*.42,.8);im[grow(m|h)]=OS;im[m]=p[1];im[m&~sft(m,0,2)]=p[2];im[h]=p[1];ex,ey=P_[-1];im[cir(ex+s*.1,ey-s*.12,max(.8,s*.12))]=(255,225,74);q=line((ex+s*.4,ey+s*.05),(ex+s*.8,ey+s*.1),max(.6,s*.06));im[q]=(255,80,110)
def m_roca(im,x,y,s,a,p):
    P_=[(cos(k*TAU/8)*(1,.82,1.05,.9,1,.84,1,.92)[k],sin(k*TAU/8)*(.95,1,.86,1,.9,1.02,.84,1)[k]) for k in range(8)];m=pm(tr(P_,a,s,x,y));gordo(im,m,p,max(1,int(s*.2)))
    if s>5:im[path(tr([(-.3,-.5),(0,-.05),(.35,.05)],a,s,x,y),max(.6,s*.07))&m]=p[0]
def m_rlava(im,x,y,s,a,p):
    m_roca(im,x,y,s,a,Q('2a2230 4e4450 746878 9a8ca0'));m=cir(x,y,s*.8)
    for P_ in([(-.6,-.3),(-.1,-.1),(.1,-.6)],[(-.2,.6),(.2,.15),(.7,.2)]):q=path(tr(P_,a,s,x,y),max(1,s*.15))&m;im[q]=(255,122,30);im[path(tr(P_,a,s,x,y),max(.5,s*.06))&m]=(255,236,120)
def m_ojo(im,x,y,s,a,p):
    m=cir(x,y,s,.86);im[grow(m)]=OS;im[m]=(222,230,248);im[cir(x-s*.1,y-s*.12,s*.8,.86)]=WH;u=(cos(a)*s*.25,sin(a)*s*.18);im[cir(x+u[0],y+u[1],s*.52)]=(122,58,192);im[cir(x+u[0],y+u[1],s*.28)]=OS;im[cir(x+u[0]-s*.18,y+u[1]-s*.2,max(.8,s*.14))]=WH
def m_ovni(im,x,y,s,a,p):
    o=sin(a)*s*.12;m=cir(x,y-s*.35+o,s*.62);im[grow(m)]=OS;im[m]=(180,240,255);im[cir(x-s*.2,y-s*.55+o,s*.2)]=WH;im[cir(x,y-s*.25+o,s*.28)]=(110,214,84);m=cir(x,y+s*.12+o,s*1.35,.34);im[grow(m)]=OS;im[m]=(150,162,190);im[m&(Y<y+o+s*.06)]=(214,224,244)
    for k in(-.8,0,.8):im[cir(x+k*s,y+s*.2+o,max(.8,s*.13))]=((255,225,74),(255,120,140))[int(a*3+k*2)%2]
def m_pocion(im,x,y,s,a,p):
    n=pm(tr([(-.24,-1.1),(.24,-1.1),(.24,-.4),(-.24,-.4)],a*.25,s,x,y));b=cir(*tr([(0,.25)],a*.25,s,x,y)[0],s*.76);im[grow(n|b)]=OS;im[n]=(214,236,248);im[b]=(142,224,90);im[b&~sft(b,-1,-2)]=(74,150,50);im[cir(x-s*.28,y,max(1,s*.2))]=WH;c=pm(tr([(-.32,-1.4),(.32,-1.4),(.32,-1.05),(-.32,-1.05)],a*.25,s,x,y));im[grow(c)]=OS;im[c]=(160,104,60)
def m_mano(im,x,y,s,a,p):   # mano que sale de la tierra
    m=pm(tr([(-1.3,-.36),(0,-.4),(0,.4),(-1.3,.36)],a,s,x,y))|cir(x,y,s*.52)
    for k in(-.42,-.14,.14,.42):P_=tr([(.3,k),(1.15-abs(k)*.4,k*1.5)],a,s,x,y);m|=path(P_,s*.15,s*.12)
    m|=path(tr([(0,-.3),(.35,-.85)],a,s,x,y),s*.15,s*.12);gordo(im,m,p,max(1,int(s*.12)))
def m_venda(im,x,y,s,a,p):
    P_=tr([(u,sin(u*2.6+a)*.4) for u in np.linspace(-1.5,1.5,10)],a*.3,s,x,y);m=path(P_,s*.3,s*.26);im[grow(m)]=OS;im[m]=p[2];im[m&~sft(m,0,-2)]=p[1]
    for k in(2,5,8):im[cir(*P_[k],max(.6,s*.08))]=p[0]
def m_trid(im,x,y,s,a,p):
    m=path(tr([(-1.5,0),(.9,0)],a,s,x,y),max(1,s*.11));m|=path(tr([(.2,-.55),(.35,-.6),(.95,-.55)],a,s,x,y),max(1,s*.11))|path(tr([(.2,.55),(.35,.6),(.95,.55)],a,s,x,y),max(1,s*.11))|path(tr([(.2,-.55),(.2,.55)],a,s,x,y),max(1,s*.11))
    for k in(-.55,0,.55):m|=pm(tr([(.8,k-.22),(1.4,k),(.8,k+.22)],a,s,x,y))
    im[grow(m)]=OS;im[m]=p[1];im[m&~sft(m,0,1)]=p[2]
def m_guada(im,x,y,s,a,p):
    m=path(tr([(-1,1),(.5,-.8)],a,s,x,y),max(1,s*.1));im[grow(m)]=OS;im[m]=(122,82,48);h=pm(tr([(.4,-1),(1.0,-.7),(1.35,0),(1.3,.7),(1,.1),(.55,-.35),(.2,-.55)],a,s,x,y));im[grow(h)]=OS;im[h]=(200,212,232);im[h&~sft(h,2,-1)]=WH
def m_moneda(im,x,y,s,a,p):f=max(.25,abs(cos(a)));m=((X-x)/(s*f))**2+((Y-y)/s)**2<1;gordo(im,m,Q('8a5a08 f0b01e ffe05a fffbd0'),max(1,int(s*.16)));im[(((X-x)/(s*f*.35))**2+((Y-y)/(s*.5))**2<1)]=(200,134,16)
def m_gema(im,x,y,s,a,p):
    c=((Q('8a0e2e ff4a6a ffa0b0 ffffff')),(Q('0e4a8a 4aa8ff b0e0ff ffffff')),(Q('0e6a3a 3ad884 b0ffd0 ffffff')))[int(abs(x*3+a))%3];m=pm(tr([(-.6,-.7),(.6,-.7),(1,-.15),(0,1),(-1,-.15)],a*.3,s,x,y));gordo(im,m,c,max(1,int(s*.2)))
def m_tuerca(im,x,y,s,a,p):
    m=cir(x,y,s*.78)
    for k in range(6):m|=cir(x+cos(a+k*pi/3)*s*.84,y+sin(a+k*pi/3)*s*.84,s*.28)
    m&=~cir(x,y,s*.34);gordo(im,m,p,max(1,int(s*.14)))
def m_nieve(im,x,y,s,a,p):gordo(im,cir(x,y,s),p,max(1,int(s*.22)));im[cir(x-s*.3,y-s*.35,max(1,s*.26))]=WH
def m_tent(im,x,y,s,a,p):   # tentaculo, punta hacia a
    P_=tr([(u*2.2-1,sin(u*3+x*.2)*.35*u) for u in np.linspace(0,1,10)],a,s,x,y);m=path(P_,s*.5,s*.14);im[grow(m)]=OS;im[m]=p[1];im[m&~sft(m,2,0)]=p[2]
    for k in(1,3,5):im[cir(P_[k][0]+s*.12,P_[k][1],max(.7,s*(.16-k*.015)))&m]=p[3]
def m_globo(im,x,y,s,a,p):
    c=(Q('8a1030 ff4a5a ff9aa0 ffffff'),Q('1e4a9a 4a9aff a8d4ff ffffff'),Q('9a6a08 ffcc2a fff08a ffffff'),Q('7a1a6a ff6ac8 ffb4e4 ffffff'))[int(abs(x*1.7+y*.9))%4];q=path([(x,y+s),(x+s*.25,y+s*1.5),(x,y+s*2)],.6);im[q]=p[0];m=cir(x,y,s,1.14);gordo(im,m,c,max(1,int(s*.18)));im[pm([(x,y+s*1.05),(x-s*.22,y+s*1.4),(x+s*.22,y+s*1.4)])]=c[1]
def m_tabla(im,x,y,s,a,p):m=pm(tr([(-1,-.3),(1,-.3),(1,.3),(-1,.3)],a,s,x,y));gordo(im,m,p,1)
MO.update({'dakota':('cuervo','paja'),'solenne':('vibora','estre'),'aramis':('roca','roca'),'lupa':('ojo','estre'),'hoplita':('cuerno','roca'),'cosmo':('ovni','estre'),'morgana':('%morgana','flama'),'melodia':('pocion','burb'),'ancla':('burb','gota'),'bigotes':('%bigotes','cora'),'estoque':('venda','estre'),'aurelia':('%aurelia','flama'),'roxy':('trid','flama'),'lumina':('flama','estre'),'cronia':('guada','luna'),'tomo':('moneda','gema'),'vesper':('murci','gota'),'dojo':('%dojo','nube'),'cromo':('tuerca','rayito'),'arcana':('gota','burb'),'flecha':('nieve','copo'),'reloja':('tuerca','estre'),'coral':('%coral','gota'),'circa':('globo','estre'),'brasa':('rlava','flama'),'chispa':('rayito','estre')})
_g0=dict(dakota=.2,vesper=.2,cosmo=.1,lupa=.2,hoplita=0,roxy=0,solenne=.1,circa=.1,melodia=.4,bigotes=.5)
for i in JM:S[i]=dict(a=BA(i,**({'g':_g0[i]} if i in _g0 else {})))
for i,a,b,m1,m2 in(('melodia',.5,1.3,'pocion','pocion'),('bigotes',.7,1.1,'cora','mano'),('lumina',.6,1.2,'flama','flama'),('solenne',.6,1.4,'vibora','vibora')):AY(i,a,m1);EQ(i,b,m2)
AY('hoplita',.7,'cuerno');AY('aurelia',.45,'flama')
H1('dakota',[.8],'lluvia',mo='cuervo',s=12,n=8);UL('dakota',[1.2,1.4,1.6,1.8,2,2.6],'lluvia','cae',mo='cuervo',s=10,n=7)
H1('aramis',[.15,.5],'cae',mo='roca',s=9);UL('aramis',[.75,1,1.25,1.5,1.75,2],'cae','cae',mo='roca',s=11)
def rayo_ojo(im,j):   # el ojo se abre y dispara un rayo
    y=74+OY;p=JM['lupa'];L=F(.9);x=W/2;k=eo(j/6)*(1-cl((j-L-14)/6))
    if L-3<=j<L+10:beam(im,x,13*(1-cl((j-L-3)/8))+3,24,y+18,j,[p[0],p[0],p[1],p[2],p[3],WH])
    if k>.05:M_(im,'ojo',x,24-10*(1-k),17*k,pi/2,p)
    pum(im,x,y+6,j-L,30,p,3,'estre')
S['lupa']['s']=UNO(48,74,rayo_ojo);UL('lupa',[1.4,1.9,2.5],'cae','cae',mo='ojo',s=11)
UL('hoplita',[.95,1.45,1.95,2.45,3.05],'corre','cae',s=10)
def abduce(im,j):   # el ovni baja, alumbra y se va
    y=74+OY;p=JM['cosmo'];L=F(.7);x=W/2;k=eo(j/8);v=cl((j-L-12)/9);yy=20-34*(1-k)-46*v
    if 7<=j<L+12:
        w=26*cl((j-7)/3);m=pm([(x-9,yy+6),(x+9,yy+6),(x+w,y+32),(x-w,y+32)]);im[grow(m)]=p[1];im[m]=p[2] if j%4<2 else p[3]
        for i in range(5):t=(j*2+i*13)%60;M_(im,'estre',x+(i-2)*9,y+28-t,4,j*.2+i,p)
    M_(im,'ovni',x,yy,17,j*.5,p);pum(im,x,y+8,j-L,28,p,3,'estre')
S['cosmo']['s']=UNO(46,74,abduce);UL('cosmo',[1.4,1.8,2.2,2.6,3.2],'cae','cae',mo='ovni',s=10,suelo_=1)
H1('morgana',[.9],'cae',s=8,sd=4);UL('morgana',[1.45,2.15,2.9],'cabezas','cae',mo='flama',s=10,suelo_=1)
H1('ancla',[.9],'brota',0,s=11,mo='burb',n=9);UL('ancla',[1.3,1.8,2.3,3.2],'pum','brota',mo='burb',s=10,suelo_=1)
def vendas(im,j):   # va a 13 por segundo: 2 golpes
    y=74+OY;p=JM['estoque'];x=W/2
    for q,t in enumerate((4,11)):
        k=eo((j-t+4)/5)*(1-cl((j-t-10)/7))
        if k>.04:
            for i in range(4):
                yy=y-26+i*17;w=44*k;P_=[(x-w+u*2*w,yy+sin(u*6+j*.4+i)*4*(1 if q else -1)) for u in np.linspace(0,1,12)];m=path(P_,3.6,3.6);im[grow(m)]=OS;im[m]=p[2];im[m&~sft(m,0,-2)]=p[1]
        pum(im,x,y,j-t,22 if t==4 else 30,p,t,'estre')
S['estoque']['s']=UNO(26,74,vendas);UL('estoque',[1.2,2.5],'pum','cae',s=11,suelo_=1)
UL('aurelia',[1.2,1.65,2.1,2.55,3.1],'pum','brota',mo='flama',s=10,suelo_=1)
H1('roxy',[.4],'zarpa',mo='flama');UL('roxy',[.7,1,1.3,1.6,1.9,2.8],'zarpa','muerde',mo='flama',s=9)
def segada(im,j):   # la guadana gira y corta
    y=74+OY;p=JM['cronia'];L=F(.8);x=W/2
    if j<L+8:a=-2.6+eo(j/max(1,L))*TAU*1.15;k=cl(j/5)*(1-cl((j-L-3)/5));(M_(im,'guada',x+cos(a)*20*(1-j/(L+8)),y-6,30*k+2,a,p) if k>.1 else 0)
    zarpa(im,x,y,j-L+2,46,p,1);pum(im,x,y,j-L,28,p,3,'luna')
S['cronia']['s']=UNO(44,74,segada);UL('cronia',[1,1.6,2.25],'zarpa','cae',mo='guada',s=12,ult=2.25)
H1('tomo',[.9],'muerde',0,mo='moneda');UL('tomo',[1.35,1.95,2.65],'lluvia','muerde',mo='gema',s=9,n=9)
H1('vesper',[.4],'gira',mo='murci',s=14,n=5);UL('vesper',[1.3,2.6],'lluvia','muerde',mo='murci',s=12,n=8)
H1('dojo',[.4],'tope',mo='nube',s=6);UL('dojo',[.7,1,1.3,1.6,1.9,2.8],'cabezas','cae',mo='nube',s=7)
def laser(im,j):
    y=74+OY;p=JM['cromo'];L=F(.7);x=W/2;c=[p[0],(20,90,130),(74,200,240),(160,244,255),WH,WH]
    if j<L:r=34*(1-j/L)+8;anillo(im,x,y,j%6,9,r+10,[p[0],p[4],p[4],WH]);[M_(im,'tuerca',x+cos(k*TAU/3+j*.25)*r,y+sin(k*TAU/3+j*.25)*r,8,j*.3,p) for k in range(3)]
    if L-2<=j<L+9:beam(im,x,15*(1-cl((j-L-2)/8))+2,0,y+30,j,c)
    pum(im,x,y+4,j-L,30,[c[1],c[2],c[3],WH],3,'tuerca')
S['cromo']['s']=UNO(42,74,laser);UL('cromo',[.8,1.1,1.4,1.7,2,2.9],'pum','cae',mo='tuerca',s=10)
H1('arcana',[.8],'cae',mo='gota',s=9);UL('arcana',[1.35,2.05,2.85],'cabezas','cae',mo='gota',s=10,suelo_=1)
def bolas(im,j):   # va a 12 por segundo: 2 bolas de nieve
    y=74+OY;p=JM['flecha'];x=W/2
    for q,t in enumerate((8,17)):
        if t-7<=j<=t:cae(im,'nieve',x+(q*2-1)*8,y+6,j-t+7,7,20 if q else 15,p,100,-24 if q else 24)
        pum(im,x+(q*2-1)*8,y+4,j-t,24 if q==0 else 32,p,t,'copo')
S['flecha']['s']=UNO(32,74,bolas);UL('flecha',[2.5],'lluvia','cae',mo='nieve',s=10,n=8)
H1('reloja',[.7],'gira',s=12,n=6);UL('reloja',[1,1.7,2.45],'cabezas','cae',mo='tuerca',s=10)
H1('coral',[.6],'brota',0,s=15,mo='tent',n=6);UL('coral',[1.7,2.3,3],'pum','brota',mo='gota',s=10,suelo_=1)
H1('circa',[.45],'gira',mo='globo',s=11,n=6);EQ('circa',1.6,'globo')
H1('brasa',[.8],'cae',0,s=9,mo='rlava');UL('brasa',[1.55,2.15,2.85],'cae','brota',mo='rlava',s=11,suelo_=1)
H1('chispa',[.5],'lluvia',s=12,n=9);UL('chispa',[.9,1.25,1.6,1.95,2.3,2.9],'pum','cae',s=10)
