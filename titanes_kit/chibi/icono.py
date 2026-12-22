import sys; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
import rigc; from rigc import *
def mini(h,e):
    rigc.ESC=e; q=dict(lit=7) if h=='centella' else {}
    a=np.array(corta(chibi(h,**q)))[:,::-1]; a[...,3]=np.where(a[...,3]>0,255,0); return Image.fromarray(a)
o=Image.new('RGBA',(176,84))
for h,e,cx,dy in (('mary',.36,140,-3),('centella',.36,38,-3),('rider',.42,92,0)):
    im=mini(h,e); b=im.getbbox(); im=im.crop(b); o.alpha_composite(im,(cx-im.width//2,84+dy-im.height))
b=o.getbbox(); o=o.crop(b); o.save('/home/claude/titan/juego/a/mi_titanes.png'); print(o.size); o.resize((o.width*5,o.height*5),0).save('/tmp/v/ic.png')
