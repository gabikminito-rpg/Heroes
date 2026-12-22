"""ultis hechas con el kit: python3 nuevas.py solenne|alas_solenne|alas_astra|chispa|marea|yuzu|tama|thordis|centella"""
import os,sys
id=sys.argv[1];SZ_={'alas_solenne':'200,150','alas_astra':'200,150'}.get(id,'224,160');os.environ['SZ']=SZ_
D='./';corta=lambda f:open(D+f).read().split('\ndef gen(')[0]
BASE={'marea':'lr2.py','solenne':'lr2.py','centella':'lr1.py','yuzu':'sr1.py','tama':'sr1.py','chispa':'sr3.py','thordis':'ur1.py','zenobia':'ur1.py'}.get(id)
_a=sys.argv;sys.argv=[_a[0],'nada']
exec(open(D+'srlib.py').read())
if BASE:
    t=corta(BASE);import re
    t='\n'.join(l for l in t.split('\n') if not l.startswith('exec(') and not l.startswith('gen('));exec(t)
K=open(D+'kit.py').read();exec('\n'.join(l for l in K.split('\n') if not l.startswith('exec(open(')))
from PIL import Image
P_=dict(PALS);ORO=[(170,82,10),(236,150,24),(255,214,84),(255,250,214),(255,120,60),(150,120,90)]
SOL=[(150,74,14),(240,158,28),(255,220,96),(255,251,224),(255,150,70),(120,96,90)]
AUR=[(60,28,110),(124,84,214),(96,232,190),(236,255,244),(90,214,255),(60,60,90)]
RAY=[(176,84,0),(255,160,16),(255,226,70),(255,255,236),(110,190,255),(80,74,84)]
VIO=[(58,18,120),(128,60,232),(206,150,255),(250,236,255),(110,220,255),(70,56,96)]
POL=[(140,28,20),(236,86,26),(255,176,50),(255,246,170),(80,220,240),(70,62,74)]
AGU=PALS['agua'];HIE=PALS['hielo']

_hit,_zap=hit,zap
def game(nm,fr,cols=10,z=1):
    G_=[np.repeat(np.repeat(g,z,0),z,1) for g in resplandor(fr)];n=len(G_);R=-(-n//cols);h,w=G_[0].shape[:2];S=np.zeros((h*R,w*cols,4),np.uint8)
    for i,A in enumerate(G_):S[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w]=A
    Image.fromarray(S,'RGBA').save(f'game/{nm}.webp',lossless=True,method=6);print(nm,w,h,'n',n,'cols',cols,os.path.getsize(f'game/{nm}.webp')//1024,'KB',flush=True)
def usa(h=None,z=None):
    globals()['hit']=h or _hit;globals()['zap']=z or _zap
sem=lambda x,y:int(x*7+y*3)%97
# ---- SOLENNE: eclipse que gotea luz sobre el equipo
def sol_u(im,f,S):
    g=eo(f/12)*(1-cl((f-66)/10));cx,cy=112,48;PI=200;out=cl((f-66)/10);L=eo((f-24)/8)*(1-out)
    if L>.05:   # rayos picudos que nunca tocan la orilla
        an=np.arctan2(Y-cy,X-cx);r=np.hypot(X-cx,Y-cy);a=(an-f*.018)%(TAU/11)-TAU/22;z=np.floor((an-f*.018)/(TAU/11))
        lm=np.minimum(104/np.maximum(abs(np.cos(an)),.01),np.where(Y<cy,46/np.maximum(abs(np.sin(an)),.01),146/np.maximum(abs(np.sin(an)),.01)));u=r/(np.minimum(lm,150)*L*(.86+.12*np.sin(z*2.4+f*.12)))
        m=(u<1)&(abs(a)<.15*(1-u)**.55);im[grow(m)&(BAY<.5)]=SOL[1];im[m]=SOL[2];im[(u<.86)&(abs(a)<.07*(1-u))]=SOL[3]
    if g>.05:charco(im,cx,PI-4,104*g,SOL,f,40,.09,3);eclipse(im,cx,cy,27,f,SOL,PI-6,g,2)
    j=f-25
    if 0<=j<16:
        for z in range(2):
            q=j-z*4
            if q>=0:m=ring(cx,cy,30+9*q,max(1.2,6-.45*q));im[grow(m)&(NOI<.7)]=SOL[1];im[m]=(WH,SOL[2])[z]
        estrella(im,cx+20,cy-22,(18,34,44,40,32,25,19,14,10,7,5,4,3,2,2,2)[j],WH,SOL[1])
    for i in range(20):
        r=random.Random(i);k=(f-26-r.uniform(0,26))/20
        if 0<=k<1:x=cx+r.uniform(-94,94);y=PI-14-150*k;(plus if i%3 else heart)(im,x+4*sin(k*7+i),y,(4.4+2.4*r.random())*sin(pi*min(1,k*1.2+.12)),[SOL[0],SOL[1],SOL[2],SOL[3],WH,WH] if i%3 else PINK)
# ---- explosiones de burbujas
def nh_b(im,x,y,j,p=None,s=1,*r):
    if 0<=j<24:burbujas(im,x,y,18 if s<2 else 40,j,POL,sem(x,y),24,9 if s<2 else 13)
def chi_u(im,f,S):usa(nh_b);ch_u(im,f,S);usa()
def mar2_u(im,f,S):
    HT=[26,32,38,44,50,58];XS=(186,150,196,164,180,172)
    ad=S.p.add if not hasattr(S,'ad') else S.ad;S.ad=ad
    S.p.add=lambda n,*a,**k:None if len(a)>5 and a[5]=='blob' and a[6][0]==(50,46,60) else ad(n,*a,**k)
    usa(nh_b);me_u(im,f,S);usa()
    for i,h in enumerate(HT):
        if 0<=f-h<18:corona(im,XS[i],145,17 if i<5 else 34,f-h,AGU,.26,1.5,i,18)
    orilla(im)
# ---- YUZU: dominio de hielo bajo el dragon
def nh_y(im,x,y,j,p=None,s=1,*r):
    if 0<=j<22:impacto(im,x,y,15 if s<2 else 26,j,HIE,sem(x,y))
def yu2_u(im,f,S):
    g=eo(f/12)*(1-cl((f-68)/8))
    if g>.05:dominio(im,112,140,106*g,f,HIE,.16,1,2)
    if 0<=f-60<20:corona(im,112,140,88,f-60,HIE,.18,.55,4,20)
    global slash;sl=slash;slash=lambda im,cx,cy,rx,w,a0,a1,j,p=None,sq=1,*q:tajo(im,('arc',cx,cy,rx,a0,a1,sq),j,14,[HIE[0],HIE[1],HIE[2],(200,242,255),WH],w*1.3,int(cx),.3,1.2,3) if 0<=j<14 else None
    usa(nh_y)
    try:yuz_u(im,f,S)
    finally:slash=sl;usa()
# ---- TRUENOS
def tam2_u(im,f,S):
    B=[]
    def nh(im,x,y,j,p=None,s=1,*r):
        if s<2:B.append((x,y,j))
        elif 0<=j<22:impacto(im,x,y,46,j,VIO,5)
    usa(nh,lambda im,a,b,sd,n=9,p=None,*r:None if n==17 else _zap(im,a,b,sd,n,*([p] if p else []),*r));tam_u(im,f,S);usa()
    for x,y,j in B:
        if 0<=j<15:rayo(im,(112+(x-112)*.22,76+(y-76)*.35),(x,y),j,VIO,8,2.7,sem(x,y))
        if 1<=j<20:impacto(im,x,y-4,11,j-1,VIO,sem(x,y),19)
def tho2_u(im,f,S):
    B=[]
    def nh(im,x,y,j,p=None,s=1,*r):
        if y==44:
            if 0<=j<22:impacto(im,x,y,24,j,RAY,3)
        else:B.append((x,y,j,s))
    usa(nh,lambda im,a,b,*r:None if a[1]==0 else _zap(im,a,b,*r));th_u(im,f,S);usa()
    for x,y,j,s in B:
        if 0<=j<15:rayo(im,(x+(-14 if sem(x,j*0+y)%2 else 12),0),(x,y),j,RAY,9,3.1 if s<1.5 else 4.2,sem(x,y))
        if 1<=j<21:impacto(im,x,y,12 if s<1.5 else 19,j-1,RAY,sem(x,y),20)
CIA=[(20,52,160),(44,140,255),(130,226,255),(246,254,255),(255,230,90),(70,70,110)]
def cen2_u(im,f,S):
    HU=[12,18,24,30,36,42];B=[]
    def nh(im,x,y,j,p=None,s=1,*r):B.append((x,y,j,s))
    usa(nh,lambda im,a,b,*r:None if a[1] in(0,38) else _zap(im,a,b,*r));ce_u(im,f,S);usa()
    for x,y,j,s in B:
        if s<2:
            if 0<=j<15:rayo(im,(112+(x-112)*.75,38),(x,y),j,RAY,11,3.2,sem(x,y))
            if 1<=j<19:impacto(im,x,y-4,11,j-1,RAY,sem(x,y),18)
        else:
            for d in(-1,1):
                if 0<=j-(d>0)<15:rayo(im,(112+d*46,0),(112+d*26,146),j-(d>0),RAY,14,5,31+d)
            if 1<=j<23:impacto(im,112,112,44,j-1,RAY,3)
    for i,h in enumerate(HU):   # corre de lado a lado: cortes de rayo que se cruzan
        j=f-h
        if 0<=j<15:
            a,b=(((16,70),(208,116)),((210,64),(18,108)),((18,122),(206,78)),((206,128),(22,66)),((14,92),(212,98)),((212,74),(16,126)))[i]
            tcorte(im,a,b,j,15,CIA[:4]+[WH],20,i+3)
            if 1<=j<8:arco(im,(a[0]*.86+b[0]*.14,a[1]*.86+b[1]*.14),(a[0]*.14+b[0]*.86,a[1]*.14+b[1]*.86),j-1,[CIA[1],CIA[4],CIA[4],WH,CIA[4],CIA[5]],8,1.8,i,7)
def nh_r(p,k=1):   # golpe electrico: impacto + rayitos sueltos
    def h(im,x,y,j,q=None,s=1,sq=1,*r):
        if sq<.5:
            if 0<=j<9:m=ring(x,y,10+5*j,max(1,3.4-.4*j),sq);im[grow(m)]=p[1];im[m]=p[2]
            return
        if 0<=j<20:impacto(im,x,y,10*s*k,j,p,sem(x,y),20)
        if 1<=j<12:chispazo(im,x,y,j-1,p,17*s*k,sem(x,y)+1,5)
    return h
def con(fn,h,q=None):
    def g(im,f,S):usa(h,q);fn(im,f,S);usa()
    return g
def fin(p):
    def e_(im,e,S,cx,cy):
        x=cx-6
        if e>=1:impacto(im,x,cy,15,e-1,p,3,11);chispazo(im,x,cy,e-1,p,19,4,6)
    return e_
def tama_as():proj('tama',tam_h,tam_t,fin(VIO));make('tama','s',144,144,24,con(tam_s,nh_r(VIO)),4)
def thor_as():proj('thordis',th_h,th_t,fin(RAY));make('thordis','s',144,144,38,con(th_s,nh_r(RAY)),5)
def cent_as():make('centella','a',128,104,34,con(ce_a,nh_r(RAY,.8)),6);make('centella','s',144,144,20,con(ce_s,nh_r(RAY)),5)
# ---- ZENOBIA: la jueza del Olimpo, trueno blanco dorado con celeste
ZEU=[(150,84,10),(238,168,30),(255,240,150),WH,(96,214,255),(90,90,120)]
def zen_h(im,f,S,cx,cy):   # jabalina de rayo
    v=f//2;a=(cx-46,cy+2);b=(cx+10,cy);M=tinta(trazo(a,b,8,v*5+2,15),3.4,.5);pinta(im,M,WH,ZEU[1])
    M=tinta(trazo((cx-40,cy-3),(cx+4,cy),11,v*5+3,12),1.8,.3);pinta(im,M,ZEU[2],ZEU[1]);m=pm([(cx+15,cy),(cx-3,cy-6),(cx+2,cy),(cx-3,cy+6)]);pinta(im,m,WH,ZEU[1])
    zap(im,(cx-6,cy-3),(cx-20,cy-19),v*3+1,5,ZEU);zap(im,(cx-12,cy+3),(cx-28,cy+18),v*3+2,5,ZEU)
def zen_t(im,f,S,cx,cy):
    for y in(-7,6):zap(im,(cx-44,cy+y*.4),(cx-78,cy+y*1.7),f//2*3+y,7,ZEU)
def zen_s(im,f,S):   # el mazo cae y truena el cielo
    global beam;bb=beam;beam=lambda *a,**k:None;usa(nh_r(ZEU,1.05))
    try:ze_s(im,f,S)
    finally:beam=bb;usa()
    if 0<=f-13<16:rayo(im,(86,0),(78,122),f-13,ZEU,12,5,4)
    if 2<f<13:chispazo(im,44+58*sin(-.62),104-58*cos(-.62),(f-3)%8,ZEU,13,f//8+3,4)
def zen_u(im,f,S):
    global beam;bb=beam;beam=lambda *a,**k:None;B=[]
    usa(lambda im,x,y,j,p=None,s=1,*r:B.append((x,y,j,s)),lambda im,a,b,*r:None if a[1]==0 else _zap(im,a,b,*r))
    try:ze_u(im,f,S)
    finally:beam=bb;usa()
    if 14<f<66:chispazo(im,112,30,f%11,ZEU,15,f//11+2,5)
    for x,y,j,s in B:
        j=j+1   # el hilo sale un cuadro antes y el cuerpo cae justo con el dano
        if s<2:
            if 0<=j<16:rayo(im,(x+(14 if x<112 else -14),0),(x,y),j,ZEU,13,4.3,int(x))
            if 1<=j<20:impacto(im,x,y-5,13,j-1,ZEU,sem(x,y),19)
        else:
            if 1<=j<21:corona(im,x,y+2,62,j-1,ZEU,.22,.8,5,20)
            for d in(-1,1):
                if 0<=j-1<16:rayo(im,(x+d*62,0),(x+d*48,y),j-1,ZEU,11,3.2,21+d)
            if 0<=j<16:rayo(im,(x+6,0),(x,y),j,ZEU,16,7.5,9)
            if 1<=j<23:impacto(im,x,y-22,36,j-1,ZEU,4)
def zen_as():proj('zenobia',zen_h,zen_t,fin(ZEU));make('zenobia','s',144,144,36,zen_s,5)
def ala(p):return lambda im,f,S:alas(im,100,92,66,f,p,74)
A=dict(solenne=lambda:make('solenne','u',224,212,82,sol_u),chispa=lambda:make('chispa','u',224,160,82,chi_u),marea=lambda:make('marea','u',224,160,84,mar2_u),yuzu=lambda:make('yuzu','u',224,160,80,yu2_u),
 tama=lambda:make('tama','u',224,160,78,tam2_u,4),thordis=lambda:make('thordis','u',224,160,72,tho2_u,5),centella=lambda:make('centella','u',224,160,78,cen2_u,4),
 zenobia=lambda:make('zenobia','u',224,160,80,zen_u,5),
 alas_solenne=lambda:make('alas','solenne',200,150,74,ala(SOL),2),alas_astra=lambda:make('alas','astra',200,150,74,ala(AUR),2))
A[id]();dict(tama=tama_as,thordis=thor_as,centella=cent_as,zenobia=zen_as).get(id,lambda:0)()
