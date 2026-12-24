"""pon.py : pasa al juego (a/ e index.html) las hojas de sal_limpio/, los efectos de efectos/sal_fx/ y los retratos. No sube nada a GitHub."""
import json,os,re,shutil,glob
from rutas import SAL,RAIZ,AQ
IDS='mary rider lana brisa astra garra ovillo brigid centella lienza atena lubu kagura thordis zenobia cipria apolonia adama susanoa sora rin yuzu tama mika pip nori kiko'.split()
P=RAIZ+'index.html';t=open(P,encoding='utf8').read();i0=t.index('/* Animalitos: una skin por cada heroina con movimiento');i1=t.index('(SKINA[k]=SKINA[k]||{}).animal=v;',i0);b=t[i0:i1];M={}
for h in IDS:
    m=re.search(r'"'+h+r'": \{"n": .*',b);assert m,h;r=l=m[0];J={k:json.load(open(f'{SAL}{h}_{k}.json')) for k in 'IASUB' if os.path.exists(f'{SAL}{h}_{k}.json')};M[h]=J
    def pon(c,v,obl=1):
        global r
        q=re.search(r'"'+c+r'": [-\d.]+',r)
        if q:r=r[:q.start()]+f'"{c}": {v}'+r[q.end():]
        elif obl:raise SystemExit(f'falta {c} en {h}')
        return bool(q)
    I,A=J['I'],J['A'];assert (I['w'],I['h'],I['ax'],I['ay'])==(A['w'],A['h'],A['ax'],A['ay']) and I['c']==I['n'],h
    for c,v in(('fw',I['w']),('fh',I['h']),('ax',I['ax']),('ay',I['ay'])):pon(c,v)
    if not pon('cA',A['c'],0) and A['c']!=A['n']:r=re.sub(r'("ay": [-\d.]+)',r'\1, "cA": %d'%A['c'],r,count=1)
    for k,p,n in(('S','s',J.get('S')),('U','u',J.get('U'))):
        if n:
            for c,v in((p+'fw',n['w']),(p+'fh',n['h']),(p+'ax',n['ax']),(p+'ay',n['ay']),('c'+k,n['c'])):pon(c,v)
    if 'B' in J:
        n=J['B'];assert n['c']==6
        for c,v in(('bw',n['w']),('bh',n['h']),('bax',n['ax']),('bay',n['ay'])):pon(c,v)
    b=b.replace(l,r,1)
open(P,'w',encoding='utf8').write(t[:i0]+b+t[i1:]);json.dump(M,open(AQ+'../juego/medidas.json','w'),separators=(',',':'));n=0
for f in glob.glob(SAL+'an_*.webp')+glob.glob(AQ+'../efectos/sal_fx/px_*_animal_*.webp'):shutil.copy(f,RAIZ+'a/');n+=1
print(n,'archivos al juego')
