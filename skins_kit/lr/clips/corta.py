"""corta los clips de Aramis, Dakota, Helena, Hiedra y Nieves en hojas del juego.  python3 corta.py [heroina...]"""
import sys,json
from llave import *
R=range
def P(*a):
    o=[]
    for x in a:o+=list(x) if not isinstance(x,int) else [x]
    return o
CF={
'aramis':dict(clip=(761,762,763,764),s=180/386,x0=496,bx=8,ax=72,I=(27,57),
  A=P(R(3,40)),S=P(R(3,58)),U=P(R(3,67)),fin=''),
'dakota':dict(clip=(765,766,767,781),s=180/368,x0=506,bx=8,ax=76,I=(4,41),
  A=P(R(5,22),R(34,59)),S=P(R(6,31),R(47,72)),
  U=P(R(3,15),[13,12,11,10,11,12,13,14],R(14,24),[24,25,26,27,28],[30,31,31,32,33],[34,35,35,36],[37,38,38,39,39],[40,41,41],[33]*11,R(42,50),R(50,70)),fin='AU'),
'hoplita':dict(clip=(768,769,771,772),s=180/392,x0=485,bx=8,ax=73,I=(26,57),
  A=P(R(7,35),R(46,63)),S=P(R(9,25),R(30,63)),
  U=P(R(5,30),[30,31,32,33,34,35,36,29,28,27,28,29],[30,38,39,40,41,42,43,29,28,27,28,29],[30,44,45,46,47,48,49,29,28,27,28,29],[30,48,49,50,51,52,53,54,29,28,27,27,28,29],[30,50],R(51,69)),fin=''),
'hiedra':dict(clip=(773,774,775,777),s=180/368,x0=488,bx=8,ax=80,I=(31,62),
  A=P(R(5,15),R(20,53)),S=P(R(5,63)),U=P(R(4,15),R(17,28),R(32,60)),fin='ASU'),
'patina':dict(clip=(776,778,779,780),s=180/368,x0=472,bx=8,ax=91,I=(27,62),
  A=P(R(11,28),R(33,61)),S=P(R(8,66)),U=P(R(3,71)),fin='SU'),
'pixie':dict(clip=(2062,2063,2064,2065),s=180/366,x0=456,bx=8,ax=90,I=(32,70),
  A=P(R(10,16),R(20,24),[25],R(26,36),R(37,70)),S=P(R(6,46),R(50,69)),U=P(R(4,10),R(16,70)),fin='ASU'),
'sakura':dict(clip=(2066,2067,2068,2069),s=180/382,x0=536,bx=8,ax=57,I=(36,66),
  A=P(R(9,20),R(24,66)),S=P(R(7,20),R(23,32),R(34,62)),U=P(R(2,71),R(69,51,-1)),fin='ASU'),
'solenne':dict(clip=(2070,2071,2072,2074),s=180/366,x0=478,bx=8,ax=83,I=(12,50),
  A=P(R(4,18),R(23,66)),S=P(R(8,22),R(25,70)),U=P(R(4,12),R(17,70)),fin='ASU'),
'bigotes':dict(clip=(2078,2079,2080,2081),s=180/368,x0=518,bx=8,ax=69,I=(21,60),
  A=P(R(1,4),R(9,23),R(25,28),R(33,70)),S=P(R(8,38),R(41,64)),U=P(R(3,14),R(17,37),R(41,70)),fin='ASU'),
'carmin':dict(clip=(2082,2083,2084,2085),s=180/366,x0=516,bx=8,ax=77,I=(18,46),
  A=P(R(6,24),R(26,64)),S=P(R(1,14),R(15,32),R(34,68)),U=P(R(3,9),R(11,27),R(26,14,-1),R(15,27),R(26,14,-1),R(15,70)),fin='ASU'),
'cosmo':dict(clip=(2086,2087,2088,2089),s=180/367,x0=516,bx=8,ax=72,I=(23,58),
  A=P(R(4,12),R(12,36,3),R(37,47),R(49,72)),S=P(R(1,9),R(10,26),R(29,44),R(46,72)),U=P(R(4,19),R(26,36),R(35,27,-1),R(28,36),R(41,68)),fin='ASU'),
'chilena':dict(clip=(2090,2091,2092,2093),s=180/374,x0=472,bx=8,ax=82,I=(22,51),
  A=P(R(4,20),R(22,68)),S=P(R(8,24),R(25,72)),U=P(R(3,70)),fin='ASU'),
'merengue':dict(clip=(2094,2095,2096,2097),s=180/416,x0=486,bx=8,ax=73,fy=554,I=(27,55),
  A=P(R(4,15),R(16,23),R(26,68)),S=P(R(6,19),R(24,34),R(38,68)),U=P(R(3,9),R(11,66)),fin='ASU'),
'melodia':dict(clip=(2126,2127,2128,2129),s=180/366,x0=486,bx=8,ax=81,I=(22,59),
  A=P(R(4,42),R(48,68)),S=P(R(4,70)),U=P(R(5,68)),fin='ASU'),
'miel':dict(clip=(2130,2131,2132,2134),s=180/376,x0=480,bx=8,ax=87,I=(10,50),
  A=P(R(4,7),R(10,24),R(27,46),R(47,70)),S=P(R(4,16),R(28,70)),U=P(R(6,71)),fin='ASU'),
'morgana':dict(clip=(2133,2135,2136,2138),s=180/418,x0=486,bx=8,ax=72,fy=554,I=(32,61),
  A=P(R(3,7),R(11,17),R(24,32),R(34,70)),S=P(R(4,15),R(26,32),R(33,64),R(67,71)),U=P(R(5,14),R(17,50),R(53,71)),fin='ASU'),
'nova':dict(clip=(2137,2139,2140,2141),s=180/368,x0=516,bx=8,ax=67,I=(8,48),
  A=P(R(4,31),R(33,56)),S=P(R(4,24),R(31,60)),U=P(R(4,62)),fin='ASU'),
'tala':dict(clip=(2142,2143,2144,2145),s=180/367,x0=467,bx=8,ax=87,I=(6,45),
  A=P(R(4,15),R(20,42),R(45,66)),S=P(R(4,14),R(17,34),R(36,60)),U=P(R(4,9),R(12,70)),fin='ASU'),
'lupa':dict(clip=(2073,2075,2076,2077),s=180/366,x0=516,bx=8,ax=80,I=(27,55),
  A=P(R(2,12),R(15,22),R(24,64)),S=P(R(2,8),R(9,17),R(21,28),R(31,70)),
  U=P(R(1,25),R(15,25),R(15,25),R(27,42),R(33,42),R(33,70)),fin='ASU'),
# UR: Isabela, Kiara, Marina, Mei y Melisa
'estoque':dict(clip=(2104,2105,2106,2107),s=180/368,x0=506,bx=8,ax=69,I=(18,63),
  A=P(R(4,8),R(10,15),R(16,58)),S=P(R(4,7),R(10,18),R(26,59)),U=P(R(3,15),R(16,28),R(30,72)),fin='ASU'),
'ola':dict(clip=(2108,2109,2110,2111),s=180/368,x0=468,bx=8,ax=92,I=(5,47),
  A=P(R(5,16),R(28,32),R(34,66)),S=P(R(8,66)),U=P(R(4,22),R(24,46),R(28,46),R(28,70)),fin='ASU'),
'ancla':dict(clip=(2112,2113,2115,2114),s=180/376,x0=514,bx=8,ax=71,I=(27,61),
  A=P(R(3,58)),S=P(R(4,62)),U=P(R(4,24),R(22,17,-1),R(18,24),R(24,50),R(36,50),R(50,62)),fin='ASU'),
'mei':dict(clip=(2116,2117,2118,2119),s=180/366,x0=474,bx=8,ax=89,I=(5,45),
  A=P(R(4,13),R(15,60)),S=P(R(5,24),R(30,32),R(34,62)),U=P(R(6,12),R(20,48),R(30,48),R(48,72)),fin='ASU'),
'zumbi':dict(clip=(2120,2121,2123,2122),s=180/402,x0=478,bx=8,ax=85,I=(8,51),
  A=P(R(6,13),R(15,24),R(26,58)),S=P(R(4,7),R(9,20),R(23,29),[30],R(34,62)),U=P(R(3,23),R(25,70)),fin='ASU'),
# SSR: Akemi, Alba, Arcana, Aurelia y Circa
'dojo':dict(clip=(2147,2148,2154,2149),s=180/376,x0=472,bx=8,ax=76,I=(24,60),
  A=P(R(5,10),R(11,21),R(23,38),R(39,64)),S=P(R(5,8),R(9,48),R(50,66)),U=P(R(3,13,2),R(14,51),R(27,68)),fin='ASU'),
'faro':dict(clip=(2150,2151,2152,2153),s=180/366,x0=507,bx=8,ax=78,I=(1,49),
  A=P(R(6,17),R(19,23),R(25,46),R(46,68)),S=P(R(5,20),R(26,44),R(48,70)),U=P(R(4,20),R(22,70)),fin='ASU'),
'arcana':dict(clip=(2155,2156,2157,2158),s=180/368,x0=481,bx=8,ax=84,I=(8,46),
  A=P(R(5,10),R(13,22),R(23,66)),S=P(R(4,28),R(29,36),R(43,68)),U=P(R(4,20),R(23,34),R(35,41),R(47,65)),fin='ASU'),
'aurelia':dict(clip=(2159,2160,2161,2162),s=180/376,x0=508,bx=8,ax=70,fy=552,I=(25,60),
  A=P(R(4,13),R(21,46),R(47,66)),S=P(R(6,10),R(12,25),R(26,37),R(37,68)),U=P(R(5,14),R(15,30),R(33,38),R(40,68)),fin='ASU'),
'circa':dict(clip=(2163,2164,2165,2166),s=180/418,x0=507,bx=8,ax=65,fy=556,I=(18,54),
  A=P(R(5,8),R(10,22),R(23,52),R(53,66)),S=P(R(14,58),R(59,68)),U=P(R(5,9),R(10,20),R(23,31),R(36,71)),fin='ASU'),
# SSR: Coral, Cronia, Diana, Estela y Frida
'coral':dict(clip=(2167,2168,2169,2170),s=180/400,x0=488,bx=8,ax=72,I=(5,44),
  A=P(R(18,33),R(35,64)),S=P(R(11,64)),U=P(R(10,72)),fin='ASU',ini='ASU'),
'cronia':dict(clip=(2171,2172,2173,2174),s=180/366,x0=484,bx=8,ax=83,I=(26,61),
  A=P(R(5,23),R(26,66)),S=P(R(4,8),R(17,23),R(26,64)),U=P(R(3,6),R(11,71)),fin='ASU'),
'flecha':dict(clip=(2175,2176,2177,2178),s=180/366,x0=516,bx=8,ax=67,I=(18,63),
  A=P(R(5,22),R(24,64)),S=P(R(4,8),R(11,24),R(26,62)),U=P(R(3,36),R(35,22,-1),R(22,68)),fin='ASU'),
'estela':dict(clip=(2179,2186,2180,2181),s=180/368,x0=496,bx=8,ax=75,I=(17,62),
  A=P(R(4,60)),S=P(R(9,47),R(48,72)),U=P(R(4,68)),fin='ASU'),
'paleta':dict(clip=(2182,2183,2184,2185),s=180/378,x0=498,bx=8,ax=74,I=(21,57),
  A=P(R(5,20),R(25,60)),S=P(R(4,9),R(11,23),R(34,67)),U=P(R(4,16),R(18,23),R(26,66)),fin='ASU'),
# SSR: Lumina, Minerva, Nadia, Paola, Roxy, Vesper y Agata
'lumina':dict(clip=(2188,2189,2190,2191),s=180/368,x0=487,bx=8,ax=83,I=(24,60),
  A=P(R(6,23),R(27,64)),S=P(R(4,64)),U=P(R(4,29),R(32,69)),fin='ASU'),
'tomo':dict(clip=(2192,2193,2194,2195),s=180/370,x0=526,bx=8,ax=66,I=(5,50),
  A=P(R(5,60)),S=P(R(16,24),R(26,64)),U=P(R(3,8),R(11,68)),fin='ASU'),
'cromo':dict(clip=(2196,2197,2198,2199),s=180/366,x0=486,bx=8,ax=81,I=(14,56),
  A=P(R(5,60)),S=P(R(4,66)),U=P(R(6,38),R(15,38),R(24,38),R(38,62)),fin='ASU'),
'disco':dict(clip=(2200,2201,2202,2203),s=180/376,x0=502,bx=8,ax=73,I=(10,55),
  A=P(R(5,15),R(17,60)),S=P(R(5,26),R(28,60)),U=P(R(3,24),R(26,45),R(47,64)),fin='ASU'),
'roxy':dict(clip=(2205,2204,2206,2207),s=180/368,x0=496,bx=8,ax=82,I=(24,52),
  A=P(R(5,8),R(13,52)),S=P(R(11,24),R(25,60)),
  U=P(R(2,13),*[[14,15,16,16,17,18,19],[20,21,21,22,22,23,13]]*2,[14,15,16,16,17,18,19],R(24,34),[34,34,35,35],R(36,62)),fin='ASU'),
'vesper':dict(clip=(2208,2209,2210,2211),s=180/377,x0=468,bx=8,ax=87,I=(20,53),
  A=P(R(5,54)),S=P(R(4,14),R(15,54)),U=P(R(4,23),R(21,14,-1),R(15,23),R(21,14,-1),R(15,68)),fin='ASU'),
'reloja':dict(clip=(2212,2213,2214,2215),s=180/368,x0=516,bx=8,ax=70,I=(18,50),
  A=P(R(6,18),R(26,63)),S=P(R(8,14),R(24,42),R(43,68)),U=P(R(3,14),R(16,70)),fin='ASU'),
# SR: Amelia, Clara, Flora, Lola, Lucia, Margarita, Moka, Nerea, Paloma, Renata, Sofia y Valeria (x0 = pie)
'aguja':dict(clip=(2217,2218,2219,2220),s=180/406,x0=648,bx=8,ax=8,I=(16,58),
  A=P(R(5,58)),S=P(R(4,24),R(24,35,2),R(35,56)),U=P(R(5,60)),fin='ASU'),
'clic':dict(clip=(2221,2222,2223,2224),s=180/368,x0=640,bx=8,ax=8,I=(8,47),
  A=P(R(4,52)),S=P(R(4,28),R(30,44),R(47,58)),U=P(R(4,70)),fin='ASU'),
'flora':dict(clip=(2225,2226,2227,2228),s=180/368,x0=637,bx=8,ax=8,I=(9,53),
  A=P(R(6,52)),S=P(R(6,66)),U=P(R(4,8),R(9,62)),fin='ASU'),
'confeti':dict(clip=(2229,2230,2231,2232),s=180/372,x0=638,bx=8,ax=8,I=(129,161),
  A=P(R(5,24),R(25,60)),S=P(R(4,14),R(14,36,2),R(36,58)),U=P(R(3,67),R(68,72)),fin='ASU'),
'curita':dict(clip=(2233,2234,2235,2236),s=180/396,x0=628,bx=8,ax=8,I=(27,59),
  A=P(R(3,62)),S=P(R(4,24),R(25,62)),U=P(R(2,60)),fin='ASU'),
'hogaza':dict(clip=(2237,2238,2239,2240),s=180/398,x0=640,bx=8,ax=8,I=(6,61),pi=2,
  A=P(R(3,6),R(9,15),R(21,24),R(25,58)),S=P(R(4,31),R(33,56),[57]),U=P(R(4,9),R(12,23),R(25,29),R(31,72)),fin='ASU'),
'moka':dict(clip=(2241,2242,2243,2244),s=180/368,x0=642,bx=8,ax=8,I=(3,46),
  A=P(R(12,24),R(25,60)),S=P(R(3,12),R(20,35),R(36,60)),U=P(R(10,62)),fin='ASU'),
'anzuelo':dict(clip=(2245,2246,2247,2248),s=180/366,x0=640,bx=8,ax=8,I=(5,45),
  A=P(R(4,66)),S=P(R(3,31),R(31,47,2),R(47,60)),U=P(R(4,42),R(40,32,-1),R(33,72)),fin='ASU'),
'mariposa':dict(clip=(2249,2250,2251,2252),s=180/378,x0=632,bx=8,ax=8,I=(14,61),
  A=P(R(6,23),R(25,49)),S=P(R(5,31),R(42,58)),U=P(R(8,66)),fin='ASU'),
'chispa':dict(clip=(2253,2254,2255,2256),s=180/368,x0=644,bx=8,ax=8,I=(14,42),
  A=P(R(6,16),R(17,54)),S=P(R(2,5),[13,14],R(26,63)),U=P([1,2],R(3,20),R(24,72)),fin='ASU'),
'girasol':dict(clip=(2257,2258,2259,2260),s=180/368,x0=643,bx=8,ax=8,I=(7,49),
  A=P(R(7,24),R(26,64)),S=P(R(3,8),R(9,50)),U=P(R(6,13),R(14,43),R(44,66)),fin='ASU'),
'brasa':dict(clip=(2261,2262,2263,2264),s=180/368,x0=636,bx=8,ax=8,I=(18,60),
  A=P(R(5,62)),S=P([1,2],R(3,64)),U=P(R(4,66)),fin='ASU'),
# Heroe de temporada: Claude, la pirata del monito. A = apunta (17) + un tiro (el juego regresa a ese cuadro por cada bala) + guarda el arma; U = salto + 6 tiros iguales
'claude':dict(clip=(2276,2277,2278,2279),s=180/406,x0=645,bx=8,ax=8,I=(4,50),pi=2,I2=(2282,R(6,66,3)),                           # I2 = segundo reposo (muerde el platano), va despues del primero en la misma hoja
  A=P(R(4,9),R(10,20,2),R(22,29),R(30,64)),S=P(R(6,58)),
  U=P(R(4,17),R(18,24,2),*[R(37,44)]*6,R(45,70)),fin='ASU')}
N9=('aguja','clic','flora','confeti','curita','hogaza','moka','anzuelo','mariposa','chispa','girasol','brasa','claude')
BAJO=('claude','circa','curita','hogaza','confeti','mariposa')      # llegan casi al borde de arriba: ahi solo se difumina la orilla
VERDE=('aguja','flora','anzuelo','mariposa','girasol')
N8=('lumina','tomo','cromo','disco','roxy','vesper','reloja')
N7=('coral','cronia','flecha','estela','paleta')
N6=('dojo','faro','arcana','aurelia','circa')
N5=('estoque','ola','ancla','mei','zumbi');FYH={'claude':574,'zumbi':558,'coral':556}
N4=('pixie','sakura','solenne','lupa','bigotes','carmin','cosmo','chilena','merengue','melodia','miel','morgana','nova','tala')+N5+N6+N7+N8+N9;VE=('pixie','bigotes','merengue');SOLO=0;FY=544;AYB=187
fy=lambda h:FYH.get(h,FY)
X=np.arange(1280,dtype=np.float32)[None]
rampa=lambda a,b:np.clip((b-X)/(b-a),0,1)            # 1 antes de a, 0 despues de b
def mascara(h,k,i):
    if h=='claude' and k!='S':return rampa(1075,1150)                                            # chispas que ya volaron
    if h=='dakota':
        if k=='A':return rampa(1090,1180)
        if k=='U':return rampa(1050,1150)
        if k=='S':
            if i<56:return None
            c=np.repeat(rampa(765,785),720,0);c[:442]=rampa(742,790);t=min(1,(i-55)/5);return rampa(960,1160)*(1-t)+c*t
    if h=='hiedra' and k=='A' and i>=26:
        t=max(0,min(1,(i-33)/7));return rampa(880,1090)*(1-t)+rampa(790,830)*t
    if h=='patina' and k=='A' and i>=49:return rampa(753,759)
    if h=='hoplita':return rampa(1130,1230)
    if h=='zumbi' and k=='A' and i>=28:return rampa(958,972)      # la gota de miel es su proyectil
    if h=='ancla' and k=='S' and i>=36:return rampa(1060,1140)*np.clip((X-150)/90,0,1)
    if h=='bigotes' and k=='A' and i>=36:return rampa(880,925) if i<49 else rampa(893,905)      # el gatito sale volando: es su proyectil (gato())
    if h=='chilena':                                                                             # el balon pateado lo pone el juego
        if k=='A' and 31<=i<48:return rampa(792,822)
        if k=='S' and 40<=i<58:return rampa(858,884)
        if k=='U' and 23<=i<42:return rampa(806,814)
    if h=='nova' and k=='U':return np.clip((X-368)/140,0,1)**1.5*rampa(930,1010)
    if h=='cosmo' and k=='S' and i>=38:return rampa(800,850)                                      # la bala que viaja no
    if h=='flora' and k=='A' and i>=31:return rampa(884,900)                                      # gotas sueltas
    if h=='brasa':
        if k=='A' and i>=32:return rampa(782,800)
        if k=='U':return rampa(880,955)
    if h=='anzuelo':                                                                             # el hilo largo: el anzuelo lo lanza el juego
        if k=='A' and i>=24:e=min(90,max(0,i-42)*15);return rampa(985+e,1015+e)
        if k in'SU' and i>=14:return rampa(1080,1240)
    if h=='vesper':                                                                              # virotes y estaca ya disparados
        if k=='A' and i>=26:return rampa(950,990)
        if k=='S' and i>=38:return rampa(925,945)
        if k=='U' and i>=33:return rampa(950,1005)
    if h=='cromo':
        if k=='A' and i>=28:return rampa(1000,1060)
        if k=='S' and i>=27:return rampa(1060,1120)
        if k=='U' and i>=15:return rampa(960,1010)
    if h=='reloja' and k=='A' and i>=42:return rampa(850,880) if i<46 else rampa(940,980)          # el engrane lanzado
    if h=='flecha':                                                                              # la flecha que ya salio la pone el juego
        if k=='A' and i>=36:return rampa(822,836)
        if k=='S' and (24<=i<33 or i>=43):return rampa(852,872)
        if k=='U' and i>=37:return rampa(860,930)
    return None
def sirena(q,u,j,n):
    """Coral: reposo de cuerpo entero con la cola de su ulti (cuadro 10) en vez de botas; la aleta se mece"""
    y=np.arange(720)[:,None];x=np.arange(1280)[None];t=u.copy();z=t[...,:3]
    oro=((z[...,0]>z[...,2]*1.6)&(z[...,0]>120)&(z[...,1]>70)&(x>530)&(x<585)&(y>440)).astype(np.uint8);oro=cv2.dilate(oro,np.ones((9,9),np.uint8))
    t[...,:3]=cv2.inpaint(np.clip(z,0,255).astype(np.uint8),oro,7,cv2.INPAINT_TELEA);t[...,3]*=((y>=492)|((x<530)&(y>330)))
    a=np.clip((545-x)/115,0,1.2).astype(np.float32)**1.4*9*np.sin(2*np.pi*j/n);p=t.copy();p[...,:3]*=p[...,3:]/255
    p=cv2.remap(p,np.broadcast_to(x.astype(np.float32),(720,1280)).copy(),(y+a).astype(np.float32),cv2.INTER_LINEAR)
    top=lambda w:int(np.nonzero((w[...,3]>200).any(1))[0][0]);z=q[...,:3];oro=(z[...,0]>z[...,2]*1.6)&(z[...,0]>110)&(x<596)
    oro=cv2.dilate(oro.astype(np.uint8),np.ones((9,9),np.uint8))>0;c=q.copy();c[...,3]*=~((y>=498)&(x>572)&~oro)
    A=c[...,3:]/255;o=c[...,:3]*A+p[...,:3]*(1-A);al=A*255+p[...,3:]*(1-A);return np.dstack([o*255/np.maximum(al,1),al])
def gato(q):
    """quita de la mano de Camila el gatito que sale lanzado (naranja y su contorno), sin tocar mano ni cabello"""
    H=cv2.cvtColor(np.clip(q[...,:3]/255,0,1).astype(np.float32),cv2.COLOR_RGB2HSV)
    m=((H[...,0]>8)&(H[...,0]<42)&(H[...,1]>.42)&(q[...,3]>40)).astype(np.uint8);m[:,:742]=0;m[:292]=0;m[:322,:838]=0
    K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17));m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,K),K);m[:,:742]=0;m[:318,:838]=0
    m=np.maximum(m,((cv2.dilate(m,np.ones((25,25),np.uint8))>0)&(H[...,2]<.3)&(X>742)&(np.arange(720)[:,None]>338)).astype(np.uint8))   # restos del contorno
    q[...,3]*=1-cv2.blur(m.astype(np.float32),(3,3));return q
def ojosm(q,f,k):
    """devuelve lo verde encerrado en su cuerpo (los ojos de Morgana), que no toca el fondo"""
    f=f.astype(np.float32);d=f[...,1]-np.maximum(f[...,0],f[...,2]);v=(d>8).astype(np.uint8);n,L,E,_=cv2.connectedComponentsWithStats(v,connectivity=8)
    mx=np.zeros(n);np.maximum.at(mx,L.ravel(),d.ravel());ok=(mx<175)&(E[:,4]>12)&(E[:,4]<900);ok[0]=False
    m=cv2.dilate(ok[L].astype(np.uint8),np.ones((3,3),np.uint8))>0;m&=q[...,3]>60
    if k=='U':m[:,:600]=0;m[:,745:]=0;m[:240]=0;m[410:]=0
    q[m]=np.dstack([f,np.full(f.shape[:2],255,np.float32)])[m];return q
def pelo(q,f,k):
    """el cabello menta de Melodia se queda como es; notas, arco y brillo si se limpian de verde"""
    g=llave(f,True,.36);H=cv2.cvtColor((f/255).astype(np.float32),cv2.COLOR_RGB2HSV);m=((H[...,0]>(134 if k=='U' else 112))&(H[...,0]<182)&(g[...,3]>250)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,L,E,_=cv2.connectedComponentsWithStats(m,connectivity=8);ok=E[:,4]>250;ok[0]=False
    m=cv2.dilate(ok[L].astype(np.uint8),np.ones((3,3),np.uint8))>0;q[m]=g[m];return q
def baja(q,i):
    """Miel cae del brinco mas abajo y mas alta: se regresa a su piso y casi a su tamano"""
    t=min(1,max(0,(i-9)/6));e=1-.12*t;u=min(1,max(0,(i-15)/9));fy=544+68*u;x=645
    M=np.float32([[e,0,x-e*x],[0,e,544-e*fy]]);p=q.copy();p[...,:3]*=p[...,3:]/255
    p=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.4),M,(1280,720),flags=cv2.INTER_LINEAR);p[...,:3]/=np.maximum(p[...,3:]/255,1e-3);return np.clip(p,0,255)
# el cuerpo crece o pisa mas abajo por tramos: (cuadro, cuanto baja, escala)
PISOS={('curita','S'):[(4,0,1),(5,62,.95),(9,78,.92),(20,78,.92),(26,78,.88),(47,78,.88),(52,78,.92),(57,78,.92),(59,55,.92),(62,60,.9)],
 ('chispa','U'):[(2,0,1),(3,122,.85),(36,122,.85),(37,127,.78),(39,137,.74)],
 ('brasa','S'):[(2,0,1),(3,65,.86)],('brasa','U'):[(5,0,1),(6,25,1),(7,50,.95),(9,72,.9),(56,72,.9),(57,50,.93),(59,50,.93),(60,0,1)]}
def pisos(q,h,k,i):
    T=np.array(PISOS[h,k],float);d=np.interp(i,T[:,0],T[:,1]);e=np.interp(i,T[:,0],T[:,2])
    if d==0 and e==1:return q
    x=CF[h]['x0'];p=q.copy();p[...,:3]*=p[...,3:]/255
    p=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.4),np.float32([[e,0,x-e*x],[0,e,544-e*(544+d)]]),(1280,720),flags=cv2.INTER_LINEAR);p[...,:3]/=np.maximum(p[...,3:]/255,1e-3);return np.clip(p,0,255)
PAL={}
def paleta_verde(h):
    """tonos verdes o menta que si son de ella: salen de su reposo y del final quieto de su basico (ojos anime)"""
    if h in PAL:return PAL[h]
    c=CF[h]['clip'];n=np.zeros((32,32,32),np.int32)
    for v,L in((lee(c[0]),(0,8,16,24,60)),(lee(c[1]),(60,64,68))):
        for i in L:
            f=v[i].astype(np.int16);d=f[...,1]-np.maximum(f[...,0],f[...,2]);a=cv2.erode((d<115).astype(np.uint8),np.ones((3,3),np.uint8),iterations=2)>0
            m=a&(d>4);w=v[i][m]>>3;np.add.at(n,(w[:,0],w[:,1],w[:,2]),1)
    b=(n>=24).astype(np.uint8);o=b.copy()
    for ax in(0,1,2):
        for t in(1,-1):o|=np.roll(b,t,ax)
    PAL[h]=o>0;return PAL[h]
def verdes(q,f,h,k,i=0):
    w=f>>3;m=paleta_verde(h)[w[...,0],w[...,1],w[...,2]];d=f.astype(np.int16);d=d[...,1]-np.maximum(d[...,0],d[...,2]);m&=(d>4)&(d<130)
    if h=='aguja' and k=='A' and 21<=i<=26:m[:,745:]=0       # el tajo es blanco, no menta
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n,L,E,_=cv2.connectedComponentsWithStats(m,connectivity=8);ok=E[:,4]>=14;ok[0]=False
    m=ok[L];q[m]=np.dstack([f,np.full(f.shape[:2],255,np.uint8)]).astype(np.float32)[m];return q
def sola(q):
    """solo ella: fuera la gota que cae en el reposo"""
    n,L,E,_=cv2.connectedComponentsWithStats((q[...,3]>60).astype(np.uint8),connectivity=8);b=cv2.dilate((L==1+np.argmax(E[1:,4])).astype(np.uint8),np.ones((3,3),np.uint8));q[...,3]*=b;return q
PISO={('dojo','S'):(8,15,43,.9),('dojo','U'):(12,18,12,.97),('disco','A'):(15,23,90,.82),('vesper','S'):(13,16,24,1),('vesper','U'):(0,1,58,.9)}
def piso(q,h,k,i):
    """en su clip crece y pisa mas abajo: vuelve a su piso y casi a su tamano (i0,i1,cuanto baja,escala)"""
    a,b,d,e=PISO[h,k];t=min(1,max(0,(i-a)/(b-a)));e=1-(1-e)*t;x=CF[h]['x0']+(CF[h]['ax']-8)/CF[h]['s'];p=q.copy();p[...,:3]*=p[...,3:]/255
    p=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.4),np.float32([[e,0,x-e*x],[0,e,544-e*(544+d*t)]]),(1280,720),flags=cv2.INTER_LINEAR);p[...,:3]/=np.maximum(p[...,3:]/255,1e-3);return np.clip(p,0,255)
def tono(q,h,k=''):
    c=q[...,:3];r,g,b=c[...,0],c[...,1],c[...,2]
    if h=='hiedra':return q
    if h in N4:                                        # brillos: del verde del fondo a su color
        if h not in VE:c[...,1]=np.minimum(g,np.maximum(r,b))
        H=cv2.cvtColor(np.clip(c/255,0,1).astype(np.float32),cv2.COLOR_RGB2HSV);t,s,v=H[...,0],H[...,1],H[...,2];al=q[...,3]
        if k=='U' and h=='carmin':m=(t>12)&(t<130)&(al<238);t[m]=3;s[m]=np.maximum(s[m],.62)
        if k in'SU' and h in('bigotes','merengue'):m=(t>42)&(t<(138 if h=='merengue' else 146))&(s>.05)&((al<250)|(v>.72));t[m]=338;s[m]*=.5
        if h in VE:m=(t>48)&(t<128)&(s>.58)&(v>.6);t[m]=335 if h=='merengue' else 47;s[m]*=.45 if h=='merengue' else .85
        elif h=='nova':m=(t>24)&(t<100)&(s<.5)&(np.arange(720)[:,None]>430);s[m]*=.2                   # polvo gris
        elif h in('dojo','aurelia'):m=(t>36)&(t<110)&(s<.5);s[m]*=.2                                  # polvo y aura blancos
        elif h=='arcana' and k!='I':m=(t>80)&(t<250)&(s<.6)&(v>.35);t[m]=276;s[m]=np.maximum(s[m],.25)   # destellos morados
        elif h=='sakura':m=(t>14)&(t<80)&(al<225);t[m]=342;s[m]*=.55
        elif h=='estoque':m=al<250;s[m]*=.25
        elif h=='ola':m=(t>120)&(t<186)&(al<240);t[m]=190
        elif h=='ancla':m=(t>90)&(t<200)&(al<245);t[m]=206
        elif h=='mei':
            if k=='A':m=(t>46)&(t<140);t[m]=43
            else:m=((t>49)&(t<150)&(s>.1))|((t>22)&(t<=49)&(al<215));t[m]=11
        elif h in N9:
            W=lambda m,t0,s0=None,sm=1:(t.__setitem__(m,t0),s.__setitem__(m,np.maximum(s[m]*sm,s0 or 0)))
            if h=='aguja':
                if k=='U':W((t>14)&(t<200)&(al<245),350,.35);n=cv2.dilate((al<235).astype(np.uint8),np.ones((13,13),np.uint8))>0;W(n&(t>18)&(t<90)&(s>.5)&(v>.25),352)
                else:m=(t>40)&(t<200)&(al<245);s[m]*=.2
            elif h=='clic':
                if k=='U':W((t>46)&(t<150),45)
                else:m=(t>40)&(t<200)&(al<245);s[m]*=.25
            elif h=='flora':
                if k=='U':W((t>14)&(t<130)&(al<240),335,None,.6);W((t>35)&(t<130)&(v>.75)&(s>.07)&(s<.45)&(np.arange(720)[:,None]>330),335,None,.6)
                W((t>=100)&(t<200)&(al<250),196)
            elif h=='confeti':W((t>46)&(t<150)&(al<252),46)
            elif h=='curita':
                if k=='U':W((t>14)&(t<200)&(al<245),345,.12,.6)
                else:m=(t>40)&(t<200)&(al<245);s[m]*=.2
            elif h=='hogaza':
                if k=='U':W((t>46)&(t<150)&(al<252),44)
                else:m=(t>40)&(t<200)&(al<250);s[m]*=.2
            elif h=='moka':
                if k=='U':W(((t>42)&(t<150)&(al<252))|((t>47)&(t<150)&(s>.2)),40)
                else:m=(t>40)&(t<200)&(al<250);s[m]*=.2
            elif h=='anzuelo':W((t>90)&(t<200)&(al<245),195)
            elif h=='mariposa':
                if k=='U':W((t>14)&(t<200)&(al<245),330,.12,.6)
                else:W((t>46)&(t<130)&(al<250),48)
            elif h=='chispa':W((t>=75)&(t<200)&(al<252),196);W((t>34)&(t<75)&(al<252),30);
            elif h=='girasol':W((t>46)&(t<150)&(al<252),46)
            elif h=='claude':W((t>46)&(t<150)&(al<252)&(s>.35),40);m=(t>40)&(t<200)&(al<250)&(s<=.35);s[m]*=.15   # fogonazo dorado, humo gris
            elif h=='brasa':W((t>80)&(t<205)&(al<253),200)
        elif h=='tomo':m=(t>70)&(t<230)&(al<250);t[m]=268;s[m]=np.clip(s[m],.15,.45);m=(t>46)&(t<=70);t[m]=44
        elif h=='cromo':
            m=(t>36)&(t<130)&(al<248)
            if k=='S':w=(t>60)&(t<190)&(al<250);s[w]*=.15;m&=~w
            if k=='U':m|=(t>48)&(t<130)&(s>.1)
            t[m]=32 if k=='U' else 38
        elif h=='disco' and k=='U':m=(t>14)&(t<150)&(al<245);t[m]=325;s[m]=np.maximum(s[m],.3)
        elif h=='roxy':
            if k=='U':m=((t>14)&(t<150)&(al<245))|((t>47)&(t<150)&(s>.1));t[m]=4;s[m]=np.maximum(s[m],.45)
            else:m=(t>40)&(t<180)&(al<245);s[m]*=.2
        elif h=='vesper':
            m=(t>60)&(t<190)&(al<250);s[m]*=.2
            if k=='U':
                m=((t>12)&(t<=60)&(al<235))|((t>49)&(t<150)&(s>.15));t[m]=356;s[m]=np.maximum(s[m],.5)
                al[(np.arange(720)[:,None]>585)&(v<.3)&(al<205)]=0          # la sombra pintada: el juego ya pone la suya
        elif h=='coral':m=(t>120)&(t<188)&(al<240);t[m]=192
        elif h=='cronia':
            m=(t>46)&(t<150)&(s>.1)
            if k=='U':w=(al<240)&(t>75)&(t<230);s[w]*=.25;t[w]=265;m&=~w
            t[m]=44
        elif h=='flecha':m=(t>46)&(t<140)&(al<(250 if k=='U' else 200));t[m]=46
        elif h=='estela' and k!='I':m=(t>75)&(t<235)&(al<245);t[m]=268;s[m]=np.maximum(s[m],.2);m=(t>46)&(t<=75);t[m]=45
        elif h=='paleta' and k=='U':m=(t>28)&(t<125)&(al<245);t[m]=27
        elif h=='paleta' and k=='S':m=(t>120)&(t<186)&(al<245);t[m]=190;m=(t>46)&(t<=120)&(al<245);t[m]=44
        else:m=(t>46)&(t<85)&(s>.12);t[m]=44+np.clip(t[m]-46,0,14)*.2
        q[...,:3]=cv2.cvtColor(H,cv2.COLOR_HSV2RGB)*255
        if h in N5+N7+N8+N9:al*=np.clip(al/70,.15,1)          # el resplandor se apaga sin dejar orilla
        q[...,3]*=np.clip((np.arange(720,dtype=np.float32)[:,None]-(2 if h in BAJO else 6))/(8 if h in BAJO else 44),0,1)
        return q
    c[...,1]=np.minimum(g,np.maximum(r,b))
    if h in('hoplita','patina'):
        H=cv2.cvtColor(np.clip(c/255,0,1).astype(np.float32),cv2.COLOR_RGB2HSV);t,s=H[...,0],H[...,1]
        if h=='hoplita':m=(t>45)&(t<115)&(s>.12);t[m]=43+np.clip(t[m]-45,0,10)*.2
        else:m=(t>140)&(t<197)&(s>.06);t[m]=201-np.clip(197-t[m],0,30)*.1;H[...,2][m]=np.minimum(1,H[...,2][m]*1.05)
        q[...,:3]=cv2.cvtColor(H,cv2.COLOR_HSV2RGB)*255
    return q
def ojos(v,i):
    """Melisa: a medio reposo el video le cambiaba los ojos de barrita a anime; se le ponen los del cuadro 6 siguiendo la cabeza"""
    if i<17 or 47<=i<=49:return v[i]
    a=v[6];x0,y0,x1,y1=520,150,740,250;T=a[y0:y1,x0:x1];m=cv2.matchTemplate(v[i][y0-24:y1+24,x0-16:x1+16],T,cv2.TM_SQDIFF);_,_,(px,py),_=cv2.minMaxLoc(m);dx,dy=px-16,py-24
    X0,Y0,X1,Y1=OJ;f=v[i].astype(np.float32);w=np.zeros((Y1-Y0,X1-X0,1),np.float32);w[3:-3,3:-3]=1;w=cv2.GaussianBlur(w,(5,5),0)[...,None]
    d=f[Y0+dy:Y1+dy,X0+dx:X1+dx];d[:]=d*(1-w)+a[Y0:Y1,X0:X1]*w;return f.astype(np.uint8)
OJ=(556,276,714,334)
def ojosc(v,i):
    """Claude: el video le cerraba los ojos casi todo el reposo; se le ponen los de barrita del cuadro 4 siguiendo la cabeza (y parpadea una vez)"""
    if i<11 or 32<=i<=35:return v[i]
    a=v[4];x0,y0,x1,y1=560,176,720,262;T=a[y0:y1,x0:x1];m=cv2.matchTemplate(v[i][y0-24:y1+24,x0-24:x1+24],T,cv2.TM_SQDIFF);_,_,(px,py),_=cv2.minMaxLoc(m);dx,dy=px-24,py-24
    X0,Y0,X1,Y1=602,288,716,336;f=v[i].astype(np.float32);w=np.zeros((Y1-Y0,X1-X0,1),np.float32);w[3:-3,3:-3]=1;w=cv2.GaussianBlur(w,(5,5),0)[...,None]
    d=f[Y0+dy:Y1+dy,X0+dx:X1+dx];d[:]=d*(1-w)+a[Y0:Y1,X0:X1]*w;return f.astype(np.uint8)
def piernas(q,b):
    """Marina: el video la ponia a marchar; las piernas se quedan quietas y solo respira de la cintura para arriba"""
    top=lambda z:int(np.nonzero((z[...,3]>200).any(1))[0][0])
    dy=top(q)-top(b);o=b.copy();H=468;o[H-30:H]=b[H+4];u=np.zeros((720,1280),bool);u[:H+dy]=1;u[:482+dy,:588]=1
    z=q[...,:3];g=((z[...,0]>z[...,2]*1.5)&(z[...,0]>70)&(q[...,3]>120)).astype(np.uint8);g[:,:628]=0;g[520:]=0   # catalejo
    u|=(cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((11,11),np.uint8))>0)&(q[...,3]>0)&(np.arange(720)[:,None]<506+dy)
    o[u]=q[u];o[H-30:H+dy,:][~u[H-30:H+dy,:]]=0 if dy>-30 else 0;return o
C={}
def limpia(q):
    """fuera motitas del video: grupitos muy chicos o casi transparentes, y la orilla del cuadro"""
    a=q[...,3];a[:,:6]=0;a[:,-6:]=0;a[:6]=0;a[-6:]=0
    n,L,E,_=cv2.connectedComponentsWithStats((a>8).astype(np.uint8),connectivity=8);mx=np.zeros(n);np.maximum.at(mx,L.ravel(),a.ravel())
    mal=(E[:,4]<26)|(mx<70)|((E[:,4]<80)&(mx<135));mal[0]=False;a[mal[L]]=0;return q
def cuadro(h,k,i,v):
    n=(h,k,i)
    if n in C:return C[n]
    f=ojos(v,i) if h=='zumbi' and k=='I' else ojosc(v,i) if h=='claude' and k=='I' else v[i]
    if h=='chispa' and k=='S' and i>=13:f=np.ascontiguousarray(f[:,::-1])                          # el video la hacia disparar hacia atras
    q=tono(limpia(llave(f,h=='hiedra' or h in VE,.36 if h in VE else .62)),h,k)
    if h in('melodia','reloja'):q=pelo(q,v[i],k)
    if h in VERDE:q=verdes(q,f,h,k,i)
    if h in('flora','brasa') and k=='I':q=sola(q)
    m=mascara(h,k,i)
    if h=='bigotes' and k=='A' and 36<=i<51:q=gato(q)
    if h=='morgana' and (k in'AS' or k=='U' and (i<34 or i>49)) or h=='flecha' and k!='I':
        c=q[345:].copy();q=ojosm(q,v[i],k)
        if h=='flecha':q[345:]=c                       # solo los ojos
    if h=='miel' and k=='A':q=baja(q,i)
    if (h,k) in PISOS:
        if h=='brasa' and k=='S':z=f.astype(np.int16);q[...,3][(z[...,1]-np.maximum(z[...,0],z[...,2])>10)&(np.arange(720)[:,None]>583)]=0   # la sombra pintada
        q=pisos(q,h,k,i)
        if h=='brasa' and k=='S':q[546:]=0
    if (h,k) in PISO:q=piso(q,h,k,i)
    if m is not None:q[...,3]*=m
    if h=='sakura' and k=='I' and i!=45:               # pies fijos: el video la hacia dar pasitos
        y=514;q[y:]=cuadro(h,k,45,v)[y:]
    if h=='ancla' and k=='I' and i!=8:q=piernas(q,cuadro(h,k,8,v))
    C[n]=q;return q
def hiedra_u(v,i):
    if i<=20:return cuadro('hiedra','U',i,v)
    b=cuadro('hiedra','U',20,v).copy();c=cuadro('hiedra','U',17,v);q=llave(v[i],1);y1=432
    m=(c[...,3]>0);m[y1:]=0;b[m]=q[m];return b
def une(a,b,t):
    """mezcla premultiplicada (para volver al reposo sin brinco)"""
    A,B=a[...,3:]/255,b[...,3:]/255;al=A*(1-t)+B*t;c=(a[...,:3]*A*(1-t)+b[...,:3]*B*t)/np.maximum(al,1e-4);return np.dstack([c,al*255])
def reposo(h,d,V):
    a,b=d['I'];rep=[cuadro(h,'I',i,V['I']) for i in R(a,b,d.get('pi',1))]
    if h=='coral':u=cuadro(h,'U',10,V['U']);rep=[sirena(q,u,j,b-a) for j,q in enumerate(rep)];C.update({(h,'I',i):sirena(cuadro(h,'I',i,V['I']),u,i-a,b-a) for i in R(a-4,a)})
    for j in R(4):                                       # el final del ciclo se funde con lo que va antes del inicio
        i=a-4+j
        if i>=0:rep[len(rep)-4+j]=une(rep[len(rep)-4+j],cuadro(h,'I',i,V['I']),(j+1)/5)
    if 'I2' in d:                                        # se funde con el reposo normal al entrar y al salir
        n2,l2=d['I2'];w=lee(n2);e=[cuadro(h,'J',i,w) for i in l2]
        e[0]=une(rep[0],e[0],.5);e[-2]=une(e[-2],rep[0],.33);e[-1]=une(e[-1],rep[0],.67);rep=rep+e
    return rep
def grande(h):
    """reposo para la ficha al doble de resolucion (360 px de alto), recortado a su caja: a/hf_<id>.webp y H en ART"""
    from PIL import Image
    t=open('../../../index.html',encoding='utf-8').read();i=t.index('const ART=')+10;a=json.JSONDecoder().raw_decode(t[i:])[0][h]
    d=CF[h];V={k:lee(n) for k,n in zip('IU',(d['clip'][0],d['clip'][3])) if k=='I' or h=='coral'};s=d['s'];rep=reposo(h,d,V);C.clear();ax0=d['x0']+(d['ax']-d['bx'])/s
    u=np.zeros((720,1280),np.uint8)
    for q in rep:u|=cv2.morphologyEx((q[...,3]>40).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    ys,xs=np.nonzero(u);X=lambda x:(x-ax0)*s+a['ax'];Y=lambda y:(y-fy(h))*s+a['ay']-1
    x0=max(0,int(np.floor(X(xs.min())))-1);y0=max(0,int(np.floor(Y(ys.min())))-1);x1=min(a['fw'],int(np.ceil(X(xs.max()+1)))+1);y1=min(a['fh'],int(np.ceil(Y(ys.max()+1)))+1);w,H=x1-x0,y1-y0
    M=np.float32([[2*s,0,(a['ax']-ax0*s-x0)*2],[0,2*s,(a['ay']-1-fy(h)*s-y0)*2]]);n=len(rep);cols=min(n,16000//(2*w));o=np.zeros((2*H*-(-n//cols),2*w*cols,4),np.uint8);k=1/(2*s)
    for j,q in enumerate(rep):
        z=q.copy();z[...,:3]*=z[...,3:]/255
        if k>1.05:z=cv2.GaussianBlur(z,(0,0),.32*k)
        z=cv2.warpAffine(z,M,(2*w,2*H),flags=cv2.INTER_CUBIC if k<=1.05 else cv2.INTER_LINEAR);al=np.clip(z[...,3:],0,255);z[...,:3]=np.where(al>0,z[...,:3]*255/np.maximum(al,1e-3),0);z[...,3:]=np.where(al<10,0,al)
        o[j//cols*2*H:(j//cols+1)*2*H,j%cols*2*w:(j%cols+1)*2*w]=np.clip(z,0,255).astype(np.uint8)
    f=f'../../../a/hf_{h}.webp';Image.fromarray(o).save(f,quality=82,alpha_quality=90,method=5);r=dict(x=x0,y=y0,w=w,h=H,c=cols);import os;print(h,o.shape,n,a['ni'],os.path.getsize(f)//1024,'KB',flush=True);return r
def corre(h):
    d=CF[h];FY=d.get('fy',544);V={k:lee(n) for k,n in zip('IASU',d['clip'])};s=d['s'];r={}
    rep=reposo(h,d,V)
    L={'I':rep}
    for k in 'ASU':
        L[k]=[hiedra_u(V[k],i) if h=='hiedra' and k=='U' else cuadro(h,k,i,V[k]) for i in d[k]]
        if k in d.get('ini',''):L[k]=[une(rep[0],L[k][0],t) for t in(.3,.65)]+L[k]
        if k in d['fin']:
            u=L[k][-1];L[k]+=[une(u,rep[0],t) for t in(.2,.45,.7,.9)]
    ax0=d['x0']+(d['ax']-d['bx'])/s                      # x del pie en el clip
    def hoja(ks):
        u=np.zeros((720,1280),bool)
        for k in ks:
            for q in L[k]:u|=cv2.morphologyEx((q[...,3]>(12 if h in N4 else 40)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
        ys,xs=np.nonzero(u);x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
        ax=round((ax0-x0)*s+3,1);ay=round((fy(h)-y0)*s+3+1,1);W=int(np.ceil((x1-x0)*s))+6;H=int(np.ceil((y1-y0)*s))+7
        return x0,y0,x1,y1,W,H,ax,ay
    def guarda(k,B,cols):
        x0,y0,x1,y1,W,H,ax,ay=B;N=len(L[k]);f=(N+cols-1)//cols;o=np.zeros((H*f,W*cols,4),np.uint8);dx=ax-(ax0-x0)*s;dy=ay-1-(fy(h)-y0)*s
        for j,q in enumerate(L[k]):o[j//cols*H:j//cols*H+H,j%cols*W:j%cols*W+W]=achica(q[y0:y1,x0:x1],s,dx,dy,W,H)
        o[o[...,3]<10]=0
        if SOLO:np.savez_compressed(f'/tmp/s5/{h}_{k.lower()}.npz',np.stack([o[j//cols*H:j//cols*H+H,j%cols*W:j%cols*W+W] for j in range(N)]));return
        from PIL import Image
        f=f'o/nl_{h}_{k.lower()}.webp';Image.fromarray(o).save(f,quality=86,alpha_quality=92,method=5);import os;print('  ',f,o.shape[1],o.shape[0],N,os.path.getsize(f)//1024,'KB',flush=True)
    B=hoja('IA');guarda('I',B,len(L['I']));cA=min(len(L['A']),16000//B[4]);guarda('A',B,cA)
    r.update(fw=B[4],fh=B[5],ax=B[6],ay=B[7],ni=len(L['I']),na=len(L['A']),cA=cA)
    for k,p in(('S','s'),('U','u')):
        B=hoja(k);c=min(len(L[k]),16000//B[4]);guarda(k,B,c)
        r.update({f'n{p}':len(L[k]),f'{p}fw':B[4],f'{p}fh':B[5],f'{p}ax':B[6],f'{p}ay':B[7],f'c{k}':c})
    C.clear();return r
if __name__=='__main__':
    import os
    J=json.load(open('o/m.json')) if os.path.exists('o/m.json') else {}
    if '--cuadros' in sys.argv:SOLO=1;sys.argv.remove('--cuadros')
    if '--grande' in sys.argv:
        G=json.load(open('/tmp/hf.json')) if os.path.exists('/tmp/hf.json') else {}
        for h in sys.argv[2:]:G[h]=grande(h);json.dump(G,open('/tmp/hf.json','w'))
        sys.exit()
    for h in sys.argv[1:] or CF:
        print(h,flush=True);J[h]=corre(h);json.dump(J,open('o/m.json','w'),indent=1,default=float)
        print('  ',J[h])
