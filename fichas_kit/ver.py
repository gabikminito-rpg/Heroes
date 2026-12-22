"""python3 ver.py id,id,...  -> /tmp/v_arte.png (arte solo) y /tmp/v_ficha.png (con la ficha encima)"""
import sys,json,re,importlib,glob
from PIL import Image,ImageDraw
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def todas():
    S={}
    for m in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'r?.py'))):S.update(importlib.import_module(os.path.basename(m)[:-3]).S)
    return S
def art():
    t=open(R+'/index.html',encoding='utf8').read();i=t.index('const ART=')+10;return json.JSONDecoder().raw_decode(t[i:])[0]
def mock(im,id,A,z=2):
    im=im.resize((W*z,H*z),Image.NEAREST).convert('RGBA').crop((0,0,360,424));d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle((15,15,152,211),10,outline=(23,17,10,255),width=3)
    if id in A:
        a=A[id];h=Image.open(R+'/'+a['I']).convert('RGBA').crop((0,0,a['fw'],a['fh']));h=h.crop(h.getbbox());s=min(1,128/h.width,150/h.height);h=h.resize((int(h.width*s),int(h.height*s)),Image.LANCZOS);im.alpha_composite(h,(84-h.width//2,24))
    for b in((22,180,84,206),(88,180,150,206),(162,57,344,82),(162,87,344,112),(162,117,344,142),(15,217,345,267),(15,275,345,367),(15,376,100,408),(108,376,190,408),(198,376,345,408)):d.rounded_rectangle(b,6,fill=(245,232,200,255),outline=(23,17,10,255),width=2)
    d.rounded_rectangle((168,160,250,184),6,fill=(40,32,24,255),outline=(200,150,50,255),width=2);return im
if __name__=='__main__':
    from fk import W,H
    S=todas();ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='todo' else list(S);A=art();n=len(ids);cols=int(sys.argv[2]) if len(sys.argv)>2 else 6;fl=-(-n//cols)
    X=Image.new('RGB',(cols*366,fl*(300+6)),(20,20,20));Y=Image.new('RGB',(cols*366,fl*430),(20,20,20))
    for k,i in enumerate(ids):
        try:im=Image.fromarray(S[i]().a)
        except Exception as e:
            import traceback;print('FALLA',i,traceback.format_exc().splitlines()[-1],[q for q in traceback.format_exc().splitlines() if '/r' in q][-1:]);continue
        X.paste(im.resize((360,H*2),Image.NEAREST).crop((0,0,360,300)),((k%cols)*366,(k//cols)*306));Y.paste(mock(im,i,A).convert('RGB'),((k%cols)*366,(k//cols)*430))
    Z=Image.new('RGB',(X.width,X.height//1+Y.height));Z.paste(X,(0,0));Z.paste(Y,(0,X.height));Z.save('/tmp/v.png');X.save('/tmp/v_arte.png');Y.save('/tmp/v_ficha.png')
else:from fk import W,H
