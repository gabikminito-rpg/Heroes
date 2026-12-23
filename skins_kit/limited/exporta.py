"""python3 exporta.py garra magma 27,27,23 -> ../../a/gr_magma_i|a|s|u|p.webp"""
import sys,os,importlib
from vt import *
from concurrent.futures import ProcessPoolExecutor
SK_=dict(brigid=dict(mod='brigid2',pre='bg_rosa',col=dict(I=31,A=30,S=36,U=24),ret=(38,2,178,142)),ovillo=dict(mod='ovillo2',pre='ov_truco',col=dict(I=36,A=30,S=33,U=24),ret=(56,8,188,140)),astra=dict(mod='astra2',pre='as_sol',col=dict(I=40,A=33,S=33,U=24),ret=(46,4,186,144)),brisa=dict(mod='brisa2',pre='br_cielo',col=dict(I=40,A=20,S=22,U=18),ret=(44,14,174,144)),garra=dict(mod='garra2',pre='gr_magma',col=dict(I=20,A=27,S=27,U=23),ret=(160,4,296,140)))
def uno(t):
    id,k,j=t;return k,j,importlib.import_module(SK_[id]['mod']).viste(k,j)
if __name__=='__main__':
    id=sys.argv[1];c=SK_[id];m=importlib.import_module(c['mod']);D_=os.environ.get('SAL_A','/home/claude/heroes/a/')
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(uno,[(id,k,j) for k in 'IASU' for j in range(m.NF[k])],chunksize=9))
    import pickle;pickle.dump(R,open(f'/tmp/sk/F_{id}.pkl','wb'))
    for k in 'IASU':
        F=[Image.fromarray(q[2]) for q in R if q[0]==k];w,h=F[0].size;n=c['col'][k];S=Image.new('RGBA',(w*n,h*-(-len(F)//n)))
        for j,f in enumerate(F):S.paste(f,(j%n*w,j//n*h))
        p=D_+f"{c['pre']}_{k.lower()}.webp";S.save(p,quality=88,method=5,alpha_quality=100);print(k,(w,h),len(F),S.size,os.path.getsize(p)//1024,'KB | original',os.path.getsize('/home/claude/heroes/'+ART[id][k])//1024)
        if k=='I':F[0].crop(c['ret']).save(D_+c['pre']+'_p.webp',lossless=True)
