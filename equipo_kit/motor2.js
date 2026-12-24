function pkSum(k,id){let v=0;const out=id&&!s.team.includes(id);
  for(const t of out?[...s.team,id]:s.team){const me=t===id,tm=!(out&&me);if(REL[t]&&(PKH[k]?me:tm))relAct(t).forEach((a,i)=>{if(a&&REL[t][i][1]===k)v+=relV(t,i)})}
  if(k==='gold'||k==='hp'||k==='reg'){for(const t of s.team)v+=eqTot(t)[k]||0}else if(id)v+=eqTot(id)[k]||0;
  return v/100}
/* qué tan buena es una combinación para esa heroína, según su papel */
const eqRole=id=>{const r=RD[id];return r.type==='heal'||nsk(id)&&nsk(id).t==='heal'?[.35,.9,.8]:/Tanque|Puños del bosque/.test(r.role||'')?[.6,1,.1]:[1,.45,.05]};
function eqVal(id,L){const o=eqSum(L),q=eqRole(id),c=Math.min(1,critCh()+(o.crit||0)/100),g=k=>(o[k]||0)/100;let d=(1+g('atk'))*(1+c*(1+g('cdmg')))*(1+g('cd')*1.1)*(1+.3*g('sk')+.3*g('ult')+.45*g('boss')+.18*g('first')),
  h=(1+g('hp')*.7)*(1+g('red')*.6)*(1+g('shd')*.25);for(const z in o.cnt)if(o.cnt[z]>=6)d*=z==='pir'?1.01:z==='pas'||z==='cos'?1.03:1.08;
  return q[0]*Math.log(d)+q[1]*Math.log(h)+q[2]*(g('heal')+(g('regt')+g('reg'))*4)+.04*g('gold')+.02*g('loot')}
/* arma el mejor equipo con las piezas P (6 espacios), probando sets completos y mezclas 4+2 */
function eqPlan(id,P){const by=EQSL.map(sl=>P.filter(i=>i.sl===sl)),V=L=>eqVal(id,L);let cur=EQSL.map(()=>null);
  const best1=(L,x,C)=>{let b=L[x],bv=V(L);for(const it of C){const M=L.slice();M[x]=it;const v=V(M);if(v>bv+1e-9){b=it;bv=v}}return b};
  by.forEach((C,x)=>{by[x]=C.sort((a,b)=>V(cur.map((q,i)=>i===x?b:q))-V(cur.map((q,i)=>i===x?a:q)))});
  const top=by.map(C=>C.slice(0,5));for(let k=0;k<2;k++)for(let x=0;x<6;x++)cur[x]=best1(cur,x,top[x]);let bv=V(cur);
  const zs=EQTS.map(z=>by.map(C=>C.find(i=>EQNM[i.nm].k===z)||null)).filter(S=>S.filter(Boolean).length>=2);
  const fit=(L,S,n,lock)=>{const R=[];S.forEach((it,x)=>{if(it&&!lock.includes(x)){const M=L.slice();M[x]=it;R.push([V(M),x])}});if(R.length<n)return null;R.sort((a,b)=>b[0]-a[0]);const M=L.slice(),lk=lock.slice();for(let i=0;i<n;i++){M[R[i][1]]=S[R[i][1]];lk.push(R[i][1])}return[M,lk]};
  const base=cur.slice(),tr=M=>{const v=V(M);if(v>bv+1e-9){bv=v;cur=M}};
  for(const S of zs)for(const n of[6,4,2]){const q=fit(base,S,n,[]);if(!q)continue;tr(q[0]);if(n<6)for(const S2 of zs)if(S2!==S){const w=fit(q[0],S2,2,q[1]);if(w)tr(w[0])}}
  return{L:cur,v:bv}}
const eqFree=id=>s.inv.filter(i=>{const o=ownerOf(i.u);return !o||o===id});
let EQBC={},EQBT=0;
function eqBetter(id,sl){if(!s.team.includes(id))return false;const n=performance.now();if(n-EQBT>1500){EQBC={};EQBT=n}const k=id+sl;if(k in EQBC)return EQBC[k];const L=EQSL.map(q=>eqIt(id,q)),x=EQSL.indexOf(sl),v0=eqVal(id,L);return EQBC[k]=s.inv.some(i=>{if(i.sl!==sl||ownerOf(i.u))return false;const M=L.slice();M[x]=i;return eqVal(id,M)>v0+.012})}
const eqAny=id=>EQSL.some(sl=>eqBetter(id,sl));
const eqDot=()=>s.team.some(eqAny);
function eqPut(id,it){for(const k in s.eq)if(s.eq[k][it.sl]===it.u)delete s.eq[k][it.sl];(s.eq[id]=s.eq[id]||{})[it.sl]=it.u;delete it.nw;eqDirty();EQBC={}}
const eqSets=id=>Object.entries(eqTot(id).cnt).filter(q=>q[1]>=2).sort((a,b)=>b[1]-a[1]);
function eqBest1(id){const p=eqPlan(id,eqFree(id)),v0=eqVal(id,EQSL.map(q=>eqIt(id,q)));if(p.v<=v0+1e-6)return 0;p.L.forEach(it=>it&&eqPut(id,it));return 1}
function eqBest(){SFX.play('equip');for(const id of s.team)delete s.eq[id];for(const id of [...s.team].sort((a,b)=>stDmg(b)-stDmg(a))){const p=eqPlan(id,eqFree(id));p.L.forEach(it=>it&&eqPut(id,it))}eqDirty();EQBC={}}
/* el equipo de antes (arma y accesorio, nivel 10) pasa al nuevo sin perder nada: mismo poder de la pieza y, a quien ya estaba equipada, se le completan los 4 espacios nuevos */
function eqMig(){if(s.eqv>=2)return;const old=s.inv||[];s.inv=old.filter(i=>EQNM[i.nm]);for(const it of s.inv){if(it.s)continue;const z=EQNM[it.nm],n=eqMk(z.k,z.sl,it.r,Math.min(EQMX,Math.round((it.l||0)*1.5)));it.sl=z.sl;it.l=n.l;it.s=n.s;if(n.m)it.m=n.m}
  let g=0;for(const id in s.eq||{}){const w=eqIt(id,'w'),a=eqIt(id,'a'),b=w||a;if(!b)continue;const L=[w,a].filter(Boolean),r=Math.min(...L.map(i=>i.r)),l=Math.round(L.reduce((q,i)=>q+i.l,0)/L.length);for(const sl of['h','c','g','b']){const it=eqMk(EQNM[b.nm].k,sl,r,l);s.inv.push(it);s.eq[id][sl]=it.u;g++}}
  s.eqv=2;s.eqg=g;eqDirty()}
try{eqMig()}catch(e){console.error(e)}
/* bonos de 6 piezas y etiquetas en la pelea */
function eqLab(id,tx,c){const i=s.team.indexOf(id);if(i<0)return;const f=feet(i);nums.push({x:f.x,y:f.y-74,t:1.2,txt:tx,c:c||'#ffd23f',big:1});fx.push({k:'ring',x:f.x,y:f.y-20,r:12,t:.6,c:c||'#ffd23f'})}
function eqStart(){eqDirty();TB.rk=0;TB.es={sh:{},dg:{},cs:{},rv:0,sm:{}};for(const id of s.team){if(!id||!RD[id])continue;const o=eqTot(id);if(o.shd)TB.es.sh[id]=hhMax(id)*o.shd/100}}
/* daño que recibe una heroína: esquivar, escudo y aguante */
function eqTake(id,d){if(!RD[id])return d;d*=1-Math.min(60,eqTot(id).red||0)/100;const E=TB.es;if(!E||!tbOn())return d;if(!E.dg[id]&&eqS6(id,'nin')){E.dg[id]=1;eqLab(id,'¡ESQUIVA!','#4fe0a0');return 0}
  if(E.sh[id]>0){const q=Math.min(E.sh[id],d);E.sh[id]-=q;d-=q;eqLab(id,E.sh[id]>0?'ESCUDO':'ESCUDO ROTO','#8fd3ff')}
  if(d>=HH[id]&&HH[id]>1&&!E.cs[id]&&eqS6(id,'cos')){E.cs[id]=1;d=HH[id]-1;eqLab(id,'¡AGUANTA!','#c9a8ff')}return d}
function eqFall(id){const E=TB.es;if(!E||E.rv||!tbOn()||HH[id]>0)return;const p=s.team.find(q=>q!==id&&q&&hhAlive(q)&&eqS6(q,'pas'));if(!p)return;E.rv=1;HH[id]=hhMax(id)*.3;TB.av[id]=null;eqLab(id,'¡ARRIBA!','#ff9ac0')}
/* daño que hace: Habilidad, Ultimate, primer ataque, Herrera y Rockera */
function eqHit(e,by){let m=1;if(by&&RD[by]){const o=eqTot(by);if(TB.ph==='act'&&TB.cur===by){if(TB.k==='sk')m+=(o.sk||0)/100;else if(TB.k==='ult')m+=(o.ult||0)/100}
    if(o.first){e.fsm=e.fsm||{};if(e.fsm[by]===undefined)e.fsm[by]=TB.na;if(e.fsm[by]===TB.na)m*=1+o.first/100}
    if(e.boss&&!e.hrr&&eqS6(by,'her')){e.hrr=1;nums.push({x:e.x,y:e.y-62,t:1,txt:'¡ABOLLADO!',c:'#ff9a4d',big:1})}}
  if(e.hrr)m*=1.1;if(TB.rk>0)m*=1.2;return m}
function eqAft(e,by,crit){if(!by||!RD[by]||TB.ph!=='act'||TB.cur!==by)return;if(crit&&TB.aq!==TB.na&&HU(by)&&eqS6(by,'arq')){TB.aq=TB.na;TB.uc[by]=Math.min(TBU,(TB.uc[by]||0)+1)}
  const E=TB.es;if(E&&e.hp<=0&&!e.boss&&!TB.xt&&E.sm[by]!==TB.rnd&&eqS6(by,'sam')){E.sm[by]=TB.rnd;TB.xt={id:by,n:1};TB.xf=1;eqLab(by,'¡OTRA VEZ!','#ff5a6e')}}
function eqAct(id,k){if(!RD[id])return;if(k==='atk'&&HU(id)&&eqS6(id,'apr'))TB.uc[id]=Math.min(TBU,(TB.uc[id]||0)+1);
  if(k==='sk'&&Math.random()<.25&&eqS6(id,'mag')){TB.cd[id]=0;eqLab(id,'¡SIN ESPERA!','#5ff0ff')}
  if(k==='ult'&&eqS6(id,'rock')){TB.rk=4;for(const h of s.team)if(h&&hhAlive(h))eqLab(h,'+20% DAÑO','#ff4f7e')}}
function eqTurn(id){if(TB.rk>0)TB.rk--;const o=eqTot(id);if(o.regt&&hp<maxHp()-1){hhSync();hp=Math.min(maxHp(),hp+maxHp()*o.regt/100*(1+(o.heal||0)/100));hhSync();eqLab(id,'CURA','#5fe3a1')}}
