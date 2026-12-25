"""mete enfurecido.js en index.html, despues de estados2.js.  python3 fx_kit/enfurecido_pon.py"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
h=open(R+'index.html',encoding='utf8').read();t=open(R+'fx_kit/enfurecido.js',encoding='utf8').read().strip()
a,b='/* ===== JEFE ENFURECIDO (fx_kit/enfurecido.js)','/* fin enfurecido.js */'
def pon(x,y,n=1):
    global h
    assert h.count(x)==n,(h.count(x),x);h=h.replace(x,y)
if a in h:h=h[:h.index(a)]+t+h[h.index(b)+len(b):]
else:
    pon('/* fin estados2.js */','/* fin estados2.js */\n'+t)
    pon("!(HC&&hcAgain(e))","!(HC&&hcAgain(e))&&!enfAgain(e)")
    pon("(HC?hcMul(e):e.du?TWDU:1)","(HC?hcMul(e):e.enf?ENF.m:e.du?TWDU:1)")
    pon("if(HC)hcBack(e);let","if(HC||e.enf)hcBack(e);let")
    pon("const G=DGS[e.dk],m=G.M.idle,k=m.k*(e.sc||1),L=e.x-m.ax*k-6","const G=DGS[e.dk||DGK],m=G.M.idle,k=m.k*(e.sc||1),L=e.x-m.ax*k-6")
    pon("TB.R=APT?0:","TB.R=APT?0:RPL&&RPL.enf?ENF.R:")
    pon("bh=enemyHp()*ENE.boss.hp*(ch?chH():1);return Math.round","bh=enemyHp()*ENE.boss.hp*(ch?chH():1)*(RPL&&RPL.enf?enfHp()*2*ENF.m:1);return Math.round")
    pon("${RPL?' · Repetición sin premios':''}","${RPL?RPL.enf?' · Jefe enfurecido':' · Repetición sin premios':''}")
    # fin de la pelea
    pon("if(mode==='boss'&&RPL){const k=RPL;RPL=null;const lb=stLabelOf(s.stage);","if(mode==='boss'&&RPL){const k=RPL,hr=Math.max(0,hp)/maxHp();RPL=null;const lb=stLabelOf(s.stage);")
    pon("'¡ETAPA '+lb+' SUPERADA!':(QT?","k.enf?'¡JEFE ENFURECIDO VENCIDO!':'¡ETAPA '+lb+' SUPERADA!':(QT?")
    pon("'Repetición · sin recompensas')","k.enf?'Capítulo '+k.enf:'Repetición · sin recompensas')")
    pon("fighting=false;difOut();save();setTab(tab);return}","fighting=false;difOut();if(k.enf)enfFin(k,win,hr,QT&&!win);save();setTab(tab);return}")
    # al repetir una etapa con Normal o Dificil elegido se jugaba la otra dificultad y se movia el avance
    pon("fwrap.classList.remove('show');difIn();s.bossFail=false","fwrap.classList.remove('show');if(!RPL)difIn();s.bossFail=false")
    pon("el.innerHTML=difWith(s.dif&&difOk(s.dif)?s.dif:0,()=>{const Rp","el.innerHTML=difWith(!RPL&&s.dif&&difOk(s.dif)?s.dif:0,()=>{const Rp")
    # mapa y guia
    pon("""'data-act="reg"','s'):''}</div></div>""","""'data-act="reg"','s'):''}</div>${enfCard(C+1)}</div>""")
    pon("Las etapas ganadas se repiten sin premio, para probar equipos.'","Las etapas ganadas se repiten sin premio, para probar equipos.','Cada capítulo terminado deja un Jefe enfurecido: pega dos veces por turno y da premio una vez. Es opcional.'")
    # la mazmorra de oro da 15 gemas, el letrero decia 30
    pon("(win?30:Math.round(30*fr))+' gemas','',win?30:Math.round(30*fr))","(win?15:Math.round(15*fr))+' gemas','',win?15:Math.round(15*fr))")
open(R+'index.html','w',encoding='utf8').write(h)
