"""original con regla en cuadritos (para escribir coordenadas). python3 ori.py id:HOJA:cuadro,... zoom columnas salida.png"""
from v2 import *
def vis(i,k,j,z,c=(120,150,140)):
    f=Cu(i,k,j);o=f.o;m=(o[...,3]>8)&(np.abs(f.X-15)<32);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];al=o[...,3:]/255;im=(o[...,:3]*al+np.array(c)*(1-al)).astype(np.uint8)[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];im=Image.fromarray(im).resize((im.shape[1]*z,im.shape[0]*z),0);d=ImageDraw.Draw(im)
    for q in range(-15,60,5):
        x=(G+f.R['o'][0]+f.dx+q*f.u-xs[0])*z;y=(G+f.R['o'][1]+f.dy+q*f.uv-ys[0])*z;d.line((x,0,x,im.height),fill=(255,255,255) if q%10 else (255,80,80));d.text((x+2,2),str(q),fill='yellow');d.line((0,y,im.width,y),fill=(255,255,255) if q%10 else (255,80,80));d.text((2,y+2),str(q),fill='yellow')
    d.text((4,14),f'{i} {k}{j}',fill='cyan');return im
L=[vis(a.split(':')[0],a.split(':')[1],int(a.split(':')[2]),int(sys.argv[2])) for a in sys.argv[1].split(',')];c=int(sys.argv[3]);R_=[L[q:q+c] for q in range(0,len(L),c)];o=Image.new('RGB',(max(sum(l.width+6 for l in r) for r in R_),sum(max(l.height for l in r)+6 for r in R_)));y=0
for r in R_:
    x=0
    for l in r:o.paste(l,(x,y));x+=l.width+6
    y+=max(l.height for l in r)+6
o.save(sys.argv[4]);print(o.size)
