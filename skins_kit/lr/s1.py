from kit import *
W=(255,255,255)
def star(l,x,y,r,c,c2=None,n=5,k=.46,t=-math.pi/2):
    l.p([(x+math.cos(t+i*math.pi/n)*(r if i%2==0 else r*k),y+math.sin(t+i*math.pi/n)*(r if i%2==0 else r*k)) for i in range(n*2)],c)
    if c2:l.px(x-1,y-1,c2)
    return l
def dest(l,x,y,r,c):l.r(x-r,y-1,x+r+1,y+1,c);l.r(x-1,y-r,x+1,y+r+1,c);return l
def perla():
    f=Fig(fr('perla'));cet=f.pol([(108,72),(146,72),(146,102),(126,108),(118,146),(106,146),(106,132),(116,108),(110,92)]);cor=f.pol([(62,6),(102,6),(101,26),(97,32),(66,32),(62,24)])
    pelo=f.m((20,50),(.38,1),(.35,1),no=cet|cor)&~f.m(sa=(0,.42),v=(.9,1),box=(50,45,118,100));f.ramp(pelo,R('8a6fc0','b295dc','d8bff0','f0e2fc','ffffff'))
    # puntas aguamarina hacia abajo
    q=pelo&(f.Y>104);f.ramp(q,R('2f86b4','4fb2cc','86d8dc','bff2ea','f0fffa'));q=pelo&(f.Y>92)&(f.Y<=104)&(((f.X//5+f.Y//5)%2)==0);f.ramp(q,R('4a86c0','78b2dc','a8dcec','d0f2f4','f4ffff'))
    v=f.m((310,350),(.25,1),(.3,1));f.ramp(v,R('0c4a6e','14708c','1e98a4','36bfb8','72e2cc'))
    # escamas en la falda
    for y in range(134,158,6):
        for x in range(30,122,8):
            xx=x+(4 if (y//6)%2 else 0)
            for dx,dy in((0,0),(1,1),(2,2),(3,2),(4,2),(5,1),(6,0)):
                X,Y=xx+dx,y+dy
                for a in(0,1):
                    if 0<=X<f.w and Y+a<f.h and v[Y+a,X] and f.lum[Y+a,X]>130:f.a[Y+a,X,:3]=(150,244,214) if dx in(2,3,4) else (84,214,200)
    g=f.m((25,65),(.4,1),(.4,1))&cet;f.ramp(g,R('9c3450','d8566a','f58a86','ffc2ae','fff0e0'))
    z=(cor|f.pol([(110,72),(146,72),(146,102),(126,104),(110,96)]))
    # corona de coral con concha
    f.a[cor&f.op]=0
    pelo2=cor&(f.Y>=24);f.a[cor&(f.Y>=13)&f.op]=(*hx('d8bff0'),255);f.a[cor&(f.Y>=13)&(f.Y<18)&f.op]=(*hx('f0e2fc'),255)
    im0=f.a.copy()
    l=C(f.w,f.h)
    for x0,y0,s in((68,28,-1),(98,28,1)):
        l.ln([(x0,y0),(x0+4*s,y0-10),(x0+3*s,y0-20)],hx('f0586e'),2);l.ln([(x0+4*s,y0-10),(x0+10*s,y0-15)],hx('f0586e'),2);l.ln([(x0+2*s,y0-6),(x0-4*s,y0-13)],hx('d83a58'),2);l.px(x0+3*s,y0-20,hx('ffb0a4'));l.px(x0+10*s,y0-15,hx('ffb0a4'))
    l.r(66,26,101,32,hx('ffd76a'));l.r(66,26,101,28,hx('fff2b4'))
    l.ori();l.p([(83,31),(70,22),(71,13),(77,8),(83,6),(89,8),(95,13),(96,22)],hx('ffb4c8'))
    for a,b in(((83,30),(75,11)),((83,30),(83,8)),((83,30),(91,11))):l.ln([a,b],hx('f07c9e'),1)
    l.ln([(71,14),(77,8),(83,6),(89,8)],hx('ffe6ee'),1);l.ori();f.put(l)
    l=C(f.w,f.h);l.e(83,27,5,5,hx('dfe6ff'));l.e(82,26,3.4,3.4,W);l.ori();f.put(l)
    # cetro: concha con perla
    f.a[f.pol([(108,72),(146,70),(146,102),(128,103),(116,101),(110,94)])]=0;f.put(Image.fromarray(np.where((f.pol([(100,60),(118,86),(118,102),(100,102)])&(fr_np('perla')[...,3]>100)&(f.X<113))[...,None],im0,0).astype(np.uint8)))
    l=C(f.w,f.h);l.p([(129,103),(112,90),(111,79),(118,72),(129,69),(140,72),(147,79),(146,90)],hx('8ee6d8'))
    for a in((116,75),(122,71),(129,70),(136,71),(142,75)):l.ln([(129,101),a],hx('3fb2b4'),1)
    l.ln([(112,80),(118,72),(129,69),(138,71)],hx('e4fff6'),1);l.r(123,100,136,106,hx('f58a86'));l.ori();l.ori();f.put(l)
    l=C(f.w,f.h);l.e(129,88,7,7,hx('cfd8fa'));l.e(128,87,5.4,5.4,W);l.px(131,91,hx('b8c2f0'));l.ori();f.put(l)
    # estrella de mar en el pelo y collar de perlas
    l=C(f.w,f.h);star(l,42,52,9,hx('ff9a5a'));l.e(42,52,2.4,2.4,hx('ffd0a0'));l.ori();f.put(l)
    l=C(f.w,f.h);[l.e(x,y,2.4,2.4,W) for x,y in((68,104),(74,107),(80,108),(86,108),(92,107),(97,104))];f.put(l)
    l=C(f.w,f.h);dest(l,58,24,4,W);dest(l,22,112,3,W);f.put(l);return f.im()
def fr_np(i):return np.array(fr(i))
def solenne():
    f=Fig(fr('solenne'));A0=f.o.copy();piel=f.pol([(66,54),(118,54),(118,98),(84,99),(66,86)]);ves=f.pol([(56,108),(76,100),(84,96),(104,98),(126,110),(126,140),(118,180),(110,188),(48,188),(48,178),(56,146),(44,140),(44,124)])
    man=f.m((0,40),(.15,.45),(.8,1));baston=f.pol([(116,48),(168,48),(168,104),(138,106),(128,150),(122,187),(116,187),(118,172),(126,128),(128,100),(116,92)])
    pelo=f.m((190,260),(0,.35),(.45,1),no=baston&(f.S>.4))&~ves;pelo|=f.m(sa=(0,.12),v=(.7,1),no=ves|piel|man)
    hz=f.pol([(56,100),(76,98),(80,124),(72,122),(60,104)])&f.m((190,260),(0,.35),(.45,1));pelo|=hz
    f.ramp(pelo,R('1c1240','2e1c62','46308c','6a4cb8','9a7ae0'));q=pelo&(f.Y>118);f.ramp(q,R('301454','5a1e7a','8c2f9a','c24ab0','f07cc4'));q=pelo&(f.Y>104)&(f.Y<=118)&(((f.X//5+f.Y//5)%2)==0);f.ramp(q,R('2a1450','44206e','6a3a9a','924cb8','c070d8'))
    ropa=ves&f.op&~pelo&~man&(f.lum>70)&~f.m((25,60),(.42,1))&~baston;f.ramp(ropa,R('120c22','1e1436','2c1e50','40306e','5a489a'))
    oro=f.m((25,60),(.42,1),(.4,1),no=baston);f.ramp(oro,R('a85a24','e08c30','ffc452','ffe99a'))
    st=f.m((10,40),(.3,1),(.2,.75))&baston&(f.Y>100)&(f.lum<150);f.ramp(st,R('241a3c','3e2c66','6a52a0'))
    # sol negro
    sol=f.pol([(112,48),(168,46),(168,102),(140,99),(130,99),(118,93),(118,78)]);f.a[sol&(f.lum>40)&~pelo]=f.a[sol&(f.lum>40)&~pelo]
    ry=f.m((25,60),(.4,1),(.3,1))&sol;f.ramp(ry,R('d8581c','ff9a2e','ffd45a','fff6c0'))
    l=C(f.w,f.h);l.e(140,78,14,14,hx('fff6c0'));l.e(140,78,12,12,hx('ffb03a'));l.e(140,78,10.5,10.5,hx('0c0818'));l.e(137,75,4,3,hx('2a1c4a'));l.px(150,70,W);f.put(l)
    l=C(f.w,f.h);dest(l,150,70,6,W);f.put(l)
    # diadema: luna creciente
    f.a[f.m((25,60),(.35,1),(.4,1),box=(70,30,118,54))]=(*hx('46308c'),255)
    l=C(f.w,f.h);l.ln([(72,42),(84,46),(96,48),(108,46),(118,42)],hx('ffd45a'),2);l.ori();f.put(l)
    l=C(f.w,f.h);l.e(96,40,10,10,hx('ffd45a'));l.e(96,36,8,8,(1,2,3));a=np.array(l.g);a[(a[...,0]==1)&(a[...,1]==2)]=0;l.g=Image.fromarray(a);l.d=ImageDraw.Draw(l.g);l.e(96,38,2.4,2.4,W);l.ori();f.put(l)
    # estrellas en el pelo y en la falda
    l=C(f.w,f.h);[dest(l,x,y,r,c) for x,y,r,c in((52,30,4,W),(112,26,3,hx('ffe99a')),(34,96,3,W),(24,130,4,hx('ffe99a')),(140,132,3,W),(40,150,3,W))];[l.px(x,y,hx('ffe99a')) for x,y in((62,160),(70,172),(80,150),(104,164),(100,150),(66,148),(108,176),(60,116),(66,132))];f.put(l);return f.im()
def hiedra():
    f=Fig(fr('hiedra'));cet=f.pol([(128,48),(168,48),(168,100),(136,112),(130,186),(114,186),(122,130),(128,100)])
    pelo=f.m((70,150),(.12,.5),(.35,1))&~f.pol([(66,104),(110,104),(112,166),(54,166),(62,130)]);pelo|=f.m((70,150),(.12,.42),(.4,1),box=(108,100,152,166))
    u=(f.Y-8)/160
    for y0,y1,Rm in((0,62,R('a83a1a','d8601e','f58a2c','ffb850','ffe08a')),(62,104,R('9a2a1c','cc4a20','ee7228','ffa040','ffd070')),(104,192,R('7a1a22','aa2c22','d84c26','f27a30','ffb050'))):f.ramp(pelo&(f.Y>=y0)&(f.Y<y1),Rm)
    ves=f.m((60,175),(.2,1),(.12,1),box=(52,103,114,170))&~pelo;f.ramp(ves,R('4a1016','7a1a1e','a82a22','d8482a','f58c3a'));
    hj=f.m((70,160),(.42,1),(.12,1),box=(128,46,166,82))
    # flores -> se tapan con hojas de maple y bayas
    fl=f.m((40,140),(.5,1),(.2,1),box=(26,20,82,56));f.ramp(fl,R('6a1a18','b0361e','e8702a'))
    M=["....a....","...aba...",".a.aba.a.",".aaabaaa.","aabababaa",".aabbbaa.","aaaababaa"," .a.b.a. ","....b....","....c...."];M=[r.replace(' ','.') for r in M]
    for x,y,P in((34,34,('e8431f','ffb03a')),(56,20,('ffb52a','fff0a0'))):
        l=C(f.w,f.h);l.mapa(x,y,M,{'a':hx(P[0]),'b':hx(P[1]),'c':hx('7a3a1a')});l.ori();f.put(l)
    l=C(f.w,f.h)
    for x,y in((76,38),(82,33),(82,41)):l.e(x,y,3.2,3.2,hx('d81e3a'));l.px(x-1,y-2,hx('ff9aa4'))
    l.ori();f.put(l)
    f.a[f.m(sa=(0,.6),v=(.6,1),box=(26,84,46,104))&~f.m((70,150),(.12,.5))]=(*hx('ee7228'),255)
    l=C(f.w,f.h);l.mapa(26,84,M,{'a':hx('ffb52a'),'b':hx('fff0a0'),'c':hx('7a3a1a')});l.ori();f.put(l)
    rs=f.pol([(56,100),(76,100),(76,128),(56,128)])&f.m((70,150),(.12,1),(.35,1));f.ramp(rs,R('9a2a1c','cc4a20','ee7228'));rs=f.op&(f.a[...,:3]==f.o[...,:3]).all(-1)&(f.V>.55)&(f.S<.45)&(f.X>28)&(f.X<84)&(f.Y>18)&(f.Y<58);f.a[rs]=(*hx('f58a2c'),255);f.limpia((60,175),(.1,1),no=cet)
    # cuernos de venado
    l=C(f.w,f.h+0)
    for x,s in((62,-1),(112,1)):
        l.ln([(x,20),(x+8*s,10),(x+14*s,2)],hx('9a5a30'),3);l.ln([(x+8*s,10),(x+20*s,12)],hx('9a5a30'),2);l.ln([(x+3*s,14),(x+2*s,4)],hx('9a5a30'),2);l.ln([(x+1*s,17),(x+8*s,8)],hx('d89a5c'),1)
    l.ori();f.put(l,atras=0)
    # farol de calabaza en el bastón
    f.a[f.pol([(131,46),(168,46),(168,82),(136,82),(131,74)])]=0
    l=C(f.w,f.h);l.r(146,48,150,56,hx('4a7a2a'));l.e(148,67,15,11,hx('d8601e'));l.e(148,67,9,11,hx('f58a2c'));l.e(148,67,4,11,hx('ffab3e'));l.p([(139,64),(145,64),(142,60)],hx('fff2a0'));l.p([(151,64),(157,64),(154,60)],hx('fff2a0'));l.p([(139,69),(157,69),(153,74),(143,74)],hx('fff2a0'));l.r(146,69,149,71,hx('ffab3e'));l.ori();l.ori();f.put(l)
    l=C(f.w,f.h);l.ln([(136,84),(141,78)],hx('9a5a30'),3);f.put(l)
    # orilla dorada en la falda
    l=C(f.w,f.h);[l.px(x,y,hx('ffd070')) for x,y in((70,146),(66,154),(88,160),(94,152),(104,150),(108,156),(84,118),(94,114))];f.put(l);return f.im()
def dakota():
    f=Fig(fr('dakota'));som=f.pol([(4,4),(142,4),(142,48),(108,52),(80,52),(50,48),(36,54),(26,64),(4,60)]);laz=f.pol([(98,136),(134,138),(134,186),(108,186),(98,172)]);
    br=f.m((8,40),(.42,1),(.15,1));f.ramp(br&som,R('6a7aa8','a4b4d8','dce6fa','ffffff'));pelo=br&~som&~laz&(f.Y<134);f.ramp(pelo,R('5a1a7a','8c2aa8','c83ec8','f56ad8','ffaef0'))
    cin=f.m((345,12),(.6,1),(.5,1),box=(70,32,108,44));f.ramp(cin,R('12b8e0','5af0ff'))
    cam=f.m((335,12),(.2,1),(.25,1),box=(34,102,112,146))&~f.m((0,40),(.1,.38),(.85,1));f.ramp(cam,R('100c24','1c1640','2a2260','3a3084'));cb=f.op&(f.Y>102)&(f.Y<140)&(f.S<.25)&(f.V>.75)&(f.X>54)&(f.X<96);f.a[cb]=(*hx('5af0ff'),255)
    jn=f.m((190,230),(.2,1),(.3,1));f.ramp(jn,R('8a9ac8','c4d0ee','f0f4ff'));f.ramp(jn&(f.Y>164),R('12b8e0','8af6ff'));bo=br&(f.Y>=172)&~laz;f.ramp(bo,R('5a1a7a','a83ac8','f56ad8'))
    f.limpia((5,40),(.4,1),(.12,.8),no=laz|f.m((0,40),(.1,.5),(.85,1)))
    # lineas de luz del traje
    l=C(f.w,f.h);l.ln([(66,108),(76,118),(86,108)],hx('5af0ff'),1);l.r(75,118,78,136,hx('5af0ff'));l.r(54,150,58,164,hx('f56ad8'));l.r(92,150,95,164,hx('f56ad8'));l.r(38,128,50,131,hx('f56ad8'));l.r(98,128,108,131,hx('f56ad8'));f.put(l,recorte=f.op)
    l=C(f.w,f.h);l.r(60,136,96,142,hx('2a2260'));l.ori();star(l,77,139,6,hx('ffe14d'));f.put(l)
    # estrella y antenas del sombrero
    l=C(f.w,f.h);star(l,88,26,9,hx('ffe14d'));l.px(86,23,W);l.ori();f.put(l);l=C(f.w,f.h);l.ln([(20,44),(34,38),(50,36)],hx('5af0ff'),1);l.ln([(108,44),(122,42),(132,36)],hx('5af0ff'),1);f.put(l,recorte=f.op)
    # lazo de energía
    f.a[laz&~((f.X<108)&(f.Y<152))]=0
    l=C(f.w,f.h);yy,xx=np.mgrid[0:l.gh,0:l.gw]
    for rx,ry,w,c in((15,19,6,'12609a'),(15,19,4,'12b8e0'),(15,19,1.6,'c8fcff')):
        d=np.hypot((xx+.5-114/2)/(rx/2),(yy+.5-163/2)/(ry/2));m=abs(d-1)<w/2/(rx/2)/1.6;a=np.array(l.g);a[m]=(*hx(c),255);l.g=Image.fromarray(a)
    l.d=ImageDraw.Draw(l.g);[l.px(x,y,W) for x,y in((100,156),(127,170),(118,145))];l.ori(hx('14143c'));f.put(l,recorte=~((f.X<110)&(f.Y<150)))
    l=C(f.w,f.h);dest(l,126,148,4,W);dest(l,104,180,3,hx('c8fcff'));f.put(l)
    # visor levantado
    return f.im()
L1=dict(perla=perla,solenne=solenne,hiedra=hiedra,dakota=dakota)
def hoja(L,out,z=5):
    I=[(fr(k),fn()) for k,fn in L.items()];o=Image.new('RGB',(sum(b.width for _,b in I)*z+10*len(I),2*0+I[0][1].height*z),(96,104,126));x=0
    for a,b in I:q=b.resize((b.width*z,b.height*z),0);o.paste(q,(x,0),q);x+=q.width+10
    o.save(out);print(o.size)
if __name__=='__main__':
    K=sys.argv[1].split(',');hoja({k:L1[k] for k in K},'/tmp/sk/o1.png',int(sys.argv[2]) if len(sys.argv)>2 else 5)
