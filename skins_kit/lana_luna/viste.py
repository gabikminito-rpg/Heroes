"""viste a la Lana original con "Dulces sueños": mismos cuadros, otra ropa. Colores por máscara + accesorios que siguen cabeza, cuello, cayado y oveja"""
from track import *
import sys,math,os
import lana as LN
from lana import NO,ORO,HA,NB,OL,BL,L,orilla,luna,estr5,estre
sin,cos,pi=math.sin,math.cos,math.pi
T=pickle.load(open(TMP+'T.pkl','rb')) if os.path.exists(TMP+'T.pkl') else {(k,i):partes(k,i) for k in 'iasu' for i in range(H[k][3])}
GR=dict(i=184,a=184,s=252,u=221)
# ---------- cabeza: se busca el mismo pedazo (moño, diadema y rizos de arriba) en cada cuadro
REF=None
def cabeza(k,i):
    global REF
    g=lambda a:cv2.cvtColor(np.where(a[...,3:]>90,a[...,:3],128).astype(np.uint8),cv2.COLOR_RGB2GRAY)
    if REF is None:REF=g(fr('i',0))[14:66,16:112]
    im=cv2.copyMakeBorder(g(fr(k,i)),30,30,30,30,cv2.BORDER_CONSTANT,value=128);r=cv2.matchTemplate(im,REF,cv2.TM_CCOEFF_NORMED);r[:, 160 if k!='u' else 210:]=-1;r[150 if k=='s' else 110:]=-1;_,s,_,p=cv2.minMaxLoc(r);return p[0]-30-16,p[1]-30-14,s
def rell(V):   # rellena huecos
    V=np.array([np.nan if v is None else v for v in V],float);n=np.arange(len(V));m=~np.isnan(V);return np.interp(n,n[m],V[m])
# centro del gancho del cayado donde no se ve completo (a mano, viendo los cuadros)
GAN=dict(i={},a={**{i:(4,42) for i in range(8,12)},**{i:(-14,48) for i in(12,13,14)},15:(35,148),16:(35,148),**{i:(-27,141) for i in(17,18,19)},**{i:(-28,137) for i in range(20,44)},44:(-24,97),45:(-24,97),46:(-17,76),47:(-17,76),48:(40,49),49:(40,49),50:(83,48),51:(141,50),52:(147,54)},
 s={11:(90,115),12:(73,133),13:(72,168),14:(105,103),15:(72,118),16:(57,137),17:(60,160),18:(72,179),19:(95,193),20:(95,98),21:(73,118),22:(62,142),23:(68,165),24:(74,139),25:(73,139),26:(65,152),27:(65,152),28:(124,88),29:(131,66),30:(131,63),31:(130,60),32:(130,60),33:(132,60),34:(131,60),61:(159,135)},
 u={26:(226,67),27:(226,65),28:(225,65),29:(224,65),30:(251,103),31:(251,103),32:(245,124),35:(49,66),36:(49,66),37:(98,39),38:(98,39),39:(118,37),40:(118,37),**{i:(133,44) for i in range(41,48)}})
def prep():
    P={}
    for k in 'iasu':
        N=H[k][3];hd=[cabeza(k,i) for i in range(N)];hx,hy,ch,gx,gy=[],[],[],[],[]
        for i in range(N):
            f=T[k,i]['cara'];ok=f and f[4]>800 and f[3]-f[1]>38 and f[2]-f[0]>44;x=y=None
            if hd[i][2]>.62:x,y=hd[i][:2]
            elif ok:x,y=f[2]-123,f[3]-111
            elif k=='s' and hd[i][2]>.44 and i not in(9,10,11,12):x,y=hd[i][:2]
            hx.append(x);hy.append(y);ch.append(f[3] if ok else None)
            c=[b for b in T[k,i]['br'] if 19<=b[2]<=31 and 19<=b[3]<=32 and b[4]<460 and b[1]+b[3]<GR[k]-45];c=max(c,key=lambda b:b[4]) if c else None
            g=GAN[k].get(i) or (c and (c[0]+c[2]/2,c[1]+c[3]/2));gx.append(g and g[0]);gy.append(g and g[1])
        if k=='s':
            q=[x if not 8<j<28 else None for j,x in enumerate(hx)];w=rell(hx),rell(hy);md=lambda V:[float(np.median(V[max(0,j-3):j+4])) for j in range(len(V))];mx,my=md(w[0]),md(w[1]);hx=[mx[j] if 8<j<28 else x for j,x in enumerate(hx)];hy=[my[j] if 8<j<28 else x for j,x in enumerate(hy)]
        P[k]=dict(hx=rell(hx),hy=rell(hy),gx=rell(gx),gy=rell(gy),ch=rell(ch),falta=[i for i in range(N) if gx[i] is None])
    return P
RG=['nada','pelo','ves','man','piel','ojos','cab','lazo','palo','bota','boca','ovej','efec','bola','pom','lin']
ID={n:i for i,n in enumerate(RG)}
_Z={}
BOL={('a',2):(121,124,15.5),('a',3):(121,124,15.5),('a',4):(121,124,15.5),('a',17):(155,97,16),('a',24):(217,92,16.5),('a',25):(217,92,16.5)}   # bolita que se pega a otra zona
def pelo_de(k,j,P):   # pelo limpio de un cuadro de referencia
    if (k,j) not in _Z:_Z[k,j]=zonas(k,j,P,1)[1]==ID['pelo']
    return _Z[k,j]
def zonas(k,i,P,ref=0):
    a,M=clases(k,i);Hh,W=a.shape[:2];al=a[...,3]>90;R=np.zeros((Hh,W),np.uint8);r=T[k,i];p=P[k];hx,hy,ch,gx,gy=(p[q][i] for q in('hx','hy','ch','gx','gy'));G=GR[k];v=r['ves'];cr=r['cara']
    gir=k=='s' and 8<i<28;X=hx+93.5;fb=(hx+58,hy+50,hx+131,ch+1);yy,xx=np.mgrid[0:Hh,0:W];xo=190 if k=='u' else 121
    en=lambda q,b:b[0]<=q[6]<=b[2] and b[1]<=q[7]<=b[3]
    R[M['pi']]=ID['piel']
    l,c=cc(M['br'],1)
    for q in c:
        m=l==q[0];z='palo'
        if not gir and en(q,(fb[0],fb[1]+16,fb[2],fb[3])) and q[3]<=18 and q[4]<=13 and math.hypot(q[6]-gx,q[7]-gy)>26:z='boca'
        elif q[2]+q[4]>=v[3]-3 and q[7]>v[3]-10 and (q[3]>=8 or q[5]<12) and q[4]<=26 and q[4]<q[3]*1.9 and v[0]-6<q[6]<v[2]:z='bota'
        R[m]=ID[z]
    l,c=cc(M['az']|(M['te']&(xx>fb[0])&(xx<fb[2])&(yy>fb[1])&(yy<fb[3]+10)),1)
    for q in c:
        z='ves'
        if q[7]<hy+62 and q[6]<hx+118 and not en(q,(fb[0]+3,hy+58,fb[2],fb[3])):z='cab'
        elif not gir and q[3]<30 and q[4]<30 and en(q,(fb[0],hy+56,fb[2],hy+94)):z='ojos'
        elif math.hypot(q[6]-gx,q[7]-gy)<44 and q[5]<330 and q[7]<ch+10 and not(k=='u' and i>33):z='lazo'
        R[l==q[0]]=ID[z]
    vb=(v[0]-4,ch-6,v[2]+4,v[3]+4);nz=dil(R==ID['ves'],3)
    m=M['te']&(R==0);R[m]=ID['efec'];R[m&nz&(xx<vb[2])&(yy>vb[1])&(yy<vb[3])]=ID['ves'] if not(k=='u' and 29<i<45) else ID['efec']
    l,c=cc(M['bl'],1);c.sort(key=lambda q:-q[5]);big=c[0]
    for q in c:
        x,y,A=q[6],q[7],q[5];z='efec'
        if q[0]==big[0]:z='pelo'
        elif x>xo and y>G-56 and (x>v[2]-8 or y>v[1]+40) and q[1]>xo-8:z='ovej'
        elif k=='a' and 3<i<30 and x>112 and y<130 and 500<A<1500 and q[3]<40 and q[4]<40:z='bola'
        elif en(q,(fb[0],fb[1]+8,fb[2],fb[3]-2)) and A<130:z='ojos'
        elif math.hypot(x-gx,y-gy)<36 and A<330 and not(hx+20<x<hx+120 and y<ch and k!='s'):z='pom'
        elif abs(x-X)<(34 if not gir else 40) and y>ch+2 and A>=50:z='man'
        elif vb[0]<x<vb[2] and y>ch and A<50:z='ves'
        elif A>=50 and hx-8<x<hx+150 and hy<y<ch+44:z='pelo'
        elif hx+4<x<hx+140 and hy+4<y<ch+30:z='pelo'
        R[l==q[0]]=ID[z]
    if k=='a' and 14<i<28:
        t=(yy>118)&((np.abs(xx-91)>24+(yy-118)*.34)|(yy>161));R[t&(R==ID['man'])]=ID['efec'];R[(yy>126)&(yy<162)&(np.abs(xx-91)<18+(yy-118)*.3)&(R==ID['efec'])]=ID['man']
    # delantal pegado al pelo: por debajo de la barba y al centro es delantal
    if not gir:R[(R==ID['pelo'])&(yy>ch+3)&(np.abs(xx-X+2)<13+np.clip(yy-ch,0,60)*.36)]=ID['man'];R[(R==ID['pelo'])&(yy>ch-3)&(yy<ch+12)&(np.abs(xx-X)<17)]=ID['man']
    else:R[(R==ID['pelo'])&(yy>v[3]-66)&(xx>97)&(xx<136)]=ID['man']
    R[(R==ID['pelo'])&(xx>xo+1)&(yy>G-42)]=ID['ovej']
    # estelas y nubes blancas pegadas al pelo: se comparan con un cuadro limpio
    j=None if ref else 30 if k=='a' and 16<i<30 else 12 if k=='a' and i in(14,15,16) else 48 if k=='s' and 28<i<48 else 58 if k=='u' and 25<i<44 else None
    if j is not None:
        t=pelo_de(k,j,P);dx,dy=int(round(hx-P[k]['hx'][j])),int(round(hy-P[k]['hy'][j]));t=dil(cv2.warpAffine(t.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,Hh))>0,3);R[(R==ID['pelo'])&~t]=ID['efec']
    if k=='a' and 15<i<25:
        y0=146 if i<20 else 133 if i<24 else 130;R[(xx>123)&(yy>y0)&(xx<176)&np.isin(R,[ID['efec'],ID['pelo'],ID['ves']])&(a[...,3]>200)&(a[...,:3].min(2)>150)]=ID['ovej']
    b=BOL.get((k,i))
    if b:R[(np.hypot(xx-b[0],yy-b[1])<b[2])&np.isin(R,[ID[q] for q in('pelo','man','efec','ves','nada')])&(a[...,3]>90)&(a[...,:3].min(2)>110)]=ID['bola']
    if k=='u':R[(a[...,3]<205)&(a[...,3]>8)]=ID['efec']
    lin=M['ol']&(a[...,3]>(215 if k=='u' else 150));R[lin]=ID['lin']
    # lo que quedó sin zona toma la del vecino más cercano
    s_=(R==0)&(a[...,3]>8)
    if s_.any():
        base=(R>0)&(R!=ID['lin']);_,lb=cv2.distanceTransformWithLabels((~base).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);mp=np.zeros(lb.max()+1,np.uint8);mp[lb[base]]=R[base];R[s_]=mp[lb[s_]]
    return a,R
# ---------------------------------------------------------------- pintura
def ramp(L,S):   # L 0..1 → color entre paradas [(l,color)]
    x=[q[0] for q in S];return np.stack([np.interp(L,x,[q[1][c] for q in S]) for c in range(3)],-1)
PAD=40
OLN=np.array((26,16,46),float)
def sello(fn,w=60,h=60,ang=0):   # dibuja en chico y agranda x2 sin suavizar; el ancla es el centro
    l=L();fn(l);im=l.i
    if ang:im=im.rotate(ang,Image.NEAREST,center=(95,75))
    return im.crop((95-w//2,75-h//2,95+w//2,75+h//2)).resize((w*2,h*2),0)
def pega(o,im,x,y,mask=None):   # ancla en el centro, en rejilla de 2 px
    x,y=int(round((x-im.width/2)/2)*2),int(round((y-im.height/2)/2)*2);t=Image.new('RGBA',(o.shape[1],o.shape[0]));t.paste(im,(x,y));t=np.array(t);m=t[...,3]>0
    if mask is not None:m&=mask
    o[m]=t[m]
def lunaB(f):   # remate del cayado: luna dorada con orbe de noche y estrella
    def d(l):
        x,y=95,75;l.e(x,y,9.2,9.2,OL);l.e(x,y,8.2,8.2,NO[3]);l.e(x+1.4,y+.6,6.2,6.2,NO[2]);l.e(x+2.4,y-.6,3.8,3.6,NO[1])
        yy,xx=np.mgrid[-9:10,-9:10];m=(xx**2+yy**2<=8.3**2)&((xx-3.6)**2+(yy+1.2)**2>6.3**2);n=(-(xx)*.5-(yy)*.85)/8;A=np.zeros((19,19,4),np.uint8);A[m]=(*ORO[1],255);A[m&(n>.32)]=(*ORO[0],255);A[m&(n<-.45)]=(*ORO[2],255);l.i.alpha_composite(Image.fromarray(A,'RGBA'),(x-9,y-9))
        q=f%24<12;estr5(l,x+3.2,y-1,3.6,ORO[0] if q else BL);l.px(x+3,y-1,BL)
        l.r(x+6,y+5,x+6,y+5,BL)
    return sello(d,24,24)
def estrella(r,c=ORO):return sello(lambda l:(estr5(l,95,75,r,c[1]),l.px(94,73,c[0]),l.px(95,74,c[0]),l.px(95,73,c[0])) and None,16,16)
def con_orilla(im,c=(110,62,30)):return Image.fromarray(np.array(orilla(im,c)))
def _mk(fn,w,h,c=(110,62,30)):
    l=L();fn(l);return orilla(l.i,c).crop((95-w//2,75-h//2,95+w//2,75+h//2)).resize((w*2,h*2),0)
SEST=_mk(lambda l:(estr5(l,95,75,4.6,ORO[1]),[l.px(x,y,ORO[0]) for x,y in((94,73),(95,73),(95,74),(94,74))]),16,16)
def _tiara(l):   # cadena con luna; ancla = frente
    P_=[(78,80),(82,75),(87,71.4),(92,70),(98,70),(103,71.6),(108,75.4),(111,80)];l.ln(P_[1:-1],ORO[2],2);l.ln([(x,y-1) for x,y in P_[1:-1]],ORO[1],1);l.ln(P_[:2],ORO[2],1);l.ln(P_[-2:],ORO[2],1)
    for x,y in((84,76),(89,73),(101,73),(106,76)):l.px(x,y,ORO[1]);l.px(x,y+1,BL)
    l.r(95,72,95,74,ORO[1]);l.px(95,75,(255,150,206));l.px(95,76,(255,150,206));l.px(94,75,(255,190,226));l.px(96,75,(222,104,176))
def _tlun(l):luna(l,95,75,5.4,-pi/2,.62);l.e(95,73.4,1.8,1.8,(255,150,206));l.px(94,72,BL)
STIA=_mk(_tiara,40,24);STLU=_mk(_tlun,18,18)
def _mono(l):   # moño de noche; ancla = nudo
    x,y=95,75
    for d,q in((-1,0),(1,1)):l.p([(x+d,y),(x+d*3-2,y+6),(x+d*5-2,y+13),(x+d*3,y+11),(x+d*2+1,y+13),(x+d*2+1,y+5)],NO[2-q]);l.ln([(x+d*5-2,y+13),(x+d*3,y+11),(x+d*2+1,y+13)],ORO[1],1)
    l.p([(x,y),(x-3,y-6),(x-8,y-8),(x-10,y-3),(x-8,y+3),(x-3,y+3)],NO[1]);l.p([(x,y),(x+2,y-7),(x+7,y-10),(x+10,y-6),(x+8,y),(x+3,y+3)],NO[1]);l.p([(x-2,y-1),(x-6,y-4),(x-7,y),(x-4,y+1)],NO[2]);l.p([(x+2,y-1),(x+6,y-6),(x+7,y-3),(x+4,y)],NO[2])
    l.ln([(x-3,y-6),(x-8,y-8),(x-10,y-3)],ORO[1],1);l.ln([(x+2,y-7),(x+7,y-10),(x+10,y-6)],ORO[1],1);l.px(x-8,y-3,BL);l.px(x+8,y-4,BL);l.px(x-2,y+8,BL)
SMON=_mk(_mono,28,34,OL);SEST=_mk(lambda l:(estr5(l,95,75,3.7,ORO[1]),l.px(94,74,ORO[0]),l.px(95,74,ORO[0]),l.px(95,73,ORO[0])),14,14)
def _cue(l):   # cuello de lana
    for i in range(9):u=i/8;x=82+26*u;y=73+sin(u*pi)*4.4;l.e(x,y,3.7,3.4,NB[2]);l.e(x-.6,y-.7,2.9,2.4,NB[1]);l.e(x-1,y-1.4,1.3,1,NB[0])
SCUE=_mk(_cue,40,24,OL);SBRO=_mk(lambda l:(l.e(95,75,2.6,2.6,ORO[1]),l.px(94,74,ORO[0]),l.e(95.2,75.2,1.1,1.1,(255,120,190))),10,10)
def _gorro(l,f=0):
    x,y=95,78;w=round(sin(f*pi/12)*.8);K=[(x-5,y),(x+5,y-1),(x+3,y-6),(x-1,y-9),(x-7,y-8+w),(x-10,y-4+w),(x-7,y-5+w)];l.p(K,NO[1]);l.p([K[0],(x-1,y-1),(x-2,y-8),K[4],K[5],K[6]],NO[2]);l.px(x+2,y-5,ORO[0]);l.px(x-2,y-8,BL);l.px(x-4,y-4,ORO[1])
def gorro(f):
    l=L();_gorro(l,f);a=orilla(l.i,OL);l=L();w=round(sin(f*pi/12)*.8);l.e(85,74.6+w,2,2,NB[1]);l.px(84,74+w,BL);[l.e(90+j*2.5,78.4-j*.2,1.6,1.4,NB[1] if j<4 else NB[2]) for j in range(5)];a.alpha_composite(orilla(l.i,OL));return a.crop((77,57,113,93)).resize((72,72),0)
OV={}
def ovejas(P):   # esquina de arriba a la derecha de la oveja en cada cuadro, sin brincos sueltos
    for k in 'iasu':
        V=[]
        for i in range(H[k][3]):
            R=zonas(k,i,P)[1];m=R==ID['ovej'];l,c=cc(m,30);c=[q for q in c if q[5]>30];m=np.isin(l,[q[0] for q in c]);xm=np.where(m.sum(0)>2)[0]
            if not len(xm):V.append(None);continue
            x1=xm[-1];t=m&(np.mgrid[0:m.shape[0],0:m.shape[1]][1]>x1-30);ym=np.where(t.sum(1)>3)[0];V.append((x1,ym[0]))
        xs,ys=rell([v and v[0] for v in V]),rell([v and v[1] for v in V]);md=lambda A:[float(np.median(A[max(0,j-2):j+3])) for j in range(len(A))];OV[k]=list(zip(md(xs),md(ys)))
def viste(k,i,P):
    if not OV:ovejas(P)
    a,R=zonas(k,i,P);p=P[k];hx,hy,ch,gx,gy=(p[q][i] for q in('hx','hy','ch','gx','gy'));r=T[k,i];v=r['ves'];G=GR[k]
    px=PAD if k in 'ia' else 0;a=np.pad(a,((0,0),(px,0),(0,0)));R=np.pad(R,((0,0),(px,0)));hx+=px;gx+=px;v=(v[0]+px,v[1],v[2]+px,v[3]);Hh,W=R.shape;yy,xx=np.mgrid[0:Hh,0:W];gir=k=='s' and 8<i<28
    X=hx+93.5;o=a[...,:3].astype(float);Lm=o.mean(2)/255;al=a[...,3];z=lambda *n:np.isin(R,[ID[q] for q in n]);out=o.copy()
    def pon(m,c):out[m]=c[m]
    # --- pelo: nube lila arriba, rosa abajo
    m=z('pelo');u=np.clip((yy-(hy+48))/26,0,3);k0=np.clip(u.astype(int),0,2);f_=(u-k0)[...,None];HR=[ramp(Lm,[(.30,h[4]),(.62,h[4]),(.78,h[3]),(.87,h[2]),(.94,h[1]),(1,h[0])]) for h in HA];A=np.stack(HR);g=np.take_along_axis(A,k0[None,...,None],0)[0]*(1-f_)+np.take_along_axis(A,k0[None,...,None]+1,0)[0]*f_;pon(m,g)
    # --- vestido: noche con amanecer en la orilla
    m=z('ves');n=ramp(Lm,[(.25,NO[4]),(.48,NO[3]),(.62,NO[2]),(.76,NO[1]),(.90,NO[0])]);w0=ch+30 if not gir else v[3]-46;h0=max(24,v[3]-w0);u=np.clip((yy-w0)/h0,0,1)
    d=ramp(Lm,[(.25,(60,24,100)),(.48,(112,58,176)),(.62,(160,92,214)),(.76,(206,134,238)),(.90,(240,190,250))]);q=np.clip((u-.42)/.5,0,1);B4=np.tile(LN.np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16,(Hh//8+1,W//8+1)).repeat(2,0).repeat(2,1)[:Hh,:W];q=np.clip(np.floor(q*4+B4*.9)/4,0,1)[...,None];pon(m,n*(1-q)+d*q)
    # puños dorados junto a las manos
    mano=z('piel')&((yy>ch+6)|(np.abs(xx-X)>36))&~((xx>X+30)&(yy>G-44));cu=np.zeros_like(mano)
    for q in cc(mano,30)[1]:   # solo del lado del hombro
        if q[7]>v[3]-6:continue
        lm=(yy>=q[2]-8)&(yy<q[2]+q[4]+8)&(xx>=q[1]-8)&(xx<q[1]+q[3]+8);hm=mano&lm;sx_,sy_=X+(-16 if q[6]<X else 16),ch+14;D=np.hypot(xx-sx_,yy-sy_);cu|=lm&dil(hm,5)&~dil(hm,1)&(D<math.hypot(q[6]-sx_,q[7]-sy_)-5)
    cu&=z('ves','man');pon(cu,ramp(Lm,[(.3,ORO[3]),(.6,ORO[2]),(.78,ORO[1]),(.95,ORO[0])]))
    # --- delantal: nube con orilla dorada
    m=z('man');pon(m,ramp(Lm,[(.4,(120,104,180)),(.7,NB[3]),(.86,NB[2]),(.95,NB[1]),(1,NB[0])]))
    oro=ramp(Lm,[(.3,ORO[3]),(.6,ORO[2]),(.8,ORO[1]),(1,ORO[0])]);b=m&dil(z('ves'),3)&(yy>ch+12);pon(b,oro);bh=cv2.morphologyEx(Lm.astype(np.float32),cv2.MORPH_BLACKHAT,np.ones((9,9)));sat_=(a[...,:3].max(2).astype(float)-a[...,:3].min(2))/255;cin=m&(sat_<.22)&(bh>.07)&(Lm<.9)&(np.abs(yy-(ch+27))<14)&(np.abs(xx-X)<26);pon(cin,ramp(Lm,[(.3,ORO[3]),(.6,ORO[2]),(.82,ORO[1]),(1,ORO[0])]))
    # --- cayado, botas, listón, pompón
    m=z('palo');pon(m,ramp(Lm,[(.12,(54,30,86)),(.28,(82,50,124)),(.42,(120,80,170)),(.6,(170,126,214)),(.8,(206,170,236))]));m=z('bota');pon(m,ramp(Lm,[(.12,NO[4]),(.25,NO[3]),(.36,NO[2]),(.5,NO[1]),(.7,NO[0])]))
    for q in cc(m,40)[1]:
        if q[4]>8:out[m&(xx>=q[1])&(xx<q[1]+q[3])&(yy<q[2]+4)&(yy>=q[2])]=ORO[1]
    m=z('lazo');pon(m,ramp(Lm,[(.3,(150,56,120)),(.6,(222,104,176)),(.8,(255,150,206)),(1,(255,206,232))]));m=z('pom');pon(m,ramp(Lm,[(.3,HA[1][4]),(.7,HA[1][3]),(.87,HA[1][2]),(1,HA[1][0])]))
    # --- moño y diadema
    m=z('cab');bo=m&(xx<hx+52);pon(bo,ramp(Lm,[(.3,NO[3]),(.55,NO[2]),(.75,NO[1]),(.92,NO[0])]));pon(m&~bo,oro)
    # --- ojos violeta
    m=z('ojos');cy=m&(a[...,:3].max(2).astype(int)-a[...,:3].min(2)>34);pon(cy,ramp(Lm,[(.15,(48,22,104)),(.35,(84,44,170)),(.55,(140,84,226)),(.75,(206,150,255)),(1,(250,236,255))]))
    # --- ovejita lila
    m=z('ovej');pon(m,ramp(Lm,[(.3,HA[1][4]),(.62,HA[1][3]),(.80,HA[1][2]),(.91,HA[1][1]),(1,HA[1][0])]))
    # --- luz: estelas y brillos de verde agua a rosa y dorado
    m=z('efec');sa=(a[...,:3].max(2).astype(float)-a[...,:3].min(2))/255;Q=np.clip(Lm+(.10-sa*.35),0,1);pon(m,ramp(Q,[(.2,(110,64,190)),(.42,(170,96,230)),(.58,(236,128,226)),(.72,(255,170,214)),(.84,(255,214,190)),(.93,(255,240,200)),(1,(255,255,255))]))
    n_=m&(al<215)&(Lm<.6);out[n_]=(226,140,226);n_=m&(al<150);out[n_]=out[n_]*.3+np.array((210,130,250))*.7;m=z('bola');pon(m,ramp(Lm,[(.4,(190,120,130)),(.66,(236,180,150)),(.80,(250,214,160)),(.90,(255,236,184)),(1,(255,250,226))]))
    # --- contorno morado oscuro en vez de negro
    m=z('lin')|((Lm<.2)&(al>90)&~z('ojos','bola'));out[m]=out[m]*.35+OLN*.8
    o=np.dstack([np.clip(out,0,255),al]).astype(np.uint8);front=z('palo','pom','lazo');libre=lambda *n:~dil(z(*n),2) if z(*n).any() else np.ones_like(front)
    # --- estrellas bordadas en el vestido
    ve=z('ves','man');fl=ve&(yy>w0+2)
    if fl.any() and not(k=='u' and 32<i<39):
        for j,(fx_,fy_) in enumerate(((.10,.55),(.20,.86),(.31,.40),(.36,.92),(.70,.90),(.78,.45),(.88,.70),(.95,.88),(.06,.84))):
            y=int(w0+h0*fy_);y=min(Hh-1,y);c=np.where(fl[y])[0]
            if len(c)<12:continue
            x=c[0]+(c[-1]-c[0])*fx_;x,y=int(x)//2*2,y//2*2;tw=(i//2+j*5)%14<9;c_=(*(ORO[0] if j%2 else BL),255)
            for dx,dy in ((0,0),(-2,0),(2,0),(0,-2),(0,2)) if tw else ((0,0),):
                m=(xx>=x+dx)&(xx<x+dx+2)&(yy>=y+dy)&(yy<y+dy+2)&z('ves')&~cu;o[m]=c_
    # --- luna bordada en el delantal
    m=z('man')&~b&(yy>(ch+36 if not gir else v[3]-46))&(yy<v[3]-6)
    if m.sum()>230 and not(k=='u' and 32<i<38):ys,xs=np.where(m);my=np.clip(ch+52 if not gir else v[3]-26,ys.min()+7,ys.max()-6);xs=xs[np.abs(ys-my)<5];pega(o,SLU2,(xs.min()+xs.max())/2+1 if len(xs) else X,my,z('man')&~b&~cin)
    # --- orilla de lana en la falda
    sk=ve&(yy>v[3]-34)&(xx<(199 if k=='u' else 129)+px);sk=cv2.morphologyEx(sk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7)))>0;ls,cs=cc(sk,30);sk=(ls==max(cs,key=lambda q:q[5])[0])&(yy>v[3]-30) if cs else sk;cols=np.where(sk.any(0))[0]
    if len(cols)>40 and not(k=='u' and 32<i<38):
        yb=np.full(W,-1.);yb[cols]=Hh-1-np.argmax(sk[::-1,cols],0);x0,x1=cols[0],cols[-1];ok=yb[x0:x1+1];ok=np.where(ok<0,np.nan,ok);n_=np.arange(len(ok));ok=np.interp(n_,n_[~np.isnan(ok)],ok[~np.isnan(ok)]);ok=cv2.blur(cv2.medianBlur(ok.astype(np.float32).reshape(1,-1),5),(9,1)).ravel();l=L(Image.new('RGBA',(W//2+2,Hh//2+2)));LN.W,LN.H=W//2+2,Hh//2+2
        nb=max(5,round((x1-x0)/10.4));
        for (rr,cc_,off) in((3.5,NB[2],0),(2.7,NB[1],-.5)):
            for j in range(nb+1):x=x0+2+(x1-x0-4)*j/nb;y=ok[int(np.clip(x-x0,0,len(ok)-1))];re=rr*(1 if j%2 else .82);l.e(x/2+off,y/2-.4+off,re,re*.88,cc_)
        for j in range(nb+1):x=x0+2+(x1-x0-4)*j/nb;y=ok[int(np.clip(x-x0,0,len(ok)-1))];l.px(x/2-1,y/2-2,NB[0]);l.px(x/2,y/2-2,NB[0]);l.px(x/2+2.6,y/2+.6,NB[3])
        LN.W,LN.H=190,150;t=np.array(orilla(l.i,OL).resize((W+4,Hh+4),0))[:Hh,:W];m=(t[...,3]>0)&libre('palo','ovej','piel')&~z('ovej');o[m]=t[m]
    # --- cuello de lana con broche
    if not gir:
        zc=dil(z('ves','man'),3)&~z('pelo','piel','boca','ojos','palo','pom')&(yy>ch+1);t=dil(z('pelo'),2)&~dil(z('ves','man'),1);pega(o,SCUE,X+1,ch+3,zc&~t)
        if (z('man')&(np.abs(xx-X)<8)&(np.abs(yy-ch-14)<8)).sum()>40:pega(o,SBRO,X,ch+13,libre('palo'))
    # --- cabeza: estrella y colas del moño, diadema con luna
    li=libre('palo','pom');bw=(z('cab')&(xx<hx+52)).sum()
    if 1:mm=li&~z('piel','ves','man');pega(o,SMON,hx+38,hy+34,mm);pega(o,SEST,hx+38,hy+34,mm)
    rot=0;TI=STIA;hm=z('pelo','cab','lin')|(al<90)
    pega(o,TI,hx+97,hy+34,li&z('pelo','cab','lin'));pega(o,STLU,hx+97,hy+22,li)
    for j,(sx,sy) in enumerate(((20,70),(34,94),(14,96),(52,112),(116,24),(28,56),(128,92),(60,14))):   # estrellitas en el pelo
        q=(i//2+j*4)%12
        if q<6:
            x,y=int(hx+sx)//2*2,int(hy+sy)//2*2
            for dx,dy in ((0,0),(-2,0),(2,0),(0,-2),(0,2)) if q in(1,2,3,4) else ((0,0),):m=(xx>=x+dx)&(xx<x+dx+2)&(yy>=y+dy)&(yy<y+dy+2)&z('pelo');o[m]=(*(ORO[1] if j%3 else BL),255)
    # --- gorrito de la oveja
    if OV[k][i] is not None:x1,y0=OV[k][i];pega(o,gorro(i),x1+px-17,y0-5,None)
    # --- cayado: tramo que faltaba y luna
    if gx<px+2 and k=='a' and i>11:
        pl=z('palo')&(xx<px+60);c=np.where(pl.any(0))[0]
        if len(c):
            x0=c[0]+3;y0=np.where(pl[:,x0])[0].mean();im=Image.fromarray(o);d_=ImageDraw.Draw(im);d_.line([(gx,gy),(x0+4,y0)],fill=(*OL,255),width=12);d_.line([(gx,gy),(x0+4,y0)],fill=(120,80,170,255),width=7);d_.line([(gx,gy-2),(x0+4,y0-2)],fill=(170,126,214,255),width=2);o=np.array(im)
    pega(o,lunaB(i),gx,gy,None);return o
SLU2=sello(lambda l:luna(l,95,75,4.6,-.35,.6,[ORO[1],ORO[1],ORO[2]],.6),14,14)
if __name__=='__main__':
    P=prep() if not os.path.exists(TMP+'P.pkl') or 'p' in sys.argv else pickle.load(open(TMP+'P.pkl','rb'));pickle.dump(P,open(TMP+'P.pkl','wb'))
    if sys.argv[1]=='ver':
        k=sys.argv[2];F=eval(sys.argv[3]);z=int(sys.argv[4]);C=int(sys.argv[5]);I=[Image.fromarray(viste(k,i,P)) for i in F];w,h=I[0].size;cr=eval(sys.argv[6]) if len(sys.argv)>6 and sys.argv[6]!='p' else (0,0,w,h);w,h=(cr[2]-cr[0])*z,(cr[3]-cr[1])*z;O=Image.new('RGB',(w*C,h*-(-len(I)//C)),(96,104,126));d=ImageDraw.Draw(O)
        for j,im in enumerate(I):q=im.crop(cr).resize((w,h),0);O.paste(q,(j%C*w,j//C*h),q);d.text((j%C*w+4,j//C*h+2),f'{k}{F[j]}',fill=(255,255,0))
        O.save(TMP+'v.png');print(O.size)
