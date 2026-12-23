# hojas completas en memoria: cuadro nativo por heroina/hoja, incluye B (pose de ulti) 
import sys;sys.path.insert(0,'/home/claude/w')
from lib import *
import re
_t=None
def ult():
    global _t
    if _t is None:
        t=open(B+'index.html',encoding='utf8').read();m=re.search(r'const ULT=(\{.*?\});?\n',t);_t=json.loads(m.group(1));m=re.search(r'Object\.assign\(ULT,(\{.*?\})\);',t);_t.update(json.loads(m.group(1)))
    return _t
CB=['rider','atena','lubu','kagura','thordis','zenobia','cipria','apolonia','adama','susanoa','sora','rin','mary']
def meta(i,k):   # archivo,w,h,n,cols,ax,ay
    a=A[i]
    if k=='B':
        if i not in CB:return None
        u=ult()[i];return u['B'],u['bw'],u['bh'],u['n'],u['cB'],u['bax'],u['bay']
    p={'I':('fw','fh','ni','ax','ay'),'A':('fw','fh','na','ax','ay'),'S':('sfw','sfh','ns','sax','say'),'U':('ufw','ufh','nu','uax','uay')}[k]
    if not a.get(k) or not a.get(p[2]):return None
    im=Image.open(B+a[k]);return a[k],a[p[0]],a[p[1]],a[p[2]],im.width//a[p[0]],a[p[3]],a[p[4]]
_h={}
def hoja(i,k):
    if (i,k) not in _h:
        f,w,h,n,c,ax,ay=meta(i,k);im=np.array(Image.open(B+f).convert('RGBA'));_h[i,k]=[im[j//c*h:j//c*h+h,j%c*w:j%c*w+w] for j in range(n)]
    return _h[i,k]
KS=lambda i:[k for k in 'IASUB' if meta(i,k)]
if __name__=='__main__':
    for i in IDS:print(i,{k:meta(i,k)[1:4] for k in KS(i)})
