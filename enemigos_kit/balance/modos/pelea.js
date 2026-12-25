// Arma un perfil de jugador (con TODO lo que da fuerza) y juega una pelea real sin dibujar.
const J=require('./juego');
const UI="setTab=()=>{};gachaShow=()=>{G={}};showModal=()=>{};obtWin=()=>{obtQ=[]};resWin=()=>{obtQ=[]};vicWin=()=>{VIC=0};toast=()=>{};eqChest=()=>{};defeatWin=()=>{VIC=0};netSync=()=>{};togs=()=>{};hud=()=>{};tbUI=()=>{};bstUI=()=>{};buildSkills=()=>{};stoPlay=(a,f)=>f();";
function nuevo(o={}){const g=J.abre(o),{E,w}=g;
  // reloj propio: los setTimeout del juego avanzan con el tiempo de la pelea
  const Q=[];let now=0,id=1;w.setTimeout=(f,ms)=>{if(typeof f!=='function')return 0;Q.push({t:now+(ms||0),f,id});return id++};w.clearTimeout=i=>{const k=Q.findIndex(q=>q.id===i);if(k>=0)Q.splice(k,1)};
  w.setInterval=()=>0;g.reloj=dt=>{now+=dt;for(let z=0;z<50;z++){const k=Q.findIndex(q=>q.t<=now);if(k<0)break;const[q]=Q.splice(k,1);try{q.f()}catch(e){g.err.push(String(e.stack||e).slice(0,300))}}};
  for(const f of UI.split(';'))if(f.trim())try{E(f)}catch(e){(g.fijas=g.fijas||[]).push(f.split('=')[0])}E('SFX.play=()=>{}');g.base=JSON.parse(JSON.stringify(g.s));return g}
/* perfil: tm equipo, l nivel, c copias, er rareza equipo, el + (0-15), rl reliquias, lab nivel (0-10), own cuántas heroínas, tower piso, hc piso hardcore, tomo nivel, stage etapa, tits */
function perfil(g,p){const{E,s,w}=g;const B=JSON.parse(JSON.stringify(g.base));for(const k in s)if(!(k in B))delete s[k];Object.assign(s,B);
  s.tut.d=1;s.tut.sc=2;s.tut.rp=1;s.auto=true;s.tb=1;s.spd=1;s.inv=[];s.eq={};s.rel={};s.uid=1;s.own={};
  const niv=i=>Array.isArray(p.l)?p.l[i]:p.l,cop=i=>Array.isArray(p.c)?p.c[i]:p.c;
  p.tm.forEach((id,i)=>{s.own[id]={l:niv(i),c:0,p:0};{const o=s.own[id],e=p.e||3,h=p.h||1;o.e=Math.max(E('esIni')(id),Math.min(E('esTop')(id),e));o.h=[h,h,h].map(v=>Math.min(v,E('haTop')(id)));o.c=E('esC')(id)}/* e estrellas, h nivel de habilidades */s.got[id]=1});
  E('mode="farm";VIC=0;TTN=null;EVB=null;CRB=null;HC=0;TWA=null;LXQ.length=0;foes=[];shots=[];fighting=false;hold=null;TB.on=0;QP=0;ovs=[];ults.length=0;late.length=0;UXA.length=0;for(const k in EVS)delete EVS[k]');
  if(p.er>=0)for(const id of p.tm){const z=p.set||(E(`RD['${id}'].type`)==='heal'?'cos':p.er<3?'arq':'sam');s.eq[id]={};for(const sl of E('EQSL')){const it=E(`eqMk('${z}','${sl}',${p.er},${p.el})`);if('cgb'.includes(sl))it.m=(p.mn||{})[sl]||{c:'red',g:'crit',b:'cd'}[sl];if(sl==='a'&&z!=='cos')it.m='cdmg';s.inv.push(it);s.eq[id][sl]=it.u}}
  E('eqDirty()');for(const id of p.tm)s.rel[id]=[0,1,2].map(i=>i<p.rl?1:0);
  s.team=p.tm.slice();Object.assign(s.lab,{atk:p.lab,hp:p.lab,boss:p.lab,sk:p.lab,cr:p.lab,ult:p.lab>5?2:p.lab>2?1:0,spd:p.lab>5?5:2,gd:0});
  const A=E('ROSTER').filter(r=>E('ART')[r.id]).map(r=>r.id);for(const id of A)if(!s.own[id]&&Object.keys(s.own).length<p.own)s.own[id]={l:1,c:0,p:0};
  s.stage=p.stage;s.dif=0;s.tower=p.tower||1;s.hc=p.hc||1;s.tits=p.tits||(p.stage>=200?['graduada','guardiana'].concat(p.stage>=400?['leyenda']:[]):p.stage>=60?['graduada']:[]);
  s.st.kills=p.stage*12;s.st.bosses=Math.floor(p.stage/5);s.tomo={};if(p.tomo)for(const id of p.tm)if(E('TMD')[id])s.tomo[id]={l:p.tomo,e:1,p:0};
  for(const i of Object.keys(E('HH')))delete E('HH')[i];for(const i of Object.keys(E('hst')))delete E('hst')[i];/* si no, las de cuerpo a cuerpo siguen pegándole al enemigo de la pelea anterior (en el juego lo limpia el dibujo) */for(const id of p.tm)E('hs')(id).m=0;s.hst={};E('hp=maxHp()')}
/* juega hasta que termine. fin(): ¿ya acabó? */
function corre(g,fin,o={}){const{E,s}=g,up=E('update'),max=o.max||40000,paso=E("(fin)=>{for(let k=0;k<25&&!fin();k++){if(HSTOP>0)HSTOP=0;if(USM>0)USM=0;hstop=0;update(1/25)}}");let n=0,mn=1;
  while(n<max&&!fin()){s.auto=true;s.spd=1;paso(fin);n+=25;g.reloj(1000);const v=E('hp/maxHp()');if(v<mn)mn=v;if(o.tick)o.tick()}
  return{n,mn,cort:n>=max}}
const arr=E=>{E('{const h=hold;hold=null;if(h&&h.go)h.go()}')};
function info(g){const{E}=g;return{pw:E('pwr()'),mhp:E('maxHp()'),co:E('colBonus()'),ti:E("tBon('atk')")}}
const res=(g,r,x)=>{const B=g.E('BST');return Object.assign({r:g.E('TB.rnd'),d:B.d,tk:B.tk,n:r.n,cort:r.cort,mn:+r.mn.toFixed(2)},x)};
function etapa(g,st){const{E,s}=g;s.stage=st;s.kills=15;s.bossFail=false;E('startBoss()');arr(E);if(E('mode')!=='boss')return{err:E('mode')};E('fighting=true');const rn=[1];const r=corre(g,()=>E('mode')!=='boss');return res(g,r,{win:s.stage>st})}
function torre(g,f){const{E,s}=g;s.tower=f;E('startTower()');arr(E);E('twGo()');if(E('mode')!=='tower')return{err:E('mode')};const T=E('foes').reduce((a,e)=>a+e.max,0);const r=corre(g,()=>E('mode')!=='tower');return res(g,r,{win:s.tower>f,T})}
function hard(g,f){const{E,s}=g;s.hc=f;s.tower=Math.max(s.tower,f<=10?151:301);E('startHC')(f);arr(E);if(E('mode')!=='tower')return{err:E('mode')};const T=E('foes').reduce((a,e)=>a+e.max,0);const r=corre(g,()=>E('mode')!=='tower');E('HC=0');return res(g,r,{win:s.hc>f,T})}
const LISTO=`tbAuto=()=>{const id=TB.cur,r=RD[id],e=ttE();if(!e)return tbDo('atk');const sk=!((TB.cd||{})[id]>0),ul=!!HU(id)&&(TB.uc[id]||0)>=TBU,h=r.type==='heal',low=hp<maxHp()*.7;
   if(tmAuto(id)&&!(e.tk==='lana'&&e.ov.some(v=>v)&&id!=='lana'))return tbDo('tm');
   if(ttMk(id)&&sk)return tbDo('sk');if(h&&low&&(ul||sk))return tbDo(ul?'ult':'sk');
   if(e.tk==='lana'&&e.ov.some(v=>v))return tbDo('atk');
   if(e.tk==='brigid'&&e.duel&&id!==e.duel&&!h)return tbDo(sk&&r.type==='buff'?'sk':'atk');
   if(ul&&!h)return tbDo('ult');if(sk&&!h&&(e.tk!=='astra'||(TB.cd[id]||0)<1&&tbSc(id)<=1))return tbDo('sk');return tbDo('atk')}`;
function titan(g,k,lv,listo,mul){const{E,s}=g;if(listo&&!g.tb0){g.tb0=E('tbAuto')}if(listo)E(LISTO);else if(g.tb0){g.w.__tb0=g.tb0;E('tbAuto=window.__tb0')}
  s.tit={d:E('today()'),n:0,w:{[k]:lv-1},b:{[k]:lv-1}};s.stage=Math.max(s.stage,300);E('ttStart')(k);arr(E);if(E('mode')!=='boss')return{err:E('mode')};
  const x=E('foes')[0];if(mul){x.hp*=mul[0];x.max*=mul[0];x.atk*=mul[1]}const T=x.max;let lh=1;const f=E('(()=>!TTN||TTN.done)');const r=corre(g,f);const win=!!(x.hp<=0||x.dead||x.dgd);const o=res(g,r,{win,T,q:+(1-Math.max(0,x.hp)/x.max).toFixed(3)});for(let i=0;i<4;i++)g.reloj(1000);return o}
function evento(g,k){const{E,s}=g;s.evb=null;E('evStart')(k);arr(E);if(E('mode')!=='boss')return{err:E('mode')};let d=0;const r=corre(g,E('(()=>!EVB)'),{tick:()=>{const v=E('EVB?EVB.dmg:-1');if(v>=0)d=v}});d=(s.evb&&s.evb.best[k])||d;return Object.assign(res(g,r,{}),{d,tier:E('evTier')(d)})}
/* Mazmorra de oro (gold), Bóveda (cores) y Horda (gems), nivel l: 30 s en tiempo real */
function mazmorra(g,k,l){const{E,s}=g;s.dl={gold:1,cores:1,gems:1,[k]:l};s.dkeys[k]=3;E('mode="farm"');const g0=s.gems,o0=s.gold,c0=s.cores;E('startDungeon')(k);arr(E);if(E('mode')==='farm')return{err:'no empezó'};let q=0;
  const r=corre(g,E('(()=>mode==="farm")'),{max:3000,tick:()=>{const v=E('dunFoe?1-Math.max(0,dunFoe.hp)/dunFoe.max:0');if(v>q)q=v}});return{win:s.dl[k]>l,q,mn:r.mn,n:r.n,gm:s.gems-g0,oro:s.gold-o0,nu:s.cores-c0}}
module.exports={nuevo,perfil,corre,arr,info,etapa,torre,hard,titan,evento,mazmorra,res};
/* El Museo: set k, nivel lv */
function museo(g,k,lv,mul){const{E,s}=g;s.mus=null;E('mzS()');s.mus.v=9;s.mus.b={[k]:lv-1};s.stage=Math.max(s.stage,30);E('mzStart')(k,lv);arr(E);if(E('mode')!=='boss')return{err:E('mode')};const x=E('foes')[0];if(mul){x.hp*=mul[0];x.max*=mul[0];x.atk*=mul[1]}const T=x.max;const r=corre(g,E('(()=>!MUB||MUB.done)'));const win=!!(x.hp<=0||x.dead||x.dgd);const o=res(g,r,{win,T,q:+(1-Math.max(0,x.hp)/x.max).toFixed(3)});for(let i=0;i<4;i++)g.reloj(1000);return o}
module.exports.museo=museo;
