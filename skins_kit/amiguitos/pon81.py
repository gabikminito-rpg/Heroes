"""pon81.py : pasa al juego las hojas con amiguito. Cambia medidas y archivos de las skins animal, fruta y monstruo en index.html (se puede repetir)"""
import json,os,re,shutil,glob,subprocess
AM=os.path.dirname(os.path.abspath(__file__))+'/';R=os.path.abspath(AM+'../..')+'/';P=R+'index.html';t=open(P,encoding='utf8').read();D=json.JSONDecoder();FJ={}
def J(i,k):
    for S in(AM+'../gorritos/sal/',AM+'../animalitos/cuadros/sal_limpio/'):
        if os.path.exists(f'{S}{i}_{k}.json'):d=json.load(open(f'{S}{i}_{k}.json'));FJ[d['f']]=S+d['f'];return d
def cambia(i,e,pre):
    I,A=J(i,'I'),J(i,'A');assert all(I[q]==A[q] for q in('w','h','ax','ay')) and I['c']==I['n'],i
    e.update(fw=I['w'],fh=I['h'],ax=I['ax'],ay=I['ay']);e['I']='a/'+I['f'];e['A']='a/'+A['f'];e['P']=f'a/{pre}_{i}_p.webp'
    if 'cA' in e or A['c']!=A['n']:e['cA']=A['c']
    for k,p in(('S','s'),('U','u')):
        q=J(i,k)
        if q:e.update({p+'fw':q['w'],p+'fh':q['h'],p+'ax':q['ax'],p+'ay':q['ay'],'c'+k:q['c'],k:'a/'+q['f']})
    q=J(i,'B')
    if q:assert q['c']==6;e.update(bw=q['w'],bh=q['h'],bax=q['ax'],bay=q['ay'],B='a/'+q['f'])
    elif 'B' in e:e['B']='a/vacio.webp'   # Rider: el juego ya no usa esa lamina
    if 'x' in e:
        for k,x in e['x'].items():q=J(i,k);x.update(src='a/'+q['f'],fw=q['w'],fh=q['h'],ax=q['ax'],ay=q['ay'],n=q['n'],c=q['c'])
    return e
N=0
for ini,pre in(("/* Animalitos: una skin por cada heroina con movimiento",'aa'),("/* gorritos 1 */",'ga'),("/* gorritos m1 */",'ga')):
    a=t.index('Object.entries(',t.index(ini))+15;o,b=D.raw_decode(t,a)
    for i in o:cambia(i,o[i],pre);N+=1
    t=t[:a]+json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"')+t[b:]
a=t.index('SKINA.claude.monstruo={')+22;o,b=D.raw_decode(t,a);cambia('claude',o,'ga');N+=1;t=t[:a]+json.dumps(o,ensure_ascii=False,separators=(',',':'))+t[b:]
for q in(R+'fx_kit/telas.js',None):
    s=open(q,encoding='utf8').read() if q else t
    for n in('animales','frutas','monstruos'):s=s.replace(f'a/sas_{n}.webp',f'a/sas2_{n}.webp')
    if q:open(q,'w',encoding='utf8').write(s)
    else:t=s
js=open(AM+'amiguitos.js',encoding='utf8').read().rstrip('\n')+'\n';a,b='/* ===== AMIGUITOS (skins_kit/amiguitos/amiguitos.js) ===== */\n','/* fin amiguitos.js */\n'
if a in t:t=t[:t.index(a)]+a+js+b+t[t.index(b)+len(b):]
else:k=t.index('/* versión a la vista junto a Ajustes');t=t[:k]+a+js+b+t[k:]   # adentro del bloque { } de todo el juego
open(P,'w',encoding='utf8').write(t)
LG=AM+'../gorritos/sal_l/'
for f,p in FJ.items():shutil.copy(LG+f if f.startswith('ga_') else p,R+'a/')
for f in glob.glob(R+'a/go_*.webp')+[x for x in glob.glob(R+'a/an_*_*.webp') if re.match(r'an_[a-z]+_[iasubp]\.webp$',os.path.basename(x))]+[R+f'a/sas_{n}.webp' for n in('animales','frutas','monstruos')]:
    if os.path.exists(f) and os.path.basename(f) not in t:os.remove(f)
print(N,'skins;',len(FJ),'hojas')
