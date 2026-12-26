"""mete espejo.js en index.html, despues de objetivo.js.  python3 fx_kit/espejo_pon.py"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
h=open(R+'index.html',encoding='utf8').read();t=open(R+'fx_kit/espejo.js',encoding='utf8').read().strip()
a,b='/* ===== ESPEJO (fx_kit/espejo.js)','/* fin espejo.js */'
def pon(x,y,n=1):
    global h
    assert h.count(x)==n,(h.count(x),x);h=h.replace(x,y)
if a in h:h=h[:h.index(a)]+t+h[h.index(b)+len(b):]
else:
    pon('/* fin objetivo.js */','/* fin objetivo.js */\n'+t)
    pon("SKINA[id][k].lk)||skEv(id,k)||skPg(id,k);","SKINA[id][k].lk)||skEv(id,k)||skPg(id,k)||espLk(id,k);")
    pon("z0=hs(1.02*zh)","z0=hs(v.mir||1.02*zh)")
    # en el espejo el fondo llena todo lo alto
    pon("const k=W/v.bi.naturalWidth,ih=v.bi.naturalHeight*k;","const k=v.mir?Math.max(W/v.bi.naturalWidth,H/v.bi.naturalHeight):W/v.bi.naturalWidth,ih=v.bi.naturalHeight*k,iw=v.bi.naturalWidth*k;")
    pon("g.drawImage(v.bi,0,-Math.min(ih-H,ih*v.inf.oy),W,ih);","g.drawImage(v.bi,(W-iw)/2,-Math.min(ih-H,ih*v.inf.oy),iw,ih);")
    pon("G.save();G.translate(0,lh-143);G.drawImage(v.st,0,0);b.a(G,lw,hb,T);G.restore()","G.save();G.translate(0,v.mir?0:lh-143);G.drawImage(v.st,0,0);b.a(G,lw,hb,T);G.restore()")
    pon("En la ficha, toca Skins para abrir el vestidor. Ahí las ves moverse y atacar antes de ponerlas.","En la ficha, toca Skins para abrir el espejo. Ahí las ves moverse y atacar, aunque estén bloqueadas.")
    pon("Tus heroínas tienen skins. Abre una ficha y toca Skins para probárselas. Cambian cómo se ven y sus efectos, no su fuerza.","Tus heroínas tienen skins. Abre una ficha y toca Skins para verlas en el espejo. Se consiguen aparte y cambian cómo se ven y sus efectos, no su fuerza.")
open(R+'index.html','w',encoding='utf8').write(h)
