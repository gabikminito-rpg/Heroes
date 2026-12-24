"""cabezas de animal a partir de las capuchas: chica (1 px por celda) y grande (scale2x), con la boca abierta o cerrada"""
import sys,os;AQE=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,AQE+'../cuadros');sys.path.insert(0,AQE)
from motor import *
import pickle
def s2x(a,pr=None):   # pr: zona donde se respeta el dibujo tal cual (ojos, hocico, orejas), sin redondear
    p=np.pad(a,((1,1),(1,1),(0,0)));v=(p[...,0].astype(int)<<24)|(p[...,1].astype(int)<<16)|(p[...,2].astype(int)<<8)|p[...,3];E=v[1:-1,1:-1];B,D_,F,H=v[:-2,1:-1],v[1:-1,:-2],v[1:-1,2:],v[2:,1:-1];o=np.zeros((E.shape[0]*2,E.shape[1]*2),np.int64);c=(B!=H)&(D_!=F)
    if pr is not None:   # tampoco donde cruzan dos diagonales: ahi salian motitas de tablero
        k=(E[:-1,:-1]==E[1:,1:])&(E[1:,:-1]==E[:-1,1:])&(E[:-1,:-1]!=E[1:,:-1]);z=np.zeros(E.shape,bool)
        for a_,b_ in((0,0),(0,1),(1,0),(1,1)):z[a_:a_+k.shape[0],b_:b_+k.shape[1]]|=k
        c&=~(pr|z)
    o[::2,::2]=np.where(c&(D_==B),D_,E);o[::2,1::2]=np.where(c&(B==F),F,E);o[1::2,::2]=np.where(c&(D_==H),D_,E);o[1::2,1::2]=np.where(c&(H==F),F,E)
    return np.stack([(o>>24)&255,(o>>16)&255,(o>>8)&255,o&255],-1).astype(np.uint8)
FIN={'lana','brisa','astra','garra','ovillo','brigid'}
def arma(i,paso):
    R=D[i];h,w=R['hood'].shape[:2];a=np.zeros((h,w,4),np.uint8);hd=R['hood']
    def put(t,m):a[m]=t[m]
    A=R['A'].astype(bool);H=R['H'].astype(bool);yy,xx=np.mgrid[0:h,0:w];X=(xx+.5-M-R['o'][0])/R['u'][0];Y=(yy+.5-M-R['o'][1])/R['u'][1];cx,cy,rx,ry=R['op']
    put(hd,hd[...,3]>0);C=R['C']
    for o in R['ops']:
        if o['orig'] or o['z']!='h':continue
        t=o['a'];m=t[...,3]>0
        if o['cap']=='b':m&=(a[...,3]==0)&~A
        elif o['m']=='hood':m&=H
        put(t,m)
    bo=A&(a[...,3]==0)|A&(Y>cy-ry+1.2)&~((a[...,3]>0)&(Y<cy-ry+2.4))
    u,v=R['u'];ys=np.arange(M+R['o'][1]-13*v+v*paso/2,M+R['o'][1]+(R['ych']+2)*v,v*paso);xs=np.arange(M+R['o'][0]-12*u+u*paso/2,M+R['o'][0]+46*u,u*paso)
    ys,xs=ys[(ys>=0)&(ys<h)].astype(int),xs[(xs>=0)&(xs<w)].astype(int);g=lambda q:q[ys][:,xs]
    s=g(a);b=g(bo);XX,YY=g(X),g(Y);out=[]
    for abre in (1,0):
        q=s.copy()
        if abre:
            q[b]=(110,18,44,255);q[b&(((XX-cx)/(rx*.62))**2+((YY-cy-ry*.62)/(ry*.5))**2<1)]=(255,120,140,255)
            top=b&~np.roll(b,1,0);t=top|np.roll(top,1,0)&b
            for k in(-1,1):q[t&(abs(XX-cx-k*rx*.45)<.8)]=(255,255,255,255);q[np.roll(t,1,0)&b&(abs(XX-cx-k*rx*.45)<.6)]=(255,255,255,255)
        else:
            q[b]=(*K(C[1]),255);q[b&(XX<cx-rx*.5)]=(*K(C[2]),255);q[b&(((XX-cx)/(rx*.8))**2+((YY-cy-ry*.2)/(ry*.7))**2<1)]=(*K(C[0] if i=='garra' else R['barr'][1] if R['barr'] else C[0]),255)
            for k in(-1,1):q[b&(abs(np.hypot(XX-cx-k*2.2,YY-cy+1.4)-2.2)<.5*max(1,paso))&(YY>cy-1.2)]=(*K(C[4]),255)
        # cierra por abajo
        m=q[...,3]>0;gm=dil(m,1)&~m;q[gm]=(*K(C[4]),255);out.append(q)
    pr=~b&(cv2.distanceTransform((np.pad(s[...,3]>0,3)).astype(np.uint8),cv2.DIST_C,3)[3:-3,3:-3]>2)
    al=(out[0][...,3]>0)|(out[1][...,3]>0);r=np.where(al.any(1))[0];c=np.where(al.any(0))[0];k=np.s_[r.min():r.max()+1,c.min():c.max()+1];return [q[k] for q in out],pr[k]
if __name__=='__main__':
    S={}
    for i in IDS:
        ch,pr=arma(i,1.);gr=arma(i,.5)[0] if i in FIN else [s2x(q,pr) for q in ch];S[i]=dict(ch=ch,gr=gr,pr=None if i in FIN else np.repeat(np.repeat(pr,2,0),2,1))
    pickle.dump(S,open(AQE+'peluche.pkl','wb'))
    o=Image.new('RGB',(9*200,3*190),(86,92,120))
    for n,i in enumerate(IDS):
        x,y=n%9*200,n//9*190
        for k,q in enumerate((S[i]['gr'][0],S[i]['gr'][1],S[i]['ch'][0])):
            im=Image.fromarray(q);z=1 if k<2 else 1;im=im.resize((int(im.width*1.25),int(im.height*1.25)),0) if 0 else im;o.paste(im,(x+[2,84,164][k],y+4),im)
        ImageDraw.Draw(o).text((x+2,y+150),f'{i} {S[i]["gr"][0].shape[:2]} {S[i]["ch"][0].shape[:2]}',fill='yellow')
    o.resize((o.width,o.height),0).save(AQE+'../cuadros/fotos/pel.png')
