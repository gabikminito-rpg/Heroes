"""efectos de las skins de gorrito. python3 efectos.py [ids|*] [a,s,u] ; salen a sal_fx/px_<id>_fruta_<z>.webp
Usa las plantillas de animalitos/efectos (fxa.py, fxs.py) con las frutas de cabezas.py"""
import os,sys
AQG=os.path.dirname(os.path.abspath(__file__))+'/';AN=AQG+'../animalitos/efectos/';os.environ['AQFX']=AQG+'datos/';os.environ['FXKIT']=AQG+'../../fx_kit/'
src=open(AN+'fxa.py').read();exec(src);t_=open(AN+'fxs.py').read();exec(t_[t_.index('Q=lambda s'):t_.index("MIEL=Q(")]);exec(t_[t_.index('def rayo_miel'):t_.index("S['mary']")].split('def panal')[0].replace('MIEL','JUGO'));exec(t_[t_.index('RES='):t_.index("if __name__")])
SK='fruta';SALF=AQG+'sal_fx/';os.makedirs(SALF,exist_ok=True)
# ---- piezas nuevas
_ro={}
def giro(i,a,z):   # la fruta girada a angulo a, tamano z (1 = nativo)
    k=(i,int(round(a/(pi/8)))%16,int(round(z*8)))
    if k not in _ro:
        s=PEL[i]['ch'][1];h,w=s.shape[:2];n=int(np.hypot(h,w))+4;q=np.zeros((n,n,4),np.uint8);q[(n-h)//2:(n-h)//2+h,(n-w)//2:(n-w)//2+w]=s;zz=k[2]/8;import cv2;m=max(4,int(round(n*zz)));an=k[1]*pi/8;c,e=cos(an),sin(an)
        yy,xx=np.mgrid[0:m,0:m];u=(xx-(m-1)/2)/zz;v=(yy-(m-1)/2)/zz;X_=np.round(u*c+v*e+(n-1)/2).astype(int);Y_=np.round(-u*e+v*c+(n-1)/2).astype(int);ok=(X_>=0)&(X_<n)&(Y_>=0)&(Y_<n);o=np.zeros((m,m,4),np.uint8);o[ok]=q[Y_[ok],X_[ok]]
        if zz<.8:   # chiquita: contorno limpio
            a_=o[...,3]>0;b=cv2.erode(a_.astype(np.uint8),np.ones((3,3),np.uint8))>0;o[a_&~b,:3]=OS
        _ro[k]=o
    return _ro[k]
def M_(im,n,x,y,s,a,p):
    if n.startswith('%'):   # fruta que gira; s = radio
        if s<4:disc(im,x,y,max(1,int(s)),p[2]);return
        blit(im,giro(n[1:],a,max(.25,s/17.)),x,y);return
    if s<1.6:disc(im,x,y,max(1,int(s)),p[2]);return
    if n.startswith('@'):blit(im,cab(n[1:],'ch',1),x,y);return
    globals()['m_'+n](im,x,y,s,a,p)
def rodaja(im,x,y,s,a,rim,carne,luz,centro,n=8,sem=None):
    m=cir(x,y,s);im[grow(m)]=OS;im[m]=rim;m=cir(x,y,s*.82);im[m]=luz;m=cir(x,y,s*.72);im[m]=carne
    if s>5:
        for k in range(n):q=line((x,y),(x+cos(a+k*TAU/n)*s*.74,y+sin(a+k*TAU/n)*s*.74),max(.6,s*.05));im[q&m]=luz
        im[cir(x,y,max(1,s*.18))]=centro
        if sem:
            for k in range(n):im[cir(x+cos(a+(k+.5)*TAU/n)*s*.42,y+sin(a+(k+.5)*TAU/n)*s*.42,max(.7,s*.08))]=sem
def m_rkiwi(im,x,y,s,a,p):rodaja(im,x,y,s,a,(122,86,44),(152,206,60),(196,236,120),(248,252,220),10,(38,46,24))
def m_rnar(im,x,y,s,a,p):rodaja(im,x,y,s,a,(240,128,28),(255,170,60),(255,226,160),(255,240,200))
def m_rlim(im,x,y,s,a,p):rodaja(im,x,y,s,a,(232,200,40),(255,240,110),(255,252,210),(255,255,235))
def m_rsan(im,x,y,s,a,p):   # rebanada de sandia
    P_=[(0,-.95)]+[(sin(k)*1.15,-.95+cos(k)*1.75) for k in np.linspace(-.6,.6,9)];m=pm(tr(P_,a,s,x,y));im[grow(m)]=OS;im[m]=(62,154,76);m=pm(tr([(u*.84,v*.84-.08) for u,v in P_],a,s,x,y));im[m]=(214,244,180);m=pm(tr([(u*.72,v*.72-.14) for u,v in P_],a,s,x,y));im[m]=(242,84,104)
    if s>4:
        for u,v in((0,-.2),(-.25,.2),(.25,.2),(0,.5)):im[cir(*tr([(u,v)],a,s,x,y)[0],max(.7,s*.09))]=OS
def m_pepita(im,x,y,s,a,p):m=pm(tr([(1,0),(.2,-.5),(-.7,-.34),(-.7,.34),(.2,.5)],a,s,x,y));im[grow(m)]=(250,240,220);im[m]=OS;im[cir(*tr([(-.2,-.12)],a,s,x,y)[0],max(.7,s*.16))]=(120,110,130)
def m_dona(im,x,y,s,a,p):
    m=cir(x,y,s)&~cir(x,y,s*.3);im[grow(m)]=OS;im[m]=(232,176,106);m2=cir(x,y,s*.86)&~cir(x,y,s*.4);im[m2]=(255,150,188)
    if s>5:
        for k in range(7):q=tr([(cos(k*.9)*.62,sin(k*.9)*.62)],a,s,x,y)[0];im[cir(*q,max(.8,s*.08))]=((255,224,102),(127,212,242),(255,255,255),(155,224,106))[k%4]
def m_choco(im,x,y,s,a,p):m=pm(tr([(0,-1),(.8,.5),(.5,.85),(-.5,.85),(-.8,.5)],a,s,x,y));im[grow(m)]=OS;im[m]=(110,62,34);im[pm(tr([(0,-1),(-.8,.5),(-.3,.4)],a,s,x,y))&m]=(170,104,62)
def m_mielg(im,x,y,s,a,p):m_gota(im,x,y,s,a,JUG['miel'])
def m_paleta(im,x,y,s,a,p):
    m=pm(tr([(-.16,.5),(.16,.5),(.16,1.6),(-.16,1.6)],a,s,x,y));im[grow(m)]=OS;im[m]=(232,196,138);P_=[(-.6,.7),(-.6,-.7),(-.35,-1.15),(.35,-1.15),(.6,-.7),(.6,.7)];m=pm(tr(P_,a,s,x,y));im[grow(m)]=OS;im[m]=(255,106,138)
    c,e=cos(a),sin(a);v=-(X-x)*e+(Y-y)*c;im[m&(v>-s*.4)]=(255,210,74);im[m&(v>s*.2)]=(90,200,232);im[pm(tr([(-.4,.5),(-.4,-.7),(-.22,-.7),(-.22,.5)],a,s,x,y))&m]=WH
def m_mocha(im,x,y,s,a,p):m=cir(x,y,s,.86);im[grow(m)]=OS;im[m]=(255,198,214);im[cir(x-s*.3,y-s*.3,s*.4,.7)]=(255,236,242);im[cir(x,y+s*.5,s*.7,.3)&m]=(226,150,176)
def m_bola(im,x,y,s,a,p):
    c=((255,176,204),(168,220,248),(255,240,196))[int(abs(x*7+a))%3];m=cir(x,y,s);im[grow(m)]=OS;im[m]=c;im[cir(x-s*.3,y-s*.34,s*.34)]=WH
def m_mango(im,x,y,s,a,p):M_(im,'%zumbi',x,y,s,a,p)
def m_hueso2(im,x,y,s,a,p):m=cir(x,y,s,.94);gordo(im,m,Q('4a2814 9a5e34 c88a58 f0c498'),max(1,int(s*.16)))
def m_uvita(im,x,y,s,a,p):m=cir(x,y,s);im[grow(m)]=OS;im[m]=p[1];im[cir(x-s*.3,y-s*.35,max(1,s*.3))]=p[3]
def m_cere(im,x,y,s,a,p):q=path([(x,y-s*.7),(x+s*.3,y-s*1.5),(x+s*.9,y-s*1.9)],max(.6,s*.1));im[grow(q)]=OS;im[q]=(90,138,58);m_uvita(im,x,y,s,a,p)
def m_cubo(im,x,y,s,a,p):m=pm(tr([(-.8,-.8),(.8,-.8),(.8,.8),(-.8,.8)],.2*sin(a*2),s,x,y));gordo(im,m,p,max(1,int(s*.18)));im[cir(x-s*.35,y-s*.35,max(1,s*.18))]=WH
def m_macar(im,x,y,s,a,p):
    c=((143,224,196),(255,154,192),(255,214,110))[int(abs(x*3))%3]
    for d,k,q in((-.5,.42,c),(.5,.42,c),(.0,.26,(255,240,220))):
        m=pm(tr([(-1,-k+d+.12),(-.8,-k+d),(.8,-k+d),(1,-k+d+.12),(1,k+d-.12),(.8,k+d),(-.8,k+d),(-1,k+d-.12)],a,s,x,y));im[grow(m)]=OS;im[m]=q
# ---- paletas: orilla, medio, claro, blanco, acento
JUG={k:Q(v) for k,v in dict(merengue='a83a6e ff8ab8 ffc6dc ffffff 7a4630',hogaza='a83a6e ff8fbc ffc2da ffffff e8b06a',moka='5a2e18 b8763c f0bc78 fff0d4 6e3e22',miel='8a4a0a e8941a ffc93a fff0a8 b8702a',zumbi='b0480e ff8a2e ffc24a fff2b8 5fb84a',carmin='7a1424 e23a3e ff8a7a fff0e0 5fb84a',mei='8a1450 f0408a ff94c0 ffffff 7bd05a',sakura='b0486e ff9ab8 ffd2de ffffff 7aa84a',hiedra='3a5e1e 86b83a cce87a f8ffd8 9a5e34',flora='8a1430 ee4358 ff94a0 ffffff 5fb84a',girasol='b0502e ff9a6a ffcaa4 fff6ea ff6a6a',ola='9a5010 f6a81e ffd84a fffbc8 4fae52',chilena='8a1a34 f04a64 ff9aa8 ffffff 3f9b4b',confeti='a84a8a ff94c8 ffd0ea ffffff 8ad4ff',disco='3e1c6a 8f55c4 c89af0 f8ecff 5fb84a',tala='4a2e1a b88a5c ecdcc0 ffffff 5fb84a',anzuelo='8a7408 f0cc1e fff06a ffffe0 5fb84a',faro='8a6408 ffc81e ffe86a fffbd0 fff3cc',paleta='1e7aa8 5ac8e8 b4ecff ffffff ff6a8a',curita='7a0e24 e02a44 ff8a96 ffffff 5a8a3a',mariposa='c05a24 ff9a58 ffcc9a ffffff 8ac060',clic='a84a08 ff8a1e ffbe5a fff4cc 4fae52',aguja='2a7a62 6cd0ac b8f4de ffffff ff9ac0',pixie='4a6a14 8ec83a cdf07e fbffe0 9a7440',patina='2a6aa8 7ac4f0 c8eaff ffffff ffb0cc',nova='26327a 5a70d8 a0b4ff ffffff 34458f',estela='5a2a8a a864dc dcaaff ffffff e6313f').items()}
TE={i:[p[0],p[1],p[2],p[3]] for i,p in JUG.items()}
# pieza que lanza, pieza chica que salpica
MO={'merengue':('%merengue','estre'),'hogaza':('dona','estre'),'moka':('%moka','choco'),'miel':('%miel','mielg'),'zumbi':('%zumbi','gota'),'carmin':('%carmin','cora'),'mei':('%mei','petalo'),'sakura':('mocha','petalo'),'hiedra':('hueso2','hoja'),'flora':('%flora','hoja'),'girasol':('%girasol','petalo'),'ola':('%ola','gota'),'chilena':('rsan','pepita'),'confeti':('%confeti','nube'),'disco':('%disco','uvita'),'tala':('%tala','hoja'),'anzuelo':('rlim','gota'),'faro':('platano','estre'),'paleta':('paleta','copo'),'curita':('cere','cora'),'mariposa':('%mariposa','estre'),'clic':('rnar','gota'),'aguja':('macar','estre'),'pixie':('rkiwi','estre'),'patina':('bola','copo'),'nova':('uvita','burb'),'estela':('%estela','cubo')}
def BA(i,**k):a,b=MO[i];return A_(proy(a,TE[i],k.pop('s',16),k.pop('g',.45),tr_=b,**k))
S={}
def H1(i,H_,modo,mid=1,s=11,n=8,mo=None,N=None,sd=1):   # habilidad a un enemigo
    ay=74 if mid else 124;L=F(max(H_));S[i]['s']=UNO(N or L+30,ay,uno(i,JUG[i],mo or MO[i][0],H_,modo,ay,s,sd,n))
def UL(i,H_,menor,modo,mo=None,s=11,n=6,N=None,**k):S[i]['u']=U(N or F(max(H_))+28,ulti(i,JUG[i],mo or MO[i][0],H_,menor,modo,0,s,2,n,**k))
def AY(i,at,mo=None):S[i]['s']=aliada(JUG[i],mo or MO[i][1],at,F(at)+32,id=i)
def EQ(i,at,mo=None):S[i]['u']=U(max(80,F(at)+48),equipo(i,JUG[i],mo or MO[i][0],at))
for i in JUG:S[i]=dict(a=BA(i))
# las que curan o animan
for i,a,b,m1,m2 in(('merengue',.5,1.3,'cora',None),('pixie',.45,1.6,'rkiwi',None),('flora',1,1.2,'cora',None),('girasol',.7,1.2,'petalo',None),('curita',.8,1.1,'cora',None),('moka',.7,2,'choco',None),('mariposa',.6,1.1,'estre',None)):AY(i,a,m1);EQ(i,b,m2)
H1('hogaza',[.45],'cae',s=9);EQ('hogaza',1.2)
H1('hiedra',[.9],'brota',0,s=12,mo='hoja',n=9);UL('hiedra',[.3,.5,.7,1,1.15],'cae','brota',s=10,ult=1.15)
S['sakura']['s']=(120,136,28,1,lambda im,j:([cae(im,'mocha',60,70,j,7,14,JUG['sakura'],70,-14,0)] if j<=7 else [M_(im,'mocha',60,78-abs(sin((j-7)*.5))*22*(1-(j-7)/14),14,0,JUG['sakura']) if j<20 else 0],pum(im,60,72,j-7,24,JUG['sakura'],3,'petalo')),8,60,74)
UL('sakura',[1.3,1.8,2.3,2.9],'cae','cae',mo='mocha',s=12)
H1('patina',[.75],'gira',0,s=11);UL('patina',[1.1,1.8,2.5],'lluvia','cae',s=9,n=8)
H1('nova',[.62],'lluvia',s=11,n=12);UL('nova',[1.4,1.8,2.2,2.6,3],'lluvia','cae',s=9,n=7)
H1('mei',[.42],'zarpa');UL('mei',[1,1.4,1.8,2.2,2.6,3.1],'zarpa','muerde',mo='petalo',s=9)
H1('carmin',[.8],'cae',s=8);UL('carmin',[1.1,1.5,1.9,2.9],'cae','cae',s=11)
def chorro(im,j):   # miel que cae desde arriba
    p=JUG['miel'];y=74+OY;x=W/2;L=F(.42)
    if j<L+14:
        k=cl((j-L+6)/6);w=15*(1-cl((j-L-3)/11))
        if k>0 and w>1:beam(im,x,w,0,(y+30)*k,j,[p[0],p[0],p[1],p[2],p[3],WH])
    if j>L:g=1-cl((j-L-14)/12);charco(im,x,y+32,50*g,p6(p),j,40,.17) if g>.05 else 0
    pum(im,x,y+8,j-L,30,p,3,'mielg')
S['miel']['s']=UNO(40,74,chorro);UL('miel',[1.5,2.2,3],'lluvia','cae',mo='mielg',s=9,n=10,suelo_=1)
H1('chilena',[.6],'lluvia',mo='pepita',s=7,n=16);UL('chilena',[1.1,1.7,2.3],'lluvia','cae',mo='rsan',s=9,n=7,ult=2.3)
H1('ola',[.7],'cae',0,s=8);UL('ola',[1.5,2.1,2.8],'cae','cae',s=12,suelo_=1)
H1('tala',[.45],'cae',0,s=8);UL('tala',[1.3,1.7,2.1,2.8],'cabezas','cae',s=11)
H1('zumbi',[.46],'cae',s=8);UL('zumbi',[1.5,2.2,3],'cabezas','cae',s=11,suelo_=1)
H1('confeti',[.45],'gira',mo='nube',s=10,n=6);UL('confeti',[1.4,1.7,2,2.3,2.6,3],'pum','brota',mo='nube',s=9)
H1('estela',[.9],'cae',s=8,sd=4);UL('estela',[1.2,1.6,2,2.7],'cae','cae',mo='cubo',s=10,suelo_=1)
H1('faro',[.4],'gira',s=13,n=4);UL('faro',[1.4,1.8,2.2,2.6,3.2],'lluvia','cae',s=9,n=7)
UL('disco',[1.2,1.8,2.5],'lluvia','cae',mo='uvita',s=8,n=12)
def uvas(im,j):   # va a 12 cuadros por segundo: 2 golpes
    y=74+OY;p=JUG['disco']
    for t in(7,15):
        for k in range(6):a=k*TAU/6+t;q=cl((t-j)/6);(M_(im,'uvita',W/2+cos(a+j*.3)*56*q,y+sin(a+j*.3)*40*q,9,0,p) if t-7<=j<t else 0)
        pum(im,W/2,y,j-t,24 if t==7 else 32,p,t,'uvita')
S['disco']['s']=UNO(30,74,uvas)
H1('anzuelo',[.5],'gira',s=13,n=5);UL('anzuelo',[1.3,1.8,2.3,2.9],'lluvia','cae',s=10,n=6,suelo_=1)
H1('paleta',[.35,.85],'lluvia',s=10,n=8);UL('paleta',[1,1.5,2,2.8],'lluvia','cae',s=9,n=6)
H1('clic',[.6],'gira',s=13,n=6);UL('clic',[1.05,1.45,1.85,2.25,2.95],'lluvia','cae',s=10,n=6,suelo_=1)
def torre(im,j):   # macarrones que se apilan y aplastan
    y=74+OY;p=JUG['aguja'];b=y+30
    for k in range(5):
        t=1+k*1.4+ (0 if k<3 else 5)
        if j>=t and j<30:u=cl((j-t)/4);M_(im,'macar',W/2+(k%2*2-1)*2+k*6.1%3,b-k*13-(1-u*u)*60,15,0,p)
    [pum(im,W/2,y+6,j-t,26,p,t,'estre') for t in(7,18)]
S['aguja']['s']=UNO(46,74,torre);UL('aguja',[1.1,1.8,2.7],'lluvia','cae',s=9,n=8)
# ================= Monstruitos
exec(open(AQG+'efectos_m.py').read())
_n={'sakura':(120,136)}
def rueda(t):
    id,z=t;w,h,n,k,fn,c=S[id][z][:6];ax,ay=(S[id][z]+(None,None))[6:8];size(w,h);fr=[]
    for j in range(n):im=new();fn(im,j);fr.append(im)
    R=resplandor(fr,RES) if (w,h)!=(132,88) else resplandor(fr,(110,40));A=np.zeros((h*-(-n//c),w*c,4),np.uint8)
    for j in range(max(0,n-6),n):R[j][...,3]=(R[j][...,3].astype(float)*(n-j)/7).round().astype(np.uint8)
    for i,q in enumerate(R):A[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=q
    im=Image.fromarray(A);im=im.resize((im.width*k,im.height*k),0) if k>1 else im;p=SALF+f'px_{id}_{SKD(id)}_{z}.webp';im.save(p,lossless=True,quality=80,method=4)
    if k==1:json.dump([w,h,w//2 if ax is None else ax,h//2 if ay is None else ay,n,c],open(p[:-4]+'json','w'))
    ks=[int((q+.6)*n/(4 if z!='u' else 7)) for q in range(4 if z!='u' else 7)];o=Image.new('RGB',(w*len(ks),h),(86,92,120))
    for q,j in enumerate(ks):g=Image.fromarray(R[min(n-1,j)]);o.paste(g,(q*w,0),g);ImageDraw.Draw(o).text((q*w+2,1),f'{id} {z}{j}',fill='yellow')
    o.save(f'{AQG}fotos/v_{id}_{z}.png');return f'{id} {z} {w*k}x{h*k} n{n} {os.path.getsize(p)//1024}KB'
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    os.makedirs(AQG+'fotos',exist_ok=True);ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='*' else list(S);zs=sys.argv[2] if len(sys.argv)>2 else None;L=[(i,z) for i in ids for z in S[i] if not zs or z in zs.split(',')]
    with ProcessPoolExecutor(2) as ex:
        for r in ex.map(rueda,L):print(r,flush=True)
    rows=[]
    for i in ids:
        q=[Image.open(f'{AQG}fotos/v_{i}_{z}.png') for z in('a','s','u') if os.path.exists(f'{AQG}fotos/v_{i}_{z}.png')];o=Image.new('RGB',(sum(x.width for x in q),max(x.height for x in q)),(50,54,72));x0=0
        for x in q:o.paste(x,(x0,0));x0+=x.width
        rows.append(o)
    for g in range(0,len(rows),7):
        z=rows[g:g+7];o=Image.new('RGB',(max(x.width for x in z),sum(x.height for x in z)));y=0
        for x in z:o.paste(x,(0,y));y+=x.height
        o.save(f'/home/claude/fx{g//7}.png');print(o.size)
