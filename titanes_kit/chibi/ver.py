import sys; from base import *
def junta(L,z=3,out='/tmp/v/ch.png',cols=3):
    w,h=max(i.width for i in L),max(i.height for i in L); o=Image.new('RGB',(w*cols,h*-(-len(L)//cols)),(112,108,128))
    for i,im in enumerate(L): o.paste(im,(i%cols*w+(w-im.width)//2,i//cols*h+h-im.height),im)
    o.resize((o.width*z,o.height*z),0).save(out); print(o.size)
