"""que es pelo, ropa, objeto y efecto en cada heroina"""
import numpy as np
REG={}
def glo(f,a=200):return (f.al>0)&(f.al<a)&(f.L>.32)
Y=lambda f:f.Y-f.ych
OSCURA=dict(grueso=lambda f:Y(f)>-1,osc=.3,ilin=.035)
tor=lambda x0=9,x1=19,y0=0,y1=11:(lambda f:f.b(x0,f.ych+y0,x1,f.ych+y1))
def de(f,k,a,b):return f.k==k and a<=f.j<=b
REG['pip']=dict(OSCURA,pelo=lambda f:f.gri(.16,.42)&(f.X<22)&((f.Y<f.ych+1)&~((f.X>17.5)&(f.Y>12))|(f.X<6.5)&(Y(f)<(1 if de(f,'A',11,19) else 9))|(f.X<8)&(Y(f)<(1 if de(f,'A',11,19) else 4))),suelto=lambda f:(f.X<5.4)&(f.Y>14.5),
 prop=lambda f:f.gri(.2,.4)&((Y(f)>1)&(f.X>7)|(f.X>17.5)&(f.Y>12)|(f.X>=22)|(de(f,'A',11,19)&(Y(f)>1)))|f.col(20,50,.5,1,.55)&(f.X>17),ropa=lambda f:(f.col(5,40,.55)&(Y(f)>-1)),limpia=tor(9,18),fx=lambda f:f.col(160,215,.12,1,.6),pie=lambda f:Y(f)>13.2)
def nmart(f):
    from motor import cc,dil,el
    if f.k=='I' or f.k=='A' and f.j in(0,1,26,27) or f.k=='S' and f.j<3:return f.b(16.2,23.4,20.6,27.8)&f.on&(f.L<.42)&~f.piel if f.k=='I' or f.k=='A' and f.j<2 else np.zeros_like(f.on)
    if f.k=='S' and (f.j<5 or f.j>30):return np.zeros_like(f.on)
    from motor import banda
    m=f.gri(.3,.33,.8)&(f.L<.75);m=cc(m,60)[0];q=dil(m,7,el)&f.on&(f.L<.75)&~f.col(330,20,.2,1,.55)
    if de(f,'A',11,24):q|=f.on&(f.X>21)&(Y(f)>-1)&~f.piel
    if de(f,'S',5,13):q|=f.on&~f.piel&banda(f,5,9.8,25.4,6.8,1.25)
    return q
REG['nori']=dict(OSCURA,pelo=lambda f:f.col(325,14,.14,.75,.5)&~((f.v>.9)&(f.s<.2)),suelto=lambda f:((f.X<9)|(f.X>23.6))&(f.Y>3),sueltoH=1,prop=nmart,ropa=lambda f:(f.gri(.16,.6)&(np.abs(f.X-16)<7.5)|f.col(200,260,.1,1,.3,.8))&(Y(f)>0),grueso=lambda f:Y(f)>-1.5,limpia=tor(11,21),pie=lambda f:Y(f)>13.4,
 gpelo=lambda f:(f.Y<9)&((f.X<9.6)|(f.X>22)))
REG['kiko']=dict(OSCURA,pelo=lambda f:(f.col(345,32,.16,.62,.14,.55)&(f.X<19)&((Y(f)<0)|(f.X<7)&(Y(f)<7)))|f.col(340,10,.55,1,.35)&(f.Y<11),suelto=lambda f:(f.X<6.2)&(f.Y>14),
 prop=lambda f:f.on&(f.X>18.6)&~f.col(215,260,.2,1,0,.5)&~f.col(8,40,.1,.45,.8)&(f.L>.2),ropa=lambda f:(f.gri(.22,.55)|f.col(200,270,.15)|f.col(340,12,.5,1,.3))&(Y(f)>-.6)&(f.X<19),limpia=tor(9,18),pie=lambda f:Y(f)>14,fx=lambda f:f.col(30,75,.05,.7,.93)&(f.X>21))
REG['yuzu']=dict(OSCURA,pelo=lambda f:(f.on&(f.X<4.6)&(Y(f)<2.6)&~f.piel)|(f.col(150,205,.2,1,.25)&(f.X<19.5)&(Y(f)<4.5))|(f.on&(f.Y<9)&(f.L<.45)),grueso=lambda f:Y(f)>-1,gpelo=lambda f:f.Y<10,prop=lambda f:f.col(150,215,.15,1,.3)&((f.X>19.5)|(Y(f)>4.5)&(Y(f)<13))|(f.b(11.2,23,18.2,27.6)&f.on&~f.piel if f.k=='I' or de(f,'S',0,2) or de(f,'S',32,35) else f.on&(f.X>20)&(f.L<.5)&~f.piel&(Y(f)>-2.6) if f.k=='A' else np.zeros_like(f.on)),ropa=lambda f:(f.gri(.25,.35)|f.col(200,290,.05,1,.2))&(Y(f)>0),limpia=tor(6,18.5,0,13),pie=lambda f:Y(f)>14)
REG['tama']=dict(OSCURA,aj=lambda k,j:(-9,0) if k=='A' else (0,0),pelo=lambda f:f.col(255,330,.08,.6,.45)&(f.Y<f.ych+.6),prop=lambda f:((f.gri(.12,.8)|f.col(8,45,.12,.7,.35,.8))&(Y(f)>-3)&((f.X>17.5)|(f.X<4))),ropa=lambda f:(f.col(240,345,.05)|f.gri(.2,.5))&(Y(f)>.4),limpia=tor(9,18),pie=lambda f:Y(f)>13.6,fx=lambda f:f.col(255,320,.02,.45,.8)&(((f.X>21)|(f.X<1))&(f.Y>7)) if f.k=='A' else f.gri(.2,.85)&(Y(f)>3)&((f.X>20)|(f.X<6)) if f.k=='S' and (3<=f.j<=5 or 19<=f.j<=22) else np.zeros_like(f.on))
REG['mika']=dict(brazo=lambda f:(f.Y>f.ych-1.5)|(f.k=='S')&(6<f.j<29)&((f.X<5)|(f.X>21)),alzada=lambda f:f.Y<f.ych+1,pelo=lambda f:(f.on&(f.X<3.4)&(Y(f)<2)&~f.piel&(f.k!='S'))|f.col(8,34,.5,1,.42)&~((Y(f)>4)&(f.L<.45))|((f.col(35,60,.4,1,.7)&(f.Y<11)&(f.X<10)) if f.k!='S' or f.j<7 else np.zeros_like(f.on)),prop=lambda f:f.col(5,35,.3,.75,.15,.62)&(Y(f)>1)&(f.X<11),ropa=lambda f:f.col(90,215,.1,1,.1)|f.gri(.2,.5)&(Y(f)>0)|f.col(5,30,.4,.8,.2,.62)&(Y(f)>0)&(f.X>=11),osc=.2,limpia=tor(9,19,0,12),pie=lambda f:Y(f)>13,
 fx=lambda f:(f.col(34,62,.25,1,.8)|f.gri(.2,.93)&(Y(f)<13)&((f.X<2)|(f.X>24))) if f.k=='S' and 5<=f.j<=34 else np.zeros_like(f.on))

def comp(f,m,mn,**k):
    from motor import cc
    return cc(m,mn)[0]
def cero(f):return np.zeros_like(f.on)
REG['sora']=dict(OSCURA,frenteA=lambda f,q:(q['ropa']|q['piel']|q['prop']|q['lin'])&(f.X>21.4)&(f.k=='S' and 3<=f.j<=14),pelo=lambda f:f.col(196,226,.45,1,.42)&~((Y(f)>.8)&(f.X>6))&~((f.X>20)&(f.s<.6)&(f.v>.8))|f.col(35,60,.4,1,.5)&(f.Y<12),suelto=lambda f:(f.X<7)&(f.Y>15)|(f.X<4.6)&(f.Y>6)&(f.k in 'SB'),
 prop=lambda f:f.on&(f.X>20.4)&(Y(f)>-4)&~f.piel&~f.col(200,240,.3,1,.1,.5)&(f.L>.2)&(f.k!='B'),ropa=lambda f:(f.col(195,250,.2,1,.12)|f.gri(.3,.3))&(Y(f)>-1)|f.col(205,250,.25,1,.1,.48)&(f.X>20)&(f.Y>7)&de(f,'S',3,14),grueso=lambda f:(Y(f)>-1)|(f.X>21)&(f.Y>8)&de(f,'S',3,14),limpia=tor(9,20),pie=lambda f:Y(f)>13.6,
 fx=lambda f:f.col(165,215,.1,1,.78)&((f.X>20)|(f.X<-2))&(f.Y>6)&(f.k=='A' and 5<=f.j<=14 or f.k=='S')|(f.on&(f.L<.3)&((f.X>27)|(f.X<-1)) if f.k=='B' and 9<=f.j<=32 else cero(f)))
def guit(f):
    from motor import banda
    np_=f.on&~f.piel
    if de(f,'A',3,18):return np_&((f.L<.36)&(Y(f)>5.4)&(Y(f)<12.4)&(f.X<19.6)|banda(f,15,8,34,1,1.8)&(f.X>15.6))
    if de(f,'B',5,26):return np_&((f.L<.36)&(Y(f)>5.2)&(Y(f)<13)&(f.X<18.4)|banda(f,14,7.6,37,-1.8,1.7)&(f.X>15))
    if de(f,'S',3,30):return np_&((f.L>.25)&f.e(17.2,f.ych+6,7.4,5.8)&~f.col(335,4,.5,1)|banda(f,18,6,41,-3.6,2)&(f.X>20))
    return cero(f)
REG['rin']=dict(OSCURA,aj=lambda k,j:(-9,0) if k=='A' and 2<j<19 else (0,0),pelo=lambda f:f.col(338,14,.5,1,.3)&((Y(f)<.4)|(f.X<9)&(Y(f)<4))|(f.on&(f.L<.35)&(f.Y>6)&(f.Y<18)&((f.X<10.6)|(f.X>27))),prop=guit,ropa=lambda f:(f.col(335,15,.4,1,.2)|f.gri(.2,.45))&(Y(f)>0),grueso=lambda f:Y(f)>-1.2,limpia=tor(12,23),pie=lambda f:Y(f)>13.4)
AMA=lambda f:f.col(40,68,.18,1,.82)
REG['thordis']=dict(osc=.26,pelo=lambda f:f.col(340,14,.55,1,.3)&~f.col(8,30,.2,1,0,.45),suelto=lambda f:(f.Y>18.6)|(f.X<1.6)&(f.Y>6),sueltoH=0,ropa=lambda f:(f.gri(.2,.5)|f.col(20,60,.02,.4,.5))&(Y(f)>-1)|f.col(8,45,.3,1,.12,.62)&(Y(f)>12.4),prop=lambda f:f.col(8,45,.3,1,.1,.62)&(Y(f)>-6)&(Y(f)<=12.4)&~f.b(8,20,20,34),limpia=tor(5,24,0,13),pie=lambda f:Y(f)>13.4,brazos=1,manopiel=1,
 fx=lambda f:AMA(f)&(f.k=='A' and 5<=f.j<=23 or f.k=='S' and 5<=f.j<=31 or f.k=='I' and 5<=f.j<=30)&(((f.s>.3)&(f.v>.9))|(f.X>21)|(f.X<2)))
REG['zenobia']=dict(osc=.3,pelo=lambda f:(f.gri(.24,.5)|f.col(28,60,.3,1,.4))&(f.Y<f.ych+.3)&(f.X<26.4)|f.gri(.24,.5)&(f.X<6)&(Y(f)<3),suelto=lambda f:(f.X<8)&(f.Y>13)|(f.X<3.4)&(f.Y>3),ropa=lambda f:(f.gri(.3,.35)|f.col(25,60,.2,1,.4))&((Y(f)>.3)|(f.X>=26.4)),limpia=tor(9,25,0,12.6),brazos=1,lmano=3,pie=lambda f:Y(f)>13,alzada=lambda f:f.Y<f.ych+1,
 brazo=lambda f:(f.Y>f.ych-1.5)|(f.X>27)&(f.Y>-4),fx=lambda f:f.col(40,65,.1,1,.85)&((f.k=='A')&(f.X>24)&(f.v>.94)&(7<=f.j<=17)|(f.k=='I')&(f.v>.96)&((f.Y<9)|(f.X>27))))
REG['cipria']=dict(osc=.26,pelo=lambda f:f.col(30,58,.26,1,.4)&((Y(f)<1)|(f.X<8)|(f.X>20.6))&~f.col(8,32,0,.3,.85),suelto=lambda f:(f.Y>19)&((f.X<9)|(f.X>19.4)),prop=lambda f:f.col(330,14,.3,1,.3)&(f.Y>1.6)&(f.Y<11.4)&(np.abs(f.X-14.4)>4.4)&(np.abs(f.X-14.4)<12.5),
 ropa=lambda f:(f.gri(.16,.5)|f.col(20,60,.1,1,.4))&(Y(f)>0)&(f.X>=8)&(f.X<=20.6)|f.gri(.2,.5)&(Y(f)>3),limpia=tor(6,24,0,13.6),brazos=1,lmano=3,pie=lambda f:Y(f)>14,fx=lambda f:f.col(315,20,.08,.6,.8)&~f.piel&(f.h>25)&((np.abs(f.X-14.4)>12.6)|(f.Y<0)|(Y(f)>3))&~((f.Y>1)&(f.Y<11.4)&(np.abs(f.X-14.4)<12.6)))
REG['apolonia']=dict(osc=.3,piel=lambda f:f.col(16,38,.12,.52,.8),pelo=lambda f:f.col(28,54,.52,1,.35)&((Y(f)<.6)|(f.X<6.4)|(f.X>20)&(Y(f)<4)),suelto=lambda f:(f.Y>19)&(Y(f)<6)&((f.X<7)|(f.X>19.6))|(f.X<-1)&(f.Y>8),ropa=lambda f:(f.gri(.3,.55)|f.col(20,60,.05,1,.35))&(Y(f)>0),limpia=tor(5,22,0,12),brazos=1,lmano=3,pie=lambda f:Y(f)>13,alzada=lambda f:f.Y<f.ych+1,brazo=lambda f:(f.Y>f.ych-1.5)|(f.k in 'SB')&((f.X<3)|(f.X>23)),
 fx=lambda f:f.col(38,66,.1,1,.88)&((f.X>21)|(f.Y<0)|(f.X<0)&(f.k=='B'))&(f.k=='A' and 6<=f.j<=18 or f.k=='B'))
REG['adama']=dict(oculta=lambda f,n:n==7 and (de(f,'S',3,31) or de(f,'B',6,36)),osc=.24,pelo=lambda f:f.col(28,56,.26,1,.4)&(Y(f)<1)|f.col(60,170,.15,1,.08)&(f.Y<10),ropa=lambda f:(f.col(50,170,.15,1,.08)|f.gri(.2,.5))&(Y(f)>-1),limpia=tor(4,23,0,12),brazos=1,enmano={7:(20.6,28.6)},lmano=3.6,pie=lambda f:Y(f)>13,alzada=lambda f:f.Y<f.ych+1,brazo=lambda f:(f.Y>f.ych-1.5)|(f.k in 'SB')&((f.X<3)|(f.X>24)))
REG['susanoa']=dict(OSCURA,piel=lambda f:f.col(8,40,.1,.52,.74)&~((np.abs(f.X-17)<6)&(Y(f)>.6)),pelo=lambda f:(f.col(215,275,.12,1,.12)|f.col(340,14,.4,1,.3)|f.gri(.25,.6))&((f.Y<f.ych+(-3.4 if (de(f,'A',5,22) or de(f,'S',2,23) or de(f,'B',13,36)) else .4))&(f.X<26)|(f.X<8.4)&(Y(f)<9)|(f.X>25.4)&(f.Y>6)&(Y(f)<6)&(f.k=='I')),grueso=lambda f:(Y(f)>(-3 if (de(f,'A',5,22) or de(f,'S',2,23) or de(f,'B',13,36)) else -.8))&~((f.X<8.4)&(Y(f)<9))&~((f.X>25.4)&(Y(f)<6)&(f.k=='I')),gpelo=lambda f:(f.X<8.4)|(f.X>25.4),
 prop=lambda f:f.gri(.3,.42)&((Y(f)>0)&(Y(f)<13)&((f.X>23)|(f.X<9))|(f.X>24)&(f.Y>4))|f.col(20,50,.3,.9,.3)&((f.X>23)|(f.X<9))&(Y(f)>0),ropa=lambda f:(f.col(195,265,.15,1,.1)|f.col(20,50,.25,1,.3)|f.gri(.25,.4))&(Y(f)>0),limpia=tor(11,24,0,14),pie=lambda f:Y(f)>14.6,
 fx=lambda f:(f.col(170,300,.08,1,.72)|f.gri(.2,.9))&(f.X>21) if f.k=='S' and 3<=f.j<=20 else f.gri(.2,.6)&(f.X>22) if f.k=='A' and 6<=f.j<=11 else cero(f))

REG['lienza']=dict(osc=.24,pelo=lambda f:f.col(26,56,.24,1,.45)&(Y(f)<.6)|f.col(36,56,.24,.62,.5)&((f.X<7.4)|(f.X>21.4))&(Y(f)<7)&(f.k!='I'),ropa=lambda f:(f.col(24,50,.3,1,.4)|f.gri(.24,.55)&(np.abs(f.X-15)<5.5)|f.gri(.3,.12,.5)|f.gri(.3,.4)&(Y(f)>10.6))&(Y(f)>.3)&(Y(f)<17),grueso=lambda f:(Y(f)>6)&(Y(f)<13)&(np.abs(f.X-14)<8),limpia=tor(8,21,0,8),pie=lambda f:Y(f)>12.8,
 prop=lambda f:(f.gri(.2,.6)&(Y(f)>2)&(Y(f)<11.6)&((f.X<11.4) if f.k=='I' else (f.X>17.4)))|f.col(5,34,.35,1,.2,.85)&~f.piel&((f.X>21)|(f.X<6)) ,
 fx=lambda f:((f.col(165,215,.35,1,.5)|f.col(300,345,.5,1,.4)|f.col(38,58,.72,1,.85)&((Y(f)>8)|(np.abs(f.X-15)>9)))&(Y(f)>-9) if de(f,'A',22,64) else (f.col(245,300,.3,1,.1)|f.on&(f.L<.12)&(np.hypot(f.X-15,(f.Y-20))>13)) if de(f,'U',2,35) else (f.col(40,75,.3,1,.8)&(f.X<2)|f.on&(f.X>23)&(f.s>.2)|f.gri(.2,.8)&(f.X>22)) if de(f,'S',25,32) else cero(f)))
REG['centella']=dict(osc=.22,pelo=lambda f:f.col(335,14,.6,1,.3)&(f.Y<f.ych-6)|(f.on&(f.L<.3)&(f.Y<f.ych-3)),gpelo=lambda f:f.Y<f.ych-2,piel=lambda f:f.col(8,34,.2,.6,.75),ropa=lambda f:(f.col(335,14,.55,1,.2)|f.gri(.2,.5))&(Y(f)>-1.6),grueso=lambda f:Y(f)>1,limpia=tor(8,24,0,13),pie=lambda f:Y(f)>13.4,
 fx=lambda f:(f.col(38,80,.12,1,.7)|f.gri(.16,.93)&((np.abs(f.X-16)>10)|(f.Y<2)) if not(f.k=='I') else f.col(38,80,.2,1,.8)))
REG['atena']=dict(osc=.24,pelo=lambda f:(f.col(30,58,.35,1,.3)|f.gri(.24,.5)|f.col(200,235,.05,.4,.45))&(Y(f)<-4)|f.col(255,325,.18,1,.2)&(Y(f)<6),suelto=lambda f:(Y(f)>-1),ropa=lambda f:(f.col(22,60,.2,1,.3)|f.gri(.3,.5)|f.col(200,235,.04,.3,.6))&(Y(f)>0),prop=lambda f:f.col(200,240,.42,1,.2)&(Y(f)>-1),limpia=tor(6,23,0,13),brazos=1,lmano=3,pie=lambda f:Y(f)>13,alzada=lambda f:f.Y<f.ych+1,brazo=lambda f:(f.Y>f.ych-1.5)|(f.X<2)&(f.k in 'AB'),
 fx=lambda f:f.col(36,68,.12,1,.86)&((f.X<4.6)|(f.X>22)|(f.v>.97)&(f.s<.62)) if de(f,'A',1,27) else cero(f))
REG['lubu']=dict(OSCURA,piel=lambda f:f.col(8,40,.1,.52,.74)&~((np.abs(f.X-16.5)<7.4)&(Y(f)>0)),pelo=lambda f:(f.col(335,14,.4,1,.2)|f.gri(.3,.3)|f.col(20,50,.3,1,.4))&(f.Y<9)|(f.on&(f.L<.24)&(f.Y<f.ych-1))|(f.on&(f.L<.2)&((f.X<7.6)|(f.X>24.4))&(Y(f)<10)),suelto=lambda f:(Y(f)>-2)&(Y(f)<10.5)|(f.X<2)&(f.Y>8),gpelo=lambda f:(Y(f)<10),grueso=lambda f:(Y(f)>0)&(f.X>7.6)&(f.X<24.4)|(Y(f)>10),
 ropa=lambda f:(f.col(335,16,.4,1,.2)|f.gri(.3,.25)|f.col(18,56,.25,1,.35))&(Y(f)>0),limpia=tor(9,23,0,12),pie=lambda f:Y(f)>13,
 fx=lambda f:(f.col(345,22,.3,1,.75)&(f.L>.42)|f.gri(.2,.9))&(np.hypot(f.X-16,f.Y-26)>9) if de(f,'A',3,20) else cero(f),prop=lambda f:halab(f))
ALA={'A':[(0,3,(-1,36.4,33,13.6),(28,16.4,7)),(4,6,(-1,7,27,31),(1,9,6)),(7,9,(6,6,5.4,39),(2.8,34,6)),(10,23,(20,31,29,41),(26,37,7.4))],'B':[(5,8,(0,30,32,1),(28,8,7)),(9,21,(.6,28.6,28,-7),(20.8,.4,7)),(22,24,(5.6,39.6,11.8,-7),(11.8,3,7.6)),(25,36,(7.1,3,7.1,41),(8.1,34.4,7))]}
def halab(f):
    from motor import cc,dil,el,banda
    for a,b,q,c in ALA.get(f.k,[]):
        if a<=f.j<=b:
            m=banda(f,q[0],q[1]-f.ych,q[2],q[3]-f.ych,1.25)|f.e(c[0],c[1],c[2],c[2])&~((f.L<.17)&(f.s<.35)&(f.Y>9)&(f.k=='B')&(f.j>24))
            return m&f.on&~f.piel
    return cero(f)
def halab0(f):
    from motor import cc,dil,el
    if f.k=='I':return cero(f)
    far=(np.abs(f.X-16)>9.4)|(f.Y<8);m=(f.gri(.22,.42)|f.col(335,14,.4,1,.2,.75)|f.col(18,50,.3,1,.4))&far&f.on;m=cc(m,40)[0];return m&~f.piel
REG['kagura']=dict(oculta=lambda f,n:n==8 and (de(f,'A',2,29) or de(f,'B',5,36)),osc=.22,pelo=lambda f:f.col(6,30,.5,1,.45)&(Y(f)<5)&(f.L>.3)|(f.gri(.2,.6)|f.col(335,12,.5,1,.3))&(Y(f)<-6)&(f.Y>4)&((f.X<12)|(f.X>26)),suelto=lambda f:(Y(f)>-2)&(f.X>27)&(f.k=='B'),prop=lambda f:f.col(285,334,.28,1,.12),ropa=lambda f:(f.col(338,10,.5,1,.3)|f.col(35,60,.4,1,.5)|f.gri(.24,.12,.5))&(Y(f)>0),grueso=lambda f:Y(f)>7,limpia=tor(9,26,0,12),pie=lambda f:Y(f)>12,enmano={8:(24.6,29.6)},brazos=1,lmano=3.6,
 fx=lambda f:(f.col(255,340,.02,.5,.72)&(f.L>.6)|f.gri(.1,.92)&((f.X>27)|(f.X<6))) if f.k=='A' and f.j>5 else cero(f))
REG['mary']=dict(fxno=1,osc=.26,pelo=lambda f:f.col(26,56,.38,1,.4)&(Y(f)<.6)&(f.Y>4.4),suelto=lambda f:cero(f),prop=lambda f:f.col(26,60,.2,1,.4)&(f.Y<=4.4)|(f.gri(.24,.55)|f.col(195,240,.02,.4,.5))&(Y(f)>-12)&((f.X<8.2)|(f.X>24.8)),ropa=lambda f:(f.gri(.2,.6)|f.col(24,58,.08,1,.4))&(Y(f)>0)&(f.X>=8.2)&(f.X<=24.8),limpia=tor(8,25,0,12),brazos=1,lmano=3,pie=lambda f:Y(f)>12.4,alzada=lambda f:f.Y<f.ych+1,brazo=lambda f:(f.Y>f.ych-1.5)|((f.X<6)|(f.X>27))&(f.k in 'AB'),
 fx=lambda f:f.col(38,68,.1,1,.9)&((f.v>.97)&(f.s<.75)&~(f.A_|f.H_)|(f.Y<-3)|(f.X>30)) if de(f,'A',2,23) or de(f,'B',9,36) else cero(f))
REG['rider']=dict(OSCURA,ilin=.03,pelo=lambda f:(f.on&(f.L<.42)&(f.s<.6))&(f.Y<f.ych-(3 if f.k=='U' and f.j>5 else .5)),grueso=lambda f:Y(f)>(-3 if f.k=='U' and f.j>5 else -.5),gpelo=lambda f:Y(f)<-2,ropa=lambda f:(f.on&(f.L<.45)|f.col(335,14,.4,1,.2,.8)|f.gri(.3,.6)&(np.abs(f.X-15)<3.4)&(Y(f)<4))&(Y(f)>0),prop=lambda f:f.gri(.2,.42)&(Y(f)>.5)|f.col(335,14,.5,1,.35)&((f.X<5)|(f.X>21))&(f.k!='U'),limpia=tor(6,24,0,14),pie=lambda f:Y(f)>14,
 semi=lambda f:(f.k=='U')&(8<=f.j<=59)&(f.s>.2),fx=lambda f:((f.h>335)|(f.h<22))&(f.s>.45)&(f.v>.55)&(f.al>0)|f.gri(.24,.86)&(Y(f)>2)|glo(f) if de(f,'U',9,58) else f.gri(.2,.8)&((f.X<2)|(f.X>23)|(Y(f)>9)) if de(f,'A',7,22) else cero(f))

FINA=dict(c=3,cuad=0,mlin=6,gr=.7)
def baston(f):   # cayado de Lana: cafe delgado, moño lila, bola
    q=f.col(5,30,.3,.8,.2,.75)&~((Y(f)>12.6)&(f.X<24)&(f.X>8));return q
def ovm(f,n):
    if n not in(8,9):return None
    m=ove(f)
    if m.sum()<900:return None
    ys,xs=np.where(m);y,x=np.percentile(ys,3),np.percentile(xs,96);R=f.R
    if 'ov0' not in R:
        from motor import Cu
        q=Cu('lana','I',0);a,b=np.where(ove(q));R['ov0']=(np.percentile(a,3),np.percentile(b,96))
    return int(round(x-R['ov0'][1])),int(round(y-R['ov0'][0]))
REG['lana']=dict(FINA,mueve=ovm,osc=.2,pelo=lambda f:(f.gri(.16,.72)|f.col(200,300,.03,.3,.6))&((f.Y<f.ych+.5)&(f.X<30)|(f.X<9.6)&(Y(f)<7)),suelto=lambda f:(f.X<9.6)&(f.Y>9),
 piel=lambda f:f.col(8,38,.1,.5,.8)&(f.Y<f.ych+12),ropa=lambda f:(f.col(195,232,.16,1,.35)|f.gri(.16,.6)|f.col(20,50,.02,.22,.7))&(Y(f)>-.4)&~ove(f)|f.col(5,30,.3,.8,.12,.6)&(Y(f)>12.6)&(f.X>8)&(f.X<24),prop=lambda f:baston(f)|ove(f),pie=lambda f:Y(f)>13.4,limpia=lambda f:f.b(15,f.ych,22,f.ych+12),bajo=1,
 fx=lambda f:f.col(160,195,.12,1,.6)|glo(f)|(f.gri(.14,.8)&((f.X<-3)|(f.X>37)|(f.Y<-4)) if f.k in 'AS' else cero(f)))
def ove(f):   # la ovejita
    from motor import cc,dil,el
    if not hasattr(f,'_ov'):f._ov=f.on&f.e(31.4,f.dyo,6.6,5.8)&(f.X>24.6)&~baston(f)
    return f._ov
REG['brisa']=dict(FINA,osc=.12,pelo=lambda f:f.col(345,28,.25,.78,.2,.72)&~((f.s>.7)&(f.h>350))&((f.Y<f.ych+1)|(f.X<8.8)|(f.X>18.4)&(Y(f)<3))|(f.col(205,260,.2,1,.05)|f.col(30,56,.35,1,.4))&(f.Y<8.6),suelto=lambda f:(f.X<8)&(f.Y>14),
 prop=lambda f:far(f)|f.col(340,8,.66,1,.35)&(Y(f)>-.5),ropa=lambda f:(f.on&(f.L<.4)&(f.s>.1)|f.col(215,250,.2,1)|f.col(30,56,.35,1,.5))&(Y(f)>-1)&(f.X>-3),pie=lambda f:Y(f)>14.6,limpia=lambda f:Y(f)>0,grueso=lambda f:Y(f)>0,bajo=2,
 fx=lambda f:(f.col(155,215,.06,1,.62)|glo(f)|f.gri(.1,.85)&((f.X<4)|(f.X>21)|(Y(f)>13))))
def far(f):
    from motor import cc,dil,el
    if not hasattr(f,'_fa'):
        g_=f.col(36,60,.28,1,.8)&(Y(f)>-14)&((f.X<11)|(f.X>19.6)|(f.Y<4)&(f.k=='U'));m=cc(dil(g_,2),60)[0]&g_;q=cc(dil(m,3,el),350)[0]&g_;
        f._fa=dil(q,5,el)&f.on&~f.col(345,28,.25,.7,.3,.6)&~(f.col(215,260,.25,1)&(np.abs(f.X-13.4)<7.6)) if q.sum()>70 else cero(f)
    return f._fa
REG['astra']=dict(FINA,osc=.13,pelo=lambda f:(f.col(155,290,.1,.72,.42)&((f.Y<f.ych+.6)|(f.X<9.4)|(f.X>24.6))&~f.col(165,185,.3,1,.7)|f.col(155,300,.1,.6,.42)&(f.Y<f.ych)),suelto=lambda f:((f.X<8.6)|(f.X>25))&(f.Y>12.6)&(Y(f)<12),
 ropa=lambda f:(f.on&(f.L<.36)|f.col(150,205,.2,1,.3))&(Y(f)>-.4)&(np.abs(f.X-16.6)<9+np.clip((Y(f)-8)*.7,0,4)),grueso=lambda f:(Y(f)>0)&(np.abs(f.X-16.6)<11.6),prop=lambda f:cetro(f),pie=lambda f:Y(f)>15.6,limpia=lambda f:Y(f)>0,bajo=0,
 fx=lambda f:(f.col(155,200,.1,1,.72)|f.gri(.12,.85))&(np.hypot((f.X-17)*.9,f.Y-20)>18.6)&~(f.A_|f.H_)|glo(f))
def cetro(f):
    if f.k=='I':return f.on&(f.X>1.4)&(f.X<8.4)&(f.Y>-3)&((f.X>5.6)|(f.Y<14))&((f.L<.3)|(f.L>.62)&(f.s<.3)|(f.Y<13)&(f.X<6.4))&~((f.X>7)&(f.Y<13))
    from motor import cc,dil,ero,el
    d=ero(f.on&(f.L<.34)&(np.abs(f.X-17)>9.6)&(Y(f)>-13)&~((f.X<9)&(Y(f)>6)),2);d=dil(cc(d,30)[0],3,el)&f.on&(f.L<.4)
    p=f.on&(f.s<.36)&(f.v>.66)&(np.abs(f.X-17)>10.6);p=dil(cc(p,40)[0],3,el)&f.on&~f.col(230,300,.2);return d|p
REG['garra']=dict(FINA,fx2=lambda f,m:fuego(f,m),osc=.13,piel=lambda f:f.col(14,36,.36,.74,.6),pelo=lambda f:f.col(0,26,.3,.72,.14,.52)&((f.Y<f.ych+1.6)|(f.X<9.4)|(f.X>25))&~hacha(f),suelto=lambda f:((f.X<8.6)|(f.X>26))&(f.Y>8),
 ropa=lambda f:(f.col(8,40,.25,.8,.12,.62)|f.col(20,50,.04,.36,.6))&(Y(f)>0)&(np.abs(f.X-17)<9+np.clip((Y(f)-6)*1.4,0,9)),prop=lambda f:hacha(f),pie=lambda f:Y(f)>14.6,limpia=lambda f:Y(f)<14,brazos=1,manopiel=1,pierna=lambda f:Y(f)>8,bajo=1,brazo=lambda f:f.on&(np.abs(f.X-17)<20),
 fx=lambda f:f.col(165,205,.1,1,.65)|f.gri(.08,.93)&(f.k=='A')|f.col(14,62,.35,1,.86)&(f.k in 'SU')&(f.L>.55)&~((f.h>18)&(f.h<34)&(f.s<.62)&(f.v<.95))|glo(f))
def fuego(f,m):
    import cv2;from motor import el,cc
    if f.k not in 'SU':return m
    c=f.on&f.col(0,66,.05,1,.9)&~f.A_&((f.X>22)|(Y(f)>9)|(f.s>.75));q=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,el(9))>0
    m=m|c&q;m&=~f.A_   # la cara nunca es fuego
    t=(np.abs(f.X-17)<11)&(Y(f)>-1)&(Y(f)<15);n,l,st,_=cv2.connectedComponentsWithStats(m.astype('uint8'),connectivity=8);cu=f.on&~m
    for z in range(1,n):   # manchitas encerradas en el cuerpo: es luz sobre la ropa, no fuego
        x,y,w,h,ar=st[z]
        if ar>420:continue
        s=np.s_[max(0,y-2):y+h+2,max(0,x-2):x+w+2];q_=l[s]==z
        if (q_&t[s]).sum()<ar*.6:continue
        b=cv2.dilate(q_.astype('uint8'),np.ones((3,3),np.uint8))>0;b&=~q_
        if cu[s][b].mean()>.5:m[s][q_]=False
    for _ in range(2):m|=(cv2.dilate(m.astype('uint8'),np.ones((5,5),np.uint8))>0)&(f.al>0)&((f.h<62)|(f.h>350))&(f.s>.77)&(f.v>.5)&~f.A_   # orilla naranja de la llama
    return m
def hacha(f):
    from motor import cc,dil,el
    if not hasattr(f,'_ha'):
        m=f.gri(.22,.38,.93)&f.on&((f.k!='A')|(f.v<.86));m=cc(m,30)[0];q=dil(m,5,el)&f.on&~f.piel&(f.s<.45)|m;f._ha=q|f.col(5,32,.35,.85,.15,.62)&dil(m,16,el)&~f.A_&(f.X>(20 if f.k=='I' else -9))&~f.piel
    return f._ha
REG['ovillo']=dict(FINA,osc=.16,pelo=lambda f:f.col(245,300,.08,.6,.4)&((f.Y<f.ych+1.4)|(f.X<10.4)|(f.X>24.4)),suelto=lambda f:((f.X<8.4)|(f.X>25.4))&(f.Y>12),prop=lambda f:f.col(335,14,.38,1,.35)&(Y(f)>-1)|f.col(12,32,.38,.85,.2,.78)&((f.X<11)|(f.X>24)|(Y(f)>2)&(f.X>18)&(f.X<31))&(Y(f)<14.6),
 ropa=lambda f:(f.col(26,56,.05,.4,.6)|f.col(165,205,.3,1,.2)|f.gri(.2,.6)|f.col(5,30,.3,1,.1,.5)&(Y(f)>14))&(Y(f)>-.4)&(np.abs(f.X-17)<12.4),pie=lambda f:Y(f)>15.4,limpia=lambda f:f.b(12,f.ych+2,25,f.ych+14),bajo=1,
 fx=lambda f:glo(f,215)|(f.col(300,360,.03,.4,.86)|f.gri(.1,.94))&((np.hypot(f.X-17,f.Y-20)>19.5)|(f.X>30)|(Y(f)>16)))
REG['brigid']=dict(FINA,osc=.13,pelo=lambda f:f.col(225,300,.04,.4,.4)&((f.Y<f.ych+.2)|(f.X<7)&(Y(f)<10))&~((f.X>20)&(f.Y>18)),suelto=lambda f:(f.X<6.6)&(f.Y>13),ropa=lambda f:(f.gri(.16,.6)|f.col(20,60,.02,.2,.6)|f.col(215,300,.02,.14,.6))&(Y(f)>-.4),
 prop=lambda f:careta(f)|flor(f),pie=lambda f:Y(f)>14.4,limpia=lambda f:f.b(12.4,f.ych,18.6,f.ych+11),bajo=1,manopiel=1,
 fx=lambda f:glo(f,215)|f.col(170,240,.1,1,.8)&((f.X>24)|(f.X<4)|(Y(f)>12)))
def careta(f):
    from motor import cc,dil,ero,el
    if not hasattr(f,'_ca'):m=ero(f.on&(f.L<.36)&(f.s<.5)&(Y(f)>0)&(Y(f)<13),2);m=cc(m,40)[0];f._ca=dil(m,4,el)&f.on&(f.L<.5)
    return f._ca
def flor(f):
    return f.on&(np.abs(f.X-14)>8.4)&(Y(f)>-14)&(f.gri(.2,.3,.8))&(f.X>17)|f.col(20,50,.3,1,.3)&(f.X>8)

RAM=dict(mary='8a4a0a e8941a ffc93a fff0a8',rider='4a1240 b01e4a ff4a5e ffd8dc',lana='3a4a8a 8098e0 d8e4ff ffffff',brisa='1e5aa8 4a9ee8 a8dcff ffffff',astra='b02a6a ff6aa0 ffb4d0 fff0f6',garra='2a6ab8 6ac0f0 c0f0ff ffffff',ovillo='c85a1a ff9a3a ffd08a fff4e0',brigid='1a6a9a 3ab4dc a0ecf4 ffffff',centella='b8500a ff8a1a ffc83a fff4c0',lienza='3a1250 8a2e7a f0609a ffd0dc',atena='6c4228 c08a3a ffd87a fff6d0',lubu='8a1a0a e8501a ffb03a fff0b0',kagura='2a6a2a 5ab83a b0ec6a f4ffd8',thordis='2a4ac8 5a9aff b8dcff ffffff',zenobia='d0708a ffb0c0 ffe0e6 ffffff',cipria='d83a5a ff7a86 ffb4b4 fff0ea',apolonia='c24a0a ff8a1a ffc04a fff2c0',adama='b88a10 f4c81e ffe86a fffbd0',susanoa='1e6a2a 4ac83a b0f45a f4ffd0',sora='0e3a8a 2a7ae0 7ac8ff ffffff',rin='2a2ac8 4a8aff 9ae0ff ffffff',yuzu='c8881a ffc82e ffec7a fffbe0',tama='2a7a5a 5ac090 b4ecc8 f4fff8',mika='2a8a4a 6ad04a c8f47a fbffe0',pip='4a5a7a 9aacc8 dfe8f4 ffffff',nori='d06a8a ffa0b8 ffd8e2 ffffff',kiko='c86a1a ffa83a ffdc8a fffbe8')
TR={}   # rango fijo de luz por hoja: que el efecto no cambie de tono entre cuadros
def tinte(f,X):
    R_=[[int(c[i:i+2],16) for i in(0,2,4)] for c in RAM[f.i].split()];m=X[...,3]>0
    if f.i=='brisa':m&=~((f.h>30)&(f.h<72)&(f.s>.12))
    if not m.any():return X
    L=X[...,:3].astype(float)@np.array([.3,.5,.2])/255;v=L[m];a,b=TR[f.i,f.k] if (f.i,f.k) in TR else (np.percentile(v,4),np.percentile(v,97)) if m.sum()>400 else (.2,.95);u=np.clip((L-a)/max(.15,b-a),0,1);u=np.round(u*6)/6
    for c in range(3):X[...,c][m]=np.interp(u,[0,.36,.7,1],[q[c] for q in R_])[m]
    return X
for q in REG:REG[q]['tinte']=tinte
