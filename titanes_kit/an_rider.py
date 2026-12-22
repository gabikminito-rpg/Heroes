from rig_rider import *
TAU=2*math.pi
def base(w): return dict(w=w,by=1.6*math.sin(w),la=2.5*math.sin(w+.6),ra=2.2*math.sin(w-.5),hr=1.0*math.sin(w+.3),estela=1+.25*math.sin(w*3))
def mez(b,d):
    o=dict(b)
    for k,v in d.items(): o[k]=(o.get(k,0)+v) if k in('by','la','ra','hr') else v
    return o
def idle(i,n=36,**k): return mez(base(TAU*i/n),k)
R0_=dict(ra=0,rw=0,la=0,lean=0,tx=0,baja=0,hr=0)
def a1(i,n=36):
    t=i/n; q=keys([(0,R0_),(.18,dict(ra=-122,rw=-22,la=16,lean=-8,tx=-10,baja=3,hr=-3)),(.37,dict(ra=-132,rw=-30,la=20,lean=-10,tx=-14,baja=6,hr=-4)),(.44,dict(ra=-16,rw=2,la=-16,lean=11,tx=24,baja=9,hr=5)),(.66,dict(ra=-13,rw=4,la=-14,lean=11,tx=26,baja=10,hr=6)),(1,R0_)],t)
    if i>=15: q['frente']=i<30
    q['estela']=2 if 6<=i<16 else 1; q['w']=TAU*i/n; return q
KT=[8+3*k for k in range(8)]; KO=[7,0,6,1,5,2,4,3]
def a2(i,n=48):
    q=keys([(0,R0_),(.13,dict(ra=6,rw=0,la=-88,lean=-5,tx=-6,baja=2,hr=-3)),(.66,dict(ra=8,rw=0,la=-92,lean=4,tx=2,baja=3,hr=2)),(.78,dict(ra=2,la=-30,lean=0)),(1,R0_)],i/n)
    q['w']=TAU*i/n; q['rueda']=-.0
    for z,o in enumerate(KO):
        t=KT[z]; q['b%d'%o]=1 if 3<=i<t+3 else 0; q['s%d'%o]=ease((i-2)/5)*9
        if t-2<=i<t: q['s%d'%o]=9-(i-t+3)*7
        if t<=i<t+2: q['s%d'%o]=26+(i-t)*34
        if t+2<=i<38: q['k%d'%o]=0
        if i>=38: r=(i-38-z*.5)/5; q['k%d'%o]=1 if r>0 else 0; q['s%d'%o]=-26*(1-ease(r)); q['b%d'%o]=1 if r<1.2 else 0
        if i==t or i==t+1: q['la']-=9; q['tx']=q.get('tx',0)+3
    q['estela']=1.7 if 4<i<36 else 1; return q
def ult(i,n=60):
    q=keys([(0,R0_),(.12,dict(ra=-150,rw=-2,la=-34,lean=-3,baja=0,hr=-6,rueda=0)),(.40,dict(ra=-152,rw=0,la=-40,lean=-4,baja=0,hr=-7,rueda=TAU,ty=-6)),(.50,dict(ra=-60,rw=-70,la=30,lean=-12,baja=20,tx=-22,hr=6,rueda=TAU)),(.545,dict(ra=-24,rw=-8,la=-30,lean=14,baja=16,tx=38,hr=6,rueda=TAU)),(.80,dict(ra=-14,rw=-2,la=-10,lean=9,baja=14,tx=38,hr=12,rueda=TAU)),(1,dict(R0_,rueda=TAU))],i/n)
    q['w']=TAU*i/n; q['furia']=1 if i<34 or i>=48 else 0; q['cerrados']=1 if 36<=i<48 else 0; q['estela']=2.4 if 6<i<34 else 1
    for o in range(8): q['b%d'%o]=1 if 5<i<32 else 0; q['s%d'%o]=ease((i-4)/10)*14 if i<32 else 14*(1-ease((i-32)/10))
    if 30<=i<50: q['frente']=True
    return q
def ent(i,n=72):
    # caen 8 katanas al piso, ella aterriza entre ellas, y las katanas suben a su espalda
    q=dict(w=TAU*i/36); T0=[2+3*k for k in range(8)]; OR=[3,5,1,7,0,4,2,6]
    for z,o in enumerate(OR):
        t=T0[z]; r=(i-t)/3; q['k%d'%o]=1 if r>=0 else 0; q['u%d'%o]=ease((i-46-z*.6)/9); q['y%d'%o]=-230*(1-min(1,r)) if r<1 else (2 if r<1.7 else 0); q['b%d'%o]=1 if 45<i<60 else 0
    if i<28: q['solo_k']=True; return q
    r=min(1,(i-28)/4); q.update(ty=-240*(1-r)); q.update(keys([(28,dict(ra=-60,rw=0,la=-30,lean=0,baja=0,hr=0)),(32,dict(ra=26,rw=-6,la=22,lean=12,baja=28,hr=14)),(43,dict(ra=26,rw=-6,la=20,lean=11,baja=26,hr=14)),(52,dict(ra=-14,rw=-8,la=-20,lean=-5,baja=0,hr=-6)),(61,dict(ra=-10,rw=-6,la=-14,lean=-3,baja=0,hr=-4)),(71,R0_)],i))
    q['cerrados']=1 if i<46 else 0; q['furia']=1 if 46<=i<62 else 0; q['estela']=2.6*(1-abs(i-54)/9) if 46<=i<62 else 1; return q
def furia(i,n=36):
    q=keys([(0,R0_),(.2,dict(ra=22,rw=0,la=16,lean=10,baja=14,hr=14)),(.42,dict(ra=24,rw=0,la=18,lean=11,baja=17,hr=16)),(.52,dict(ra=-36,rw=-20,la=36,lean=-10,baja=0,hr=-10)),(.8,dict(ra=-34,rw=-18,la=34,lean=-9,baja=0,hr=-9)),(1,R0_)],i/n); q['w']=TAU*i/n
    q['cerrados']=1 if 5<i<17 else 0; q['furia']=1 if i>=17 else 0; q['estela']=3 if 17<=i<30 else 1
    for o in range(8): q['b%d'%o]=1 if 16<i<30 else 0; q['s%d'%o]=(-10*ease((i-4)/6) if i<16 else 22*max(0,1-abs(i-21)/12))
    if 17<=i<28: q['tx']=(-1)**i*1.5
    return q
def ko(i,n=40):
    q=keys([(0,R0_),(.12,dict(ra=-28,rw=-20,la=34,lean=-13,baja=0,tx=-12,hr=-10)),(.40,dict(ra=20,rw=0,la=6,lean=6,baja=14,tx=-8,hr=8)),(.62,dict(ra=34,rw=-10,la=-6,lean=13,baja=33,tx=-6,hr=17)),(1,dict(ra=35,rw=-10,la=-7,lean=14,baja=34,tx=-6,hr=19))],i/n); q['w']=TAU*i/36*.5
    q['cerrados']=1 if i>14 else 0; q['estela']=max(0,1-i/12)
    for z,o in enumerate([0,7,2,5,1,6,3,4]):
        t=6+z*2; r=(i-t)/8; q['s%d'%o]=0; q['u%d'%o]=1-ease(r); q['y%d'%o]=0 if r<1 else 0
        if r>1.6: q['k%d'%o]=0
    return q
ANIM=dict(ent=(ent,72),idle=(idle,36),a1=(a1,36),a2=(a2,48),ult=(ult,60),furia=(furia,36),idle2=(lambda i:idle(i,furia=1),36),ko=(ko,40))
