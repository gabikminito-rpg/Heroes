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
# parte 2: UR, LR, Limited, Claude y enemigos
t2=open(R+'fx_kit/estados2.js',encoding='utf8').read().strip();a2,b2='/* ===== EFECTOS EN BATALLA, PARTE 2','/* fin estados2.js */'
if a2 in h:h=h[:h.index(a2)]+t2+h[h.index(b2)+len(b2):]
else:
    def p2(x,y,n=1):
        global h
        assert h.count(x)==n,(h.count(x),x);h=h.replace(x,y)
    p2(b,b+'\n'+t2)
    p2("const EVS={};","const EVS={};let EFEN=0,efObj=()=>null;const evOn=()=>EVB||TTN||CRB||MUB||EFEN&&mode==='boss';/* EFEN: efectos de los enemigos en la Campaña (estados2.js) */")
    p2("(EVB||TTN||CRB||MUB)&&","evOn()&&",4)
    p2("lrPose(id,2,()=>{const S=hs(id),e=ART[id].mel&&S.tg","lrPose(id,2,()=>{const S=hs(id),e=efObj(id)||ART[id].mel&&S.tg")
    p2("for(const id of L)HH[id]+=(hhMax(id)-HH[id])*k}}","for(const id of L)HH[id]+=(hhMax(id)-HH[id])*k*(EFEN&&EVS[id]&&EVS[id].hir>0?.5:1)}}")
    p2("const EQRES=0,","");h=h.replace("EQRES||","s.stage>180||").replace("||EQRES)","||s.stage>180)").replace("EQRES: la Resistencia a efectos sale hasta que los enemigos tengan efectos (capítulo 20)","la Resistencia a efectos sale desde el capítulo 19, un poco antes de que los enemigos tengan efectos")
    p2("['Aturdido, dormido, atrapado o congelado: pierde su turno.',","['Desde el capítulo 20 los enemigos también ponen efectos: veneno, quemadura, lentitud, defensa rota, silencio y más. Los jefes traen los suyos.','Contra eso sirven las heroínas que limpian o dan inmunidad, y el equipo con Resistencia a efectos.','Aturdido, dormido, atrapado o congelado: pierde su turno.',")
    p2(" {k:'l_tit2',n:191,"," {k:'l_efen',n:191,L:[lIr('¡Cuidado! Desde el capítulo 20 los enemigos envenenan, queman y dan lentitud. Lleva a alguien que limpie efectos o equipo con Resistencia.',LSQ,'sq')]},\n {k:'l_tit2',n:191,")
open(R+'index.html','w',encoding='utf8').write(h);print('listo')
