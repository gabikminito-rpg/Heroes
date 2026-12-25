"""mete estados.js en index.html, despues de temporada.js.  python3 fx_kit/estados_pon.py"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
h=open(R+'index.html',encoding='utf8').read();t=open(R+'fx_kit/estados.js',encoding='utf8').read().strip()
a,b='/* ===== EFECTOS EN BATALLA (fx_kit/estados.js)','/* fin estados.js */'
if a in h:h=h[:h.index(a)]+t+h[h.index(b)+len(b):]
else:
    z='/* fin temporada.js */';assert h.count(z)==1
    h=h.replace(z,z+'\n'+t)
    def pon(x,y):
        global h
        assert h.count(x)==1,(h.count(x),x);h=h.replace(x,y)
    pon("const stOf=x=>","let stOf=x=>");pon("const lStun=(e,t,c)","let lStun=(e,t,c)")
    # la marca solo bajaba con los turnos de Kiko: la de las demas nunca se quitaba
    pon("if(k==='kiko')for(const e of foes)if(e.mk>0)e.mk--","for(const e of foes)if(e.mk>0&&(e.mkb||'kiko')===k)e.mk--")
    pon("lrMark=e=>{e.mk=2;","lrMark=e=>{e.mk=2;e.mkb=tbIsH(TB.cur)?TB.cur:'kiko';")
    pon("if(q.t==='mark'){e.mk=2;","if(q.t==='mark'){e.mk=2;e.mkb=id;")
    pon("txt:fr?'¡FRÍO!':'¡QUEMADURA!',c:fr?'#8fdcff':'#ff8a3d',big:1});if(k.dead","txt:k.bmt?'¡BOOM!':fr?'¡FRÍO!':'¡QUEMADURA!',c:fr?'#8fdcff':'#ff8a3d',big:1});k.bmt=0;if(k.dead")
open(R+'index.html','w',encoding='utf8').write(h);print('listo')
