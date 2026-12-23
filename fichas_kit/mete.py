"""python3 mete.py -> copia mov.json a FHA de index.html. Correrlo SIEMPRE despues de exporta.py: si el alto de la tira cambia y FHA no, salen pedazos fuera de lugar"""
import json,os
K=os.path.dirname(os.path.abspath(__file__));p=os.path.join(os.path.dirname(K),'index.html');t=open(p,encoding='utf8').read();M=json.load(open(K+'/mov.json'))
i=t.index('const FHA=')+10;j=t.index(';\n',i);V=json.loads(t[i:j]);print('cambian:',{k:v for k,v in M.items() if V.get(k)!=v},'faltan:',[k for k in V if k not in M])
open(p,'w',encoding='utf8').write(t[:i]+json.dumps(M,separators=(',',':'))+t[j:])
