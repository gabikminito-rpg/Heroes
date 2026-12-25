/* ---- La Corona: reglas (sin pantalla) ---- */
/* elemento + clase de cada heroína. Heroína nueva = agregar su par aquí.
   Elementos: F fuego, A agua, P planta, T tormenta, L luz, N noche. Clases: G guardia, E filo, B puño, D tiro, M magia, S apoyo */
const KRT={pip:'TE',nori:'LG',kiko:'FD',yuzu:'AM',tama:'TM',mika:'NS',brasa:'AG',flora:'PS',confeti:'FB',girasol:'PM',curita:'LS',hogaza:'FG',anzuelo:'AD',moka:'NS',clic:'LD',aguja:'NE',chispa:'TB',mariposa:'PE',
 sora:'NM',rin:'FD',malva:'LM',aurelia:'LE',roxy:'FB',lumina:'LS',cronia:'LG',tomo:'TM',vesper:'ND',estela:'NS',faro:'AG',dojo:'PB',disco:'TB',cromo:'TD',arcana:'NE',flecha:'PD',reloja:'TS',paleta:'AM',coral:'AE',circa:'FS',
 thordis:'TB',zenobia:'TM',cipria:'PS',apolonia:'LM',adama:'PG',susanoa:'TE',merengue:'FS',cosmo:'ND',morgana:'NM',nova:'TG',mei:'FE',carmin:'FM',miel:'PM',melodia:'AS',ancla:'AD',chilena:'FB',ola:'AB',tala:'NG',bigotes:'LS',zumbi:'PD',estoque:'LE',
 lienza:'NM',centella:'TB',atena:'LG',lubu:'FE',kagura:'TM',dakota:'FD',solenne:'LS',hiedra:'PM',perla:'FS',aramis:'TE',sakura:'PE',marea:'AB',pixie:'PS',patina:'AM',lupa:'ND',hoplita:'FG',
 mary:'LM',rider:'FE',lana:'AS',brisa:'TD',astra:'NM',garra:'PB',ovillo:'NS',brigid:'LG'};
const KRE={F:{n:'Fuego',c:'#ff7a3d'},A:{n:'Agua',c:'#3fc4e8'},P:{n:'Planta',c:'#6cc24a'},T:{n:'Tormenta',c:'#ffd23f'},L:{n:'Luz',c:'#fff0a8'},N:{n:'Noche',c:'#b48cf0'},
 G:{n:'Guardia',c:'#c9a27a'},E:{n:'Filo',c:'#e6e9ff'},B:{n:'Puño',c:'#ff9a8a'},D:{n:'Tiro',c:'#a8e070'},M:{n:'Magia',c:'#ff9ae0'},S:{n:'Apoyo',c:'#8ff0c0'}};
/* lo que da juntar 2 y 3 distintas del mismo tipo */
const KRB={F:['Sus golpes queman: 4% de la vida de la rival en 3 s','Queman 8% de la vida en 3 s'],A:['Las rivales atacan 15% más lento','Las rivales atacan 27% más lento'],P:['Tu equipo se cura 1.2% por segundo','Tu equipo se cura 2.3% por segundo'],
 T:['Cada 4 golpes sueltan un rayo a 2 rivales','El rayo cae a 4 rivales y pega el doble'],L:['Tu equipo empieza con un escudo de 14% de vida','El escudo es de 26% de vida'],N:['La primera que caiga se levanta con 35% de vida','Se levantan las 2 primeras, con 45% de vida'],
 G:['Las Guardia reciben 22% menos daño','Reciben 36% menos daño'],E:['Las de Filo tienen +20% de golpe crítico','+38% de golpe crítico'],B:['Las de Puño tienen +25% de vida','+38% de vida y se curan con sus golpes'],D:['Las de Tiro atacan 25% más rápido','Atacan 48% más rápido'],M:['Las habilidades de Magia pegan 30% más','Pegan 65% más'],S:['Las de Apoyo cargan su habilidad 30% más rápido','La cargan 65% más rápido']};
/* capitanas: una ventaja según su forma de pelear */
const KRC={burst:['Impulso','Tu equipo empieza con 25 de energía'],heal:['Cuidados','Pierdes 4 de vida menos en cada derrota'],snipe:['Buen ojo','Cada ronda, la tienda trae a una que ya tienes'],freeze:['Escarcha','Las rivales empiezan congeladas 1.2 s'],chain:['Chispa','2 cambios de tienda gratis por ronda'],buff:['Mecenas','+1 moneda cada ronda'],nova:['Ambición','Subir de nivel cuesta 2 monedas menos'],beam:['Fichaje','Empiezas con una heroína de 3 monedas']};
/* tesoro: hay una de cada una por partida */
const KRJ={rubi:['Rubí','Tu equipo tiene +18% de vida'],filo:['Piedra de afilar','Tu equipo pega +18%'],reloj:['Reloj','Tu equipo ataca 18% más rápido'],varita:['Varita','Tus habilidades pegan y curan +35%'],escudo:['Escudo real','Tu equipo empieza con un escudo de 20% de vida'],bolsa:['Bolsa llena','12 monedas ahora mismo'],cofre:['Impuestos','+2 monedas cada ronda'],espejo:['Espejo','Una copia de tu heroína más valiosa de 1 estrella'],trono:['Silla extra','+1 lugar en el tablero'],dado:['Dado','3 cambios de tienda gratis por ronda'],corazon:['Corazón','Recuperas 30 de vida'],colmillo:['Colmillo','Tu equipo se cura con 18% del daño que hace'],cristal:['Cristal','Tu equipo empieza con 35 de energía'],trebol:['Trébol','+18% de golpe crítico'],espinas:['Corona de espinas','Al caer, tus heroínas estallan y lastiman a las de junto'],estandarte:['Estandarte','+1 para el elemento que más tienes'],vela:['Vela','La primera de tu equipo que caiga se levanta con 40% de vida'],tinta:['Tintero','Las rivales pegan 12% menos'],telar:['Telaraña','Las rivales atacan 14% más lento'],libro:['Libro abierto','Cada habilidad da 7 de energía a todo tu equipo'],favorita:['Favorita','Tu heroína más valiosa tiene +60% de vida y ataque'],lupa:['Lupa','Tu tienda sale como si tuvieras 1 nivel más'],medalla:['Medalla','+1 para la clase que más tienes'],cupon:['Cupón','Subir de nivel cuesta 3 monedas menos']};
const KRCO=[0,18,14,10,7,4],KRCOS={R:1,SR:1,SSR:2,UR:3,LR:4,LIM:5};
/* suerte de la tienda por nivel: % de costo 1 a 5 */
const KROD=[0,0,[80,20,0,0,0],[66,28,6,0,0],[48,34,16,2,0],[32,35,26,7,0],[20,28,32,17,3],[12,20,32,27,9],[8,15,27,32,18],[6,12,24,34,24]];
const KRRR=1,KRLV=[0,0,5,7,9,11,13,15],KRMX=8,KRBN=7,KRTR=[3,6,9];
const KRHP=[0,420,525,660,840,1125],KRAT=[0,46,57,71,90,120];
const KRK={G:{hp:1.5,at:.75,as:.62,rg:1,ar:.12},E:{hp:1.08,at:1.15,as:.78,rg:1,ar:0},B:{hp:1.28,at:1,as:.8,rg:1,ar:.05},D:{hp:.74,at:1.08,as:.82,rg:4,ar:0},M:{hp:.84,at:.9,as:.68,rg:3,ar:0},S:{hp:.96,at:.76,as:.7,rg:3,ar:0}};
const KRMN={burst:60,heal:70,snipe:80,freeze:80,chain:65,buff:75,nova:80,beam:75};
const krRng=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const krCo=id=>KRCOS[RD[id].r]||1,krEl=id=>KRT[id][0],krCl=id=>KRT[id][1],krMel=id=>KRK[krCl(id)].rg===1;
const krSh=(a,R)=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
/* elenco de la partida: 31 heroínas parejas en elementos y clases; must = las que no pueden faltar */
function krCast(R,must){const out=[],n={},q=[0,8,8,7,5,3];const add=id=>{out.push(id);n[KRT[id][0]]=(n[KRT[id][0]]||0)+1;n[KRT[id][1]]=(n[KRT[id][1]]||0)+1;q[krCo(id)]--};
  for(const id of must||[])if(!out.includes(id)&&KRT[id])add(id);
  for(let c=1;c<=5;c++){let L=krSh(ROSTER.filter(r=>KRT[r.id]&&ART[r.id]&&krCo(r.id)===c&&!out.includes(r.id)).map(r=>r.id),R);while(q[c]>0&&L.length){let b=L[0],bv=1e9;for(const id of L){const v=(n[KRT[id][0]]||0)+(n[KRT[id][1]]||0);if(v<bv){bv=v;b=id}}add(b);L=L.filter(x=>x!==b)}}
  return out}
/* partida nueva: caps = 7 capitanas rivales, q = qué tan bien juegan (0 a 1) */
function krNew(cap,caps,q,seed){const R=krRng(seed),m={v:1,sd:seed,r:0,ph:'prep',ros:krCast(R,[cap]),pool:{},pl:[],jl:[],out:0,n:0};
  for(const id of m.ros)m.pool[id]=KRCO[krCo(id)];
  [cap,...caps].forEach((id,i)=>{m.pl.push({i,cap:id,me:i===0?1:0,hp:100,c:6,lv:2,lc:KRLV[2],un:[],shop:[],lk:0,ws:0,ls:0,jy:[],fr:0,q:i===0?0:Math.max(.05,Math.min(1,q[i-1])),pl:0,op:-1,em:'',st:i?Math.floor(R()*3):0})});
  for(const p of m.pl){if(RD[p.cap].type==='beam'){const L=m.ros.filter(x=>krCo(x)===3);const id=L[Math.floor(Math.random()*L.length)];krTake(m,id);krPut(p,id)}if(RD[p.cap].type==='nova')p.lc=Math.max(1,p.lc-2)}
  krRound(m);return m}
const krAlive=m=>m.pl.filter(p=>!p.pl),krMe=m=>m.pl[0];
const krTake=(m,id)=>{if(m.pool[id]>0){m.pool[id]--;return true}return false},krBack=(m,id,n)=>{if(m.pool[id]!=null)m.pool[id]+=n};
const krN=u=>u.s===1?1:u.s===2?3:9;
const krBoard=p=>p.un.filter(u=>u.p<100),krBench=p=>p.un.filter(u=>u.p>=100),krSlots=p=>p.lv+(p.jy.includes('trono')?1:0);
const krHas=(p,id)=>p.un.filter(u=>u.i===id&&u.s===1).length;
const krFree=p=>{for(let k=0;k<KRBN;k++)if(!p.un.some(u=>u.p===100+k))return 100+k;return-1};
const krFreeB=(p,L)=>{for(const k of L)if(!p.un.some(u=>u.p===k))return k;return-1};
/* pone una heroína en la banca y junta de 3 en 3. Regresa las que subieron de estrella */
function krPut(p,id,s){s=s||1;const up=[],k=krFree(p),same=()=>p.un.filter(u=>u.i===id&&u.s===s);if(k<0&&same().length<2)return null;p.un.push({i:id,s,p:k<0?199:k});
  while(same().length>=3&&s<3){const L=same().sort((a,b)=>a.p-b.p),a=L[0];p.un=p.un.filter(u=>u!==L[1]&&u!==L[2]);a.s=++s;up.push(a)}return up}
const krCan=(p,k)=>{const id=p.shop[k];return!!id&&p.c>=krCo(id)&&(krFree(p)>=0||krHas(p,id)>=2)};
function krBuy(m,p,k){if(!krCan(p,k))return null;const id=p.shop[k],up=krPut(p,id);if(!up)return null;p.c-=krCo(id);p.shop[k]=null;return{id,up}}
const krVal=u=>krCo(u.i)*krN(u);
function krSell(m,p,u){p.un=p.un.filter(x=>x!==u);p.c+=krVal(u);krBack(m,u.i,krN(u));return krVal(u)}
function krRoll1(m,lv,R){const O=KROD[Math.min(9,lv)];let x=R()*100,c=1;for(let i=0;i<5;i++){x-=O[i];if(x<0){c=i+1;break}}
  for(const cc of[c,c-1,c+1,c-2,c+2]){if(cc<1||cc>5)continue;const L=m.ros.filter(id=>krCo(id)===cc&&m.pool[id]>0);let t=L.reduce((a,id)=>a+m.pool[id],0);if(!t)continue;let y=R()*t;for(const id of L){y-=m.pool[id];if(y<0)return id}}return null}
function krShop(m,p,ojo){for(const id of p.shop)if(id)krBack(m,id,1);p.shop=[];for(let k=0;k<5;k++){let id=null;if(k===0&&ojo&&p.un.length){const L=p.un.filter(u=>u.s<3&&m.pool[u.i]>0);if(L.length){const a=L[Math.floor(Math.random()*L.length)],b=L[Math.floor(Math.random()*L.length)];id=(krHas(p,b.i)>krHas(p,a.i)?b:a).i}}if(!id)id=krRoll1(m,p.lv+(p.jy.includes('lupa')?1:0),Math.random);if(id)krTake(m,id);p.shop.push(id)}p.shop.sort(()=>Math.random()-.5)}
function krReroll(m,p){if(p.fr>0)p.fr--;else if(p.c>=KRRR)p.c-=KRRR;else return false;krShop(m,p);return true}
function krUp(p){if(p.lv>=KRMX||p.c<p.lc)return false;p.c-=p.lc;p.lv++;p.lc=Math.max(1,(KRLV[p.lv]||99)-(RD[p.cap].type==='nova'?2:0)-(p.jy.includes('cupon')?3:0));return true}
const krInt=c=>Math.min(3,Math.floor(c/10)),krRach=p=>{const w=Math.max(p.ws,p.ls);return w>=5?3:w>=3?2:w>=2?1:0};
const krInc=p=>5+krInt(p.c)+krRach(p)+(RD[p.cap].type==='buff'?1:0)+(p.jy.includes('cofre')?2:0);
/* empieza una ronda: dinero, tienda, parejas y, a veces, el tesoro */
function krRound(m){m.r++;m.ph='prep';for(const p of krAlive(m)){if(m.r>1){p.c+=krInc(p);if(p.lc>1&&p.lv<KRMX)p.lc=Math.max(1,p.lc-2)}p.fr=(RD[p.cap].type==='chain'?2:0)+(p.jy.includes('dado')?3:0);
    if(!p.lk)krShop(m,p,RD[p.cap].type==='snipe');p.lk=0}
  krPair(m);if(KRTR.includes(m.r))krTes(m)}
/* quién contra quién: nadie repite rival si se puede; si son nones, alguien pelea contra el clon oscuro de otra */
function krPair(m){const L=krSh(krAlive(m).map(p=>p.i),Math.random);m.pr=[];let bs=null,bv=1e9;for(let t=0;t<12;t++){const A=krSh(L.slice(),Math.random);let v=0;for(let i=0;i+1<A.length;i+=2)if(m.pl[A[i]].op===A[i+1])v++;if(v<bv){bv=v;bs=A;if(!v)break}}
  const A=bs;for(let i=0;i<A.length;i+=2){if(i+1<A.length)m.pr.push([A[i],A[i+1],0]);else{const O=A.filter(x=>x!==A[i]);m.pr.push([A[i],O[Math.floor(Math.random()*O.length)],1])}}}
const krFoe=(m,i)=>{for(const[a,b,g]of m.pr){if(a===i)return{o:b,g};if(b===i&&!g)return{o:a,g:0}}return null};
/* orden de vida: la primera trae la corona */
const krOrd=m=>m.pl.slice().sort((a,b)=>(a.pl||0)-(b.pl||0)||(a.pl?0:b.hp-a.hp)||a.i-b.i);
const krLead=m=>{const L=krAlive(m);return(L.length?L:m.pl).reduce((a,b)=>b.hp>a.hp?b:a)};
/* sinergias de un equipo: cuántas distintas de cada tipo */
function krTr(p,L){L=L||krBoard(p);const n={},seen=new Set();for(const u of L){if(seen.has(u.i))continue;seen.add(u.i);for(const k of KRT[u.i])n[k]=(n[k]||0)+1}if(p&&p.em&&L.length)for(const k of p.em)n[k]=(n[k]||0)+1;return n}
const krLvT=n=>n>=3?2:n>=2?1:0;
/* ---- tesoro: 8 joyas; escoge primero quien trae la corona y luego de la última a la segunda ---- */
function krTes(m){const A=krAlive(m),L=Object.keys(KRJ).filter(k=>!A.some(p=>p.jy.includes(k))&&(k!=='trono'||m.r>8)),n=A.length,J=krSh(L,Math.random).slice(0,Math.max(4,n));const ld=krLead(m),or=[ld.i,...A.filter(p=>p!==ld).sort((a,b)=>a.hp-b.hp).map(p=>p.i)];m.ph='tes';m.tz={j:J,o:or,k:0,by:{}}}
function krJoya(m,p,k){m.jl.push(k);p.jy.push(k);if(m.tz)m.tz.by[k]=p.i;if(k==='bolsa')p.c+=12;if(k==='cupon')p.lc=Math.max(1,p.lc-3);if(k==='corazon')p.hp=Math.min(100,p.hp+30);if(k==='dado')p.fr+=3;
  if(k==='estandarte'||k==='medalla'){const n=krTr(null,krBoard(p).length?krBoard(p):p.un),E=(k==='medalla'?'GEBDMS':'FAPTLN').split('').sort((a,b)=>(n[b]||0)-(n[a]||0));p.em+=E[0]}
  if(k==='espejo'){const L=p.un.filter(u=>u.s===1).sort((a,b)=>krCo(b.i)-krCo(a.i));if(L.length){const u=L.find(u=>krHas(p,u.i)>=2&&krCo(u.i)>=2)||L[0];if(krFree(p)<0&&krHas(p,u.i)<2)p.c+=krCo(u.i);else return{up:krPut(p,u.i),id:u.i}}else p.c+=3}return null}
/* cuál quiere cada rival */
function krJoyaAI(m,p){const J=m.tz.j.filter(k=>!(k in m.tz.by)),v={rubi:8,filo:8,reloj:7.5,varita:6.5,escudo:7,bolsa:m.r<6?8:6,cofre:m.r<4?8.5:m.r<7?6:3,espejo:6,trono:9,dado:6,vela:6.5,tinta:6.5,telar:6.5,libro:6,favorita:7.5,lupa:6,cupon:m.r<6?7.5:4,corazon:p.hp<45?10:3,colmillo:6.5,cristal:6,trebol:6,espinas:5,estandarte:6.5,medalla:6.5};return J.sort((a,b)=>(v[b]+Math.random()*3*(1.4-p.q))-(v[a]+Math.random()*3*(1.4-p.q)))[0]}
/* ---- rivales: compran, suben y acomodan solas ---- */
const krPw=u=>(KRHP[krCo(u.i)]/100+KRAT[krCo(u.i)]/8)*[0,1,1.85,3.4][u.s];
function krTeamV(p,L){const n=krTr(p,L);let v=0;for(const u of L)v+=krPw(u);let b=0;for(const k in n)b+=[0,.09,.21][krLvT(n[k])]*(p.q*.8+.2);let fr=L.filter(u=>krMel(u.i)).length;if(L.length>2&&(fr<1||fr===L.length))v*=.85;return v*(1+b)}
function krPick(p){const N=krSlots(p),L=p.un.slice(),T=[];while(T.length<N&&L.length){let b=0,bv=-1;for(let i=0;i<L.length;i++){const u=L[i],dup=T.some(t=>t.i===u.i)?.8:1,v=krTeamV(p,[...T,u])*dup*(1+(Math.random()-.5)*.25*(1-p.q));if(v>bv){bv=v;b=i}}T.push(L.splice(b,1)[0])}return T}
function krPlace(p){const T=krPick(p),R=p.un.filter(u=>!T.includes(u));T.forEach(u=>u.p=-1);const fr=[2,3,1,4,0,5,8,9,7,10,6,11],bk=[14,15,13,16,12,17,8,9,7,10,6,11,2,3,1,4,0,5],bd=[12,17,13,16,14,15,8,9,7,10,6,11,2,3,1,4,0,5];
  for(const u of T.filter(u=>krMel(u.i)).sort((a,b)=>krPw(b)*KRK[krCl(b.i)].hp-krPw(a)*KRK[krCl(a.i)].hp))u.p=krFreeB(p,p.q<.25&&Math.random()<.35?krSh(bk.slice(),Math.random):fr.concat(bk));
  for(const u of T.filter(u=>!krMel(u.i)))u.p=krFreeB(p,p.q<.25&&Math.random()<.35?fr:krCl(u.i)==='D'?bd:bk);
  R.forEach((u,k)=>u.p=100+k)}
const krTot=(p,id)=>p.un.reduce((a,u)=>a+(u.i===id?krN(u):0),0);
function krAI(m,p){const q=p.q,capE=krEl(p.cap),capC=krCl(p.cap),st=p.st||0;let g=0;
  const want=id=>{const n=krTr(p,p.un),h=krHas(p,id),tt=krTot(p,id),c=krCo(id);if(tt>=9)return -9;let v=c*1.1+h*4.2+(tt>=3?1.2+tt*(st===1?.75:.35)*q:tt?1.2:0);for(const k of KRT[id])v+=q*(n[k]===1?1.9:n[k]===2?2.1:n[k]?.3:0);if(krEl(id)===capE||krCl(id)===capC)v+=.8;if(p.cap===id)v+=2;const w=krBoard(p).length<krSlots(p)?3:0;return v+w+(Math.random()-.5)*(1-q)*7};
  const buy=()=>{for(let t=0;t<10;t++){if(q<.3&&Math.random()<.18-q*.4)break;let b=-1,bv=4.2+q*.5;for(let k=0;k<5;k++)if(krCan(p,k)){const v=want(p.shop[k]);if(v>bv){bv=v;b=k}}if(b<0){if(krFree(p)<0){const L=krBench(p).filter(u=>u.s===1&&krHas(p,u.i)<2).sort((a,b)=>krCo(a.i)-krCo(b.i));let sw=0;for(let k=0;k<5;k++){const id=p.shop[k];if(id&&L.length&&p.c+krCo(L[0].i)>=krCo(id)&&want(id)>krCo(L[0].i)*1.1+3.4){krSell(m,p,L[0]);sw=1;break}}if(sw)continue}break}krBuy(m,p,b)}};
  const goal=Math.min(KRMX,Math.floor(2+(m.r-(q<.3?2.5:q<.5?1:0)+(st===2?1:st===1?-1.2:0))*.52));buy();krPlaceQ(p);
  while(g++<(st===1?26:16)){const low=p.hp<35,keep=low||m.r>=11||(st===1&&m.r>4)?0:q>.55?(m.r<4?4:m.r<9?10:5):q>.3?4:2;
    if(p.lv<goal&&p.c>=p.lc&&p.un.length>=krSlots(p)){krUp(p);buy();continue}
    if(p.lv<KRMX&&p.c-p.lc>=keep+(st===2?2:6)&&p.un.length>krSlots(p)&&q>.3&&!(st===1&&m.r<9)){krUp(p);buy();continue}
    if((p.fr>0||p.c-KRRR>=keep+(st===1?0:2))&&Math.random()<.3+q*.75){if(!krReroll(m,p))break;buy();continue}break}
  /* lo que ya no sirve se vende para no llenar la banca */
  krPlace(p);const B=krBench(p);if(B.length>5)for(const u of B.sort((a,b)=>krPw(a)-krPw(b)).slice(0,B.length-5))if(u.s===1&&krHas(p,u.i)<2)krSell(m,p,u);krBench(p).forEach((u,k)=>u.p=100+k)}
function krPlaceQ(p){krPlace(p)}
/* ---- pelea en tablero de 6x6 ---- */
function krFight(P,Q,seed,vis){const R=krRng(seed),B={u:[],t:0,R,vis:vis?1:0,ev:[],end:0,w:-1,S:[krSide(P),krSide(Q)],late:[],rv:[0,0],dmg:{}};
  [P,Q].forEach((p,sd)=>{const S=B.S[sd],fv=S.j.includes('favorita')?krBoard(p).reduce((a,b)=>krVal(b)>krVal(a)?b:a,{i:p.cap,s:0}):null;for(const u of krBoard(p)){const row=Math.floor(u.p/6),col=u.p%6;{const e=krUnit(B,u,sd,sd?5-col:col,sd?2-row:3+row,S);if(u===fv){e.max=e.hp*=1.6;e.at*=1.6;e.fv=1}}}});
  for(const e of B.u){const S=B.S[e.sd],O=B.S[1-e.sd];e.mm=S.en;let sh=0;if(S.t.L)sh+=S.t.L===2?.26:.14;if(S.j.includes('escudo'))sh+=.2;e.sh=e.max*sh;if(O.frz)e.frz=1.2;if(O.j.includes('tinta'))e.at*=.88;if(O.j.includes('telar'))e.as*=.86;if(e.cl==='S')e.mr=1+(S.t.S===2?.65:S.t.S?.3:0);e.as*=1-(O.t.A===2?.27:O.t.A?.15:0)}
  return B}
function krSide(p){const n=krTr(p),t={};for(const k in n)t[k]=krLvT(n[k]);const ty=RD[p.cap].type;return{n,t,j:p.jy,en:(ty==='burst'?25:0)+(p.jy.includes('cristal')?35:0),frz:ty==='freeze',i:p.i}}
function krUnit(B,u,sd,x,y,S){const id=u.i,c=krCo(id),cl=krCl(id),K=KRK[cl],J=k=>S.j.includes(k),hm=[0,1,1.8,3.3][u.s],am=[0,1,1.7,2.9][u.s];let hp=KRHP[c]*K.hp*hm*(J('rubi')?1.18:1),as=K.as*(J('reloj')?1.18:1);if(cl==='B'&&S.t.B)hp*=S.t.B===2?1.38:1.25;if(cl==='D'&&S.t.D)as*=S.t.D===2?1.48:1.25;
  const e={i:id,s:u.s,sd,cx:x,cy:y,x,y,fx:x,fy:y,mt:0,hp,max:hp,at:KRAT[c]*K.at*am*(J('filo')?1.18:1),as,rg:K.rg,ar:Math.min(.7,K.ar+(cl==='G'&&S.t.G?(S.t.G===2?.36:.22):0)),cr:.12+(J('trebol')?.18:0)+(cl==='E'&&S.t.E?(S.t.E===2?.38:.2):0),el:krEl(id),cl,ty:RD[id].type,mm:0,mx:KRMN[RD[id].type]||70,mr:1,cd:.25+B.R()*.4,sh:0,frz:0,brn:0,brs:null,fast:0,n:0,tg:null,dead:0,an:'',at0:0,ls:(J('colmillo')?.18:0)+(cl==='B'&&S.t.B===2?.12:0),sp:(1+(J('varita')?.35:0))*(cl==='M'&&S.t.M?(S.t.M===2?1.65:1.3):1),k:B.u.length,face:sd?-1:1};B.u.push(e);return e}
const krD=(a,b)=>Math.max(Math.abs(a.cx-b.cx),Math.abs(a.cy-b.cy)),krFs=(B,e)=>B.u.filter(o=>o.sd!==e.sd&&!o.dead),krAs=(B,e)=>B.u.filter(o=>o.sd===e.sd&&!o.dead);
const KRFIN=16;/* desde aquí el daño sube cada segundo para que nadie se eternice */
function krHurt(B,e,o,d,k){/* e pega a o. k: ''=golpe, 's'=habilidad, 'q'=quemadura, 'r'=rayo */if(o.dead||B.end)return 0;let cr=0;if(k===''||k==='s'){if(e&&B.R()<e.cr){d*=1.6;cr=1}}d*=1-(k==='q'?0:o.ar);if(B.t>KRFIN)d*=1+(B.t-KRFIN)*.22;const d0=d;
  if(o.sh>0){const q=Math.min(o.sh,d);o.sh-=q;d-=q}o.hp-=d;if(e){B.dmg[e.k]=(B.dmg[e.k]||0)+d0;if(e.ls&&!e.dead)krCura(B,e,d0*e.ls,1)}
  if(!o.dead)o.mm=Math.min(o.mx,o.mm+Math.min(12,d0/o.max*55)*o.mr);if(B.vis)B.ev.push({t:'hit',o,d:d0,cr,k,e});
  if(o.hp<=0)krDie(B,o,e);return d0}
function krCura(B,o,v,mudo){if(o.dead)return;if(B.t>KRFIN)v*=.4;const a=Math.min(v,o.max-o.hp);o.hp+=a;if(B.vis&&!mudo)B.ev.push({t:'heal',o,d:v})}
function krDie(B,o,e){const S=B.S[o.sd],N=S.t.N,n1=N===2?2:N?1:0;if(!o.rz&&B.rv[o.sd]<n1+(S.j.includes('vela')?1:0)){const nv=B.rv[o.sd]<n1;B.rv[o.sd]++;o.rz=1;o.hp=o.max*(nv?(N===2?.45:.35):.4);o.frz=0;o.brn=0;if(B.vis)B.ev.push({t:'rev',o});return}
  o.dead=1;o.hp=0;if(B.vis)B.ev.push({t:'die',o,e});if(S.j.includes('espinas')){if(B.vis)B.ev.push({t:'boom',o});for(const f of krFs(B,o))if(krD(o,f)<=1)B.late.push([.12,()=>krHurt(B,null,f,o.max*.16,'r')])}}
/* paso más corto hacia alguien a su alcance */
function krStep(B,e){const occ=new Set();for(const o of B.u)if(!o.dead&&o!==e)occ.add(o.cx+o.cy*6);const F=krFs(B,e),s0=e.cx+e.cy*6,pv={[s0]:-1},q=[s0];let end=-1;
  for(let h=0;h<q.length;h++){const c=q[h],x=c%6,y=Math.floor(c/6);if(c!==s0&&F.some(o=>Math.max(Math.abs(o.cx-x),Math.abs(o.cy-y))<=e.rg)){end=c;break}
    const dy=e.sd?1:-1;for(const[a,b]of[[0,dy],[1,dy],[-1,dy],[1,0],[-1,0],[0,-dy],[1,-dy],[-1,-dy]]){const X=x+a,Y=y+b,k=X+Y*6;if(X<0||X>5||Y<0||Y>5||k in pv||occ.has(k))continue;pv[k]=c;q.push(k)}}
  if(end<0){/* rodeada: se acerca lo que pueda */let bd=1e9;for(const k of q){if(k===s0)continue;const x=k%6,y=Math.floor(k/6);for(const o of F){const d=Math.max(Math.abs(o.cx-x),Math.abs(o.cy-y));if(d<bd){bd=d;end=k}}}if(end<0||bd>=Math.min(...F.map(o=>krD(e,o))))return false}
  let c=end;while(pv[c]!==s0)c=pv[c];e.fx=e.cx;e.fy=e.cy;e.cx=c%6;e.cy=Math.floor(c/6);e.mt=.26;e.m0=.26;return true}
const KRSK={burst:[3,1.12],heal:[0,3.6],snipe:[1,4.4],freeze:[1,1.5],chain:[4,1.75],buff:[0,0],nova:[1,2.1],beam:[1,2.5]};
/* habilidad según su forma de pelear; regresa cuánto tarda */
function krCast2(B,e){const ty=e.ty,F=krFs(B,e),P=e.at*e.sp*KRSK[ty][1],L=(t,f)=>B.late.push([t,()=>{if(!B.end)f()}]),ev=(o)=>{if(B.vis)B.ev.push(Object.assign({t:'sk',e,ty},o))};let g=e.tg&&!e.tg.dead?e.tg:F[0];if(!g)return 0;
  if(ty==='burst'){ev({o:g});for(let i=0;i<3;i++)L(.2+i*.16,()=>{const o=!g.dead?g:krFs(B,e)[0];if(o){krHurt(B,e,o,P,'s');for(const f of krFs(B,e))if(f!==o&&krD(f,o)<=1&&B.R()<.5)krHurt(B,e,f,P*.4,'s')}});return .8}
  if(ty==='heal'){const A=krAs(B,e).sort((a,b)=>a.hp/a.max-b.hp/b.max).slice(0,e.s>=2?3:2);ev({L:A});L(.35,()=>A.forEach(o=>{krCura(B,o,P)}));return .7}
  if(ty==='snipe'){const o=F.reduce((a,b)=>krD(e,b)>krD(e,a)||krD(e,b)===krD(e,a)&&b.hp<a.hp?b:a);ev({o});L(.5,()=>krHurt(B,e,o.dead?krFs(B,e)[0]||o:o,P,'s'));return .9}
  if(ty==='freeze'){const A=F.filter(f=>krD(f,g)<=1);ev({o:g,L:A});L(.35,()=>A.forEach(o=>{if(o.dead)return;krHurt(B,e,o,P,'s');o.frz=Math.max(o.frz,1.5+.2*e.s)}));return .7}
  if(ty==='chain'){const A=[g];while(A.length<4+(e.s>1?1:0)){const l=A[A.length-1],n=F.filter(f=>!A.includes(f)).sort((a,b)=>krD(l,a)-krD(l,b))[0];if(!n)break;A.push(n)}ev({L:A});A.forEach((o,i)=>L(.22+i*.09,()=>krHurt(B,e,o,P*(1-i*.08),'s')));return .7}
  if(ty==='buff'){const A=krAs(B,e);ev({L:A});L(.3,()=>A.forEach(o=>{o.fast=Math.max(o.fast,4.5);o.sh+=e.at*e.sp*1.7}));return .6}
  if(ty==='nova'){const A=F.filter(f=>krD(f,g)<=1);ev({o:g,L:A});L(.45,()=>krFs(B,e).filter(f=>krD(f,g)<=1).forEach(o=>krHurt(B,e,o,P,'s')));return .8}
  if(ty==='beam'){const dx=g.cx-e.cx,dy=g.cy-e.cy,n=Math.hypot(dx,dy)||1,ux=dx/n,uy=dy/n,A=F.filter(f=>{const a=f.cx-e.cx,b=f.cy-e.cy,al=a*ux+b*uy;return al>0&&Math.abs(a*uy-b*ux)<=.72});ev({o:g,ux,uy,L:A});L(.4,()=>A.forEach(o=>krHurt(B,e,o,P,'s')));return .9}
  return .5}
function krTick(B,dt){if(B.end)return;B.t+=dt;
  if(B.late.length){const now=[];B.late=B.late.filter(q=>{q[0]-=dt;if(q[0]<=0){now.push(q[1]);return false}return true});for(const f of now)f()}
  for(const S of[0,1]){const P=B.S[S].t.P;if(P)for(const e of B.u)if(e.sd===S&&!e.dead)e.hp=Math.min(e.max,e.hp+e.max*(P===2?.023:.012)*dt*(B.t>KRFIN?.3:1))}
  for(const e of B.u){if(e.dead)continue;
    if(e.brn>0){e.brn-=dt;e.bq=(e.bq||0)+dt;if(e.bq>=.5){e.bq-=.5;krHurt(B,e.brs,e,e.max*e.brp/6,'q');if(e.dead)continue}}
    if(e.mt>0){e.mt=Math.max(0,e.mt-dt);const u=1-e.mt/e.m0;e.x=e.fx+(e.cx-e.fx)*u;e.y=e.fy+(e.cy-e.fy)*u}else{e.x=e.cx;e.y=e.cy}
    if(e.an){e.at0+=dt}if(e.frz>0){e.frz-=dt;continue}if(e.fast>0)e.fast-=dt;if(e.bz>0){e.bz-=dt;continue}
    e.cd-=dt*(e.fast>0?1.35:1);if(e.mt>0)continue;
    if(!e.tg||e.tg.dead||krD(e,e.tg)>e.rg){const F=krFs(B,e);if(!F.length)continue;let b=null,bd=1e9;for(const o of F){const d=krD(e,o)+(Math.abs(e.cx-o.cx)+Math.abs(e.cy-o.cy))*.01;if(d<bd){bd=d;b=o}}e.tg=b}
    if(krD(e,e.tg)>e.rg){krStep(B,e);continue}
    e.face=e.tg.cx===e.cx?e.face:e.tg.cx>e.cx?1:-1;
    if(e.mm>=e.mx){e.mm=0;if(B.S[e.sd].j.includes('libro'))for(const o of krAs(B,e))if(o!==e)o.mm=Math.min(o.mx,o.mm+7);e.an='s';e.at0=0;e.bz=krCast2(B,e);continue}
    if(e.cd<=0){e.cd=1/e.as;e.an='a';e.at0=0;e.n++;const o=e.tg,rg=e.rg>1,T=rg?.16+krD(e,o)*.05:.14;if(B.vis)B.ev.push({t:'atk',e,o,T,rg});
      B.late.push([T,()=>{if(B.end||o.dead)return;const S=B.S[e.sd].t;krHurt(B,e,o,e.at,'');if(S.F&&!o.dead&&e.el==='F'){o.brn=3;o.brp=S.F===2?.08:.04;o.brs=e;o.bq=o.bq||0}
        if(S.T&&e.el==='T'&&e.n%4===0){const L=krFs(B,e).sort((a,b)=>krD(o,a)-krD(o,b)).slice(0,S.T===2?4:2);if(B.vis)B.ev.push({t:'ray',L,o});L.forEach(f=>krHurt(B,e,f,e.at*(S.T===2?1.5:.75),'r'))}}]);
      e.mm=Math.min(e.mx,e.mm+10*e.mr)}}
  const a=B.u.some(e=>e.sd===0&&!e.dead),b=B.u.some(e=>e.sd===1&&!e.dead);if(!a||!b||B.t>45){B.end=1;B.w=a&&!b?0:b&&!a?1:-1;if(B.vis)B.ev.push({t:'end',w:B.w})}}
function krSim(P,Q,seed){const B=krFight(P,Q,seed,0);if(!krBoard(P).length||!krBoard(Q).length){B.end=1;B.w=krBoard(P).length?0:krBoard(Q).length?1:-1}let n=0;while(!B.end&&n++<1500)krTick(B,1/30);return B}
/* cuánta vida cuesta perder: sube con la ronda y con las que quedaron de pie */
const krLoss=(m,B,sd,p)=>{const L=B.u.filter(u=>u.sd!==sd&&!u.dead);return Math.max(1,Math.round(5+m.r*1.75+L.reduce((a,u)=>a+1.1+u.s*.7+krCo(u.i)*.25,0)-(RD[p.cap].type==='heal'?4:0)))};
/* aplica el resultado de una pelea; g = la segunda es un clon y no pierde vida */
function krApply(m,a,b,g,B){const A=m.pl[a],C=m.pl[b],w=(p,x,o)=>{if(x>0){p.ws++;p.ls=0;p.vw=(p.vw||0)+1}else if(x<0){p.ls++;p.ws=0}else{p.ws=0;p.ls=0}p.op=o};
  A.ld=0;if(!g)C.ld=0;if(B.w===0){w(A,1,b);if(!g){C.ld=krLoss(m,B,1,C);w(C,-1,a)}}else if(B.w===1){A.ld=krLoss(m,B,0,A);w(A,-1,b);if(!g)w(C,1,a)}else{const d=Math.round(2+m.r*.6);A.ld=d;w(A,0,b);if(!g){C.ld=d;w(C,0,a)}}}
/* cierra la ronda: baja vida y saca a las que cayeron. Regresa las que salieron */
function krClose(m){const out=[];for(const p of krAlive(m)){p.h0=p.hp;p.hp-=p.ld||0;p.ld1=p.ld||0;p.ld=0}
  const D=krAlive(m).filter(p=>p.hp<=0).sort((a,b)=>a.hp-b.hp||b.i-a.i);let n=krAlive(m).length;for(const p of D){if(n===1)break;p.pl=n--;p.hp=0;out.push(p);for(const u of p.un)krBack(m,u.i,krN(u));for(const id of p.shop)if(id)krBack(m,id,1);p.shop=[]}
  const L=krAlive(m);if(L.length===1){L[0].hp=Math.max(1,L[0].hp);L[0].pl=1;m.ph='fin'}return out}
