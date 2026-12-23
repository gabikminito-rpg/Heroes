from kit import *
from s1 import star,dest,W,hoja
from PIL import ImageFilter
def ero(q,n=4):   # quita n pixeles de la orilla de una máscara
    im=Image.fromarray((q*255).astype(np.uint8));return np.array(im.filter(ImageFilter.MinFilter(n*2+1)))>0
def dil(q,n=1):im=Image.fromarray((q*255).astype(np.uint8));return np.array(im.filter(ImageFilter.MaxFilter(n*2+1)))>0
def dentro(f,pol,n=4,lum=62,no=None):   # pelo oscuro sin su contorno; ajustado a celdas de 5
    q=f.pol(pol)&f.op&(f.lum<lum)
    if no is not None:q&=~no
    return ero(q,n)
def pinta_pelo(f,q,C,sub=(0,0),vet=1):   # pelo negro -> claro, con mechones por celdas
    cx=(f.X-sub[0])//5;cy=(f.Y-sub[1])//5;n=((cx*7+cy*3)%5)/5*.22+np.sin(cx*1.3+cy*.35)*.13
    L=f.lum/60*.5;u=np.clip(L*.9+.34+n*vet-(f.Y-20)/420,0,.999);f.a[q,:3]=np.array(C)[(u*len(C)).astype(int)][q]
def rosa(l,x,y,r,a='a01030',b='e0304e',c='ff8a94'):
    l.e(x,y,r,r,hx(a));l.e(x-1,y-1,r*.72,r*.68,hx(b));l.ln([(x-r*.5,y),(x,y-r*.45),(x+r*.45,y),(x,y+r*.35),(x-1,y)],hx(a),1);l.px(x-r*.4,y-r*.5,hx(c));return l
def aramis():
    f=Fig(fr('aramis'));esp=f.pol([(98,134),(122,134),(130,186),(118,188),(100,156)])
    plu=f.m(sa=(0,.2),v=(.55,1),box=(4,8,56,44));f.ramp(plu,R('5a0a1e','9a1430','d82a48','ff6a78'))
    som=f.m((205,240),(.4,1),(.2,1),box=(4,14,144,82));f.ramp(som,R('140e1a','221828','36283e','504058'))
    pelo=f.m((5,30),(.45,1),(.2,.85))&~f.m((5,34),(.3,1),(.1,1),box=(46,132,122,188))&~f.pol([(60,106),(98,106),(98,170),(60,170)]);f.ramp(pelo,R('4a0c20','7e1630','b82844','e4505e','ff9a92'))
    tab=f.m((205,240),(.35,1),(.2,1),box=(44,106,104,172));f.ramp(tab,R('16101c','261a2c','3a2a42'))
    mg=f.m(sa=(0,.2),v=(.55,1),box=(38,108,112,146));f.ramp(mg,R('5a0a1e','8e1430','c8284a','ee5a6a'));cu=f.m(sa=(0,.2),v=(.6,1),box=(70,104,92,118));f.ramp(cu,R('d8ccd8','ffffff'))
    bo=f.m((0,34),(.3,1),(.12,.6),box=(48,132,106,188))&~esp;f.ramp(bo,R('2a1420','4a2030','74303e'))
    # hoja carmesí y rosa en la guarda
    ho=f.m(sa=(0,.35),v=(.3,1))&esp&(f.Y>150);f.ramp(ho,R('7a1230','d83a58','ffb0b4','ffffff'))
    # espinas doradas en el sombrero y rosas
    l=C(f.w,f.h);l.ln([(28,52),(44,46),(58,42),(74,40),(94,40),(110,40),(128,44)],hx('e8b040'),1);[l.px(x,y,hx('e8b040')) for x,y in((40,45),(52,41),(66,38),(84,38),(102,38),(120,40))];f.put(l,recorte=som)
    l=C(f.w,f.h);l.p([(56,44),(46,50),(50,40)],hx('3a7a3a'));l.p([(72,42),(84,48),(76,36)],hx('3a7a3a'));rosa(l,62,38,10);l.ori();f.put(l)
    l=C(f.w,f.h);rosa(l,46,46,6,'7a0e28','c0243e');l.ori();f.put(l)
    l=C(f.w,f.h);rosa(l,108,147,6);l.ori();f.put(l)
    l=C(f.w,f.h);rosa(l,80,112,5);l.ori();f.put(l)
    l=C(f.w,f.h);dest(l,122,176,3,W);[l.p([(x,y),(x+4,y-2),(x+7,y+1),(x+3,y+3)],hx(c)) for x,y,c in((30,158,'d82a48'),(134,160,'ff6a78'),(126,104,'d82a48'))];f.put(l);return f.im()
def sakura():
    f=Fig(fr('sakura'));som=f.pol([(60,34),(96,34),(162,80),(162,96),(138,94),(88,72),(62,54)]);pin=f.pol([(62,4),(96,4),(96,32),(70,32)]);flo=f.pol([(46,20),(78,24),(78,42),(66,52),(46,46)])&f.m((320,360),(.15,1),(.5,1))
    s=som&f.m((320,365),(.12,1),(.4,1))|som&f.m((0,20),(.12,1),(.5,1));f.ramp(s,R('1c2a6a','2a4296','3e62c0','dfeaff'),g=.8)
    f.ramp(f.pol([(46,20),(78,24),(78,42),(66,52),(46,46)])&f.m((0,360),(.05,1),(.5,1))&~pin,R('8a1420','c8202c','f04a3a','ffd9c0'))
    km=f.pol([(24,104),(74,104),(96,116),(96,164),(76,172),(22,172),(8,146)]);man=f.pol([(12,144),(26,144),(26,158),(12,158)])|f.pol([(80,118),(98,118),(98,134),(80,134)])|f.pol([(38,168),(66,168),(66,178),(38,178)])
    ob=f.pol([(32,124),(72,124),(72,142),(48,143),(47,156),(32,154)]);r=km&~ob&~man&f.op&(f.lum>70)
    ro=r&((f.H>=310)|(f.H<=12))&(f.S>.12);f.ramp(ro,R('141e52','20327c','2e4aa4','4a70cc'));bl=r&~ro&(f.V>.7);am=bl&(f.S>.35);f.ramp(bl&~am,R('b8d0f4','eaf4ff','ffffff'));f.a[am]=(*hx('ffb52a'),255)
    f.ramp(ob&f.m((330,15),(.5,1),(.2,1)),R('a8641c','dc9a30','ffcf5e','fff0ae'));f.a[ob&f.m((20,60),(.4,1),(.5,1))]=(*hx('c8202c'),255)
    f.ramp(f.m((335,15),(.5,1),(.3,1),box=(34,174,76,188)),R('101834','1c2a5a','ffcf5e'))
    # pelo negro con brillo azul
    q=dentro(f,[(4,8),(64,8),(64,40),(84,60),(92,72),(92,116),(4,116)],3,58);q&=~f.pol([(32,66),(80,66),(80,108),(32,108)]);f.a[q&(abs(f.Y-58)<3)&((f.X//5)%3!=0)]=(*hx('5a7ac4'),255)
    # olas y koi en la sombrilla
    KOI=["....rr....",".rrwwrrr..","rwkwwrrwwt",".rrwwwrwt.","....rr..tt"]
    def koi(l,x,y,fl=0):l.mapa(x,y,["...rrr....t","..wwrrww.tt",".wkwwrrwwt.","wwwwwwrrwt.",".wwrrwwww.t","..ff.ff..tt"],{'r':hx('f0442e'),'w':hx('fff6ea'),'k':hx('201828'),'t':hx('ffb0a0'),'f':hx('ffb0a0')},fl)
    l=C(f.w,f.h);koi(l,120,62);l.ori(hx('16205a'));f.put(l,recorte=dil(s,2));l=C(f.w,f.h);koi(l,84,46,1);l.ori(hx('16205a'));f.put(l,recorte=dil(s,2))
    l=C(f.w,f.h)
    for x,y in((24,132),(54,152),(64,164),(28,160),(84,148)):
        [l.e(x,y,a,a*.8,hx(c)) for a,c in((6,'eaf4ff'),(4.4,'2e4aa4'),(2.8,'eaf4ff'),(1.4,'2e4aa4'))]
    f.put(l,recorte=ro|bl);l=C(f.w,f.h);koi(l,50,152);l.ori(hx('141e52'));f.put(l,recorte=km&~ob&~man&f.op)
    l=C(f.w,f.h);[dest(l,x,y,r,hx('bfe0ff')) for x,y,r in((152,64,3),(104,100,2))];[l.e(x,y,2.6,2.6,hx('8ad0ff')) for x,y in((136,108),(146,100),(128,116))];f.put(l);return f.im()
def marea():
    f=Fig(fr('marea'));pan=f.m((340,15),(.45,1),(.3,1),box=(30,6,160,64))
    q=dentro(f,[(4,30),(160,30),(160,166),(116,152),(108,104),(74,104),(66,148),(44,150),(4,148)],3,64);q&=~f.pol([(66,54),(118,46),(120,106),(72,106)])&~pan&~f.pol([(56,104),(120,104),(120,150),(50,150)])
    oj=f.pol([(69,64),(82,64),(82,83),(69,83)])|f.pol([(102,64),(116,64),(116,83),(102,83)]);q|=dentro(f,[(60,42),(126,42),(126,68),(60,68)],1,60,no=oj)|dentro(f,[(112,60),(134,60),(134,152),(118,152),(112,104)],2,60,no=oj);q|=dentro(f,[(100,104),(126,100),(128,118),(108,112)],2,60)
    pinta_pelo(f,q,R('0e5a60','168a86','2cbfa8','6ae8c4','c8ffe4'))
    f.ramp(pan,R('16323e','2a5866','3f7c86'))
    ch=f.m((5,30),(.3,1),(.15,.8),box=(66,100,110,142));f.ramp(ch,R('0e1c2e','182e44','26485e'));cm=f.m((0,60),(0,.35),(.6,1),box=(44,106,120,146))&~f.m((5,35),(.2,.4),(.9,1),box=(50,138,120,152))&~f.pol([(74,100),(96,100),(96,112),(78,112)]);f.ramp(cm,R('6aa8b0','a8dcd8','e4fff4'))
    pn=f.m((210,270),(.05,1),(.1,.4),box=(62,136,112,170));f.ramp(pn,R('1a1230','2a1e4a','3c2c66'));bo=f.m((0,34),(.3,1),(.15,.7),box=(54,140,118,188))&~f.pol([(36,140),(62,140),(62,166),(36,166)]);f.ramp(bo,R('10242e','1c3e48','2e6068'))
    oro=f.m((38,60),(.6,1),(.5,1));f.ramp(oro,R('8a6a1a','d8b03a','ffe88a'));sab=f.m(sa=(0,.25),v=(.4,1),box=(6,152,54,188));f.ramp(sab,R('14a08a','4af0c0','c8ffe8','ffffff'))
    # abrigo roto: hombreras
    l=C(f.w,f.h);l.p([(58,110),(72,106),(74,116),(60,122)],hx('26485e'));l.p([(104,106),(116,110),(118,120),(104,116)],hx('26485e'));l.ln([(60,120),(73,115)],hx('d8b03a'),1);l.ln([(105,115),(117,119)],hx('d8b03a'),1);l.ori();f.put(l)
    # sombrero de capitana
    l=C(f.w,f.h);l.p([(24,46),(30,24),(44,30),(58,12),(80,6),(104,8),(120,18),(130,30),(146,22),(150,44),(128,50),(88,44),(50,50)],hx('16323e'));l.p([(58,14),(80,8),(104,10),(118,20),(100,18),(74,18)],hx('2a5866'));l.ln([(26,45),(50,48),(88,42),(128,48),(149,43)],hx('4af0c0'),2);l.ori();l.ori();f.put(l)
    CAL=[".wwwww.","wwwwwww","wkkwkkw","wkkwkkw","wwwkwww",".wwwww.",".w.w.w."];l=C(f.w,f.h);l.ln([(74,40),(102,22)],hx('c8ffe8'),1);l.ln([(74,22),(102,40)],hx('c8ffe8'),1);l.mapa(81,20,CAL,{'w':hx('eafff4'),'k':hx('0a1a22')});l.ori(hx('0a1a22'));f.put(l)
    l=C(f.w,f.h);l.p([(120,22),(128,4),(142,2),(136,12),(148,12),(134,24)],hx('4af0c0'));l.ln([(122,22),(132,8)],W,1);l.ori();f.put(l)
    # fuegos fatuos
    l=C(f.w,f.h)
    for x,y,s_ in((22,152,1),(140,158,1.2),(152,72,.9)):l.p([(x-5*s_,y),(x-3*s_,y-7*s_),(x,y-13*s_),(x+3*s_,y-6*s_),(x+5*s_,y),(x,y+4*s_)],hx('2cbfa8'));l.p([(x-2.6*s_,y),(x,y-7*s_),(x+2.6*s_,y),(x,y+2*s_)],hx('d8fff0'))
    f.put(l,atras=1);l=C(f.w,f.h);dest(l,18,184,3,W);dest(l,46,162,3,W);f.put(l);return f.im()
def pixie():
    f=Fig(fr('pixie'));ves=f.pol([(66,102),(90,108),(98,118),(114,116),(126,102),(130,112),(118,130),(138,152),(130,172),(66,174),(64,162),(84,132),(82,118),(68,114)]);cor=f.pol([(36,14),(150,14),(150,42),(100,48),(82,50),(48,52),(36,44)]);ala=f.m((150,195),(.05,.32),(.85,1),no=cor)|(f.m((160,190),(.05,.6),(.5,1),box=(6,62,48,116))&~f.pol([(14,70),(52,62),(52,74),(20,84)]));piel=f.m((5,30),(.1,.45),(.85,1))
    var=f.pol([(144,54),(188,54),(188,100),(160,102),(138,142),(128,142),(150,96)])
    flores=cor&f.op&~f.m((110,185),(.15,.62),(.35,1));pelo=f.op&~ves&~piel&~ala&~var&f.m((90,190),(.08,.75),(.28,1),no=flores);gr=f.m(sa=(0,.12),v=(.5,.9),no=ves|ala|var|cor|piel);pelo|=gr
    f.ramp(pelo,R('a82a6a','d84a8e','ff78b0','ffa8cc','ffe0ec'));f.ramp(ala,R('b48af0','d8b4ff','f4e2ff','ffffff'))
    v=ves&f.op&~piel&(f.lum>46);f.ramp(v&(f.Y<132),R('a81e3a','e03a50','ff7a80','ffc0b8'));q=v&(f.Y>=132);f.ramp(q,R('e0a0a8','ffd8d8','fff4ee','ffffff'));
    bo=f.m((60,130),(.3,1),(.15,1),box=(74,168,124,188));f.ramp(bo,R('3a1a14','6a3420','a05a34'))
    f.limpia((50,185),(.1,1),(.1,1),no=ala|piel)
    # quitar corona de flores y poner dulces
    f.a[flores]=(*hx('ffa8cc'),255);f.a[flores&(f.Y<16)]=0;f.a[(f.X<52)&(f.Y<50)]=0;f.a[(f.X>139)&(f.Y<27)]=0;f.a[(f.X>146)&(f.Y<40)]=0;f.a[flores&(f.X>140)]=0
    l=C(f.w,f.h);l.p([(48,42),(60,30),(80,24),(104,22),(126,26),(142,34),(142,40),(122,34),(98,31),(74,34),(54,47)],W);[l.e(x,y,5,4,W) for x,y in((54,42),(64,36),(76,32),(90,30),(104,29),(118,31),(132,36))];f.put(l,recorte=dil(ero(f.op,3),1))
    l=C(f.w,f.h);l.e(68,34,11,10,hx('ff8ac0'));l.e(68,33,9,7,hx('ffb4d8'));l.e(68,35,3.4,3,hx('c88a50'));[l.r(x,y,x+3,y+2,hx(c)) for x,y,c in((61,30,'5af0ff'),(69,27,'ffe14d'),(75,33,'8af07a'),(62,38,'ffe14d'),(73,39,'5af0ff'))];l.ori();f.put(l)
    l=C(f.w,f.h);l.p([(96,24),(102,20),(109,24),(110,31),(102,39),(95,31)],hx('e8283e'));[l.px(x,y,hx('ffe99a')) for x,y in((100,26),(105,28),(101,32))];l.r(98,18,107,22,hx('5ac04a'));l.ori();f.put(l)
    l=C(f.w,f.h);l.e(126,30,6,6,hx('7ad8ff'));l.px(123,27,W);l.p([(118,26),(114,23),(114,33),(118,32)],hx('b0ecff'));l.p([(133,28),(138,26),(137,36),(132,33)],hx('b0ecff'));l.ori();f.put(l)
    # paleta en espiral
    f.a[f.pol([(142,52),(188,52),(188,100),(164,100),(158,92),(142,92)])&(f.o[...,3]>0)&~ala&~pelo]=0
    l=C(f.w,f.h);yy,xx=np.mgrid[0:l.gh,0:l.gw];X,Y=166/2,76/2;d=np.hypot(xx+.5-X,yy+.5-Y);t=np.arctan2(yy+.5-Y,xx+.5-X);k=((t/(2*math.pi)*3+d/7.5)%1);a=np.array(l.g);m=d<=9.6;a[m]=(*hx('ff4a7a'),255);a[m&(k<.5)]=(255,255,255,255);a[m&(k>.86)]=(*hx('ffb0c8'),255);l.g=Image.fromarray(a);l.d=ImageDraw.Draw(l.g);l.ori();l.ori();f.put(l)
    l=C(f.w,f.h);l.ln([(161,96),(140,134)],hx('fff4ee'),2);l.ln([(162,97),(142,133)],hx('d8a8b8'),1);l.ori();f.put(l,recorte=~f.pol([(120,114),(146,114),(146,130),(120,130)]))
    l=C(f.w,f.h);l.p([(154,98),(164,94),(172,100),(163,100),(160,106)],hx('7ad8ff'));l.ori();f.put(l)
    l=C(f.w,f.h);[l.r(x,y,x+2,y+4,hx(c)) for x,y,c in((78,150,'ff78b0'),(88,142,'7ad8ff'),(98,154,'ffd23f'),(108,146,'ff78b0'),(118,150,'7ad8ff'),(76,162,'ffd23f'),(104,164,'7ad8ff'),(124,160,'ff78b0'))];l.ln([(84,133),(98,130),(114,132)],hx('e8283e'),2);f.put(l,recorte=v)
    l=C(f.w,f.h);dest(l,176,66,3,W);dest(l,16,72,3,W);dest(l,40,150,3,W);f.put(l);return f.im()
L2=dict(aramis=aramis,sakura=sakura,marea=marea,pixie=pixie)
if __name__=='__main__':
    K=sys.argv[1].split(',');hoja({k:L2[k] for k in K},'/tmp/sk/o2.png',int(sys.argv[2]) if len(sys.argv)>2 else 5)
