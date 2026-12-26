# cuerpo compartido de los titanes chibi: pelo, cara, ropa, brazos y poses. Suelo en y=147, cuello en y=94, cabeza escalada 1.5
from mot import *
E_=1.18
GO=('#fff2b4','#f2bd45','#b8792a','#6a4418'); AG=('#ffffff','#d8e0f0','#9aa6c4','#4a5478'); WD=('#d8a068','#a06a3a','#6e4222','#40240f'); BR=('#b07a4c','#7e4c2a','#54301a','#321a0e')
NE=('#5a5a6c','#2c2c38','#1a1a24','#0a0a10'); BLA=('#ffffff','#f2f2f8','#c8c8da','#8886a4'); CR=('#fff8ea','#f4e6c8','#d8c098','#9a7c54'); RJ=('#ff8a72','#de3238','#a01a2a','#560a16')
SK1=('#fff0e0','#ffd9bd','#eeb092','#c07a62'); SK2=('#ffe6c8','#f6c694','#dc9a66','#a4643c'); SK3=('#e8b488','#c98a5a','#9c623a','#643a20')
g2=lambda f:(lambda P:P) if f<0 else (lambda P:[(160-q[0],)+tuple(q[1:]) for q in P])
gc=lambda f:(lambda P:P) if f<0 else (lambda P:[(163-q[0],)+tuple(q[1:]) for q in P])
def cen(P): return [q[:2] for q in P]
# ------------------------------------------------ pelo
def mech(p,P,w,pal,raya=1):
    m=p.taper(P,w); p.part(m,pal[1]); p.put(m&~sh(m,-2,-1),pal[2]); p.put(m&~sh(m,1,1),pal[0])
    if raya:
        Q=p.cur(P)[3:]; Q=Q[:max(4,int(len(Q)*.8))]; p.put(p.line([tuple(a) for a in Q[::8]]),pal[3],m)
    return m
def masa(p,P,pal,s=2):
    m=p.poly(P); p.part(m,pal[1]); p.put(m&~sh(m,-s,-s),pal[2]); p.put(m&~sh(m,1,1),pal[0]); return m
def ola(w,y0=70,a=.035,f=.05):
    return lambda P:[(q[0]+math.sin(w+q[1]*f)*max(0,q[1]-y0)*a,)+tuple(q[1:]) for q in P]
def _dos(p,L,pal,o):
    for f in(-1,1):
        g=g2(f)
        for P,w in L: mech(p,o(g(P)),w,pal)
def pelo_atras(p,t,pal,w):
    """melena que cae por detras del cuerpo (coordenadas del cuerpo)"""
    o=ola(w)
    if t=='ondas': _dos(p,[([(60,56),(36,72),(28,96),(38,116),(26,134),(16,128)],(26,26,22,16,9,.6)),([(56,60),(46,86),(48,110),(40,128),(46,141)],(24,24,20,13,.6))],pal,o)
    elif t=='liso': _dos(p,[([(62,40),(40,66),(34,100),(34,134)],(30,32,26,.6)),([(60,44),(46,80),(44,112),(48,142)],(26,28,22,.6))],pal,o)
    elif t=='medio': _dos(p,[([(62,40),(42,62),(37,86),(34,110)],(28,30,22,.6)),([(60,50),(48,76),(47,98),(52,116)],(24,24,18,.6))],pal,o)
    elif t=='puntas': _dos(p,[([(60,44),(30,58),(18,84),(2,96)],(26,26,16,.5)),([(60,54),(34,80),(28,108),(8,124)],(26,26,18,.5)),([(58,60),(44,94),(44,120),(30,142)],(26,26,18,.5)),([(62,60),(58,100),(60,142)],(20,20,.5))],pal,o)
    elif t=='rizos':
        for f in(-1,1):
            g=g2(f)
            for P,ww in(([(60,40),(36,56),(26,80),(32,100),(20,116),(26,128),(36,124)],(26,26,22,18,13,8,3)),([(58,56),(44,82),(38,104),(46,120),(36,136),(28,132)],(24,24,20,14,9,3)),([(54,50),(28,64),(10,78),(8,92),(18,94)],(20,18,12,7,2))): mech(p,o(g(P)),ww,pal)
    elif t=='cola': # coleta alta a un lado
        mech(p,o([(66,14),(38,2),(18,22),(20,56),(26,84),(10,108)]),(12,24,27,23,15,.5),pal); mech(p,o([(60,18),(36,16),(30,48),(38,78),(30,98)]),(10,16,17,11,.5),pal)
    elif t=='colaluenga':
        mech(p,o([(66,12),(36,-4),(12,20),(12,62),(22,100),(4,136)]),(12,26,30,27,18,.5),pal); mech(p,o([(60,18),(32,16),(26,56),(36,92),(24,122)]),(10,18,19,13,.5),pal)
    elif t=='coletas':
        for f in(-1,1):
            g=g2(f); mech(p,o(g([(48,34),(26,34),(12,60),(18,92),(6,116)])),(10,22,24,17,.5),pal); mech(p,o(g([(46,38),(30,48),(26,76),(32,100)])),(9,14,13,.5),pal)
    elif t=='coletasr': # coletas con las puntas enroscadas
        for f in(-1,1):
            g=g2(f); mech(p,o(g([(48,36),(26,38),(16,66),(26,92),(12,110),(2,104),(8,96)])),(10,20,22,16,11,6,2),pal); mech(p,o(g([(46,40),(30,54),(30,82),(38,104),(30,114)])),(9,13,12,7,1),pal)
def chongos(p,pal,x=57,y=18,r=11,adorno=None):
    for f in(-1,1):
        X=x if f<0 else 163-x; m=p.disc(X,y,r,r*.94); p.part(m,pal[1]); p.put(m&~sh(m,-2,-2),pal[2]); p.put(m&~sh(m,1,1),pal[0])
        for P in([(X-r*.7,y+r*.3),(X-r*.1,y-r*.5),(X+r*.6,y-r*.4)],[(X-r*.3,y+r*.7),(X+r*.25,y),(X+r*.8,y+r*.1)]): p.put(p.line(P),pal[3],m)
        if adorno:
            q=p.taper([(X-f*r*.2-r*.55,y+r*.86),(X-f*r*.2+r*.55,y+r*.86)],(4,4)); p.vol(q,adorno,1)
def chongo(p,pal,x=80,y=10,r=12):
    m=p.disc(x,y,r,r*.9); p.part(m,pal[1]); p.put(m&~sh(m,-2,-2),pal[2]); p.put(m&~sh(m,1,1),pal[0])
    for P in([(x-r*.8,y+r*.2),(x-r*.1,y-r*.5),(x+r*.7,y-r*.2)],[(x-r*.4,y+r*.7),(x+r*.2,y+r*.1),(x+r*.9,y+r*.3)]): p.put(p.line(P),pal[3],m)
def nuca(p,t,pal):
    """pelo detras de la cara (coordenadas de cabeza)"""
    m=masa(p,[(64,24),(53,36),(49,54),(51,72),(57,81,c),(66,80),(72,66)],pal); p.put(m,pal[2]); p.put(m&~sh(m,1,1),pal[1])
    if t in('bob','bobp','bobr'):
        for f in(-1,1):
            g=gc(f)
            if t=='bob': P=[(66,28),(53,34),(46,50),(45,68),(50,82),(60,86,c),(66,80),(68,58)]
            elif t=='bobp': P=[(66,28),(53,34),(46,48),(44,64),(38,76,c),(48,75),(47,86,c),(56,82),(62,88,c),(66,78),(68,58)]
            else: P=[(66,28),(51,34),(44,48),(41,62),(46,72),(43,80),(52,87),(62,84),(67,76),(68,58)]
            m=masa(p,g(P),pal); p.put(p.line(g([(56,40),(51,58),(54,78)])),pal[3],m)
def lados(p,t,pal,L=84):
    """mechones que caen a los lados de la cara, por delante"""
    for f in(-1,1):
        g=gc(f)
        if t=='lisos': mech(p,g([(60,46),(56,60),(57,(60+L)/2),(55,L)]),(9,10,8,.5),pal)
        elif t=='ondas': mech(p,g([(60,50),(54,64),(58,76),(52,L)]),(10,10,8,.5),pal)
        elif t=='cortos': mech(p,g([(60,46),(57,58),(60,68)]),(9,8,.5),pal)
        elif t=='rizo': mech(p,g([(60,48),(53,62),(57,74),(49,84),(43,80),(47,75)]),(10,10,8,6,4,1.4),pal)
BASE_=[(60,56),(55,44),(58,31),(69,22),(82,19),(95,22),(105,31),(109,44),(106,60)]
FL=dict(
 picos=[(102,52),(97.5,54),(95.5,47,c),(92.5,55,c),(89,48),(86.5,46,c),(84,56.5,c),(80,49),(77,46,c),(74,56,c),(70.5,50),(68,48,c),(65.6,58,c),(63,50)],
 recto=[(102,54,c),(97,53,c),(96,50,c),(94,54,c),(88,54.6),(87,51,c),(85,55,c),(79,55),(78,51.4,c),(76,55,c),(70,55),(69,52,c),(67,56,c),(63,57,c)],
 lado=[(102,56),(99,50),(96,47,c),(93,46),(88,44),(83,40,c),(82,46),(78,51),(74,54,c),(73,50),(70,55),(65,60,c),(63,54)],
 ladod=[(103,60,c),(99,56),(97,49,c),(94,57,c),(90,54),(88,47,c),(84,53,c),(80,48),(76,43),(71,39,c),(68,44),(64,56,c),(62,50)],
 partido=[(103,60,c),(100,54),(97,48),(91,42),(83,36,c),(76,42),(69,48),(65,55),(63,62,c),(62,52)],
 mechudo=[(103,56,c),(100,50),(97,58,c),(94,50),(91,62,c),(87,54),(84,66,c),(80,54),(77,50,c),(74,58,c),(71,50),(66,57,c),(63,50)],
 corto=[(104,52,c),(100,47),(98,53,c),(94,45),(90,50,c),(86,43),(81,49,c),(77,43),(72,50,c),(69,44),(64,53,c),(62,47)],
 rizado=[(103,55),(100,50),(97,54),(93,49),(89,53.6),(85,48),(81,53),(77,48),(73,54),(69,49),(65,56),(62,51)])
VET=dict(picos=[(77,46),(86.5,46),(96,47),(68,48)],recto=[(78,52),(87,52),(96,51),(69,53)],lado=[(83,41),(74,52),(93,46),(66,55)],ladod=[(71,40),(88,48),(80,48),(97,50)],partido=[(83,37),(74,43),(92,43),(66,52)],mechudo=[(77,50),(87,54),(97,56),(70,51)],corto=[(77,43),(86,43),(94,45),(69,45)],rizado=[(77,48),(85,48),(93,49),(69,50)])
def fleco(p,t,pal,brillo=1):
    F_=FL[t]; fr=p.poly(BASE_+F_); p.part(fr,pal[1])
    p.put(p.poly([(100,26),(109,42),(106,60),(101,50),(101,38)]),pal[2],fr); p.put(p.poly([(57,44),(60,56),(63,50),(60,42)]),pal[2],fr)
    pu=[q for q in F_ if len(q)>2]
    for i,q in enumerate(F_):       # sombra al borde derecho de cada mechon
        if len(q)>2 and q[1]>=50: p.put(p.poly([(q[0],q[1],c),(q[0]+1.6,q[1]-5),(q[0]+4,q[1]-9,c),(q[0]+2.2,q[1]-3)]),pal[2],fr)
    for i,(x,y) in enumerate(VET[t]): p.put(p.line([(x,y),(x+(x-81)*.0-1+(i%2)*1.6,y-9),(82+(x-82)*.55,27)]),pal[3],fr)
    if t=='rizado':
        for x,y in((66,30),(76,25),(88,25),(98,30),(104,42),(60,44)): p.put(p.line([(x-4,y+2),(x,y-1.6),(x+4,y+1)]),pal[2],fr)
    if brillo:
        for P in([(63,45,c),(64.6,39),(68,35,c),(67,42)],[(71,41,c),(73,35),(77,32.5,c),(75,40)],[(81,39,c),(82,33.6),(86,32.6,c),(85,39)],[(90,40,c),(90.6,34),(95,36,c),(95,42)]): p.put(p.poly(P),pal[0],fr)
    return fr
# ------------------------------------------------ cara
def cara(p,S_,rub='#ff9fa0',bajo=50,oreja=1):
    if oreja: er=p.poly([(59,55),(54,54.5),(51.5,59),(54,66),(60,68.5,c),(63,61)]); p.vol(er,S_,1); p.put(p.poly([(58,57.5),(55.5,58.5),(56.5,63),(59.5,65)]),S_[2],er)
    fc=p.poly([(62,42,c),(62,62),(64,69),(70,75),(79,78.4),(88,75.6),(94,69.6),(96.4,63),(96.5,54),(96,42,c)]); p.part(fc,S_[1]); p.put(fc&~sh(fc,0,-2)&(p.yy>70),S_[2])
    p.put(p.poly([(62,42,c),(96,42,c),(96,bajo),(84,bajo+3),(74,bajo+3),(66,bajo+6),(62,bajo+11,c)]),S_[2],fc)
    for x in(66.5,92): p.put(p.disc(x,70,2.6,1.4),rub,fc)
    return fc
def ojos(p,C_,ceja,Q,fc,pest=1,boca='dientes',ang=1.6):
    """ojos encendidos. C_=(iris, luz, centro, orilla)"""
    fu=Q.get('furia',0)>.5; ce=Q.get('cerrados',0)>.5
    if ce:
        for x,s in((71,1),(90,-1)): p.put(p.taper([(x-5.5,61),(x,64.4),(x+5.5,61)],(1.4,2,1.4)),ceja); p.put(p.taper([(x-6,55.4-s*1.4),(x,55.4),(x+6,55.4+s*1.4)],(1.2,2,1.2)),ceja)
        p.put(p.taper([(78,73.6),(82,73),(86,73.6)],(1,1.3,1)),'#4a1420'); return
    for x,s in((71,1),(90,-1)):
        g=.8 if fu else 0
        m=p.poly([(x-5.4-g,58-s*ang-g,c),(x+5.4+g,58+s*ang-g,c),(x+4.6+g,65),(x,68+g),(x-4.6-g,65)]); p.put(dil(m),C_[3]); p.put(m,C_[0]); r=1.25 if fu else 1; q=p.disc(x,62.6,3.6*r,3.8*r)&m; p.put(q,C_[1]); p.put(p.disc(x,62.6,1.9*r,2.2*r),C_[2])
        p.put(p.taper([(x-6.6,55-s*(ang+.2)),(x,56),(x+6.6,55+s*(ang+.2))],(1.2,2.2,1) if pest else (1.6,2.8,1.6)),ceja)
        if pest: p.put(p.taper([(x-s*5,59),(x-s*7.4,56.6),(x-s*9.4,55.6)],(2.2,1.6,.5)),C_[3]); p.put(p.taper([(x-s*5.4,61.6),(x-s*8.6,60.2)],(1.7,.5)),C_[3])
    for P_ in([(64,67),(67.5,71),(66,75)],[(95.5,66),(92,70),(93.5,74)]): p.put(p.line(P_),C_[0],fc)
    if fu or Q.get('boca'):
        m=p.poly([(75,71,c),(88,71,c),(87,78),(81.5,79.6),(76.5,78)]); p.part(m,'#5e1420','#2a0a12'); p.put(m&(p.yy<72.8),'#ffffff'); p.put(m&p.disc(81.6,79,3.2,2),'#e0484e')
    elif boca=='dientes':
        m=p.poly([(74.5,74.6,c),(76.5,71,c),(87,71,c),(89,74.6,c),(86.5,75.6,c),(77,75.6,c)]); p.part(m,'#ffffff','#4a1420'); p.put(m&(np.abs(p.yy-73.3)<.36),'#4a1420'); [p.put(p.line([(x,71),(x,75.4)]),'#4a1420',m) for x in(78.6,81.8,85)]
    elif boca=='sonrisa':
        m=p.poly([(73.6,70,c),(78,71.6),(85.4,71.6),(90,69.4,c),(87,74.8),(81.6,76.6),(76.4,75)]); p.part(m,'#ffffff','#4a1420'); p.put(p.line([(75.4,72.6),(81.6,74),(88,72.2)]),'#c8b4c0',m); [p.put(p.line([(x,71),(x,76)]),'#4a1420',m) for x in(78.4,81.8,85.2)]
    elif boca=='colmillo':
        p.put(p.taper([(75,73.4),(81.6,74.6),(89,71.6)],(1.2,1.6,1)),'#4a1420'); m=p.poly([(83.4,74.4,c),(88.6,72.6,c),(86.8,78,c)]); p.part(m,'#ffffff','#4a1420')
    elif boca=='seria': p.put(p.taper([(76.6,74),(81.6,72.8),(87,74)],(1.2,1.6,1.2)),'#4a1420')
def llamas(p,C_,w):
    z=int(round(w*18/TAU))
    for x,s in((71,-1),(90,1)):
        k=(0,.8,1.4,.6)[(z+(s>0)*2)%4]; y=58
        p.put(p.taper([(x+s*3,y+4),(x+s*9,y-1-k),(x+s*(15+k*2),y-8-k*1.5)],(6.5,4.4,.4)),C_[0]); p.put(p.taper([(x+s*3,y+4),(x+s*8,y-k*.8),(x+s*(12+k),y-5-k)],(3.6,2.4,.3)),C_[1])
# ------------------------------------------------ manos y brazos
def mano(p,x,y,S_,r=6.4):
    m=p.disc(x,y,r,r*.95); p.vol(m,S_,1)
    for d in(-2,1.4): p.put(p.line([(x+d,y-r*.5),(x+d+.4,y+r*.5)]),S_[3],m)
    return m
AT=dict(cadera=([(56,99),(42,106),(40,117)],(48,121)),abajo=([(58,99),(46,109),(41,120)],(39,125)),lado=([(56,99),(41,104),(28,108)],(22,110)),arriba=([(56,99),(41,95),(31,82)],(29,76)),pecho=([(58,100),(48,112),(58,118)],(66,116)))
def brazo(p,P,H,man,S_,k=1.):
    """man = (tipo, paleta, puno, guante): larga, globo, corta, ancha, nada, metal"""
    t,pal,pun,gua=(tuple(man)+(None,)*4)[:4]; hp=gua or S_; a,b,d=P[0],P[1],P[2]
    if t in('nada','corta','globo','tirante'):
        m=p.taper([a,b,d],(13*k,12*k,10.4*k)); p.vol(m,S_,2)
        if t=='corta': u=lerp(a,b,.95); m=p.taper([a,lerp(a,b,.5),u],(16*k,17*k,16.6*k)); p.vol(m,pal,2); pun and _aro(p,lerp(a,b,.6),u,17*k,pun)
        if t=='globo': q=lerp(a,b,.42); m=p.disc(q[0],q[1],10*k,9.4*k); p.vol(m,pal,2); [p.put(p.line([(q[0]+e,q[1]-6),(q[0]+e*1.5,q[1]+7)]),pal[2],m) for e in(-3,2)]; pun and _aro(p,lerp(a,b,.6),lerp(a,b,1.05),14*k,pun)
        if gua: m=p.taper([lerp(b,d,.1),d,lerp(d,H,.5)],(12.6*k,13*k,13*k)); p.vol(m,gua,2)
    elif t=='ancha':
        u=lerp(b,d,.7); v=(d[0]-b[0],d[1]-b[1]); L=math.hypot(*v)+1e-6; nx,ny=-v[1]/L,v[0]/L; s=1 if ny>0 else -1; nx*=s; ny*=s
        m=p.poly([(a[0]-nx*7,a[1]-ny*7,c),(b[0]-nx*7,b[1]-ny*7),(d[0]-nx*7,d[1]-ny*7,c),(d[0]+nx*18-v[0]/L*1,d[1]+ny*18-v[1]/L*1,c),(b[0]+nx*13,b[1]+ny*13),(a[0]+nx*7,a[1]+ny*7,c)]); p.vol(m,pal,2)
        if pun: q=p.taper([(d[0]-nx*7,d[1]-ny*7),(d[0]+nx*17,d[1]+ny*17)],(4.4,4.4)); p.vol(q,pun,1)
    else:
        m=p.taper([a,b,d],(15*k,14.4*k,12*k)); p.vol(m,pal,2)
        if t=='metal':
            q=p.disc(a[0]-(1 if a[0]<80 else -1)*3,a[1]-1,9.6*k,8.6*k); p.vol(q,pal,2); q=p.taper([lerp(b,d,.1),d],(14*k,13*k)); p.vol(q,pal,2)
        if pun: _aro(p,lerp(b,d,.74),d,13.6*k,pun)
    return mano(p,H[0],H[1],hp,6.6*k)
def _aro(p,a,b,w,pal):
    v=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*v)+1e-6; nx,ny=-v[1]/L*w/2,v[0]/L*w/2; q=p.taper([(b[0]-nx,b[1]-ny),(b[0]+nx,b[1]+ny)],(4.6,4.6)); p.vol(q,pal,1); return q
# ------------------------------------------------ piernas y pies
def piernas(p,t,pal,pie,ppal,x2=(66,94),S_=SK1,suela=None):
    """t: piel, medias (pal), pantalon (pal), mallas (pal a media pierna). pie: bota, botin, zapato, tenis, sandalia, descalza, patin, metal"""
    for x in x2:
        if t=='pantalon': m=p.poly([(x-10,114,c),(x+10,114,c),(x+9,138,c),(x-9,138,c)]); p.vol(m,pal,2)
        elif t=='bombacho': m=p.poly([(x-11,113,c),(x+11,113,c),(x+12.6,126),(x+8,136,c),(x-8,136,c),(x-12.6,126)]); p.vol(m,pal,3)
        else:
            m=p.poly([(x-8,116,c),(x+8,116,c),(x+7.4,140,c),(x-7.4,140,c)]); p.vol(m,S_ if t in('piel','mallas') else pal,2)
            if t=='mallas': m=p.poly([(x-8,127,c),(x+8,127,c),(x+7.6,140,c),(x-7.6,140,c)]); p.vol(m,pal,2)
        if pie in('bota','botalta'):
            y=124 if pie=='botalta' else 129
            m=p.poly([(x-10,y,c),(x+10,y,c),(x+12,141),(x+11,146.5,c),(x-11,146.5,c),(x-11,140)]); p.vol(m,ppal,2); p.put(m&(p.yy>143.6),ppal[3]); q=p.taper([(x-10,y+1),(x+10,y+1)],(4,4)); p.vol(q,suela or ppal,1)
        elif pie=='botin': m=p.poly([(x-9,133,c),(x+9,133,c),(x+12,141),(x+11.6,146.5,c),(x-11,146.5,c),(x-10,140)]); p.vol(m,ppal,2); p.put(m&(p.yy>143.6),(suela or ppal)[3])
        elif pie=='zapato': m=p.poly([(x-10,138,c),(x+9,137,c),(x+13,142),(x+12,146.5,c),(x-10.4,146.5,c)]); p.vol(m,ppal,2); p.put(m&(p.yy>144.4),ppal[3]); p.put(p.taper([(x-6,136),(x+6,136)],(2,2)),ppal[2])
        elif pie=='tenis':
            m=p.poly([(x-10,135,c),(x+7,135,c),(x+13,141),(x+13,146.5,c),(x-11,146.5,c)]); p.vol(m,ppal,2); p.put(m&(p.yy>143),'#ffffff'); p.put(m&(p.yy>145.4),'#b8b8cc'); [p.put(p.line([(x+1+e*3,137.4+e*1.6),(x+5+e*3,136.4+e*2)]),(suela or BLA)[0],m) for e in(0,1)]
        elif pie=='sandalia':
            m=p.poly([(x-8,138,c),(x+8,138,c),(x+11,144,c),(x-9,144,c)]); p.vol(m,S_,1); q=p.poly([(x-10,143.4,c),(x+12,143.4,c),(x+12,146.5,c),(x-10,146.5,c)]); p.vol(q,ppal,1); [p.ln(P,ppal[1],None,(2.4,2.4)) for P in([(x-8,138),(x+9,143)],[(x+8,136),(x-8,142)])]
        elif pie=='descalza':
            m=p.poly([(x-8,138,c),(x+8,138,c),(x+12,143),(x+11.4,146.5,c),(x-9,146.5,c)]); p.vol(m,S_,2); [p.put(p.line([(x+5+e*2.6,143.6),(x+5.4+e*2.6,146)]),S_[3],m) for e in(0,1)]
        elif pie=='metal':
            m=p.poly([(x-10,126,c),(x+10,126,c),(x+11,140),(x-10,140)]); p.vol(m,ppal,2); m=p.poly([(x-11,138,c),(x+10,138,c),(x+14,143),(x+13,146.5,c),(x-11,146.5,c)]); p.vol(m,ppal,2); q=p.poly([(x-9,125,c),(x,121),(x+9,125,c),(x+7,131),(x-7,131)]); p.vol(q,ppal,1)
        elif pie=='patin':
            m=p.poly([(x-9,130,c),(x+8,130,c),(x+12,137),(x+12,141,c),(x-10,141,c)]); p.vol(m,ppal,2); [p.put(p.line([(x+1,132+e*3),(x+7,132+e*3.2)]),(suela or AG)[2],m) for e in(0,1)]
# ------------------------------------------------ faldas y ropa de abajo
def falda(p,t,pal,w=0,orla=None,y=110):
    o=ola(w,112,.05,.06)
    if t=='corta': m=p.poly([(61,y-4,c),(99,y-4,c),(108,y+10),(114,y+19,c),(103,y+22),(91.5,y+19.4,c),(80,y+23),(68.5,y+19.4,c),(57,y+22),(46,y+19,c),(52,y+10)]); r=[[(66,y),(58,y+18)],[(94,y),(102,y+18)],[(80,y),(80,y+21)]]
    elif t=='plisada': m=p.poly([(62,y-3,c),(98,y-3,c),(108,y+17,c),(100,y+19.4,c),(94,y+17.6,c),(87,y+20,c),(80,y+18,c),(73,y+20,c),(66,y+17.6,c),(60,y+19.4,c),(52,y+17,c)]); r=[[(80+a*.7,y-1),(80+a*1.1,y+18)] for a in(-20,-10,0,10,20)]
    elif t=='larga': m=p.poly(o([(62,y-4,c),(98,y-4,c),(110,y+12),(122,y+27),(124,y+36,c),(36,y+36,c),(38,y+27),(50,y+12)])); r=[[(68,y),(56,y+18),(50,y+34)],[(92,y),(104,y+18),(110,y+34)],[(80,y+4),(80,y+34)]]
    elif t=='recta': m=p.poly(o([(62,y-4,c),(98,y-4,c),(103,y+14),(106,y+32,c),(54,y+32,c),(57,y+14)])); r=[[(72,y+4),(69,y+30)],[(88,y+4),(91,y+30)]]
    elif t=='tubo': m=p.poly([(61,y-4,c),(99,y-4,c),(103,y+12),(102,y+20,c),(58,y+20,c),(57,y+12)]); r=[[(70,y+4),(68,y+18)],[(90,y+4),(92,y+18)]]
    elif t=='picos': m=p.poly(o([(62,y-4,c),(98,y-4,c),(110,y+8),(118,y+22,c),(106,y+18),(99,y+30,c),(91,y+18),(80,y+31,c),(69,y+18),(61,y+30,c),(54,y+18),(42,y+22,c),(50,y+8)])); r=[[(70,y),(62,y+20)],[(90,y),(98,y+20)],[(80,y),(80,y+24)]]
    elif t=='tutu':
        for k,(dy,ex) in enumerate(((9,10),(4,4),(0,0))):
            m=p.poly([(62,y-3,c),(98,y-3,c),(118+ex,y+8+dy),(124+ex,y+13+dy,c)]+[(124+ex-(i+.5)*(88+2*ex)/8,y+(18 if i%2==0 else 13)+dy) for i in range(8)]+[(36-ex,y+13+dy,c),(42-ex,y+8+dy)]); p.vol(m,pal if k!=1 else (pal[0],pal[0],pal[1],pal[2]),2)
        r=[[(80+a*.7,y),(80+a*1.5,y+13)] for a in(-22,-11,0,11,22)]; [p.put(p.line(q),pal[2],m) for q in r]; return m
    elif t=='short':
        m=p.poly([(60,y-4,c),(100,y-4,c),(104,y+14,c),(83,y+15,c),(80,y+7,c),(77,y+15,c),(56,y+14,c)]); r=[[(80,y-2),(80,y+7)]]
    elif t=='hakama': m=p.poly(o([(62,y-4,c),(98,y-4,c),(109,y+14),(114,y+33,c),(84,y+35,c),(80,y+16,c),(76,y+35,c),(46,y+33,c),(51,y+14)])); r=[[(70,y),(62,y+32)],[(90,y),(98,y+32)],[(76,y+2),(70,y+33)],[(84,y+2),(90,y+33)]]
    p.vol(m,pal,3)
    for q in r: p.put(p.line(q),pal[2] if t in('plisada',) else pal[3],m)
    if orla: p.put(m&~sh(m,0,-4),orla[1]); p.put(m&~sh(m,0,-4)&sh(m&~sh(m,0,-4),0,-1),orla[0]); p.put(m&~sh(m,0,-1),orla[3])
    return m
def saco(p,pal,w=0,largo=26,forro=None,orla=None):
    """cola de saco o gabardina abierta al frente"""
    o=ola(w,112,.05,.06); L=108+largo
    m=p.poly(o([(60,104,c),(76,104,c),(73,116),(68,L,c),(56,L+2),(42,L-2,c),(50,118)])); p.vol(m,pal,3); orla and (p.put(m&~sh(m,0,-3),orla[1]),p.put(m&~sh(m,-3,0)&(p.yy>112),orla[1]))
    n=p.poly(o([(100,104,c),(84,104,c),(87,116),(92,L,c),(104,L+2),(118,L-2,c),(110,118)])); p.vol(n,pal,3); orla and (p.put(n&~sh(n,0,-3),orla[1]),p.put(n&~sh(n,3,0)&(p.yy>112),orla[1])); return m|n
def capa(p,pal,w=0,ancho=1.,largo=140,orla=None,forro=None):
    o=ola(w,96,.06,.05); a=ancho; X=lambda x:80+(x-80)*a
    m=p.poly(o([(58,90,c),(102,90,c),(X(120),108),(X(130),largo-8),(X(134),largo,c),(X(112),largo-4),(X(96),largo+3,c),(80,largo-3),(X(64),largo+3,c),(X(48),largo-4),(X(26),largo,c),(X(30),largo-8),(X(40),108)])); p.vol(m,pal,3)
    if forro: p.put(ero(m,3)&(p.xx>X(44))&(p.xx<X(116)),forro)
    for P in([(X(48),104),(X(42),largo-6)],[(X(112),104),(X(118),largo-6)]): p.put(p.line(o(P)),pal[3],m)
    if orla: p.put(m&~sh(m,0,-4),orla[1]); p.put(m&~sh(m,0,-1),orla[3])
    return m
# ------------------------------------------------ torso
TO=[(60,92,c),(100,92,c),(100,104),(98,112,c),(62,112,c),(60,104)]
def torso(p,pal,k=2): m=p.poly(TO); p.vol(m,pal,k); return m
def cinto(p,pal,y=110,hb=None,an=3.4,x=(58,102)):
    m=p.poly([(x[0],y-an+1,c),(x[1],y-an+1,c),(x[1]+.6,y+an,c),(x[0]-.6,y+an,c)]); p.vol(m,pal,1)
    if hb: q=p.poly([(75.4,y-an,c),(84.6,y-an,c),(84.6,y+an+1,c),(75.4,y+an+1,c)]); p.vol(q,hb,1); p.put(ero(q,2),pal[2])
    return m
def cuello(p,t,pal,S_=SK1):
    if t=='v': p.put(p.poly([(71,92,c),(89,92,c),(80,103,c)]),S_[1]); p.put(p.poly([(71,92,c),(89,92,c),(87,95,c),(73,95,c)]),S_[2]); [p.vol(p.taper(P,(3.6,3.4)),pal,1) for P in([(70,91.6),(80,104)],[(90,91.6),(80,104)])]
    elif t=='redondo': p.put(p.disc(80,92,9,4.4)&(p.yy>91.4),S_[1]); m=p.taper([(70,92),(74,96.4),(80,97.6),(86,96.4),(90,92)],(3,3,3,3,3)); p.vol(m,pal,1)
    elif t=='alto': m=p.poly([(67,88,c),(93,88,c),(92,96,c),(68,96,c)]); p.vol(m,pal,1)
    elif t=='camisa': [p.vol(p.poly(P),pal,1) for P in([(80,95,c),(70,90,c),(66,96),(73,102,c)],[(80,95,c),(90,90,c),(94,96),(87,102,c)])]
    elif t=='kimono':
        p.put(p.poly([(72,92,c),(88,92,c),(80,101,c)]),S_[1]); m=p.taper([(92,91),(80,102),(70,110)],(5,5,4)); p.vol(m,pal,1); m=p.taper([(68,91),(79,102),(90,111)],(5,5,4)); p.vol(m,pal,1)
    elif t=='escote': m=p.poly([(68,92,c),(92,92,c),(90,98),(80,99.6),(70,98)]); p.put(m,S_[1]); p.put(m&(p.yy<94.4),S_[2]); p.vol(p.taper([(67,97),(80,100.6),(93,97)],(3,3,3)),pal,1)
    elif t=='tubo': m=p.poly([(60,91,c),(100,91,c),(100,98),(80,99),(60,98)]); p.put(m,S_[1]); p.put(m&(p.yy<93.6),S_[2]); p.put(p.line([(66,97),(80,95.6),(94,97)]),S_[2]); p.vol(p.taper([(60,98.6),(70,97),(80,99.4),(90,97),(100,98.6)],(3,3,3,3,3)),pal,1)
def moño(p,x,y,k,pal,cola=1):
    if cola: [p.vol(p.taper([(x,y),(x+f*4*k,y+6*k),(x+f*6*k,y+13*k)],(3*k,4*k,3*k)),pal,1) for f in(-1,1)]
    for f in(-1,1): m=p.poly([(x,y,c),(x+f*9*k,y-6*k),(x+f*11*k,y),(x+f*9*k,y+5*k)]); p.vol(m,pal,1); p.put(p.line([(x+f*3*k,y),(x+f*7*k,y-1*k)]),pal[3],m)
    m=p.disc(x,y,2.8*k); p.vol(m,pal,1)
def botones(p,L,pal=GO,r=1.8): [p.vol(p.disc(x,y,r),pal,1) for x,y in L]
def hombrera(p,pal,f,t='placa',x=54,y=95,k=1.):
    X=x if f<0 else 160-x
    if t=='placa':
        for d in(5,0): m=p.disc(X+f*d*.5,y+d,10*k-d*.3,7.4*k); m&=(p.yy<y+d+4); p.vol(m,pal,2)
    elif t=='bola': m=p.disc(X,y,9.4*k,8.4*k); p.vol(m,pal,2)
    elif t=='fleco':
        m=p.poly([(X-f*8,y-6,c),(X+f*4,y-5),(X+f*9,y+1,c),(X-f*7,y+2,c)]); p.vol(m,pal,2); [p.put(p.line([(X-f*6+f*e*4,y+3),(X-f*6+f*e*4,y+7)]),pal[1]) for e in range(4)]
def estrella(p,x,y,r,pal,k=.42,n=5,rot=0,ol=OL):
    P=[]
    for i in range(n*2): a=math.radians(rot+i*180/n-90); q=r if i%2==0 else r*k; P.append((x+math.cos(a)*q,y+math.sin(a)*q,c))
    m=p.poly(P,.42); p.vol(m,pal,1,ol); return m
def corazon(p,x,y,k,pal,ol=OL): m=p.poly([(x,y+8*k,c),(x-8*k,y),(x-7*k,y-6*k),(x-3*k,y-7*k),(x,y-3.6*k,c),(x+3*k,y-7*k),(x+7*k,y-6*k),(x+8*k,y)]); p.vol(m,pal,max(1,round(k*1.6)),ol); p.put(p.disc(x-4*k,y-3.4*k,1.6*k,1.3*k),'#ffffff',m); return m
def flor(p,x,y,r,pal,n=5,cen=GO,rot=0,ol=OL):
    al=np.zeros_like(p.a); D=[]
    for i in range(n): a=math.radians(rot+i*360/n-90); d=p.disc(x+math.cos(a)*r*.62,y+math.sin(a)*r*.62,r*.5); D.append(d); al|=d
    p.part(al,pal[1],ol)
    for d in D: p.put(d&~sh(d,-1,-1),pal[2]); p.put(d&~sh(d,1,1),pal[0])
    q=p.disc(x,y,r*.34); p.part(q,cen[1],cen[2] if r>4 else None); p.put(q&~sh(q,1,1),cen[0]); return al
def cruz(p,x,y,k,col): p.put(p.caja(x-k*.34,y-k,x+k*.34,y+k),col); p.put(p.caja(x-k,y-k*.34,x+k,y+k*.34),col)
def hoja(p,x,y,L,a,pal=('#c8f08a','#6cbc46','#3c8232','#1e4a20'),an=.42):
    with p.tf((x,y),a):
        m=p.poly([(x,y,c),(x+L*.4,y-L*an),(x+L,y,c),(x+L*.4,y+L*an)]); p.vol(m,pal,1 if L<14 else 2); p.put(p.line([(x+1,y),(x+L*.86,y)]),pal[3],m)
    return m
def brillo(p,x,y,k,col='#ffffff'): p.put(p.line([(x-k,y),(x+k,y)]),col); p.put(p.line([(x,y-k),(x,y+k)]),col)
