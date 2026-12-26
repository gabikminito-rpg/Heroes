"""comun: hojas originales, medidas y cara de reposo de cada heroina (skins de gorrito)"""
import json,os,sys,pickle,math
import numpy as np,cv2
from PIL import Image,ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__))+'/';RAIZ=os.path.abspath(AQ+'../..')+'/';DAT=AQ+'datos/';SAL=AQ+'sal/';FOT=AQ+'fotos/'
A=json.load(open(DAT+'art.json'));XT={'claude':'egvb'}   # laminas extra (entrada, recarga, canon)
MOI='claude dakota solenne aramis lupa hoplita cosmo morgana melodia ancla bigotes estoque aurelia roxy lumina cronia tomo vesper dojo cromo arcana flecha reloja coral circa brasa chispa'.split()
kas=lambda i:KS+XT.get(i,'')
FR='merengue hogaza moka miel zumbi carmin mei sakura hiedra flora girasol ola chilena confeti disco tala anzuelo faro paleta curita mariposa clic aguja pixie patina nova estela'.split()
OJ={k:v[0] for k,v in json.load(open(DAT+'ojos_auto.json')).items()}
OJ.update(sakura=[46,65],lupa=[69,66],hoplita=[91,76],melodia=[95,122],chilena=[85,66],tala=[101,66],bigotes=[62,67],cronia=[95,66],dojo=[74,67],brasa=[72,66],curita=[102,67],chispa=[70,66])
KS='IASU'
def meta(i,k):   # archivo,w,h,n,cols,ax,ay
    a=A[i]
    if k.islower():q=a['x'][k];return q['src'],q['fw'],q['fh'],q['n'],q['c'],q['ax'],q['ay']
    p={'I':('fw','fh','ni','ax','ay'),'A':('fw','fh','na','ax','ay'),'S':('sfw','sfh','ns','sax','say'),'U':('ufw','ufh','nu','uax','uay')}[k];w,h,n=a[p[0]],a[p[1]],a[p[2]];c={'I':n,'A':a.get('cA',n),'S':a.get('cS',n),'U':a.get('cU',n)}[k];return a[k],w,h,n,c,a[p[3]],a[p[4]]
_h={}
def hoja(i,k):
    if (i,k) not in _h:
        _h.clear() if len(_h)>1 else 0
        f,w,h,n,c,ax,ay=meta(i,k);im=np.array(Image.open(RAIZ+f).convert('RGBA'));_h[i,k]=[im[j//c*h:j//c*h+h,j%c*w:j%c*w+w].copy() for j in range(n)]
    return _h[i,k]
_o={}
def ojos(i):   # centro de los ojos en el cuadro 0 de reposo, en px del cuadro
    if i not in _o:
        a=hoja(i,'I')[0][...,3]>0;b=Image.fromarray(a).getbbox();_o[i]=(OJ[i][0]+b[0],OJ[i][1]+b[1])
    return _o[i]
