# el tomo de cada heroina: libro flotando
from lib2 import *
import math
def tomo(id):
    p=T(64,72,10,8); C=dict(rider=(('#ff6a5e','#b81e34','#7a1024','#4a0a18'),'#ffd0b8'),centella=(('#ffe88a','#e8a21c','#a8650e','#5e3408'),'#fffbd6'),mary=(('#e6fbff','#8fdcf0','#4a9cc4','#1f5a80'),'#ffffff'),lana=(('#e8f0ff','#a6c4f0','#6c8ed0','#2f4a86'),'#ffffff'),garra=(('#f0a060','#b8541e','#7a3210','#46180a'),'#ffe0a0'),astra=(('#9a86e8','#4c3aa0','#2e2270','#181040'),'#8ff7e0'),brisa=(('#9ad8ff','#2f8ad8','#1c5494','#0e2c5a'),'#ffffff'),ovillo=(('#ffc0e0','#e8609e','#a8306a','#5a1438'),'#ffffff'),brigid=(('#d8c8ff','#8a6ad8','#5a3ca0','#2a1660'),'#ffffff'))[id]; GO=('#fff0b0','#f2bd45','#b8792a','#6e4218')
    m=p.poly([(6,8,c),(38,3,c),(42,6,c),(42,50,c),(10,56,c),(6,53,c)]); p.vol(m,('#fff8e6','#f0e0bc','#c9b083','#8a7048'),2)
    for k in range(4): p.put(p.line([(9,53.5-k*1.0),(41,48-k*1.0)]),'#c9b083',m)
    m=p.poly([(3,6,c),(36,0,c),(36,44,c),(3,51,c)]); p.vol(m,C[0],2); m2=p.poly([(3,6,c),(8,5,c),(8,50,c),(3,51,c)]); p.put(m2,C[0][2]); p.put(m2&~sh(m2,1,0),C[0][3])
    for P in ([(28,1.5,c),(36,0,c),(36,8,c)],[(28,45.8,c),(36,44,c),(36,36,c)]): q=p.poly(P); p.vol(q,GO,1)
    for y in (13,40): q=p.poly([(2,y,c),(9,y-1.3,c),(9,y+3,c),(2,y+4.3,c)]); p.vol(q,GO,1)
    q=p.disc(22,24,10.5); p.vol(q,GO,1); q=p.disc(22,24,8); p.part(q,C[0][3])
    if id=='rider': a=p.disc(22,24,6)&~p.disc(24.4,22,5); p.put(a,C[1])
    elif id=='centella': p.put(p.poly([(24,17,c),(17,25,c),(21,25,c),(19,31,c),(27,22.5,c),(23,22.5,c),(26,17,c)],.4),C[1])
    elif id=='lana':
        for x,y,k in ((19.5,26.5,1),(26,20,.66)): p.put(p.poly([(x-4*k,y-4.6*k,c),(x+4*k,y-4.6*k,c),(x+4*k,y-2.4*k,c),(x-.6*k,y+2.4*k,c),(x+4*k,y+2.4*k,c),(x+4*k,y+4.6*k,c),(x-4*k,y+4.6*k,c),(x-4*k,y+2.4*k,c),(x+.6*k,y-2.4*k,c),(x-4*k,y-2.4*k,c)],.45),C[1])
    elif id=='garra':
        for x in (-4,0,4): p.put(p.taper([(22+x+2,17.5+abs(x)*.3),(22+x,24),(22+x-2.6,30.5-abs(x)*.3)],(1.2,3,1.2),.4),C[1])
    elif id=='astra':
        P=[]
        for i in range(8): a=math.radians(i*45-90); q=7 if i%2==0 else 2.4; P.append((20.5+math.cos(a)*q,25.5+math.sin(a)*q,c))
        p.put(p.poly(P,.4),C[1]); p.put(p.disc(26.5,18.5,1.5),'#ffffff')
    elif id=='brisa':
        for k,(y,r) in enumerate(((19,6.4),(24.5,7.6),(30,5.4))):
            for a in range(0,300,15):
                t=math.radians(a); x=22+math.cos(t)*r*.55-r*.3+k*1.4; yy=y+math.sin(t)*r*.28-(a/300)*2
                if a<240: p.put(p.disc(x,yy,1.1),C[1])
    elif id=='ovillo':
        q=p.disc(22,25,6.2); p.put(q,C[1]); 
        for d in (-3,0,3): p.put(p.line([(17+abs(d)*.3,22+d),(27-abs(d)*.3,26+d)]),C[0][2],q)
        p.put(p.taper([(26,20),(30,15),(27,12)],(1.2,1.2,1)),C[1])
    elif id=='brigid':
        for s_ in (1,-1): p.put(p.taper([(22-9*s_,34),(22+7*s_,15)],(1.6,1)),C[1]); p.put(p.poly([(22-10*s_,31,c),(22-6*s_,35,c),(22-7*s_,36,c),(22-11*s_,32,c)]),'#f2bd45')
    else:
        for s_ in (1,-1): p.put(p.poly([(22,29,c),(22+8*s_,18,c),(22+7*s_,24,c),(22+4*s_,28,c)],.4),C[1])
        p.put(p.poly([(21,16,c),(23,16,c),(23,31,c),(21,31,c)]),'#f2bd45')
    return np.array(p.img())
if __name__=='__main__':
    o=Image.new('RGB',(64*3,72),(70,64,86)); [o.paste(Image.fromarray(tomo(k)),(i*64,0),Image.fromarray(tomo(k))) for i,k in enumerate(('rider','centella','mary'))]; o.resize((64*3*6,72*6),0).save('/tmp/v/tomos.png')
