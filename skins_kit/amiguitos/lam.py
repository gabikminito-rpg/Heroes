"""lam.py salida id:K:n ... : cuadros de las hojas ya hechas, para revisar"""
import sys,json,os
from PIL import Image,ImageDraw
Q=os.path.dirname(os.path.abspath(__file__))+'/../';R=[]
for t in sys.argv[2:]:
    i,k,n=t.split(':');n=int(n);S=next(s for s in(Q+'gorritos/sal/',Q+'animalitos/cuadros/sal_limpio/') if os.path.exists(f'{s}{i}_{k}.json'));d=json.load(open(f'{S}{i}_{k}.json'));im=Image.open(S+d['f']).convert('RGBA');F=[]
    for q in range(n):j=int((q+.5)*d['n']/n) if n>1 else 0;F.append((j,im.crop((j%d['c']*d['w'],j//d['c']*d['h'],(j%d['c']+1)*d['w'],(j//d['c']+1)*d['h']))))
    R.append((t,F))
o=Image.new('RGB',(max(sum(f.width for _,f in F) for _,F in R),sum(max(f.height for _,f in F) for _,F in R)),(150,190,160));y=0;d=ImageDraw.Draw(o)
for t,F in R:
    x=0
    for j,f in F:o.paste(f,(x,y),f);d.text((x+2,y+2),f'{t[:-2]}{j}',fill='black');x+=f.width
    y+=max(f.height for _,f in F)
o.save(sys.argv[1]);print(o.size)
