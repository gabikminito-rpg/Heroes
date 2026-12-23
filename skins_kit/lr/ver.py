import json
from PIL import Image,ImageDraw
d=json.load(open('/tmp/sk/meta.json'));R='/home/claude/heroes/'
def fr(id,i=0,k='I'):
    a=d[id]['art'];im=Image.open(R+a[k]).convert('RGBA');w,h=a['fw'],a['fh'];c=max(1,im.width//w);return im.crop((i%c*w,i//c*h,i%c*w+w,i//c*h+h))
def hoja(L,out,z=3,C=4,bg=(96,104,126)):
    F=[]
    for id in L:
        f=fr(id);b=f.getbbox();F.append((id,f.crop(b)))
    W=max(f.width for _,f in F)*z+10;H=max(f.height for _,f in F)*z+24;o=Image.new('RGB',(W*C,H*-(-len(F)//C)),bg);g=ImageDraw.Draw(o)
    for j,(n,f) in enumerate(F):q=f.resize((f.width*z,f.height*z),0);o.paste(q,(j%C*W+5,j//C*H+20),q);g.text((j%C*W+5,j//C*H+4),f'{n} {f.size}',fill=(255,255,0))
    o.save(out);print(o.size)
if __name__=='__main__':
    hoja(['lienza','atena','lubu','kagura'],'/tmp/sk/v1.png',3,4);hoja(['dakota','solenne','hiedra','perla'],'/tmp/sk/v2.png',3,4);hoja(['aramis','sakura','marea','pixie'],'/tmp/sk/v3.png',3,4);hoja(['patina','lupa','hoplita'],'/tmp/sk/v4.png',3,4)
