from vt import *
import pickle
P=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'brP.pkl'),'rb'))
for j in(46,47,48,49,50):P['U',j]=(161,92,2)+P['U',j][3:]
P['U',46]=(160,92,2)+P['U',46][3:]
for q,v in {('A',15):(13,7,0),('A',16):(14,7,4)}.items():P[q]=P[q][:4]+v+(1,)
for j in range(44,72):P['U',j]=P['U',j][:4]+((147,96,8) if j>45 else (144,95,6))+(1,)
pickle.dump(P,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'brP2.pkl'),'wb'))
def norm(k,j,x0=-60,y0=-20,x1=190,y1=210):
    a=np.array(cel('brisa',k,j));dx,dy=P[k,j][:2];im=Image.new('RGBA',(x1-x0,y1-y0));im.paste(Image.fromarray(a),(-x0-dx,-y0-dy));return im
if __name__=='__main__':
    for n,L in enumerate(([('A',12),('A',14),('A',15),('A',16),('A',18),('A',26),('A',44),('S',8)],[('S',16),('S',21),('S',30),('U',6),('U',10),('U',14),('U',20),('U',26)],[('U',31),('U',34),('U',38),('U',42),('U',44),('U',46),('U',47),('U',48)],[('U',49),('U',50),('U',52),('U',54),('U',58),('U',64),('U',70),('S',44)])):
        z=3;O=Image.new('RGB',(250*z*4,230*z*2),(92,150,110));d=ImageDraw.Draw(O)
        for i,(k,j) in enumerate(L):
            q=norm(k,j).resize((250*z,230*z),0);X,Y=i%4*250*z,i//4*230*z;O.paste(q,(X,Y),q)
            for x in range(-60,190,20):d.line([(X+(x+60)*z,Y),(X+(x+60)*z,Y+230*z)],fill=(255,255,0) if x in(0,100) else (150,190,150));d.text((X+(x+60)*z+2,Y+1),str(x),fill=(255,255,255))
            for y in range(-20,210,20):d.line([(X,Y+(y+20)*z),(X+250*z,Y+(y+20)*z)],fill=(255,255,0) if y in(0,100) else (150,190,150));d.text((X+1,Y+(y+20)*z),str(y),fill=(255,255,255))
            d.text((X+20,Y+14),f'{k}{j}',fill=(255,0,0))
        O.save(f'n{n}.png');print(O.size)
