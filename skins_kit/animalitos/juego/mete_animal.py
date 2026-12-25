"""mete la skin 'animal' de las 27 heroinas con movimiento en index.html (una sola vez)"""
import json,re,os
R=os.environ.get('RAIZ','/home/claude/heroes/');AQ=os.path.dirname(os.path.abspath(__file__))+'/';P=R+'index.html';t=open(P,encoding='utf8').read()
M=json.load(open(AQ+'medidas.json'));FX=json.load(open(AQ+'efectos.json'))
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]);t=t.replace(a,b)
TC=' Se carga con cada turno y se usa con su botón.'
CE=' al enemigo más cercano.'
# id: nombre, lema, color, [ataque, habilidad, ultimate], [que hace cada uno]
T={
'mary':('Abejita','La reina del panal: pega con pura miel','#ffc93a',['Gota de miel','Chorros de miel','¡Enjambre real!'],['Lanza una gota de miel'+CE,'Caen 3 chorros de miel en zonas distintas: cada uno hace 400% de daño a los enemigos cercanos.','Sale su enjambre: 3 aguijonazos y cae una abejota gigante sobre todos los enemigos (10× de daño).']),
'rider':('Murciélaga','Sale de noche con su nube de murciélagos','#ff4a5e',['Tajo murciélago','Aleteo carmesí','¡Mordida de medianoche!'],['Lanza un tajo rojo con murciélagos'+CE,'Da 6 tajos con murciélagos repartidos entre los enemigos, 130% de daño cada uno.','8 zarpazos rápidos y un murciélago gigante muerde a todos los enemigos (12× de daño). Sangrado: daño extra durante 2 turnos.']),
'lana':('Lobita feroz','Le aúlla a la luna y cuida a su manada','#a8c4ff',['Luna de loba','Aullido de manada','¡Luna llena!'],['Lanza una luna creciente'+CE,'Su aullido anima a cada aliada y cura 22% de la vida del escuadrón.','Aúlla, da 2 zarpazos y una loba gigante muerde a todos: 3 golpes de 120% y cura 15% de la vida del escuadrón.']),
'brisa':('Pingüina capitana','Capitana del hielo: manda a toda su colonia','#7ac8ff',['Pescadazo','Remolino de peces','¡Estampida de pingüinas!'],['Avienta un pescado'+CE,'Atrapa a 3 enemigos al azar en un remolino con peces: 3 golpes de 75% a cada uno y retrasa su turno.','Pasa toda su colonia y al final una pingüina gigante: 6 golpes de 95% a todos los enemigos y los retrasa.']),
'astra':('Ajolota','Reina de las burbujas de Xochimilco','#ff8ab8',['Burbuja rosa','Burbujota','¡Fuente del ajolote!'],['Lanza una burbuja'+CE,'Cae una burbuja gigante sobre el enemigo más cercano: 420% de daño y lo aturde.','Un remolino rosa jala a los enemigos al centro, les da 6 golpes de 80%, brota una ajolota gigante y los aturde.']),
'garra':('Osita polar','Garras de hielo y mucho abrazo','#8ad8ff',['Zarpazo de hielo','Picos de hielo','¡Osa de las nieves!'],['Salta hacia el enemigo más cercano y le da un zarpazo de hielo.','Salta al enemigo más cercano, parte el suelo y brotan picos de hielo: un golpe de 180% y dos de 90%; alcanza a los de al lado y le deja una quemadura de frío 2 turnos.','3 zarpazos helados y brota una osa polar gigante: 4 golpes de 120% a todos y les deja una quemadura de frío 2 turnos.']),
'ovillo':('Gatita tricolor','Juega con el estambre y con los enemigos','#ff9a4a',['Bola de estambre','Zarpazo y nudo','¡Gata gigante!'],['Lanza una bola de estambre'+CE,'2 zarpazos (150% cada uno) y amarra al enemigo con su estambre: pierde su siguiente turno.','Llueven bolas de estambre y cae una gata gigante: 2 golpes de 125% a todos y pierden su siguiente turno.']),
'brigid':('Narval','Unicornio del mar: esgrima con su cuerno','#6ad8e8',['Cuernazo','Triple cuerno','¡Narval de las profundidades!'],['Salta hacia el enemigo más cercano y le da una estocada con su cuerno de agua.','Salta al enemigo y le da 3 cuernazos de 160% (+35% crítico); cada crítico lo hace sangrar.','8 cortes de agua entre los enemigos y brota un narval gigante: 1000% a todos y los hace sangrar.']),
'centella':('Guepardo','La más rápida: ni la ves pasar','#ffb02e',['Zarpazos veloces','Destello felino','¡Carrera del rayo!'],['Da una ráfaga de zarpazos con rayo'+CE,'Desaparece y le da un zarpazo a 3 enemigos al azar, 200% de daño cada uno.','6 zarpazos relámpago y un guepardo gigante pasa corriendo sobre todos los enemigos (10× de daño).']),
'lienza':('Pulpita','Ocho brazos, ocho pinceles','#ff7ab0',['Tentáculos de tinta','Tentáculo pegajoso','¡Tragona de tinta!'],['Hace un charco de tinta bajo el enemigo más cercano y de ahí salen tentáculos que lo golpean.','Estira un tentáculo, jala al enemigo más fuerte, le hace 250% de daño y tiene 50% de aturdirlo.','Un charco de tinta jala a todos y una pulpita gigante se los come (10× de daño).']),
'atena':('Erizo','Chiquita y con mil púas','#e8b06a',['Púa','Bola de púas','¡Lluvia de púas!'],['Lanza una púa'+CE,'Se hace bola y rueda sobre todos los enemigos: 5 golpes, 500% de daño en total.','Llueven púas y cae un erizo gigante sobre todos los enemigos (10× de daño).']),
'lubu':('Potrilla roja','Liebre roja: nadie la alcanza','#ff6a3a',['Tajo de herradura','Lluvia de herraduras','¡Estampida roja!'],['Lanza un tajo de fuego con herraduras'+CE,'Caen herraduras al rojo vivo: 6 golpes repartidos entre los enemigos, 130% de daño cada uno.','Pasa su estampida y al final una potra gigante arrolla a todos (10× de daño).']),
'kagura':('Panda','Come bambú y rueda sobre todos','#8ad85a',['Bambú volador','Bambuzal','¡Panda-rama!'],['Lanza un bambú'+CE,'Cae una lluvia de bambú sobre los enemigos y les hace 400% de daño.','Caen pandas del cielo y al final uno gigante aplasta a todos (10× de daño).']),
'thordis':('Cabrita','Topetones con trueno incluido','#8ab8ff',['Cabrita al ataque','Topetón de trueno','¡Reina de la montaña!'],['Lanza una cabrita que embiste'+CE.replace(' al',' al'),'Una cabra cae de topetazo con dos rayos: 300% de daño y aturde al enemigo.','Dos cabras caen del cielo y una gigante embiste: golpea hasta a 4 enemigos, 300% a cada uno.']),
'zenobia':('Vaquita','Su campana suena y todos corren','#e8dcff',['Cencerro','¡Campanazo!','¡Se vino el ganado!'],['Lanza su cencerro'+CE,'Cae una campana enorme: golpe fuerte, el doble de daño a enemigos con la vida completa.','Pasa su ganado sobre un charco de leche y cae una vaca gigante: 500% de daño a todos los enemigos.']),
'cipria':('Flamenquita','Baila en una pata y cura con plumas','#ff9ab0',['Pluma rosa','Baile de plumas','¡Danza del flamenco!'],['Lanza una pluma'+CE,'Sus plumas rosas curan 15% de la vida del escuadrón.','Sale un flamenco gigante, bate sus alas y cura 34% de la vida del escuadrón. En automático la usa cuando la vida baja de 70%.']),
'apolonia':('Leoncita','Su melena es un sol','#ffb23a',['Solecito','Garra solar','¡Rugido del mediodía!'],['Lanza un solecito'+CE,'Zarpazo de fuego a 2 enemigos.','3 zarpazos de sol, jala a los enemigos al centro y una leona gigante los muerde: 400% de daño.']),
'adama':('Monita','Se cuelga, se ríe y avienta plátanos','#ffd83a',['Platanazo','Racimo','¡Lluvia de plátanos!'],['Lanza un plátano'+CE,'Le cae un racimo de plátanos a un enemigo: lo daña y lo atrapa, pierde su turno.','Llueven plátanos y cae una mona gigante: 3 golpes de 50% de daño a todos los enemigos y los atrapa.']),
'susanoa':('Viborita','Hija de Orochi: muerde con veneno','#8ae05a',['Tajo de veneno','Doble colmillo','¡Orochi!'],['Lanza un tajo de veneno'+CE,'Dos zarpazos de veneno al mismo enemigo con +50% de probabilidad crítica.','Caen 5 cabezas de víbora y la reina se los traga: 6 golpes de 130% de daño repartidos entre los enemigos.']),
'sora':('Tiburoncita','Chiquita pero con filas de dientes','#6ab8ff',['Colmillo','Mordida','¡Tiburona a la vista!'],['Lanza un colmillo de agua'+CE,'Un tiburón muerde a un enemigo y retrasa su turno.','Las aletas rodean a los enemigos, los jalan al centro y brota una tiburona gigante: 400% de daño.']),
'rin':('Zorrita','Fuego azul y mucha travesura','#6ab8ff',['Fuego de zorro','Ronda de fuegos','¡Zorra de nueve fuegos!'],['Lanza un fuego azul'+CE,'Una ronda de fuegos azules golpea a 2 enemigos.','Caen fuegos azules y una zorra gigante los muerde: 500% de daño a todos los enemigos.']),
'yuzu':('Capibara','Siempre tranquila, siempre con su yuzu bien frío','#8ad8ff',['Yuzu helado','Ronda helada','¡Chapuzón helado!'],['Lanza un yuzu helado'+CE,'Unos yuzus helados giran alrededor de un enemigo y revientan: lo dañan y lo congelan, pierde su turno.','Caen yuzus en una poza helada y se echa un clavado una capibara gigante: 3 golpes de 50% de daño a todos los enemigos y los congela.']),
'tama':('Koala','Duerme 20 horas y pega las otras 4','#8ad8b0',['Hojas de eucalipto','Garritas','¡Hora de la siesta!'],['Le deja caer hojas de eucalipto'+CE,'Dos arañazos a enemigos al azar.','Caen 2 koalas dormidos y uno gigante se acuesta encima: 3 golpes de 100% de daño a todos los enemigos.']),
'mika':('Ranita','Salta, salpica y echa porras','#8ae07a',['Burbuja de charco','Croac de ánimo','¡Ranota!'],['Lanza una burbuja'+CE,'Croa para animar: +25% de daño para todo el equipo durante una ronda.','Una rana gigante cae en su charco con 300% de daño y el escuadrón hace 50% más de daño durante 6 s.']),
'pip':('Mapache','Lo que tiras, ella lo avienta','#c8d8ec',['Tapazo','Zarpa callejera','¡Botes fuera!'],['Lanza un tajo con tapas de bote'+CE,'Un zarpazo fuerte a un enemigo: 320% de daño.','Caen tapas de bote y un mapache gigante cae de panzazo: 6 golpes de 130% de daño entre los enemigos.']),
'nori':('Conejita','Zanahorias para todas','#ffa8bc',['Zanahoriazo','Abracito de coneja','¡Cosecha gigante!'],['Lanza una zanahoria'+CE,'Su conejito cuida al equipo: recibe 40% menos de daño hasta su siguiente turno.','Sale una coneja gigante, reparte zanahorias y cura 22% de la vida. En automático la usa cuando la vida baja de 70%.']),
'kiko':('Shiba','Fiel, contenta y con hueso','#ffa84a',['Hueso volador','Huellitas','¡Shiba al rescate!'],['Lanza un hueso'+CE,'Le llueven huellitas: daño al objetivo y recibe +30% de daño durante 2 turnos de Kiko.','Cae un hueso y una shiba gigante embiste al enemigo con más vida: 800% de daño.']),
}
L=list(T)
E={}
for h in L:
    n,tt,ac,nm,ds=T[h];m=M[h];e={'n':n,'nm':nm,'ds':ds[:2]+[ds[2]+TC],'px':1,'ff':1,'P':f'a/an_{h}_p.webp','I':m['I']['f'],'A':m['A']['f']}
    a=m['A'];e.update(fw=a['w'],fh=a['h'],ax=a['ax'],ay=a['ay'])
    if a['c']<a['n']:e['cA']=a['c']
    assert (m['I']['w'],m['I']['h'],m['I']['ax'],m['I']['ay'])==(a['w'],a['h'],a['ax'],a['ay']) and m['I']['c']==m['I']['n'],h
    for k,p in(('S','s'),('U','u')):
        if k in m:q=m[k];e[k]=q['f'];e.update({p+'fw':q['w'],p+'fh':q['h'],p+'ax':q['ax'],p+'ay':q['ay'],'c'+k:q['c']})
    if 'B' in m:q=m['B'];e['ub' if h=='mary' else 'B']=q['f'];e.update(bw=q['w'],bh=q['h'],bax=q['ax'],bay=q['ay'])
    if h not in('garra','brigid','centella','lienza'):e['pj']=f'px_{h}_animal_a'
    if h=='lienza':e.update(ov='pulpo',rp='a/an_lienza_rope.webp')
    for k in('I','A','S','U','B','ub'):
        if k in e:e[k]='a/'+e[k]
    E[h]=e
# 1. ropa: se agrega despues de las que ya hay
t2=t.index('const SKINA={');t2=t.index('\n',t.index('};',t2)) if False else None
i=t.index('const skLk=') if 'const skLk=' in t else t.index('const skEv=')
t=t[:i]+'/* Animalitos: una skin por cada heroina con movimiento (skins_kit/animalitos) */\nfor(const[k,v]of Object.entries('+json.dumps(E,ensure_ascii=False).replace('}, "','},\n "')+'))(SKINA[k]=SKINA[k]||{}).animal=v;\n'+t[i:]
# 2. laminas de efectos
V=[[f'px_{h}_animal_{z}']+q for h in L for z,q in FX[h].items() if z!='a' or h in('garra','brigid','centella')]
a="/* pie:1 = el dibujo se para en el piso de los enemigos (si no, se centra en ellos) */\n"
rep(a,"/* Animalitos: laminas de habilidad y ultimate; el basico que vuela va en SLX */\nfor(const q of "+json.dumps(V).replace(' ','')+")V(...q);\nfor(const id of "+json.dumps([h for h in L if h not in('garra','brigid','centella','lienza')]).replace(' ','')+"){const k='px_'+id+'_animal_a';SLX[k]={src:'a/'+k+'.webp',cw:264,ch:176,ax:190,fn:16,en:10,cols:9,ar:1};Object.defineProperty(SLX[k],'im',{get:()=>limg('a/'+k+'.webp')});SZ[k]=1}\nObject.assign(SLX.px_tama_animal_a,{cw:240,ch:240,ax:120,fn:12,cols:8,at:1});\n"+a+"for(const h of "+json.dumps([h for h in L if h not in('mary','rider')]).replace(' ','')+")VX[`px_${h}_animal_u`].pie=1;\n")
rep("OVM.bola={src:","OVM.pulpo={src:'a/px_lienza_animal_a.webp',fw:288,fh:288,n:44,fps:20,cols:10,ax:144,ay:262,sc:.5/SK,hit:.6};\nOVM.bola={src:")
rep("const pxSk=k=>{const q=/^px_([a-z]+)_([abus])$/.exec(k);","const pxSk=k=>{const q=/^px_([a-z]+)_([abus]\\d?)$/.exec(k);")
rep("VX['px_'+q]={src:'a/px_'+q+'.webp',cw,ch,ax,ay,fn,cols};\nfor(const id of ['mary'])","VX['px_'+q]={src:'a/px_'+q+'.webp',cw,ch,ax,ay,fn,cols};\nfor(const id of ['mary'])")
# la ulti con pie:1 se para en el piso
rep("one?one.y:o.mid?c.cy:c.y+4,{sc:pxSc()});lrHold(k);if(o.vort)","VX[pxSk(k)].pie?(one?footY(one):c.y)+4:one?one.y:o.mid?c.cy:c.y+4,{sc:pxSc()});lrHold(k);if(o.vort)")
rep("(Math.min(...xs)+Math.max(...xs))/2),O.mid?c.cy:c.y+4,{sc:pxSc()});lrHold(k)","(Math.min(...xs)+Math.max(...xs))/2),O.mid&&!VX[pxSk(k)].pie?c.cy:c.y+4,{sc:pxSc()});lrHold(k)")
rep("for(const id of ['solenne','astra','astra_sol','astra_navi'])VX","for(const id of ['solenne','astra','astra_sol','astra_navi','astra_animal'])VX")
# 3. poses sueltas (ULT.B) con otra medida
rep("function ultChar(u,f){const d=ULT[u.id],kb=skinOn(u.id)&&SKINA[u.id][s.skn[u.id]].ub,","const ultB=(id,k)=>{const q=k&&SKINA[id]&&SKINA[id][k];return q&&q.bw?{bw:q.bw,bh:q.bh,bax:q.bax,bay:q.bay}:ULT[id]};\nfunction ultChar(u,f){const d0=ULT[u.id],qb=ultB(u.id,skinOn(u.id)&&s.skn[u.id]),d=qb===d0?d0:Object.assign(Object.create(d0),qb),kb=skinOn(u.id)&&SKINA[u.id][s.skn[u.id]].ub,")
rep("cS:u.cB,cU:u.cB,sfw:u.bw,sfh:u.bh,sax:u.bax,say:u.bay,ufw:u.bw,ufh:u.bh,uax:u.bax,uay:u.bay})}","cS:u.cB,cU:u.cB});const z=ultB(v.id,k);Object.assign(a,{sfw:z.bw,sfh:z.bh,sax:z.bax,say:z.bay,ufw:z.bw,ufh:z.bh,uax:z.bax,uay:z.bay})}")
rep("Object.assign(a,{S:a.B||u.B,ns:u.n,fpsS:u.fps,cS:u.cB,sfw:u.bw,sfh:u.bh,sax:u.bax,say:u.bay,skFireT:1.3})}","{const z=ultB(v.id,k);Object.assign(a,{S:a.B||u.B,ns:u.n,fpsS:u.fps,cS:u.cB,sfw:z.bw,sfh:z.bh,sax:z.bax,say:z.bay,skFireT:1.3})}}")
# 4. Rider: lo de escarcha es solo de Navidad; con otra skin pelea como la normal
rep("const NSKS={rider:","const navR=id=>!!(s.skn&&s.skn[id]==='navi');\nconst NSKS={rider:")
rep("const nsk=id=>NSK[id]||(skinOn(id)?NSKS[id]:null);","const nsk=id=>NSK[id]||(navR(id)?NSKS[id]:null);")
rep("if(id==='rider'&&skinOn(id)){riderUlt(i,id);return}","if(id==='rider'&&navR(id)){riderUlt(i,id);return}")
rep("rider:{sk:(i,id)=>{if(skinOn(id))return nsCast(i,id);","rider:{sk:(i,id)=>{if(navR(id))return nsCast(i,id);")
rep("u:(i,id)=>{if(skinOn(id))return riderUlt(i,id);if(!tbFoes().length)return;ovU=i;cutStart(i,id,'¡Corte del instante!');","u:(i,id)=>{if(navR(id))return riderUlt(i,id);if(!tbFoes().length)return;ovU=i;cutStart(i,id,skNm(id)?skNm(id)[2]:'¡Corte del instante!');")
rep("n=id==='rider'&&skinOn(id)?'Tajo de escarcha'","n=id==='rider'&&navR(id)?'Tajo de escarcha'")
rep("nv=skinOn(id);if(!tbFoes().length&&!alive().length)return;S.m=3;S.t=0;S.f=1;S.cb=null;","nv=navR(id);if(!tbFoes().length&&!alive().length)return;S.m=3;S.t=0;S.f=1;S.cb=null;")
rep("if(id==='rider'&&skinOn(id)&&nsk(id)&&!tbOn())","if(id==='rider'&&navR(id)&&nsk(id)&&!tbOn())")
rep("n:id==='rider'?(skinOn(id)?'Tajo de escarcha'","n:id==='rider'?(navR(id)?'Tajo de escarcha'");rep("d:(id==='rider'?(skinOn(id)?'Desenvaina en un destello helado","d:(id==='rider'?(navR(id)?'Desenvaina en un destello helado")
rep("const nv=k==='rider'&&s.skn&&s.skn.rider,key=","const nv=k==='rider'&&navR('rider'),key=")
rep("if(id==='rider'&&typeof skinOn==='function'&&skinOn(id))for(const k in OVM)ovIm(k)","if(id==='rider'&&typeof skinOn==='function'&&navR(id))for(const k in OVM)ovIm(k)")
rep("if(id==='mary'||id==='rider'&&!skinOn(id)){for(const k in VX)if(k.startsWith('px_'+id+'_')&&(id!=='mary'||(skinOn(id)?k.includes('_'+s.skn[id]+'_'):/^px_mary_[a-z]$/.test(k))))","if(id==='mary'||id==='rider'&&!navR(id)){for(const k in VX)if(k.startsWith('px_'+id+'_')&&(skinOn(id)?k.includes('_'+s.skn[id]+'_'):/^px_[a-z]+_[a-z]\\d?$/.test(k)))")
rep("a(v){if(v.k){vsPj(v,SLX.rn_bas,v.a.fireT)}else vsPj(v,SLX[PFX.rider],v.a.fireT)}","a(v){vsPj(v,SLX[v.k?SKINA.rider[v.k].pj:PFX.rider],v.a.fireT)}")
rep("s(v){if(v.k)for(let k=0;k<4;k++){const t=v.a.skFireT+k*.25;vsOv(v,'orn'","s(v){if(v.k==='navi')for(let k=0;k<4;k++){const t=v.a.skFireT+k*.25;vsOv(v,'orn'")
rep("u(v){if(v.k){for(let k=0;k<8;k++){vsOv(v,'icut'","u(v){if(v.k==='navi'){for(let k=0;k<8;k++){vsOv(v,'icut'")
# 5. Freya: con hielo la quemadura es de frio
rep("s.skn&&s.skn[id]==='navi'?pxImp(e,'#bfeaff',5):fxFire(","grFr()?pxImp(e,'#bfeaff',5):fxFire(")
rep("const grBrn=e=>s.skn&&s.skn.garra==='navi'?","const grFr=()=>!!(s.skn&&(s.skn.garra==='navi'||s.skn.garra==='animal')),grBrn=e=>grFr()?")
rep("fr=k.bnby==='garra'&&s.skn&&s.skn.garra==='navi';","fr=k.bnby==='garra'&&grFr();")
# color de los letreros de golpe con la skin
rep("for(const id of['centella','atena','lubu','kagura','lienza','aramis','dakota','hoplita','hiedra','patina']){const c0=LR_C[id];Object.defineProperty(LR_C,id,{enumerable:true,get:()=>skinOn(id)?VSI[id][s.skn[id]].ac:c0})}","const LRCS=L=>{for(const id of L){const c0=LR_C[id];Object.defineProperty(LR_C,id,{configurable:true,enumerable:true,get:()=>skinOn(id)&&VSI[id]&&VSI[id][s.skn[id]]?VSI[id][s.skn[id]].ac:c0})}};LRCS(['centella','atena','lubu','kagura','lienza','aramis','dakota','hoplita','hiedra','patina']);")
# 6. Vestidor
rep("function vsPx(v,k,t,y,sc,fps,bk,ox){k=v.k&&SKINA[v.id][v.k].px?k.replace(/_([abus])$/,'_'+v.k+'_$1'):k;const m=VX[k];if(!m)return;","function vsPx(v,k,t,y,sc,fps,bk,ox){k=v.k&&SKINA[v.id][v.k].px?k.replace(/_([abus]\\d?)$/,'_'+v.k+'_$1'):k;const m=VX[k];if(!m)return;if(m.pie)y=6;")
rep("vsOv(v,v.k?'bola':'hands',","vsOv(v,v.k?SKINA.lienza[v.k].ov||'bola':'hands',")
FO=json.dumps({h:[T[h][0],T[h][1],T[h][2]] for h in L},ensure_ascii=False)
VJ=open(AQ+'fondos_an.js',encoding='utf8').read()+open(AQ+'vestidor_an.js',encoding='utf8').read().replace('__TXT__',FO)
rep("/* --- estado --- */\nlet VSW=null;",VJ+"/* --- estado --- */\nlet VSW=null;")
open(P,'w',encoding='utf8').write(t);print('listo',len(t))
