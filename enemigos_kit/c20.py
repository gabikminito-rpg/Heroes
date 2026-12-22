from motor import *
import c08
OR=c08.OR
@enemigo('maletin','muerde','pie',(80,50,30),parte=lambda im,f,dx:chorro(im,f,c08.bille,4,CX-4,GY-36,.9,-1.9,.14,17,1,2))
def maletin(l,s):
    C=[(206,146,94),(142,86,50),(100,56,38),(66,34,30)];a=11*s.m;l.ln([(CX-7,36-a),(CX-6,31-a),(CX+6,31-a*.8),(CX+7,36-a*.8)],(44,30,34),2);l.r(CX-17,48,CX+14,57,NG)
    if s.m>.3:[l.r(CX-14+i*8,52-i%2,CX-8+i*8,58,(112,190,112)) or l.r(CX-14+i*8,52-i%2,CX-8+i*8,52-i%2,(196,240,180)) for i in range(3)]
    l.p([(CX-20,37-a*1.1),(CX+15,37-a*.5),(CX+15,51-a*.2),(CX-20,51-a)],C[1]);l.p([(CX-20,37-a*1.1),(CX-14,34-a*1.1),(CX+20,34-a*.5),(CX+15,37-a*.5)],C[0]);l.p([(CX+15,37-a*.5),(CX+20,34-a*.5),(CX+20,48-a*.1),(CX+15,51-a*.2)],C[3]);l.r(CX-20,55,CX+15,69,C[1]);l.r(CX-20,55,CX+15,55,C[0]);l.r(CX-20,68,CX+15,69,C[2]);l.p([(CX+15,55),(CX+20,52),(CX+20,66),(CX+15,69)],C[3])
    ojos(l,CX-15,CX-3,41-a*.85,s.o);l.r(CX+5,43-a*.55,CX+10,46-a*.5,OR[1]);l.r(CX+5,43-a*.55,CX+10,43-a*.55,OR[0]);l.r(CX-14,58,CX-9,62,OR[1]);l.r(CX+4,58,CX+9,62,OR[1]);l.r(CX-14,58,CX-9,58,OR[0]);l.r(CX+4,58,CX+9,58,OR[0]);l.r(CX-12,60,CX-11,61,NG);l.r(CX+6,60,CX+7,61,NG)
    for i in range(6):l.p([(CX-18+i*5.6,51-a*(1-i*.15)),(CX-14+i*5.6,51-a*(1-i*.15)),(CX-16+i*5.6,53-a*(1-i*.15)+(1 if s.m>.2 else 0))],BL);(l.p([(CX-16+i*5.6,55),(CX-12+i*5.6,55),(CX-14+i*5.6,52)],BL) if s.m>.2 else 0)
@enemigo('corbata','latigo',None,(0,0,0),col=(255,90,110))
def corbata(l,s):   # serpiente de seda
    C=[(255,120,130),(200,34,58),(140,18,50),(92,10,42)];k=max(0,s.k) if s.atk else 0;b=-min(0,s.k)*5 if s.atk else 0
    P=[];n=40
    for i in range(n+1):
        u=i/n
        if u<.5:x=CX+18-30*u*1.0+0*u;y=66-4*abs(sin(u*2*pi))-1;x=CX+16*cos(u*4*pi);y=66-u*16
        else:v=(u-.5)*2;x=CX+16*cos(2*pi)-v*(16+26*k)+sin(v*4+s.t*.3)*3*(1-k)+b*v;y=58-v*(26-16*k)
        P.append((x,y))
    for i,(x,y) in enumerate(P):
        u=i/n;w=2.4+4.2*(1-abs(u-.28)*1.2) if u<.9 else 3;w=max(2.6,min(5.6,w));l.e(x,y,w,w*.72,C[1] if (i//3)%3 else (255,214,110));l.r(x-w*.4,y-w*.5,x,y-w*.4,C[0]) if (i//3)%3 else 0;l.r(x-w*.6,y+w*.6,x+w*.6,y+w*.65,C[2])
    x,y=P[-1];x-=5;y-=2;a=4*s.m;l.p([(x-10,y-1-a*.6),(x-6,y-7-a*.5),(x+7,y-8),(x+10,y+1),(x+3,y+3),(x-9,y+3-a*.6)],C[1]);l.p([(x-6,y-7-a*.5),(x+7,y-8),(x+4,y-5),(x-7,y-4-a*.5)],C[0]);l.p([(x-9,y+3),(x+4,y+3),(x+6,y+7),(x-7,y+7+a)],C[2])
    if s.m>.2:l.p([(x-9,y+3-a*.5),(x+3,y+3),(x-8,y+5+a*.6)],NG);l.ln([(x-6,y+4),(x-14,y+5),(x-17,y+3)],(255,150,170))
    l.r(x-8,y+3-a*.5,x-7,y+5-a*.5,BL);l.r(x-4,y+3-a*.3,x-3,y+4-a*.3,BL);ojos(l,x-7,x+1,y-3-a*.3,s.o,4,3)
@enemigo('telefono','latigo','pie',(150,20,34))
def telefono(l,s):
    C=[(255,140,130),(222,44,50),(160,24,44),(104,14,36)];k=max(0,s.k) if s.atk else 0;l.p([(CX-20,69),(CX-13,49),(CX-9,44),(CX+9,44),(CX+13,49),(CX+20,69)],C[1]);l.p([(CX-13,49),(CX-9,44),(CX+9,44),(CX+10,46),(CX-9,47)],C[0]);l.p([(CX+9,44),(CX+13,49),(CX+20,69),(CX+13,69),(CX+8,50)],C[3]);l.r(CX-20,67,CX+19,69,C[2]);l.r(CX-7,40,CX-4,44,C[2]);l.r(CX+4,40,CX+7,44,C[2])
    l.e(CX-2,58,11,9.5,(246,240,226));l.e(CX-2,58,9,7.6,C[2]);ojos(l,CX-9,CX+1,52,s.o,4,4);boca(l,CX-8,60,CX+4,s.m,4,2,6)
    for i in range(4):l.px(CX-11+i*6,49+(i in(0,3))*3,(70,60,70))
    hx,hy=CX-24*k-(4 if k else 0)*0,36-3*sin(s.t*1.1)*(1 if s.atk and s.j<-6 else 0)*.4+10*k
    if k>.08:
        n=int(30*k)
        for i in range(n):u=i/max(1,n);l.px(CX-4+(hx+12-CX+4)*u,42+(hy+6-42)*u+(2 if i%4<2 else -1),(44,30,44));l.px(CX-4+(hx+12-CX+4)*u+1,42+(hy+6-42)*u+(2 if i%4<2 else -1),(44,30,44))
    l.rr(hx-18,hy-3,hx+17,hy+2,C[1]);l.r(hx-16,hy-3,hx+14,hy-2,C[0]);l.r(hx-19,hy,hx-10,hy+6,C[1]);l.r(hx+9,hy,hx+18,hy+6,C[1]);l.r(hx-19,hy+5,hx-10,hy+6,C[3]);l.r(hx+9,hy+5,hx+18,hy+6,C[3]);l.r(hx-18,hy,hx-16,hy+3,C[0])
@enemigo('trofeo','aplasta','pie',(150,96,24),(CX-7,CX+6))
def trofeo(l,s):
    for d in(-1,1):l.ln([(CX+d*13,31),(CX+d*21,31),(CX+d*21,38),(CX+d*16,44),(CX+d*10,46)],OR[2 if d>0 else 1],3);l.ln([(CX+d*13,30),(CX+d*20,30)],OR[0])
    l.p([(CX-16,27),(CX+15,27),(CX+13,43),(CX+6,52),(CX-7,52),(CX-14,43)],OR[1]);l.p([(CX-15,28),(CX-11,28),(CX-9,42),(CX-4,50),(CX-7,50),(CX-13,42)],OR[0]);l.p([(CX+9,28),(CX+15,28),(CX+13,43),(CX+6,52),(CX+3,52),(CX+9,42)],OR[2]);l.r(CX-17,25,CX+16,28,OR[0]);l.r(CX+8,25,CX+16,28,OR[2]);l.r(CX-14,25,CX+13,26,OR[3])
    l.r(CX-3,52,CX+2,58,OR[2]);l.r(CX-3,52,CX-2,58,OR[0]);l.r(CX-7,57,CX+6,59,OR[1]);l.r(CX-12,60,CX+11,69,(70,44,50));l.r(CX-12,60,CX+11,61,(126,84,80));l.r(CX-7,63,CX+6,66,OR[1]);l.r(CX-7,63,CX+6,63,OR[0]);ojos(l,CX-11,CX+2,32,s.o,5,4);boca(l,CX-9,40,CX+7,s.m,4,3,8)
