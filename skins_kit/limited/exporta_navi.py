"""python3 exporta_navi.py astra -> a/nv_astra_{i,a,s,u,p}.webp e imprime los datos para SKINA"""
import sys,os,json,re,importlib
import navi
from vt import *
from concurrent.futures import ProcessPoolExecutor
D_=os.environ.get('SAL_A','/home/claude/heroes/a/')
C=dict(astra=dict(I=(40,40),A=(65,33),S=(66,33),U=(72,24)),brisa=dict(I=(40,40),A=(60,20),S=(66,22),U=(72,18)),garra=dict(I=(20,20),A=(54,27),S=(54,27),U=(69,23)),ovillo=dict(I=(36,36),A=(60,30),S=(66,33),U=(72,24)),brigid=dict(I=(31,31),A=(60,30),S=(72,36),U=(72,24)),lana=dict(I=(31,31),A=(68,17),S=(66,22),U=(72,24)),mary=dict(I=(36,36),A=(24,24),S=(36,6)))
RET=dict(astra=(117,-26,150),brisa=(84,-18,150),garra=(228,-20,154),ovillo=(112,-32,150),brigid=(81,-60,168),lana=(92,-30,160),mary=(82,-20,156))
def u(t):id,k,j=t;return k,j,getattr(navi,'mary_s' if (id,k)==('mary','S') else id)(k,j)
def base(id):   # (dx,dy) del cuadro 0 de reposo
    if id=='mary':return 0,30
    if id=='lana':navi.lana('I',0);P=navi._LP['i'];return P['hx'][0]+44,P['hy'][0]+34
    M=importlib.import_module(dict(astra='astra2',brisa='brisa2',garra='garra2',ovillo='ovillo2',brigid='brigid2')[id]);getattr(navi,id)('I',0);f=M.abre('I',0);return f.dx,f.dy
if __name__=='__main__':
    for id in sys.argv[1].split(','):
        with ProcessPoolExecutor(2) as ex:R=list(ex.map(u,[(id,k,j) for k,(n,c) in C[id].items() for j in range(n)],chunksize=6))
        A={}
        for k,(n,c) in C[id].items():
            F=[Image.fromarray(q[2]) for q in R if q[0]==k];w,h=F[0].size;S=Image.new('RGBA',(w*c,h*-(-n//c)))
            for j,f in enumerate(F):S.paste(f,(j%c*w,j//c*h))
            nm=f"nv_{id}_{'sk' if (id,k)==('mary','S') else k.lower()}.webp";S.save(D_+nm,quality=88,method=5,alpha_quality=100);A[k]=(w,h,c);print(id,k,(w,h),n,S.size,os.path.getsize(D_+nm)//1024,'KB')
        dx,dy=base(id);cx,ty,sz=RET[id];x0=int(round(cx+dx-sz/2));y0=int(round(ty+dy));P_=Image.new('RGBA',(sz,sz));P_.paste(Image.fromarray(next(q[2] for q in R if q[0]=='I' and q[1]==0)),(-x0,-y0));P_.save(D_+f'nv_{id}_p.webp',lossless=True);json.dump(A,open(f'/tmp/sk/nv_{id}.json','w'))
