import json,re
from PIL import Image
t=open('/home/claude/heroes/index.html',encoding='utf8').read();D=json.JSONDecoder()
A=D.raw_decode(t[t.index('const ART=')+10:])[0]
for m in re.finditer(r'Object\.assign\(ART,',t):
    try:A.update(D.raw_decode(t[m.end():])[0])
    except Exception as e:print('x',e)
for i in ('mary','brisa','astra','garra','ovillo','brigid'):
    a=A[i];print(i,{k:v for k,v in a.items()})
    for k in 'IASU':
        if a.get(k):print('   ',k,a[k],Image.open(a[k]).size)
json.dump({i:A[i] for i in ('mary','brisa','astra','garra','ovillo','brigid','lana')},open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'art.json'),'w'))
