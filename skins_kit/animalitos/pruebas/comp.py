import sys
from PIL import Image
ids=sys.argv[2].split(',');K=[1,2,6,7,8,11,12,13,14,15];o=Image.new('RGB',(312*len(K)//1,250*len(ids)))
for r,i in enumerate(ids):
    b=Image.open(f'b_{i}.png')
    for c,k in enumerate(K):o.paste(b.crop((k%6*312,k//6*448+130,k%6*312+312,k//6*448+380)),(c*312,r*250))
o=o.resize((o.width*2//3,o.height*2//3),Image.LANCZOS);o.save(sys.argv[1]);print(o.size)
