"""verp.py ids paso salida : cuadros con la cabeza marcada"""
from g0 import *
P=pickle.load(open(DAT+'pista.pkl','rb'))
ids=sys.argv[1].split(',');paso=int(sys.argv[2]);S=110;C=18;rows=[]
for i in ids:
    T=[]
    ex,ey=ojos(i)
    for k in kas(i):
        for j in range(0,meta(i,k)[3],paso*(4 if k=='I' else 1)):
            a=np.pad(hoja(i,k)[j],((130,130),(130,130),(0,0)));dx,dy,c=P[i][k][j];cx,cy=ex+dx+130,ey+dy+130;b=a[cy-95:cy+125,cx-110:cx+110];q=b[...,3:]/255.;im=Image.fromarray((b[...,:3]*q+np.array([150,190,160])*(1-q)).astype(np.uint8));d=ImageDraw.Draw(im);d.ellipse((110-64,95-62,110+64,95+30),outline=(255,0,0),width=3);d.line((104,95,116,95),fill=(255,0,0),width=3);im=im.resize((S,S));ImageDraw.Draw(im).text((2,1),f'{k}{j} {c:.0f}',fill=(120,0,0) if c>45 else (0,0,90));T.append(np.array(im))
    T+=[np.zeros((S,S,3),np.uint8)]*(-len(T)%C);rows+=[np.hstack(T[q:q+C]) for q in range(0,len(T),C)]
Image.fromarray(np.vstack(rows)).save(sys.argv[3])
