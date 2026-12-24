/* ===== EQUIPO: 6 espacios, 60 piezas en 10 sets, atributos al azar, mejorar a 15, fusionar, reforjar y candado (equipo_kit/) =====
   pieza = {u,sl,r,l,nm,s:[[atributo,tiradas,valor]],m:atributo principal del accesorio,k:1 con candado} */
const EQSL=['w','h','c','g','b','a'],EQSN={w:'Arma',h:'Casco',c:'Traje',g:'Guantes',b:'Botas',a:'Accesorio'},EQMX=15,EQCAP=200;
const EQK={atk:'Ataque',hp:'Vida del equipo',crit:'Crítico',cdmg:'Daño crítico',cd:'Rapidez',boss:'Daño a jefes',gold:'Oro del equipo',red:'Aguante',heal:'Curación',sk:'Daño de Habilidad',ult:'Daño de Ultimate',reg:'Curación por ronda'};
/* cada set: bono con 2, 4 y 6 piezas (los de 2 y 4 son atributos; el de 6 se hace en la pelea) y dónde sale */
const EQT={
 apr:{n:'Aprendiz',c:'#4fae68',p:['Espada de práctica','Gorra de novata','Chaleco de clase','Guantes de entreno','Tenis de clase','Bufanda'],b:[['atk',8],['atk',14]],t:'Su Básico carga el doble la Ultimate',w:'Campaña'},
 arq:{n:'Arquera',c:'#2f8a4a',p:['Arco de goma','Capucha del bosque','Capa de hojas','Guante de tiro','Botas de sendero','Brazalete'],b:[['crit',6],['cdmg',25]],t:'Si saca crítico, carga 1 más de Ultimate',w:'Campaña'},
 her:{n:'Herrera',c:'#c8662a',p:['Martillo de bolsillo','Careta de soldar','Mandil de cuero','Guantes de forja','Botas de acero','Insignia'],b:[['boss',12],['boss',22]],t:'El jefe que golpea recibe 10% más de todas',w:'Campaña'},
 mag:{n:'Hechicera',c:'#6a3ad0',p:['Cetro de neón','Sombrero de bruja','Túnica estelar','Guantes de maga','Zapatillas mágicas','Amuleto'],b:[['sk',15],['sk',30]],t:'1 de cada 4 veces su Habilidad no espera',w:'Torre'},
 rock:{n:'Rockera',c:'#e03a6c',p:['Guitarra eléctrica','Gorro de picos','Chamarra de cuero','Guantes rockeros','Botas de concierto','Audífonos'],b:[['ult',15],['ult',30]],t:'Con su Ultimate, el equipo pega 20% más por 3 turnos',w:'Jefes de la semana'},
 cos:{n:'Cósmica',c:'#7a5ad8',p:['Vaso cósmico','Casco espacial','Traje espacial','Guantes orbitales','Botas lunares','Moño'],b:[['hp',5],['shd',15]],t:'Una vez por pelea aguanta con 1 de vida',w:'Bóveda de núcleos'},
 sam:{n:'Samurái',c:'#c0283a',p:['Katana de luna','Kabuto','Armadura roja','Guanteletes','Sandalias de madera','Abanico'],b:[['atk',10],["first",30]],t:'Si derrota a alguien, ataca otra vez',w:'Torre y Titanes'},
 nin:{n:'Gata ninja',c:'#2a5a6c',p:['Kunai','Capucha de gata','Traje de sombra','Garras','Botas sigilosas','Cascabel'],b:[['cd',5],['cd',9]],t:'Esquiva el primer golpe que le toque',w:'Horda de gemas'},
 pir:{n:'Pirata',c:'#34487c',p:['Sable','Sombrero pirata','Casaca','Garfio','Botas de abordaje','Parche'],b:[['gold',20],['loot',25]],t:'Una pieza extra al vencer a un jefe',w:'Mazmorra de oro'},
 pas:{n:'Pastelera',c:'#e0608c',p:['Rodillo','Gorro de chef','Mandil dulce','Manopla','Zuecos','Galleta sorpresa'],b:[['heal',15],['regt',3]],t:'Levanta a una compañera caída, una vez por pelea',w:'Cruzada'}};
const EQTS=Object.keys(EQT),EQNM={};EQTS.forEach((k,y)=>EQT[k].p.forEach((n,x)=>EQNM[n]={k,sl:EQSL[x],x,y}));
const eqSet=it=>EQT[EQNM[it.nm].k],eqBT=(k,i)=>{const [q,v]=EQT[k].b[i];return q==='shd'?`Escudo de ${v}% de su vida al empezar`:q==='first'?`Primer ataque a cada enemigo +${v}%`:q==='loot'?`${v}% de ganar otra pieza`:q==='regt'?`Cura ${v}% al equipo en su turno`:`${EQK[q]} +${v}%${i&&EQT[k].b[0][0]===q?' más':''}`};
/* principal: v[rareza] x (1+.1 por nivel). Atributos extra: valor de cada tirada */
const EQV={red:[1,1.7,2.8,5,8],crit:[.4,.7,1.1,2,4],cd:[.4,.7,1.2,2,3.4]},EQVA={cdmg:[2,4,7,12,20],boss:[2,3,5,8,14],gold:[3,6,10,16,26],heal:[2,4,7,12,20],hp:[1,1.7,2.8,5,8]};
/* la Bufanda siempre cura al equipo cada ronda */
const EQRG={reg:[1,1.8,3,4.5,7]};
const EQR={atk:[.4,.6,.9,1.4,2.4],hp:[.3,.4,.7,1.1,1.8],crit:[.2,.3,.5,.7,1.1],cdmg:[.8,1.2,1.8,2.8,4.5],cd:[.15,.2,.3,.45,.7],boss:[.5,.8,1.2,2,3.2],gold:[.6,1,1.6,2.6,4],heal:[.5,.8,1.3,2,3.2]},EQN=[0,1,2,3,4];
const eq1=v=>Math.round(v*10)/10;
const itPow=it=>Math.round(RAR[it.r].p*(1+.1*it.l));
const eqMK=it=>({w:'atk',h:'hp',c:'red',g:'crit',b:'cd'})[it.sl]||it.m||'cdmg';
const eqMV=(it,l)=>{const q=l==null?it.l:l,k=eqMK(it),m=1+.1*q;return it.sl==='w'?RAR[it.r].p*m/13:it.sl==='h'?RAR[it.r].p*m/16:(k==='reg'?EQRG:it.sl==='a'?EQVA:EQV)[k][it.r]*m};
const eqRoll=(k,r)=>EQR[k][r]*(.8+Math.random()*.4);
function eqAdd(it){const u=it.s.map(q=>q[0]).concat(eqMK(it)),L=Object.keys(EQR).filter(k=>!u.includes(k)&&(k!=='gold'&&k!=='heal'||Math.random()<.5)),k=rnd(L.length?L:Object.keys(EQR).filter(k=>!u.includes(k)));it.s.push([k,1,eqRoll(k,it.r)]);return[k,1]}
/* cada 3 niveles: gana un atributo (hasta 4) o mejora uno que ya tiene */
function eqMile(it){if(it.s.length<4)return eqAdd(it);const q=rnd(it.s);q[1]++;q[2]+=eqRoll(q[0],it.r);return[q[0],0]}
function eqMk(k,sl,r,l,nm){const x=EQSL.indexOf(sl),it={u:s.uid++,sl,r,l:0,nm:nm||EQT[k].p[x],s:[]};if(sl==='a')it.m=it.nm==='Bufanda'?'reg':rnd(Object.keys(EQVA));for(let i=0;i<EQN[r];i++)eqAdd(it);while(it.l<(l||0)){it.l++;if(it.l%3===0)eqMile(it)}return it}
/* qué sets suelta cada modo */
const EQDR={boss:['apr','arq','her'],tower:['mag','sam'],titan:['sam'],dun:['pir'],vcore:['cos'],horde:['nin'],evb:['rock'],cru:['pas']};
function rollItem(t,md){const w=[[70,24,5,1,0],[45,35,15,4.5,.5],[50,32,13,4,1],[0,40,40,16,4]][t];let x=Math.random()*100,r=0;while(r<4&&x>=w[r]){x-=w[r];r++}return eqMk(rnd(EQDR[md]||EQTS),rnd(EQSL),r,0)}
const minR=(it,m)=>{if(it.r<m){const k=eqMk(EQNM[it.nm].k,it.sl,m,0);it.r=m;it.s=k.s}return it};
const eqLootP=()=>s.team.some(id=>eqTot(id).loot)?.25:0;
/* suelta piezas al ganar: rareza mínima m; si alguien trae 4 de Pirata puede salir otra, y con 6 el jefe da una más */
function eqDrop(t,md,m,boss){const o=[],f=()=>{const it=rollItem(t,md);if(m)minR(it,m);if(gainItem(it))o.push(it)};f();if(Math.random()<eqLootP())f();if(boss&&s.team.some(id=>eqS6(id,'pir')))f();return o}
const eqObt=L=>L.map(it=>obC(`<canvas data-ico="${it.nm}" class="eqoi" style="--rc:${RAR[it.r].c}"></canvas>`,it.nm,RAR[it.r].c)).join('');
const itEff=it=>eq1(eqMV(it));
const effTxt=it=>`${EQK[eqMK(it)]} +${eq1(eqMV(it))}%`;
const eqSub=it=>(it.s||[]).map(q=>`${EQK[q[0]]} +${eq1(q[2])}%`).join(', ');
const upC=it=>Math.round(1.6*(it.l+1)*(it.r+1));
const eqInv=it=>{let v=0;for(let l=0;l<it.l;l++)v+=1.6*(l+1)*(it.r+1);return v};
const scrapVal=it=>Math.round(5*(it.r+1)**2+eqInv(it)*.6);
const itTxt=(it,x='')=>`<b style="color:${RAR[it.r].c}">${it.nm} <small>${RAR[it.r].n}${it.l?' +'+it.l:''}</small>${x}</b>`;
const slTxt=sl=>EQSN[sl];
function gainItem(it){if(s.inv.length>=EQCAP){s.scrap+=scrapVal(it);return null}s.inv.push(it);it.nw=1;eqDirty();return it}
const ownerOf=u=>{for(const id in s.eq)for(const sl in s.eq[id])if(s.eq[id][sl]===u)return id;return null};
const eqIt=(id,sl)=>{const u=s.eq[id]&&s.eq[id][sl];return u?s.inv.find(i=>i.u===u)||null:null};
/* suma de todo lo que trae puesto; se guarda un momento para no recalcular en cada golpe */
let EQTC={},EQTT=0;const eqDirty=()=>{EQTC={}};
function eqSum(L){const o={cnt:{}};for(const it of L){if(!it)continue;const k=eqMK(it);o[k]=(o[k]||0)+eqMV(it);for(const q of it.s||[])o[q[0]]=(o[q[0]]||0)+q[2];const z=EQNM[it.nm].k;o.cnt[z]=(o.cnt[z]||0)+1}
  for(const z in o.cnt)for(const i of[0,1])if(o.cnt[z]>=2+i*2){const [k,v]=EQT[z].b[i];o[k]=(o[k]||0)+v}return o}
function eqTot(id){const n=performance.now();if(n-EQTT>400){EQTC={};EQTT=n}return EQTC[id]||(EQTC[id]=eqSum(EQSL.map(sl=>eqIt(id,sl))))}
const eqS6=(id,z)=>(eqTot(id).cnt[z]||0)>=6;
const wpnB=()=>0,accHp=()=>pkSum('hp');
/* reliquias: siguen igual */
const PK={crit:{n:'Crítico'},cdmg:{n:'Daño crítico'},cd:{n:'Rapidez'},atk:{n:'Ataque extra'},boss:{n:'Daño a jefes'},gold:{n:'Oro'},hp:{n:'Vida extra'},reg:{n:'Curación'}};
