from rig_mary import *
import random
TAU=2*math.pi; PISO=196
def base(i): w=TAU*i/36; return dict(w=w,by=3.6*math.sin(w),flap=5*math.sin(w+.7),gira=30*i/36,hr=1.1*math.sin(w+.4))
def idle(i,**k): q=base(i); q.update(k); return q
N0=dict(sr=0,sx=0,sy=0,lean=0,tx=0,ty=0,flap=0,hr=0,baja=0,pico=0)
def P_(**k): o=dict(N0); o.update(k); return o
def a1(i,n=36,**k):
    q=keys([(0,N0),(.18,P_(sy=-8,flap=-12,lean=-5,hr=-4,tx=-5)),(.40,P_(sy=-10,flap=-16,lean=-7,hr=-5,tx=-8)),(.47,P_(sy=4,flap=18,lean=8,hr=4,tx=10,pico=6)),(.66,P_(sy=3,flap=13,lean=6,hr=3,tx=9,pico=3)),(1,N0)],i/n)
    q.update(w=TAU*i/n,gira=30*i/36+(ease(i/16)*60 if i<16 else 60))
    if 3<=i<17: u=ease((i-3)/8); q['lanzas']=[(112-(ease((i-11)/4)*14 if i>11 else 0),-34-3*math.sin(i*.8),17,150,max(.12,u))]
    q.update(k); return q
def cub(i,n=20,**k): u=ease(i/(n-1)); q=dict(w=TAU*i/36,gira=30*i/36,cap=u,flap=8*math.sin(math.pi*u),lean=0,by=0); q.update(k); return q
def cubi(i,**k): w=TAU*i/36; q=dict(w=w,by=3*math.sin(w),gira=30*i/36,cap=1); q.update(k); return q
def ult(i,n=62,**k):
    q=keys([(0,N0),(.13,P_(sr=-100,sx=40,sy=-26,flap=6,lean=2)),(.22,P_(sr=-168,sx=36,sy=-46,flap=18,lean=-5,hr=-6,ty=-6,pico=8)),(.54,P_(sr=-174,sx=35,sy=-50,flap=22,lean=-7,hr=-8,ty=-10,pico=15)),(.60,P_(sr=-80,sx=46,sy=-6,flap=-20,lean=11,hr=5,tx=16,ty=2,pico=4)),(.80,P_(sr=-76,sx=46,sy=-4,flap=-14,lean=10,hr=6,tx=16,ty=2,pico=3)),(.90,P_(sr=-30,sx=20,sy=-2,flap=-4,lean=4)),(1,N0)],i/n)
    q.update(w=TAU*i/n,gira=300*ease(i/n),furia=1 if 9<i<52 else 0,espf=q['sr']<-24); q.update(k); return q
def lluvia(i,n=9,sd=2,y0=-120,vel=5.2,vida=60):
    r=random.Random(sd); o=[]
    for k in range(n):
        x,t0,v,a=r.uniform(-50,210),r.uniform(0,vida*.7),r.uniform(.8,1.25)*vel,r.uniform(-40,40); y=y0+(i-t0)*v
        if i>t0 and y<178: o.append((x+math.sin(i*.25+k)*12,y,a+math.sin(i*.25+k*2)*50-90,r.uniform(13,20)))
    return o
def ent(i,n=72):
    q=dict(w=TAU*i/36,gira=30*i/36)
    q['ty']=-250*(1-eo(i/32))+0; q['cap']=1 if i<36 else 1-ease((i-36)/9); q['sol']=0 if i<42 else min(1.12,ease((i-42)/8)*1.12) if i<52 else 1.12-.12*ease((i-52)/6); q['flap']=0 if i<36 else 20*math.sin(math.pi*min(1,(i-38)/22)) if i>38 else -4; q['pico']=0 if i<44 else 14*(1-ease((i-46)/20)); q['cerrados']=1 if i<45 else 0; q['hal']=-60*(1-ease((i-46)/8)) if i<56 else 0
    if q['hal']<-40: q['hal']=-400
    q['plumas']=lluvia(i,12); return q
def eo(u): u=max(0,min(1,u)); return 1-(1-u)**3
def furia(i,n=36,**k):
    q=keys([(0,N0),(.2,P_(hr=14,lean=6,flap=-18,ty=4,sy=4)),(.42,P_(hr=16,lean=7,flap=-22,ty=6,sy=5)),(.52,P_(hr=-9,lean=-6,flap=24,ty=-10,pico=18,sy=-6)),(.82,P_(hr=-8,lean=-5,flap=20,ty=-9,pico=13,sy=-5)),(1,N0)],i/n)
    q.update(w=TAU*i/n,gira=30*i/36+(ease((i-17)/14)*120 if i>17 else 0),cerrados=1 if 5<i<17 else 0,furia=1 if i>=17 else 0)
    if 17<=i<29: q['tx']=(-1)**i*1.5
    q.update(k); return q
def ko(i,n=46):
    q=keys([(0,N0),(.1,P_(lean=-12,tx=-10,hr=-10,flap=16,ty=-6)),(.38,P_(lean=4,tx=-8,hr=9,flap=-16,ty=6,baja=8,sy=4)),(.58,P_(lean=6,tx=-6,hr=15,flap=-34,ty=12,baja=30,sy=2)),(1,P_(lean=7,tx=-6,hr=17,flap=-37,ty=12,baja=32,sy=2))],i/n)
    q.update(w=TAU*i/36*.5,gira=40*ease(i/20),cerrados=1 if i>14 else 0,cae=-14*ease((i-12)/16),sol=1 if i<14 else max(0,1-ease((i-14)/9)),soly=max(0,i-14)**2*.5,plumas=lluvia(i,14,5,-90,4.4,46) if i>4 else [],hal=0 if i<20 else (i-20)**2*.5 if i<34 else 900); return q
ANIM=dict(ent=(ent,72),idle=(idle,36),a1=(a1,36),cub=(cub,20),cubi=(cubi,36),ult=(ult,62),furia=(furia,36),idle2=(lambda i:idle(i,furia=1),36),ko=(ko,46))
