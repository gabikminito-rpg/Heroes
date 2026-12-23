import sys,json
from PIL import Image,ImageDraw
S='/home/claude/w/an/sal/'
def cuadros(i,k,js):
    d=json.load(open(f'{S}{i}_{k}.json'));im=Image.open(S+d['f']).convert('RGBA');return [im.crop((j%d['c']*d['w'],j//d['c']*d['h'],j%d['c']*d['w']+d['w'],j//d['c']*d['h']+d['h'])) for j in js],d
if __name__=='__main__':
    L=[]
    for t in sys.argv[2:]:
        i,k,n=t.split(':');d=json.load(open(f'{S}{i}_{k}.json'));n=int(n);js=[int((q+.5)*d['n']/n) for q in range(n)];F,d=cuadros(i,k,js);L.append((t,js,F))
    H=[max(f.height for f in F) for _,_,F in L];W=max(sum(f.width for f in F) for _,_,F in L);o=Image.new('RGB',(W,sum(H)),(92,150,110));y=0;dr=ImageDraw.Draw(o)
    for (t,js,F),h in zip(L,H):
        x=0
        for j,f in zip(js,F):o.paste(f,(x,y),f);dr.text((x+2,y),f'{t[:-2]}{j}',fill='yellow');x+=f.width
        y+=h
    o.save(sys.argv[1]);print(o.size)
