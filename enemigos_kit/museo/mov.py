"""Movimientos de los jefes de El Museo: entrada (rompe la vitrina), a1, a2 y ulti.
Ver: python3 mov.py salida.png v_sam a1:0,8,16,20 ult:20,30,40 in:10,30   Exportar: python3 mov.py exporta"""
from villanos import *
import motorj as M
TX,TY=CX-118,GY-26     # hacia donde pega (el equipo)
def pon(im,dib,c=OL):l=L();dib(l);im.alpha_composite(orilla(l.i,c))
osc=lambda c,k=.4:tuple(int(v*k) for v in c)
def tajo(im,j,cs,x0=CX-52,x1=CX-150,y=GY-34,r0=12,r1=44,d=10,a=(2.0,4.3)):   # tajo que nace chico y crece (como el de fuego de Rider)
    if not 0<=j<d:return
    u=j/(d-1);e=eo(u);x=x0+(x1-x0)*e;r=r0+(r1-r0)*e;w=r*.52*(1-u**3)
    def dib(l):
        for c,k in zip(cs,(1,.66,.3)):arcoG(l,x+r*.55,y,r-w*k,r+w*k*.12,a[0]+.25*(1-k),a[1]-.25*(1-k),c)
    pon(im,dib,osc(cs[0]));l=L()
    for i in range(7):q=R_(i*7+3);a_=x+r*.6+q.uniform(0,34)*u;b_=y+q.uniform(-r,r)*.8;l.r(a_,b_,a_+1,b_+1,cs[1])
    im.alpha_composite(l.i)
def vuela(im,f,ini,dib,x0,y0,x1,y1,d=7,arco=0,c=OL):   # una cosa que vuela de aqui a alla
    k=f-ini
    if 0<=k<d:u=k/d;x=x0+(x1-x0)*u;y=y0+(y1-y0)*u-arco*sin(pi*u);pon(im,lambda l:dib(l,x,y,k),c)
    return k-d
def fle(l,x,y,k=0,z=1):l.r(x-10*z,y-1,x+14*z,y+1,MAD[0]);l.p([(x-19*z,y),(x-9*z,y-5*z),(x-9*z,y+5*z)],GR[0]);l.p([(x-19*z,y),(x-9*z,y),(x-9*z,y+5*z)],GR[1]);l.p([(x+9*z,y),(x+16*z,y-5*z),(x+20*z,y-5*z),(x+14*z,y),(x+20*z,y+5*z),(x+16*z,y+5*z)],HOJ[1])
def flev(l,x,y,i=0,k=0):l.r(x-1,y-24,x+1,y-6,MAD[0]);l.p([(x,y+4),(x-5,y-7),(x+5,y-7)],GR[0]);l.p([(x-5,y-28),(x,y-22),(x+5,y-28),(x+5,y-22),(x,y-16),(x-5,y-22)],HOJ[1])
def orb(cs,r=8):return lambda l,x,y,k=0:(l.e(x,y,r,r,cs[2]),l.e(x-1,y-1,r*.82,r*.82,cs[1]),l.e(x-r*.35,y-r*.4,r*.34,r*.32,BL))
def kun(l,x,y,k=0):l.p([(x-16,y),(x-3,y-5),(x+1,y),(x-3,y+5)],BLA[1]);l.p([(x-16,y),(x+1,y),(x-3,y+5)],BLA[2]);l.ln([(x+1,y),(x+9,y)],NEG[1],3);l.e(x+12,y,3,3,MEN[1])
def gal(l,x,y,i=0,k=0,r=9):a=k*.5+i;l.p([(x+cos(a+q*pi/3)*r,y+sin(a+q*pi/3)*r) for q in range(6)],R4('ffd98a','e8a850','bc7830','845020')[1]);[l.e(x+cos(a+q*2.1)*r*.5,y+sin(a+q*2.1)*r*.5,1.8,1.8,CUE[3]) for q in range(3)];l.e(x-r*.3,y-r*.45,r*.3,r*.2,(255,222,150))
def nota(c):return lambda l,x,y,i=0,k=0:(l.e(x-3,y+6,4.6,3.6,c),l.r(x,y-9,x+2,y+6,c),l.p([(x+2,y-9),(x+9,y-5),(x+9,y+0),(x+2,y-4)],c))
def past(l,x,y,i,k):l.p([(x-12,y),(x+12,y),(x+9,y-15),(x-9,y-15)],PAN[1]);l.rr(x-11,y-19,x+11,y-12,ROS[i%2]);l.r(x-11,y-8,x+11,y-6,RJ[1]);l.e(x,y-21,4,4,RJ[1])
def cruzc(im,x,y,j,cs,r=30,ang=0,d=7):   # corte recto que cruza
    if not 0<=j<d:return
    q=min(1,(j+1)/2.4)*r;w=5.4*(1-j/d);ux,uy=cos(ang),sin(ang);pon(im,lambda l:[l.p([(x-ux*q,y-uy*q),(x-uy*w*z,y+ux*w*z),(x+ux*q,y+uy*q),(x+uy*w*z,y-ux*w*z)],c) for z,c in((1,cs[0]),(.5,BL))],osc(cs[0]))
def pega(im,j,c,n=1,s=2.4,x=TX,y=TY):[golpe(im,x+(i%3-1)*26,y-(i*17)%34,j-i*1.6,s,c) for i in range(n)]
MB=[(CX-44,GY-52)]   # punta del arma
# ---- cada jefe: colores, a1, a2, ulti
def a1_apr(im,f,dx,j):tajo(im,j+1,(VE[1],VE[0],BL));pega(im,j-3,(180,255,170))
def a2_apr(im,f,dx,j):[(tajo(im,f-12-i*7,(VE[1],VE[0],BL),r1=28,d=7,y=GY-(20,46,32)[i],a=((2.0,4.3),(2.4,4.7),(1.7,3.9))[i]),pega(im,f-16-i*7,(180,255,170),1,2,TX+(i-1)*22,TY-(i%2)*18)) for i in range(3)]
def ul_apr(im,f,dx,j):
    [tajo(im,f-20-i*4,(VE[1],VE[0],BL),r0=14,r1=34+i*7,d=9,y=GY-38+(i%2)*14,a=((2.0,4.3),(1.6,3.8),(2.4,4.7))[i%3]) for i in range(5)];pega(im,j-3,(180,255,170),5,2.8);onda(im,CX-60,GY,j,VE[0],14,120)
def a1_arq(im,f,dx,j):k=vuela(im,f,11,fle,CX-50,GY-38,TX,TY-8,6);pega(im,k,(160,255,170))
def a2_arq(im,f,dx,j):[vuela(im,f,9+i,lambda l,x,y,k:flev(l,x,y+14),CX-40-i*3,GY-60,CX-60-i*8,GY-200,6) for i in range(3)];cae(im,f,flev,ZON[:7],16,1.7,150,11,None,1.1,(160,255,170))
def ul_arq(im,f,dx,j):
    if 8<=f<24:u=(f-8)/16;pon(im,lambda l:[l.e(CX-60,GY-42,(26-i*7)*(1.3-u*.6),(26-i*7)*(1.3-u*.6),(HOJ[0],BL,MEN[0])[i],1.6) for i in range(3)])
    if 24<=f<31:u=(f-24)/6;x=CX-60-90*u;pon(im,lambda l:(l.p([(CX-50,GY-44),(x,GY-54),(x,GY-24),(CX-50,GY-36)],HOJ[0]),l.p([(CX-50,GY-41),(x,GY-46),(x,GY-32),(CX-50,GY-39)],BL),fle(l,x-6,GY-39,0,2)),(20,80,40))
    golpe(im,TX,TY-8,f-30,4.4,(160,255,170));[cruzc(im,TX,TY-8,f-30,((255,214,84),),52,a,8) for a in(.4,-.4,1.57)]
FB=(FU[0],FU[1],FU[2])
def a1_her(im,f,dx,j):golpe(im,CX-96,GY-14,j,3.6,(255,170,60));onda(im,CX-96,GY,j,(255,190,90),12,70);polvo(im,CX-96,GY,j,9,s=1.7)
def bras(l,x,y,i,k):l.e(x,y,5,5,FU[0]);l.e(x,y,3.2,3.2,FU[1]);l.e(x-1,y-1,1.4,1.4,FU[2])
def a2_her(im,f,dx,j):chorro(im,f,bras,14,CX-40,GY-40,5.4,-2.6,.3,10,.9,1.6);columnas(im,f,lambda l,x,y,u,i,k:llama(l,x,y+3,20,44*u,k+i,FB),20,6,CX-70,-20,1.4,14)
def ul_her(im,f,dx,j):
    golpe(im,CX-86,GY-10,j,5,(255,170,60));onda(im,CX-80,GY,j,(255,150,40),16,190,FU[2]);columnas(im,f,lambda l,x,y,u,i,k:(l.p([(x-13,y+4),(x-9,y-34*u),(x+3,y-52*u),(x+11,y-26*u),(x+14,y+4)],GR[3]),l.p([(x-6,y+4),(x-3,y-22*u),(x+3,y-32*u),(x+7,y+4)],FU[1])),28,8,CX-60,-17,1.1,20);chis(im,f,CX-86,GY-16,FB,12,28,1.8)
def a1_mag(im,f,dx,j):k=vuela(im,f,10,orb(CI2,9),CX-46,GY-66,TX,TY-6,7);pega(im,k,CI2[1],1,2.8)
def a2_mag(im,f,dx,j):haz(im,CX-46,GY-62,CX-170,GY-22,f-13,22,(MOR[1],CI2[1],BL),9)
def ul_mag(im,f,dx,j):
    v=cl((f-10)/10)*cl((58-f)/8);x,y=CX-122,GY-6
    if v>0:pon(im,lambda l:(l.e(x,y,74*v,17*v,MOR[1],2.4),l.e(x,y,56*v,12*v,CI2[1],1.8),[l.e(x+cos(f*.12+i*1.05)*65*v,y+sin(f*.12+i*1.05)*14.5*v,2.6,2.2,ORO[0]) for i in range(6)]),MOR[3])
    cae(im,f,lambda l,x,y,i,k:(estr(l,x,y-8,11,ORO[1],k*.4),estr(l,x,y-8,6,ORO[0],k*.4)),ZON,24,1.7,170,9,lambda im,x,y,j,i:(golpe(im,x,y-6,j,2.6,CI2[1]),onda(im,x,y,j,MOR[0],9,26)))
def a1_rock(im,f,dx,j):pega(im,j,RS[0],2,3);chorro(im,f,nota(RS[1]),4,CX-70,GY-40,4,-1.6,.05,15,1,1.8)
def anillo(im,f,ini,n,cs,paso=4,d=14,r=150):
    for i in range(n):
        k=f-ini-i*paso
        if 0<=k<d:u=eo(k/d);pon(im,lambda l:arcoG(l,CX-20,GY-40,8+r*u-7*(1-k/d),8+r*u,2.45,3.85,cs[i%len(cs)]),osc(cs[i%len(cs)]))
def a2_rock(im,f,dx,j):anillo(im,f,12,5,(RS[1],BL,NEG[0]),3.4);chorro(im,f,nota(RS[1]),7,CX-40,GY-44,5,-1.2,.04,13,1.9,1.8)
def ul_rock(im,f,dx,j):
    l=L()
    if 8<f<58:
        [llama(l,CX+d*46+(i*13-13)*d,GY,15,(38+10*sin(f*.9+i))*cl((f-8)/8)*cl((58-f)/7),f*.6+i,(RS[2],RS[1],RS[0])) for d in(-1,1) for i in range(3)]
        im.alpha_composite(orilla(l.i,RS[3]))
    anillo(im,f,18,8,(RS[1],ORO[1],BL,(150,90,240)),3.4,15,175);[rayoz(im,x,y-90,y-8,i*5+f//2,RS[0],3,10) for i,(x,y) in enumerate(ZON[:6]) if 0<=f-28-i*2.4<5];pega(im,j-1,RS[0],6,2.8)
def gota(l,x,y,i=0,k=0):l.e(x,y,4.6-i%2,4.6-i%2,MOR[1]);l.e(x-1.2,y-1.4,1.6,1.6,LIL[0])
def a1_cos(im,f,dx,j):chorro(im,f,gota,13,CX-48,GY-42,5.6,-1.8,.2,11,.6,1.6);pega(im,j-4,LIL[1],2,2.2)
def plan(l,x,y,i,k):
    c=(RS,CI2,ORO)[i%3];r=9+i%3*2;l.e(x,y,r,r,c[2]);l.e(x-1.4,y-1.4,r*.8,r*.8,c[1]);l.e(x-r*.35,y-r*.4,r*.3,r*.26,c[0]);l.p([(x-r*1.7,y+3),(x+r*1.7,y-5),(x+r*1.7,y-2),(x-r*1.7,y+6)],BLA[1]) if i%3!=1 else None
def a2_cos(im,f,dx,j):[pon(im,lambda l:plan(l,x_,y_,i,0)) for i in range(4) for k in(f-8-i*2,) if 0<=k<24 for u in(k/24,) for x_,y_ in((CX-52-112*u+32*cos(k*.45+i*1.57),GY-44+34*sin(k*.45+i*1.57)),)];pega(im,j-6,LIL[1],4,2.4)
def ul_cos(im,f,dx,j):
    v=cl((f-6)/8)*cl((60-f)/8)
    if v>0:l=L();[l.r(x,y,x+1+i%2,y+1+i%2,(BL,LIL[1],CI2[0])[i%3]) for i in range(46) if i/46<v for x,y in(((i*53+f)%196,GY-14-(i*37)%118),)];im.alpha_composite(l.i)
    k=f-16
    if 0<=k<14:u=k/14;x=CX-10-112*u;y=GY-190+168*u;pon(im,lambda l:(l.p([(x+14,y-20),(x+74,y-104),(x+30,y+2)],MOR[1]),l.p([(x+12,y-14),(x+52,y-74),(x+24,y)],LIL[1]),l.e(x,y,25,25,MOR[2]),l.e(x-3,y-3,21,21,MOR[1]),l.e(x-9,y-9,7,6,LIL[1]),l.e(x+8,y+6,5,4,MOR[3]),l.e(x-4,y+11,3.6,3,MOR[3])),MOR[3])
    golpe(im,CX-122,GY-18,f-30,6,LIL[1]);onda(im,CX-122,GY,f-30,LIL[1],16,120,CI2[1]);chorro(im,f,lambda l,x,y,i,k:l.e(x,y,4,3.6,MOR[1+i%2]),12,CX-122,GY-20,0,-4,.4,30,.3,5)
ST_=(RJ[1],RJ[0],BL)
def a1_sam(im,f,dx,j):tajo(im,j+1,ST_,r1=52);pega(im,j-3,(255,190,170),1,3)
def a2_sam(im,f,dx,j):[(cruzc(im,TX+(i-1)*16,TY-10,f-14-i*6,(RJ[0],),48,(.7,-.7,0)[i]),golpe(im,TX+(i-1)*16,TY-10,f-15-i*6,2.2,(255,190,170))) for i in range(3)]
def ul_sam(im,f,dx,j):
    v=cl((f-8)/8)*cl((58-f)/8);
    if v>0:pon(im,lambda l:(l.e(CX-120,GY-74,40*v,40*v,RJ[1]),l.e(CX-124,GY-78,33*v,33*v,RJ[0])),RJ[3])
    for i in range(10):q=R_(i*9+4);x,y=ZON[i%9];cruzc(im,x,y-20,f-20-i*1.9,((RJ[0],BL)[i%2],),50,q.uniform(-1.2,1.2),7)
    tajo(im,f-40,ST_,r0=26,r1=74,d=11,y=GY-46);pega(im,f-42,(255,190,170),5,3)
def garr(im,x,y,j,c,z=1):[cruzc(im,x+(i-1)*13*z,y,j-i*.5,(c,),30*z,1.15,7) for i in range(4)]
def a1_nin(im,f,dx,j):garr(im,TX,TY-6,j,MEN[1],1.2);golpe(im,TX,TY-6,j-1,2,MEN[0])
def a2_nin(im,f,dx,j):[pega(im,vuela(im,f,11+i*5,lambda l,x,y,k:kun(l,x,y),CX-48,GY-48-i*5,TX+(i-1)*24,TY-(i%2)*18,6),MEN[0],1,2.2,TX+(i-1)*24,TY-(i%2)*18) for i in range(3)]
def ul_nin(im,f,dx,j):
    b=hoja(M.J_['v_nin']['f'],S(t=f,atk=0),esc=1)
    for i in range(5):
        k=f-18-i*5
        if 0<=k<9:x,y=ZON[(i*2)%9];u=k/9;q=tinte(b,AZ[2+i%2],.62);c=Image.new('RGBA',(W,H));c.paste(q,(round(x-CX+46-60*u),round(y-GY-14*sin(pi*u))));im.alpha_composite(c);garr(im,x,y-24,k-3,(MEN[1],BL)[i%2],1.3)
    pega(im,f-46,MEN[0],6,2.4)
def a1_pir(im,f,dx,j):tajo(im,j+1,(ORO[2],ORO[1],BL),r1=48);pega(im,j-3,ORO[1],1,2.8)
def a2_pir(im,f,dx,j):
    k=f-10
    if 0<=k<30:u=eo(k/7) if k<8 else 1-io((k-12)/14);x=CX-50-86*u;y=GY-34;pon(im,lambda l:([l.e(CX-50-(CX-50-x)*i/12,y+2*sin(i+f*.6),2.6,1.8,GR[1+i%2]) for i in range(13)],[l.e(px,py,3.4,3.4,GR[0]) for px,py in curva([(x,y),(x-12,y-9),(x-20,y+2),(x-12,y+12)],14)]))
    pega(im,f-17,ORO[1],1,2.6,CX-140,GY-34)
def bala(l,x,y,i=0,k=0):l.e(x,y,7,7,NEG[2]);l.e(x-1,y-1,5.4,5.4,NEG[1]);l.e(x-2.6,y-3,1.8,1.6,GR[0])
def ul_pir(im,f,dx,j):
    cae(im,f,bala,ZON,20,2.2,170,9,lambda im,x,y,j,i:(golpe(im,x,y-8,j,3.2,(255,170,60)),polvo(im,x,y,j,7,s=1.5)))
def a1_pas(im,f,dx,j):golpe(im,CX-100,GY-24,j,3.2,ROS[0]);chis(im,f,CX-100,GY-24,(BLA[0],ROS[1]),8,16,1.4)
def a2_pas(im,f,dx,j):[pega(im,vuela(im,f,10+i*5,lambda l,x,y,k,i=i:gal(l,x,y,i,k,10),CX-44,GY-54,TX+(i%3-1)*28,TY-(i%2)*16,8,16),(255,200,120),1,2.2,TX+(i%3-1)*28,TY-(i%2)*16) for i in range(4)]
def ul_pas(im,f,dx,j):
    cae(im,f,past,ZON[:8],20,2.4,170,8,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.8,ROS[0]),chis(im,j+14,x,y-8,(BLA[0],ROS[1],RJ[1]),7,14,1.3)))
    if 34<f<58:l=L();[(l.r(x-1,y-4,x+2,y+5,HOJ[0]),l.r(x-4,y-1,x+5,y+2,HOJ[0])) for i in range(6) for x,y in((CX-40+i*16,GY-8-((f-34)*3.4+i*19)%84),)];im.alpha_composite(orilla(l.i,HOJ[3]))
MV=dict(apr=('embiste','embiste','embiste'),arq=('escupe','escupe','escupe'),her=('aplasta','escupe','aplasta'),mag=('escupe','escupe','ruge'),rock=('embiste','ruge','ruge'),cos=('escupe','ruge','ruge'),sam=('embiste','embiste','embiste'),nin=('muerde','escupe','ruge'),pir=('embiste','escupe','ruge'),pas=('embiste','escupe','ruge'))
CO=dict(apr=VE[0],arq=HOJ[0],her=FU[1],mag=CI2[1],rock=RS[1],cos=LIL[1],sam=RJ[0],nin=MEN[1],pir=ORO[1],pas=ROS[1])
for k,(p,q,r) in MV.items():
    G=J_['v_'+k];G.update(a1=(p,globals()['a1_'+k]),a2=(q,globals()['a2_'+k]),ult=(r,globals()['ul_'+k]),col=CO[k],z=1.5,tt=.6,cin=4.6,zm=.42,vuela=0)
# ---- entrada: la figura del museo despierta y rompe su vitrina
def vit(l,atras_,q=0):
    x0,x1,y0=CX-58,CX+56,GY-150
    if atras_:l.r(x0,y0,x1,GY-10,(70,92,124));l.p([(x0+8,y0),(x0+42,y0),(x0+6,GY-60),(x0+2,GY-60)],(96,122,156));l.p([(x1-26,y0),(x1-14,y0),(x1-44,GY-10),(x1-58,GY-10)],(84,108,142))
def marco(im,dy=0,ab=0):
    x0,x1,y0=CX-62,CX+60,GY-154
    def dib(l):l.r(x0-ab,y0+dy,x0+5-ab,GY-10+dy,ORO[1]);l.r(x0-ab,y0+dy,x0+1-ab,GY-10+dy,ORO[0]);l.r(x1-5+ab,y0+dy,x1+ab,GY-10+dy,ORO[2]);l.r(x0-4,y0-8-ab+dy,x1+4,y0+dy-ab,ORO[1]);l.r(x0-4,y0-8-ab+dy,x1+4,y0-7+dy-ab,ORO[0])
    pon(im,dib)
def base(im,dy=0):pon(im,lambda l:(l.r(CX-70,GY-9+dy,CX+68,GY+2+dy,MAD[1]),l.r(CX-70,GY-9+dy,CX+68,GY-8+dy,MAD[0]),l.r(CX-64,GY+3+dy,CX+62,GY+8+dy,MAD[2]),l.r(CX-22,GY-6+dy,CX+20,GY+1+dy,ORO[1])))
def ent_(G,im,f):
    c=G['col']
    if f<27:
        q=max(0,(f-15)/12);t=(1 if f%2 else -1)*(1 if f>16 else 0)+(1 if f%4<2 else -1)*(f>22)
        l=L();vit(l,1);im.alpha_composite(l.i);base(im);a=Image.new('RGBA',(W,H));pinta(G,a,S(t=0,m=0,o=1 if f<12 else 0),dy=-9);k=.78*(1-io((f-11)/8));a=tinte(a,(120,128,150),k) if k>0 else a;im.alpha_composite(a.transform(a.size,Image.AFFINE,(1,0,-t,0,1,0)))
        n=np.array(im);m=np.zeros((H,W),bool);m[GY-150:GY-10,CX-57:CX+56]=1;z=n[m];z[:,:3]=(z[:,:3]*.86+np.array([190,226,246])*.14).astype(np.uint8);n[m]=z;im.paste(Image.fromarray(n,'RGBA'),(0,0))
        l=L();[l.p([(x,GY-146),(x+9,GY-146),(x-26,GY-60),(x-35,GY-60)],(226,244,252)) for x in(CX-20,CX-4)] if f<15 else None
        for i in range(int(9*q)):
            R=R_(i*3+1);x,y=CX-8,GY-70;a=i*.72+R.uniform(-.2,.2);P=[(x,y)]
            for z in range(4):a+=R.uniform(-.4,.4);x=max(CX-55,min(CX+54,x+cos(a)*17));y=max(GY-148,min(GY-12,y+sin(a)*21));P.append((x,y))
            l.ln(P,BL,1)
        im.alpha_composite(l.i);marco(im);return
    j=f-27
    if j<16:base(im,j*j*.55);marco(im,j*j*.5,j*2.2)
    if f<42:u=j/15;dx=-16*u;dy=-9*(1-u)-46*sin(pi*min(1,u*1.02));pinta(G,im,S(t=0,m=1,o=0),dx=dx,dy=dy,sq=-3*sin(pi*u))
    elif f<54:u=(f-42)/12;pinta(G,im,S(t=0,m=1-u*.6,o=0,atk=1,j=-13+u*14),dx=-16*(1-io(u*.9)),sq=7*(1-eo(u*2.2)))
    else:ruge(G,im,f,54,18)
    for i in range(34):
        R=R_(i*11+5);x=CX+R.uniform(-56,54);y=GY-R.uniform(14,146);vx=(x-CX)*.09+R.uniform(-2.6,1);vy=R.uniform(-4.4,-.6);x+=vx*j;y+=vy*j+.42*j*j;z=R.uniform(3,8);a=R.uniform(0,6)+j*R.uniform(-.5,.5)
        if y<GY+4 and j<20:pon(im,lambda l:l.p([(x+cos(a)*z,y+sin(a)*z),(x+cos(a+2.3)*z*.8,y+sin(a+2.3)*z*.8),(x+cos(a+4)*z,y+sin(a+4)*z)],((214,240,250),(170,214,236),BL)[i%3]),(60,90,130))
    if j<5:golpe(im,CX-6,GY-74,j,7,c)
    polvo(im,CX-16,GY,f-42,11,s=2);onda(im,CX-16,GY,f-42,c,13,110)
for k in MV:J_['v_'+k]['ent']=ent_
NOM={k:V_['v_'+k] for k in MV}
def expo(a):
    from exporta60 import caja,hoja as hj
    k,m=a;n='v_'+k;F=[M.cuadro(n,m,f) for f in range(M.NF[m])];c=caja(F,W,H);S_,w,h=hj(F,c);p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','a',f'mu_{k}_{m}.webp');S_.save(p,lossless=True,method=6)
    return k,m,dict(fw=w,fh=h,cols=6,n=len(F),ax=CX-c[0],fy=GY+1-c[1],k=1.3333),os.path.getsize(p)
if __name__=='__main__':
    if sys.argv[1]=='exporta':
        import json
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(2) as ex:R=list(ex.map(expo,[(k,m) for k in MV for m in('in','idle','a1','a2','ult')]))
        J2={}
        for k,m,d,t in R:J2.setdefault(k,{})[m]=d
        json.dump(J2,open('jefes.json','w'),separators=(',',':'));print(sum(r[3] for r in R)//1024,'KB')
    else:
        Q=[(n,q.split(':')[0],int(f)) for n in sys.argv[2].split(',') for q in sys.argv[3:] for f in q.split(':')[1].split(',')];C=max(1,sum(len(q.split(':')[1].split(',')) for q in sys.argv[3:]));z=1;v=Image.new('RGB',(C*W*z,-(-len(Q)//C)*H*z),(96,90,130))
        for i,(n,m,f) in enumerate(Q):q=M.cuadro(n,m,f);v.paste(q,(i%C*W,i//C*H),q)
        v.save(sys.argv[1])
