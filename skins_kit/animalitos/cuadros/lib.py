import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
B='/home/claude/heroes/'
A=json.load(open('/home/claude/w/art.json'))
IDS="pip nori kiko yuzu tama mika sora rin thordis zenobia cipria apolonia adama susanoa lienza centella atena lubu kagura mary rider lana brisa astra garra ovillo brigid".split()
def cel(i,k='I',j=0):
    a=A[i];p={'I':('fw','fh'),'A':('fw','fh'),'S':('sfw','sfh'),'U':('ufw','ufh')}[k];w,h=a[p[0]],a[p[1]];im=Image.open(B+a[k]);c=im.width//w
    return im.convert('RGBA').crop((j%c*w,j//c*h,j%c*w+w,j//c*h+h))
