# TITAN CHIBI ARTICULADO: usa los mismos movimientos (an_*.py) con el cuerpo chibi
from cabezas import *
import rig_rider as RR, math
GLO=dict(rider=('#ff1e34','#ffb08a','#ffffff','#7d0f20'),centella=('#f59a14','#ffe14a','#ffffff','#7a4a08'),mary=('#2fb4d8','#8ff6ff','#ffffff','#13607e'))
ESC=1.18
LZ=dict(rider=(600,420,200,250),centella=(640,450,215,275),mary=(600,470,205,295)); SU=147
OFF='sin'; PES={}  # heroinas con pestanas (pest)
def ojos_t(h,Q):
    C=GLO[h]; fu=Q.get('furia',0)>.5; ce=Q.get('cerrados',0)>.5; w=Q.get('w',0); z=int(round(w*36/6.2832))
    def OJ(p,fc):
        if ce:
            for x,s in ((71,1),(90,-1)):
                p.put(p.taper([(x-5.5,61),(x,64.4),(x+5.5,61)],(1.4,2,1.4)),PAL[h]['pelo'][3]); p.put(p.taper([(x-6,55.4-s*1.4),(x,55.4),(x+6,55.4+s*1.4)],(1.2,2,1.2)),PAL[h]['pelo'][3])
            m=p.taper([(78,73.6),(82,73),(86,73.6)],(1,1.3,1)); p.put(m,'#4a1420'); return
        for x,s in ((71,1),(90,-1)):
            g=.8 if fu else 0
            m=p.poly([(x-5.4-g,58+s*-1.6-g,c),(x+5.4+g,58+s*1.6-g,c),(x+4.6+g,65),(x,68+g),(x-4.6-g,65)]); p.put(dil(m),C[3]); p.put(m,C[0]); r=1.25 if fu else 1; q=p.disc(x,62.6,3.6*r,3.8*r)&m; p.put(q,C[1]); p.put(p.disc(x,62.6,1.9*r,2.2*r),C[2])
            p.put(p.taper([(x-6.6,55-s*1.8),(x,56),(x+6.6,55+s*1.8)],(1.6,2.8,1.6) if not PES.get(h) else (1.2,2.2,1)),PAL[h]['pelo'][3])
            if PES.get(h):  # pestanas
                p.put(p.taper([(x-s*5,59-0*s),(x-s*7.4,56.6),(x-s*9.4,55.6)],(2.2,1.6,.5)),C[3]); p.put(p.taper([(x-s*5.4,61.6),(x-s*8.6,60.2)],(1.7,.5)),C[3])
        for P_ in ([(64,67),(67.5,71),(66,75)],[(95.5,66),(92,70),(93.5,74)]): p.put(p.line(P_),C[0],fc)
        if fu or Q.get('boca'):
            m=p.poly([(75,71,c),(88,71,c),(87,78),(81.5,79.6),(76.5,78)]); p.part(m,'#5e1420','#2a0a12'); p.put(m&(p.yy<72.8),'#ffffff'); p.put(m&p.disc(81.6,79,3.2,2),'#e0484e')
        else:
            m=p.poly([(74.5,74.6,c),(76.5,71,c),(87,71,c),(89,74.6,c),(86.5,75.6,c),(77,75.6,c)]); p.part(m,'#ffffff','#4a1420'); p.put(m&(np.abs(p.yy-73.3)<.36),'#4a1420'); [p.put(p.line([(x,71),(x,75.4)]),'#4a1420',m) for x in (78.6,81.8,85)]
    return OJ
def llamas(p,h,Q):
    """fuego que sale de los ojos cuando se enfurece"""
    C=GLO[h]; w=Q.get('w',0); z=int(round(w*18/6.2832))
    for x,s in ((71,-1),(90,1)):
        k=(0,.8,1.4,.6)[(z+(s>0)*2)%4]; y=58
        m=p.taper([(x+s*3,y+4),(x+s*9,y-1-k),(x+s*(15+k*2),y-8-k*1.5)],(6.5,4.4,.4)); p.put(m,C[0]); m=p.taper([(x+s*3,y+4),(x+s*8,y-k*.8),(x+s*(12+k),y-5-k)],(3.6,2.4,.3)); p.put(m,C[1])
def chibi(h,parte='todo',**Q):
    """parte: todo | atras (katanas, tambores, sol y alas) | cuerpo | alasf (alas cerradas al frente)"""
    p=T(*LZ[h]); S=.72; tx,ty=Q.get('tx',0)*.9,Q.get('ty',0)*.92; by=Q.get('by',0)*.7; baja=Q.get('baja',0); lean=Q.get('lean',0)
    B=dict(Q); 
    for k in ('tx','ty','todo'): B[k]=0
    ex=B.pop('extra',[]); B.pop('ondas',None); LAN=B.pop('lanzas',[]); PLU=B.pop('plumas',[]); B['by']=by
    piv=(80,150) if h=='mary' else (80,170)
    if h=='mary': B['by']=0; ty+=Q.get('by',0)*.7
    with p.tf((80,SU),0,(0,0),ESC), p.tf(piv,Q.get('todo',0),(tx,ty)):
        if Q.get('nada'): return p
        def atras():
            if h=='rider':
                with p.tf((80,100),0,(0,-6-baja*.0),.98): RR.titan(lienzo=p,**{**B,'solo_k':True,'baja':baja*.8})
            elif h=='centella':
                with p.tf((80,100),0,(0,6),.88): RC.titan(lienzo=p,**{**B,'solo_aro':True,'baja':baja*.7})
            else:
                with p.tf((80,100),0,(0,2),.96): RM.titan(lienzo=p,**{**B,'solo_alas':True,'sol':0,'cap':0 if B.get('cap',0)<=.42 else B['cap'],'flap':B.get('flap',0)-6,'baja':baja*.7})
                with p.tf((80,48),0,(0,-10),1.12): RM.titan(lienzo=p,**{**B,'solo_alas':True,'baja':baja*.6,**{'e%d'%k:0 for k in range(6)}})
        if h=='centella' and min(Q.get('ly',0),Q.get('ry',0))<-60: Q=dict(Q,lfr=True,rfr=True); B['lfr']=B['rfr']=True
        if h=='rider' and Q.get('ra',0)<-48: Q=dict(Q,frente=True); B['frente']=True
        def cuerpo(solo=None):
            X={}; AS=S
            if h=='mary': AS=.62+.2*min(1,abs(Q.get('sr',0))/60)
            X['anti']=(AS/.9,AS/.62)
            if h=='rider': X.update({'k%d'%k:0 for k in range(8)}); v=Q.get('ra',0); X['hom']=(12,5); X['ra']=v if v>-60 else -60+(v+60)*.42
            if h=='centella':
                X['conaro']=False
                for a,b,d in (('ly','lx',-22),('ry','rx',34)):
                    v=Q.get(a,0); f=max(0,min(1,(-v-34)/50)); X[a]=v*(1+.62*f); X[b]=Q.get(b,0)+d*f
                X['rx']=X['rx']-12; X['ry']=X['ry']-2
            if h=='mary': X.update({'e%d'%k:0 for k in range(6)}); X['sol']=0; X['sy']=Q.get('sy',0)*1.2
            K=dict(sin_cabeza=True,sin_brazo=True,sin_frente=True) if solo is None else {solo:True}
            with p.tf((80,182),0,(0,-40),(.9,.62)): (RR if h=='rider' else RC if h=='centella' else RM).titan(lienzo=p,**{**B,**X,**K})
        def cabeza():
            nx,ny=80,78; a=math.radians(lean); dx,dy=nx-80,ny-118; X=80+dx*math.cos(a)-dy*math.sin(a); Y=118+dx*math.sin(a)+dy*math.cos(a)+B.get('by',0)+baja
            X=80+(X-80)*.9; Y=142+(Y-182)*.62
            Y=min(Y,99)
            with p.tf((80,78),Q.get('hr',0)*.75+lean*.45,(X-80,Y-78+16.5+Q.get('hy',0)),1.5):
                CAB[h](p,ojos_t(h,Q),**{**Q,'rayos':Q.get('rayos_c',0),'hal':8+Q.get('hal',0)*.6})
                if Q.get('furia',0)>.5: llamas(p,h,Q)
                if h=='rider' and Q.get('estela',1)>.05 and not Q.get('cerrados'):
                    e=Q.get('estela',1); o=math.sin(Q.get('w',0)*2)*1.2; m=p.taper([(94.5,61),(103,58-o*.4),(103+11*e,55-o)],(3,2.2,.3)); p.put(m,'#ff2a3c'); p.put(p.taper([(94.5,61),(103+3*e,58.4-o*.5)],(1.3,.7)),'#ffd0a0')
        if parte in('todo','atras'): atras()
        if parte=='todo' and h=='rider' and Q.get('solo_k'): return p
        if parte=='todo' and h=='centella' and Q.get('solo_aro'):
            for P,w in ex: RC.rayo(p,P,w)
            return p
        if parte in('todo','cuerpo'):
            cuerpo(); cabeza()
            if h=='rider' and Q.get('frente'): cuerpo('solo_brazo')
            if h=='centella' and (Q.get('lfr') or Q.get('rfr')): cuerpo('solo_brazos')
            if h=='mary' and Q.get('espf'): cuerpo('solo_f')
        if h=='mary' and Q.get('cap',0)>.42 and parte in('todo','alasf'):
            with p.tf((80,110),0,(0,17),1.08): RM.titan(lienzo=p,**{**B,'solo_alas_f':True,'sol':0,'baja':0})
        if h=='centella' and Q.get('carga') and parte in('todo','cuerpo'):
            i=Q['carga']; D=lambda a:(80+math.cos(math.radians(a))*93.5*.88,106+(78-math.sin(math.radians(a))*93.5-100)*.88+baja*.6)
            for z,a in enumerate([-10,20,52,90,128,160,190]):
                if (i+z)%3==0: continue
                A,F=D(a),((16,6) if z>3 else (154,6)) if z!=3 else ((16,6) if i%2 else (154,6)); m=[lerp(A,F,u) for u in(0,.3,.62,1)]
                RC.rayo(p,[(x+((i*7+z*5+k*3)%7-3)*2.6,y+((i*3+z*7+k*5)%7-3)*2.6) if 0<k<3 else (x,y) for k,(x,y) in enumerate(m)],4.4)
        if parte!='atras':
            for P,w in ex: RC.rayo(p,P,w)
            for a in LAN: RM.lanza(p,*a)
            for x,y,a,L in PLU: RM.pluma(p,x,y,math.radians(a),L*.8,L*.26)
    return p
def corta(p): p.a[p.oy+SU:]=False; return p.img()
