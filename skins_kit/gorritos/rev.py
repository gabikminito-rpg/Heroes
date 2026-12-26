"""rev.py salida ids paso [cols] : revisa desde las hojas guardadas en sal/"""
from g0 import *
P=pickle.load(open(DAT+'pista.pkl','rb'));C=int(sys.argv[4]) if len(sys.argv)>4 else 16;W_,H_=150,170;rows=[]
for i in sys.argv[2].split(','):
    T=[]
    for k in kas(i).replace("b","").replace("v",""):
        d=json.load(open(f'{SAL}{i}_{k}.json'));im=Image.open(SAL+d['f']);ax,ay=meta(i,k)[5:];ex,ey=ojos(i)
        for j in range(0,d['n'],int(sys.argv[3])*(4 if k=='I' else 1)):
            dx,dy,_=P[i][k][j];cx=int(ex+dx-ax+d['ax']);cy=int(ey+dy-ay+d['ay']);f=im.crop((j%d['c']*d['w'],j//d['c']*d['h'],j%d['c']*d['w']+d['w'],j//d['c']*d['h']+d['h']));b=Image.new('RGB',(200,226),(150,190,160));b.paste(f,(100-cx,96-cy),f);ImageDraw.Draw(b).text((3,2),f'{k}{j}',fill=(110,0,0));T.append(np.array(b.resize((W_,H_),Image.BOX)))
    T+=[np.zeros_like(T[0])]*(-len(T)%C);rows+=[np.hstack(T[q:q+C]) for q in range(0,len(T),C)]
Image.fromarray(np.vstack(rows)).save(sys.argv[1])
