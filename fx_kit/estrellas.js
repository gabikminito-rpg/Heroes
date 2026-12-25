/* ===== ESTRELLAS Y LIBROS (fx_kit/estrellas.js): numeros y reglas, sin pantallas. TODAVIA NO esta metido en index.html =====
   own[id].e = estrellas · own[id].p = repetidas guardadas para la siguiente · own[id].h = [basico, habilidad, ultimate] (1 a 10) · s.lib = Libros de habilidad
   own[id].c (0 a 10) se queda como la fuerza interna que ya usan ataque, vida, critico, rapidez y nivel maximo: ahora sale de las estrellas. */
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
const esFalta=id=>{const o=s.own[id];return ESR.pide[esR(id)].slice(esDe(id)-esIni(id)).reduce((a,b)=>a+b,0)-(o?o.p:0)};
const esPuede=id=>{const n=esPide(id);return !!s.own[id]&&n>0&&s.own[id].p>=n};
const esC=id=>Math.max(ESR.c[esR(id)][esDe(id)-esIni(id)],(s.own[id]&&s.own[id].c0)||0);/* c0: lo que ya tenia de antes, para que nadie pierda fuerza */
function esSube(id){if(!esPuede(id))return false;const o=s.own[id];o.p-=esPide(id);o.e=esDe(id)+1;o.c=esC(id);return true}
function esRepe(id){const o=s.own[id];if(esFalta(id)<=0){const e=ESSG[esR(id)];s.ess+=e;return{t:'Esencia +'+e,e}}o.p++;return{t:'Repetida +1'}}
const haNv=(id,i)=>((s.own[id]&&s.own[id].h)||[1,1,1])[i],haTop=id=>ESR.hab[esDe(id)];
const haPide=(id,i)=>{const n=haNv(id,i);return n>=10?0:Math.ceil(ESR.lib[n-1]*ESR.libK[esR(id)]*(i===0?.7:i===2?1.3:1))};
const haPuede=(id,i)=>haNv(id,i)<haTop(id)&&(s.lib||0)>=haPide(id,i);
function haSube(id,i){if(!haPuede(id,i))return false;s.lib-=haPide(id,i);const o=s.own[id];o.h=(o.h||[1,1,1]).slice();o.h[i]++;return true}
const haX=(id,i)=>1+ESR.dano*(haNv(id,i)-1);
/* pasa copias (+1 a +10), copias sueltas y fragmentos a estrellas. Una vez por partida */
function esMig(){if(s.esv)return;for(const id in s.own){const o=s.own[id];if(!RD[id])continue;const N=CPN[esR(id)],por=frN(id)?frN(id)/FRG:1,c=o.c||0;
  let r=Math.floor((N.slice(0,c).reduce((a,b)=>a+b,0)+(o.p||0))*por+(o.f||0)/FRG);o.e=esIni(id);o.p=0;
  while(o.e<esTop(id)&&r>=esPide(id)){r-=esPide(id);o.e++}
  if(o.e>=esTop(id)){s.ess=(s.ess||0)+r*ESSG[esR(id)]}else o.p=r;
  delete o.f;if(c>ESR.c[esR(id)][o.e-esIni(id)])o.c0=c;o.c=esC(id);o.h=[1,1,1]}s.lib=s.lib||0;s.esv=1}
/* fin estrellas.js */
