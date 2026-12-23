import sys,importlib
from vt import *
ids=sys.argv[1].split(',');z=int(sys.argv[2]) if len(sys.argv)>2 else 6
R=[]
for i in ids:
    o=Image.fromarray(importlib.import_module(i).viste());b=o.getbbox();o=o.crop(b);print(i,b);R.append(o.resize((o.width*z,o.height*z),0))
w=sum(r.width+20 for r in R);h=max(r.height for r in R)+20;S=Image.new('RGB',(w,h),(92,150,110));x=10
for r in R:S.paste(r,(x,h-10-r.height),r);x+=r.width+20
S.save('/tmp/sk/z.png');print(S.size)
