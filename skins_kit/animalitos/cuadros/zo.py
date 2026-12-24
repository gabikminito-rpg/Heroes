"""hojas de la skin que hoy estan en el juego (el 'antes')"""
import numpy as np
from hojas_c import *
MED=json.load(open(AQ+'../juego/medidas.json'))
_s={}
def skin(i,k):
    if (i,k) not in _s:
        q=MED[i][k];im=np.array(Image.open(RAIZ+'a/'+q['f']).convert('RGBA'));w,h,c=q['w'],q['h'],q['c'];_s[i,k]=([im[j//c*h:j//c*h+h,j%c*w:j%c*w+w] for j in range(q['n'])],q)
    return _s[i,k]
