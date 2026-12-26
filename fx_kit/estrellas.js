/* ===== ESTRELLAS Y LIBROS (fx_kit/estrellas.js, se mete con fx_kit/estrellas_pon.py) =====
   own[id].e = estrellas · own[id].p = repetidas guardadas para la siguiente · own[id].h = [basico, habilidad, ultimate] (1 a 10) · s.lib = Libros de habilidad
   own[id].c (0 a 10) se queda como la fuerza interna que ya usan ataque, vida, critico, rapidez y nivel maximo: ahora sale de las estrellas. */
/* CPN y FRN solo sirven para pasar las partidas viejas */
const CPN={LIM:[1,2,2,3,3,4,4,5,5,6],LR:[1,2,2,3,3,4,4,5,5,6],UR:[1,1,2,2,2,3,3,3,4,4],SSR:[1,1,1,2,2,2,2,3,3,3],SR:[1,1,1,1,2,2,2,2,2,2],R:[1,1,1,1,1,1,1,1,1,1]},FRN={UR:20,LR:30,LIM:40},FRG=10;
const ESSG={LIM:80,LR:40,UR:15,SSR:5,SR:2,R:1},ESSC={LIM:300,LR:150,UR:60,SSR:40,SR:15,R:5},EBW=5;/* esencia que da una repetida de sobra, lo que cuesta comprar una y compras por semana */
const cpR=id=>RD[id]&&CPN[RD[id].r]?RD[id].r:'R',cpC=id=>(s.own[id]&&s.own[id].c)||0;
const lvCap=id=>ENE.lv.cap+Math.min(10,cpC(id)),skB=id=>cpC(id)>=3?1.25:1,cdB=id=>(cpC(id)>=5?.85:1)/(1+3*pkSum('cd',id)),cpSpd=id=>1+.03*cpC(id);
const navK=t=>t==='m_tower'?'modes':['m_quest','m_week','m_story','m_ach'].includes(t)?'m_quest':t.startsWith('m_')?'menu':t;
const ESR={
 ini:{R:1,SR:1,SSR:2,UR:3,LR:3,LIM:3},top:{R:5,SR:5,SSR:5,UR:6,LR:6,LIM:6},
 /* repetidas para cada estrella */
 pide:{R:[2,2,3,3],SR:[2,3,5,6],SSR:[3,6,10],UR:[3,7,14],LR:[3,8,16],LIM:[3,9,18]},
 /* fuerza interna en cada estrella: las R, SR y SSR topan mas abajo que antes */
 c:{R:[0,2,3,5,6],SR:[0,2,4,5,7],SSR:[0,3,5,8],UR:[0,3,6,10],LR:[0,3,6,10],LIM:[0,3,6,10]},
 hab:{1:4,2:5,3:6,4:7,5:8,6:10},/* nivel maximo de habilidades por estrella */
 lib:[2,3,5,8,12,18,26,36,50],/* libros del nivel 1 al 2, 2 al 3... */ libK:{R:.6,SR:.7,SSR:.8,UR:1,LR:1.2,LIM:1.4},
 dano:.05,/* mas dano o curacion por nivel */ acierto:.01};
const esR=id=>cpR(id),esIni=id=>ESR.ini[esR(id)],esTop=id=>ESR.top[esR(id)],esDe=id=>(s.own[id]&&s.own[id].e)||esIni(id);
const esPide=id=>{const e=esDe(id);return e>=esTop(id)?0:ESR.pide[esR(id)][e-esIni(id)]};
const esFalta=id=>{/* repetidas que aun le sirven */const o=s.own[id];return ESR.pide[esR(id)].slice(esDe(id)-esIni(id)).reduce((a,b)=>a+b,0)-(o?o.p:0)};
const esPuede=id=>{const n=esPide(id);return !!s.own[id]&&n>0&&s.own[id].p>=n};
const esC=id=>Math.max(ESR.c[esR(id)][esDe(id)-esIni(id)],(s.own[id]&&s.own[id].c0)||0);/* c0: lo que ya tenia de antes, para que nadie pierda fuerza */
function esSube(id){if(!esPuede(id))return false;const o=s.own[id];o.p-=esPide(id);o.e=esDe(id)+1;o.c=esC(id);return true}
function esRepe(id){const o=s.own[id];if(esFalta(id)<=0){const e=ESSG[esR(id)];s.ess+=e;return{t:'Esencia +'+e,e}}o.p++;return{t:'Repetida +1'}}
const haNv=(id,i)=>((s.own[id]&&s.own[id].h)||[1,1,1])[i],haTop=id=>ESR.hab[esDe(id)];
const haPide=(id,i)=>{const n=haNv(id,i);return n>=10?0:Math.ceil(ESR.lib[n-1]*ESR.libK[esR(id)]*(i===0?.7:i===2?1.3:1))};
const haPuede=(id,i)=>haNv(id,i)<haTop(id)&&(s.lib||0)>=haPide(id,i);
function haSube(id,i){if(!haPuede(id,i))return false;s.lib-=haPide(id,i);const o=s.own[id];o.h=(o.h||[1,1,1]).slice();o.h[i]++;return true}
/* ---- lo que da cada nivel ---- */
const SKEF={},ESH={mio:()=>false,dur:()=>false,n:()=>0};/* lo llena estados.js: quien pone efectos, a quien le duran mas y cuantos trae el enemigo */
const haTipo=(id,i)=>{const q=nsk(id),r=RD[id];if(id==='claude'||i===0)return'd';if(i===1){if(q)return q.t==='heal'?'h':q.t==='shield'?'e':q.t==='rally'?'r':'d';return r.type==='heal'&&!q?'h':'d'}return r.type==='heal'?'h':r.type==='buff'?'b':'d'};
const tbSc0=id=>nsk(id)?nsk(id).c:RD[id].cd/2>=12?3:2;
/* premios de algunos niveles: [nivel, clave] */
function haHit(id,i){const k=haTipo(id,i),d=k==='d';if(id==='claude')return i===0?[[5,'cr10'],[10,'fu10']]:i===1?[[4,'cr5'],[7,'fu10'],[10,'fu10']]:[[5,'cr10'],[10,'fu10']];
  if(i===0)return[[5,'cr10'],[10,HU(id)?'uc':'fu10']];if(i===1)return[[4,ESH.mio(id)?'ac5':d?'cr5':'fu5'],[7,tbSc0(id)>2?'es1':'fu10'],[10,ESH.dur(id)?'du1':'fu10']];return[[5,d?'cr10':'fu10'],[10,'ca1']]}
const HATX={cr10:'+10% de crítico',cr5:'+5% de crítico',fu5:'5% más fuerte',fu10:'10% más fuerte',uc:'30% de cargar 1 más de Ultimate',ac5:'+5% de acierto',es1:'Espera 1 turno menos',du1:'Su efecto dura 1 turno más',ca1:'Empieza con 1 carga más'};
const haTi=(id,i,k)=>!!s.own[id]&&haHit(id,i).filter(q=>q[1]===k&&haNv(id,i)>=q[0]).length;
const haX=(id,i)=>{if(!s.own[id]||!RD[id])return 1;const n=haNv(id,i);if(n<2)return 1;let x=1+ESR.dano*(n-1);for(const[l,k]of haHit(id,i))if(n>=l)x+=k==='fu10'?.1:k==='fu5'?.05:0;return x};
const haP=id=>(haX(id,0)+haX(id,1)+haX(id,2))/3;
/* ---- en la pelea: HAK = quien esta actuando y con que ---- */
let HAK=null,porX=1.25,buffX=1.5;const HAI={atk:0,sk:1,ult:2};
const haAct=(id,k)=>{HAK={id,k}},haOn=id=>!!HAK&&HAK.id===id&&tbOn()&&HAI[HAK.k]!=null;
const haUc=(id,k)=>k==='atk'&&haTi(id,0,'uc')&&Math.random()<.3?1:0,haIni=id=>(s.own[id]&&esDe(id)>=6?1:0)+(haTi(id,2,'ca1')?1:0);
const haCr=id=>{if(!s.own[id])return 0;let x=esDe(id)>=4&&!ESH.mio(id)?.05:0;if(haOn(id)){const i=HAI[HAK.k];x+=(haTi(id,i,'cr10')?.1:0)+(haTi(id,i,'cr5')?.05:0)}return x};
/* emparejar heroinas: cuanto mas o menos pega cada una en las peleas por turnos (medido con las 81 en la misma pelea) */
const HBAL={lubu:0.85,pip:1.23,nori:1.67,yuzu:1.48,sora:1.21,thordis:1.65,zenobia:1.84,cipria:1.84,apolonia:1.81,adama:2.35,susanoa:1.85,claude:0.82,rider:0.61,lana:2.11,astra:1.15,ovillo:1.2,dakota:2.4,solenne:1.91,hiedra:2.27,aramis:2.45,sakura:2.1,pixie:2.02,patina:1.91,lupa:2.25,hoplita:2.38,merengue:1.6,cosmo:1.68,morgana:2.07,nova:1.71,mei:2.2,carmin:2.1,miel:2.3,melodia:1.24,ancla:1.8,chilena:2.09,ola:1.91,tala:2.15,bigotes:1.94,zumbi:2.08,estoque:1.93,aurelia:1.29,roxy:1.55,lumina:1.62,cronia:1.36,tomo:1.9,brasa:1.34,flora:1.68,confeti:1.43,vesper:1.55,estela:1.52,dojo:1.42,girasol:1.81,disco:1.84,curita:1.27,cromo:1.65,arcana:1.37,anzuelo:1.61,flecha:1.18,reloja:1.18,paleta:1.2,moka:1.31,coral:1.46,clic:1.17,aguja:1.73,chispa:1.8,mariposa:1.51};
/* las Limited pegaban a 3 estrellas como una UR de 5 o 6: a 3 y 4 bajan para que valga subirlas */
const HLIM={3:.88,4:.94};
function haGol(e,by){if(!by||!s.own[by])return 1;let x=(HBAL[by]||1)*(esR(by)==='LIM'&&HLIM[esDe(by)]||1);if(TB.ph==='act'&&TB.cur===by&&haOn(by))x*=haX(by,HAI[HAK.k]);if(esDe(by)>=5&&ESH.n(e)>0)x*=1.1;return x}
const skH=id=>skB(id)*(haOn(id)?haX(id,HAI[HAK.k]):1);
const haEsc=id=>.6-.01*(haNv(id,1)-1)-(haX(id,1)-1-ESR.dano*(haNv(id,1)-1))*.2,haRal=id=>1.25+(haX(id,1)-1)*.3,haBuf=()=>HAK&&tbOn()&&s.own[HAK.id]?1.5+(haX(HAK.id,2)-1)*.4:1.5;
const haDu=()=>HAK&&TB.ph==='act'&&HAK.k==='sk'&&haTi(HAK.id,1,'du1')?1:0;
const haAci=id=>s.own[id]?ESR.acierto*(haNv(id,1)-1)+(esDe(id)>=4?.1:0)+(haTi(id,1,'ac5')?.05:0):0;
/* ---- libros: de donde salen ---- */
const LIBR={norm:[4,12],dif:[8,24],cru:[3,12,20],tit:[6,2]};/* etapa y fin de capitulo · etapa, 5 y 10 · base y por nivel */
const libEt=(d,ch)=>d>0?LIBR[d>1?'dif':'norm'][ch?1:0]:0,libOb=n=>obC(esI('lib',30),'+'+n+' libros','',n);
function libMas(n){s.lib=(s.lib||0)+n;return n}
/* ---- dibujos en pixeles ---- */
const ESPX=(()=>{const O='#17110a',px=(R,p)=>{if(typeof document==='undefined')return'';const c=document.createElement('canvas');c.width=R[0].length;c.height=R.length;const g=c.getContext('2d');if(!g)return'';R.forEach((r,y)=>[...r].forEach((k,x)=>{if(p[k]){g.fillStyle=p[k];g.fillRect(x,y,1,1)}}));return c.toDataURL()},
 S=['......k......','.....klk.....','.....kyk.....','....klyyk....','kkkkkyyykkkkk','klllyyyyyyyok','.klyyyyyyyok.','..kyyyyyyok..','..kyyyyyyok..','.klyyyoyyyok.','.kyyookooyok.','.kookk.kkook.','..kk.....kk..'],
 B=['..kkkkkkkkkk.','.kaaaaaaaaabk','.kabbbbbbbabk','.kabbyyybbabk','.kabbyyybbabk','.kabbbybbbabk','.kabbbbbbbabk','.kabbbbbbbabk','.kaaaaaaaaabk','.kwwwwwwwwwbk','.kwggggggggbk','.kbbbbbbbbbbk','..kkkkkkkkkk.'];
 return{on:px(S,{k:O,l:'#fff3a8',y:'#ffc93f',o:'#e08a1a'}),off:px(S,{k:O,l:'#6a5d4c',y:'#4d4336',o:'#3a3228'}),nx:px(S,{k:O,l:'#fff',y:'#ffe9a8',o:'#ffd05a'}),six:px(S,{k:O,l:'#ffe0f4',y:'#ff6ac0',o:'#b83a9a'}),lib:px(B,{k:O,a:'#9a7af0',b:'#5f3fc0',y:'#ffc93f',w:'#fff8e4',g:'#d8c8a4'})}})();
const esI=(k,z)=>`<img class="esi" src="${ESPX[k]}" alt="" style="width:${z}px;height:${z}px">`,esK=(i,n)=>i<n?(i>4?'six':'on'):'off';
const esPill=(id,z)=>`<span class="espl">${esI(esDe(id)>5?'six':'on',z||16)}${esDe(id)}</span>`,esFila=(id,z)=>`<span class="esfl">${Array.from({length:esTop(id)},(_,i)=>esI(esK(i,esDe(id)),z)).join('')}</span>`;
/* arco a sus pies */
const esArco=id=>{const n=esTop(id),e=esDe(id);return `<button class="esar${esPuede(id)?' go':''}" data-m="cp" aria-label="${e} de ${n} estrellas. Subir estrella">${Array.from({length:n},(_,i)=>{const a=Math.PI*(.16+.68*i/(n-1));return `<i${i===e&&esPuede(id)?' class="li"':''} style="left:${(50-Math.cos(a)*40).toFixed(1)}%;top:${Math.round(Math.sin(a)*36-24)}px">${esI(i===e&&esPuede(id)?'nx':esK(i,e),43)}</i>`}).join('')}</button>`};
/* nombres de antes que siguen usando otras pantallas */
const cpCan=esPuede,cpTx=o=>'',esTag=id=>!s.own[id]?'Nueva':esFalta(id)>0?'Repetida':'+'+ESSG[cpR(id)]+' esencia',cpGain=id=>esRepe(id);
const esAura=id=>{const o=s.own[id];return !!o&&(esDe(id)>=esTop(id)||o.c>=10)};
/* ---- numeros con otra estrella u otro nivel ---- */
const esCon=(id,e,f)=>{const o=s.own[id],a=o.e,c=o.c;o.e=e;o.c=esC(id);try{return f()}finally{if(a==null)delete o.e;else o.e=a;o.c=c}};
const esVida=id=>12*s.own[id].l*(1+.04*cpC(id))*(1+accHp()+tBon('hp'))*(1+.05*(s.lab.hp||0));
const esExt=(id,e)=>e===4?ESH.mio(id)?['Sus efectos aciertan','+10%']:['Golpe crítico','+5%']:e===5?['Contra enemigos con efectos','+10% de daño']:e===6?['Empieza cada pelea con','1 carga más']:null;
const esRow=(n,a,b)=>`<div class="esr"><span>${n}</span><b>${a!==''?a+'<i></i>':''}<u>${b}</u></b></div>`;
/* ---- subir estrella: vitrina ---- */
function cpPop(id){const r=RD[id],o=s.own[id];if(!r||!o)return;const e=esDe(id),n=esTop(id),mx=e>=n,need=esPide(id),ok=esPuede(id),ec=ESSC[cpR(id)],fa=need-o.p,sb=!mx&&!ok,acts={close:()=>heroCard(id)};
  acts.up=()=>{if(mx)return heroCard(id);if(!ok){toast(`Te ${fa>1?'faltan':'falta'} ${fa} ${fa>1?'repetidas':'repetida'} de ${r.n}`);return cpPop(id)}const d=stDmg(id),v=esVida(id),l=lvCap(id),h=haTop(id);esSube(id);save();setTab(tab);esMom(id,[d,v,l,h])};
  acts.buy=()=>{if((s.ebuy||0)>=EBW)toast(`Ya usaste tus ${EBW} compras de esta semana`);else if((s.ess||0)<ec)toast('Te falta esencia');else{s.ess-=ec;s.ebuy=(s.ebuy||0)+1;o.p++;SFX.play('coin');save();setTab(tab)}cpPop(id)};
  const D=v=>[stDmg(id),esVida(id),lvCap(id),haTop(id)],a=D(),b=mx?a:esCon(id,e+1,D),x=mx?null:esExt(id,e+1),z=need>10?34:need>5?46:62,pk=r.r==='LIM'?'#5ff0ff':RCOL[r.r];
  showModal(`<div class="nfi nu1 hc2 esv" data-bg="${id}"><h2 class="esh">${r.n}</h2><div class="esq">${uh(id,230,250)}</div>
   <div class="eses">${Array.from({length:n},(_,i)=>esI(i===e?'nx':esK(i,e),i===e?62:i===e-1?48:i===e-2?40:34)).join('')}</div>
   <div class="nfb">${mx?`<p class="esp">Ya tiene todas sus estrellas. Las repetidas que salgan se vuelven esencia.</p>`:`<div class="essl" style="--z:${z}px">${Array.from({length:need},(_,i)=>i<o.p?`<i class="on" style="background:${pk}"><img src="${ART[id].P}" alt=""></i>`:'<i></i>').join('')}</div><p class="esp">${ok?`Ya tienes las ${need} repetidas que pide`:`Repetidas de ${r.n}: ${o.p} de ${need}`}</p>`}
   ${mx?`${esRow('Daño','',fmt(a[0]))}${esRow('Vida','',fmt(a[1]))}${esRow('Nivel máximo','',a[2])}${esRow('Nivel de habilidades','',a[3])}`:`${esRow('Daño',fmt(a[0]),fmt(b[0]))}${esRow('Vida',fmt(a[1]),fmt(b[1]))}${b[2]>a[2]?esRow('Nivel máximo',a[2],b[2]):''}${esRow('Nivel de habilidades',a[3],b[3])}${x?esRow(x[0],'',x[1]):''}`}
   ${sb?`<button class="esby" data-m="buy"><span>Comprar 1 repetida<small>Quedan ${Math.max(0,EBW-(s.ebuy||0))} esta semana. Tienes ${fmt(s.ess||0)}</small></span><b><i class="ess"></i>${ec}</b></button>`:''}</div></div>`,[['Volver','close'],[mx?'Listo':ok?`Subir a ${e+1} estrellas`:`${fa>1?'Faltan':'Falta'} ${fa} ${fa>1?'repetidas':'repetida'}`,'up']],acts);
  if(sb)mbox.querySelector('.acts [data-m=up]').classList.add('esno')}
/* ---- el momento: se acomodan en arco ---- */
function esMom(id,a){const r=RD[id],e=esDe(id),x=esExt(id,e),b=[stDmg(id),esVida(id),lvCap(id),haTop(id)];
  const dots=Array.from({length:60},(_,i)=>`<i class="esd" style="left:${(i*83)%100}%;top:${(i*47)%72}%;width:${i%4?3:6}px;height:${i%4?3:6}px;background:${['#ffc93f','#fff','#8fa0e0'][i%3]}"></i>`).join('');
  const st=Array.from({length:e},(_,i)=>{const t=e<2?.5:i/(e-1),w=Math.PI*(.2+.6*t),nw=i===e-1,z=nw?84:e>5?58:68;return `<b class="ess5${nw?' nw':''}" style="left:calc(50% - ${Math.round(Math.cos(w)*148)}px);top:${Math.round(196-Math.sin(w)*158)}px;--r:${Math.round((t-.5)*40)}deg;--d:${(nw?.35+.09*e:.09*i).toFixed(2)}s">${esI(i>4?'six':nw?'nx':'on',z)}</b>`}).join('');
  showModal(`<div class="nfi nu1 esm">${dots}<div class="esmc"><div class="esma">${st}${uh(id,250,270)}</div><h2 class="esh">${r.n} tiene ${e} estrellas</h2></div>
   <div class="esmp">${esRow('Daño',fmt(a[0]),fmt(b[0]))}${esRow('Vida',fmt(a[1]),fmt(b[1]))}${b[2]>a[2]?esRow('Nivel máximo',a[2],b[2]):''}${esRow('Nivel de habilidades',a[3],b[3])}${x?esRow(x[0],'',x[1]):''}</div></div>`,[['Seguir','go']],{go:()=>esPuede(id)?cpPop(id):heroCard(id)});
  mbox.dataset.bg='esm';SFX.play('rare');setTimeout(()=>{try{SFX.play('win')}catch(z){}},450)}
/* ---- habilidades dentro de la ficha ---- */
let HAS=null;const haCl={b:0,s:1,u:2};
/* los numeros del texto con el nivel que tiene */
function haTx(id,i,d){const x=haX(id,i),k=haTipo(id,i),q=haAci(id);if(i===1&&ESH.mio(id)&&q>0)d=d.replace(/(\d+)% de acierto/g,(m,n)=>Math.min(97,Math.round(+n+q*100))+'% de acierto');if(x<=1)return d;
  if(k==='e')return d.replace('40%',Math.round((1-haEsc(id))*100)+'%');if(k==='r'){const n=Math.round((haRal(id)-1)*100);return d.replace('+25% de daño','+'+n+'% de daño').replace('25% más de daño',n+'% más de daño')}
  if(/escuadrón hace 50% más/.test(d))d=d.replace('50% más de daño',Math.round(50+(x-1)*40)+'% más de daño');
  return d.replace(/(^|[^+\d.])(\d+)(% de daño|% a todos)/g,(m,a,n,z)=>a+Math.round(n*x)+z).replace(/([Cc]uran? )(\d+)%( de la vida)/g,(m,a,n,z)=>a+Math.round(n*x)+'%'+z).replace(/(\d+)× de daño/g,(m,n)=>Math.round(n*x*10)/10+'× de daño')}
const haSig=(id,i)=>{const k=haTipo(id,i);return(k==='h'?'+5% de curación':k==='e'?'+1% de escudo':k==='r'?'+1.5% de daño al equipo':k==='b'?'+2% de daño al equipo':'+5% de daño')+(i===1&&ESH.mio(id)?' y +1% de acierto':'')};
const haNvs=(id,it)=>haCl[it.cl]==null?'':`<em>${haNv(id,haCl[it.cl])}</em>`;
function haPon(id,j,nv){const L=skList(id),it=L[j],f=mbox.querySelector('.nfi'),b=f&&f.querySelector('.nfb');if(!it||!b)return;const i=haCl[it.cl];if(i==null)return skPop(id,j);skOff();
  const n=haNv(id,i),tp=haTop(id),mx=n>=10,co=haPide(id,i),fa=co-(s.lib||0),cap=!mx&&n>=tp,h=haHit(id,i).find(q=>q[0]>n),es=h&&[1,2,3,4,5,6].find(e=>ESR.hab[e]>=h[0]),st0=h&&es>esDe(id);
  if(!HAS||!f.classList.contains('hab')){HAS={id,b:b.innerHTML,a:mbox.querySelector('.acts').innerHTML}}HAS.j=j;f.classList.add('hab');let c=mbox.querySelector('.ncur.nlib');if(!c){c=document.createElement('div');c.className='ncur nlib';f.appendChild(c)}c.innerHTML=`<span>${esI('lib',19)}<i>${fmt(s.lib||0)}</i></span>`;
  const max=Math.max(...[1,2,3,4,5,6].filter(e=>e<=esTop(id)).map(e=>ESR.hab[e]));
  b.innerHTML=`<div class="nsk hsel">${L.map((q,k)=>`<button class="${q.cl}${k===j?' sel':''}" data-m="sk${k}"><i><canvas data-sk="${q.ic}"></canvas>${haNvs(id,q)}</i><b>${q.n}</b></button>`).join('')}</div>
   <p class="hatx"><small>${it.tag}</small>${haTx(id,i,it.d)}</p><div class="habr ${it.cl}${nv?' nw':''}">${Array.from({length:10},(_,k)=>`<i class="${k<n?'on':k<tp?'':'no'}${k===n-1?' ul':''}"></i>`).join('')}</div>
   <div class="habx">${mx?'<div class="w1"><small>Nivel 10</small><b>Ya está al máximo</b></div>':`<div><small>Nivel ${n+1}${cap?`, con ${esDe(id)+1} estrellas`:''}</small><b>${haSig(id,i)}</b></div>${h?`<div><small>Nivel ${h[0]}${st0&&es<=esTop(id)?`, con ${es} estrellas`:''}</small><b>${HATX[h[1]]}</b></div>`:''}`}</div>`;
  if(!mx&&h&&h[0]>max){const w=b.querySelectorAll('.habx>div')[1];if(w)w.remove()}
  const A=mbox.querySelector('.acts');A.innerHTML=`<button class="btn ghost" data-m="close">Volver</button><button class="btn pk haup${mx||cap||fa>0?' esno':''}" data-m="haup">${mx?'Al máximo':cap?(esDe(id)>=esTop(id)?`Su tope es nivel ${tp}`:`Pide ${esDe(id)+1} estrellas ${esI('on',22)}`):`Subir a nivel ${n+1} ${esI('lib',23)} ${co}`}</button>`;
  b.querySelectorAll('canvas[data-sk]').forEach(q=>skIco(q,q.dataset.sk));
  mActs.haup=()=>{if(mx)return toast('Ya está al máximo');if(cap)return esDe(id)>=esTop(id)?toast('Ya llegó a su tope'):toast(`Súbela a ${esDe(id)+1} estrellas para pasar del nivel ${tp}`);if(!haSube(id,i))return toast(`Te ${fa>1?'faltan':'falta'} ${fa} ${fa>1?'libros':'libro'}. Salen en Normal, Difícil, Cruzada y Titanes`);SFX.play('lvl');save();setTab(tab);haPon(id,j,1);const g=haHit(id,i).find(q=>q[0]===n+1);if(g)toast(it.n+': '+HATX[g[1]])};
  mActs.close=()=>heroCard(id);mActs._keep=(mActs._keep||[]).concat(['haup','sk0','sk1','sk2','sk3'])}
let pzN=0;
const PZD='M18 18H40C40 5 60 5 60 18H82V40C95 40 95 60 82 60V82H60C60 70 40 70 40 82H18V60C30 60 30 40 18 40Z';
function pzSvg(id,w){const r=RD[id],a=ART[id],k='pz'+(++pzN),col=RCOL[r.r]||'#cfe3ff';
  return `<svg class="pzs" viewBox="0 0 100 100" width="${w}" height="${w}" aria-hidden="true"><defs><clipPath id="${k}"><path d="${PZD}"/></clipPath><linearGradient id="${k}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>`+
  `<path d="${PZD}" fill="#2a1d0e" transform="translate(0 4)"/><path d="${PZD}" fill="#1b1530"/><g clip-path="url(#${k})">${a&&a.P?`<image href="${a.P}" x="18" y="18" width="64" height="64"/>`:''}<path d="${PZD}" fill="url(#${k}g)"/></g>`+
  `<path d="${PZD}" fill="none" stroke="${col}" stroke-width="6" stroke-linejoin="round"/><path d="${PZD}" fill="none" stroke="#2a1d0e" stroke-width="1.6" stroke-linejoin="round"/></svg>`}
/* pasa copias (+1 a +10), copias sueltas y fragmentos a estrellas. Una vez por partida */
function esMig(){if(s.esv)return;for(const id in s.own){const o=s.own[id];if(!RD[id])continue;const N=CPN[esR(id)],por=(FRN[esR(id)]||FRG)/FRG,c=o.c||0;
  let r=Math.floor((N.slice(0,c).reduce((a,b)=>a+b,0)+(o.p||0))*por+(o.f||0)/FRG);o.e=esIni(id);o.p=0;
  while(o.e<esTop(id)&&r>=esPide(id)){r-=esPide(id);o.e++}
  if(o.e>=esTop(id)){s.ess=(s.ess||0)+Math.min(1500,r*ESSG[esR(id)])}else o.p=r;
  delete o.f;if(c>ESR.c[esR(id)][o.e-esIni(id)])o.c0=c;o.c=esC(id);o.h=[1,1,1]}/* los libros de lo que ya gano en Normal y Dificil */const d=s.dst||{},g=(k,v)=>{let n=0;for(let i=1;i<(d[k]||1);i++)n+=LIBR[v][i%10===0?1:0];return n};s.lib=(s.lib||0)+g(1,'norm')+g(2,'dif');if(s.cru&&s.cru.fr)for(const k in s.cru.fr)s.cru.fr[k]=Math.ceil(s.cru.fr[k]/FRG);if(s.stage>1)s.avi=1;/* ya jugaba antes de esta version: le llega el aviso del Correo */s.esv=1}
{const c=document.createElement('style');c.textContent=`body:has(#tut.on) button:disabled{pointer-events:none}/* si no, un boton apagado se come el toque de la guia */.esi{image-rendering:pixelated;display:block;flex:none}.esfl{display:inline-flex}.espl{position:absolute;z-index:3;display:flex;align-items:center;gap:2px;padding:1px 7px 2px 3px;border-radius:9px;background:#17110a;color:#fff;font:400 15px/1 "Lilita One",Fredoka,sans-serif}
.ncav .espl{left:6px;top:37px;font-size:18px;padding:2px 9px 3px 4px}.ntrg i .espl{left:2px;top:2px}
.esar{position:relative;z-index:3;flex:none;height:62px;margin:-46px 0 0;padding:0;border:0;background:none;width:100%;pointer-events:none}.esar i{position:absolute;margin-left:-21px;pointer-events:auto}.esar.go i{animation:esgo 1.5s ease-in-out infinite}.esar .li::after{content:"";position:absolute;right:-5px;top:-5px;width:14px;height:14px;border-radius:50%;background:#e8452f;border:2.5px solid #17110a}@keyframes esgo{50%{transform:translateY(-3px)}}
.nfs{margin-bottom:22px}.nfi.hab .esar,.nfi.hab .nfx,.nfi.hab .nfg,.nfi.hab .nfn p{display:none}.nfi.hab .nfs{margin:118px 34px 8px}.nfn .esfl{display:none;margin-top:8px;padding:4px 8px;border-radius:12px;background:#17110a}.nfi.hab .nfn .esfl{display:inline-flex}
.nsk i{position:relative}.nsk i em{position:absolute;right:-9px;bottom:-7px;min-width:24px;padding:2px 5px 3px;border-radius:8px;background:#17110a;color:#fff;font:400 14px/1 "Lilita One",Fredoka,sans-serif;text-align:center}.hsel{align-items:stretch;margin-top:0}#mbox .hsel button{padding:9px 2px 9px;border-radius:14px}#mbox .hsel button.sel{background:#ffe08a;box-shadow:0 0 0 3.5px #17110a}
.hatx{margin:13px 2px 11px;font:500 15.5px/1.28 Fredoka,sans-serif;color:#17110a;text-align:left}.hatx small{display:block;margin-bottom:2px;color:#8a6a3c;font:600 13px/1.2 Fredoka,sans-serif}
.habr{display:flex;gap:3px}.habr i{flex:1;height:13px;border:2.5px solid #17110a;border-radius:4px;background:#fff}.habr i.no{background:#b9a884}.habr.b i.on{background:#ff6a9c}.habr.s i.on{background:#3f97f0}.habr.u i.on{background:#f09a2a}.habr.nw i.ul{animation:essp .4s ease-out}
.habx{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:12px 0 4px}.habx div{padding:7px 11px 9px;border:3px solid #17110a;border-radius:12px;background:#fff;text-align:left}.habx .w1{grid-column:1/3}.habx small{display:block;font:500 13.5px/1.2 Fredoka,sans-serif;color:#17110a}.habx b{display:block;margin-top:2px;font:400 16.5px/1.1 "Lilita One",Fredoka,sans-serif;color:#17110a}.habx div:first-child b{color:#1f8a4a}
#mbox .acts .btn.haup{display:flex;align-items:center;justify-content:center;gap:8px;flex:1}#modal #mbox:has(.nfi) .acts .btn.esno.esno{background:#cdbd98!important;box-shadow:inset 0 -5px 0 #a8966e!important;color:#5c4c30!important}
#mbox .esh{position:relative;z-index:3;margin:0!important;padding:0!important;background:none!important;text-align:center!important;font:400 34px/1.05 "Lilita One",Fredoka,sans-serif!important;color:#fff!important;text-shadow:-2.5px 0 #17110a,2.5px 0 #17110a,0 -2.5px #17110a,0 2.5px #17110a,-1.8px -1.8px #17110a,1.8px 1.8px #17110a,-1.8px 1.8px #17110a,1.8px -1.8px #17110a!important}#mbox .esh::before,#mbox .esh::after{display:none!important}
#mbox .esv .esh{margin-top:max(16px,env(safe-area-inset-top))!important}.esq{flex:1;min-height:0;display:flex;align-items:flex-end;justify-content:center;overflow:visible}.esq .uh{max-height:100%}.eses{position:relative;z-index:2;display:flex;justify-content:center;align-items:flex-end;gap:2px;margin:-4px 0 8px}
.esv .nfb{min-height:0}.essl{display:flex;flex-wrap:wrap;justify-content:center;gap:7px;margin-bottom:9px}.essl i{width:var(--z);height:var(--z);border:3px dashed #b89f72;border-radius:11px;background:#efe0ba;overflow:hidden}.essl i.on{border:3px solid #17110a}.essl img{display:block;width:100%;height:100%;image-rendering:pixelated}
.esp{margin:0 0 6px;text-align:center;font:600 15px/1.25 Fredoka,sans-serif;color:#17110a}.esr{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:6px 0;border-bottom:2px solid #e6d3a8;font:500 16px/1.15 Fredoka,sans-serif;color:#17110a;text-align:left}.esr:last-of-type{border-bottom:0}.esr b{flex:none;font:400 17px/1 "Lilita One",Fredoka,sans-serif}.esr b i{display:inline-block;border:6px solid transparent;border-left:9px solid #17110a;margin:0 0 -1px 8px}.esr u{text-decoration:none;color:#1f8a4a}
.esby{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;margin:6px 0 2px;padding:7px 12px 9px;border:3px solid #17110a;border-radius:12px;background:#fff;color:#17110a;font:400 16px/1.1 "Lilita One",Fredoka,sans-serif;text-align:left}.esby small{display:block;margin-top:2px;font:500 13px/1.2 Fredoka,sans-serif;color:#7a5f34}.esby b{display:flex;align-items:center;gap:4px;font-weight:400}
#modal #mbox[data-bg=esm]:has(.esm){background:#2a3170!important}#mbox .esm{justify-content:flex-end}.esd{position:absolute}.esmc{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:12px}.esma{position:relative;height:388px;display:flex;align-items:flex-end;justify-content:center}.esma .uh{animation:eshe .5s ease-out}.ess5{position:absolute;z-index:2;transform:translate(-50%,-50%) rotate(var(--r));animation:essb .45s cubic-bezier(.2,1.5,.4,1) var(--d) backwards}.ess5.nw{animation-duration:.6s}@keyframes essb{from{opacity:0;transform:translate(-50%,120px) scale(.2)}}@keyframes essp{40%{transform:scaleY(1.7)}}@keyframes eshe{from{transform:translateY(26px)}}
.esmp{position:relative;margin:0 14px 4px;padding:8px 15px;border:4px solid #17110a;border-radius:16px;background:#fff4dc}#mbox:has(.esm) .acts{background:none!important}#mbox:has(.esm) .acts .btn{background:#ffc93f!important;box-shadow:inset 0 -5px 0 #d98f1c!important;font-size:21px!important}
@media(max-height:720px){.esma{height:318px}.esma .uh{height:180px!important;width:196px!important}.esr{padding:4px 0}}@media(prefers-reduced-motion:reduce){.esar.go i,.ess5,.esma .uh,.habr i{animation:none!important}}`;document.head.appendChild(c)}
esMig();
/* fin estrellas.js */
