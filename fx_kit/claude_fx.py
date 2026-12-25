"""efectos de Claude (heroe de temporada) con el acabado de la galeria del kit (kit.py / demo.py): formas grandes, color plano y orilla de color.
   python3 claude_fx.py [lamina...]   -> game/cl_<k>.webp y /tmp/cl/fx_<k>.png (muestra). 1 pixel de la lamina = 1 pixel del juego.
   vf vh vr vd vn = balas en vuelo y bala de canon (loop) · f h r d = golpe de cada bala · x = Explosion · g = Tiro de gracia · c = cierre de la Andanada
   u = galeon fantasma (loop) · p = circulo de su entrada · b = fogonazo de la pistola · n = canonazo"""
import os,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
E=1
#        k: ancho, alto, cuadros
TAM=dict(vf=(132,60,12),vh=(132,60,12),vr=(132,60,12),vd=(132,60,12),vn=(132,60,12),f=(210,230,34),h=(210,230,34),r=(200,200,28),d=(210,230,32),x=(300,310,44),g=(300,310,62),c=(300,310,42),u=(340,258,16),p=(220,150,42),b=(84,72,9),n=(110,110,18))
# skin navidena: los mismos tamanos (claude_navi_dib.py)
TAM.update({'N'+k:TAM[k] for k in('vf','vh','vr','vd','vn','f','h','r','d','g','u','p','n')})
def todas(L):
    aqui=os.path.dirname(os.path.abspath(__file__));os.makedirs(aqui+'/game',exist_ok=True);os.makedirs('/tmp/cl',exist_ok=True)
    with ThreadPoolExecutor(2) as ex:list(ex.map(lambda k:subprocess.run([sys.executable,os.path.abspath(__file__),'-1',k],check=True,cwd=aqui,env={**os.environ,'SZ':'%d,%d'%TAM[k][:2]}),L))
if __name__=='__main__' and sys.argv[1:2]!=['-1']:todas(sys.argv[1:] or list(TAM))
elif __name__=='__main__':
    import math,random
    K=sys.argv[2]
    exec(open('kit.py').read());size(*TAM[K][:2])
    exec(open('claude_dib.py').read())
