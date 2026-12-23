# movimientos de Lana, Freya y Astra (15 cuadros por segundo)
from nuevas import *
TAU=2*math.pi
Z=lambda **k:dict(dict(ral=0,ra=0,la=0,lean=0,tx=0,ty=0,baja=0,hr=0,hy=0),**k)
def vib(i,a): return ((i*7)%5-2)*a*.5
# ================= LANA =================
def l_base(w): return dict(w=w,baja=1+math.sin(w),hy=-.7*math.sin(w-.7),ra=1.3*math.sin(w-.4),la=2.4*math.sin(w+.8),hr=.8*math.sin(w))
def l_idle(i,n=36,**k): return {**l_base(TAU*i/n),**k}
def l_a1(i,n=36):
    q=keys([(0,Z()),(.30,Z(ra=-9,ral=-28,lean=-6,tx=-5,baja=3,hr=-5,la=16)),(.42,Z(ra=-11,ral=-32,lean=-7,tx=-6,baja=4,hr=-6,la=18)),(.50,Z(ra=60,lean=10,tx=12,baja=9,hr=6,la=-14)),(.68,Z(ra=58,lean=9,tx=11,baja=8,hr=5,la=-12)),(1,Z())],i/n)
    q.update(w=TAU*i/n,boca=int(16<=i<25)); return q
def l_a2(i,n=42):
    q=keys([(0,Z()),(.18,Z(ra=-13,lean=-4,baja=4,hr=-4,la=26,ty=0)),(.26,Z(ra=-6,lean=4,baja=0,hr=5,la=-22,ty=-5)),(.74,Z(ra=-4,lean=4,baja=1,hr=4,la=-18,ty=0)),(1,Z())],i/n)
    if 9<=i<31: q['ra']+=(5,0,-5,0)[i%4]
    q.update(w=TAU*i/n,boca=int(10<=i<30)); return q
def l_ult(i,n=54):
    q=keys([(0,Z()),(.14,Z(ra=-6,baja=5,hr=0)),(.52,Z(ra=-6,baja=5)),(.58,Z(ra=-12,baja=-1,ty=-9,hr=-4,lean=-3)),(.64,Z(ra=7,baja=9,hr=5,lean=4)),(.82,Z(ra=5,baja=6,hr=3,lean=3)),(1,Z())],i/n); s=math.sin((i-6)*TAU/16) if 6<=i<30 else 0
    q['hr']+=8*s; q['lean']+=4*s; q['ra']+=5*s; q['la']+=-10*s; q.update(w=TAU*i/n,cerrados=int(4<=i<33),boca=int(33<=i<44)); return q
def l_furia(i,n=36):
    q=keys([(0,Z()),(.36,Z(baja=11,hr=8,lean=5,ra=6,la=10)),(.44,Z(baja=11,hr=8,lean=5,ra=6,la=10)),(.50,Z(baja=-1,ty=-7,hr=-8,lean=-5,ra=-5,ral=-16,la=34,puf=1)),(.60,Z(hr=-6,lean=-4,ra=-4,ral=-13,la=28,puf=1)),(.82,Z(hr=-4,lean=-3,ra=-3,ral=-9,la=20,puf=.8)),(1,Z())],i/n)
    q.update(w=TAU*i/n,furia=int(i>=17),cerrados=int(6<=i<16)); 
    if 17<=i<30: q['hr']+=vib(i,1.6)
    return q
def l_ko(i,n=40):
    q=keys([(0,Z()),(.10,Z(lean=-11,tx=-10,hr=-12,baja=2,ra=-14,la=24)),(.34,Z(lean=6,tx=-4,hr=8,baja=8,ra=5,la=0)),(.60,Z(lean=4,tx=-3,hr=13,baja=19,ra=2,la=-4)),(1,Z(lean=4,tx=-3,hr=15,baja=21,ra=2,la=-4))],i/n)
    q.update(w=TAU*i/n,cerrados=int(i>=6)); 
    for k,(x,y) in enumerate(((16,-24),(13,108),(182,112))): q['oy%d'%k]=min(120,y+max(0,i-6-k*3)**2*.7); 
    if i>=30: q['oy0']=q['oy0']
    return q
def l_ent(i,n=72):
    # una, dos y tres ovejas brincan; cae ella dormida, despierta y ruge
    D=[(16,-24),(13,108),(182,112)]; q=dict(w=TAU*i/36)
    for k,(x,y) in enumerate(D):
        t=(i-2-k*8)/11; 
        if t<=0: q['o%d'%k]=0
        elif t<1: x0=250; q['ox%d'%k]=x0+(x-x0)*t; q['oy%d'%k]=112+(y-112)*t-math.sin(math.pi*t)*92; q['om%d'%k]=-1
    if i<27: q['vis']=0; return q
    e=keys([(0,Z(ty=-300)),(.13,Z(ty=0,baja=16,hr=7)),(.24,Z(baja=5,hr=9)),(.56,Z(baja=6,hr=10)),(.64,Z(baja=9,hr=6)),(.70,Z(ty=-6,baja=-1,hr=-8,lean=-4,ra=-14,la=26,puf=1)),(.88,Z(hr=-5,lean=-3,ra=-9,la=16,puf=.6)),(1,Z())],(i-27)/45); q.update(e)
    q.update(cerrados=int(i<56),furia=int(58<=i<68)); 
    if 38<=i<54: q['hr']+=3*math.sin((i-38)*.6)
    return q
LA=dict(ent=(l_ent,72),idle=(l_idle,36),a1=(l_a1,36),a2=(l_a2,42),ult=(l_ult,54),furia=(l_furia,36),idle2=(lambda i:l_idle(i,furia=1,puf=.5),36),ko=(l_ko,40))
# ================= FREYA =================
def f_base(w): return dict(w=w,baja=1.4+1.4*math.sin(w),hy=-.9*math.sin(w-.7),ra=1.2*math.sin(w-.4),la=2*math.sin(w+.5),hr=.7*math.sin(w),br=.12)
def f_idle(i,n=36,**k): return {**f_base(TAU*i/n),**k}
def f_a1(i,n=36,br=.12):
    q=keys([(0,Z(hh=0)),(.28,Z(ra=-8,ral=-30,hh=-10,lean=-7,tx=-8,baja=5,hr=-6,la=20)),(.42,Z(ra=-11,ral=-35,hh=-14,lean=-9,tx=-10,baja=7,hr=-7,la=24)),(.49,Z(ra=24,hh=36,lean=11,tx=20,baja=8,hr=7,la=-20)),(.70,Z(ra=23,hh=36,lean=10,tx=19,baja=7,hr=6,la=-18)),(1,Z(hh=0))],i/n)
    q.update(w=TAU*i/n,boca=int(12<=i<26),br=br+(.5 if 14<=i<26 else 0)); 
    if 18<=i<22: q['ty']=vib(i,1.4)
    return q
def f_a2(i,n=48,br=.12):
    q=keys([(0,Z(hh=0)),(.14,Z(ra=20,hh=0,lean=-8,baja=9,hr=-5,la=10)),(.22,Z(ra=0,ral=-8,hh=74,lean=0,baja=5,la=30)),(.68,Z(ra=0,ral=-8,hh=74,lean=0,baja=4,la=30)),(.78,Z(ra=16,hh=30,lean=9,baja=9,hr=6,la=0)),(1,Z(hh=0))],i/n)
    q.update(w=TAU*i/n,boca=int(9<=i<38),br=br+(.6 if 9<=i<36 else 0))
    if 10<=i<34: q['giro']=(i-9)/25*360*4
    return q
def f_ult(i,n=60):
    q=keys([(0,Z(hh=0)),(.18,Z(ra=10,hh=0,lean=6,baja=16,hr=6,la=0)),(.25,Z(ra=6,lean=6,baja=17,hr=7)),(.34,Z(ra=-12,ral=-34,hh=-14,lean=-8,ty=-84,hr=-7,la=30)),(.48,Z(ra=-14,ral=-38,hh=-16,lean=-10,ty=-96,hr=-8,la=34)),(.56,Z(ra=26,hh=36,lean=11,ty=0,baja=12,tx=16,hr=8,la=-24)),(.80,Z(ra=25,hh=36,lean=10,baja=10,tx=15,hr=6,la=-22)),(1,Z(hh=0))],i/n)
    q.update(w=TAU*i/n,furia=int(6<=i<48),br=min(1,.12+max(0,i-4)*.08) if i<48 else max(.12,1-(i-48)*.08))
    if 5<=i<15: q['hr']+=vib(i,1.5)
    if 34<=i<40: q['ty']=vib(i,2)
    return q
def f_furia(i,n=36):
    q=keys([(0,Z(hh=0)),(.38,Z(ra=8,baja=14,hr=9,lean=7,la=8)),(.46,Z(ra=8,baja=14,hr=9,lean=7,la=8)),(.52,Z(ra=-6,ral=-16,hh=-4,baja=2,ty=-8,hr=-9,lean=-8,la=44)),(.80,Z(ra=-5,ral=-13,hh=-3,baja=3,hr=-7,lean=-6,la=36)),(1,Z(hh=0))],i/n)
    q.update(w=TAU*i/n,furia=int(i>=16),cerrados=int(5<=i<15),br=.12 if i<16 else min(1,(i-15)*.3))
    if 18<=i<30: q['hr']+=vib(i,1.8)
    return q
def f_ko(i,n=40):
    q=keys([(0,Z(hh=0)),(.10,Z(lean=-13,tx=-12,hr=-13,ra=-16,la=28)),(.36,Z(lean=8,tx=-4,hr=8,baja=11,ra=-4,hh=-4)),(.58,Z(lean=8,tx=-2,hr=13,baja=20,ra=-8,hh=-6)),(1,Z(lean=8,tx=-2,hr=15,baja=22,ra=-8,hh=-6))],i/n)
    q.update(w=TAU*i/n,cerrados=int(i>=6),br=max(0,.12-i*.01)); return q
def f_ent(i,n=72):
    q=dict(w=TAU*i/36,br=.12); HX=(150,128,192)
    if i<11: u=i/11; q['libre']=(150,-330+(128+330)*u*u,192+720*(1-u)*-1)
    else: q['libre']=(150,128+(2 if i in(12,14) else 0),192+(4,-3,2,-1,0)[min(4,i-11)])
    if i<20: q['vis']=0; return q
    e=keys([(0,Z(ty=-320,la=40,hh=0)),(.17,Z(ty=0,baja=22,hr=9,lean=6,hh=0)),(.30,Z(baja=20,hr=10,lean=6,hh=0)),(.42,Z(baja=4,hr=3,hh=0)),(.52,Z(ra=20,hh=14,baja=6,lean=6)),(.60,Z(ra=-6,ral=-16,hh=-4,baja=1,ty=-8,hr=-9,lean=-8,la=44)),(.86,Z(ra=-5,ral=-12,hh=-3,hr=-7,lean=-6,la=34)),(1,Z(hh=0))],(i-20)/52); q.update(e)
    if i>=46: q['libre']=None
    q.update(cerrados=int(i<41),furia=int(50<=i<67),br=.12 if i<50 else min(1,(i-49)*.3) if i<62 else max(.12,1-(i-61)*.09))
    if 51<=i<64: q['hr']+=vib(i,1.8)
    return q
FA=dict(ent=(f_ent,72),idle=(f_idle,36),a1=(f_a1,36),a2=(f_a2,48),ult=(f_ult,60),furia=(f_furia,36),idle2=(lambda i:f_idle(i,furia=1,br=.95),36),ko=(f_ko,40))
# ================= ASTRA =================
def s_base(w): return dict(w=w,by=-4+2.6*math.sin(w),ra=1.6*math.sin(w-.5),la=3*math.sin(w+.6),hr=1*math.sin(w+.3))
def s_idle(i,n=36,**k): return {**s_base(TAU*i/n),**k}
def s_m(i,n,K,**k): q=keys(K,i/n); q.update(w=TAU*i/n,by=-4+2.6*math.sin(TAU*i/n)); q.update(k); return q
def s_a1(i,n=36): return s_m(i,n,[(0,Z(hh=0)),(.30,Z(ra=-8,ral=-18,hh=-4,lean=-6,tx=-6,hr=-5,la=14)),(.42,Z(ra=-10,ral=-22,hh=-6,lean=-7,tx=-7,hr=-6,la=16)),(.49,Z(ra=30,hh=26,lean=9,tx=10,hr=5,la=-14)),(.66,Z(ra=28,hh=24,lean=8,tx=9,hr=4,la=-12)),(1,Z(hh=0))],boca=int(16<=i<25))
def s_a2(i,n=48):
    q=s_m(i,n,[(0,Z(hh=0)),(.16,Z(baja=4,hr=5,ra=8,la=-8)),(.26,Z(ty=-12,ra=-4,ral=-16,hh=2,la=46,hr=-7,lean=-3)),(.74,Z(ty=-12,ra=-4,ral=-15,hh=2,la=42,hr=-6,lean=-3)),(1,Z(hh=0))],boca=int(12<=i<36))
    if 12<=i<36: q['ra']+=2.5*math.sin(i*1.1)
    return q
def s_ult(i,n=60):
    q=s_m(i,n,[(0,Z(hh=0)),(.16,Z(ty=-8,hr=6,ra=-4,la=6)),(.26,Z(ty=-22,ra=-4,ral=-14,la=40,hr=2)),(.50,Z(ty=-26,ra=-5,ral=-18,la=46,hr=-4)),(.57,Z(ty=-14,ra=22,hh=0,lean=8,la=-18,hr=6)),(.78,Z(ty=-12,ra=20,lean=7,la=-14,hr=5)),(1,Z(hh=0))],cerrados=int(5<=i<27),furia=int(29<=i<48))
    if 14<=i<30: q['hh']=360*ease((i-14)/16)
    return q
def s_furia(i,n=36):
    q=s_m(i,n,[(0,Z(hh=0)),(.38,Z(baja=6,hr=9,lean=5,ra=8,la=-6)),(.46,Z(baja=6,hr=9,lean=5,ra=8,la=-6)),(.52,Z(ty=-16,hr=-9,lean=-6,ra=-6,ral=-15,la=50)),(.80,Z(ty=-13,hr=-6,lean=-4,ra=-5,ral=-12,la=42)),(1,Z(hh=0))],furia=int(i>=17),cerrados=int(5<=i<16))
    if 18<=i<30: q['hr']+=vib(i,1.8)
    return q
def s_ko(i,n=40):
    q=keys([(0,Z(hh=0)),(.10,Z(lean=-12,tx=-10,hr=-12,ra=-16,la=26)),(.36,Z(ty=2,lean=6,hr=8,ra=-4)),(.60,Z(ty=4,baja=16,lean=6,hr=13,ra=-6,la=-6)),(1,Z(ty=4,baja=18,lean=6,hr=15,ra=-6,la=-6))],i/n); q.update(w=TAU*i/n,by=0,cerrados=int(i>=6))
    for k in range(7):
        d=max(0,i-7-((k*3)%7)*1.5); q['cs%d'%k]=d*d*.9
    q['sv']=7 if i<30 else 0; q['rueda']=1 if i<30 else 0; return q
def s_ent(i,n=72):
    q=dict(w=TAU*i/36,by=-4+2.6*math.sin(TAU*i/36),sv=min(7,max(0,(i-1)/3.6)),rueda=int(i>0),lit=int(27<=i<32 or 56<=i<62))
    if i<32: q['vis']=0; return q
    e=keys([(0,Z(ty=-300,la=44,ra=-4,ral=-14,hh=0)),(.36,Z(ty=-8,la=40,ra=-4,ral=-12,hr=4,hh=0)),(.56,Z(ty=0,la=6,ra=0,hr=7,hh=0)),(.62,Z(ty=0,hr=7,hh=0)),(.70,Z(ty=-12,hr=-8,lean=-5,ra=-6,ral=-15,la=48,hh=0)),(.86,Z(ty=-9,hr=-5,lean=-3,ra=-4,ral=-11,la=36,hh=0)),(1,Z(hh=0))],(i-32)/40); q.update(e)
    q.update(cerrados=int(i<57),furia=int(59<=i<68)); return q
AA=dict(ent=(s_ent,72),idle=(s_idle,36),a1=(s_a1,36),a2=(s_a2,48),ult=(s_ult,60),furia=(s_furia,36),idle2=(lambda i:s_idle(i,furia=1),36),ko=(s_ko,40))
ANN=dict(lana=LA,garra=FA,astra=AA)
