import os;os.environ['SZ']='224,160'
from kit import *
from PIL import Image
OR=[(84,34,10),(204,108,22),(252,184,60),(255,246,200),(255,226,130),(80,60,60)]
TO=[(48,32,118),(104,82,236),(176,164,255),(240,238,255),(255,206,84),(70,60,96)]
HT=[18,25,32,39,46];AN=[.5,-.7,1.35,.1,-1.15]
fr=[]
TP=[TO[0],TO[1],TO[2],(214,208,255),WH]
def corte(im,a,b,j,sd):
    tcorte(im,a,b,j,17,TP,22,sd)
    if 1<=j<8:
        k=.14;arco(im,(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k),(b[0]-(b[0]-a[0])*k,b[1]-(b[1]-a[1])*k),j-1,[TO[1],TO[4],TO[4],WH,TO[4],TO[5]],8,1.8,sd,7)
for f in range(80):
    im=new();cx,cy=112,80
    g=(eo(f/11)*(1+.10*sin(pi*cl((f-9)/7))))*(1-cl((f-52)/6)**2.2)
    if f<58:vortice(im,cx,cy,84,f,OR,.62,g,3,True,2,40,1.32)
    for i,h in enumerate(HT):
        j=f-h;a=AN[i];d=(cos(a)*88,sin(a)*62);o=(24,-24,26,-24,22)[i];ox,oy=-sin(a)*o*1.35,cos(a)*o*.9
        if 0<=j<17:corte(im,(cx+ox-d[0],cy+oy-d[1]),(cx+ox+d[0],cy+oy+d[1]),j,i+8)
    j=f-57
    if j>=0:impacto(im,cx,cy,44,j,TO,3,22)
    if 2<=j<16:
        for z in range(6):
            b=z*TAU/6+.3;q=j-2-z%3
            if 0<=q<7:arco(im,(cx+cos(b)*30,cy+sin(b)*24),(cx+cos(b)*96,cy+sin(b)*68),q,[TO[0],TO[1],TO[2],WH,TO[4],TO[5]],10,2,z,7)
    fr.append(im)
G=resplandor(fr);S=np.zeros((160*8,2240,4),np.uint8)
for i,A in enumerate(G):S[i//10*160:i//10*160+160,i%10*224:i%10*224+224]=A
Image.fromarray(S,'RGBA').save('px_susanoa_u.webp',lossless=True,method=6)
v=Image.new('RGB',(1792,1280),(60,62,84))
for n,f in enumerate((3,6,9,12,15,18,20,23,27,31,35,42,48,52,55,56,57,58,60,62,64,67,70,74)):
    A=Image.fromarray(G[f],'RGBA').resize((298,213),0);v.paste(A,(n%6*298,n//6*213*1),A)
v.save('n5.png');print(os.path.getsize('px_susanoa_u.webp'))
m=[(A[0,:,3]>0).sum()+(A[-1,:,3]>0).sum() +(A[:,0,3]>0).sum()+(A[:,-1,3]>0).sum() for A in G];print(m)
