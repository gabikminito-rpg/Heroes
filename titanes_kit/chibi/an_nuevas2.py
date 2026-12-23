# movimientos de Brisa, Aurora y Bridget (15 cuadros por segundo)
from nuevas2 import *
from an_nuevas import Z,vib,TAU
def base(w,h):
    q=dict(w=w,baja=1+math.sin(w),hy=-.7*math.sin(w-.7),ra=1.3*math.sin(w-.4),la=2.4*math.sin(w+.8),hr=.8*math.sin(w))
    if h=='brisa': q['hel']=100+w*180/math.pi
    return q
def mk(h):
    def idle(i,n=36,**k): q={**base(TAU*i/n,h),**k}; return q
    def fin(q,i,n,hel=None):
        q.setdefault('w',TAU*i/n)
        if h=='brisa': q['hel']=100+(i*10 if hel is None else hel)
        return q
    def a1(i,n=36):
        if h=='brigid':  # estocada: se agacha, embiste y clava el florete al frente
            q=keys([(0,Z(hh=0)),(.30,Z(ra=-14,ral=-10,hh=-30,lean=-8,tx=-8,baja=6,hr=-5,la=20)),(.42,Z(ra=-16,ral=-12,hh=-34,lean=-9,tx=-10,baja=7,hr=-6,la=22)),(.48,Z(ra=40,ral=6,hh=58,lean=14,tx=30,baja=10,hr=6,la=-18)),(.70,Z(ra=38,ral=6,hh=56,lean=13,tx=28,baja=9,hr=5,la=-16)),(1,Z(hh=0))],i/n)
        else:
            q=keys([(0,Z(hh=0)),(.30,Z(ra=-9,ral=-28,hh=-14,lean=-6,tx=-5,baja=3,hr=-5,la=16)),(.42,Z(ra=-11,ral=-32,hh=-18,lean=-7,tx=-6,baja=4,hr=-6,la=18)),(.50,Z(ra=60,hh=30,lean=10,tx=14,baja=9,hr=6,la=-14)),(.68,Z(ra=58,hh=28,lean=9,tx=13,baja=8,hr=5,la=-12)),(1,Z(hh=0))],i/n)
        q.update(boca=int(16<=i<25)); return fin(q,i,n)
    def a2(i,n=48):
        if h=='brigid':  # carrera de tres estocadas
            K=[(0,Z(hh=0)),(.16,Z(ra=-10,hh=-20,lean=-6,baja=6,la=16))]
            for z,u in enumerate((.26,.42,.58)): K+=[(u,Z(ra=40,ral=4,hh=56,lean=12,tx=26+z*10,baja=8,la=-16)),(u+.08,Z(ra=6,hh=10,lean=4,tx=20+z*10,baja=5,la=0))]
            K+=[(1,Z(hh=0))]; q=keys(K,i/n)
        else:
            q=keys([(0,Z(hh=0)),(.18,Z(ra=-13,ral=-10,hh=-10,lean=-4,baja=4,hr=-4,la=26)),(.26,Z(ra=-6,ral=-30,hh=-24,lean=4,hr=5,la=-22,ty=-5)),(.74,Z(ra=-4,ral=-28,hh=-22,lean=4,baja=1,hr=4,la=-18)),(1,Z(hh=0))],i/n)
            if 12<=i<36: q['ra']+=(4,0,-4,0)[i%4]
        q.update(boca=int(10<=i<36)); return fin(q,i,n,hel=i*(24 if 8<=i<38 else 10))
    def ult(i,n=60):
        q=keys([(0,Z(hh=0)),(.16,Z(ra=-6,baja=7,hr=4,la=10)),(.26,Z(ty=-24,ra=-10,ral=-26,hh=-20,la=40,hr=-3)),(.50,Z(ty=-28,ra=-12,ral=-30,hh=-24,la=44,hr=-5)),(.57,Z(ty=-4,ra=40,hh=40,lean=10,tx=12,baja=6,la=-20,hr=7)),(.80,Z(ra=36,hh=36,lean=9,tx=10,baja=5,la=-16,hr=5)),(1,Z(hh=0))],i/n)
        if h=='brigid' and 30<=i<44: q['hh']+=(0,22,-14,30)[i%4]; q['ra']+=(0,8,-6,10)[i%4]
        q.update(cerrados=int(5<=i<24),furia=int(26<=i<48)); return fin(q,i,n,hel=i*(30 if 6<=i<48 else 10))
    def furia(i,n=36):
        q=keys([(0,Z(hh=0)),(.36,Z(baja=11,hr=8,lean=5,ra=6,la=10)),(.44,Z(baja=11,hr=8,lean=5,ra=6,la=10)),(.50,Z(baja=-1,ty=-7,hr=-8,lean=-5,ra=-5,ral=-16,hh=-10,la=34)),(.60,Z(hr=-6,lean=-4,ra=-4,ral=-13,hh=-8,la=28)),(.82,Z(hr=-4,lean=-3,ra=-3,ral=-9,la=20)),(1,Z(hh=0))],i/n)
        q.update(furia=int(i>=17),cerrados=int(6<=i<16))
        if 17<=i<30: q['hr']+=vib(i,1.6)
        return fin(q,i,n,hel=i*(26 if i>=17 else 6))
    def ko(i,n=40):
        q=keys([(0,Z(hh=0)),(.10,Z(lean=-11,tx=-10,hr=-12,baja=2,ra=-14,la=24)),(.34,Z(lean=6,tx=-4,hr=8,baja=8,ra=5)),(.60,Z(lean=4,tx=-3,hr=13,baja=19,ra=2,la=-4)),(1,Z(lean=4,tx=-3,hr=15,baja=21,ra=2,la=-4))],i/n)
        q.update(cerrados=int(i>=6)); return fin(q,i,n,hel=min(i,20)*(20-min(i,20)/2)*.6)
    def ent(i,n=72):
        q=dict(w=TAU*i/36)
        if i<14: q['vis']=0; q['telar']=0; q['med']=0; q['raf']=0; return fin(q,i,n,hel=i*30)
        e=keys([(0,Z(ty=-300,hh=0)),(.16,Z(ty=0,baja=16,hr=7,hh=0)),(.30,Z(baja=6,hr=9,hh=0)),(.50,Z(baja=6,hr=10,hh=0)),(.60,Z(baja=9,hr=6,hh=0)),(.68,Z(ty=-6,baja=-1,hr=-8,lean=-4,ra=-14,ral=-16,hh=-12,la=26)),(.86,Z(hr=-5,lean=-3,ra=-9,ral=-10,hh=-8,la=16)),(1,Z(hh=0))],(i-14)/58); q.update(e)
        q.update(cerrados=int(i<44),furia=int(48<=i<62))
        if h=='ovillo': q['telar']=int(i>=40)
        if h=='brigid': q['med']=int(i>=40)
        if h=='brisa': q['raf']=int(i>=46)
        return fin(q,i,n,hel=i*(30 if i<20 or i>=46 else 8))
    return dict(ent=(ent,72),idle=(lambda i:fin(idle(i),i,36,hel=i*10),36),a1=(a1,36),a2=(a2,48),ult=(ult,60),furia=(furia,36),idle2=(lambda i:fin(idle(i,furia=1),i,36,hel=i*20),36),ko=(ko,40))
ANN2={h:mk(h) for h in ('brisa','ovillo','brigid')}
