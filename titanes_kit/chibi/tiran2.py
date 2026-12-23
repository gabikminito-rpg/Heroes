import sys; from an_nuevas2 import *
h=sys.argv[1]; L=[]
for s_ in sys.argv[2:-1]:
    k,fr=s_.split(':')
    for i in map(int,fr.split(',')): im=corta(NU[h](**ANN2[h][k][0](i))); L.append(im)
bb=[im.getbbox() for im in L]; x0=min(b[0] for b in bb); y0=min(b[1] for b in bb); x1=max(b[2] for b in bb); y1=max(b[3] for b in bb)
o=Image.new('RGB',((x1-x0)*len(L)+10*len(L),y1-y0),(60,70,100))
for n,im in enumerate(L): c=im.crop((x0,y0,x1,y1)); o.paste(c,(n*(x1-x0+10),0),c)
o=o.resize((o.width*1,o.height*1),0); o.save(sys.argv[-1]); print(o.size)
