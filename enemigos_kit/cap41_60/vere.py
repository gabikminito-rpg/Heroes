import sys,ent
from motorj import *
from PIL import Image
N=sys.argv[2].split(',');F=[3,8,14,20,26,32,37,41,44,47,50,58];v=Image.new('RGB',(len(F)*200,len(N)*202),(140,146,140))
for r,n in enumerate(N):
    for c,f in enumerate(F):q=cuadro(n,'in',f).crop((CX-104,30,CX+104,240)).resize((200,202),0);v.paste(q,(c*200,r*202),q)
v.save(sys.argv[1])
