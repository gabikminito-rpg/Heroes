"""tira.py id[,id] [todo] : muestra de unos 50 cuadros por heroina (o todos) en fotos/t_<id>.png"""
import sys
from v2 import *
import motor3,os
from cla import sob
from concurrent.futures import ProcessPoolExecutor
def uno(q):
    i,k,j,orig=q
    try:s=(motor3 if os.environ.get("M3","1")=="1" else motor2).viste(i,k,j)
    except Exception as e:
        import traceback;return q,None,traceback.format_exc()[-600:]
    o=np.pad(hoja(i,k)[j],((G,G),(G,G),(0,0)));m=(s[...,3]>40);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0]
    if not len(ys):return q,np.zeros((40,60,3),np.uint8),None
    f=P[i][k][j];R=D[i];cx=int(G+R['o'][0]+f[0]+R['op'][0]*R['u'][0]);cy=int(G+R['o'][1]+f[1])
    x0,x1=max(xs[0],cx-ANC),min(xs[-1]+1,cx+ANC);y0,y1=max(ys[0],cy-75),min(ys[-1]+1,cy+215);b=np.s_[y0:y1,x0:x1];a=sob(s)[b]
    if orig:a=np.hstack([sob(o)[b],a])
    return q,a,None
ANC=int(__import__("os").environ.get("ANC","130"))
def tira(i,sel,out,z=1,ancho=2000,orig=0,ex=None):
    L=[(i,k,j,orig) for k,j in sel];R=list((ex or __builtins__).map(uno,L) if ex else map(uno,L));x=y=h=0;F=[];fila=[]
    for q,a,e in R:
        if a is None:print(q,e);continue
        w=a.shape[1]*z+6
        if x+w>ancho:y+=h+6;x=h=0
        F.append((x,y,a,q));x+=w;h=max(h,a.shape[0]*z)
    o=Image.new('RGB',(ancho,y+h),(20,20,20));d=ImageDraw.Draw(o)
    for x,y,a,q in F:o.paste(Image.fromarray(a).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y));d.text((x+2,y+1),'%s%d'%q[1:3],fill=(255,255,0))
    o.save(out);print(out,o.size)
def mues(i,N=dict(I=5,A=12,S=13,U=14,B=12)):
    s=[]
    for k in KS(i):
        n=meta(i,k)[3];m=min(n,N[k]);s+=[(k,int(round(q*(n-1)/max(1,m-1)))) for q in range(m)]
    return s
if __name__=='__main__':
    import os;os.makedirs(FOTOS,exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        for i in sys.argv[1].split(','):tira(i,[(k,j) for k in KS(i) for j in range(meta(i,k)[3])] if 'todo' in sys.argv[2:] else mues(i),f'{FOTOS}t_{i}.png',ex=ex)
