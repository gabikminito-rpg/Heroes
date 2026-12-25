#!/usr/bin/env python3
"""Mete La Corona en index.html. Uso: python3 armar.py index.html [oculto]
Si ya estaba, la quita y la vuelve a poner. Con "oculto" solo aparece abriendo el juego con #krx."""
import sys,re,os
D=os.path.dirname(os.path.abspath(__file__));P=sys.argv[1];OC=len(sys.argv)>2 and sys.argv[2]=='oculto'
t=open(P,encoding='utf8').read();L=lambda n:open(os.path.join(D,n),encoding='utf8').read().rstrip('\n')
# quitar una versión anterior: bloques marcados y cambios sueltos
t=re.sub(r'/\*KR>\*/.*?/\*<KR\*/\n?','',t,flags=re.S)
def cambia(a,b):
    global t
    if b in t: t=t.replace(b,a)
    assert t.count(a)==1,(t.count(a),a[:90])
    t=t.replace(a,b)
B=lambda s:'/*KR>*/'+s+'/*<KR*/'
# estilos
i=t.rindex('</style>');t=t[:i]+B(L('estilos.css'))+'\n'+t[i:]
# código, antes de la Libreta
a='/* ===== LIBRETA DE PIP';assert t.count(a)==1
on="/krx/.test(location.hash)||(()=>{try{return!!localStorage.krx}catch(e){return false}})()" if OC else 'true'
js='/* ===== LA CORONA: tablero de 8 capitanas. Se arma con corona_kit/armar.py ===== */\nconst KRON='+on+';\n'+'\n'.join(L(n+'.js') for n in('motor','arte','iconos','cabeza','vista1','vista2','vista3','integra'))
if OC: js+='\n'+L('prueba.js')
t=t.replace(a,B(js)+'\n'+a)
# Libreta
a="\nconst libAll=()=>LIB.flatMap"
lib="""if(KRON){const M=LIB.find(c=>c[0]==='Modos'),i=M?M[1].findIndex(q=>q.k==='cru'):-1;if(M)M[1].splice(i<0?M[1].length:i,0,{k:'corona',n:'La Corona',u:'corona',t:['m_cor'],l:'l_cor',p:['Entran 8 capitanas y gana la última de pie. No cuenta tu nivel ni tu equipo: todas empiezan igual.','Cada ronda compras heroínas con monedas y las acomodas. Pelean solas. 3 iguales suben de estrella, y 2 o 3 del mismo tipo dan un bono.','En las rondas 3, 6 y 9 sale el tesoro: hay una joya de cada una. Escoge primero quien trae la corona y luego quien va perdiendo.','Según tu lugar ganas o pierdes fama. Con fama consigues las coronas de liga, que son para siempre. La de la Reina es solo de quien va en primer lugar de la Tabla.','Cada mes hay una corona distinta: gana 3 veces ese mes para quedártela. Tu heroína la lleva puesta en todo el juego.']})}"""
assert t.count(a)==1;t=t.replace(a,'\n'+B(lib)+a)
# Modos
cambia("""${unlOk('titanes')?(ttDot()?'¡Función nueva!':sub('titanes')):sub('titanes')}</em></button>\n  ${crCard()}""","""${unlOk('titanes')?(ttDot()?'¡Función nueva!':sub('titanes')):sub('titanes')}</em></button>\n  ${krCardM()}${crCard()}""")
cambia("if(n==='cruzada'){subT.cru='';crOpen();return}","if(n==='cruzada'){subT.cru='';crOpen();return}if(n==='corona'){subT.cor='';krEntr();return}")
# corona puesta: Escuadrón y victoria
cambia("bw=b.x1-b.x0,bh=b.y1-b.y0,k=nuK(Math.min(2.2,w/bw,h/bh),d),fr=Math.floor((t+(id.charCodeAt(0)%7)*.31)*a.fpsI)%a.ni,q=v=>Math.round(v*d)/d;","bw=b.x1-b.x0,bh=b.y1-b.y0,kr=o==='sil'||tab==='rec'?0:krPuesta(id),k=nuK(Math.min(2.2,w/bw,h/(bh*(kr?1.24:1))),d),fr=Math.floor((t+(id.charCodeAt(0)%7)*.31)*a.fpsI)%a.ni,q=v=>Math.round(v*d)/d;")
cambia("q((w-bw*k)/2),q(h-bh*k),bw*k,bh*k);\n    if(o==='sil')","q((w-bw*k)/2),q(h-bh*k),bw*k,bh*k);if(kr)krCorD(g,id,kr,a.imI,fr*a.fw,0,a.fw,a.fh,q((w-bw*k)/2)-b.x0*k,q(h-bh*k)-b.y0*k,k,d,a.ax,'u'+w);\n    if(o==='sil')")
# tarjeta de jugador
cambia("g.drawImage(im,f%c*fw,Math.floor(f/c)*fh,fw,fh,cx-fw*k/2,by-fh*k,fw*k,fh*k)}\n  else{idleNeed(id);","g.drawImage(im,f%c*fw,Math.floor(f/c)*fh,fw,fh,cx-fw*k/2,by-fh*k,fw*k,fh*k);const kr=krPuesta(id);if(kr)krCorD(g,id,kr,im,f%c*fw,Math.floor(f/c)*fh,fw,fh,cx-fw*k/2,by-fh*k,k,dv,fw/2,'t')}\n  else{idleNeed(id);")
cambia("Math.round(cx-bw*z/2),Math.round(by-bh*z),bw*z,bh*z);g.imageSmoothingEnabled=true}}","Math.round(cx-bw*z/2),Math.round(by-bh*z),bw*z,bh*z);g.imageSmoothingEnabled=true;const kr=krPuesta(id);if(kr)krCorD(g,id,kr,a.imI,f*a.fw,0,a.fw,a.fh,Math.round(cx-bw*z/2)-b.x0*z,Math.round(by-bh*z)-b.y0*z,z,dv,a.ax,'t')}}")
# inicio
cambia("else g.drawImage(sh,sx0,sy0,kbw,kbh,-kw/2,-kh,kw,kh)}\n","else g.drawImage(sh,sx0,sy0,kbw,kbh,-kw/2,-kh,kw,kh);const kr=krPuesta(hid);if(kr)krCorD(g,hid,kr,sh,sx0,sy0,kbw,kbh,-kw/2,-kh,ks,dp,kbw/2,'l')}\n")
cambia("if(im.complete&&im.naturalWidth)g.drawImage(im,fr*a.fw,0,a.fw,a.fh,-cx*k,-a.ay*k,a.fw*k,a.fh*k);\n","if(im.complete&&im.naturalWidth)g.drawImage(im,fr*a.fw,0,a.fw,a.fh,-cx*k,-a.ay*k,a.fw*k,a.fh*k);{const kr=im===a.imI&&krPuesta(id);if(kr)krCorD(g,id,kr,im,fr*a.fw,0,a.fw,a.fh,-cx*k,-a.ay*k,k,Math.min(3,window.devicePixelRatio||1),a.ax,'l')}\n")
# en la pelea, la barra de vida sube para no tapar la corona
cambia("NUH[id]||(NUH[id]=heroTop(id)),m=hhMax(id)","(NUH[id]||(NUH[id]=heroTop(id)))+(krPuesta(id)?22:0),m=hhMax(id)")
cambia("h=CRB?mnH(id,crZ())+3:NUH[id]||66;if(J.g==null","h=CRB?mnH(id,crZ())+3:(NUH[id]||66)+(krPuesta(id)?22:0);if(J.g==null")
# marcos de perfil
cambia("const PFL=()=>PFR.filter(x=>!x[3]||","const PFL=()=>PFR.filter(x=>typeof x[3]==='function'?x[3]():!x[3]||")
m=re.search(r"(\['h30',.*?,-30\])\];",t,flags=re.S);assert m
fr="""/*KR>*/,
/* premios de La Corona */
['k3','La Corona: Oro',`@{background:linear-gradient(#ffe27a,#f2a72c);border:3px solid #17110a;border-radius:12px;box-shadow:inset 0 0 0 2px #fff3a8,0 3px 0 #17110a;padding:6px 20px 6px 7px;gap:9px}@ .pfa img{border:3px solid #17110a;border-radius:9px;background:#c8232c}@ .pft b{color:#17110a;text-shadow:none}@ .pft small{color:#7a2a10}`,()=>!!(s.cor&&s.cor.mx>=320)],
['k5','La Corona: Diamante',`@{background:repeating-linear-gradient(115deg,#d9fff4 0 14px,#b8f2e6 14px 28px);border:3px solid #17110a;border-radius:14px;box-shadow:inset 0 0 0 2px #fff,0 0 0 2px #ffc93f,0 4px 0 2px #17110a;padding:6px 22px 6px 8px;gap:10px}@ .pfa img{border:3px solid #17110a}@ .pfa{box-shadow:0 0 0 3px #ffc93f!important}@ .pft b{color:#17110a;text-shadow:none}@ .pft small{color:#2a6a60}`,()=>!!(s.cor&&s.cor.mx>=950)],
['kq','La Corona: Reina',`@{background:repeating-linear-gradient(90deg,#c8232c 0 16px,#a81a26 16px 32px);border:3px solid #ffd23f;border-radius:12px;box-shadow:0 0 0 3px #17110a,0 4px 0 3px #17110a;padding:7px 24px 6px 9px;gap:11px}@ .pfa{width:50px;height:50px}@ .pfa img{width:50px;height:50px;border:3px solid #ffd23f}@ .pfa::before{content:"";position:absolute;left:8px;top:-15px;width:34px;height:18px;z-index:2;background:#ffd23f;clip-path:polygon(0 100%,0 25%,25% 60%,50% 0,75% 60%,100% 25%,100% 100%);filter:drop-shadow(0 1px 0 #17110a)}@ .pft b{font-size:20px}@ .pft small{color:#ffe27a}`,()=>!!(s.cor&&s.cor.q)]
/*<KR*/"""
t=t[:m.start()]+m.group(1)+fr+'];'+t[m.end():]
# efectos de "jugo" para el modo
a="NUA.jgfx=()=>{s.jg=s.jg===0?1:0;";assert t.count(a)==1
t=t.replace(a,B("KRX={bum:jgBum,spk:jgSpk,img:jgImg,ring:jgRing,txt:jgTxt,all:jgAll,a:jgA,JE,c:jgC};")+'\n'+a)
# la versión oculta de prueba usa su propia partida guardada
K1="'mochiProto1'";K2="(/krx/.test(location.hash)?'mochiPrueba':'mochiProto1')"
t=t.replace(K2,K1)
if OC: t=t.replace(K1,K2)
open(P,'w',encoding='utf8').write(t);print('listo',len(t),'oculto' if OC else 'a la vista')
