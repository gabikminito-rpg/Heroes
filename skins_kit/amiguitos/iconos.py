"""iconos 32x32 de cada skin: basico = lo que lanza, habilidad = 2 piezas de su habilidad, ultimate = su amiguito con destello"""
import os,sys,pickle
AM=os.path.dirname(os.path.abspath(__file__))+'/';AQG=AM+'../gorritos/';sys.path.insert(0,AM)
_s=open(AQG+'efectos.py').read().split("if __name__=='__main__':")[0].replace("os.path.dirname(os.path.abspath(__file__))+'/'",repr(AQG));exec(_s)
exec('\n'.join(open(AQG+'../animalitos/efectos/fxs.py').read().split('\n')[84:88]))
from pets import PETS
PAA=dict(pip=MAP,nori=CON,kiko=SHI,yuzu=CAP,tama=KOA,mika=RAN,sora=TIB,rin=ZOR,thordis=CRA,zenobia=VAC,cipria=FLA,apolonia=LEO,adama=MON,susanoa=VIB,lienza=PUL,centella=GUE,atena=ERI,lubu=CAB_,kagura=PAN,mary=MIEL,rider=MUR,lana=LOB,brisa=PIN,astra=AJO,garra=POL,ovillo=GAT,brigid=NAR)
AB=dict(pip='lata',nori='zana',kiko='hueso',yuzu='yuzu',tama='zeta',mika='burb',sora='colmi',rin='flama',thordis='%x',zenobia='campana',cipria='pluma',apolonia='sol',adama='platano',susanoa='colmi',lienza='gota',centella='rayito',atena='pua',lubu='herra',kagura='bambu',mary='gota',rider='murci',lana='luna',brisa='pez',astra='burb',garra='copo',ovillo='estam',brigid='cuerno')
SB=dict(pip='pata',nori='cora',kiko='pata',yuzu='gota',tama='hoja',mika='nenu',sora='aleta',rin='flama',thordis='rayito',zenobia='campana',cipria='pluma',apolonia='pata',adama='platano',susanoa='colmi',lienza='gota',centella='pata',atena='pua',lubu='herra',kagura='hoja',mary='hex',rider='luna',lana='estre',brisa='copo',astra='burb',garra='hielo',ovillo='pata',brigid='gota',
 merengue='cora',pixie='rkiwi',flora='cora',girasol='petalo',curita='cora',moka='choco',mariposa='estre',hogaza='dona',hiedra='hoja',sakura='mocha',patina='bola',nova='uvita',mei='petalo',carmin='cora',miel='mielg',chilena='pepita',ola='%ola',tala='%tala',zumbi='%zumbi',confeti='nube',estela='cubo',faro='platano',disco='uvita',anzuelo='rlim',paleta='paleta',clic='rnar',aguja='macar',
 claude='hueso',dakota='cuervo',solenne='vibora',aramis='roca',lupa='ojo',hoplita='cuerno',cosmo='ovni',morgana='flama',melodia='pocion',ancla='burb',bigotes='cora',estoque='venda',aurelia='flama',roxy='flama',lumina='flama',cronia='guada',tomo='gema',vesper='murci',dojo='nube',cromo='rayito',arcana='gota',flecha='nieve',reloja='tuerca',coral='tent',circa='globo',brasa='rlava',chispa='rayito')
AB['claude']='hueso'
def lz():size(32,32);return new()
def pz(im,n,x,y,s,a,p):
    if n=='%x':return
    M_(im,n,x,y,s,a,p)
ANG=dict(zana=-.5,cuerno=-.5,colmi=.3,cuervo=0,trid=-.7,guada=-.5,pua=-.6,pez=-.3,flama=-pi/2,gota=.0,ojo=0,tent=-1.2,hielo=-pi/2,pluma=-.6)
def rgba(z):
    z=np.asarray(z)
    if z.shape[-1]==3:raise SystemExit('sin alfa')
    return z.astype(np.uint8)
def icono(i,k):
    p=PAA.get(i) or JUG.get(i) or JM.get(i) or T6(Q('5e1826 c8303c ff8a5a fff4e0'));im=lz();n=AB.get(i) or MO[i][0]
    if k==0:pz(im,n,16,16,12 if n[0]!='%' else 14,ANG.get(n,-.3),p);return im
    if k==1:
        n=SB[i];s=9 if n[0]!='%' else 9;pz(im,n,21,10,s*.85,ANG.get(n,.3),p);pz(im,n,11,21,s,ANG.get(n,-.3),p);return im
    yy,xx=np.mgrid[0:32,0:32];X_=xx-15.5;Y_=yy-15.5;r=np.hypot(X_,Y_);q=np.cos(np.arctan2(Y_,X_)*10);im[(r<16)&(q>.15)]=p[2] if len(p)>2 else p[-1];im[r<11.5]=p[3];a,_=PETS[i];return im
def disco(i,k):   # 50x50: orilla, fondo y dibujo, todo del color de la skin
    p=[tuple(int(c) for c in q) for q in (PAA.get(i) or JUG.get(i) or JM.get(i) or Q('5e1826 c8303c ff8a5a fff4e0'))];yy,xx=np.mgrid[0:50,0:50];r=np.hypot(xx-24.5,yy-24.5);z=np.zeros((50,50,4),np.uint8)
    dk=tuple(int(v*.8) for v in p[0]) if i not in('rider','vesper') else (236,190,214)
    z[r<25.2]=(*p[1],255);z[r<21.6]=(*dk,255);s=np.asarray(icono(i,k));m=~((s[...,0]==0)&(s[...,1]==255)&(s[...,2]==0));z[9:41,9:41][m]=np.dstack([s,np.full((32,32),255,np.uint8)])[m]
    if k==2 or not m.any():
        a,_=PETS[i];w=2 if a.shape[1]<=17 else 1;a=np.repeat(np.repeat(a,w,0),w,1);h,b=a.shape[:2];y,x=25-h//2,25-b//2;q=a[...,3]>0;z[y:y+h,x:x+b][q]=a[q]
    return z
if __name__=='__main__':   # a/ico_skins.webp: 9 skins por renglon, 3 iconos cada una, en el orden de PETS
    from PIL import Image
    o=np.zeros((9*50,27*50,4),np.uint8)
    for n,i in enumerate(PETS):
        for k in range(3):o[n//9*50:n//9*50+50,(n%9*3+k)*50:(n%9*3+k)*50+50]=disco(i,k)
    Image.fromarray(o).save(AM+'../../a/ico_skins.webp',lossless=True,quality=100,method=6);print(len(PETS))
