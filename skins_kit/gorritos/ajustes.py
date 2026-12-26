"""correcciones por heroina de viste.py. an: medio ancho del torso en px; cx: centro del torso contra los ojos.
noropa/nocab(h,s,v,X,Y): colores que no son ropa / pelo. mas/menos(f): zonas que si / no se tinen. orn: adornos del peinado que se tapan"""
import numpy as np
AJ={}
def T(h,a,b):return (h>=a)&(h<=b) if a<=b else (h>=a)|(h<=b)
AJ['merengue']=dict(cola=0)
AJ['hogaza']=dict(noropa=lambda h,s,v,X,Y:T(h,18,48)&(s>.38)&(v>.4),mas=lambda f:(f.s<.3)&(f.v>.66)&(f.Y>20)&(np.abs(f.X)<62)&~T(f.h,60,300))
AJ['moka']=dict(noropa=lambda h,s,v,X,Y:(s<.16)&(v>.7))
AJ['miel']=dict(cola=0,quita=lambda f:(f.s<.34)&(f.v>.5)&(f.Y<30)&(np.abs(f.X)>38)&(np.abs(f.X)<78)&~f.piel)
AJ['zumbi']=dict(cola=0,noropa=lambda h,s,v,X,Y:(s<.3)&(v>.6)&(np.abs(X)>30))
AJ['carmin']=dict(fx=lambda f:(f.k=='U')&(f.al>0)&~f.piel&~f.osc&~f.cara&((f.al<245)|T(f.h,5,40)&(f.s>.45)&(np.hypot(f.X,f.Y-30)>50))|(f.dt>15)&(f.al>0)&~f.cara&~f.piel&~f.osc)
AJ['mei']=dict(mas=lambda f:T(f.h,340,16)&(f.s>.5)&(f.v>.25)&(f.Y>14)&(np.hypot(f.X,f.Y-50)<105))
rosa=lambda h,s,v:T(h,318,12)&(s>.18)
AJ['sakura']=dict(cola=1,nocab=lambda h,s,v,X,Y:rosa(h,s,v)|T(h,12,45)&(s>.3),orn=lambda X,Y:X<24,frente=lambda f,fr:(f.piel&(f.dcm>8)|f.ro&(f.Y>-20)|T(f.h,8,32)&(f.s>.35)&(f.v<.72)&(f.Y>-26)&(f.k!='I'))&f.gm,dq=9)
AJ['hiedra']=dict(nocab=lambda h,s,v,X,Y:(np.abs(X)>40)|T(h,8,45)&(s>.3),noropa=lambda h,s,v,X,Y:T(h,8,45)&(s>.3),an=22)
AJ['flora']=dict(cola=0,noropa=lambda h,s,v,X,Y:T(h,180,225)&(s>.3),mas=lambda f:T(f.h,72,165)&(f.s>.3)&(f.Y>12)&(np.hypot(f.X,f.Y-50)<62))
AJ['girasol']=dict(an=30,noropa=lambda h,s,v,X,Y:T(h,6,33)&(s>.42)&(v<.8)&(Y<74)|T(h,33,66)&(s>.55)|T(h,60,130)&(s>.35),mas=lambda f:T(f.h,140,190)&(f.s>.14)&(f.Y>12))
AJ['ola']=dict(orn=0,mas=lambda f:T(f.h,165,205)&(f.s>.25)&(f.Y>12)&(np.abs(f.X)<30)&(f.Y<74),fx=lambda f:(f.al>0)&~f.piel&~f.osc&~f.cara&((f.dt>15)|(f.al<235)&(f.dt>6)|(f.k=='S')&T(f.h,165,210)&(f.v>.7)&~((np.abs(f.X)<24)&(f.Y>12)&(f.Y<62))))
AJ['chilena']=dict(orn=1,vuela=70)
AJ['confeti']=dict(orn=0,cola=0,frente=lambda f,fr:(f.piel&(f.dcm>9)|f.ro&(f.Y>-10)|(T(f.h,205,236)&(f.s>.55)|T(f.h,346,8)&(f.s>.72)|T(f.h,41,58)&(f.s>.66)&(f.v>.8)&(f.dcm>14)))&f.gm&~f.fx,fmin=60)
AJ['disco']=dict(orn=0,mas=lambda f:T(f.h,300,345)&(f.s>.3)&(f.Y>10))
AJ['tala']=dict(orn=lambda X,Y:X<0,quita=lambda f:(f.s<.25)&(f.v>.6)&(f.Y<2)&(f.X<-30)&(f.X>-84))
AJ['anzuelo']=dict(cola=0)
AJ['faro']=dict()
AJ['paleta']=dict(noropa=lambda h,s,v,X,Y:(T(h,350,40)&(s>.25)&(v<.72)|(v<.3))&(Y<76))
AJ['curita']=dict(vuela=76)
AJ['mariposa']=dict(cola=0)
AJ['clic']=dict(noropa=lambda h,s,v,X,Y:T(h,4,30)&(s>.4)&(np.abs(X)>24)&(Y<44)|(s<.2)&(v<.6))
AJ['aguja']=dict(noropa=lambda h,s,v,X,Y:T(h,340,14)&(s>.45),mas=lambda f:T(f.h,255,300)&(f.s>.12)&(f.Y>10),fx=lambda f:(f.al>0)&~f.piel&~f.osc&~f.cara&~f.orn&((f.dt>15)|(f.al<235)&(f.dt>7)|(f.k=='U')&T(f.h,335,14)&(f.s>.4)&(f.Y>-70)&~f.orn))
AJ['pixie']=dict(noropa=lambda h,s,v,X,Y:T(h,122,215)|T(h,33,58)&(s>.4))
AJ['patina']=dict(orn=0,noropa=lambda h,s,v,X,Y:(s<.17)&(np.abs(X)>30)&(Y<58),vuela=76)
AJ['nova']=dict(mas=lambda f:(T(f.h,300,350)&(f.s>.05)|(f.s<.12)&(f.v>.55))&(f.Y>16),cola=0)
AJ['estela']=dict(noropa=lambda h,s,v,X,Y:T(h,256,300)&(v>.38)|T(h,20,50)&(s>.35),mas=lambda f:T(f.h,215,258)&(f.s>.3)&(f.v<.6)&(f.Y>-70))
_mo=lambda f:(f.Y<-14)&(np.hypot(f.X,f.Y+6)<86)
AJ['mei']['mono']=_mo;AJ['carmin']['mono']=_mo
for i in('curita','tala','chilena'):AJ[i]['cima']=-120
AJ['chilena']['vuela']=62;AJ['curita']['vuela']=66
def _red(f,a):   # la red del sombrero de Miel que quedaba junto a la cara
    q=f.cara&f.dome&(f.X>20)&(f.s<.3)&(f.v>.45)&~f.piel&(f.Y<26);a[q]=(138,68,24,255)
AJ['miel']['fin']=_red
AJ['disco']['quita']=lambda f:T(f.h,285,350)&(f.l>.5)&(f.Y<14)&(np.hypot(f.X,f.Y+8)<112)&(np.abs(f.X)>30)&~f.piel
AJ['faro']['ga']=2;AJ['confeti']['ga']=2
AJ['chilena'].update(vuela=0,hp=70,quita=lambda f:f.fx&(f.k=='U')&(f.Y<24)&(f.X<34)&(np.hypot(f.X,f.Y+8)<135))
