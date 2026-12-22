from lib2 import *
import rider as R0
GO=('#fff0b0','#f2bd45','#b8792a','#6e4218'); NE=('#7e7f9c','#3b3b50','#272736','#16141f'); RO=('#ff6a5e','#cc2438','#8c1428','#560a1a')
GL=('#ff3a44','#ffd0b8')
def hoja(p,x0,y0,x1,y1,w,curv=6,pal=('#ffd9c8','#ff5a56','#c41e36','#6a0c1e'),ol='#2a0610',th=.45):
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); nx,ny=-dy/L,dx/L
    P=[(x0,y0),lerp((x0,y0),(x1,y1),.35),lerp((x0,y0),(x1,y1),.7),(x1,y1)]
    P=[P[0],(P[1][0]+nx*curv*.8,P[1][1]+ny*curv*.8),(P[2][0]+nx*curv,P[2][1]+ny*curv),P[3]]
    m=p.taper(P,(w,w,w*.95,w*.8,.2),th); p.part(m,pal[1],ol)
    q=[(a+nx*w*.28,b+ny*w*.28) for a,b in P[:3]]+[P[3]]; r=[(a-nx*w*.28,b-ny*w*.28) for a,b in P[:3]]+[P[3]]
    p.put(p.taper(r,(w*.5,w*.5,w*.45,.2)),pal[2],m); p.put(p.taper(q,(w*.34,w*.34,w*.3,.2)),pal[0],m)
    return m
def titan(**QQ):
    gt=lambda k,d=0:QQ.get(k,d)
    p=gt('lienzo',None) or T(410,330,104,130)
    baja=gt('baja',0); sy=1-baja/52
    def blade():
        ex,ey=132,124
        with p.tf((106,94),0,gt('hom',(0,0)),gt('anti',1)), p.tf((106,94),gt('ra',0)):
            with p.tf((128,122),gt('rw',0)):
                if not gt('sin_espada',False):
                    B=[(ex+5,ey+2),(162,150),(188,168),(214,174)]
                    m=p.taper(B,(11,12,11.5,.4)); p.part(m,'#eef3f8')
                    up=[(x+1.6,y-2.9) for x,y in B[:3]]+[B[3]]; p.put(p.taper(up,(5.4,5.6,5,.3)),'#a3b1c6',m); up=[(x+2.4,y-4.3) for x,y in B[:3]]; p.put(p.taper(up,(2.6,2.6,2)),'#5f6d85',m)
                    dn=[(x-2.2,y+4) for x,y in B[:3]]+[B[3]]; p.put(p.taper(dn,(3.4,3.6,3,.3)),RO[0],m); p.put(m&~sh(m,1,-1),'#ffd0b8')
                    p.crack([(148,136),(154,144),(161,143),(168,154),(177,155),(186,164)],GL,m)

    ex,ey=132,124
    def brazo_l():
        blade()
        with p.tf((106,94),0,gt('hom',(0,0)),gt('anti',1)), p.tf((106,94),gt('ra',0)):
            # brazo
            ar=p.poly([(98,90,c),(112,94),(122,106),(132,116,c),(126,126,c),(112,120),(98,106)]); p.vol(ar,('#5b5c74','#33344a','#22222f','#15141d'),2)
            placas(p,(112,104),(120,96),(128,122),(135,114),3,NE,None,GO,1)
            with p.tf((128,122),gt('rw',0)):
                # empunadura y mano
                hl=p.taper([(ex-16,ey-9),(ex+8,ey+4)],(6,6)); p.part(hl,NE[1])
                for i in range(7):
                    q=(ex-14+i*3.3,ey-8+i*1.8); p.put(p.taper([(q[0]+1.4,q[1]-3),(q[0]-1.4,q[1]+3)],(1.4,1.4)),RO[1] if i%2 else '#f4ead8',hl)
                ts=p.taper([(ex+9.5,ey-5),(ex+2.5,ey+12)],(4.4,4.4)); p.vol(ts,GO,1)
                g=p.disc(ex-18,ey-10,4); p.vol(g,GO,1); p.dot(ex-19,ey-11,'#ffffff')
                hd=p.poly([(ex-9,ey-11),(ex-1,ey-9),(ex+3,ey-2),(ex+1,ey+5),(ex-7,ey+4),(ex-12,ey-3)]); p.vol(hd,NE,2)
                for k in range(3): p.put(p.line([(ex-6+k*3,ey-8+k*2.6),(ex-9+k*3,ey-1+k*2.2)]),NE[3],hd); p.dot(ex-3+k*2,ey-8+k*3,GL[0])

    if gt('nada',False): return p
    with p.tf((80,170),gt('todo',0),(gt('tx',0),gt('ty',0))):
        with p.tf((80,72),0,(gt('fx',0),gt('by',0)+baja+gt('fy',0))):
            # 8 katanas flotando detras, en abanico
            cx,cy=80,72
            for i in (0,7,1,6,2,5,3,4):
                vis,sal,gir=gt('k%d'%i,1),gt('s%d'%i,0),gt('g%d'%i,0)
                if vis<.5: continue
                a=math.radians(187-i*27.7+math.sin(gt('w',0)+i*.9)*2.2-gt('rueda',0)+gir); r0,r1=48,(104 if i in(3,4) else 100 if i in (2,5) else 94); u=gt('u%d'%i,1); xg,yg=80+(i-3.5)*27,96+(i%2)*9+gt('y%d'%i,0)
                if u<1: a=a*u+math.radians(-90+(i%3-1)*7+(360 if a>math.pi*.9 and False else 0))*(1-u)
                ux,uy=math.cos(a),-math.sin(a)
                sal+=math.sin(gt('w',0)+i*1.7)*1.6*u; bx,by_=(cx+ux*(r0-20+sal))*u+xg*(1-u),(cy+uy*(r0-20+sal))*u+yg*(1-u); X=lambda r:(bx+ux*(r-r0+20),by_+uy*(r-r0+20))
                m=p.taper([X(r0-20),X(r0)],(4,4)); p.part(m,'#4a1020','#2a0610')
                for k in range(5): q=X(r0-18+k*4); p.put(p.taper([(q[0]-uy*2.4,q[1]+ux*2.4),(q[0]+uy*2.4,q[1]-ux*2.4)],(1.3,1.3)),'#a02638',m)
                hoja(p,*X(r0+3),*X(r1),6.4,5 if i<4 else -5,**({'pal':('#ffffff','#ffd9c8','#ff5a56','#c41e36')} if gt('b%d'%i,0)>.5 else {}))
                g=p.taper([(X(r0+1)[0]-uy*6,X(r0+1)[1]+ux*6),(X(r0+1)[0]+uy*6,X(r0+1)[1]-ux*6)],(3,3)); p.vol(g,GO,1,'#2a0610')
        if gt('solo_k',False): return p
        if gt('solo_brazo',False):
            with p.tf((80,118),gt('lean',0),(0,gt('by',0)+baja)):
                brazo_l()
            return p
        with p.tf((80,118),gt('lean',0),(0,gt('by',0)+baja)):
            # bufanda carmesi al viento
            ond=lambda P,f:[(x,y+math.sin(gt('w',0)*2+f+(66-x)*.055)*min(1,(66-x)/40)*5+gt('viento',0)*(66-x)*.012*-10) for x,y in P]
            for P,w in (([(66,86),(44,92),(24,86),(4,96),(-18,88),(-40,98)],(8,11,11,10,8,1)),([(66,92),(46,102),(28,102),(8,114),(-14,110),(-32,122)],(7,10,10,9,6,1))):
                P=ond(P,P[0][1]*.2); m=p.taper(P,w); p.vol(m,RO,3)
                for d in (-1.5,2): p.put(p.line([(x,y+d) for x,y in P[:-1]]),RO[2] if d>0 else RO[0],m)
        # ---- pies y grebas ----
        def pie(x,y,f):
            s=p.poly([(x-9,y+6,c),(x+14*f if f>0 else x+13,y+6,c),(x+15,y+10,c),(x-10,y+10,c)]); p.vol(s,GO,1)
            t=p.poly([(x-7,y-12,c),(x+6,y-12,c),(x+8,y-3),(x+14,y+2),(x+14,y+6,c),(x-9,y+6,c),(x-8,y-2)]); p.vol(t,NE,2)
            placas(p,(x-7,y-20),(x+6,y-20),(x-7,y-4),(x+8,y-4),3,NE,None,None,1)
            p.crack([(x+2,y-1),(x+7,y+1),(x+11,y+4)],GL,t)
        pie(34,170,1); pie(112,172,1)
        with p.tf((80,169),0,(0,0),(1+baja*.004,sy)):
            # ---- hakama ----
            hk=p.poly([(54,116,c),(102,116,c),(114,132),(126,150),(134,164,c),(122,166),(112,162,c),(102,167),(92,161,c),(82,165),(72,160,c),(60,166),(50,161,c),(38,166),(20,162,c),(30,146),(42,130)]); p.part(hk,'#2b2c39')
            for P in ([(58,118,c),(46,140),(32,163,c),(24,162,c),(38,138)],[(70,118,c),(66,140),(60,165,c),(52,161,c),(60,138)],[(92,118,c),(100,140),(108,162,c),(102,166,c),(94,140)],[(100,118,c),(114,138),(130,163,c),(124,165,c),(108,140)]): p.put(p.poly(P),'#454659',hk)
            for P in ([(62,118,c),(54,142),(44,165,c),(38,165,c),(48,140)],[(82,118,c),(82,140),(80,164,c),(74,161,c),(76,140)],[(96,118,c),(108,142),(118,164,c),(112,162,c),(102,142)]): p.put(p.poly(P),'#1b1b26',hk)
            for P in ([(60,118),(50,142),(40,165)],[(72,118),(68,142),(62,164)],[(94,118),(104,142),(114,163)],[(84,118),(88,142),(90,161)]): p.put(p.line(P),'#121019',hk)
            m=hk&~sh(hk,0,-3); p.put(m,RO[1]); p.put(hk&~sh(hk,0,-1),RO[0])
        with p.tf((80,118),gt('lean',0),(0,gt('by',0)+baja)):
            if not gt('frente',False): brazo_l()
            # ---- torso ----
            to=p.poly([(52,86,c),(64,80),(94,80),(106,87,c),(104,102),(100,118,c),(56,118,c),(53,102)]); p.vol(to,('#5b5c74','#33344a','#22222f','#15141d'),2)
            do=p.poly([(60,86,c),(70,90),(80,92),(91,90),(99,86,c),(101,100),(97,117,c),(60,117,c),(57,100)]); p.vol(do,NE,2)
            for y in (97,103,109):
                p.put(p.line([(58,y-1),(70,y+1),(80,y+2),(90,y+1),(100,y-1)]),NE[3],do); p.put(p.line([(58,y),(70,y+2),(80,y+3),(90,y+2),(100,y)]),NE[0],do)
                for x in range(60,100,4): p.put(p.line([(x,y+1),(x,y+3)]),RO[1],do)
            # nucleo: luna rota que brilla en el pecho
            g=p.disc(80,97,8.6); p.vol(g,GO,2); g=p.disc(80,97,5.6); p.part(g,RO[1],'#560a1a'); p.put(p.disc(79,96,3.4),GL[0]); p.put(p.disc(78.4,95.2,1.7),'#fff0e0')
            for P in ([(86,102),(90,107),(88,112),(93,116)],[(73,101),(69,105),(71,110),(66,115)],[(87,93),(92,90),(95,92)]): p.crack(P,GL,do)
            # cuello kimono
            nk=p.poly([(68,74,c),(90,74,c),(91,82,c),(80,90,c),(69,82,c)]); p.put(nk,R0.SS); p.put(p.poly([(76,79,c),(90,78,c),(80,89,c)]),R0.SK)
            for P,cc in (([(91,78,c),(97,82,c),(82,93,c),(79,89,c)],('#fbf8f0','#d9d4dc')),([(66,77,c),(60,82,c),(81,95,c),(85,90,c)],('#fbf8f0','#d9d4dc'))):
                m=p.poly(P); p.part(m,cc[0]); p.put(m&~sh(m,0,-1),cc[1])
            # ---- faldones de armadura ----
            placas(p,(84,116),(100,115),(94,142),(116,138),4,NE,RO[:2],GO,1); placas(p,(42,115),(60,116),(28,138),(50,142),4,NE,RO[:2],GO,1); placas(p,(60,116),(86,116),(56,146),(90,146),4,NE,RO[:2],GO,1)
            ob=p.poly([(54,113,c),(103,113,c),(103,120,c),(54,120,c)]); p.vol(ob,RO,1); p.put(ob&((p.xx%6)==0),RO[2])
            kn=p.poly([(72,111,c),(88,111,c),(91,117),(86,123,c),(74,123,c),(69,117)]); p.vol(kn,GO,2); p.art(76,113,['.###.....','###......','##.......','##......#','###...###','.#######.','..#####..'],{'#':RO[2]})
            with p.tf((54,94),0,(0,0),gt('anti',1)), p.tf((54,94),gt('la',0)):
                # ---- brazo cercano con garra ----
                ar=p.poly([(56,90,c),(44,96),(36,110),(30,124,c),(42,130,c),(50,116),(58,104)]); p.vol(ar,('#5b5c74','#33344a','#22222f','#15141d'),2)
                placas(p,(34,112),(48,117),(25,133),(40,138),4,NE,None,GO,1)
                hd=p.poly([(24,134,c),(39,138,c),(40,146),(34,151),(24,149),(20,142)]); p.vol(hd,NE,2)
                for P in ([(22,144),(17,152),(20,161)],[(27,149),(24,157),(28,165)],[(33,150),(32,158),(37,165)],[(39,144),(43,151),(41,158)]):
                    m=p.taper(P,(5,4,.4)); p.vol(m,NE,1); q=p.taper(P[1:],(2.4,.3)); p.put(q,RO[0],m)
                p.crack([(27,140),(31,143),(29,146),(34,148)],GL,hd)
            # ---- hombreras ----
            placas(p,(98,82),(114,89),(112,112),(134,108),4,NE,RO[:2],GO,1); m=p.taper([(94,82),(106,82),(117,90)],(6,7,5)); p.vol(m,GO,2)
            placas(p,(38,88),(62,82),(18,110),(48,115),5,NE,RO[:2],GO,1); m=p.taper([(35,91),(48,83),(66,81)],(6,8,6)); p.vol(m,GO,2)
            for x,y in ((50,99),(116,101)):
                g=p.disc(x-8 if x<80 else x,y,4.2); p.vol(g,GO,1); p.put(p.disc(x-8 if x<80 else x,y,1.8),GL[0])
            if not gt('sin_cabeza',False):
                with p.tf((80,78),gt('hr',0),(0,gt('hy',0))):
                    from cabeza2 import cabeza_rider; cabeza_rider(p,GL,QQ)
            if gt('frente',False) and not gt('sin_brazo',False):
                brazo_l()
                with p.tf(): 
                    placas(p,(98,82),(114,89),(112,112),(134,108),4,NE,RO[:2],GO,1); m=p.taper([(94,82),(106,82),(117,90)],(6,7,5)); p.vol(m,GO,2)
        if 'arco' in QQ:
            a0,a1,w=QQ['arco']; arco(p,106,94+baja,gt('ar',128),a0,a1,w,('#ffffff','#ffd0b8','#ff4a4c','#a01228'))
    return p
