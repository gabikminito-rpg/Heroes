import sys,pickle,json
from motor import *
from hojas_c import *
from rutas import AQ,SAL,FOTOS
from PIL import ImageDraw
from hoja_final import cuadros
S=SAL;PEL=pickle.load(open(AQ+'../efectos/peluche.pkl','rb'))   # lo hace efectos/peluche.py
ORD='mary rider lana brisa astra garra ovillo brigid centella lienza atena lubu kagura thordis zenobia cipria apolonia adama susanoa sora rin yuzu tama mika pip nori kiko'.split()
C=76;o=Image.new('RGBA',(C*3,C*27))
for n,i in enumerate(ORD):
    for k,s in enumerate((PEL[i]['gr'][1],PEL[i]['gr'][0],PEL[i]['ch'][1])):
        s=s[...,:4].copy();s[...,3]=np.where(s[...,3]>0,255,0);im=Image.fromarray(s);im=im.crop(im.getbbox());assert im.width<=C and im.height<=C,(i,im.size);o.paste(im,(k*C+(C-im.width)//2,n*C+C-im.height),im)
o.save(S+'an_peluches.webp',lossless=True)
W=Image.new('RGB',(9*150,3*150),(60,66,90))
for n,i in enumerate(ORD):
    (a,),d=cuadros(i,'I',[0]);a=a.copy();q=np.array(a);al=q[...,3]>150;R=D[i]
    # capucha completa: de la punta de las orejas a un poco abajo de la barbilla
    f=Cu(i,'I',0);x0=meta(i,'I')[5]+G-d['ax'];y0=meta(i,'I')[6]+G-d['ay'];hd=f.H_.copy()
    for o_ in R['ops']:   # con todo y orejas
        if o_['z']=='h' and not o_['orig']:hd|=f.lz(o_['a'])[...,3]>0
    ys,xs=np.nonzero(hd);l,r,t,b=xs.min()-x0,xs.max()-x0,ys.min()-y0,ys.max()-y0
    t=min(t,np.nonzero(al.any(1))[0].min());b=b+6;w=max(r-l,b-t)+8;cx=(l+r)/2;w=int(np.ceil(w/2)*2);bx=int(round(cx-w/2));by=int(round(b-w+2))
    c=Image.new('RGBA',(w,w));c.paste(a.crop((bx,by,bx+w,by+w)),(0,0));q=np.array(c);n_,l_,st_,_z=cv2.connectedComponentsWithStats((q[...,3]>40).astype(np.uint8),connectivity=8);mx=1+st_[1:,4].argmax()
    for z_ in range(1,n_):   # puntas de cola u objeto que entran sueltas por la orilla
        if z_!=mx and (st_[z_,1]+st_[z_,3]>=w-1 or st_[z_,0]<1 or st_[z_,0]+st_[z_,2]>=w-1) and st_[z_,4]<w*w*.05:q[l_==z_]=0
    c=Image.fromarray(q);c.save(S+f'an_{i}_p.webp',lossless=True);W.paste(c.resize((min(140,w),)*2,0) if w>140 else c,(n%9*150+5,n//9*150+5),c.resize((min(140,w),)*2,0) if w>140 else c);d_=ImageDraw.Draw(W);d_.text((n%9*150+4,n//9*150+2),f'{i} {w}',fill='yellow')
W.save(FOTOS+'ret.png')
