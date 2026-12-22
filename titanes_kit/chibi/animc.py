# movimientos del titan chibi (sobre los mismos de an_*.py)
import sys,importlib; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
def anims(h):
    A=dict(importlib.import_module('an_'+h).ANIM)
    if h=='rider':
        u=A['ult'][0]; A['ult']=(lambda i:{**u(i),'rueda':0},60)
    if h=='centella':
        u=A['ult'][0]; e=A['ent'][0]
        def ul(i): q=u(i); q.pop('extra',None); q.update(carga=i if 13<=i<33 else 0); return q
        def en(i):
            q=e(i)
            if q.get('extra'):
                j=(i%3)*6; w=16-abs(i-29)*2; q['extra']=[([(84+j,-168),(66-j,-128),(100+j,-96),(70-j,-58),(96+j,-22),(68,16),(92-j,54),(80,150)],w),([(98,-92),(124+j,-52),(108,-14),(134-j,36),(120,96)],6),([(70,-54),(42-j,-10),(58,34),(26+j,82),(40,150)],6)]
            return q
        A['ult']=(ul,64); A['ent']=(en,72)
    if h=='mary':
        c=A['cubi'][0]; A['sin']=(lambda i:{**c(i),'cap':0,**{'e%d'%k:0 for k in range(6)}},36); A.pop('cubi')
    return A
