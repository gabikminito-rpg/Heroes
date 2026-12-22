import json,subprocess
P='../../index.html'
s=subprocess.run(['git','-C','../..','show','2c9be52:index.html'],capture_output=True,text=True).stdout
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
js=lambda o:json.dumps(o,separators=(',',':'),ensure_ascii=False)
from exporta40 import NJ
E=json.load(open('enem.json'));J=json.load(open('jefes.json'));G=json.load(open('bgn.json'))
CAP="La Playa|Barco Pirata|Isla del Tesoro|La Granja|El Campamento|Rancho en Llamas|La Feria|Casa Embrujada|Feria del Terror|El Museo|El Cine|Museo del Cine|Montaña Nevada|La Mina|Mina Helada|El Laboratorio|Estación Espacial|Laboratorio Orbital|El Castillo|Torre del Reloj".split('|')
K={21:'cubeta coco sombrilla flotador',22:'canon timon barril ancla',24:'calabaza regadera maiz heno',25:'carpa farol bombon hacha',27:'palomitas algodon caballito pinata',28:'lapida caldero escoba candelabro',30:'jarron sarcofago cuadro yelmo',31:'claqueta camara refresco rollo',33:'trineo iglu pino miton',34:'vagoneta dinamita pico cristal',36:'matraz microscopio iman pila',37:'cohete satelite casco ovni',39:'escudo antorcha ballesta mazo',40:'despertador arenero cucu engranaje'}
K={c:v.split() for c,v in K.items()}
ME={21:('coco','cubeta'),22:('barril','canon'),24:('calabaza','maiz'),25:('carpa','farol'),27:('caballito','pinata'),28:('caldero','lapida'),30:('sarcofago','yelmo'),31:('claqueta','camara'),33:('iglu','pino'),34:('vagoneta','dinamita'),36:('matraz','pila'),37:('casco','ovni'),39:('escudo','mazo'),40:('despertador','cucu')}
D={}
for c in range(21,41):
    if c in K:D[c]=dict(k=K[c],m=ME[c][0],e=ME[c][1])
    else:a,b=K[c-2],K[c-1];D[c]=dict(k=[x for p in zip(a,b) for x in p],m=ME[c-1 if c//3%2 else c-2][0])
for c in D:
    for n in D[c]['k']:assert n in E['M'],n
# nombre corto, titulo, frase, ulti, colores del titulo [claro, medio, oscuro, linea]
Q=lambda *a:list(a)
AR=Q('#fff0b8','#e8a83a','#8a5418','#ffcf6a');AG=Q('#c8f4ff','#2f9be0','#123f7a','#6fd0ff');DO=Q('#fff3b0','#f0a818','#7a4a08','#ffd23f');RJ=Q('#ff9a7a','#e0301c','#7a0c0c','#ff5a3c');FU=Q('#ffe27a','#ff7a1c','#a02408','#ff9a3d');RS=Q('#ffd6ec','#f04a94','#7a1450','#ff8ac4');MO=Q('#ecc8ff','#9a4ae0','#3c1470','#c98aff');HU=Q('#fff8e0','#d8b87a','#6a4a2c','#f0dca8');PL=Q('#ffffff','#f0c84a','#7a5a10','#ffe48a');HI=Q('#f4fdff','#5ab8f0','#1c4a90','#a8e4ff');VE=Q('#e4ffb0','#5ad04a','#145a2c','#a4f07a')
T={21:('El Rey de Arena','LA MAREA NO LO TUMBA','¡CASTILLO ENTERRADO!',AR),22:('El Galeón Maldito','NADIE BAJA DE ESTE BARCO','¡FUEGO A DISCRECIÓN!',AG),23:('La Isla Viva','LA X MARCA TU TUMBA','¡LLUVIA DE ORO!',DO),24:('El Tractor Toro','ARA, COSECHA Y APLASTA','¡COSECHA TOTAL!',RJ),25:('La Gran Fogata','LA NOCHE ES SUYA','¡INCENDIO FORESTAL!',FU),26:('El Espantacuervos','SU SOMBRERO ARDE, TÚ TAMBIÉN','¡FUEGO EN EL MAIZAL!',FU),27:('El Carrusel','LA VUELTA NUNCA TERMINA','¡ESTAMPIDA!',RS),28:('El Conde Ataúd','DESPERTÓ DE MAL HUMOR','¡MEDIANOCHE!',MO),29:('La Caja Sorpresa','NO LE DES CUERDA','¡SORPRESA!',RS),30:('Rex Fósil','65 MILLONES DE AÑOS CON HAMBRE','¡EXTINCIÓN!',HU),31:('El Proyector','LA ÚLTIMA FUNCIÓN','¡LUZ, CÁMARA, DOLOR!',PL),32:('Tirano de Película','UN CLÁSICO QUE MUERDE','¡ESCENA FINAL!',PL),33:('El Gran Nevado','FRÍO POR FUERA Y POR DENTRO','¡AVALANCHA!',HI),34:('La Perforadora','LLEGÓ DESDE EL FONDO','¡DERRUMBE!',DO),35:('Titán de Hielo','CONGELADO HACE MIL AÑOS','¡BOSQUE DE HIELO!',HI),36:('El Experimento','SALIÓ MAL A PROPÓSITO','¡REACCIÓN EN CADENA!',VE),37:('Comandante Cohete','TU PLANETA LE QUEDA CHICO','¡CUENTA REGRESIVA!',RJ),38:('La Nodriza','VINO POR MÁS MUESTRAS','¡ABDUCCIÓN!',VE),39:('El Trono Maldito','NADIE SE SIENTA EN ÉL','¡POR ORDEN REAL!',DO),40:('El Señor del Tiempo','SE TE ACABÓ EL TIEMPO','¡LA ÚLTIMA HORA!',DO)}
L=[]
for c in range(21,41):
    j=J[f'j{c}'];g=j['g'];[z.__setitem__('k',1.3333) for z in j['M'].values()];n=NJ[f'j{c}'];nm,sub,ul,col=T[c];mix=c not in K;fin=c==40;h2=20 if g['hit'][1]==20 else 28;cin=g['cin']+.2
    X=dict(hp=1.6 if fin else 1.4 if mix else 1.3,dmg=1.35 if fin else 1.25 if mix else 1.2,res=1,t=120,dd=1.6,cin=round(cin,2),tt=round(g['tt']*cin,2),dur={'in':round(cin+1.7,2),'a1':2.4,'a2':2.8,'ult':3.6},hit={'a1':round(16/36,3),'a2':round(h2/46,3),'ult':round((g['hit'][2]+2)/60,3)},mul={'a1':1.3,'a2':1.5,'ult':2.8 if fin else 2.6})
    L.append(f"{n}:"+js(dict(p=n,px=1,fo=30,sh=30,lb=46,ifps=15,zm=g['zm'],zy=-48,M=j['M'],X=X,name=nm.upper(),tl=dict(cap=str(c),sub=sub,ult=ul,c=col))))
ST={c*10:NJ[f'j{c}'] for c in range(21,41)};EL={}
for c in range(23,39,3):EL[(c-1)*10+8]=NJ[f'j{c-2}'];EL[(c-1)*10+9]=NJ[f'j{c-1}']
MT={21:[255,250,240,.16],23:[255,250,240,.16],24:[250,252,244,.14],30:[250,246,240,.16],33:[240,246,255,.16],35:[238,246,255,.14],37:[244,246,255,.12]}
for i,o in enumerate(G):o['mt']=MT.get(i+21,[255,255,255,0])
R=[]
for i,o in enumerate(G):R.append([CAP[i],o['c1'],o['c2'],o['gr'],'#%02x%02x%02x'%tuple(int(int(o['gr'][k:k+2],16)*.55) for k in(1,3,5))])
# --- cambios
a=s.index("const regName=i=>");s=s[:a]+"/* capítulos 21 a 40 (generador en enemigos_kit/cap21_40/) */\nREG.push(..."+js(R)+");\n"+s[a:]
a=s.index("const bossName=()=>");s=s[:a]+"BOSSN.push(..."+js([T[c][0] for c in range(21,41)])+");\n"+s[a:]
r("const MAPN=20;","const MAPN=40;")
r("const u=['K','M','B','T','aa','ab','ac'];","const u=['K','M','B','T','aa','ab','ac','ad','ae','af','ag'];")
a=s.index("let DGK='',DGM,DGX;")
s=s[:a]+"/* jefes de los capítulos 21 a 40: entrada propia, dos ataques y ulti; tl.c = colores de su título */\nObject.assign(DGS,{\n"+",\n".join(L)+"});\nObject.assign(DGST,"+js(ST)+");Object.assign(DGEL,"+js(EL)+");\n"+s[a:] if s.index("DGS.b_jefe=")<a else None
a=s.index("const chD=c=>")
s=s[:a]+"/* capítulos 21 a 40: 56 enemigos dibujados por código */\nconst C40M="+js(E['M'])+",C40B="+js(E['B'])+";Object.assign(SLM,C40M);Object.assign(SLB,C40B);\nObject.assign(CHD,"+js(D)+");\n"+s[a:]
a=s.index("const bgCh=i=>BGN[")
s=s[:a]+"BGN.push(..."+js(G)+".map(o=>{const f=new Image();f.src=o.f;return{s:f,g:f,f,c1:o.c1,c2:o.c2,gr:o.gr,fog:o.fog,px:1,mt:o.mt[3]?o.mt:0}}));\n"+s[a:]
# titulo con color propio (los del 1 al 20 quedan igual)
i=s.index("function rcTitle(){");e=s.index("ctx.restore()}",i);t=s[i:e]
def q(a,b):
    global t
    assert t.count(a)>=1,a;t=t.replace(a,b)
q("N=G.name,t=DCT.t","N=G.name,CC=L.c||['#ff6a5a','#e00000','#7a0000','#ff2a2a'],t=DCT.t");q("ctx.strokeStyle='#ff2a2a'","ctx.strokeStyle=CC[3]");q("ctx.fillStyle='#ff8a8a'","ctx.fillStyle=L.c?CC[0]:'#ff8a8a'");q("ctx.shadowColor='#ff0000'","ctx.shadowColor=L.c?CC[3]:'#ff0000'");q("addColorStop(0,'#ff6a5a')","addColorStop(0,CC[0])");q("addColorStop(.55,'#e00000')","addColorStop(.55,CC[1])");q("addColorStop(1,'#7a0000')","addColorStop(1,CC[2])");q("ctx.fillStyle='#ff3b3b'","ctx.fillStyle=L.c?CC[3]:'#ff3b3b'")
s=s[:i]+t+s[e:]
r("for(const e of foes){const q=a>0&&!e.dg;","for(const e of regIdx()>19?[...foes].sort((m,n)=>m.y-n.y):foes){const q=a>0&&!e.dg;")   # del 21 en adelante el jefe se dibuja delante de la fila de arriba
open(P,'w').write(s);print('ok',len(s))
