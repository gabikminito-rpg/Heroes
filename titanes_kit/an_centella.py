from rig_centella import *
TAU=2*math.pi; PISO=184
def base(i): w=TAU*i/36; return dict(w=w,by=1.8*math.sin(2*w),lx=2*math.sin(2*w+.5),ly=-2.2*math.sin(2*w+.2),rx=2.4*math.sin(2*w-.4),ry=-2.4*math.sin(2*w-.7),hr=1.2*math.sin(w),aro=1.6*math.sin(w),z=i//3)
def idle(i,**k): q=base(i); q.update(k); return q
N0=dict(lx=0,ly=0,rx=0,ry=0,rs=1,ls=1,lean=0,tx=0,baja=0,hr=0)
def P_(**k): o=dict(N0); o.update(k); return o
def a1(i,n=36,**k):
    q=keys([(0,N0),(.2,P_(rx=-36,ry=-14,rs=.84,lean=-10,tx=-12,baja=5,hr=-5,lx=16,ly=-10)),(.39,P_(rx=-42,ry=-16,rs=.82,lean=-12,tx=-17,baja=8,hr=-6,lx=20,ly=-13)),(.45,P_(rx=50,ry=-34,rs=1.5,lean=11,tx=30,baja=9,hr=2,lx=-10,ly=2)),(.66,P_(rx=48,ry=-32,rs=1.46,lean=11,tx=30,baja=10,hr=2,lx=-10,ly=3)),(1,N0)],i/n)
    q.update(w=TAU*i/n,z=i//2,car=1 if 8<i<24 else 0,rfr=14<i<30,ratras=False); 
    if 16<=i<23: r=(i-15)*9; q['ondas']=[(268+(i-16)*3,98,12+r,8-(i-16))]+([(256+(i-18)*3,98,(i-17)*8,5)] if i>=19 else [])
    q.update(k); return q
GO5=[9,15,21,27,35]
def a2(i,n=52,**k):
    q=P_(baja=4,lean=3,tx=6*ease(i/6)*(1-ease((i-42)/9)),lx=14,ly=-16,rx=-20,ry=-14); e=ease(i/6)*(1-ease((i-42)/9))
    for a in N0: q[a]=N0[a]+(q[a]-N0[a])*e if a!='tx' else q[a]
    on=[]
    for z,t in enumerate(GO5):
        r=i-t; big=z==4; H=5 if not big else 7
        if -2<=r<H:
            u=ease((r+2)/3) if r<1 else 1-ease((r-H+3)/3)
            if z%2==0: q['rx']+=u*(66 if not big else 74); q['ry']+=u*(-16-6*(z%4)); q['rs']=1+u*(.22 if not big else .55); q['rfr']=u>.3; q['lean']+=u*8; q['tx']+=u*(8+z*2)
            else: q['lx']+=u*92; q['ly']+=u*(-16+8*(z//2)); q['ls']=1+u*.3; q['lfr']=u>.35; q['lean']+=u*10; q['tx']+=u*(8+z*2)
            if 1<=r<5: on.append(((236+z*4 if z%2==0 else 196)+r*3+(18 if big else 0),96+(-10,8,-4,12,0)[z],(10 if not big else 18)+r*8,6-r))
    q.update(w=TAU*i/n,z=i//2,car=1 if 4<i<42 else 0,ondas=on); q.update(k); return q
def ult(i,n=64,**k):
    q=keys([(0,N0),(.10,P_(baja=14,lean=6,hr=8,lx=10,ly=14,rx=-20,ry=18,rs=.85)),(.19,P_(lx=6,ly=-92,rx=4,ry=-92,lean=-2,hr=-7,ty=-4)),(.50,P_(lx=4,ly=-96,rx=6,ry=-96,lean=-3,hr=-9,ty=-6)),(.555,P_(lx=52,ly=4,rx=20,ry=-6,lean=17,baja=26,tx=26,hr=4,ty=0,rs=1.2,ls=1.15)),(.78,P_(lx=52,ly=3,rx=20,ry=-8,lean=17,baja=28,tx=26,hr=6,ty=0,rs=1.2,ls=1.15)),(1,P_(ty=0))],i/n)
    q.update(w=TAU*i/n,z=i,car=1 if 8<i<48 else 0,furia=1 if 8<i<50 else 0,lit=7 if i<35 else 0,late=(i%2) if 10<i<35 else 0)
    if 12<=i<33:
        ex=[]; cx,cy=80,78
        for z,a in enumerate([-10,20,52,90,128,160,190]):
            if (i+z)%3==0: continue
            a=math.radians(a); x0,y0=cx+math.cos(a)*80,cy-math.sin(a)*80; F=(36,-10) if z>3 else (150,-10); 
            m=[lerp((x0,y0),F,u) for u in(0,.3,.6,1)]; ex.append(([(x+((i*7+z*5+k*3)%7-3)*3,y+((i*3+z*7+k*5)%7-3)*3) if 0<k<3 else (x,y) for k,(x,y) in enumerate(m)],5))
        q['extra']=ex
    if 34<=i<44: r=i-34; q['ondas']=[(190,170,20+r*7,max(2,9-r))] if False else []
    q['lfr']=34<=i<56; q['rfr']=34<=i<56; q.update(k); return q
def ent(i,n=72):
    q=dict(w=TAU*i/36,z=i//2)
    T0=[2,5,8,11,14,17,20]; OR=[0,6,1,5,2,4,3]
    for k,o in enumerate(OR): r=(i-T0[k]); q['v%d'%o]=1 if r>=0 else 0; q['d%d'%o]=-8 if r==0 else (5 if r==1 else 0)
    q['fierro']=1 if i>=22 else 0; q['lit']=7 if i<60 else max(0,7-(i-59))
    if i<30: q['solo_aro']=True; q['late']=i%2 if i>21 else 0
    else: q.update(keys([(30,P_(baja=30,lean=14,hr=14,lx=20,ly=8,rx=4,ry=0,rs=.9)),(42,P_(baja=29,lean=13,hr=14,lx=20,ly=8,rx=4,ry=0,rs=.9)),(50,P_(lx=-4,ly=-80,rx=16,ry=-82,lean=-6,hr=-9)),(60,P_(lx=-4,ly=-78,rx=16,ry=-80,lean=-6,hr=-9)),(71,N0)],i)); q['cerrados']=1 if i<44 else 0; q['furia']=1 if 46<i<62 else 0; q['car']=1 if i>44 and i<64 else 0
    if 27<=i<34 and i!=30: j=(i%3)*7; q['extra']=[([(80+j,-168),(58-j,-110),(98+j,-60),(66,-6),(94-j,60),(80,176)],26-abs(i-29)*3),([(94,-62),(122+j,-20),(104,24),(136-j,80),(118,176)],8),([(66,-8),(38-j,30),(54,64),(20+j,110),(36,176)],8)]
    return q
def furia(i,n=36):
    q=keys([(0,N0),(.2,P_(baja=16,lean=12,hr=16,lx=14,ly=14,rx=-26,ry=16,rs=.85)),(.44,P_(baja=19,lean=13,hr=18,lx=15,ly=16,rx=-28,ry=18,rs=.85)),(.54,P_(lx=-8,ly=-46,rx=10,ry=-52,rs=1.15,lean=-8,hr=-10)),(.82,P_(lx=-8,ly=-44,rx=10,ry=-50,rs=1.12,lean=-7,hr=-9)),(1,N0)],i/n)
    q.update(w=TAU*i/n,z=i,cerrados=1 if 5<i<18 else 0,furia=1 if i>=18 else 0,car=1 if i>=18 else 0,late=i%2 if i>17 else 0,lit=2 if i<18 else 4)
    if 18<=i<30: q['tx']=(-1)**i*1.5
    if 18<=i<30 and i%3!=2: q['extra']=[([(24,-2),(4,-24),(16,-34),(-14,-62)],6),([(136,-2),(158,-24),(146,-36),(176,-66)],6),([(80,-22),(66,-50),(92,-64),(76,-100)],6)]
    return q
def ko(i,n=44):
    q=keys([(0,N0),(.1,P_(lean=-14,tx=-14,hr=-11,lx=-10,ly=-22,rx=20,ry=-34)),(.36,P_(lean=5,tx=-10,hr=8,baja=14,lx=8,ly=4,rx=-20,ry=14,rs=.85)),(.56,P_(lean=13,tx=-8,hr=17,baja=33,lx=12,ly=6,rx=-10,ry=-4,rs=.75)),(1,P_(lean=14,tx=-8,hr=19,baja=34,lx=12,ly=6,rx=-10,ry=-6,rs=.75))],i/n)
    q.update(w=TAU*i/36*.5,z=i,cerrados=1 if i>15 else 0,lit=0,rayos=1 if i<14 and i%3 else 0,fierro=1 if i<8 else 0)
    for k,o in enumerate([0,6,1,5,2,4,3]):
        r=max(0,i-7-k*1.6); q['d%d'%o]=r*r*.95; Y=78-math.sin(math.radians([-10,20,52,90,128,160,190][o]))*93.5+q['d%d'%o]
        if Y>172: q['v%d'%o]=0
    return q
ANIM=dict(ent=(ent,72),idle=(lambda i:idle(i,lit=1),36),a1=(lambda i:a1(i,lit=2),36),a2=(lambda i:a2(i,lit=3),52),ult=(ult,64),furia=(furia,36),idle2=(lambda i:idle(i,lit=5,furia=1),36),ko=(ko,44))
