import sys,importlib
from vt import *
def hoja(id,k,L,z=1,C=9,fn=None,out='/tmp/sk/h.png',crop=None):
    I=[Image.fromarray((fn or (lambda k,j:np.array(cel(id,k,j))))(k,j)) for j in L];w,h=I[0].size;cr=crop or (0,0,w,h);w,h=int((cr[2]-cr[0])*z),int((cr[3]-cr[1])*z);O=Image.new('RGB',(w*C,h*-(-len(I)//C)),(92,150,110));d=ImageDraw.Draw(O)
    for n,im in enumerate(I):q=im.crop(cr).resize((w,h),0);O.paste(q,(n%C*w,n//C*h),q);d.rectangle((n%C*w,n//C*h,n%C*w+w-1,n//C*h+h-1),outline=(120,190,140));d.text((n%C*w+4,n//C*h+2),f'{k}{L[n]}',fill=(255,255,0))
    O.save(out);print(O.size)
if __name__=='__main__':
    hoja('garra','I',range(0,20,2),1,5,out='h_i.png',crop=(130,0,330,216));hoja('garra','A',range(54),1,8,out='h_a.png',crop=(60,0,400,259))
    hoja('garra','S',range(54),1,8,out='h_s.png');hoja('garra','U',range(0,69),1,9,out='h_u.png',crop=(60,0,440,336))
