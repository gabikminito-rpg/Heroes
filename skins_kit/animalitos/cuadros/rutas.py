"""rutas del kit: todo sale de la carpeta donde esta este archivo, no de una computadora en especial"""
import os,pickle,lzma
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
RAIZ=os.environ.get('RAIZ',os.path.abspath(AQ+'../../..')+'/')      # carpeta del juego (index.html y a/)
DATOS=AQ+'datos/'
SAL=os.environ.get('SAL',AQ+'sal_limpio/')                          # hojas rehechas; no se suben solas al juego
FOTOS=os.environ.get('FOTOS',AQ+'fotos/')                           # fotos de revision
def carga(n):
    if os.path.exists(DATOS+n):return pickle.load(open(DATOS+n,'rb'))
    return pickle.loads(lzma.open(DATOS+n+'.xz').read())
