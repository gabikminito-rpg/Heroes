# piezas chicas de cada titan, dibujadas a su tamaño: proyectil (64x64, 8 cuadros), icono del truco (36x36), objeto gigante del ataque especial, cara y portada del tomo
import sys,json,os
from g_sr import *
from multiprocessing import Pool
OUT='/home/claude/titan/juego/a'; os.makedirs(OUT,exist_ok=True); SN=math.sin; TG=TAU
ORB=lambda pal:lambda p,i:(p.vol(p.disc(0,0,15),pal,3),p.put(p.disc(-5,-5,4,3),'#ffffff'),[p.put(p.disc(math.cos(a+i*.785)*21,SN(a+i*.785)*21,2.4),pal[0]) for a in(0,2.1,4.2)])
def flecha_(p,pal,pt=None,pl=RJ,L=27):   # apunta a la izquierda
    q=p.taper([(L,0),(-L+8,0)],(3.4,3.4)); p.vol(q,WD,1); q=p.poly([(-L,0,c),(-L+14,-7.5,c),(-L+11,0,c),(-L+14,7.5,c)]); p.vol(q,pt or pal,1); [p.vol(p.poly([(L-10,0,c),(L-3,f*8,c),(L+4,f*8,c),(L-2,0,c)]),pl,1) for f in(-1,1)]
def lanza_(p,pal,mg=WD,L=29):
    q=p.taper([(L,0),(-L+12,0)],(4.4,4.4)); p.vol(q,mg,1); q=p.poly([(-L,0,c),(-L+12,-7,c),(-L+20,0,c),(-L+12,7,c)]); p.vol(q,pal,1); q=p.disc(-L+20,0,3.4); p.vol(q,GO,1)
def moneda(p,i,pal=GO,r=15):
    k=abs(math.cos(i/8*math.pi*2)); rx=max(2.6,r*k); p.vol(p.disc(0,0,rx,r),pal,2)
    if k>.45: p.put(p.disc(0,0,rx*.62,r*.62),pal[2]); p.put(p.disc(0,0,rx*.42,r*.42),pal[0])
def pelota(p,pal,i=0): p.vol(p.disc(0,0,16),pal,3); q=p.disc(0,0,16); p.put(p.taper([(-16,-3),(0,3),(16,-3)],(5,6,5)),BLA[1],q); p.put(p.disc(-6,-7,4,3),'#ffffff',q)
def papel(p,a=0): 
    with p.tf((0,0),a): m=p.poly([(-13,-17,c),(13,-17,c),(13,17,c),(-13,17,c)]); p.vol(m,CR,1); [p.put(p.line([(-8,y),(8,y)]),CR[3],m) for y in(-10,-4,2,8)]
def llama_(p,k=1.,pal=('#fff4b0','#ffb43a','#f0541c','#6a1804')): m=p.poly([(0,-22*k),(9*k,-6*k),(13*k,4*k),(8*k,16*k),(0,19*k),(-8*k,16*k),(-13*k,3*k),(-6*k,-4*k)]); p.vol(m,pal,2); q=p.poly([(0,-6*k),(6*k,6*k),(3*k,15*k),(-3*k,15*k),(-6*k,6*k)]); p.put(q,pal[0],m)
def barril_(p,k=1.): m=p.poly([(-13*k,-15*k,c),(13*k,-15*k,c),(17*k,0),(13*k,15*k,c),(-13*k,15*k,c),(-17*k,0)]); p.vol(m,BR,2); [p.vol(p.taper([(-15*k,y*k),(15*k,y*k)],(4*k,4*k)),GO,1) for y in(-9,9)]; q=p.taper([(0,-15*k),(3*k,-22*k),(9*k,-23*k)],(2.6,2.6,2.6)); p.vol(q,CR,1); p.vol(p.disc(10*k,-23*k,3*k),('#ffffff','#ffe45a','#f0641a','#8a2a04'),1)
def frasco(p,pal,liq): q=p.poly([(-5,-20,c),(5,-20,c),(5,-9,c),(15,8),(9,20),(-9,20),(-15,8),(-5,-9,c)]); p.vol(q,pal,1); m=p.poly([(-11,3,c),(11,3,c),(13,10),(8,18),(-8,18),(-13,10)]); p.put(m,liq[1],q); p.put(p.disc(-4,8,2.6),liq[0],q); p.put(p.disc(4,12,1.8),liq[0],q); q=p.poly([(-6,-24,c),(6,-24,c),(6,-18,c),(-6,-18,c)]); p.vol(q,WD,1)
def ganchito(p): q=p.taper([(14,-20),(12,6),(0,16),(-12,6),(-11,-4)],(4.4,)*5); p.vol(q,AG,1); m=p.poly([(-16,-2,c),(-10,-12,c),(-5,0,c)]); p.vol(m,AG,1); q=p.disc(14,-22,4); p.vol(q,RJ,1)
def tuerca(p,r=16,rot=0,pal=AG): m=hexa(p,0,0,r,pal,2,rot=rot); p.part(p.disc(0,0,r*.42),NE[2],pal[3])
def relojar(p,k=1.): [p.vol(p.poly([(-13*k,y*k-3*k,c),(13*k,y*k-3*k,c),(13*k,y*k+3*k,c),(-13*k,y*k+3*k,c)]),GO,1) for y in(-19,19)]; m=p.poly([(-10*k,-16*k,c),(10*k,-16*k,c),(2*k,0,c),(10*k,16*k,c),(-10*k,16*k,c),(-2*k,0,c)]); p.vol(m,('#ffffff','#dceaf8','#a8bcd8','#4a5a7a'),1); p.put(p.poly([(-6*k,-9*k,c),(6*k,-9*k,c),(0,-1*k,c)]),'#ffc24a',m); p.put(p.poly([(-8*k,15*k,c),(8*k,15*k,c),(0,6*k,c)]),'#ffc24a',m)
def pluma_(p,pal=BLA,col=PUR,L=28): m=p.poly([(-L,2,c),(-L+16,-10),(L-14,-11),(L,-2,c),(L-14,9),(-L+18,8)]); p.vol(m,pal,2); p.put(p.poly([(-L+4,2),(-L+16,-10),(-L+18,8)]),col[1],m); p.put(p.line([(-L,2),(L,-1)]),pal[3],m); q=p.taper([(L-2,-1),(L+5,-2)],(3,2)); p.vol(q,GO,1)
def bloque(p,k,D,pal):   # dibujito de cuadros
    for y,r in enumerate(D):
        for x,v in enumerate(r):
            if v in pal: p.part(p.poly([(x*k-len(r)*k/2,y*k-len(D)*k/2,c),((x+1)*k-len(r)*k/2,y*k-len(D)*k/2,c),((x+1)*k-len(r)*k/2,(y+1)*k-len(D)*k/2,c),(x*k-len(r)*k/2,(y+1)*k-len(D)*k/2,c)]),pal[v],None)
def monito_c(p,k=1.): 
    with p.tf((0,0),0,(0,0),k): monito(p,0,0,1.1,0)
def cartel(p): m=p.poly([(-13,-17,c),(13,-17,c),(13,17,c),(-13,17,c)]); p.vol(m,('#fff0c8','#e8cc90','#b8945a','#5e4420'),1); p.vol(p.disc(0,-1,7),SK1,1); q=p.poly([(-10,-5,c),(10,-5,c),(5,-9),(4,-14),(-4,-14),(-5,-9)]); p.vol(q,BR,1); p.put(p.poly([(-9,9,c),(9,9,c),(9,12,c),(-9,12,c)]),RJ[1],m)
def gota2(p,col,k=1.):   # gota redonda con brillo
    m=p.poly([(0,-22*k,c),(6*k,-9*k),(13*k,2*k),(12*k,13*k),(0,19*k),(-12*k,13*k),(-13*k,2*k),(-6*k,-9*k)]); p.vol(m,col if isinstance(col,tuple) else R4(col),2); p.put(p.taper([(-7*k,3*k),(-6*k,11*k)],(3.4*k,3.4*k)),'#ffffff',m)
HJ=lambda col:lambda p,i:hoja(p,-16,8,38,-22,col)
SF=lambda fn:lambda p,i:fn(p)
# ------------------------------------------------ proyectiles: (modo, dibujo). a = apunta a la izquierda, g = gira, n = aleteo o vaiven
PRY={
 'claude':('g',lambda p,i:(p.vol(p.disc(0,0,14),NE,3),p.put(p.disc(-5,-5,4,3),'#c8c8dc'))),
 'lienza':('n',lambda p,i:gota2(p,('#ff6ad5','#5ab8ff','#ffd23f','#6ad86a')[i//2])),
 'atena':('a',lambda p,i:lanza_(p,('#ffffff','#cfe4ff','#8aa8d8','#3a4a78'),GO)),
 'lubu':('a',lambda p,i:lanza_(p,AG,RJ)),
 'kagura':('n',lambda p,i:rayo(p,[(-18,16),(-4,2),(-8,-4),(14,-20)],4,('#ffffff','#e8a0ff','#a04ae0','#3a1060'))),
 'dakota':('a',lambda p,i:(p.vol(p.poly([(-20,0),(-10,-7.5),(14,-7.5,c),(14,7.5,c),(-10,7.5)]),AG,2),p.vol(p.poly([(9,-7.5,c),(16,-7.5,c),(16,7.5,c),(9,7.5,c)]),GO,1))),
 'solenne':('g',lambda p,i:solecito(p,0,0,13,8)),
 'hiedra':('g',HJ(('#d8f8a0','#7cc850','#3e8432','#1c4a1c'))),
 'aramis':('a',lambda p,i:lanza_(p,AG,GO)),
 'sakura':('g',lambda p,i:flor(p,0,0,14,RS)),
 'pixie':('g',lambda p,i:(estrella(p,0,0,18,GO),brillo(p,-14,-14,3))),
 'patina':('a',lambda p,i:(p.vol(p.poly([(-28,0,c),(-4,-9,c),(20,-6,c),(26,0,c),(20,6,c),(-4,9,c)]),HI,2),p.put(p.line([(-24,0),(20,0)]),'#ffffff'))),
 'lupa':('g',lambda p,i:(p.vol(p.taper([(6,6),(20,20)],(6,6)),BR,1),p.vol(p.disc(-4,-4,15),GO,2),p.part(p.disc(-4,-4,11),'#bfe8ff','#4a7a9a'),p.put(p.disc(-8,-8,3,2.4),'#ffffff'))),
 'hoplita':('a',lambda p,i:lanza_(p,AG,WD)),
 'thordis':('n',lambda p,i:rayo(p,[(-18,18),(-3,3),(-9,-3),(14,-20)],5)),
 'zenobia':('a',lambda p,i:(p.vol(p.poly([(-29,0,c),(-20,-5.4,c),(12,-5.4,c),(12,5.4,c),(-20,5.4,c)]),AG,1),p.vol(p.taper([(13,-10),(13,10)],(5,5)),GO,1),p.vol(p.taper([(15,0),(26,0)],(4.4,4.4)),RJ,1))),
 'cipria':('n',lambda p,i:corazon(p,0,2+SN(i/8*TG)*2,1.9+.12*SN(i/4*TG),RO)),
 'apolonia':('a',lambda p,i:flecha_(p,GO,('#ffffff','#ffe45a','#f08a1a','#7a3404'),('#fff2b4','#ff9a2a','#d8501a','#6a1e04'))),
 'adama':('g',lambda p,i:(p.vol(p.disc(0,2,15),('#ff9a8a','#d8302e','#96161e','#4e0a10'),3),p.put(p.disc(-6,-5,4,3),'#ffffff'),p.vol(p.taper([(0,-12),(3,-21)],(3,2.4)),BR,1),hoja(p,2,-17,13,-10))),
 'susanoa':('n',lambda p,i:gota2(p,'#4a8af0')),
 'merengue':('g',lambda p,i:fresa(p,0,0,16)),
 'cosmo':('g',lambda p,i:(p.vol(p.poly([(-17,-6),(-6,-17),(9,-15),(18,-2),(13,13),(-3,17),(-16,9)]),('#d8c8e8','#9a86b0','#6a5684','#30224a'),3),p.part(p.disc(-4,-3,4.4),'#6a5684',None),p.part(p.disc(6,5,3.4),'#6a5684',None))),
 'morgana':('n',lambda p,i:murci(p,0,0,.72,i/8*TG)),
 'nova':('a',lambda p,i:(p.vol(p.poly([(-26,0,c),(-14,-7,c),(16,-7,c),(16,7,c),(-14,7,c)]),BLA,2),p.vol(p.poly([(-26,0,c),(-14,-7,c),(-14,7,c)]),RM,1),[p.vol(p.poly([(6,f*6,c),(16,f*13,c),(18,f*6,c)]),RM,1) for f in(-1,1)],p.put(p.poly([(17,-4),(28-i%2*5,0),(17,4)]),'#6ff0ff'))),
 'mei':('g',lambda p,i:abanico(p,0,12,28,0)),
 'carmin':('g',lambda p,i:naipe(p,0,0,.92,0,'c','A')),
 'miel':('n',lambda p,i:abeja(p,0,0,1.25,i/8*TG,-1)),
 'melodia':('n',lambda p,i:nota(p,-2,2+SN(i/8*TG)*2,1.1,MO2,1)),
 'ancla':('n',lambda p,i:ancla_(p,0,0,.62,('#c8d8f4','#7a90c0','#4a5e90','#1c2a50'))),
 'chilena':('g',lambda p,i:balon(p,0,0,17,0)),
 'ola':('n',lambda p,i:(p.vol(p.poly([(-20,12,c),(-18,-6),(-2,-18),(14,-12),(17,2),(8,2),(6,-5),(-2,-4),(4,6),(20,12,c)]),('#e8fcff','#5ad4f4','#1e8ed0','#0c3a6a'),2),p.put(p.disc(12,-13,3),'#ffffff'))),
 'tala':('g',lambda p,i:pluma_(p,BLA,RJ,24)),
 'bigotes':('n',lambda p,i:gato(p,0,4+abs(SN(i/8*TG))*-3,.92,GAT,i/8*TG)),
 'zumbi':('n',lambda p,i:abeja(p,0,0,1.25,i/8*TG,-1)),
 'estoque':('g',lambda p,i:rosa(p,0,0,16,('#ff9aac','#e02a4a','#a01430','#4e0618'))),
 'sora':('g',lambda p,i:cristal(p,0,22,42,0)),
 'rin':('n',lambda p,i:nota(p,-2,2+SN(i/8*TG)*2,1.1,RIH,1)),
 'aurelia':('a',lambda p,i:(p.vol(p.poly([(-29,0,c),(-20,-5.6,c),(12,-5.6,c),(12,5.6,c),(-20,5.6,c)]),AG,1),p.vol(p.taper([(13,-11),(13,11)],(5,5)),GO,1),p.vol(p.taper([(15,0),(26,0)],(4.4,4.4)),AZS,1))),
 'roxy':('n',lambda p,i:guantebox(p,0,0,.9,RJ,-1)),
 'lumina':('g',lambda p,i:solecito(p,0,0,13,10,LUZ)),
 'cronia':('g',lambda p,i:relojar(p,1.05)),
 'tomo':('g',lambda p,i:papel(p) if 0 else (papel(p))),
 'vesper':('a',lambda p,i:flecha_(p,AG,AG,('#ffb0b0','#c8243a','#86121e','#3e060c'))),
 'estela':('g',lambda p,i:(estrella(p,0,0,18,LUZ),)),
 'faro':('n',lambda p,i:(p.vol(p.disc(0,0,13+abs(SN(i/8*TG))*2),LUZ,3),[p.put(p.disc(math.cos(a)*22,SN(a)*22,2),'#ffe88a') for a in(0,1.05,2.1,3.14,4.2,5.2)])),
 'dojo':('g',lambda p,i:(p.vol(p.taper([(-20,-4),(-6,-10)],(7,7)),BR,1),p.vol(p.taper([(6,10),(20,4)],(7,7)),BR,1),[p.vol(p.disc(-6+k*4,-9+k*6,2.6),AG,1) for k in range(4)])),
 'disco':('n',lambda p,i:bola_disco(p,0,0,18,i/8*TG)),
 'cromo':('n',lambda p,i:dron(p,0,0,.8,i/8*TG)),
 'arcana':('g',lambda p,i:carta(p,0,0,.88,0,2)),
 'flecha':('a',lambda p,i:flecha_(p,AG,AG,('#ffd0a0','#ff7a2a','#c84a10','#5e1e04'))),
 'reloja':('g',lambda p,i:engrane(p,0,0,19,LAT,8)),
 'paleta':('n',lambda p,i:gota2(p,SAL[i//2])),
 'coral':('a',lambda p,i:(p.vol(p.taper([(28,0),(-8,0)],(4.4,4.4)),GO,1),p.vol(p.taper([(-6,-12),(-8,0),(-6,12)],(4,4,4)),GO,1),[p.vol(p.poly([(-28 if y==0 else -24,y,c),(-16,y-4.4,c),(-7,y-2,c),(-7,y+2,c),(-16,y+4.4,c)]),GO,1) for y in(-11,0,11)])),
 'circa':('n',lambda p,i:llama_(p,1.1+.08*SN(i/4*TG))),
 'yuzu':('g',lambda p,i:bloque(p,10,('.a.','aba','.a.'),{'a':'#38d8f0','b':'#ffffff'})),
 'tama':('n',lambda p,i:rayo(p,[(-18,18),(-3,3),(-9,-3),(14,-20)],5)),
 'mika':('g',lambda p,i:(estrella(p,0,0,21,GO),estrella(p,0,0,10,LUZ,ol=None) if 0 else p.put(p.disc(-5,-5,3),'#ffffff'))),
 'brasa':('n',lambda p,i:llama_(p,1.15+.08*SN(i/4*TG))),
 'flora':('g',lambda p,i:flor(p,0,0,15,('#ffffff','#ffc0dc','#e87aa8','#8a2a54'))),
 'confeti':('g',lambda p,i:pelota(p,(('#ff9a8a','#e8343c','#a81a28','#560a14'),('#a8e0ff','#3a9ae8','#2264b0','#0e3060'),('#fff0a0','#ffc82a','#d08a14','#6e4406'),('#c8f8a8','#4ac85a','#2c8a3e','#124a1e'))[i%4] if 0 else ('#ff9a8a','#e8343c','#a81a28','#560a14'))),
 'girasol':('g',lambda p,i:girasol(p,0,0,21)),
 'curita':('g',lambda p,i:curita_(p,0,0,1.05,20)),
 'hogaza':('g',lambda p,i:pan(p,0,0,1.05,0)),
 'anzuelo':('n',lambda p,i:ganchito(p)),
 'moka':('g',lambda p,i:taza(p,0,0,.78,RP,CAF,0,1,0,0)),
 'clic':('g',lambda p,i:(p.vol(p.poly([(-17,-20,c),(17,-20,c),(17,20,c),(-17,20,c)]),BLA,1),p.part(p.poly([(-13,-16,c),(13,-16,c),(13,9,c),(-13,9,c)]),'#8ad8f8','#4a5a7a'),corazon(p,0,-3,1.,RJ))),
 'aguja':('a',lambda p,i:(p.vol(p.poly([(-30,0,c),(0,-3.4),(24,-5),(29,0),(24,5),(0,3.4)]),AG,1),p.part(p.disc(21,0,3,1.6),NE[2],None),p.vol(p.taper([(22,0),(27,10),(18,17)],(2.4,2.4,2)),RJ,1))),
 'chispa':('g',lambda p,i:tuerca(p,18)),
 'mariposa':('n',lambda p,i:maripo(p,0,0,.56,AZM,i/8*TG)),
 'pip':('g',lambda p,i:pantalla(p,0,0,.8,1)),
 'nori':('g',lambda p,i:(p.vol(p.disc(0,0,16),CHI,3),p.vol(p.disc(0,0,10.6),('#ffffff','#ffe0f0','#ffa8d0','#a83a70'),1),corazon(p,0,.6,.72,RJ))),
 'kiko':('a',lambda p,i:flecha_(p,RP,('#ffd0dc','#ff7a9a','#d83a60','#6a1028'),RJ))}
# ------------------------------------------------ icono del truco (36x36, centro 0,0; radio util 15)
ES=lambda k,fn:lambda p:_es(p,k,fn)
def _es(p,k,fn):
    with p.tf((0,0),0,(0,0),k): fn(p)
PI=lambda id,k:(lambda p:_es(p,k,lambda q:PRY[id][1](q,0)))
espejo_=lambda pal:lambda p:(p.vol(p.disc(0,0,14),pal,2),p.part(p.disc(0,0,10),'#dff4ff','#5a7aa8'),p.put(p.taper([(-6,4),(4,-6)],(3,3)),'#ffffff'))
circ=lambda A:lambda p:(p.vol(p.disc(0,0,14),NE,2),[p.put(p.poly([(0,0,c),(math.cos(a)*12,SN(a)*12,c),(math.cos(a+1.05)*13.6,SN(a+1.05)*13.6,c),(math.cos(a+2.09)*12,SN(a+2.09)*12,c)]),q) for a,q in zip((-1.57,.52,2.62),A)])
x2=lambda fn:lambda p:(fn(p),p.part(p.taper([(5,5),(13,13)],(4,4)),'#ff4a4a','#4a0a10'),p.part(p.taper([(13,5),(5,13)],(4,4)),'#ff4a4a','#4a0a10'))
IC={
 'claude':lambda p:_es(p,.62,lambda q:barril_(q,1.05)),'lienza':circ(('#ff6ad5','#5ab8ff','#ffd23f')),'atena':espejo_(GO),
 'lubu':lambda p:(p.vol(p.poly([(0,-15,c),(9,-3,c),(4,-3,c),(4,14,c),(-4,14,c),(-4,-3,c),(-9,-3,c)]),RJ,2)),'kagura':lambda p:(p.vol(p.taper([(0,-12),(0,12),(4,14)],(2.6,2.6,2.4)),GO,1),p.vol(p.poly([(-15,2,c),(-11,-9),(0,-14),(11,-9),(15,2,c),(10,-1),(5,2,c),(0,-1),(-5,2,c),(-10,-1)]),MRD,2)),
 'dakota':cartel,'solenne':lambda p:solecito(p,0,0,8.4,8),'hiedra':lambda p:hoja(p,-11,8,26,-30),'aramis':x2(lambda p:(p.vol(p.poly([(-11,13,c),(-9,3),(0,-1),(9,3),(11,13,c)]),AM,2),p.vol(p.disc(0,-6,7),SK1,2),p.vol(p.poly([(-8,-7,c),(-5,-14),(5,-14),(8,-7,c),(3,-9),(-3,-9)]),CAO,1))),
 'sakura':lambda p:flor(p,0,0,10,RS),'pixie':lambda p:estrella(p,0,0,14,GO),'patina':lambda p:copo(p,0,0,15,HI,gr=.6),'lupa':x2(PI('lupa',.7)),
 'hoplita':lambda p:(p.vol(p.disc(0,0,14),RL,2),p.put(p.poly([(-7,9,c),(0,-9,c),(7,9,c),(3.4,9,c),(0,0,c),(-3.4,9,c)]),GO[1])),
 'thordis':lambda p:rayo(p,[(-8,13),(1,1),(-4,-2),(8,-13)],4),'zenobia':x2(lambda p:(p.vol(p.taper([(0,-12),(0,11)],(3.4,3.4)),GO,1),p.vol(p.taper([(-13,-8),(13,-8)],(3,3)),GO,1),[p.vol(p.poly([(X-6,2,c),(X+6,2,c),(X,8)]),GO,1) for X in(-9,9)])),
 'cipria':lambda p:corazon(p,0,0,1.5,RO),'apolonia':lambda p:solecito(p,0,0,8.4,10,('#ffffff','#ffd23a','#f08a1c','#7a3404')),'adama':lambda p:(p.vol(p.poly([(-11,-12),(10,-13),(13,2),(7,13),(-8,12),(-13,0)]),BR,3),p.ln([(-6,-7),(-2,1),(-5,8)],BR[3]),p.ln([(5,-8),(3,0),(6,7)],BR[3])),
 'susanoa':lambda p:[p.vol(p.taper([(-13,y),(4,y),(9,y-4),(5,y-8)],(3.6,3.6,3.2,2.4)),HI,1) for y in(-2,6,12)],'merengue':lambda p:(p.vol(p.poly([(-13,2,c),(13,-4,c),(13,11,c),(-13,11,c)]),('#ffe8b0','#f0b860','#b8803a','#5e3c14'),1),p.vol(p.taper([(-13,2),(13,-4)],(5,5)),RP,1),fresa(p,4,-9,5)),
 'cosmo':lambda p:planeta(p,0,0,12,LL,None),'morgana':lambda p:_es(p,.68,lambda q:frasco(q,('#ffffff','#d8f0e8','#8ab8a8','#2a4a44'),('#d8ff9a','#7ae05a','#3a9a3a','#144a1a'))),'nova':lambda p:(p.vol(p.poly([(0,-14,c),(13,-9,c),(11,6),(0,15,c),(-11,6),(-13,-9,c)]),RM,2),p.put(p.disc(0,0,4),'#6ff0ff')),
 'mei':espejo_(HF),'carmin':lambda p:naipe(p,0,0,.56,0,'c','A'),'miel':PI('miel',.62),'melodia':lambda p:nota(p,-1,1,.78,MO2),'ancla':lambda p:(p.vol(p.poly([(-14,-3,c),(8,-8,c),(8,6,c),(-14,1,c)]),NE,2),p.vol(p.disc(9,-1,7),NE,2),p.vol(p.disc(-2,8,6),BR,2)),
 'chilena':lambda p:balon(p,0,0,14),'ola':PI('ola',.68),'tala':lambda p:(p.vol(p.poly([(-12,-12,c),(-5,-8),(5,-8),(12,-12,c),(12,4),(0,14),(-12,4)]),CAS,2),[p.put(p.disc(X,-1,2.6),'#ffe45a') for X in(-5,5)],p.vol(p.poly([(-3,3,c),(3,3,c),(0,9,c)]),GO,1)),
 'bigotes':lambda p:_es(p,.62,lambda q:gato(q,0,6,.9,GAT,0,0)),'zumbi':lambda p:hexa(p,0,0,14,ABJ,2),'estoque':lambda p:rosa(p,0,0,12,('#ff9aac','#e02a4a','#a01430','#4e0618')),
 'sora':lambda p:cristal(p,0,14,27,0),'rin':lambda p:(p.vol(p.poly([(-13,-5,c),(-6,-5,c),(3,-13,c),(3,13,c),(-6,5,c),(-13,5,c)]),RIH,2),[p.vol(p.taper([(6+k*4,-5-k*3),(8+k*4.4,0),(6+k*4,5+k*3)],(2.4,)*3),BLA,1) for k in(0,1)]),'aurelia':lambda p:(p.vol(p.poly([(-12,-13,c),(12,-13,c),(12,2),(0,15,c),(-12,2)]),AZS,2),cruz(p,0,-1,8,'#ffffff')),
 'roxy':PI('roxy',.72),'lumina':lambda p:(p.vol(p.poly([(-12,-13,c),(12,-13,c),(12,2),(0,15,c),(-12,2)]),LUZ,2),solecito(p,0,-1,4.6,8)),'cronia':lambda p:(p.vol(p.disc(0,0,14),GO,2),p.part(p.disc(0,0,10),'#fff6dc','#7a5a2a'),p.ln([(0,0),(0,-7)],NE[2],None,(2.4,2.4)),p.ln([(0,0),(5,3)],NE[2],None,(2.4,2.4))),
 'tomo':x2(lambda p:_es(p,.4,lambda q:libro(q,0,0,1.)) if 0 else p.vol(p.poly([(-12,-10,c),(0,-7,c),(12,-10,c),(12,9,c),(0,12,c),(-12,9,c)]),PUR,2)),'vesper':lambda p:(p.vol(p.poly([(-4,-15,c),(4,-15,c),(4,-6,c),(11,-6,c),(11,1,c),(4,1,c),(4,15,c),(-4,15,c),(-4,1,c),(-11,1,c),(-11,-6,c),(-4,-6,c)]),('#ff9a9a','#d8243a','#8a101e','#3a040a'),2)),
 'estela':lambda p:(p.vol(p.taper([(-12,8),(8,-7)],(8,12)),NOC,2),p.vol(p.taper([(6,-12),(13,-2)],(4,4)),GO,1)),'faro':lambda p:(p.vol(p.poly([(-8,-7,c),(8,-7,c),(8,12,c),(-8,12,c)]),NE,1),p.vol(p.poly([(-5,-5,c),(5,-5,c),(5,10,c),(-5,10,c)]),LUZ,1),p.vol(p.poly([(-11,-7,c),(0,-15,c),(11,-7,c)]),RJ,1)),
 'dojo':espejo_(('#ffffff','#e8e8f0','#a8a8bc','#30303c')),'disco':circ(('#ff6ad5','#5ab8ff','#ffd23f')),'cromo':PI('cromo',.68),'arcana':lambda p:carta(p,0,0,.55,0,2),
 'flecha':lambda p:(p.vol(p.disc(0,0,14),BLA,1),p.vol(p.disc(0,0,10),TUR,1),p.vol(p.disc(0,0,6),BLA,1),p.vol(p.disc(0,0,2.6),RJ,1)),'reloja':lambda p:engrane(p,0,0,14,LAT,8),'paleta':lambda p:(p.vol(p.poly([(-12,-4),(-3,-13),(8,-9),(13,2),(7,11),(-5,12),(-13,6)]),('#ffd0a0','#ff8a3a','#d05a14','#5e2404'),2),[p.vol(p.disc(X,y,2.4),(q,)*4,1) for X,y,q in((-5,-3,'#3a9ae8'),(3,-4,'#ffd23a'),(5,4,'#ff4a9a'))]),
 'coral':PI('ola',.68),'circa':x2(lambda p:(p.vol(p.poly([(-11,13,c),(-9,3),(0,-1),(9,3),(11,13,c)]),FRA,2),p.vol(p.disc(0,-6,7),SK1,2),p.vol(p.poly([(-8,-7,c),(-5,-14),(5,-14),(8,-7,c),(3,-9),(-3,-9)]),BR,1))),'yuzu':lambda p:bloque(p,4,('.aa.aa.','abaaaaa','aaaaaaa','.aaaaa.','..aaa..','...a...'),{'a':'#38d8f0','b':'#ffffff'}),'tama':lambda p:(p.vol(p.poly([(-14,4),(-10,-6),(-2,-11),(6,-8),(13,-2),(13,6),(-10,7)]),('#e0c8ff','#9a72d0','#6a469c','#30184e'),2),rayo(p,[(-3,14),(1,8),(-2,6),(3,1)],3)),
 'mika':lambda p:estrella(p,0,0,14,GO),'brasa':PI('brasa',.72),'flora':PI('flora',.78),'confeti':lambda p:(p.vol(p.disc(0,0,8.6),('#ffb0d8','#ff4a9a','#c02068','#5e0a30'),1),[p.vol(p.poly([(math.cos(a)*7-SN(a)*4,SN(a)*7+math.cos(a)*4,c),(math.cos(a)*15,SN(a)*15,c),(math.cos(a)*7+SN(a)*4,SN(a)*7-math.cos(a)*4,c)]),q,1) for a,q in zip((-1.57,-.31,.94,2.2,3.45),(GO,AZS,TQ,GO,AZS))]),
 'girasol':lambda p:girasol(p,0,0,14),'curita':lambda p:(p.vol(p.poly([(-13,-7,c),(13,-7,c),(13,11,c),(-13,11,c)]),RJ,2),p.vol(p.taper([(-6,-8),(-5,-12),(5,-12),(6,-8)],(2.6,)*4),RJ,1),cruz(p,0,2,7,'#ffffff')),'hogaza':lambda p:pan(p,0,0,.6,0),
 'anzuelo':PI('anzuelo',.62),'moka':lambda p:taza(p,-1,2,.52,RP,CAF,0,1,0,0),'clic':espejo_(NE),'aguja':lambda p:(p.vol(p.poly([(0,-14,c),(13,-9,c),(11,6),(0,15,c),(-11,6),(-13,-9,c)]),('#ffffff','#a8ecc8','#5ab88a','#1e5a3a'),2),p.vol(p.taper([(-7,7),(7,-7)],(2.6,2.6)),AG,1)),
 'chispa':lambda p:tuerca(p,14),'mariposa':PI('mariposa',.6),'pip':x2(lambda p:pantalla(p,0,0,.34,1)),'nori':lambda p:(p.vol(p.poly([(0,-15,c),(9,-3,c),(4,-3,c),(4,14,c),(-4,14,c),(-4,-3,c),(-9,-3,c)]),CHI,2)),'kiko':lambda p:corazon(p,0,0,1.4,RP)}
# ------------------------------------------------ objetos gigantes: (0,0) es donde tocan el piso
def espadon(p,hoja_,mg,L=168,W=15):   # clavada de punta
    q=p.poly([(0,0,c),(W,-24,c),(W,-L+46,c),(-W,-L+46,c),(-W,-24,c)]); p.vol(q,hoja_,3); p.put(p.poly([(-2.4,-20,c),(2.4,-20,c),(2.4,-L+48,c),(-2.4,-L+48,c)]),hoja_[2],q); p.vol(p.poly([(-42,-L+54),(-30,-L+42),(30,-L+42),(42,-L+54),(30,-L+50),(-30,-L+50)]),mg,3); q=p.taper([(0,-L+42),(0,-L+14)],(9,9)); p.vol(q,BR,2); q=p.disc(0,-L+6,9); p.vol(q,mg,2); q=p.disc(0,-L+47,6); p.vol(q,RJ if hoja_ is AG else AZS,1)
def cometa_(p): [p.vol(p.taper(P,W_),pal,2) for P,W_,pal in(([(10,-40),(50,-100),(96,-168)],(44,26,1),('#ffd8a0','#ff9a4a','#d85a1a','#6a2406')),([(4,-40),(30,-104),(60,-176)],(34,20,1),LUZ),([(18,-34),(70,-80),(110,-120)],(30,16,1),('#e0d0ff','#a88af0','#6a4ac0','#2a1a60')))]; estrella(p,0,-40,42,LUZ); estrella(p,0,-40,18,BLA,ol=LUZ[2])
def bote(p):
    m=p.poly([(-44,-86,c),(44,-86,c),(38,0,c),(-38,0,c)]); p.vol(m,AG,3); q=p.poly([(-43,-66,c),(43,-66,c),(40,-22,c),(-40,-22,c)]); p.vol(q,('#fff6e8','#f4e6cc','#cfb890','#7a6240'),2); [p.vol(p.disc(x,-44,8),(k_,)*4,1) for x,k_ in((-20,'#ff6ad5'),(0,'#5ab8ff'),(20,'#ffd23f'))]
    q=p.disc(0,-88,46,13); p.vol(q,AG,2); q=p.disc(0,-89,39,9); p.part(q,'#ff6ad5','#7a1a5a'); [p.vol(p.taper([(x,-86),(x+1,-86+L)],(11,9)),('#ffc0ec','#ff6ad5','#c0409a','#5a0e44'),2) for x,L in((-34,42),(-20,24),(30,56),(18,30))]; q=p.taper([(-44,-92),(-30,-140),(30,-140),(44,-92)],(4,)*4); p.vol(q,AG,1)
def caldero(p):
    m=p.poly([(-52,-84),(-64,-46),(-44,-8),(0,-2),(44,-8),(64,-46),(52,-84)]); p.vol(m,NE,4); [p.vol(p.poly([(f*28-6,-8,c),(f*28+6,-8,c),(f*32,2,c)]),NE,1) for f in(-1,1)]; q=p.disc(0,-86,60,16); p.vol(q,NE,2); q=p.disc(0,-88,50,11); p.part(q,'#7ae05a','#1a4a1a'); [p.vol(p.disc(x,y,r),('#e8ffc0','#8af060','#4aa83a','#1a4a1a'),2) for x,y,r in((-26,-98,13),(4,-108,18),(28,-96,11),(-10,-136,8),(20,-144,6),(-34,-128,5))]
def relojote(p):
    m=p.disc(0,-78,76); p.vol(m,GO,4); q=p.disc(0,-78,62); p.vol(q,('#ffffff','#fff6dc','#e8d4a0','#7a5a2a'),2); [p.vol(p.taper([(math.cos(a)*50,-78+SN(a)*50),(math.cos(a)*58,-78+SN(a)*58)],(4 if k%3 else 7,)*2),NE,1) for k in range(12) for a in(k*math.pi/6,)]; p.vol(p.taper([(0,-78),(0,-128)],(7,3)),MOR,1); p.vol(p.taper([(2,-78),(2,-116)],(6,3)),MOR,1); p.vol(p.disc(0,-78,7),MOR,1); p.vol(p.disc(0,-162,9),GO,2)
def pastelote(p):
    for k,(y,w_,h_,pal) in enumerate(((0,64,46,RP),(-46,48,40,('#fff8ea','#ffe6c0','#e0b880','#7a5430')),(-86,32,34,RP))): q=p.poly([(-w_,y-h_,c),(w_,y-h_,c),(w_,y,c),(-w_,y,c)]); p.vol(q,pal,3); [p.vol(p.taper([(x,y-h_),(x,y-h_+10+(i*7)%13)],(13,11)),BLA,1) for i,x in enumerate(range(-w_+8,w_-4,13))]; q=p.taper([(-w_,y-h_),(w_,y-h_)],(9,9)); p.vol(q,BLA,2)
    [fresa(p,x,y,8) for x,y in((-54,-52),(54,-52),(-40,-92),(40,-92))]; [(p.vol(p.taper([(x,-122),(x,-142)],(6,6)),AZS if x else RJ,1),p.vol(p.poly([(x,-158,c),(x+5,-147),(x,-141),(x-5,-147)]),('#ffffff','#ffe45a','#f0861a','#8a3404'),1)) for x in(-18,0,18)]
GR={'lienza':bote,'kagura':lambda p:sombrilla(p,0,-40,88,MRD,MRD[3],8,.9,1,180) if 0 else (p.vol(p.taper([(0,-150),(0,-6),(10,0),(18,-8)],(7,7,7,6)),GO,2),sombrilla(p,0,-78,92,MRD,MRD[3],8,.86,0)),'pixie':lambda p:(estrella(p,0,-74,80,GO),estrella(p,0,-74,40,LUZ,ol=GO[2]),[brillo(p,x,y,7) for x,y in((-70,-140),(74,-128),(60,-20))]),
 'lupa':lambda p:(p.vol(p.taper([(30,-48),(74,-2)],(20,24)),BR,3),p.vol(p.disc(-14,-96,64),GO,4),p.part(p.disc(-14,-96,50),'#bfe8ff','#4a7a9a'),p.put(p.taper([(-44,-104),(-36,-124),(-16,-134)],(8,9,7)),'#ffffff'),p.put(p.disc(12,-72,5),'#ffffff')),
 'zenobia':lambda p:(espadon(p,AG,GO),balanza(p,0,-120,46,0,.9)),'merengue':pastelote,'cosmo':lambda p:planeta(p,0,-78,64,LL,GO),'morgana':caldero,'carmin':lambda p:(corazon(p,0,-74,9.2,RJ),corazon(p,0,-80,4.6,('#ffc0c8','#ff6a7a','#e0243e','#6a0a18')),p.vol(p.poly([(-30,-134,c),(-34,-168,c),(-14,-150),(0,-176,c),(14,-150),(34,-168,c),(30,-134,c)]),GO,2)),
 'ancla':lambda p:ancla_(p,0,-80,2.5,('#c8d8f4','#7a90c0','#4a5e90','#1c2a50')),'bigotes':lambda p:gato(p,0,-48,4.4,GAT,0),'aurelia':lambda p:(espadon(p,AG,AZS),[p.vol(p.poly(gg([(8,-126),(40,-172,c),(64,-176,c),(54,-150),(66,-146,c),(44,-122),(20,-116)])),BLA,2) for gg in(lambda P:P,lambda P:[(-q[0],)+tuple(q[1:]) for q in P])]),
 'cronia':relojote,'tomo':lambda p:libro(p,0,-58,2.9,PUR),'estela':cometa_,'arcana':lambda p:carta(p,0,-88,3.6,0,0) ,'mika':lambda p:(estrella(p,0,-76,84,GO),estrella(p,0,-76,46,LUZ,ol=GO[2]),[estrella(p,x,y,12,GO) for x,y in((-78,-146),(80,-134))]),'girasol':lambda p:girasol(p,0,-82,82),
 'curita':lambda p:curita_(p,0,-64,4.2,-35),'hogaza':lambda p:pan(p,0,-46,3.5,-14),'anzuelo':lambda p:pez(p,0,-60,3.2,('#e0f6ff','#5ab8ee','#2a7cc0','#0e3a68'),0,0,1),'moka':lambda p:taza(p,-8,-62,2.9,CR,CAF,0,1,1,1)}
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='gr':
    G={}; Q=[]
    for id,fn in GR.items():
        p=T(320,300,160,250); fn(p); i=p.img(); b=i.getbbox(); i=i.crop(b); i.save(f'{OUT}/tt7_gr_{id}.webp',lossless=True,quality=90,method=6); G[id]=[i.width,i.height,160-b[0],250-b[1]]; Q.append((id,i))
    json.dump(G,open('gra.json','w')); o=Image.new('RGB',(6*250,4*220),(70,78,104))
    for n,(id,i) in enumerate(Q): o.paste(i,(n%6*250+(250-i.width)//2,n//6*220+214-i.height),i)
    o.save('/tmp/v/gr.png'); print(G); sys.exit()
if __name__=='__main__' and len(sys.argv)<2:
    L=list(H); from PIL import ImageDraw
    def una(fn,w,h,ox,oy,tr=None):
        p=T(w,h,ox,oy); fn(p); return p.img()
    o=Image.new('RGBA',(64*16,64*36)); M={}
    ORD=list(json.load(open('an.json')))
    for n,id in enumerate(ORD):
        md,fn=PRY[id]; M[id]=md
        for i in range(8):
            p=T(64,64,32,32); a=-(-10+10*i) if md=='a' else i*45 if md=='g' else 0
            with p.tf((0,0),a): fn(p,i)
            o.paste(p.img(),(n%2*512+i*64,n//2*64))
    o.save(f'{OUT}/tt7_pr.webp',lossless=True,quality=90,method=6); json.dump(M,open('pry.json','w')); print('proyectiles',os.path.getsize(f'{OUT}/tt7_pr.webp')//1024,'KB')
    q=Image.new('RGBA',(36*9,36*8))
    for n,id in enumerate(ORD): p=T(36,36,18,18); IC[id](p); q.paste(p.img(),(n%9*36,n//9*36))
    q.save(f'{OUT}/tt7_ic.webp',lossless=True,quality=90,method=6); print('iconos',os.path.getsize(f'{OUT}/tt7_ic.webp')//1024,'KB')
    bg=Image.new('RGB',o.size,(70,78,104)); bg.paste(o,(0,0),o); d=ImageDraw.Draw(bg); [d.text((n%2*512+2,n//2*64+1),id,fill=(255,255,255)) for n,id in enumerate(ORD)]; bg.save('/tmp/v/pr.png'); bg=Image.new('RGB',q.size,(70,78,104)); bg.paste(q,(0,0),q); bg.resize((q.width*4,q.height*4),0).save('/tmp/v/ic.png')
# ------------------------------------------------ portada del tomo: libro del color de la heroina con su dibujo en el medallon
_IC=dict(claude=1,kagura=1,tala=1,roxy=1,dojo=0,yuzu=1,chispa=1,susanoa=1,hoplita=1,lupa=1,flecha=1,lubu=1)
def tomo72(id,P,rar,n):
    MT={'LIM':GO,'LR':GO,'UR':GO,'SSR':AG,'SR':('#ffd8a8','#d08a4a','#8a5224','#3e2210'),'R':('#d8b48a','#9a6a3e','#6a4424','#2e1a0c')}[rar]
    p=T(64,72,10,8); m=p.poly([(6,8,c),(38,3,c),(42,6,c),(42,50,c),(10,56,c),(6,53,c)]); p.vol(m,('#fff8e6','#f0e0bc','#c9b083','#8a7048'),2)
    for k in range(4): p.put(p.line([(9,53.5-k*1.0),(41,48-k*1.0)]),'#c9b083',m)
    m=p.poly([(3,6,c),(36,0,c),(36,44,c),(3,51,c)]); p.vol(m,P,2)
    if n%4==0: [p.put(p.taper([(8,y),(36,y-6)],(2.4,2.4)),P[2],m) for y in(11,45)]
    elif n%4==1: [p.put(p.taper([(6+q*7,56),(18+q*7,-4)],(2.4,2.4)),P[2],m) for q in range(-1,5)]
    elif n%4==2: [p.put(p.disc(12+q*7,9-q*1.2+j*36,1.2),P[0],m) for q in range(4) for j in(0,1)]
    else: p.put(p.line([(11,9),(33,4.6),(33,41),(11,45.6)],True),P[0],m)
    m2=p.poly([(3,6,c),(8,5,c),(8,50,c),(3,51,c)]); p.put(m2,P[2]); p.put(m2&~sh(m2,1,0),P[3])
    if rar in('LIM','LR','UR','SSR'):
        for Q in([(28,1.5,c),(36,0,c),(36,8,c)],[(28,45.8,c),(36,44,c),(36,36,c)]): p.vol(p.poly(Q),MT,1)
    for y in(13,40): p.vol(p.poly([(2,y,c),(9,y-1.3,c),(9,y+3,c),(2,y+4.3,c)]),MT,1)
    q=p.disc(22,24,12); p.vol(q,MT,1); q=p.disc(22,24,9.8); p.part(q,P[3])
    if rar in('LIM','LR'): p.vol(p.poly([(22,8.6,c),(25,12,c),(22,15.4,c),(19,12,c)]),RJ if id not in('lubu','hoplita') else AZS,1); p.vol(p.poly([(22,33,c),(25,36,c),(22,39.4,c),(19,36,c)]),RJ if id not in('lubu','hoplita') else AZS,1)
    fn=IC[id] if _IC.get(id) else (lambda q:PRY[id][1](q,0))
    if id in('thordis','tama'): fn=lambda q:q.vol(q.poly([(5,-22,c),(-13,3,c),(-2,3,c),(-7,22,c),(14,-5,c),(3,-5,c),(11,-22,c)]),LUZ,1)
    a=T(200,200,100,100); fn(a); b=a.img().getbbox(); rt=0
    if (b[2]-b[0])>1.9*(b[3]-b[1]): f0=fn; rt=-42
    def fn2(q):
        with q.tf((0,0),rt): fn(q)
    if rt: a=T(200,200,100,100); fn2(a); fn_=fn2
    else: fn_=fn
    b=a.img().getbbox(); s=min((22 if rt else 21)/(b[2]-b[0]),(22 if rt else 21)/(b[3]-b[1])); cx,cy=(b[0]+b[2])/2-100,(b[1]+b[3])/2-100
    with p.tf((0,0),0,(22-cx*s,24-cy*s),s): fn_(p)
    return p.img()
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='tomos':
    J=json.load(open('t72.json')); L=[]
    for n,(id,v) in enumerate(J.items()): i=tomo72(id,v[1],v[0],n); i.save(f'{OUT}/tomo_{id}.webp' if id!='tomo' else f'{OUT}/tomo_tomo.webp',lossless=True,quality=90,method=6); L.append(i)
    o=Image.new('RGB',(12*70,6*76),(70,78,104)); [o.paste(i,(k%12*70+3,k//12*76+2),i) for k,i in enumerate(L)]; o.resize((12*140,6*152),0).save('/tmp/v/tomos.png')

# ------------------------------------------------ caritas para la lista: la cabeza recortada del dibujo quieto, sin escalar
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='caras':
    import re
    h=open('/home/claude/heroes/index.html').read(); i=h.index('const TTG=')+10; TG_=json.JSONDecoder().raw_decode(h,i)[0]; M=json.load(open('meta.json')); J=json.load(open('t72.json')); F=104; O9=['rider','centella','mary','lana','garra','astra','brisa','ovillo','brigid']; ids=O9+list(J); o=Image.new('RGBA',(9*F,9*F),(0,0,0,0))
    for n,k in enumerate(ids):
        if k in O9: q=TG_['M'][k]['idle']; fw,fh,ax,fy=q['fw'],q['fh'],q['ax'],q['fy']; R_='/home/claude/heroes/a/'
        else: fw,fh,ax,fy=M[k]['idle']; R_=OUT+'/'
        i=Image.open(f'{R_}tt_{k}_idle.webp').convert('RGBA').crop((0,0,fw,fh)); t=Image.new('RGBA',(F,F),(0,0,0,0))
        if k in J: e=Image.open(f'{R_}tt_em_{k}.webp').convert('RGBA'); ew,eh,ex,ey=M[k]['em']; t.alpha_composite(e.crop((ex-52,ey-172,ex+52,ey-68)))
        t.alpha_composite(i.crop((ax-52,fy-172,ax+52,fy-68))); o.paste(t,(n%9*F,n//9*F))
    o.save(f'{OUT}/tt_caras.webp',lossless=True,quality=90,method=6); print(os.path.getsize(f'{OUT}/tt_caras.webp')//1024,'KB'); z=Image.new('RGB',o.size,(70,78,104)); z.paste(o,(0,0),o); z.save('/tmp/v/caras.png')
