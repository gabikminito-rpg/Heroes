"""corta los clips de Aramis, Dakota, Helena, Hiedra y Nieves en hojas del juego.  python3 corta.py [heroina...]"""
import sys,json
from llave import *
R=range
def P(*a):
    o=[]
    for x in a:o+=list(x) if not isinstance(x,int) else [x]
    return o
CF={
'aramis':dict(clip=(761,762,763,764),s=180/386,x0=496,bx=8,ax=72,I=(27,57),
  A=P(R(3,40)),S=P(R(3,58)),U=P(R(3,67)),fin=''),
'dakota':dict(clip=(765,766,767,781),s=180/368,x0=506,bx=8,ax=76,I=(4,41),
  A=P(R(5,22),R(34,59)),S=P(R(6,31),R(47,72)),
  U=P(R(3,15),[13,12,11,10,11,12,13,14],R(14,24),[24,25,26,27,28],[30,31,31,32,33],[34,35,35,36],[37,38,38,39,39],[40,41,41],[33]*11,R(42,50),R(50,70)),fin='AU'),
'hoplita':dict(clip=(768,769,771,772),s=180/392,x0=485,bx=8,ax=73,I=(26,57),
  A=P(R(7,35),R(46,63)),S=P(R(9,25),R(30,63)),
  U=P(R(5,30),[30,31,32,33,34,35,36,29,28,27,28,29],[30,38,39,40,41,42,43,29,28,27,28,29],[30,44,45,46,47,48,49,29,28,27,28,29],[30,48,49,50,51,52,53,54,29,28,27,27,28,29],[30,50],R(51,69)),fin=''),
'hiedra':dict(clip=(773,774,775,777),s=180/368,x0=488,bx=8,ax=80,I=(31,62),
  A=P(R(5,15),R(20,53)),S=P(R(5,63)),U=P(R(4,15),R(17,28),R(32,60)),fin='ASU'),
'patina':dict(clip=(776,778,779,780),s=180/368,x0=472,bx=8,ax=91,I=(27,62),
  A=P(R(11,28),R(33,61)),S=P(R(8,66)),U=P(R(3,71)),fin='SU'),
'pixie':dict(clip=(2062,2063,2064,2065),s=180/366,x0=456,bx=8,ax=90,I=(32,70),
  A=P(R(10,16),R(20,24),[25],R(26,36),R(37,70)),S=P(R(6,46),R(50,69)),U=P(R(4,10),R(16,70)),fin='ASU'),
'sakura':dict(clip=(2066,2067,2068,2069),s=180/382,x0=536,bx=8,ax=57,I=(36,66),
  A=P(R(9,20),R(24,66)),S=P(R(7,20),R(23,32),R(34,62)),U=P(R(2,71),R(69,51,-1)),fin='ASU'),
'solenne':dict(clip=(2070,2071,2072,2074),s=180/366,x0=478,bx=8,ax=83,I=(12,50),
  A=P(R(4,18),R(23,66)),S=P(R(8,22),R(25,70)),U=P(R(4,12),R(17,70)),fin='ASU'),
'lupa':dict(clip=(2073,2075,2076,2077),s=180/366,x0=516,bx=8,ax=80,I=(27,55),
  A=P(R(2,12),R(15,22),R(24,64)),S=P(R(2,8),R(9,17),R(21,28),R(31,70)),
  U=P(R(1,25),R(15,25),R(15,25),R(27,42),R(33,42),R(33,70)),fin='ASU')}
N4=('pixie','sakura','solenne','lupa');SOLO=0;FY=544;AYB=187
X=np.arange(1280,dtype=np.float32)[None]
rampa=lambda a,b:np.clip((b-X)/(b-a),0,1)            # 1 antes de a, 0 despues de b
def mascara(h,k,i):
    if h=='dakota':
        if k=='A':return rampa(1090,1180)
        if k=='U':return rampa(1050,1150)
        if k=='S':
            if i<56:return None
            c=np.repeat(rampa(765,785),720,0);c[:442]=rampa(742,790);t=min(1,(i-55)/5);return rampa(960,1160)*(1-t)+c*t
    if h=='hiedra' and k=='A' and i>=26:
        t=max(0,min(1,(i-33)/7));return rampa(880,1090)*(1-t)+rampa(790,830)*t
    if h=='patina' and k=='A' and i>=49:return rampa(753,759)
    if h=='hoplita':return rampa(1130,1230)
    return None
def tono(q,h):
    c=q[...,:3];r,g,b=c[...,0],c[...,1],c[...,2]
    if h=='hiedra':return q
    if h in N4:                                        # brillos: del verde del fondo a su color
        if h!='pixie':c[...,1]=np.minimum(g,np.maximum(r,b))
        H=cv2.cvtColor(np.clip(c/255,0,1).astype(np.float32),cv2.COLOR_RGB2HSV);t,s,v=H[...,0],H[...,1],H[...,2];al=q[...,3]
        if h=='pixie':m=(t>48)&(t<128)&(s>.58)&(v>.6);t[m]=47;s[m]*=.85
        elif h=='sakura':m=(t>14)&(t<80)&(al<225);t[m]=342;s[m]*=.55
        else:m=(t>46)&(t<85)&(s>.12);t[m]=44+np.clip(t[m]-46,0,14)*.2
        q[...,:3]=cv2.cvtColor(H,cv2.COLOR_HSV2RGB)*255
        q[...,3]*=np.clip((np.arange(720,dtype=np.float32)[:,None]-6)/44,0,1)
        return q
    c[...,1]=np.minimum(g,np.maximum(r,b))
    if h in('hoplita','patina'):
        H=cv2.cvtColor(np.clip(c/255,0,1).astype(np.float32),cv2.COLOR_RGB2HSV);t,s=H[...,0],H[...,1]
        if h=='hoplita':m=(t>45)&(t<115)&(s>.12);t[m]=43+np.clip(t[m]-45,0,10)*.2
        else:m=(t>140)&(t<197)&(s>.06);t[m]=201-np.clip(197-t[m],0,30)*.1;H[...,2][m]=np.minimum(1,H[...,2][m]*1.05)
        q[...,:3]=cv2.cvtColor(H,cv2.COLOR_HSV2RGB)*255
    return q
C={}
def limpia(q):
    """fuera motitas del video: grupitos muy chicos o casi transparentes, y la orilla del cuadro"""
    a=q[...,3];a[:,:6]=0;a[:,-6:]=0;a[:6]=0;a[-6:]=0
    n,L,E,_=cv2.connectedComponentsWithStats((a>8).astype(np.uint8),connectivity=8);mx=np.zeros(n);np.maximum.at(mx,L.ravel(),a.ravel())
    mal=(E[:,4]<26)|(mx<70)|((E[:,4]<80)&(mx<135));mal[0]=False;a[mal[L]]=0;return q
def cuadro(h,k,i,v):
    n=(h,k,i)
    if n in C:return C[n]
    q=tono(limpia(llave(v[i],h in('hiedra','pixie'),.36 if h=='pixie' else .62)),h);m=mascara(h,k,i)
    if m is not None:q[...,3]*=m
    if h=='sakura' and k=='I' and i!=45:               # pies fijos: el video la hacia dar pasitos
        y=514;q[y:]=cuadro(h,k,45,v)[y:]
    C[n]=q;return q
def hiedra_u(v,i):
    if i<=20:return cuadro('hiedra','U',i,v)
    b=cuadro('hiedra','U',20,v).copy();c=cuadro('hiedra','U',17,v);q=llave(v[i],1);y1=432
    m=(c[...,3]>0);m[y1:]=0;b[m]=q[m];return b
def une(a,b,t):
    """mezcla premultiplicada (para volver al reposo sin brinco)"""
    A,B=a[...,3:]/255,b[...,3:]/255;al=A*(1-t)+B*t;c=(a[...,:3]*A*(1-t)+b[...,:3]*B*t)/np.maximum(al,1e-4);return np.dstack([c,al*255])
def corre(h):
    d=CF[h];V={k:lee(n) for k,n in zip('IASU',d['clip'])};s=d['s'];r={}
    a,b=d['I'];rep=[cuadro(h,'I',i,V['I']) for i in R(a,b)]
    for j in R(4):                                       # el final del ciclo se funde con lo que va antes del inicio
        i=a-4+j
        if i>=0:rep[len(rep)-4+j]=une(rep[len(rep)-4+j],cuadro(h,'I',i,V['I']),(j+1)/5)
    L={'I':rep}
    for k in 'ASU':
        L[k]=[hiedra_u(V[k],i) if h=='hiedra' and k=='U' else cuadro(h,k,i,V[k]) for i in d[k]]
        if k in d['fin']:
            u=L[k][-1];L[k]+=[une(u,rep[0],t) for t in(.2,.45,.7,.9)]
    ax0=d['x0']+(d['ax']-d['bx'])/s                      # x del pie en el clip
    def hoja(ks):
        u=np.zeros((720,1280),bool)
        for k in ks:
            for q in L[k]:u|=cv2.morphologyEx((q[...,3]>(12 if h in N4 else 40)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
        ys,xs=np.nonzero(u);x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
        ax=round((ax0-x0)*s+3,1);ay=round((FY-y0)*s+3+1,1);W=int(np.ceil((x1-x0)*s))+6;H=int(np.ceil((y1-y0)*s))+7
        return x0,y0,x1,y1,W,H,ax,ay
    def guarda(k,B,cols):
        x0,y0,x1,y1,W,H,ax,ay=B;N=len(L[k]);f=(N+cols-1)//cols;o=np.zeros((H*f,W*cols,4),np.uint8);dx=ax-(ax0-x0)*s;dy=ay-1-(FY-y0)*s
        for j,q in enumerate(L[k]):o[j//cols*H:j//cols*H+H,j%cols*W:j%cols*W+W]=achica(q[y0:y1,x0:x1],s,dx,dy,W,H)
        o[o[...,3]<10]=0
        if SOLO:np.savez_compressed(f'/tmp/s5/{h}_{k.lower()}.npz',np.stack([o[j//cols*H:j//cols*H+H,j%cols*W:j%cols*W+W] for j in range(N)]));return
        from PIL import Image
        f=f'o/nl_{h}_{k.lower()}.webp';Image.fromarray(o).save(f,quality=86,alpha_quality=92,method=5);import os;print('  ',f,o.shape[1],o.shape[0],N,os.path.getsize(f)//1024,'KB',flush=True)
    B=hoja('IA');guarda('I',B,len(L['I']));cA=min(len(L['A']),16000//B[4]);guarda('A',B,cA)
    r.update(fw=B[4],fh=B[5],ax=B[6],ay=B[7],ni=len(L['I']),na=len(L['A']),cA=cA)
    for k,p in(('S','s'),('U','u')):
        B=hoja(k);c=min(len(L[k]),16000//B[4]);guarda(k,B,c)
        r.update({f'n{p}':len(L[k]),f'{p}fw':B[4],f'{p}fh':B[5],f'{p}ax':B[6],f'{p}ay':B[7],f'c{k}':c})
    C.clear();return r
if __name__=='__main__':
    import os
    J=json.load(open('o/m.json')) if os.path.exists('o/m.json') else {}
    if '--cuadros' in sys.argv:SOLO=1;sys.argv.remove('--cuadros')
    for h in sys.argv[1:] or CF:
        print(h,flush=True);J[h]=corre(h);json.dump(J,open('o/m.json','w'),indent=1,default=float)
        print('  ',J[h])
