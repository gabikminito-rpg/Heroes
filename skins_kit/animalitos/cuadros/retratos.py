import sys,pickle,json
sys.path.insert(0,'/home/claude/w');sys.path.insert(0,'/home/claude/w/an')
from motor import *
from hojas_c import *
from hoja_final import cuadros
S='/home/claude/w/an/sal/';PEL=pickle.load(open('/home/claude/w/fx/peluche.pkl','rb'))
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
    f=Cu(i,'I',0);x0=meta(i,'I')[5]+G-d['ax'];y0=meta(i,'I')[6]+G-d['ay'];hd=f.H_;ys,xs=np.nonzero(hd);l,r,t,b=xs.min()-x0,xs.max()-x0,ys.min()-y0,ys.max()-y0
    t=min(t,np.nonzero(al.any(1))[0].min());b=b+6;w=max(r-l,b-t)+8;cx=(l+r)/2;w=int(np.ceil(w/2)*2);bx=int(round(cx-w/2));by=int(round(b-w+2))
    c=Image.new('RGBA',(w,w));c.paste(a.crop((bx,by,bx+w,by+w)),(0,0));c.save(S+f'an_{i}_p.webp',lossless=True);W.paste(c.resize((min(140,w),)*2,0) if w>140 else c,(n%9*150+5,n//9*150+5),c.resize((min(140,w),)*2,0) if w>140 else c);d_=ImageDraw.Draw(W);d_.text((n%9*150+4,n//9*150+2),f'{i} {w}',fill='yellow')
W.save('ret.png')
