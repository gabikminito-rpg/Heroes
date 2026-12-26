"""Skin navideña de Claude: corta sus 5 clips (1000112347 a 2351: reposo, disparo, tiro de gracia, entrada, victoria) en las mismas hojas que usa la normal.
   python3 claude_navi.py   -> a/nl_claudenavi_*_<huella>.webp y fx_kit/claude_navi.json (lo mete claude_pon.py en SKINA.claude.navi)
   No tiene clip de recarga ni de Andanada: se arman con cuadros del disparo y del tiro de gracia."""
import os,json,hashlib,glob
from PIL import Image
from corta import *
S0=180/406;X0=638;FY=569;A_='../../../a/'
V={k:lee(n) for k,n in dict(I=2347,A=2348,G=2349,E=2350,V=2351).items()}
def tn(q):                                  # el verde que se refleja en los brillos
    c=q[...,:3];c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2]));return q
M={}
def cu(k,i):
    if (k,i) in M:return M[k,i]
    hoja=llave(V[k][i],True,.36);r=llave(V[k][i]);H=cv2.cvtColor((V[k][i]/255).astype(np.float32),cv2.COLOR_RGB2HSV)
    q=limpia(r)
    hojas=((H[...,0]>95)&(H[...,0]<175)&(H[...,2]<.62)&(cv2.erode((hoja[...,3]>250).astype(np.uint8),np.ones((3,3),np.uint8))>0))      # el acebo y el moño verde si son verdes
    v=np.dstack([V[k][i].astype(np.float32),np.full((720,1280),255,np.float32)]);q=tn(q);q[hojas]=v[hojas]
    if k=='A':q[...,3]*=rampa(944,952)      # el fogonazo azul y las chispas: los pone el juego
    if k=='G':q[...,3]*=rampa(986,1000)     # se queda su fogonazo, la bala no
    if k=='E' and 29<=i<=38:q[:262]=0           # la cuerda que se va
    M[k,i]=q;return q
def mz(a,L):return [cu(a,i) for i in L]
def pisa(L):                                # la entrada sale mas grande y mas abajo en su clip
    z=423/519;T=[]
    for q in L:
        q=q.copy();q[...,:3]*=q[...,3:]/255;q=cv2.warpAffine(q,np.float32([[z,0,X0-641*z],[0,z,FY-651*z]]),(1280,720),flags=cv2.INTER_AREA);a=np.maximum(q[...,3:],1e-3);q[...,:3]=q[...,:3]*255/a;T.append(q)
    return T
def hoja(n,G,s,cols=None,tope=4096):
    """G: listas de cuadros que comparten caja"""
    u=np.zeros((720,1280),bool)
    for L in G:
        for q in L:u|=cv2.morphologyEx((q[...,3]>14).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
    ys,xs=np.nonzero(u);x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1;W=int(np.ceil((x1-x0)*s))+6;H=int(np.ceil((y1-y0)*s))+7;ax=round((X0-x0)*s+3,1);ay=round((FY-y0)*s+4,1);R_=[]
    for k,L in zip(n,G):
        c=min(len(L),tope//W);o=np.zeros((H*-(-len(L)//c),W*c,4),np.uint8)
        for j,q in enumerate(L):o[j//c*H:j//c*H+H,j%c*W:j%c*W+W]=achica(q[y0:y1,x0:x1],s,ax-(X0-x0)*s,ay-1-(FY-y0)*s,W,H)
        o[o[...,3]<10]=0;t=f'/tmp/nv_{k}.webp';Image.fromarray(o).save(t,quality=86,alpha_quality=92,method=5);b=open(t,'rb').read()
        for v in glob.glob(f'{A_}nl_claudenavi_{k}_*.webp'):os.remove(v)
        f=f'{A_}nl_claudenavi_{k}_{hashlib.sha1(b).hexdigest()[:6]}.webp';open(f,'wb').write(b);R_.append(dict(src=f[9:],fw=W,fh=H,ax=ax,ay=ay,n=len(L),c=c));print(R_[-1],o.shape,len(b)//1024,'KB',flush=True)
    return R_
I=mz('I',R(0,72,2))
for j in R(3):I[-3+j]=une(I[-3+j],I[0],(j+1)/4)
r0=I[0];vu=[une(cu('A',66),r0,t) for t in(.25,.5,.75)]
tiro=[52,53,54,55,55,56,55,54,53,52]
A=[une(r0,cu('A',20),t) for t in(.35,.7)]+mz('A',[20,21,22,23,24,26,28,30,32,34,36,37,38,38,38])+mz('A',tiro)+mz('A',[55,56,57,58,59,60,61,62,63,64,65,66])+vu
S=[une(r0,cu('A',20),t) for t in(.35,.7)]+mz('A',list(R(20,38))+[36,34,32,30,28,26,24]+list(R(59,67)))+vu
U=[une(r0,cu('G',5),.5)]+mz('G',[5,7,9,11,13,15,17,19,21,23,25,27,29])+mz('A',[37,38])+mz('A',[52,53,54,55,55,54,53]*6)+mz('A',[55,57,58,59,60,61,62,63,64,65,66])+vu
G=mz('G',R(4,30))+mz('G',R(30,48,3))+mz('G',[49,49,51,52,53,54,56,58,60,62,64])+mz('A',[57,58,59,60,61,62,63,64,65,66])+vu;fG=26+6
assert len(A[:17])==17 and len(U[:16])==16
fI,fA=hoja(('i','a'),(I,A),S0,tope=16000);fS,=hoja(('s',),(S,),S0,tope=16000);fU,=hoja(('u',),(U,),S0,tope=16000);fg,=hoja(('g',),(G,),S0)
fh_,=hoja(('hf',),(I,),S0*2,tope=16000)      # reposo al doble, para la ficha
# la cuerda: al doble; por donde sale del cuadro y por donde va el cuerpo
Lb=[15,15,16,16,17,17,18,19,20,21,21];z=423/519;B=pisa(mz('E',Lb));cu_=[];mv=[]
for i,q in zip(Lb,B):
    a=[]
    for y in(4,60):xs=np.nonzero(cu('E',i)[y,860:900,3]>150)[0]+860;xs=xs if len(xs) else np.array([738]);a.append(xs)
    x=[np.nonzero(cu('E',i)[y,:,3]>150)[0].max()-4 for y in(4,30)];cu_.append([round((x[0]-641)*z*S0,1),0])
    m=cv2.morphologyEx((q[...,3]>200).astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,13),np.uint8))>0;ys,xs=np.nonzero(m);mv.append([round((np.median(xs)-X0)*S0,1),round((np.median(ys)-FY)*S0,1)])
print(cu_,mv);cu_=cu_[:10]
fb,=hoja(('b',),(B,),S0*2);E=pisa(mz('E',[21,22,24,26,28,30,32,34,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,66]));E+=[une(E[-1],r0,t) for t in(.25,.5,.75)]
fe,=hoja(('e',),(E,),S0)
# baile: el tramo que cierra mejor
v=[cv2.resize(cu('V',i)[...,:3]*(cu('V',i)[...,3:]/255),(320,180),interpolation=cv2.INTER_AREA) for i in R(72)];best=min((float(np.abs(v[a]-v[b]).mean()+np.abs(v[a+1]-v[(b+1)]).mean()),a,b) for a in R(8,50) for b in R(a+20,71));print('baile',best)
D=mz('V',R(best[1],best[2]))
for j in R(2):D[-2+j]=une(D[-2+j],cu('V',best[1]-2+j),(j+1)/3)
fv,=hoja(('v',),(D,),S0*2)
# retrato: mismo tamano de cara que los demas (gorro completo y hombros), 136 x 136
q=achica(I[0],.465,0,0,595,335);x=round(617.5*.465)-68;R0=q[60:196,x:x+136];b=__import__('io').BytesIO();Image.fromarray(R0).save(b,'WEBP',quality=94,method=6);b=b.getvalue()
for v in glob.glob(A_+'n_claudenavi_p*.webp'):os.remove(v)
RT='a/n_claudenavi_p_'+hashlib.sha1(b).hexdigest()[:6]+'.webp';open('../../../'+RT,'wb').write(b)
J=dict(n='Navidad',hf=[round(fI['ax']-fh_['ax']/2,2),round(fI['ay']-fh_['ay']/2,2),fh_['fw']/2,fh_['fh']/2,fh_['c'],fh_['src']],iq=None,I=fI['src'],A=fA['src'],S=fS['src'],U=fU['src'],P=RT,fw=fI['fw'],fh=fI['fh'],ax=fI['ax'],ay=fI['ay'],ni=len(I),na=len(A),cA=fA['c'],ns=len(S),sfw=fS['fw'],sfh=fS['fh'],sax=fS['ax'],say=fS['ay'],cS=fS['c'],nu=len(U),ufw=fU['fw'],ufh=fU['fh'],uax=fU['ax'],uay=fU['ay'],cU=fU['c'],
 dur=round(len(A)/24,2),skDur=round(len(S)/24,2),uDur=round(len(U)/24,2),skFireT=1.1,uFireT=.67,mx=116,my=-112,umx=116,umy=-112,gm=[105,-115],x=dict(b=dict(fb,cu=cu_,mv=mv,rt=round(651*z*S0,1)),e=fe,g=dict(fg,f=fG),v=fv))
json.dump(J,open('../../../fx_kit/claude_navi.json','w'),default=float)
def vis(fs,out,ix,z=1):
    o=Image.new('RGB',(int(sum(f['fw'] for f in fs)*z),int(max(f['fh'] for f in fs)*z)*len(ix[0])),(70,80,110));x=0
    for f,L in zip(fs,ix):
        I_=Image.open('../../../'+f['src']);w,h=f['fw'],f['fh']
        for r_,j in enumerate(L):t=I_.crop((j%f['c']*w,j//f['c']*h,j%f['c']*w+w,j//f['c']*h+h)).resize((int(w*z),int(h*z)));o.paste(t,(x,r_*int(max(q['fh'] for q in fs)*z)),t)
        x+=int(w*z)
    o.save(out)
vis([fI,fA,fS,fU,fg],'/tmp/nv/s1.png',[[0,20],[8,20],[10,25],[6,20],[14,33]]);vis([fb,fe,fv],'/tmp/nv/s2.png',[[0,8],[2,24],[3,12]],.8)
