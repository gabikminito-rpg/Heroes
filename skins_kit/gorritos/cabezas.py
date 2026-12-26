"""la fruta (o monstruo) entera con su carita, para los efectos: ch = 1 px por celda, gr = 2x. Sale a datos/peluche.pkl"""
from g0 import *
import disenos as Z
from disenos import *
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,AQ+'../animalitos/cuadros')
def entera_f(i,ab):
    n,f,at,r=TODOS[i];t=T(260,260,132,140);d=t.el(-.4,-1,15.6,14.4);no=np.zeros_like(d);S=(ojos_,)=(Z.ojos,)
    Z.ojos=lambda *a,**k:None;o2=Z.sonr,Z.chap,Z.cari;Z.sonr=Z.chap=Z.cari=lambda *a,**k:None
    if i=='estela' or i=='confeti':pass
    f(t,d,no);Z.ojos=S[0];Z.sonr,Z.chap,Z.cari=o2
    if i in('faro',):   # el platano: cuerpo de cascara completo
        t.p(d&(t.Y>-6),'#ffd93a');t.p(d&(t.Y>-6)&(t.X<-10),'#d8a424')
    if i=='aguja':t.p((abs(t.X+.4)<15)&(t.Y>-1.6)&(t.Y<.4),'#fff0dc')
    y=2.6;osc='#ffffff' if i in('nova','disco') and 0 else OL
    for k in(-1,1):
        t.p(t.el(k*5.4,y-1,1.7,2.3),OL);t.p(t.el(k*5.4+.6,y-2,.6,.7),'#ffffff');t.p(t.el(k*8.8,y+2.4,1.9,1.1),'#ff8fa8')
    if ab:t.p(t.el(0,y+4.4,4.6,4),OL);t.p(t.el(0,y+4.4,3.6,3),'#8a1a34');t.p(t.el(0,y+6,2.6,1.4),'#ff7a90')
    else:t.p((np.abs(t.X)<2.2)&(np.abs(t.Y-y-2.6)<.5),OL);t.p((np.abs(np.abs(t.X)-2.4)<.6)&(np.abs(t.Y-y-1.8)<.6),OL)
    n_,l,st,_=cv2.connectedComponentsWithStats((t.a[...,3]>0).astype(np.uint8),connectivity=8);q=1+st[1:,4].argmax();t.a[l!=q]=0
    return t.a
SINOJOS=('solenne','melodia','cronia','brasa','arcana')
def entera(i,ab):
    if i in FR or i in SINOJOS:return entera_f(i,ab)
    n,f,at,r=TODOS[i];t=T(260,260,132,140);d=t.el(-.4,-5.4,14.6,12.6);no=np.zeros_like(d);o2=Z.sonr,Z.chap;Z.sonr=Z.chap=lambda *a,**k:None;f(t,d,no);Z.sonr,Z.chap=o2;y=-3.4
    for k in(-1,1):t.p(t.el(.4+k*8,y-.6,1.9,1.1),'#ff8fa8')
    if ab:t.p(t.el(.4,y+.8,3.6,3),OL);t.p(t.el(.4,y+.8,2.7,2.1),'#8a1a34');t.p(t.el(.4,y+2,2,1),'#ff7a90')
    else:t.p((np.abs(t.X-.4)<2.2)&(np.abs(t.Y-y-.6)<.5),OL);t.p((np.abs(np.abs(t.X-.4)-2.4)<.6)&(np.abs(t.Y-y+.2)<.6),OL)
    n_,l,st,_=cv2.connectedComponentsWithStats((t.a[...,3]>0).astype(np.uint8),connectivity=8);q=1+st[1:,4].argmax();t.a[l!=q]=0
    return t.a
def s2x(a):
    p=np.pad(a,((1,1),(1,1),(0,0)));v=(p[...,0].astype(int)<<24)|(p[...,1].astype(int)<<16)|(p[...,2].astype(int)<<8)|p[...,3];E=v[1:-1,1:-1];B,D_,F,H=v[:-2,1:-1],v[1:-1,:-2],v[1:-1,2:],v[2:,1:-1];o=np.zeros((E.shape[0]*2,E.shape[1]*2),np.int64);c=(B!=H)&(D_!=F)
    k=(E[:-1,:-1]==E[1:,1:])&(E[1:,:-1]==E[:-1,1:])&(E[:-1,:-1]!=E[1:,:-1]);z=np.zeros(E.shape,bool)
    for a_,b_ in((0,0),(0,1),(1,0),(1,1)):z[a_:a_+k.shape[0],b_:b_+k.shape[1]]|=k
    c&=~z;o[::2,::2]=np.where(c&(D_==B),D_,E);o[::2,1::2]=np.where(c&(B==F),F,E);o[1::2,::2]=np.where(c&(D_==H),D_,E);o[1::2,1::2]=np.where(c&(H==F),F,E)
    return np.stack([(o>>24)&255,(o>>16)&255,(o>>8)&255,o&255],-1).astype(np.uint8)
if __name__=='__main__':
    S={}
    for i in TODOS:
        A_=[entera(i,1),entera(i,0)];m=(A_[0][...,3]>0)|(A_[1][...,3]>0);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];k=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];ch=[q[k] for q in A_];S[i]=dict(ch=ch,gr=[s2x(q) for q in ch],pr=np.zeros((ch[0].shape[0]*2,ch[0].shape[1]*2),bool))
    pickle.dump(S,open(DAT+'peluche.pkl','wb'))
    o=Image.new('RGB',(9*170,6*110),(86,92,120))
    for n,i in enumerate(S):
        x,y=n%9*170,n//9*110
        for q,z in enumerate((S[i]['gr'][0],S[i]['gr'][1])):
            im=Image.fromarray(z);o.paste(im,(x+q*84,y+108-im.height),im)
    o.save('/home/claude/pe.png')
