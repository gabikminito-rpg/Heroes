"""mete telas.js en index.html, despues de espejo.js.  python3 fx_kit/telas_pon.py"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
h=open(R+'index.html',encoding='utf8').read();t=open(R+'fx_kit/telas.js',encoding='utf8').read().strip()
a,b='/* ===== SASTRERIA Y TELAS (fx_kit/telas.js)','/* fin telas.js */'
def pon(x,y,n=1):
    global h
    assert h.count(x)==n,(h.count(x),x);h=h.replace(x,y)
if a in h:h=h[:h.index(a)]+t+h[h.index(b)+len(b):]
else:
    pon('/* fin espejo.js */','/* fin espejo.js */\n'+t)
    # jefe de capitulo en Facil (cada etapa se gana una sola vez; repetir no pasa por aqui)
    pon("const lb=libMas(libEt(DFV,chap));s.bossFail=false;","const lb=libMas(libEt(DFV,chap)),tlS=chap&&!DFV?telMas(TELG.cap):0;s.bossFail=false;")
    pon("(lb?libOb(lb):'')};VIC=1","(lb?libOb(lb):'')+(tlS?telOb(tlS):'')};VIC=1")
    # Titanes
    pon("s.gems+=gm;const lb=libMas(LIBR.tit[0]+LIBR.tit[1]*lv);save();","s.gems+=gm;telMas(TELG.tit);const lb=libMas(LIBR.tit[0]+LIBR.tit[1]*lv);save();")
    pon("<span>${esI('lib',18)}+${lb} libros</span>${!nw","<span>${esI('lib',18)}+${lb} libros</span><span>${telI(20)}+${TELG.tit} tela</span>${!nw")
    pon("o.tit||o.lb","o.tit||o.lb",0)
    pon("if(o.lb)x.push(o.lb+' libros');if(o.tn)","if(o.lb)x.push(o.lb+' libros');if(o.tela)x.push(o.tela+' telas');if(o.tn)")
    pon("Unas se ganan en el evento de Navidad y otra en la Torre Hardcore.'","Las de animalitos se cosen con telas en la Sastrería, dentro de la Tienda.','Las telas salen en los cofres de misiones, los Titanes y los jefes. Otras skins se ganan en eventos y una en la Torre Hardcore.'")
open(R+'index.html','w',encoding='utf8').write(h)
