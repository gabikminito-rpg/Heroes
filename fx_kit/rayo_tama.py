import os;os.environ['SZ']='80,80'
from kit import *
from PIL import Image
size(80,80)
VIO=[(58,18,120),(128,60,232),(206,150,255),(250,236,255),(110,220,255),(70,56,96)]
fr=[]
for f in range(22):
    im=new()
    if f<8:chispazo(im,40,50,f,VIO,8,2,4)
    if f>=10:impacto(im,40,50,10,f-10,VIO,3,12)
    rayo(im,(40,3),(40,54),f-6,VIO,7,2.5,5)
    if f>=11:chispazo(im,40,50,f-11,VIO,13,6,5)
    fr.append(im)
G=[np.repeat(np.repeat(g,3,0),3,1) for g in resplandor(fr)];S=np.zeros((720,1920,4),np.uint8)
for i,A in enumerate(G):S[i//8*240:i//8*240+240,i%8*240:i%8*240+240]=A
Image.fromarray(S,'RGBA').save('../a/rayo_tama.webp',lossless=True,method=6)
v=Image.new('RGB',(1920,720),(60,62,90));A=Image.fromarray(S,'RGBA');v.paste(A,(0,0),A);v.resize((1440,540)).save('/tmp/ref/rg.png')
