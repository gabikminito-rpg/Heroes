"""parte.py id alto : corta fotos/h_<id>.png en partes fotos/p<n>.png"""
import sys
from PIL import Image
im=Image.open(f'fotos/h_{sys.argv[1]}.png');h=int(sys.argv[2]) if len(sys.argv)>2 else 1500
n=0
for y in range(0,im.height,h):im.crop((0,y,im.width,min(im.height,y+h))).save(f'fotos/p{n}.png');n+=1
print(im.size,n)
