from motor import *
PL=[(238,244,250),(190,202,220),(136,148,172),(92,102,128)]
@enemigo('carrito','embiste','rueda',(150,160,180),(CX-12,CX+8))
def carrito(l,s):
    # compras
    l.e(CX-6,36,5,5,(86,178,74));l.e(CX-8,34,2.6,2.4,(140,214,96));l.r(CX+1,29,CX+8,40,(226,60,52));l.r(CX+1,29,CX+8,31,(255,120,96));l.r(CX+2,34,CX+7,36,BL);l.p([(CX+10,40),(CX+14,25),(CX+17,26),(CX+14,40)],(222,160,82));l.ln([(CX+12,34),(CX+15,33)],(255,214,140))
    # canasta de alambre
    l.p([(CX-19,38),(CX+16,38),(CX+12,60),(CX-14,60)],(58,64,88))
    for i in range(8):l.ln([(CX-19+i*5,38),(CX-14+i*3.7,60)],PL[1])
    for y,a in((38,0),(44,1.4),(54,3.6)):l.ln([(CX-19+a,y),(CX+16-a*.8,y)],PL[0])
    l.r(CX-20,37,CX+17,38,PL[0]);l.r(CX-14,60,CX+12,61,PL[2])
    l.r(CX-16,42,CX+3,48,NG);ojos(l,CX-14,CX-3,43,s.o);boca(l,CX-14,51,CX+3,s.m,4,3,8)
    l.ln([(CX+16,38),(CX+22,31)],PL[1],2);l.r(CX+19,29,CX+25,31,(224,44,48));l.r(CX+19,29,CX+25,29,(255,120,100))
    l.ln([(CX+11,61),(CX+13,68),(CX-13,68)],PL[2],2)
def lengua(l,s,x,y,largo=30,c=BL,c2=CR,marca=None,g=2):
    if s.k<=.05:return
    n=int(largo*s.k)
    for i in range(n+1):
        u=i/max(1,n);xx=x-i;yy=y+sin(u*5-s.t*.9)*(4*u)*(1 if s.k>.5 else .5)+u*2;l.r(xx,yy-g,xx,yy+g,c);l.px(xx,yy+g,c2)
        if marca and i%4==1:l.px(xx,yy-1,marca);l.px(xx,yy,marca)
TE=ramp((44,150,138))
@enemigo('registra','latigo','pie',(36,122,122),(CX-9,CX+8))
def registra(l,s):
    ab=8*max(0,s.k) if s.atk else 2.4*s.m;l.ln([(CX+17,49),(CX+22,46+3*sin(s.t*.35))],(208,142,40),2);l.r(CX+21,43+3*sin(s.t*.35),CX+24,46+3*sin(s.t*.35),RO[1])
    l.p([(CX-13,44),(CX+10,44),(CX+13,56),(CX-16,56)],TE[1]);l.p([(CX+10,44),(CX+16,41),(CX+19,52),(CX+13,56)],TE[3]);l.p([(CX-13,44),(CX-9,41),(CX+16,41),(CX+10,44)],TE[0])
    for r in range(2):
        for c in range(4):l.r(CX-11+c*5-r,46+r*4,CX-9+c*5-r,47+r*4,RO[1] if (r,c)==(1,3) else BL)
    l.r(CX-16,55,CX+13,56,(250,206,92));l.p([(CX+13,56),(CX+19,52),(CX+19,66),(CX+13,69)],TE[3]);l.r(CX-16,57,CX+13,69,TE[2])
    l.r(CX-14,58,CX+11,66,NG);dx=-ab*.7;dy=ab*.45
    for i in range(5):l.r(CX-12+i*5,57,CX-11+i*5,58+(1 if ab>1 else 0),BL)
    l.r(CX-14+dx,60+dy,CX+11+dx,66+dy,TE[1]);l.r(CX-14+dx,60+dy,CX+11+dx,60+dy,TE[0]);l.r(CX-14+dx,66+dy,CX+11+dx,66+dy,TE[3]);l.r(CX-4+dx,62+dy,CX+1+dx,63+dy,(250,206,92))
    if ab>1:
        for i in range(5):l.r(CX-11+i*5+dx,58+dy,CX-10+i*5+dx,59+dy,BL)
    l.r(CX-5,38,CX+3,41,TE[3]);l.p([(CX+9,28),(CX+14,25),(CX+14,36),(CX+9,39)],(150,96,24));l.p([(CX-13,28),(CX-9,25),(CX+14,25),(CX+9,28)],(255,226,130));l.r(CX-13,28,CX+9,39,(214,150,44));l.r(CX-11,30,CX+7,37,NG);ojos(l,CX-9,CX,32,s.o,4,3,0)
    if s.atk and s.k>0:lengua(l,s,CX-6+dx,60+dy,30,BL,CR,(130,134,160))
@enemigo('sandia','escupe','pie',(40,120,58),parte=lambda l,f,dx:chorro(l,f,lambda l,x,y,i,k:(l.e(x,y,2,1.6,(40,26,34)),l.px(x-1,y-1,(150,130,140))),9,CX-20,GY-22))
def sandia(l,s):
    l.e(CX,50,21,19,(46,140,66));l.e(CX-3,46,16,13,(92,184,84));
    for i in(-13,-5,4,12):
        for y in range(32,69):
            x=CX+i*math.sqrt(max(0,1-((y-50)/19.5)**2))*1.25+sin(y*.9+i)*1.2;l.r(x,y,x+1,y,(24,92,52))
    l.ln([(CX,31),(CX+2,28),(CX+5,27)],(120,84,44),2)
    m=s.m;l.p([(CX-22,50-3*m),(CX+3,48-3*m),(CX+6,54),(CX+1,59+4*m),(CX-20,58+4*m)],(244,244,222));l.p([(CX-22,51-3*m),(CX+2,50-3*m),(CX+4,54),(CX,57+4*m),(CX-20,57+4*m)],(236,62,70))
    if m>.2:l.p([(CX-22,52-2*m),(CX,52-2*m),(CX+1,54),(CX-3,55+3*m),(CX-19,55+3*m)],NG)
    for i in range(5):l.r(CX-19+i*4.4,51-3*m,CX-18+i*4.4,52-2*m,BL);l.px(CX-17+i*4.4,56+3.6*m,(60,20,30))
    ojos(l,CX-15,CX-4,42-2*m,s.o)
@enemigo('huevos','escupe','pie',(150,128,104),parte=lambda l,f,dx:chorro(l,f,lambda l,x,y,i,k:(l.e(x,y,2.6,3.2,(250,240,222)),l.px(x-1,y-1,(255,255,255)),l.r(x,y+2,x+1,y+2,(220,196,170))),5,CX-18,GY-26,paso=2.6))
def huevos(l,s):
    C=ramp((186,162,132));a=10*s.m
    l.p([(CX-20,42-a),(CX+13,42-a*.4),(CX+19,38-a*.3),(CX-13,38-a)],C[0]);l.p([(CX-20,42-a),(CX+13,42-a*.4),(CX+13,50-a*.2),(CX-20,49-a)],C[1]);l.p([(CX+13,42-a*.4),(CX+19,38-a*.3),(CX+19,47),(CX+13,50-a*.2)],C[3])
    for i in range(3):l.r(CX-17+i*10,38.5-a*(1-i*.2),CX-12+i*10,41-a*(1-i*.2),C[0])
    l.p([(CX-20,49-a),(CX+13,50-a*.2),(CX+13,58),(CX-20,58)],NG)
    ojos(l,CX-16,CX-4,43-a*.75,s.o)
    for i in range(4):l.e(CX-15+i*8.4,56,3.6,5.2,(250,240,222));l.r(CX-16+i*8.4,53,CX-15+i*8.4,54,(255,255,255));l.r(CX-13+i*8.4,57,CX-13+i*8.4,60,(222,200,176))
    l.p([(CX-21,57),(CX+13,57),(CX+11,68),(CX-18,68)],C[1]);l.p([(CX+13,57),(CX+19,54),(CX+17,65),(CX+11,68)],C[3]);l.r(CX-21,57,CX+13,57,C[0])
    for i in range(4):l.e(CX-16+i*8,58,2.8,2,NG);l.r(CX-19+i*8,63,CX-14+i*8,67,C[2])
