# arma un titan a partir de su ficha: H[id]=dict(...). Cada pieza propia es una funcion que dibuja en su lugar.
from cuerpo import *
H={}; BAJO=40
LZ=(560,450,210,300)
def ficha(id,**k): H[id]=dict(dict(piel=SK1,rub='#ff9fa0',fleco='picos',nuca='lacio',atras=None,lados=None,L=84,pest=1,boca='dientes',manga=('larga',BLA),brazo='cadera',ang=1.6),**k); return H[id]
def pon(id,**k):
    """@pon('x','torso') agrega una pieza dibujada a la ficha"""
    H[id].update(k)
def pieza(id,lugar):
    def d(fn): H[id][lugar]=fn; return fn
    return d
def titan(id,parte='cuerpo',lz=None,**Q):
    E=H[id]; gt=lambda k,d=0:Q.get(k,d); w=gt('w'); p=T(*(lz or E.get('lz') or LZ)); X=lambda k:E[k](p,w,gt) if callable(E.get(k)) else None
    if parte=='emblema':
        with p.tf((80,SU),0,(0,0),E_): E['emblema'](p,w,gt)
        return p
    if not gt('vis',1): return p
    gx=gt('giro'); g_=1 if not gx else (1 if math.cos(math.radians(gx))>=0 else -1)*max(.3,abs(math.cos(math.radians(gx))))
    al=E.get('flota',0)
    with p.tf((80,SU),0,(0,-al),E_), p.tf((80,150),gt('todo'),(gt('tx'),gt('ty')),(g_,1)), p.tf((80,120),gt('lean'),(0,gt('baja'))):
        X('detras')
        if E['atras']: pelo_atras(p,E['atras'],E['pelo'],w)
        X('detras2')
        with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5): X('cab_atras')
        BA,HA=AT[E['brazo']] if isinstance(E['brazo'],str) else E['brazo']; lx=gt('lx')
        BA=[BA[0],(BA[1][0]+lx*.5,BA[1][1]),(BA[2][0]+lx,BA[2][1])]; HA=(HA[0]+lx,HA[1])
        def atr():
            with p.tf((56,100),gt('la')):
                X('mano2_atras'); brazo(p,BA,HA,E['manga'],E['piel']); X('mano2')
        if E.get('brazo_z')!='frente': atr()
        X('piernas'); X('falda'); X('torso'); X('cuello')
        if E.get('brazo_z')=='frente' and not E.get('brazo_sobre'): atr()
        with p.tf((80,78),gt('hr'),(0,14.5+gt('hy')),1.5):
            nuca(p,E['nuca'],E['pelo']); X('cab0'); fc=cara(p,E['piel'],E['rub'],50,E.get('oreja',1)); X('cara0'); p.fc=fc; ojos(p,E['ojos'],E['pelo'][3],Q,fc,E['pest'],E['boca'],E['ang']); X('cara1')
            fleco(p,E['fleco'],E['pelo']) if E['fleco'] else None
            if E['lados']: lados(p,E['lados'],E['pelo'],E['L'])
            X('tocado')
            if gt('furia')>.5: llamas(p,E['ojos'],w)
        X('frente')
        if E.get('brazo_sobre'): atr()
        FA=E.get('brazof') or ([(102,99),(118,106),(131,110)],(138,111)); ex=gt('ex'); P=[FA[0][0],(FA[0][1][0]+ex*.5,FA[0][1][1]),(FA[0][2][0]+ex,FA[0][2][1])]; M=(FA[1][0]+ex,FA[1][1])
        ap,aa=p.px.copy(),p.a.copy()
        with p.tf((104,100),gt('ra')+E.get('ra0',0),(-gt('ral')*.42,gt('ral'))):
            if callable(E.get('arma')) and not gt('sinarma'):
                with p.tf(M,gt('hh')+gt('hap')*E.get('ap',80)+E.get('hh0',0),(M[0]-138,M[1]-111) if 0 else (0,0)):
                    with p.tf((0,0),0,(M[0]-138,M[1]-111)): X('arma')
            brazo(p,P,M,E.get('mangaf') or E['manga'],E['piel'])
            if callable(E.get('arma2')) and not gt('sinarma'):
                with p.tf(M,gt('hh')+gt('hap')*E.get('ap',80)+E.get('hh0',0)):
                    with p.tf((0,0),0,(M[0]-138,M[1]-111)): X('arma2')
        p.lib=(p.px!=ap)|(p.a!=aa)   # brazo y arma de adelante: pueden quedar mas aca de los pies, sobre el piso
        X('todo')
    return p
def corta(p):
    y=p.oy+SU; lib=getattr(p,'lib',None); p.a[y:y+BAJO]=p.a[y:y+BAJO]&lib[y:y+BAJO] if lib is not None else False; p.a[y+BAJO:]=False; return p.img()
def foto(id,z=2,bg=(70,78,104),emb=1,**Q):
    """emblema + cuerpo en una imagen, mirando a la izquierda como en el juego"""
    a=corta(titan(id,**Q)); o=Image.new('RGBA',a.size)
    if emb and H[id].get('emblema'): e=titan(id,'emblema',w=Q.get('w',0)); e.a[e.oy+SU:]=False; o.alpha_composite(e.img())
    o.alpha_composite(a); o=o.transpose(0); b=o.getbbox(); o=o.crop(b); r=Image.new('RGB',o.size,bg); r.paste(o,(0,0),o); return r.resize((r.width*z,r.height*z),0)
def hoja_fotos(L,out,cols=4,z=1,**Q):
    I=[foto(k,z,**Q) for k in L]; W=max(i.width for i in I)+8; Hh=max(i.height for i in I)+8; n=-(-len(I)//cols); o=Image.new('RGB',(W*cols,Hh*n),(70,78,104))
    for k,i in enumerate(I): o.paste(i,(k%cols*W+(W-i.width)//2,k//cols*Hh+Hh-i.height-4))
    o.save(out); print(o.size)
