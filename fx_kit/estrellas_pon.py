"""mete estrellas.js en index.html (donde estaban las copias).  python3 fx_kit/estrellas_pon.py  · se puede correr varias veces"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
h=open(R+'index.html',encoding='utf8').read();t=open(R+'fx_kit/estrellas.js',encoding='utf8').read().strip()
a,b='/* ===== ESTRELLAS Y LIBROS (fx_kit/estrellas.js','/* fin estrellas.js */'
if a in h:h=h[:h.index(a)]+t+h[h.index(b)+len(b):]
else:
    def pon(x,y,n=1):
        global h
        assert h.count(x)==n,(h.count(x),x);h=h.replace(x,y)
    i=h.index('/* ---------- copias (piezas');j=h.index('/* despertar (copias +10)');h=h[:i]+t+'\n'+h[j:]
    # partida
    pon("const fresh=()=>({gold:50,","const fresh=()=>({esv:1,lib:0,gold:50,")
    pon("if(raw)s=Object.assign(fresh(),JSON.parse(raw))}catch(e){}","if(raw)s=Object.assign(fresh(),{esv:0},JSON.parse(raw))}catch(e){}")
    # fuerza de las habilidades en la pelea
    pon("if(e.hrr)m*=1.1;if(TB.rk>0)m*=1.2;return m}","if(e.hrr)m*=1.1;if(TB.rk>0)m*=1.2;return m*haGol(e,by)}")
    pon("d*=1+.06*(s.lab.sk||0)}}if(e.boss&&!e.vault)","d*=1+.06*(s.lab.sk||0)}}else if(by&&s.own[by])d*=haX(by,0);if(e.boss&&!e.vault)")
    pon("c=Math.random()<critCh()+.01*k+pkSum('crit',id);","c=Math.random()<critCh()+.01*k+pkSum('crit',id)+haCr(id);")
    pon("(buffT>0||buffN>0?1.5:1)*(porN>0?1.25:1)*(c?","(buffT>0||buffN>0?buffX:1)*(porN>0?porX:1)*(c?")
    pon("setBuff=()=>{if(tbOn())","setBuff=()=>{buffX=haBuf();if(tbOn())")
    pon("if(q.t==='rally'){porN=4;","if(q.t==='rally'){porN=4;porX=haRal(id);")
    pon("txt:'+25% DAÑO'","txt:'+'+Math.round((porX-1)*100)+'% DAÑO'");pon("txt:'+50% DAÑO'","txt:'+'+Math.round((buffX-1)*100)+'% DAÑO'")
    pon("if(q.t==='shield'){TB.shd=id;","if(q.t==='shield'){TB.shd=id;TB.shX=haEsc(id);")
    pon("if(tbOn()&&TB.shd)d*=.6;","if(tbOn()&&TB.shd)d*=TB.shX||.6;")
    for x in ("(RD[id].hl||.22)*skB(id)","maxHp()*.22*skB(id)","maxHp()*.15*skB(id)","maxHp()*p*skB(id)","maxHp()*q.hl*skB(id)"):
        assert h.count(x)>=1,x;h=h.replace(x,x.replace('skB','skH'))
    pon("const tbSc=id=>nsk(id)?nsk(id).c:RD[id].cd/2>=12?3:2;","const tbSc=id=>Math.max(1,tbSc0(id)-(haTi(id,1,'es1')?1:0));")
    pon("TB.na=(TB.na||0)+1;TB.cd=TB.cd||{};if(k==='sk'&&","haAct(id,k);TB.na=(TB.na||0)+1;TB.cd=TB.cd||{};if(k==='sk'&&")
    pon("if(k!=='ult'&&HU(id))TB.uc[id]=Math.min(TBU,(TB.uc[id]||0)+1);","if(k!=='ult'&&HU(id))TB.uc[id]=Math.min(TBU,(TB.uc[id]||0)+1+haUc(id,k));")
    pon("Math.max(1+(s.lab.ult||0),c[id]||0)","Math.max(1+(s.lab.ult||0)+haIni(id),c[id]||0)")
    pon(" clFin(id,and?'ult':'atk');clDispara("," haAct(id,and?'ult':L.length>1?'sk':'atk');clFin(id,and?'ult':'atk');clDispara(")
    pon("var pwr=()=>Math.round(teamDps()*10);","var pwr=()=>Math.round(s.team.reduce((a,id)=>a+stDmg(id)*cpSpd(id)/RD[id].rate*haP(id),0)*10);")
    pon("if(!o||o.c<10)return;const f=feet(i),a=ART[id]","if(!esAura(id))return;const f=feet(i),a=ART[id]")
    # libros
    pon("s.tix.n+=chap?6:1;if(chap)s.tix.p+=2;","s.tix.n+=chap?6:1;if(chap)s.tix.p+=2;const lb=libMas(libEt(DFV,chap));")
    pon("(chap?obC(tkIco('p'),'+2 dorados'):'')};VIC=1;","(chap?obC(tkIco('p'),'+2 dorados'):'')+(lb?libOb(lb):'')};VIC=1;")
    pon("s.gems+=gm;save();const own=!!s.own[k];","s.gems+=gm;const lb=libMas(LIBR.tit[0]+LIBR.tit[1]*lv);save();const own=!!s.own[k];")
    pon("<span>+${gm} gemas</span>${!nw","<span>+${gm} gemas</span><span>${esI('lib',18)}+${lb} libros</span>${!nw")
    # cruzada: la capitana da libros en la 5 y una repetida en la 10
    pon("cp=CRCPS[k]?c.riv[k-1][1]:0;c.em+=em;","cp=k===10?c.riv[k-1][1]:0,lb=libMas(LIBR.cru[k===10?2:k===5?1:0]);c.em+=em;")
    pon("'+'+em+' emblemas')+eqObt(","'+'+em+' emblemas')+libOb(lb)+eqObt(")
    pon("if(cp){const q=k===10?CRCAP:CRCO5,t=crAdd(cp,q);","if(cp){const t=crAdd(cp,1);")
    pon("/fragmentos/.test(t)?'+'+q+' fragmentos':t.replace(/ de .*/,'')","t.replace(/ de .*/,'')")
    pon("f=CRCF[k],q=k===10?CRCAP:k===5?CRCO5:0;return`","f=CRCF[k],q=k===10,lb=LIBR.cru[k===10?2:k===5?1:0];return`")
    pon("${q?`<span class=\"fr\">${q} fragmentos</span>`:''}","${esI('lib',16)}${lb}${q?'<span class=\"fr\">1 repetida</span>':''}")
    i=h.index("function crAdd(id,n){");j=h.index("const crFull=id=>")
    h=h[:i]+"""function crAdd(id,n){if(s.own[id]){let e=0,m=0;for(let i=0;i<n;i++){const g=cpGain(id);if(g.e)e+=g.e;else m++}return e?'+'+e+' esencia':'+'+m+(m>1?' repetidas de ':' repetida de ')+RD[id].n}
  const F=s.cru.fr,N=CRNE[crRk(id)];F[id]=(F[id]||0)+n;if(F[id]<N)return F[id]+' de '+N+' para tener a '+RD[id].n;const x=F[id]-N;delete F[id];grant({hero:id});for(let i=0;i<x;i++)cpGain(id);return'nueva'}
"""+h[j:]
    pon("const crFull=id=>{const o=s.own[id];return!!o&&o.p>=cpLeft(id)};","const crFull=id=>!!s.own[id]&&esFalta(id)<=0;")
    pon("CRNE={UR:60,LR:90,LIM:120,PLUS:160},CRPR={UR:50,LR:100,LIM:160,PLUS:220},CRWK={UR:8,LR:6,LIM:4,PLUS:3},CRPK=5","CRNE={UR:6,LR:9,LIM:12,PLUS:16},CRPR={UR:100,LR:200,LIM:320,PLUS:440},CRWK={UR:4,LR:3,LIM:2,PLUS:2},CRPK=1")
    pon("CRCAP=8,CRCO5=3,","")
    pon("/* ---- tienda de fragmentos ---- */","/* ---- tienda de repetidas ---- */");pon("crTop(c,'Fragmentos')","crTop(c,'Tienda')")
    pon("L=ROSTER.filter(r=>ART[r.id]&&frN(r.id)&&(k===","L=ROSTER.filter(r=>ART[r.id]&&FRN[cpR(r.id)]&&(k===")
    pon("Junta fragmentos para conseguir heroínas nuevas o copias de las que ya tienes.","Compra repetidas para subir estrellas, o junta las de una nueva hasta que llegue.")
    pon("N=o?frN(id):CRNE[q],v=o?o.f||0:c.fr[id]||0","N=o?esPide(id)||1:CRNE[q],v=o?Math.min(o.p,N):c.fr[id]||0")
    pon("${fu?'Ya tiene todas':o?`Copia ${v} de ${N}`:`Nueva ${v} de ${N}`}","${fu?'Ya tiene todas':o?`Estrella ${v} de ${N}`:`Nueva ${v} de ${N}`}")
    pon("'Juntaste sus '+CRNE[q]+' fragmentos'","'Juntaste las '+CRNE[q]+' que pedía'")
    # tienda celestial y las de elegir
    pon("/* heroína nueva, o una copia completa si ya la tenías (esencia si ya tiene todas) */","/* heroína nueva, o repetidas si ya la tenías (esencia si ya tiene todas) */")
    pon("if(o.p<cpLeft(id)){o.p++;return h.n+': Copia +1'}s.ess=(s.ess||0)+ESSG[cpR(id)];return h.n+': esencia +'+ESSG[cpR(id)]};","return h.n+': '+cpGain(id).t};")
    pon("const mevTag=id=>{const o=s.own[id];return !o?'Nueva':o.p<cpLeft(id)?'Copia +1':'+'+ESSG[cpR(id)]+' esencia'};","const mevTag=esTag;")
    pon("const tag=id=>{const o=s.own[id];return !o?'NUEVA':o.p>=cpLeft(id)?'+'+ESSG[cpR(id)]+' esencia':'Copia +1'};","const tag=esTag;",2)
    pon("'¿Canjear una copia de '","'¿Canjear una repetida de '")
    pon("(s.own[r.hero]?' (copia)':'')","(s.own[r.hero]?' (repetida)':'')");pon("'Ya la tienes: copia'","'Ya la tienes: repetida'")
    # ficha, escuadron y lista
    pon("`<button class=\"nb s c${dt(cpCan(id))}\" data-m=\"cp\">Copias +${o.c}</button>`","''")
    pon("<p>${r.role}</p></div>\n   <button class=\"nfs\"","${esFila(id,20)}<p>${r.role}</p></div>\n   <button class=\"nfs\"")
    pon("<div class=\"nfx\">${sd}</div>\n   <div class=\"nfb\">","<div class=\"nfx\">${sd}</div>${esArco(id)}\n   <div class=\"nfb\">")
    pon("<button class=\"${k.cl}\" data-m=\"sk${i}\"><i><canvas data-sk=\"${k.ic}\"></canvas></i>","<button class=\"${k.cl}\" data-m=\"sk${i}\"><i><canvas data-sk=\"${k.ic}\"></canvas>${haNvs(id,k)}</i>")
    pon("acts['sk'+q]=()=>skPop(id,q);","acts['sk'+q]=()=>haPon(id,q);")
    pon("critCh()+.01*o.c+pkSum('crit',id))","critCh()+.01*o.c+pkSum('crit',id)+haCr(id))",2)
    pon("toast('Sube sus copias para pasar del nivel '+cap)","toast(esDe(id)>=esTop(id)?'Ya está en su nivel máximo':'Sube una estrella para pasar del nivel '+cap)")
    pon("toast('Sube sus copias para pasar del nivel '+lvCap(id))","toast(esDe(id)>=esTop(id)?'Ya está en su nivel máximo':'Sube una estrella para pasar del nivel '+lvCap(id))")
    pon("${rkT(id,RD[id].r,1)}</em>${uh(id,hh","${rkT(id,RD[id].r,1)}</em>${esPill(id,21)}${uh(id,hh")
    pon("${npt(r.id,92)}${W!=null&&d>d0","${npt(r.id,92)}${esPill(r.id,16)}${W!=null&&d>d0")
    pon("<i class=\"cpk\">COPIA</i>","<i class=\"cpk\">'+esI('on',15)+'</i>")
    pon("`+${2+o.c}% ataque`","`${esDe(r.id)} estrellas`")
    # titulos por estrellas
    pon("{t:'Llega a copias +3',v:id=>s.own[id].c,g:3}","{t:'Súbela a 3 estrellas (a 4 si es UR, LR o Limited)',v:id=>s.own[id].c,g:3,p:id=>esDe(id)+'/'+(esIni(id)>2?4:3)}")
    pon("{t:'Llega a copias +10 y nivel 60',v:id=>Math.min(s.own[id].c/10,s.own[id].l/60),g:1,p:id=>`+${Math.min(10,s.own[id].c)}/10 · Nv","{t:'Todas sus estrellas y nivel 60',v:id=>Math.min(s.own[id].c>=10?1:esDe(id)/esTop(id),s.own[id].l/60),g:1,p:id=>`${esDe(id)}/${esTop(id)} estrellas · Nv")
    # textos
    pon("Las repetidas llegan como copia para subir sus copias.","Las repetidas sirven para subir estrellas.")
    pon("Las repetidas llegan como copia (pieza con su cara) para subir sus copias.","Las repetidas sirven para subir estrellas.")
    pon("La esencia compra copias en la ficha de cada heroína.","La esencia compra repetidas: toca las estrellas en la ficha de cada heroína.")
    pon("Si ya lo tienes, te da una copia.","Si ya lo tienes, te da una repetida.")
    pon("Si te vuelve a salir este héroe, se vuelve una copia. Aquí juntas sus copias: cada +1 le da más ataque, vida, rapidez y crítico.","Si te vuelve a salir este héroe, cuenta como repetida. Toca sus estrellas para gastarlas: cada estrella le da más ataque, vida y nivel de habilidades.")
    pon("En su Tienda compran fragmentos para conseguir heroínas UR, LR y Limited, o copias de las tuyas.","En su Tienda compran heroínas UR, LR y Limited, o repetidas de las tuyas. También ganas Libros de habilidad.")
    pon("La esencia compra copias de tus heroínas.","La esencia compra repetidas de tus heroínas.")
    pon("' ya juntó sus copias! Abre su ficha, toca Copias y súbele un +1: más ataque, vida, rapidez, crítico y 1 nivel más de tope.'","' ya puede subir de estrella! Abre su ficha y toca las estrellas de sus pies: más ataque, vida, nivel máximo y habilidades más altas.'")
    pon("'Tienes copias listas','Súbelas en la ficha del héroe: más daño y nivel máximo.','Ver copias'","'Puedes subir una estrella','Toca las estrellas en la ficha: más daño, vida y nivel máximo.','Ver heroínas'")
    pon("Todas llegan al nivel 60, y cada copia +1 agrega un nivel más, hasta 70.","Todas llegan al nivel 60. Las estrellas suben ese tope, hasta 70.")
    i=h.index("{k:'copias',n:'Copias, fragmentos y esencia'");j=h.index("']},",i)+4
    h=h[:i]+"{k:'copias',n:'Estrellas y repetidas',u:'rec',p:['Las R y SR empiezan con 1 estrella, las SSR con 2 y las UR, LR y Limited con 3. Las UR, LR y Limited llegan a 6 y las demás a 5.','Si te vuelve a salir una heroína, cuenta como repetida. Junta las que pide y toca las estrellas de su ficha para subirla.','Cada estrella da ataque, vida, nivel máximo y deja subir más sus habilidades. La 4, la 5 y la 6 dan una mejora extra.','La esencia compra repetidas, 5 por semana. Se gana con los Jefes de la semana, la Torre y las repetidas que te sobran.']},\n  {k:'libros',n:'Libros de habilidad',u:'sq',p:['Suben por separado el básico, la habilidad y la Ultimate, hasta nivel 10. Toca una habilidad en la ficha.','Cada nivel da 5% más de fuerza. Algunos dan algo extra, como esperar un turno menos.','Salen en las etapas de Normal y Difícil, en la Cruzada y con los Titanes.']},"+h[j:]
    pon("{k:'crut',n:'Tienda de fragmentos'","{k:'crut',n:'Tienda de la Cruzada'")
    pon("'Los emblemas de la Cruzada compran fragmentos de UR, LR y Limited. Sirven para una heroína nueva o para copias.'","'Los emblemas de la Cruzada compran repetidas de UR, LR y Limited. También puedes juntar las de una que no tienes hasta que llegue.'")
open(R+'index.html','w',encoding='utf8').write(h);print('listo')
