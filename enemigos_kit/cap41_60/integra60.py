"""arma index.html con los capitulos 41 a 60 (parte de lo ultimo que haya en origin/main)"""
import json,subprocess,os
REP=os.environ.get('REP','../..');BASE=os.environ.get('BASE','9c072d8');P=REP+'/index.html'
s=subprocess.run(['git','-C',REP,'show',BASE+':index.html'],capture_output=True,text=True).stdout
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
js=lambda o:json.dumps(o,separators=(',',':'),ensure_ascii=False)
from exporta60 import NJ
E=json.load(open('enem.json'));J=json.load(open('jefes.json'));G=json.load(open('bgn.json'))
CAP="Fondo del Mar|El Volcán|Volcán Submarino|Viejo Oeste|La Pirámide|Oasis Perdido|La Juguetería|El Arcade|Mundo de Juegos|La Taquería|Día de Muertos|Taquería de Ultratumba|El Concierto|La Dulcería|Festival de Dulce|Ciudad Neón|El Dojo|Neo Dojo|Reino de las Nubes|El Vacío".split('|')
K={41:'ostra escafandra tridente caracola',42:'brasero magma obsidiana meteoro',44:'cactus bota herradura sebusca',45:'escarabajo obelisco canasta ankh',47:'osito trompo robotin cubo',48:'control cartucho ficha palanca',50:'taco salsa limon molcajete',51:'calaverita veladora panmuerto cempa',53:'guitarra bocina tambor microfono',54:'paleta dona chiclera pastelito',56:'dron letrero expendedora motoneta',57:'daruma farolillo katana maneki',59:'nube papalote aerostato campana',60:'ojovacio mascara grimorio esquirla'}
K={c:v.split() for c,v in K.items()}
ME={41:('ostra','escafandra'),42:('magma','brasero'),44:('cactus','bota'),45:('escarabajo','obelisco'),47:('osito','robotin'),48:('cartucho','ficha'),50:('taco','molcajete'),51:('calaverita','panmuerto'),53:('bocina','guitarra'),54:('dona','chiclera'),56:('expendedora','motoneta'),57:('daruma','maneki'),59:('nube','campana'),60:('ojovacio','grimorio')}
D={};MIX=[43,46,49,52,55,58]
for c in range(41,61):
    if c in K:D[c]=dict(k=K[c],m=ME[c][0],e=ME[c][1])
    else:assert c in MIX;a,b=K[c-2],K[c-1];D[c]=dict(k=[x for p in zip(a,b) for x in p],m=ME[c-1 if MIX.index(c)%2 else c-2][0])
for c in D:
    for n in D[c]['k']:assert n in E['M'],n
for n in E['M']:assert f'"{n}":{{"imp"' not in s and f'{n}:{{imp' not in s,('nombre repetido',n)
for n in NJ.values():assert n+':' not in s,('jefe repetido',n)
Q=lambda *a:list(a)
AZ=Q('#d8f6ff','#2f86e0','#10306e','#ffe27a');FU=Q('#ffe27a','#ff7a1c','#a02408','#ff9a3d');MA=Q('#ffd0f0','#c2409a','#4e1246','#ff9a4a');OE=Q('#ffe0a0','#d8602a','#6e2010','#ffc060');DO=Q('#fff3b0','#f0a818','#7a4a08','#ffd23f');VE=Q('#e4ffb0','#5ad04a','#145a2c','#ffd86a');RJ=Q('#ffd0a0','#e0301c','#7a0c0c','#ffc84a');CI=Q('#e0fcff','#30c8f0','#5a28b0','#ff6ac0');JU=Q('#fff4b0','#ffb41c','#c0281c','#5ab4ff');PA=Q('#ffe6a0','#f07a24','#8a2a14','#a4e06a');MU=Q('#ffe0a0','#f02c90','#5a1070','#ffa63c');UL=Q('#e8ffd8','#3cd87a','#4a1a72','#8affb0');PI=Q('#f4e8ff','#a86af0','#2c1460','#e0b8ff');RS=Q('#fff0f8','#ff6ab0','#9a1c62','#ffd0e6');NE=Q('#d8ffff','#38d8f0','#3a1c90','#ff6ac8');SA=Q('#ffe4d8','#e0343c','#6e0c24','#ffc8dc');TO=Q('#ffffff','#7ab0f4','#20408c','#ffe060');VO=Q('#ffd8ff','#c040e0','#2a0850','#ff7ae0')
T={41:('El Pez Abisal','SIGUE LA LUZ… SI TE ATREVES','¡FAUCES DEL ABISMO!',AZ),42:('El Señor Volcán','LLEVA MIL AÑOS ENOJADO','¡ERUPCIÓN!',FU),43:('Kraken de Magma','EL MAR HIERVE CUANDO DESPIERTA','¡ABRAZO HIRVIENTE!',MA),44:('El Tren Bandido','NADIE LO PARA EN LA ESTACIÓN','¡ASALTO AL TREN!',OE),45:('La Gran Esfinge','RESPONDE O SERÁS ARENA','¡ENIGMA FINAL!',DO),46:('Escorpión Faraón','SU REINO ESTÁ BAJO TUS PIES','¡AGUIJÓN REAL!',VE),47:('El Cascanueces','ROMPE NUECES Y HUESOS','¡MARCHA REAL!',RJ),48:('Máquina Maldita','SE COMIÓ TU ÚLTIMA FICHA','¡GAME OVER!',CI),49:('Mega Robot','ÁRMALO BAJO TU PROPIO RIESGO','¡PUÑO COMBO!',JU),50:('Trompo de Pastor','CON PIÑA Y SIN PIEDAD','¡CON TODO!',PA),51:('La Catrina','LA ELEGANCIA TAMBIÉN MATA','¡NOCHE DE MUERTOS!',MU),52:('Don Huesos','ABIERTO HASTA DESPUÉS DE MUERTO','¡SALE UNA ORDEN!',UL),53:('El Gran Piano','TOCA TU MARCHA FÚNEBRE','¡ÚLTIMA SINFONÍA!',PI),54:('El Gran Pastel','HOY TE COME ÉL A TI','¡PIDE UN DESEO!',RS),55:('DJ Caramelo','DULCE POR FUERA, BAJO POR DENTRO','¡SUBE EL VOLUMEN!',RS),56:('Mecha Neón','APAGÓN GARANTIZADO','¡SOBRECARGA!',NE),57:('El Shogun','UNA ARMADURA SIN DUEÑO','¡MIL CORTES!',SA),58:('Dragón Neón','LEYENDA VERSIÓN 2.0','¡TORMENTA DIGITAL!',NE),59:('El Rey Tormenta','EL CIELO TAMBIÉN SE ENOJA','¡JUICIO DEL CIELO!',TO),60:('El Devorador','YA SE COMIÓ CINCO MUNDOS','¡FIN DE TODO!',VO)}
L=[]
for c in range(41,61):
    j=J[f'j{c}'];g=j['g'];[z.__setitem__('k',1.3333) for z in j['M'].values()];n=NJ[f'j{c}'];nm,sub,ul,col=T[c];mix=c in MIX;fin=c==60;cin=g['cin']+.2;h2=g['hit'][1] if g['hit'][1]<=20 else 28
    X=dict(hp=1.6 if fin else 1.4 if mix else 1.3,dmg=1.35 if fin else 1.25 if mix else 1.2,res=1,t=120,dd=1.6,cin=round(cin,2),tt=round(g['tt']*cin,2),dur={'in':round(cin+1.7,2),'a1':2.4,'a2':2.8,'ult':3.6},hit={'a1':round(16/36,3),'a2':round(h2/46,3),'ult':round((g['hit'][2]+2)/60,3)},mul={'a1':1.3,'a2':1.5,'ult':2.8 if fin else 2.6})
    L.append(f"{n}:"+js(dict(p=n,px=1,fo=30,sh=30,lb=46,ifps=15,zm=g['zm'],zy=-48,M=j['M'],X=X,name=nm.upper(),tl=dict(cap=str(c),sub=sub,ult=ul,c=col))))
ST={c*10:NJ[f'j{c}'] for c in range(41,61)};EL={}
for c in MIX:EL[(c-1)*10+8]=NJ[f'j{c-2}'];EL[(c-1)*10+9]=NJ[f'j{c-1}']
MT={45:[255,250,236,.14],54:[255,246,250,.12],59:[240,246,255,.14]}
for i,o in enumerate(G):o['mt']=MT.get(i+41,[255,255,255,0])
R=[]
for i,o in enumerate(G):R.append([CAP[i],o['c1'],o['c2'],o['gr'],'#%02x%02x%02x'%tuple(int(int(o['gr'][k:k+2],16)*.55) for k in(1,3,5))])
# --- cambios: solo se agrega al final de cada lista
a=s.index("const regName=i=>");s=s[:a]+"/* capítulos 41 a 60 (generador en enemigos_kit/cap41_60/) */\nREG.push(..."+js(R)+");\n"+s[a:]
a=s.index("const bossName=()=>");s=s[:a]+"BOSSN.push(..."+js([T[c][0] for c in range(41,61)])+");\n"+s[a:]
r("const MAPN=40;","const MAPN=60;")
r("'ad','ae','af','ag'];","'ad','ae','af','ag','ah','ai','aj','ak','al','am','an'];")
a=s.index("let DGK='',DGM,DGX;")
s=s[:a]+"/* jefes de los capítulos 41 a 60 */\nObject.assign(DGS,{\n"+",\n".join(L)+"});\nObject.assign(DGST,"+js(ST)+");Object.assign(DGEL,"+js(EL)+");\n"+s[a:]
a=s.index("const chD=c=>")
s=s[:a]+"/* capítulos 41 a 60: 56 enemigos dibujados por código */\nconst C60M="+js(E['M'])+",C60B="+js(E['B'])+";Object.assign(SLM,C60M);Object.assign(SLB,C60B);\nObject.assign(CHD,"+js(D)+");\n"+s[a:]
a=s.index("const bgCh=i=>BGN[")
s=s[:a]+"BGN.push(..."+js(G)+".map(o=>{const f=new Image();f.src=o.f;return{s:f,g:f,f,c1:o.c1,c2:o.c2,gr:o.gr,fog:o.fog,px:1,mt:o.mt[3]?o.mt:0}}));\n"+s[a:]
open(P,'w').write(s);print('ok',len(s))
