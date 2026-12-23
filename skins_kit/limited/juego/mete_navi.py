"""mete la skin navi de las 7 Limited en index.html (una sola vez)"""
import json,re
P='/home/claude/heroes/index.html';t=open(P,encoding='utf8').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
TC=' Se carga con cada turno y se usa con su botón.'
D={
'astra':dict(n='Arbolito de Navidad',nm=['Esfera navideña','Estrella del árbol','¡Feliz Navidad!'],ds=['Lanza una esfera de Navidad con su listón al enemigo más cercano.','Cae la estrella de la punta del árbol sobre el enemigo más cercano: un golpe muy fuerte que lo aturde.','Crece un pino gigante que jala a los enemigos al centro, les da 6 golpes de 80% cuando se prenden sus luces y los aturde.'+TC],
  g=dict(fw=256,fh=224,ax=111.5,ay=220.4,sfw=372,sfh=307,sax=144.7,say=300.9,ufw=559,ufh=319,uax=210.6,uay=298.5,cA=33,cS=33,cU=24)),
'ovillo':dict(n='Suéter navideño',nm=['Bola de estambre','Envuelto para regalo','Tejido de Nochebuena'],ds=['Lanza una bola de estambre con agujas de dulce al enemigo más cercano.','Enreda al enemigo más cercano con una serie de luces, la hace tronar y lo envuelve para regalo: 2 golpes y lo deja amarrado.','Teje una red de luces, llueven esferas y cae una bola de estambre gigante: 2 golpes de 125% a todos y pierden su siguiente turno.'+TC],
  g=dict(fw=395,fh=231,ax=106.6,ay=226.3,sfw=415,sfh=300,sax=123.6,say=227.3,ufw=460,ufh=333,uax=149.6,uay=285.3,cA=30,cS=33,cU=24)),
'brigid':dict(n='Cascanueces',nm=['Estocada de menta','Bastones de dulce','Marcha del Cascanueces'],ds=['Salta hacia el enemigo más cercano y le da una estocada que revienta en menta.','Clava 3 estocadas y brotan bastones de dulce alrededor del enemigo: puede hacerlo sangrar.','Marchan sus soldaditos y se lanza a fondo: 8 cortes entre los enemigos y remata con una menta gigante de 1000% a todos que los hace sangrar.'+TC],
  g=dict(fw=339,fh=266,ax=116.4,ay=258.5,sfw=292,sfh=280,sax=109.0,say=273.8,ufw=494,ufh=304,uax=260.0,uay=273.1,cA=30,cS=36,cU=24)),
'mary':dict(n='Ángel del árbol',nm=['Estrellita de nieve','Estrella de Belén','¡Noche de paz!'],ds=['Lanza una estrella con nieve al enemigo más cercano.','Brilla una estrella sobre el enemigo y deja caer su rayo: 3 rayos en zonas distintas, cada uno hace 400% de daño a los enemigos cercanos.','Baja el ángel de Navidad: 3 tajos (rojo, verde y dorado) y una columna de luz a todos los enemigos (10× de daño).'+TC],
  g=dict(fw=166,fh=244,ax=80,ay=230)),
'brisa':dict(n='Piloto del trineo',nm=['Regalo volador','Torbellino de nieve','¡Regalos para todos!'],ds=['Avienta un regalo envuelto en viento de nieve al enemigo más cercano.','Atrapa a 3 enemigos al azar en torbellinos de nieve y dulces: 3 golpes a cada uno y los retrasa.','Pasa su trineo volador y bombardea con regalos: 5 y uno gigante. 6 golpes de 95% a todos los enemigos y los retrasa.'+TC],
  g=dict(fw=399,fh=226,ax=101.3,ay=212.2,sfw=457,sfh=217,sax=145.6,say=212.2,ufw=558,ufh=390,uax=228.1,uay=297.7,cA=20,cS=22,cU=18)),
'garra':dict(n='Leñadora de Navidad',nm=['Hachazo helado','Bosque nevado','¡Árbol va!'],ds=['Salta hacia el enemigo más cercano y le da un hachazo de hielo.','Parte el piso helado con el hacha y brotan pinos nevados. Pega 3 veces al enemigo, alcanza a los que estén cerca y le deja una quemadura de frío 2 turnos.','Caen tres troncos y al final se derrumba un pino gigante: 4 golpes de 120% a todos y les deja una quemadura de frío 2 turnos.'+TC],
  g=dict(fh=303,ay=251.5,sfh=329,say=279.0,ufh=380,uay=297.6)),
'lana':dict(n='Renita de Nochebuena',nm=['Cascabel dorado','Chocolate caliente','¡Ahí van los renos!'],ds=['Gira su bastón de dulce y lanza un cascabel dorado al enemigo más cercano.','Le sirve chocolate caliente a cada aliada. Cura 30% de la vida del escuadrón.','Pasa su manada de renos tres veces: 3 golpes de 120% a todos y cura 20% de la vida del escuadrón.'+TC],
  g=dict(fw=266,fh=222,ax=155.8,ay=218.9,sfw=372,sfh=358,sax=126.1,say=287.0,ufw=293,ufh=267,uax=190.8,uay=256.0,cI=31,cA=17,cS=22,cU=24)),
}
for h,d in D.items():
    e={'n':d['n'],'nm':d['nm'],'ds':d['ds'],'px':1,'P':f'a/nv_{h}_p.webp','I':f'a/nv_{h}_i.webp','A':f'a/nv_{h}_a.webp'}
    if h=='mary':e['ub']='a/nv_mary_sk.webp'
    else:e['S']=f'a/nv_{h}_s.webp';e['U']=f'a/nv_{h}_u.webp'
    if h not in('garra','brigid'):e['pj']=f'px_{h}_navi_a'
    e.update(d['g']);m=re.search(r'\n '+h+r':\{(\w+):\{"n": .*\}\},?\n',t);assert m,h
    l=m.group(0);i=l.rindex('}}')+1;t=t[:m.start()]+l[:i]+',\n  navi:'+json.dumps(e,ensure_ascii=False)+l[i:]+t[m.end():]
# efectos
V=[('px_astra_navi_u',240,208,120,186,88,10),('px_astra_navi_s',176,176,76,128,54,10),('px_mary_navi_s',128,208,64,190,44,10),('px_mary_navi_b',288,176,144,92,70,10),('px_mary_navi_u',288,176,144,92,140,12),('px_lana_navi_s',144,168,72,156,58,10),('px_lana_navi_u',280,200,140,172,88,10),('px_brisa_navi_s',144,128,72,118,66,11),('px_brisa_navi_u',300,200,150,182,156,12),('px_garra_navi_a',160,136,100,72,26,10),('px_garra_navi_s',176,168,88,146,56,10),('px_garra_navi_u',280,200,140,172,88,10),('px_ovillo_navi_s',184,160,116,88,74,10),('px_ovillo_navi_u',288,212,144,162,88,10),('px_brigid_navi_a',192,128,112,64,24,8),('px_brigid_navi_s',208,168,112,92,71,10),('px_brigid_navi_u',296,212,148,160,90,10)]
i=t.index("V('px_garra_u',224,160");t=t[:i]+''.join("V('%s',%s);"%(v[0],','.join(map(str,v[1:]))) for v in V)+"\n/* pie:1 = el dibujo se para en el piso de los enemigos (si no, se centra en ellos) */\nfor(const h of['astra','ovillo','brigid'])VX[`px_${h}_navi_u`].pie=1;\n"+t[i:]
rep("'mary_eclipse','brisa_cielo'])","'mary_eclipse','brisa_cielo','lana_navi','brisa_navi','astra_navi','ovillo_navi','mary_navi'])")
rep("for(const id of ['solenne','astra','astra_sol'])VX","for(const id of ['solenne','astra','astra_sol','astra_navi'])VX")
rep("const c=pxMid(al);pxFx('px_'+id+'_u',c.x,o.mid?c.cy:","const c=pxMid(al);pxFx('px_'+id+'_u',c.x,VX[pxSk('px_'+id+'_u')].pie?c.y+6:o.mid?c.cy:")
rep("!/(2|rosa_a)\\.webp$/.test(ART.brigid.A)","!skinOn(id)&&!/2\\.webp$/.test(ART.brigid.A)")
# Mary con cualquier skin
rep("(id!=='mary'||k.includes('_eclipse_')===skinOn(id)))limg(VX[k].src);if(id==='mary'&&skinOn(id))limg(SKINA.mary.eclipse.ub);","(id!=='mary'||(skinOn(id)?k.includes('_'+s.skn[id]+'_'):/^px_mary_[a-z]$/.test(k))))limg(VX[k].src);if(id==='mary'&&skinOn(id))limg(SKINA.mary[s.skn[id]].ub);")
# Freya: con hielo la quemadura es de frio
rep("fxFire(e.x+(e.pl||0),e.y,.6)});\n   [.65,1.05]","s.skn&&s.skn[id]==='navi'?pxImp(e,'#bfeaff',5):fxFire(e.x+(e.pl||0),e.y,.6)});\n   [.65,1.05]")
rep("t.bnby=id;lLab(t,'¡QUEMADURA!','#ff8a3d')}}))})},\n u:(i,id)=>pxUlt(i,id,{w:1,H:[.45","t.bnby=id;grBrn(t)}}))})},\n u:(i,id)=>pxUlt(i,id,{w:1,H:[.45")
rep("e.bnby=id;lLab(e,'¡QUEMADURA!','#ff8a3d')}})});\nObject.assign(LMX.brigid","e.bnby=id;grBrn(e)}})});\nObject.assign(LMX.brigid")
rep("Object.assign(LMX.garra,{sk:","const grBrn=e=>s.skn&&s.skn.garra==='navi'?lLab(e,'¡QUEMADURA DE FRÍO!','#8fdcff'):lLab(e,'¡QUEMADURA!','#ff8a3d');\nObject.assign(LMX.garra,{sk:")
# Vestidor
VS={'lana':"navi:{n:'Renita de Nochebuena',tt:'Su manada de renos pasa tres veces y reparte chocolate',ac:'#ffb45a',bg:'corral',an:'nieve'}",
'astra':"navi:{n:'Arbolito de Navidad',tt:'Su vestido se prende y crece un pino gigante',ac:'#5fd08a',bg:'plaza',an:'nieve'}",
'ovillo':"navi:{n:'Suéter navideño',tt:'Teje luces y envuelve al enemigo para regalo',ac:'#ff6a6a',bg:'sala',an:'soles'}",
'brigid':"navi:{n:'Cascanueces',tt:'Capitana de los soldaditos: pega con pura menta',ac:'#ff8a9a',bg:'juguetes',an:'confeti'}",
'mary':"navi:{n:'Ángel del árbol',tt:'Bajó de la punta del pino con su corona de velas',ac:'#ffe27a',bg:'cima',an:'nieve'}",
'brisa':"navi:{n:'Piloto del trineo',tt:'Vuela con sus renos y bombardea con regalos',ac:'#ff7a6a',bg:'techos',an:'nieve'}",
'garra':"navi:{n:'Leñadora de Navidad',tt:'Hacha de hielo: tumba pinos enteros sobre el enemigo',ac:'#a8dcff',bg:'bosquen',an:'nieve'}"}
a=t.index('const VSI={')
for h,x in VS.items():
    i=t.index('\n '+h+":{'':{n:'Original'",a);j=t.index('}}',i)+1;t=t[:j]+',\n  '+x+t[j:]
# pruebas del Vestidor: la skin puesta decide su proyectil y a que altura va el efecto
for h,k in(('lana','luna'),('astra','sol'),('ovillo','truco'),('mary','eclipse'),('brisa','cielo')):rep(f"SLX[v.k?'px_{h}_{k}_a':'px_{h}_a']",f"SLX[v.k?`px_{h}_${{v.k}}_a`:'px_{h}_a']")
rep("vsPx(v,'px_astra_u',t,v.k?-50:-10,1.5)","vsPx(v,'px_astra_u',t,v.k==='navi'?6:v.k?-50:-10,1.5)")
rep("vsPx(v,'px_ovillo_u',t,-56,1.5)","vsPx(v,'px_ovillo_u',t,v.k==='navi'?6:-56,1.5)")
rep("vsPx(v,'px_brigid_u',t,-56,1.5)","vsPx(v,'px_brigid_u',t,v.k==='navi'?6:-56,1.5)")
rep("g.translate(v.hx-v.dx-(v.k?8:0),0)","g.translate(v.hx-v.dx-(v.k==='luna'?8:0),0)")
open(P,'w',encoding='utf8').write(t);print('listo')
