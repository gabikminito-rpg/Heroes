"""mete claude.js y temporada.js en index.html y copia el arte de Claude con su huella en el nombre (asi el celular nunca usa una imagen vieja).
   python3 claude_pon.py   (usa game/cl_*.webp si existen y skins_kit/lr/clips/o/x.json si existe)"""
import json,re,os,glob,hashlib
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';J=R+'fx_kit/claude.js'
hu=lambda b:hashlib.sha1(b).hexdigest()[:6]
def pon(base,b):
    n=f'a/{base}_{hu(b)}.webp'
    for v in glob.glob(R+f'a/{base}_*.webp'):
        if R+n!=v and re.fullmatch(re.escape(base)+r'_[0-9a-f]{6}\.webp',os.path.basename(v)):os.remove(v)
    open(R+n,'wb').write(b);return n
c=open(J,encoding='utf8').read();h=open(R+'index.html',encoding='utf8').read()
L=sorted(glob.glob(R+'fx_kit/game/cl_*.webp'))
if L:
    from claude_fx import TAM,E
    V={}
    for f in L:
        k=os.path.basename(f)[3:-5];w,H,n=TAM[k];w,H=int(w*E),int(H*E);V[k]=[pon('cl_'+k,open(f,'rb').read()),w,H,n,Image.open(f).width//w]
    c=re.sub(r'/\*laminas\*/.*?/\*fin\*/',lambda m:'/*laminas*/'+json.dumps(V,separators=(',',':'))+'/*fin*/',c,flags=re.S);open(J,'w',encoding='utf8').write(c)
n=R+'fx_kit/claude_navi.json'
if os.path.exists(n):
    q=json.dumps(json.load(open(n)),separators=(',',':'),ensure_ascii=False);c=re.sub(r'/\*navi\*/.*?/\*fin\*/',lambda m:'/*navi*/'+q+'/*fin*/',c,flags=re.S);open(J,'w',encoding='utf8').write(c)
x=R+'skins_kit/lr/clips/o/x.json'
if os.path.exists(x):
    X=json.load(open(x))
    for k,q in X.items():
        f=R+f'a/nl_claude_{k}.webp'
        if os.path.exists(f):q['src']=pon('nl_claude_'+k,open(f,'rb').read());os.remove(f)
    json.dump(X,open(x,'w'));i=h.index('"claude":{"bxI":1');i=h.index(',"x":{',i)+5;_,e=json.JSONDecoder().raw_decode(h[i:]);h=h[:i]+json.dumps(X,separators=(',',':'))+h[i+e:]
t=open(R+'fx_kit/temporada.js',encoding='utf8').read().strip();a,b,z='/* ===== CLAUDE, heroe de temporada','/* fin claude.js */','/* fin temporada.js */';h=h[:h.index(a)]+c.rstrip()+'\n'+b+'\n'+t+h[h.index(z)+len(z):]
open(R+'index.html','w',encoding='utf8').write(h);print('listo')
