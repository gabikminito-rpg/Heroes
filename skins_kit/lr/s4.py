from kit import *
from s1 import star,dest,W
from s2 import ero,dil,dentro,pinta_pelo,rosa
def lienza():
    f=Fig(fr('lienza'));boi=f.pol([(96,2),(200,2),(200,38),(150,38),(136,44),(126,54),(96,60)]);am=f.m((25,48),(.5,1),(.5,1));f.ramp(am&boi,R('3a1a6e','5a2aa8','8246dc','b07aff'))
    cara=f.pol([(134,58),(186,56),(188,100),(140,100)]);mano=f.pol([(196,102),(222,102),(222,124),(200,126)])|f.pol([(112,140),(130,138),(130,158),(112,158)]);cuello=f.pol([(142,98),(160,98),(158,110),(144,110)]);pin=f.pol([(196,96),(236,62),(254,64),(250,86),(214,112),(204,110)])
    pelo=f.m((14,58),(.12,1),(.45,1),box=(90,38,204,126))&~boi&~cara&~mano&~cuello&~pin&~f.pol([(130,102),(200,104),(200,140),(128,140)]);f.ramp(pelo,R('0e6a8a','14a4b4','3adcd0','a4fff0'));q=pelo&(f.Y>84);f.ramp(q,R('a01e78','e03aa4','ff7ac8','ffc4ea'))
    cam=f.m((20,48),(.42,1),(.4,1),box=(104,100,204,152))&~mano&~pin&~pelo;f.ramp(cam,R('16121e','262032','3a3248'));bl=f.m(sa=(0,.2),v=(.75,1),box=(122,104,182,132))&~f.pol([(150,120),(94,120),(94,154),(152,154)]);f.ramp(bl,R('e03aa4','ff7ac8'))
    lib=f.pol([(100,120),(152,120),(152,152),(100,152)])&f.m(sa=(0,.15),v=(.7,1));f.ramp(lib,R('201a2c','2e2640'))
    f.ramp(f.m((0,360),(0,1),(0,.3),box=(134,142,186,158))&(f.lum>18),R('5a2aa8','8246dc'));z=f.m(sa=(0,.2),v=(.6,1),box=(128,158,182,184));f.ramp(z,R('c8c0e0','ffffff'))
    f.limpia((14,62),(.14,1),(.12,1),no=cara|mano|cuello|pin|f.pol([(186,58),(240,58),(240,82),(186,82)]))
    # trazo y pincel de neón
    tr=f.m((30,90),(0,.4),(.35,1),box=(186,60,238,80))&~pin;f.ramp(tr,R('5cd81e','b4ff4a','f0ffd0'));pc=pin&f.m((300,360),(.2,1),(.1,.7));f.ramp(pc,R('5cd81e','9cff3a','e4ffb4'));f.ramp(pin&f.m((10,50),(.35,1),(.3,1)),R('2a2438','4a405e','7a6c98'))
    def spl(l,x,y,r,c):
        l.e(x,y,r,r*.9,hx(c));[l.e(x+math.cos(a)*r*1.35,y+math.sin(a)*r*1.25,r*.3,r*.3,hx(c)) for a in(.4,1.9,3.3,4.6,5.5)];l.r(x-1,y,x+1,y+r*1.9,hx(c));return l
    l=C(f.w,f.h);spl(l,152,20,8,'ff4ab8');spl(l,176,26,5,'9cff3a');spl(l,124,30,6,'3adcd0');f.put(l,recorte=dil(am&boi,2))
    l=C(f.w,f.h);spl(l,112,132,6,'9cff3a');spl(l,140,140,6,'ff4ab8');spl(l,136,126,3,'3adcd0');f.put(l,recorte=lib)
    l=C(f.w,f.h);spl(l,166,136,5,'9cff3a');spl(l,192,120,3.4,'3adcd0');f.put(l,recorte=cam|bl)
    l=C(f.w,f.h);[l.e(x,y,r,r,hx(c)) for x,y,r,c in((246,94,2.4,'9cff3a'),(240,102,1.6,'9cff3a'),(228,58,2,'b4ff4a'),(252,58,1.6,'f0ffd0'))];f.put(l,atras=1)
    l=C(f.w,f.h);l.e(180,84,2,2,hx('ff4ab8'));l.e(184,88,1.2,1.2,hx('9cff3a'));f.put(l,recorte=cara);return f.im()
def atena():
    f=Fig(fr('atena'));oro=f.m((28,52),(.42,1),(.4,1));f.ramp(oro,R('232a6a','36409a','5464cc','8ea4f4'))
    pelo=f.m((262,300),(.2,1),(.25,1));f.ramp(pelo,R('9aa2c8','cdd4ee','ffffff'));plu=f.m((180,240),(0,.4),(.6,1),box=(36,20,120,72))|f.m(sa=(0,.2),v=(.8,1),box=(60,20,120,46));f.ramp(plu,R('4a3a2c','8a6a48','caa878','f4e0b8'))
    fal=f.m(sa=(0,.32),v=(.6,1),box=(56,160,120,204));f.ramp(fal,R('141a4a','20296a','32409a'));cap=f.m((200,230),(.45,1),(.3,1));f.ramp(cap,R('c8902a','ffd45a','fff0a8'))
    l=C(f.w,f.h);[dest(l,x,y,r,hx(c)) for x,y,r,c in((82,178,2,'fff0a8'),(98,186,3,'ffffff'),(74,192,1,'ffffff'),(108,176,1,'fff0a8'),(90,196,1,'fff0a8'))];f.put(l,recorte=fal)
    f.limpia((28,60),(.3,1),(.2,1),no=plu|cap|f.m((10,40),(.1,.42),(.8,1)))
    # yelmo de búho: orejas, ojos y pico
    l=C(f.w,f.h);l.p([(60,64),(52,40),(72,54)],hx('5464cc'));l.p([(112,54),(130,42),(122,66)],hx('5464cc'));l.p([(60,60),(56,48),(66,55)],hx('caa878'));l.p([(116,56),(126,48),(121,62)],hx('caa878'));l.ori();f.put(l)
    for x in(80,106):l=C(f.w,f.h);l.e(x,68,10,10,hx('fff0a8'));l.e(x,68,7.6,7.6,hx('ffc02e'));l.e(x+1,68,4.4,4.8,hx('1a1430'));l.px(x-2,65,W);l.ori();f.put(l)
    l=C(f.w,f.h);l.p([(88,72),(98,72),(93,84)],hx('ff9a3a'));l.px(91,73,hx('ffd49a'));l.ori();f.put(l)
    # luna en el pecho
    l=C(f.w,f.h);l.e(93,154,6,6,hx('ffd45a'));l.e(96,152,5,5,(1,2,3));a=np.array(l.g);a[(a[...,0]==1)&(a[...,1]==2)]=0;l.g=Image.fromarray(a);f.put(l)
    l=C(f.w,f.h);[dest(l,x,y,r,hx(c)) for x,y,r,c in((34,60,2,'fff0a8'),(140,70,3,'ffffff'),(24,120,2,'fff0a8'),(142,150,2,'fff0a8'))]
    f.put(l,atras=1);return f.im()
def _x():pass
def lubu():
    f=Fig(fr('lubu'));q=dentro(f,[(20,66),(66,60),(126,60),(146,150),(146,194),(118,196),(114,150),(66,148),(66,176),(50,200),(20,190)],3,72);q&=~f.pol([(66,92),(124,92),(124,148),(66,148)])&~f.pol([(48,148),(130,148),(130,228),(56,228),(56,194),(46,176)])
    q|=dentro(f,[(66,66),(120,66),(122,94),(66,94)],2,110)|(f.pol([(40,70),(140,70),(140,100),(40,100)])&f.m(sa=(0,.2),v=(.3,.6)));pinta_pelo(f,q,R('8a94a8','b8c4d0','dfe8ec','ffffff'),vet=1.2)
    rj=f.m((345,12),(.5,1),(.25,1));f.ramp(rj,R('0a4a3a','108a5e','22c284','7af0b4'));met=f.m(sa=(0,.22),v=(.32,1),box=(44,150,132,226))&~q;f.ramp(met,R('8a5a1a','d89a2e','ffd45a','fff4c0'))
    or2=f.m((28,48),(.3,.75),(.5,1))&~f.m((18,34),(.1,.42),(.85,1));f.ramp(or2&(f.Y>150),R('c8862a','ffd45a','fff0a8'))
    # cuernos de dragón y perla
    for s_ in(-1,1):
        X=88;l=C(f.w,f.h);l.p([(X+s_*12,62),(X+s_*22,46),(X+s_*20,30),(X+s_*28,38),(X+s_*36,30),(X+s_*32,48),(X+s_*24,66)],hx('ffd45a'));l.ln([(X+s_*16,60),(X+s_*24,48),(X+s_*22,36)],hx('fff4c0'),1);l.ori();f.put(l)
    l=C(f.w,f.h);l.p([(72,68),(76,54),(88,48),(100,54),(104,68)],hx('d89a2e'));l.p([(76,66),(80,56),(88,51),(96,56),(100,66)],hx('ffd45a'));l.ori();l.e(88,60,5.4,5.4,hx('22c284'));l.px(86,57,hx('d8ffe8'));f.put(l)
    # escamas de jade en la falda
    l=C(f.w,f.h)
    for x,y in((84,198),(92,198),(88,204),(96,204),(68,200),(110,200)):l.ln([(x-3,y-1),(x,y+1),(x+3,y-1)],hx('7af0b4'),1)
    f.put(l,recorte=rj)
    l=C(f.w,f.h);NU=["..ww...ww..",".wwwwwwwww.","wwggwwggwww",".wwwwwwwww."]
    for x,y in((4,196),(136,206)):l.mapa(x,y,NU,{'w':hx('c8ffe4'),'g':hx('7af0b4')})
    l.ori(hx('0a4a3a'));f.put(l,atras=1);return f.im()
def kagura():
    f=Fig(fr('kagura'));par=f.m((290,335),(.3,1),(.3,1));f.ramp(par,R('b8481a','e8842a','ffb83a','ffe07a'))
    pel=f.m((8,28),(.45,1),(.45,1),box=(120,44,206,134));f.ramp(pel,R('3a1440','5e2060','8a3482','b8569e'));f.limpia((8,30),(.4,1),(.2,1),no=f.m((0,45),(.05,.42),(.8,1))|(f.Y>126))
    ves=f.m((345,12),(.55,1),(.4,1),box=(120,126,190,196));f.ramp(ves,R('10163e','1c2662','2e3c92'));bor=f.m((38,56),(.5,1),(.6,1),box=(120,126,192,196));f.ramp(bor,R('ffc02e','ffe88a'))
    pom=f.m((345,12),(.5,1),(.4,1))&~ves&(f.Y<104);f.ramp(pom,R('d8701c','ffa02e','ffd45a'))
    l=C(f.w,f.h)
    for x,y in((172,156),(158,174),(174,180)):
        for a in range(6):l.r(x+math.cos(a*1.047)*4.6-1,y+math.sin(a*1.047)*4.6-1,x+math.cos(a*1.047)*4.6+1,y+math.sin(a*1.047)*4.6+1,hx('ff8a3a'))
        l.r(x-1,y-1,x+1,y+1,hx('ffe88a'))
    f.put(l,recorte=ves)
    # ribete dorado de la sombrilla y farolitos colgando
    l=C(f.w,f.h);l.ln([(84,104),(88,84),(94,66),(104,50),(118,38),(136,28)],hx('c8242a'),2);f.put(l,recorte=par)
    for x,y in((92,122),(110,122)):
        l=C(f.w,f.h);l.ln([(x,y-14),(x,y-8)],hx('ffd45a'),1);l.r(x-4,y-9,x+5,y-6,hx('ffd45a'));l.e(x,y,8,7,hx('e0342a'));l.e(x,y,5,7,hx('ff7a3a'));l.e(x,y,2.4,6,hx('ffe88a'));l.r(x-4,y+6,x+5,y+8,hx('ffd45a'));l.r(x-1,y+9,x+1,y+15,hx('ffc02e'));l.ori();f.put(l)
    # flor dorada en el pelo
    l=C(f.w,f.h);[l.e(188+math.cos(a)*5,60+math.sin(a)*5,3.6,3.6,hx('ffd45a')) for a in(0,1.26,2.5,3.77,5)];l.e(188,60,2.6,2.6,hx('e0342a'));l.ori();f.put(l)
    l=C(f.w,f.h)
    for x,y,c in((200,30,'ffd45a'),(214,50,'ff7a4a'),(76,60,'ffd45a'),(206,120,'ffb07a'),(100,150,'ffd45a')):dest(l,x,y,2,hx(c))
    for x,y in((222,20),):[l.px(x+math.cos(a)*r,y+math.sin(a)*r,hx(c)) for a in[i*math.pi/5 for i in range(10)] for r,c in((6,'ffe88a'),(11,'ff7a4a'))]
    f.put(l,atras=1);return f.im()
L4=dict(lienza=lienza,atena=atena,lubu=lubu,kagura=kagura)
def hoja4(L,out,z):
    I=[]
    for k,fn in L.items():b=fn();I.append(b.crop(b.getbbox()))
    o=Image.new('RGB',(sum(b.width for b in I)*z+10*len(I),max(b.height for b in I)*z),(96,104,126));x=0
    for b in I:q=b.resize((b.width*z,b.height*z),0);o.paste(q,(x,o.height-q.height),q);x+=q.width+10
    o.save(out);print(o.size)
if __name__=='__main__':
    K=sys.argv[1].split(',');hoja4({k:L4[k] for k in K},'/tmp/sk/o4.png',int(sys.argv[2]))
