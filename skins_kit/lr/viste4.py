"""Viste todos los cuadros de Lienza, Atena, Lubu y Kagura. python3 viste4.py ver atena a 0,5,9 2 6"""
import sys,json,cv2
from kit import *
from base4 import cu,H,tira
from s1 import star,dest,W
from s2 import ero,dil
POS=json.load(open('/tmp/sk/pos.json'))
POS['lubu']['a2']=[0,4,0];POS['lubu']['a9']=[3,7,0];POS['atena']['a9']=[2,0,0]
def rp(f,q,C,lo,hi,g=1):f.ramp(q,R(*C.split()),lo,hi,g)
def muta(f,x0,y0,x1,y1):return (f.X>=x0)&(f.X<=x1)&(f.Y>=y0)&(f.Y<=y1)
def luna(l,x,y,r,c,o=.5):
    yy,xx=np.mgrid[0:l.gh,0:l.gw];z=l.z;m=((xx+.5)*z-x)**2+((yy+.5)*z-y)**2<=r*r;m&=((xx+.5)*z-x-r*o)**2+((yy+.5)*z-y+r*.3)**2>(r*.86)**2;a=np.array(l.g);a[m]=(*hx(c),255);l.g=Image.fromarray(a);l.d=ImageDraw.Draw(l.g);return l
# ------------------------------------------------------------------ Atena · Búho de medianoche
def atena(k,i):
    f=Fig(cu('atena',k,i));f.op=f.o[...,3]>24;dx,dy,_=POS['atena'][f'{k}{i}'];cara=muta(f,66+dx,86+dy,124+dx,132+dy);A=k=='a'
    luz=(f.m((44,80),(.1,1),(.7,1))|f.m(sa=(0,.12),v=(.93,1)))&~(cara&(f.S<.38)&(f.V<.985)&(f.H<46)) if A and 2<=i<=28 else np.zeros_like(f.op)
    if A:luz&=~((f.m(sa=(0,.12),v=(.8,1)))&(muta(f,56+dx,28+dy,122+dx,62+dy)|muta(f,44+dx,158+dy,132+dx,212+dy))&((f.S<.14)|(f.H<44)))
    if A and i>=10:luz&=~muta(f,56+dx,48+dy,124+dx,88+dy)
    oro=f.m((26,54),(.36,1),(.3,1))&~luz&~cara;rp(f,oro,'1c225a 2e388c 4858b8 8098ee',70,225)
    pelo=f.m((237,312),(.16,1),(.2,1))&~(cara&((f.H<255)|(f.Y>104+dy)));rp(f,pelo,'9aa2c8 cdd4ee ffffff',75,122)
    plu=f.m((180,250),(0,.42),(.5,1))|f.m(sa=(0,.16),v=(.72,1));plu&=(f.Y<76+dy)&~luz;rp(f,plu,'5a4430 9a7650 caa878 f4e0b8',130,242)
    fal=(f.m((180,260),(0,.36),(.5,1))|f.m(sa=(0,.2),v=(.6,1)))&muta(f,44+dx,158+dy,132+dx,212+dy)&~luz&~f.m((8,40),(.12,.6),(.7,1));rp(f,fal,'141a4a 20296a 32409a 4456b8',150,246)
    cap=f.m((200,236),(.42,1),(.2,1))&~cara&~luz;rp(f,cap,'a8701c d89a2e ffd45a fff0a8',55,130)
    if A:rp(f,luz,'5a7ae8 94b8ff d2e6ff ffffff',150,245)
    if A:
        nv=(f.a[...,:3]==f.o[...,:3]).all(-1)&f.op&(f.lum>52)&(f.lum<172)&~cara&~luz;pz=nv&(f.S<.45)&(f.X<92+dx)&~f.m((10,34),(.22,.5),(.72,1));rp(f,pz&(f.Y<142+dy),'9aa2c8 cdd4ee ffffff',70,150);rp(f,pz&(f.Y>=142+dy),'a8701c d89a2e ffd45a',60,150)
    f.limpia((22,62),(.32,1),(.12,1),no=f.m((8,33),(.1,.5),(.62,1))|luz|cara|plu,osc=112)
    rs=f.m((28,75),(.28,1),(.12,.72))&~cara&(f.a[...,:3]==f.o[...,:3]).all(-1);f.a[rs&(f.lum<100),:3]=OL
    l=C(f.w,f.h);b=lambda x,y,r,c:dest(l,x+dx,y+dy,r,hx(c));b(82,178,2,'fff0a8');b(98,186,3,'ffffff');b(74,192,1,'ffffff');b(108,176,1,'fff0a8');b(90,196,1,'fff0a8');f.put(l,recorte=fal)
    lib=~dil(luz,1)|muta(f,88+dx,54+dy,112+dx,86+dy) if A and i<9 else ~dil(luz,1) if A and i==9 else None
    l=C(f.w,f.h);l.p([(60+dx,64+dy),(52+dx,40+dy),(72+dx,54+dy)],hx('5464cc'));l.p([(112+dx,54+dy),(130+dx,42+dy),(122+dx,66+dy)],hx('5464cc'));l.p([(60+dx,60+dy),(56+dx,48+dy),(66+dx,55+dy)],hx('caa878'));l.p([(116+dx,56+dy),(126+dx,48+dy),(121+dx,62+dy)],hx('caa878'));l.ori();f.put(l,recorte=lib)
    par=(k=='i' and i in(20,21)) or (k=='b' and 5<=i<=11)
    for x in(80,106):
        l=C(f.w,f.h);x+=dx;y=68+dy;l.e(x,y,10,10,hx('fff0a8'));l.e(x,y,7.6,7.6,hx('ffc02e'))
        if par:l.e(x,y,7.6,7.6,hx('5464cc'));l.r(x-7,y+1,x+8,y+3,hx('1a1430'))
        else:l.e(x+1,y,4.4,4.8,hx('1a1430'));l.px(x-2,y-3,W)
        l.ori();f.put(l,recorte=lib)
    l=C(f.w,f.h);l.p([(88+dx,72+dy),(98+dx,72+dy),(93+dx,84+dy)],hx('ff9a3a'));l.px(91+dx,73+dy,hx('ffd49a'));l.ori();f.put(l,recorte=lib)
    l=luna(C(f.w,f.h),92+dx,153+dy,6.4,'ffe07a');f.put(l,recorte=oro);return f.a
# ------------------------------------------------------------------ Lubu · Dragón de jade
def lubu(k,i):
    f=Fig(cu('lubu',k,i));f.op=f.o[...,3]>24;dx,dy,_=POS['lubu'][f'{k}{i}'];cara=muta(f,66+dx,92+dy,124+dx,147+dy);A=k=='a'
    osc=f.op&(f.lum<74)&(f.S<.42);pelo=ero(osc,3)&~cara&(f.Y<202+dy)&(f.Y>56+dy)&~muta(f,62+dx,150+dy,120+dx,230+dy)
    pelo|=ero(osc,2)&(muta(f,122+dx,92+dy,176,200+dy)|muta(f,0,120+dy,60+dx,200+dy))&~cara;pelo&=~(muta(f,60+dx,178+dy,132+dx,240+dy))
    # frente: mechones pegados a la cara
    pelo|=ero(osc,2)&muta(f,60+dx,70+dy,126+dx,96+dy)
    br=f.m(sa=(0,.24),v=(.28,.68))&muta(f,40+dx,66+dy,140+dx,104+dy);pelo|=br
    cx=(f.X-dx)//5;cy=(f.Y-dy)//5;n=((cx*7+cy*3)%5)/5*.24+np.sin(cx*1.3+cy*.35)*.13;u=np.clip(f.lum/60*.4+.42+n*1.1-(f.Y-dy-70)/520,0,.999);T=np.array(R('8a94a8','b8c4d0','dfe8ec','ffffff'));f.a[pelo,:3]=T[(u*4).astype(int)][pelo]
    rj=f.m((338,16),(.48,1),(.16,1))&~pelo;ojo=rj&cara;rp(f,ojo&(f.S>.55),'b8741a ffc02e fff0a0',50,150);rj&=~cara;rp(f,rj,'0a4a3a 108a5e 22c284 7af0b4',28,112)
    if A:
        cl=(f.m((335,18),(.06,.48),(.72,1)))&~cara&~f.m((12,34),(.18,.5),(.8,1),box=(0,0,999,999));rp(f,cl,'7af0b4 c8ffe0 ffffff',170,245)
        ol=f.m((36,100),(.3,1),(.12,.8))&~f.m((26,44),(.3,.62),(.45,1));f.ramp(ol,R('0a4a3a','108a5e'),30,130)
    met=f.m(sa=(0,.24),v=(.3,1))&~pelo&~cara&~br&(f.a[...,:3]==f.o[...,:3]).all(-1);rp(f,met,'8a5a1a d89a2e ffd45a fff4c0',85,215)
    ori=f.m((24,50),(.34,.8),(.42,1))&~cara&(f.a[...,:3]==f.o[...,:3]).all(-1)&~f.m((18,32),(.1,.44),(.86,1));rp(f,ori,'b8741a e8a83a ffd45a fff0a8',105,215)
    if A:f.limpia((330,30),(.1,1),(.2,1),no=cara|f.m((10,34),(.16,.52),(.72,1))|ori|met,osc=60)
    enc=rj&(f.lum>70) if A and 4<=i<=9 else np.zeros_like(rj);lib=~dil(enc&~muta(f,56+dx,30+dy,120+dx,52+dy),0)
    for s_ in(-1,1):
        X=88+dx;Y=dy;l=C(f.w,f.h);l.p([(X+s_*12,62+Y),(X+s_*22,46+Y),(X+s_*20,30+Y),(X+s_*28,38+Y),(X+s_*36,30+Y),(X+s_*32,48+Y),(X+s_*24,66+Y)],hx('ffd45a'));l.ln([(X+s_*16,60+Y),(X+s_*24,48+Y),(X+s_*22,36+Y)],hx('fff4c0'),1);l.ori();f.put(l,recorte=lib)
    l=C(f.w,f.h);D=lambda P:[(x+dx,y+dy) for x,y in P];l.p(D([(72,68),(76,54),(88,48),(100,54),(104,68)]),hx('d89a2e'));l.p(D([(76,66),(80,56),(88,51),(96,56),(100,66)]),hx('ffd45a'));l.ori();l.e(88+dx,60+dy,5.4,5.4,hx('22c284'));l.px(86+dx,57+dy,hx('d8ffe8'));f.put(l,recorte=lib)
    l=C(f.w,f.h)
    for x,y in((84,198),(92,198),(88,204),(96,204),(68,200),(110,200)):l.ln([(x-3+dx,y-1+dy),(x+dx,y+1+dy),(x+3+dx,y-1+dy)],hx('7af0b4'),1)
    f.put(l,recorte=rj&(f.lum>50));return f.a
# ------------------------------------------------------------------ Kagura · Festival de faroles
def farol(f,x,y,s_=1,rec=None):
    l=C(f.w,f.h);l.r(x-1,y-13*s_,x+1,y-6*s_,hx('ffd45a'));l.r(x-4,y-8*s_,x+5,y-5*s_,hx('ffd45a'));l.e(x,y,7*s_,6.4*s_,hx('e0342a'));l.e(x,y,4.4*s_,6.4*s_,hx('ff7a3a'));l.e(x,y,2.2*s_,5.4*s_,hx('ffe88a'));l.r(x-4,y+5*s_,x+5,y+7*s_,hx('ffd45a'));l.r(x-1,y+8*s_,x+1,y+13*s_,hx('ffc02e'));l.ori();f.put(l,recorte=rec)
def kagura(k,i):
    f=Fig(cu('kagura',k,i));f.op=f.o[...,3]>24;dx,dy,_=POS['kagura'][f'{k}{i}'];cara=muta(f,143+dx,92+dy,197+dx,126+dy);A=k=='a'
    par=f.m((250,338),(.24,1),(.16,1));rp(f,par,'a83a14 e07a24 ffb23a ffe07a',62,150)
    if A:pal=f.m((230,350),(.03,.24),(.7,1))&~cara;rp(f,pal,'ffd45a ffeeb0 ffffff',170,245)
    rj=f.m((338,13),(.5,1),(.3,1))&~(cara&(f.S<.6));cu_=rj&(f.Y>122+dy)&~f.m((5,13),(.5,1),(.3,1));rp(f,cu_,'10163e 1c2662 2e3c92 4458b8',62,118);po=rj&(f.Y<=122+dy)&~cara&~f.m((5,13),(.5,1),(.3,1));rp(f,po,'c8641c ffa02e ffd45a',62,112)
    pel=f.m((5,30),(.5,1),(.3,1))&~cara|f.m((8,30),(.62,1),(.42,1))&cara&(f.Y<104+dy);pel&=~cu_&~po;lg=k=='b' and i>=16;bo2=pel&(f.Y>128+dy)&(~muta(f,0,0,999,999) if lg else True);bo2=(pel&(f.Y>128+dy)) if not lg else (pel&(f.H>18)&(f.Y>150+dy)&muta(f,130+dx,0,200+dx,999))|(pel&muta(f,73,143,113,999));pel&=~bo2
    if lg:pel&=~muta(f,113,163,136,999)
    rp(f,bo2,'ffc02e ffe88a',110,200);rp(f,pel,'4a1a50 74286e 9c3c8c c05aa4',95,160)
    cl=f.m((8,26),(.16,.46),(.9,1))&muta(f,130+dx,62+dy,210+dx,82+dy)&~cara;rp(f,cl,'d880c0 f4b0dc',170,215)
    bor=f.m((36,58),(.45,1),(.55,1))&(f.Y>120+dy);rp(f,bor,'ffc02e ffe88a',150,220)
    q=cu_
    if q.sum()>300:
        ys,xs=np.where(q);mx,my=np.median(xs),np.median(ys);l=C(f.w,f.h)
        for a,b in((6,-12),(-7,8),(9,14)):
            for g in range(6):l.r(mx+a+math.cos(g*1.047)*4.6-1,my+b+math.sin(g*1.047)*4.6-1,mx+a+math.cos(g*1.047)*4.6+1,my+b+math.sin(g*1.047)*4.6+1,hx('ff8a3a'))
            l.r(mx+a-1,my+b-1,mx+a+1,my+b+1,hx('ffe88a'))
        f.put(l,recorte=ero(q,1))
    sw=2*math.sin(i*2*math.pi/(36 if k=='i' else 12));top=~(par&(f.lum>60)) if k!='i' else None
    farol(f,106+dx+sw,110+dy,1,top);farol(f,220+dx+sw,106+dy,1,top)
    l=C(f.w,f.h);x,y=188+dx,60+dy;[l.e(x+math.cos(a)*5,y+math.sin(a)*5,3.6,3.6,hx('ffd45a')) for a in(0,1.26,2.5,3.77,5)];l.e(x,y,2.6,2.6,hx('e0342a'));l.ori();f.put(l,recorte=top);return f.a
# ------------------------------------------------------------------ Lienza · Grafitera
def spl(l,x,y,r,c):
    l.e(x,y,r,r*.9,hx(c));[l.e(x+math.cos(a)*r*1.35,y+math.sin(a)*r*1.25,r*.3,r*.3,hx(c)) for a in(.4,1.9,3.3,4.6,5.5)];l.r(x-1,y,x+1,y+r*1.8,hx(c));return l
def comps(q):
    n,L,S,Ce=cv2.connectedComponentsWithStats(q.astype(np.uint8),connectivity=4);return n,L,S,Ce
def lienza(k,i):
    f=Fig(cu('lienza',k,i));f.op=f.o[...,3]>24;A=k!='i'
    pin_y=(f.m((44,62),(.74,1),(.7,1))|f.m((36,62),(.86,1),(.7,1))) if A else np.zeros_like(f.op)   # pintura amarilla de los efectos
    am=f.m((14,47),(.5,1),(.42,1))&~pin_y&(f.lum>96);n,L,S,Ce=comps(am);dx=POS['lienza'][f'{k}{i}'][0];hy=POS['lienza'][f'{k}{i}'][1]
    cand=[c for c in range(1,n) if S[c][4]>500];b=min(cand,key=lambda c:S[c][1]) if cand else 0;boi=L==b if b else np.zeros_like(f.op);x0,y0,bw,bh=S[b][:4] if b else (0,0,1,1);mx=x0+bw/2
    zona=dil(boi,2);boi=zona&am;by=y0
    claro=(f.m((36,62),(.2,.54),(.7,1))|f.m((28,36),(.34,.54),(.7,1)))&~pin_y&~boi;piel=f.m((0,36),(.04,.34),(.8,1));resto=(am|claro)&~boi&~piel;n2,L2,S2,_=comps(resto&(f.lum>96));pelo=np.zeros_like(f.op);cam=pelo.copy();spz=pelo.copy()
    for c in range(1,n2):
        q=L2==c;ar=S2[c][4]
        if ar<6:continue
        fr_=(claro&q).sum()/ar;cyc=S2[c][1]+S2[c][3]/2
        if k=='s' and i>=25 and S2[c][0]+S2[c][2]/2<mx-66:spz|=q
        elif S2[c][1]>by+80 and (f.S[q].mean()>.585 or (S2[c][1]>by+88 and abs(S2[c][0]+S2[c][2]/2-mx-2)<30 and S2[c][2]>16)):cam|=q
        elif fr_>.3 or cyc<by+86:pelo|=q
        else:cam|=q
    if k=='i':
        br=f.pol([(188,52),(262,52),(262,150),(196,150),(196,136),(206,126),(214,104),(200,96)]);pelo&=~br;cam&=~br|f.pol([(176,104),(204,104),(204,136),(176,136)])
    rp(f,boi,'3a1a6e 5a2aa8 8246dc b07aff',140,205);ca=pelo&(f.Y>by+76);rp(f,pelo&~ca,'0e6a8a 14a4b4 3adcd0 a4fff0',130,225);rp(f,ca,'a01e78 e03aa4 ff7ac8 ffc4ea',130,225)
    rp(f,cam,'16121e 262032 3a3248 4c4260',125,205)
    bl=f.m(sa=(0,.16),v=(.72,1))&(f.Y>by+92)&(f.Y<by+142)&muta(f,mx-62,0,mx+62,999);n3,L3,S3,C3=comps(bl);lib=np.zeros_like(f.op);fr2=lib.copy()
    if k=='i':lib=f.pol([(100,120),(152,120),(152,152),(100,152)])&f.m(sa=(0,.16),v=(.62,1));fr2=bl&~lib
    else:
        for c in range(1,n3):
            if S3[c][4]<8:continue
            if C3[c][0]>mx+15 and S3[c][3]>9:lib|=L3==c
            else:fr2|=L3==c
    rp(f,lib,'201a2c 2e2640 3c3254',190,250);rp(f,fr2,'e03aa4 ff7ac8',170,250)
    osc=f.op&(f.lum<62)&(f.lum>16);fa=ero(f.op&(f.lum<66),1)&(f.Y>by+132)&(f.Y<by+154)&muta(f,mx-40,0,mx+44,999);rp(f,fa,'4a2290 6a34c0 8a50e0',14,50)
    if A:
        rp(f,pin_y,'4ab81a 7ae82a b4ff4a f0ffd0',140,232);vi=f.m((236,292),(.28,1),(.2,1))&(f.a[...,:3]==f.o[...,:3]).all(-1);rp(f,vi,'5a0a5a b01a90 ff4ab8 ffc0ea',22,120)
        cr=f.m((44,70),(.12,.74),(.86,1))&~pelo&~boi&~cam&(k in'su');rp(f,cr,'9cff3a dcff9a ffffff',190,248)
    rp(f,spz,'5cd81e 9cff3a dcff9a ffffff',150,245);mgo=f.m((2,24),(.4,1),(.16,.82))&~pelo&~cam&~boi&~muta(f,mx-32,by+40,mx+34,by+98);rp(f,mgo,'2a2438 4a405e 7a6c98',50,150) if A else None
    mg=f.m((318,362),(.4,1),(.16,.85))&(f.a[...,:3]==f.o[...,:3]).all(-1);rp(f,mg&~muta(f,mx-30,by+44,mx+30,by+96),'5cd81e 9cff3a e4ffb4',35,130)
    if k=='i':
        tr=f.m((30,90),(0,.4),(.3,1),box=(196,30,262,150))&~piel;rp(f,tr,'5cd81e b4ff4a f0ffd0',110,240);rp(f,f.m((10,50),(.35,1),(.3,1),box=(196,30,262,150))&~pin_y,'2a2438 4a405e 7a6c98',90,190)
    nv=(f.a[...,:3]!=f.o[...,:3]).any(-1);f.limpia((16,60),(.26,1),(.1,1),no=piel|muta(f,mx-32,by+46,mx+34,by+94)|(pin_y if A else False)|(f.S<.3))
    l=C(f.w,f.h);sc=bw/100
    for a,b_,r,c in((.58,.32,8,'ff4ab8'),(.84,.46,5,'9cff3a'),(.28,.52,6,'3adcd0'),(.44,.1,3,'9cff3a')):spl(l,x0+bw*a,y0+min(bh,50)*b_,r*min(1.1,max(.8,sc)),c)
    f.put(l,recorte=boi)
    if cam.sum()>200:
        ys,xs=np.where(cam);l=C(f.w,f.h);spl(l,np.median(xs)+6,np.median(ys)+4,5,'9cff3a');spl(l,np.median(xs)-14,np.median(ys)-2,3.4,'3adcd0');f.put(l,recorte=cam|fr2)
    if k=='i':l=C(f.w,f.h);spl(l,112,132,6,'9cff3a');spl(l,140,140,6,'ff4ab8');spl(l,136,126,3,'3adcd0');f.put(l,recorte=lib)
    return f.a
F4=dict(atena=atena,lubu=lubu,kagura=kagura,lienza=lienza)
if __name__=='__main__':
    id,k=sys.argv[2],sys.argv[3];L=[int(x) for x in sys.argv[4].split(',')] if sys.argv[4]!='*' else None;z=int(sys.argv[5]);Cc=int(sys.argv[6]);cr=None if len(sys.argv)<8 else tuple(int(x) for x in sys.argv[7].split(','))
    o=tira(id,k,L,z,Cc,lambda id,k,i:Image.fromarray(F4[id](k,i)),sys.argv[8] if len(sys.argv)>8 else '/tmp/sk/q.png',cr);print(o.size)
