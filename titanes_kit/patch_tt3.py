# integra a Brisa, Aurora (ovillo) y Bridget (brigid) como titanes en index.html
import json,re,sys
P='/home/claude/heroes/index.html'; s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit('NO %d/%d: %s'%(c,n,a[:90]))
    s=s.replace(a,b)
NK=('brisa','ovillo','brigid')
# ---- lista, vida/ataque, meta de dibujos
rep("TTK=['rider','centella','mary','lana','garra','astra']","TTK=['rider','centella','mary','lana','garra','astra','brisa','ovillo','brigid']")
rep("const TTML={mary:[.95,1.6],lana:[.6,1],garra:[.9,.82],astra:[.92,.8]};","const TTML={mary:[.95,1.6],lana:[.6,1],garra:[.9,.82],astra:[.92,.8],brisa:[1,1],ovillo:[1,1],brigid:[1,1]};")
m=re.search(r'const TTG=(\{.*?\});\n',s,re.S); G=json.loads(m.group(1)); R=json.load(open('/home/claude/titan/juego/meta.json'))
for k in NK: G['M'][k]=R[k]['M']; G['O'][k]=R[k]['O']
s=s[:m.start(1)]+json.dumps(G,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
# ---- fichas
rep("""  at:[['Estrella fugaz','Un golpe muy fuerte a una heroína.','star'],['Lluvia de estrellas','9 estrellas caen sobre ustedes.','rain'],['Constelación','Las 7 estrellas se unen y caen sobre todas.','const']]}};""",
"""  at:[['Estrella fugaz','Un golpe muy fuerte a una heroína.','star'],['Lluvia de estrellas','9 estrellas caen sobre ustedes.','rain'],['Constelación','Las 7 estrellas se unen y caen sobre todas.','const']]},
 brisa:{n:'TITÁN BRISA',h:'Brisa',c:'#5ac8ff',c2:'#14507e',sub:'PILOTO DEL HURACÁN',ult:'¡HURACÁN!',tc:['#ffffff','#5ac8ff','#14406e','#ffe9a0'],bx:['#1a1a40','#ff9a5a','#3a3a6a','80,60,110'],
  tr:'Pégale con todo',td:'Esquiva el primer golpe de cada ataque básico. Las Habilidades y las Ultimates le pegan completas.',
  fu:'A media vida también esquiva el segundo golpe de cada básico.',
  at:[['Linternazo','Una ráfaga muy fuerte a una heroína.','lamp'],['Ventarrón','Viento a todas: las manda al final de la fila de turnos.','wind'],['Huracán','6 golpes de viento a todas. La hélice avisa un turno antes.','hura']]},
 ovillo:{n:'TITÁN AURORA',h:'Aurora',c:'#ff6ab0',c2:'#7a1a5a',sub:'TEJEDORA DEL DESTINO',ult:'¡DESTINO TEJIDO!',tc:['#ffffff','#ff8ac4','#5a1438','#ffe9a0'],bx:['#140c24','#e86aa8','#3a2438','70,30,60'],
  tr:'Corta el hilo',td:'Ata a 2 heroínas con un hilo rojo: el daño que recibe una también le pega a la otra. El hilo se corta cuando una de las dos usa su Ultimate.',
  fu:'A media vida ata a las 3.',
  at:[['Agujazo','Una aguja muy fuerte a una heroína. Si no hay hilo, ata a 2.','needle'],['Telaraña','Una red a todas: las deja lentas 2 turnos.','web'],['Destino tejido','Golpea a todas. Doble a las que están atadas.','yarn']]},
 brigid:{n:'TITÁN BRIDGET',h:'Bridget',c:'#a88aff',c2:'#3e2a86',sub:'LA ESGRIMISTA DE PLATA',ult:'¡MIL ESTOCADAS!',tc:['#ffffff','#c8b4ff','#2a1660','#ffe9a0'],bx:['#1c1838','#bfb4e8','#4a3a7a','90,70,140'],
  tr:'Acepta el duelo',td:'Cada turno reta a una heroína. Solo la retada le hace daño completo; las demás le hacen 25%.',
  fu:'A media vida, si la retada no le pega, le da una estocada de castigo.',
  at:[['Estocada','Salta a la retada y le clava el florete.','foil'],['Flecha de plata','3 estocadas rápidas.','thr3'],['Mil estocadas','9 estocadas a todas.','foils']]}};""")
rep(""" astra:{n:'Lluvia de meteoros',ic:'const',d:l=>`Caen 5 meteoros repartidos entre los enemigos. Cada uno pega ${Math.round(150+50*l)}% del ataque de Astra.`,v:l=>1.5+.5*l}};""",
""" astra:{n:'Lluvia de meteoros',ic:'const',d:l=>`Caen 5 meteoros repartidos entre los enemigos. Cada uno pega ${Math.round(150+50*l)}% del ataque de Astra.`,v:l=>1.5+.5*l},
 brisa:{n:'Ráfaga a favor',ic:'wind',d:l=>`Tus 3 heroínas actúan seguidas antes que los enemigos, y el enemigo más rápido se retrasa ${40+15*l}% de un turno.`,v:l=>.4+.15*l},
 ovillo:{n:'Bufanda de la suerte',ic:'scarf',d:l=>`La compañera con menos vida recibe ${30+10*l}% menos daño durante 2 de sus turnos.`,v:l=>.3+.1*l},
 brigid:{n:'Duelo de honor',ic:'foils',d:l=>`Durante 2 de sus turnos, los enemigos solo pueden pegarle a Bridget (a la mitad) y ella les regresa ${20+10*l}% de cada golpe.`,v:l=>.2+.1*l}};""")
# ---- inicio de la pelea
rep("ov:[1,1,1],ovt:[-9,-9,-9],rb:0,mks:[]};","ov:[1,1,1],ovt:[-9,-9,-9],rb:0,mks:[],hilo:[],duel:null,dh:0,cas:null};")
# ---- qué hace en su turno
rep("""  /* mary: lanza, alas, juicio */
  return e.cov?['ult']:['a1','cub']}""","""  /* brisa: linternazo, ventarrón, linternazo (la hélice avisa), huracán */
  if(e.tk==='brisa'){const c=(n-1)%4;if(c===2)LX(.2,()=>ttLab(e,'La hélice gira: ¡Huracán en su siguiente turno!','#9fe0ff',22));return[c===3?'ult':c===1?'a2':'a1']}
  /* aurora: agujazo (ata si no hay hilo), telaraña, agujazo, destino tejido */
  if(e.tk==='ovillo'){const c=(n-1)%4;e.hilo=e.hilo.filter(id=>s.team.includes(id)&&hhAlive(id));if(e.hilo.length<2)e.hilo=[];return[c===3?'ult':c===1?'a2':'a1']}
  /* bridget: castiga a la retada que no le pegó (enfurecida) y reta a otra */
  if(e.tk==='brigid'){const L=[],live=ttLive().map(j=>s.team[j]),c=(n-1)%4;if(e.fur&&e.duel&&!e.dh&&live.includes(e.duel)){e.cas=e.duel;L.push('a1')}
    const ot=live.filter(x=>x!==e.duel),Q=ot.length?ot:live,nd=Q[Math.floor(Math.random()*Q.length)];if(nd){e.duel=nd;e.dh=0;e.dlt=T;SFX.play('rare');LX(.15,()=>ttLab(e,'¡Reta a '+RD[nd].n+'!','#c9b8ff',22))}
    L.push(c===3?'ult':c===1?'a2':'a1');return L}
  /* mary: lanza, alas, juicio */
  return e.cov?['ult']:['a1','cub']}""")
# ---- ko y furia
rep("if(st==='ko'){if(k==='lana')e.ov.forEach((v,i)=>v&&ttOvDn(e,i,1));e.mks=[];","if(st==='ko'){if(k==='lana')e.ov.forEach((v,i)=>v&&ttOvDn(e,i,1));e.mks=[];e.hilo=[];e.duel=null;")
rep("if(k==='astra')ttLab(e,'¡Ahora marca a 2!','#8ff7e0',-16)});","if(k==='astra')ttLab(e,'¡Ahora marca a 2!','#8ff7e0',-16);if(k==='brisa')ttLab(e,'¡Ahora esquiva 2 golpes!','#9fe0ff',-16);if(k==='ovillo')LX(.2,()=>ttAta(e,1));if(k==='brigid')ttLab(e,'¡Castiga a la retada que no le pegue!','#c9b8ff',-16)});")
# ---- sus ataques
rep("""    if(!mt&&!e.q.length&&(st==='a1'||st==='a2'||st==='ult'))go(st==='ult'?46:st==='a2'?40:28,()=>ttMark(e))}}""",
"""    if(!mt&&!e.q.length&&(st==='a1'||st==='a2'||st==='ult'))go(st==='ult'?46:st==='a2'?40:28,()=>ttMark(e))}
  if(k==='brisa'){
    if(st==='a1'){ttLab(e,'Linternazo');const j=ttAny();if(j<0)return;const f=feet(j);go(16,()=>{SFX.play('whoosh');ttRaf(e.x-96,e.y-44,f.x+8,f.y-34,.38,()=>{ttSpr('tt_esa',f.x+8,f.y-34,24);ttPuf(f.x+8,f.y,8,'#bfeaff');ttHit(e,j,2.3);shk=1;SFX.play('crit')})})}
    if(st==='a2'){ttLab(e,'Ventarrón');go(10,()=>{SFX.play('whoosh');ttVen(2.1)});[16,24,32].forEach((q,z)=>go(q,()=>{SFX.play('hit');shk=Math.max(shk,.5);ttLive().forEach(j=>{const f=feet(j);ttPuf(f.x+10,f.y-20,4,'#dff4ff');ttHit(e,j,.4)})}));
      go(36,()=>{const L=ttLive().map(j=>s.team[j]);if(!L.length)return;let mx=0;for(const k2 of tbActors()){const v=tbGet(k2);if(v!=null&&v>mx)mx=v}L.forEach((id,q)=>{tbSet(id,mx+1+q);const f=feet(s.team.indexOf(id));nums.push({x:Math.max(f.x+30,84),y:f.y-60,t:1.2,txt:'¡AL FINAL!',c:'#9fe0ff',big:1})});ttLab(e,'¡Las manda al final de la fila!','#9fe0ff',-16);tbUI(1)})}
    if(st==='ult'){e.osc=1;const L0=ttLive();if(!L0.length)return;const cx=L0.reduce((a,j)=>a+feet(j).x,0)/L0.length+8,cy=Math.max(...L0.map(j=>feet(j).y))+4;go(12,()=>{SFX.play('whoosh');ttTor(cx,cy,2.5)});
      [20,24,28,32,36,40].forEach((q,z)=>go(q,()=>{SFX.play(z===5?'boss':'hit');shk=Math.max(shk,z===5?1:.55);ttLive().forEach(j=>{const f=feet(j);ttPuf(f.x+8,f.y-24,4,'#9fe0ff');ttHit(e,j,.38)})}));go(46,()=>{e.osc=0})}}
  if(k==='ovillo'){
    if(st==='a1'){ttLab(e,'Agujazo');const j=ttAny();if(j<0)return;const f=feet(j);go(16,()=>{SFX.play('whoosh');ttAgu(e.x-104,e.y-50,f.x+8,f.y-34,.3,()=>{ttPuf(f.x+8,f.y-30,8,'#ff8ac4');ttHit(e,j,2.3);shk=1;SFX.play('crit')})});go(30,()=>{if(e.hilo.length<2)ttAta(e,e.fur)})}
    if(st==='a2'){ttLab(e,'Telaraña');const L0=ttLive();if(!L0.length)return;const cx=L0.reduce((a,j)=>a+feet(j).x,0)/L0.length+8,cy=L0.reduce((a,j)=>a+feet(j).y,0)/L0.length-40;go(12,()=>{SFX.play('whoosh');ttRed(cx,cy,2.2)});
      go(20,()=>{shk=.7;SFX.play('hit');ttLive().forEach(j=>ttHit(e,j,.55,'slow',2))})}
    if(st==='ult'){e.osc=1;const L0=ttLive();L0.forEach((j,q)=>go(6+q*4,()=>{const f=feet(j);SFX.play('coin');ttTej(e.x-80,e.y-30,f.x+8,f.y-34,.45,2.2,e.hilo.includes(s.team[j])?'#ff2a5a':'#ff9ad0')}));
      go(34,()=>{e.osc=0;shk=1;SFX.play('boss');fx.push({k:'flash',t:.3,c:'#ff8ac4'});TTHX=1;ttLive().forEach((j,q)=>{const at=e.hilo.includes(s.team[j]),f=feet(j);ttPuf(f.x+8,f.y-30,at?12:7,at?'#ff2a5a':'#ff9ad0');if(at)nums.push({x:Math.max(f.x+30,84),y:f.y-74,t:1.2,txt:'¡DOBLE!',c:'#ff5a8a',big:1});ttHit(e,j,at?3.2:1.6)});TTHX=0})}}
  if(k==='brigid'){
    const tg=()=>{const id=e.cas||e.duel;e.cas=null;const j=id?s.team.indexOf(id):-1;return j>=0&&hhAlive(id)?j:ttAny()};
    if(st==='a1'){const cs=!!e.cas;ttLab(e,cs?'¡Castigo!':'Estocada',cs?'#ff6a8a':null);const j=tg();if(j<0)return;const f=feet(j),m=DGM.a1,dx=Math.max(-150,Math.min(40,f.x+m.ax-40-e.x)),dy=f.y+2-(e.y+30);ttMov(e,[[4,0,0],[14,dx,dy],[26,dx,dy],[34,0,0]],26,1);
      go(17,()=>{ttEsto(f.x+70,f.y-34,f.x+6,f.y-34,.08,()=>{ttPuf(f.x+6,f.y-30,8,'#d8ccff');ttHit(e,j,cs?2.8:2.4);shk=1;SFX.play('crit')})})}
    if(st==='a2'){ttLab(e,'Flecha de plata');[10,18,26].forEach((q,z)=>go(q,()=>{const j=ttAny();if(j<0)return;const f=feet(j);SFX.play('whoosh');ttEsto(e.x-120,e.y-40+z*6,f.x+6,f.y-34,.22,()=>{ttPuf(f.x+6,f.y-30,5,'#d8ccff');ttHit(e,j,.9);shk=Math.max(shk,.55);SFX.play('hit')})}))}
    if(st==='ult'){e.osc=1;for(let z=0;z<9;z++)go(32+z*1.5,()=>{const L=ttLive();if(!L.length)return;const j=L[z%L.length],f=feet(j);SFX.play(z===8?'boss':'hit');ttEsto(e.x-140,e.y-30+(z%3-1)*14,f.x+6+(z%3-1)*8,f.y-34+(z%2?8:-8),.14,()=>{shk=Math.max(shk,z===8?1:.5);ttLive().forEach(q=>{const g=feet(q);ttPuf(g.x+8,g.y-30,3,'#d8ccff');ttHit(e,q,.27)})})});go(50,()=>{e.osc=0})}}}""")
# ---- su truco al recibir daño
rep("  if(e.dz)d*=1.5;\n","""  if(e.tk==='brisa'&&TB.ph==='act'&&TB.k==='atk'&&tbIsH(TB.cur)){if(e.bac!==act){e.bac=act;e.bn=0}e.bn++;if(e.bn<=(e.fur?2:1)){ttEsq(e);return 0}}
  if(e.tk==='brigid'&&TB.ph==='act'&&tbIsH(TB.cur)&&e.duel&&hhAlive(e.duel)&&s.team.includes(e.duel)){if(TB.cur===e.duel)e.dh=1;else{d*=.25;if(e.dlac!==act){e.dlac=act;ttLab(e,'25%: no es la retada','#c9b8ff',-8)}}}
  if(e.dz)d*=1.5;
""")
# ---- el hilo se corta con la Ultimate de una de las atadas
rep("function ttUse(id,k){","function ttUse(id,k){{const e=ttE();if(e&&e.tk==='ovillo'&&k==='ult'&&e.hilo.includes(id)){e.hilo=[];const f=feet(s.team.indexOf(id));LX(.15,()=>{SFX.play('crit');ttPuf(f.x+8,f.y-36,10,'#ff5a8a');nums.push({x:Math.max(84,f.x+20),y:f.y-96,t:1.3,txt:'¡HILO CORTADO!',c:'#ffd0ec',big:1})})}}")
# ---- daño a las heroínas: hilo, bufanda y duelo de honor
rep("""  const i=ti!=null&&lv.includes(ti)?ti:lv[Math.floor(Math.random()*lv.length)],S=hs(s.team[i]),f=feet(i);d*=evVul(s.team[i]);""",
"""  let i=ti!=null&&lv.includes(ti)?ti:lv[Math.floor(Math.random()*lv.length)];if(tbOn()&&TB.tn&&TB.tn.n>0){const q=s.team.indexOf(TB.tn.id);if(q>=0&&lv.includes(q)&&q!==i){i=q;d*=.5}}
  const S=hs(s.team[i]),f=feet(i),hid=s.team[i];d*=evVul(hid);if(tbOn()&&TB.bf&&TB.bf[hid]>0)d*=1-TB.bfv;
  if(TTN&&!TTHX){const e=ttE();if(e&&e.tk==='ovillo'&&e.hilo.length>1&&e.hilo.includes(hid)){TTHX=1;e.hlp=T;for(const o of e.hilo){const q=s.team.indexOf(o);if(o!==hid&&q>=0&&hhAlive(o))squadHit(d*.7,q)}TTHX=0}}
  if(tbOn()&&TB.tn&&TB.tn.n>0&&hid===TB.tn.id&&TB.cur&&typeof TB.cur==='object'&&!TB.cur.dead&&!TB.cur.dgd&&d>0){const a=TB.cur;LX(.05,()=>{if(a.dead)return;hitBy=TB.tn?TB.tn.id:'brigid';hit(a,d*(TB.tnv||.3),false)})}""")
rep("let CAPM=0;const DHA={}","let TTHX=0;\nlet CAPM=0;const DHA={}")
# ---- turnos: tomo de Brisa (todas seguidas), bufanda y duelo bajan al empezar su turno
rep("function tmNext(){const x=TB.xt;if(!x)return null;","function tmNext(){if(!TB.xt&&TB.xq&&TB.xq.length){while(TB.xq.length){const id=TB.xq.shift();if(s.team.includes(id)&&hhAlive(id))return id}}const x=TB.xt;if(!x)return null;")
rep("function tmReset(){TB.tm={};","function tmReset(){TB.xq=[];TB.bf={};TB.tn=null;TB.tm={};")
rep("if(tbIsH(k)){if(TTN)ttTurn();","if(tbIsH(k)){if(TB.bf&&TB.bf[k]>0)TB.bf[k]--;if(TB.tn&&TB.tn.id===k&&TB.tn.n>0)TB.tn.n--;if(TTN)ttTurn();")
# ---- los tomos nuevos
rep("""  if(id==='garra')LX(1.15,()=>{TB.gr=1;""","""  if(id==='brisa')LX(1.15,()=>{const L=s.team.filter(h=>h&&h!==id&&hhAlive(h));TB.xq=L.concat([]);ttVen(1.4);SFX.play('whoosh');s.team.forEach((h,j)=>{if(!h||!hhAlive(h))return;const q=feet(j);nums.push({x:Math.max(64,q.x+10),y:q.y-62,t:1.2,txt:'¡A FAVOR!',c:'#9fe0ff',big:1})});
    const a=tbFoes();if(a.length){const r=a.slice().sort((x,y)=>(tbGet(x)==null?1e9:tbGet(x))-(tbGet(y)==null?1e9:tbGet(y)))[0];tbSet(r,(tbGet(r)||0)+1e4/tbSpd(r)*M.v(l));nums.push({x:Math.min(W-70,r.x+(r.pl||0)),y:r.y-(r.tt?150:60),t:1.4,txt:'¡RETRASADO!',c:'#9fe0ff',big:1})}tbUI(1)});
  if(id==='ovillo')LX(1.15,()=>{const L=s.team.filter(h=>h&&hhAlive(h)).sort((a,b)=>HH[a]/hhMax(a)-HH[b]/hhMax(b)),h=L[0];if(!h)return;TB.bf[h]=2;TB.bfv=M.v(l);const q=feet(s.team.indexOf(h));SFX.play('rare');ttPuf(q.x+8,q.y-30,10,'#ff8ac4');nums.push({x:Math.max(64,q.x+10),y:q.y-74,t:1.4,txt:'¡BUFANDA!',c:'#ff8ac4',big:1})});
  if(id==='brigid')LX(1.15,()=>{TB.tn={id,n:2};TB.tnv=M.v(l);SFX.play('boss');shk=.6;ttPuf(f.x+8,f.y-30,10,'#c8b4ff');nums.push({x:Math.max(72,f.x+10),y:f.y-74,t:1.4,txt:'¡EN GUARDIA!',c:'#c8b4ff',big:1})});
  if(id==='garra')LX(1.15,()=>{TB.gr=1;""")
# ---- golpes de su entrada, sombra/oscuridad
rep("lana:[13,21,29,33,58],garra:[11,29,50],astra:[5,9,13,17,21,25,28,57]}[e.tk]","lana:[13,21,29,33,58],garra:[11,29,50],astra:[5,9,13,17,21,25,28,57],brisa:[23,53],ovillo:[23,53],brigid:[23,53]}[e.tk]")
rep("{rider:'34,2,12',mary:'16,40,96',lana:'10,16,60',garra:'40,10,4',astra:'6,4,34'}[e.tk]","{rider:'34,2,12',mary:'16,40,96',lana:'10,16,60',garra:'40,10,4',astra:'6,4,34',brisa:'8,24,52',ovillo:'34,6,26',brigid:'18,10,40'}[e.tk]")
# ---- marcas: hilo rojo entre las atadas y floretes sobre la retada
rep("  for(const id in EVS)if(EVS[id].slp>0){","""  if(e.tk==='ovillo'&&e.hilo.length>1){const P=e.hilo.filter(id=>s.team.includes(id)&&hhAlive(id)).map(id=>{const f=feet(s.team.indexOf(id));return[f.x+6,f.y-36]}),fl=T-(e.hlp||-9)<.25,u=Math.min(1,(T-(e.hlt||-9))/.35);for(let q=0;q+1<P.length;q++){const a=P[q],b=P[q+1];ttHilo(a[0],a[1],a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,fl?'#ffffff':'#ff2a5a',T)}for(const a of P)ttDsc(a[0],a[1],3,fl?'#ffffff':'#ff2a5a')}
  if(e.tk==='brigid'&&e.duel&&s.team.includes(e.duel)&&hhAlive(e.duel)){const f=feet(s.team.indexOf(e.duel)),x=f.x+6,y=f.y-104+Math.round(Math.sin(T*4)*2),u=Math.min(1,(T-(e.dlt||-9))/.3);for(const[z,c]of[[6,'#2a1660'],[2,'#ffffff']]){ttLin(x-10*u,y-10*u,x+10*u,y+10*u,z,c);ttLin(x+10*u,y-10*u,x-10*u,y+10*u,z,c)}ttLin(x-9,y+6,x-5,y+10,4,'#a88aff');ttLin(x+9,y+6,x+5,y+10,4,'#a88aff')}
  for(const id in EVS)if(EVS[id].slp>0){""")
# ---- piezas por código
rep("/* ---- piezas de las titanes Limited ---- */","""/* ---- piezas de Brisa, Aurora y Bridget (por código, en cuadritos) ---- */
/* esquiva de Brisa: se hace a un lado con un silbido de viento */
function ttEsq(e){SFX.play('whoosh');ttLab(e,'¡ESQUIVA!','#bfeaff',-30);ttMov(e,[[0,0,0],[2,26,-8],[7,0,0]],0);for(let i=0;i<3;i++){const y=e.y-60+i*26;fx.push({k:'cb',t:.4,T:.4,d:f=>{const p=.4-f.t;ctx.globalAlpha=Math.min(1,f.t*4);ctx.fillStyle=i%2?'#9fe0ff':'#ffffff';ctx.fillRect(Math.round((e.x-70+p*260)/2)*2,Math.round(y/2)*2,Math.round((40-p*60)/2)*2+2,2)}})}}
/* ráfaga en espiral que crece mientras viaja */
function ttRaf(x0,y0,x1,y1,v,fn){fx.push({k:'cb',t:v,T:v,d:f=>{const p=v-f.t,u=ttEz(p/v),x=x0+(x1-x0)*u,y=y0+(y1-y0)*u-Math.sin(u*Math.PI)*20,B=2,R=6+u*16;ctx.globalAlpha=1;
  for(let i=1;i<7;i++){const q=Math.max(0,u-i*.045),xx=x0+(x1-x0)*q,yy=y0+(y1-y0)*q-Math.sin(q*Math.PI)*20;ctx.fillStyle=i%2?'#9fe0ff':'#ffffff';ctx.fillRect(Math.round(xx/B)*B,Math.round((yy+(i%3-1)*5)/B)*B,(9-i)*2,2)}
  for(let a=0;a<6.2;a+=.18){const r=R*(.25+a/8),t=a-p*24;ctx.fillStyle=a<2.2?'#ffffff':a<4.4?'#9fe0ff':'#2f8ad8';ctx.fillRect(Math.round((x+Math.cos(t)*r)/B)*B,Math.round((y+Math.sin(t)*r*.62)/B)*B,4,2)}}});if(fn)LX(v,fn)}
/* ventarrón: rachas de viento que cruzan al equipo */
function ttVen(d){const L=ttLive(),y0=L.length?Math.min(...L.map(j=>feet(j).y))-96:H*.4,y1=L.length?Math.max(...L.map(j=>feet(j).y)):H*.75;fx.push({k:'cb',t:d,T:d,d:f=>{const p=d-f.t,B=2;ctx.globalAlpha=Math.min(1,p*5,f.t*4);for(let i=0;i<28;i++){const y=y0+(i*37)%Math.max(1,y1-y0),sp=620+(i%5)*130,Lr=28+(i*13)%56,x=W+40-((p*sp+i*97)%(W+160));ctx.fillStyle=i%3?'#9fe0ff':'#ffffff';ctx.fillRect(Math.round(x/B)*B,Math.round(y/B)*B,Math.round(Lr/B)*B,i%4?2:4);
  if(i%4===0)for(let a=0;a<4.6;a+=.3)ctx.fillRect(Math.round((x+Lr+Math.cos(a)*7)/B)*B,Math.round((y-7+Math.sin(a)*7)/B)*B,2,2)}ctx.globalAlpha=1}})}
/* huracán: un remolino gigante sobre el equipo */
function ttTor(cx,cy,d){fx.push({k:'cb',t:d,T:d,d:f=>{const p=d-f.t,B=4;ctx.globalAlpha=Math.min(1,p*4,f.t*4);for(let q=0;q<7;q++){const y=cy-q*28,R=(36+q*20)*Math.min(1,.3+p*1.4),a0=-p*(15+q*2)+q*1.3,sx=Math.sin(p*3+q*.7)*8;for(let a=0;a<2.3;a+=.05){const t=a0+a;ctx.fillStyle=a<.6?'#ffffff':a<1.4?'#9fe0ff':'#2f8ad8';ctx.fillRect(Math.round((cx+sx+Math.cos(t)*R)/B)*B,Math.round((y+Math.sin(t)*R*.22)/2)*2,B,a<1.2?6:4)}}ctx.globalAlpha=1}})}
/* aguja de tejer que vuela jalando el hilo rojo */
function ttAgu(x0,y0,x1,y1,v,fn){fx.push({k:'cb',t:v+.12,T:v+.12,d:f=>{const p=v+.12-f.t,u=ttEz(Math.min(1,p/v)),x=x0+(x1-x0)*u,y=y0+(y1-y0)*u,a=Math.atan2(y1-y0,x1-x0),Lg=36,bx=x-Math.cos(a)*Lg,by=y-Math.sin(a)*Lg;ttLin(x0,y0,bx,by,2,'#ff2a5a');ttLin(bx,by,x,y,6,'#3a1430');ttLin(bx,by,x,y,2,'#f4eefa');ttDsc(bx,by,3,'#ff8ac4')}});if(fn)LX(v,fn)}
/* hilo rojo colgando entre dos puntos */
function ttHilo(x0,y0,x1,y1,c,t){const n=10;let px=x0,py=y0;for(let i=1;i<=n;i++){const u=i/n,x=x0+(x1-x0)*u,y=y0+(y1-y0)*u+Math.sin(u*Math.PI)*(12+Math.sin(t*3)*3);ttLin(px,py,x,y,4,'#3a0a1c');ttLin(px,py,x,y,2,c);px=x;py=y}}
/* telaraña de estambre sobre el equipo */
function ttRed(cx,cy,d){fx.push({k:'cb',t:d,T:d,d:f=>{const p=d-f.t,u=ttEz(p/.45),R=160*u;ctx.globalAlpha=Math.min(1,f.t*3);for(let k=0;k<10;k++){const a=k/10*6.283+.2;ttLin(cx,cy,cx+Math.cos(a)*R,cy+Math.sin(a)*R*.6,2,'#ff7ab8')}
  for(const r of[.3,.6,.92]){let px=0,py=0;for(let k=0;k<=10;k++){const a=k/10*6.283+.2,x=cx+Math.cos(a)*R*r,y=cy+Math.sin(a)*R*r*.6+Math.sin(k*2.1)*3;if(k)ttLin(px,py,x,y,2,'#ffd0ec');px=x;py=y}}ttDsc(cx,cy,5,'#ff5a9a');ctx.globalAlpha=1}})}
/* hilo del destino que crece hacia una heroína */
function ttTej(x0,y0,x1,y1,v,d,c){fx.push({k:'cb',t:d,T:d,d:f=>{const p=d-f.t,u=ttEz(p/v),x=x0+(x1-x0)*u,y=y0+(y1-y0)*u+Math.sin(u*Math.PI)*16;ctx.globalAlpha=Math.min(1,f.t*5);ttHilo(x0,y0,x,y,c,T);ttDsc(x,y,4,'#ffffff');ctx.globalAlpha=1}})}
/* estocada de plata: crece mientras avanza y revienta en chispas */
function ttEsto(x0,y0,x1,y1,v,fn){const T0=v+.22;fx.push({k:'cb',t:T0,T:T0,d:f=>{const el=T0-f.t,u=Math.min(1,el/v),x=x0+(x1-x0)*ttEz(u),y=y0+(y1-y0)*ttEz(u),a=Math.atan2(y1-y0,x1-x0),Lg=18+64*u,w=2+Math.round(u*2)*2;
  if(el<v){const bx=x-Math.cos(a)*Lg,by=y-Math.sin(a)*Lg;ttLin(bx,by,x,y,w+4,'#2a1660');ttLin(bx,by,x,y,w,'#c8b4ff');ttLin(x-Math.cos(a)*Lg*.55,y-Math.sin(a)*Lg*.55,x,y,Math.max(2,w-2),'#ffffff')}
  else{const q=(el-v)/.22,R=6+q*24;ctx.globalAlpha=1-q;for(let k=0;k<8;k++){const b=k/8*6.283;ttLin(x1+Math.cos(b)*R*.4,y1+Math.sin(b)*R*.4,x1+Math.cos(b)*R,y1+Math.sin(b)*R,2,k%2?'#a88aff':'#ffffff')}ctx.globalAlpha=1}}});if(fn)LX(v,fn)}
/* Aurora ata con el hilo rojo a 2 heroínas (o a todas) */
function ttAta(e,all){const L=ttLive().map(j=>s.team[j]);if(L.length<2)return;let A=L.slice().sort(()=>Math.random()-.5);if(!all)A=A.slice(0,2);e.hilo=A;e.hlt=T;SFX.play('rare');ttLab(e,all?'¡Ata a todas con el hilo rojo!':'¡Hilo rojo!','#ff5a8a',14);A.forEach(id=>{const f=feet(s.team.indexOf(id));ttPuf(f.x+6,f.y-34,6,'#ff5a8a')})}
/* ---- piezas de las titanes Limited ---- */""")
# ---- íconos
rep(" const:['.....w......',"," lamp:['....aaaa....','...a....a...','..aaaaaaaa..','..awwwwwwa..','..awwaawwa..','..awaaaawa..','..awaaaawa..','..awwaawwa..','..awwwwwwa..','..aaaaaaaa..','....aaaa....','............'],\n wind:['............','aaaaaaaa....','........a...','.......aw...','aaaaaaww....','............','aaaaaaaaaa..','..........a.','.........aw.','.aaaaaaaww..','............','............'],\n hura:['aaaaaaaaaaaa','.wwwwwwwwww.','..aaaaaaaa..','...wwwwwww..','....aaaaa...','.....wwww...','.....aaa....','......ww....','......a.....','.....w......','.....a......','............'],\n needle:['..........aa','.........awa','........aaa.','.......aw...','......aw....','.....aw.....','....aw......','...aw.......','..aw........','.aw.........','aw..........','w...........'],\n web:['a....a....a.','.a...a...a..','..aaaaaaa...','..a.wa..a...','aaaaaaaaaaaa','..a..a.wa...','..aaaaaaa...','.a...a...a..','a....a....a.','............','............','............'],\n yarn:['....aaaa....','..aawwwwaa..','.awwaawwwwa.','.awwwaawwwa.','awwwwwaawwwa','awaawwwaawwa','awwwaawwwwwa','.awwwwaawwa.','.awwwwwwaa..','..aawwwwaa..','....aaaa..a.','...........a'],\n foil:['...........a','..........a.','.........a..','........a...','.......a....','......a.....','..aaaa......','...aw.......','..awwa......','.aw..a......','a...........','............'],\n thr3:['............','aaaaaaaaaaw.','............','............','aaaaaaaaaaaw','............','............','aaaaaaaaaw..','............','............','............','............'],\n foils:['a..........a','.a........a.','..a......a..','...a....a...','....a..a....','.....aa.....','.....aa.....','....a..a....','..wa....aw..','..ww....ww..','.a........a.','a..........a'],\n scarf:['............','.aaaaaaaaaa.','.awwwwwwwwa.','.aaaaaaaaaa.','.......awa..','.......awa..','.......aaa..','.......awa..','.......awa..','.......a.a..','............','............'],\n const:['.....w......',")
# ---- estados nuevos
rep("gr:{n:'Rugido feroz',c:'#ff9a3d'},mm:{n:'Marca de meteoro',c:'#c9a8f2'}};","gr:{n:'Rugido feroz',c:'#ff9a3d'},mm:{n:'Marca de meteoro',c:'#c9a8f2'},hilo:{n:'Hilo rojo',c:'#ff5a8a'},duel:{n:'Retada',c:'#c8b4ff'},bf:{n:'Bufanda',c:'#ff8ac4'},tn:{n:'Duelo de honor',c:'#a88aff'}};")
rep("  else if(k==='vul'){P(","""  else if(k==='hilo'){g.beginPath();g.moveTo(2.5*u,4*u);g.quadraticCurveTo(6*u,10*u,9.5*u,4*u);g.stroke();g.beginPath();g.arc(2.5*u,4*u,1.4*u,0,7);g.arc(9.5*u,4*u,1.4*u,0,7);g.fill()}
  else if(k==='duel'||k==='tn'){g.beginPath();g.moveTo(3*u,3*u);g.lineTo(9*u,9*u);g.moveTo(9*u,3*u);g.lineTo(3*u,9*u);g.stroke();if(k==='tn'){g.beginPath();g.arc(6*u,6*u,1.6*u,0,7);g.fill()}}
  else if(k==='bf'){P([2.5,3,9.5,3,9.5,5.2,8.2,5.2,8.2,9.6,6.4,9.6,6.4,5.2,2.5,5.2])}
  else if(k==='vul'){P(""")
rep("if(TTN&&ttMk(x))L.push(['mm',0]);","if(TTN&&ttMk(x))L.push(['mm',0]);if(TB.bf&&TB.bf[x]>0)L.push(['bf',TB.bf[x]]);if(TB.tn&&TB.tn.id===x&&TB.tn.n>0)L.push(['tn',TB.tn.n]);if(TTN){const te=ttE();if(te&&te.tk==='ovillo'&&te.hilo.length>1&&te.hilo.includes(x))L.push(['hilo',0]);if(te&&te.tk==='brigid'&&te.duel===x)L.push(['duel',0])}")
rep("mm:'usa su Habilidad o le cae un meteoro'}","mm:'usa su Habilidad o le cae un meteoro',hilo:'el daño de una también le pega a la otra; se corta con su Ultimate',duel:'solo ella le hace daño completo a Bridget',bf:'-'+Math.round((TB.bfv||.4)*100)+'% daño recibido'+t,tn:'los enemigos solo le pegan a ella y les regresa daño'+t}")
open(P,'w').write(s); print('ok',len(s))
