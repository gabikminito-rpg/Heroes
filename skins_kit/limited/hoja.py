import json,sys
from PIL import Image,ImageDraw
A=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'art.json')));B=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','')
def cel(i,k,j):
    a=A[i];p={'I':('fw','fh'),'A':('fw','fh'),'S':('sfw','sfh'),'U':('ufw','ufh')}[k];w,h=a[p[0]],a[p[1]];im=Image.open(B+a[k]);c=im.width//w
    return im.convert('RGBA').crop((j%c*w,j//c*h,j%c*w+w,j//c*h+h))
if __name__=='__main__':
    # idle cuadro 0 a 3x de las 6
    R=[]
    for i in ('mary','brisa','astra','garra','ovillo','brigid'):
        f=cel(i,'I',0);b=f.getbbox();f=f.crop(b);print(i,b,f.size);R.append(f.resize((f.width*4,f.height*4),0))
    w=max(f.width for f in R)+20;h=max(f.height for f in R)+20;o=Image.new('RGB',(w*3,h*2),(92,150,110))
    for q,f in enumerate(R):o.paste(f,(q%3*w+(w-f.width)//2,q//3*h+h-10-f.height),f)
    o.save('/tmp/t/seis.png');print(o.size)
