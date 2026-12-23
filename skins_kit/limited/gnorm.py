from vt import *
import pickle
T=pickle.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'gT.pkl'),'rb'))
def lim(k,n):
    x=[T[k,j][0] for j in range(n)];y=[T[k,j][1] for j in range(n)];bad={('S',10)}|{('U',j) for j in range(30,37)};q=[j for j in range(n) if (k,j) not in bad];return np.interp(range(n),q,[x[j] for j in q]),np.interp(range(n),q,[y[j] for j in q])
P0={}
for k,n in (('I',20),('A',54),('S',54),('U',69)):
    X,Y=lim(k,n)
    for j in range(n):P0[k,j]=(int(round(X[j])),int(round(Y[j])))
pickle.dump(P0,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'gP.pkl'),'wb'))
def norm(k,j,x0=110,y0=-10,x1=340,y1=250):
    a=np.array(cel('garra',k,j));dx,dy=P0[k,j];im=Image.new('RGBA',(x1-x0,y1-y0));im.paste(Image.fromarray(a),(-x0-dx,-y0-dy));return im
if __name__=='__main__':
    import sys
    for n,L in enumerate(([('A',j) for j in(3,6,12,18,22,30,40,48)],[('S',j) for j in(4,8,12,16,23,25,34,40,44,50)][:8],[('S',44),('S',50)]+[('U',j) for j in(4,7,11,14,20,26)],[('U',j) for j in(31,33,35,38,41,46,54,64)])):
        z=3;O=Image.new('RGB',(230*z*4,260*z*2),(92,150,110));d=ImageDraw.Draw(O)
        for i,(k,j) in enumerate(L):
            q=norm(k,j).resize((230*z,260*z),0);X,Y=i%4*230*z,i//4*260*z;O.paste(q,(X,Y),q)
            for x in range(120,340,20):d.line([(X+(x-110)*z,Y),(X+(x-110)*z,Y+260*z)],fill=(255,255,0) if x==200 else (150,190,150));d.text((X+(x-110)*z+2,Y+1),str(x),fill=(255,255,255))
            for y in range(0,250,20):d.line([(X,Y+(y+10)*z),(X+230*z,Y+(y+10)*z)],fill=(255,255,0) if y==100 else (150,190,150));d.text((X+1,Y+(y+10)*z),str(y),fill=(255,255,255))
            d.text((X+20,Y+14),f'{k}{j}',fill=(255,0,0))
        O.save(f'n{n}.png');print(O.size)
