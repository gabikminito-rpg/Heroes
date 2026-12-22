"""exporta enemigos y jefes de los capitulos 41 a 60 a ../../a/"""
import sys,json,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
SAL=os.environ.get('SAL','../../a/');Z=4
NJ=dict(j41='b_abisal',j42='b_volcan',j43='b_kraken',j44='b_locomotora',j45='b_esfinge',j46='b_escorpion',j47='b_cascanueces',j48='b_arcade',j49='b_megarobot',j50='b_pastor',j51='b_catrina',j52='b_taquero',j53='b_piano',j54='b_pastel',j55='b_dj',j56='b_mecha',j57='b_shogun',j58='b_dragon',j59='b_tormenta',j60='b_devorador')
def caja(F,W,H):
    B=[b for b in(q.getbbox() for q in F) if b];return max(0,min(b[0] for b in B)-1),max(0,min(b[1] for b in B)-1),min(W,max(b[2] for b in B)+1),min(H,max(b[3] for b in B)+1)
def hoja(F,c):
    x0,y0,x1,y1=c;w,h=x1-x0,y1-y0;S=Image.new('RGBA',(w*6,h*-(-len(F)//6)));[S.paste(q.crop(c),(i%6*w,i//6*h)) for i,q in enumerate(F)];return S,w,h
def enem(n):
    import e50,motor as M;G=M.E_[n];out={'imp':G['imp']};tot=0
    for m in'iwa':
        F=[M.cuadro(n,m,f) for f in range(36)];c=caja(F,M.W,M.H);S,w,h=hoja(F,c);S=S.resize((S.width*Z,S.height*Z),0);p=f'{SAL}sl_{n}_{m}.webp';S.save(p,lossless=True,method=6);tot+=os.path.getsize(p);out[m]=dict(fw=w*Z,fh=h*Z,cols=6,n=36,ax=(M.CX-c[0])*Z,fy=(M.GY+1-c[1])*Z,k=.4167)
        if m=='i':b=F[0].getbbox();k=Z*.4167;box=[round((M.CX-b[0])*k),round((b[2]-M.CX)*k),round((M.GY+1-b[1])*k)]
    return n,out,box,tot
def jef(a):
    n,m=a;import ent,motorj as M;F=[M.cuadro(n,m,f) for f in range(M.NF[m])];c=caja(F,M.W,M.H);S,w,h=hoja(F,c);p=f'{SAL}{NJ[n]}_{m}.webp';S.save(p,lossless=True,method=6);G=M.J_[n]
    return n,m,dict(fw=w,fh=h,cols=6,n=len(F),ax=M.CX-c[0],fy=M.GY+1-c[1],k=1.5),os.path.getsize(p),S.size,dict(tt=G['tt'],cin=G['cin'],zm=G['zm'],hit=G['hit'],col=G['col'])
if __name__=='__main__':
    import e50,motor;que=sys.argv[1] if len(sys.argv)>1 else 'todo'
    with ProcessPoolExecutor(2) as ex:
        if que in('todo','enem'):R=list(ex.map(enem,list(motor.E_)));json.dump({'M':{n:o for n,o,b,t in R},'B':{n:b for n,o,b,t in R}},open('enem.json','w'),separators=(',',':'));print(len(R),'enemigos',sum(r[3] for r in R)//1024,'KB')
        if que in('todo','jefes'):
            R=list(ex.map(jef,[(n,m) for n in NJ for m in('in','idle','a1','a2','ult')]));J={}
            for n,m,d,t,z,g in R:J.setdefault(n,{'g':g,'M':{}})['M'][m]=d
            json.dump(J,open('jefes.json','w'),separators=(',',':'));print(len(J),'jefes',sum(r[3] for r in R)//1024,'KB',max(r[4] for r in R),max(r[4][1] for r in R));print({NJ[n]:(d['M']['idle']['fw'],d['M']['idle']['fh']) for n,d in J.items()})
