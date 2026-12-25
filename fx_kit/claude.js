/* ===== CLAUDE, heroe de temporada (fx_kit/claude.js): pelea con un tambor de 6 balas, sin basico, habilidad ni Ultimate =====
   En su turno eliges hasta 3 balas y el orden (los combos salen del orden), o las 6 de un jalon (Andanada).
   Al gastar la ultima, el monito recarga gratis; despues de la Andanada, recargar le cuesta su siguiente turno.
   CLB: numeros para ajustar (m = veces su dano). CLD: estado de la pelea. */
const CLB={
 f:{n:'Fuego',m:2.4,q:.16,c:'#ff7a2a',l:'#ffd84a',d:'#c8301a',t:'quema 2 turnos'},
 h:{n:'Hielo',m:2,dl:.3,c:'#6fd8ff',l:'#ffffff',d:'#2a78d8',t:'retrasa su turno'},
 r:{n:'Rebote',m:2,sal:1.7,solo:.8,c:'#8ee05a',l:'#f0ffd0',d:'#2f8a3a',t:'salta a 2 más'},
 d:{n:'Dorada',m:2.3,c:'#ffc93f',l:'#fff8c8',d:'#c8861a',t:'siempre crítica'},
 expl:2.2,gracia:1.5,and:1.1,max:3};
const CLD={b:[],sel:[],rec:0,run:null,k:''};
const clNew=()=>{const o=['f','h','r','d'];while(o.length<6)o.push('fhr'[Math.floor(Math.random()*3)]);for(let i=5;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}return o};
const clLeft=()=>CLD.b.filter(Boolean).length;
/* combos de una lista de balas, en orden */
function clCombo(L){const o=[];L.forEach((k,i)=>{const p=L[i-1];if(k==='f'&&p==='h')o.push('Explosión');else if(k==='h'&&p==='f')o.push('Aturde');else if(k==='r'&&p==='f')o.push('Rebote de fuego');else if(k==='r'&&p==='h')o.push('Rebote helado');else if(k==='d'&&i===L.length-1&&i>1)o.push('Tiro de gracia')});return o}
/* bala en pixel, igual en el menu y en la pelea */
const CLP=['..kkkk..','.kllcck.','klccccdk','klccccdk','kyyyyyok','kyYyyyok','kyYyyyok','kyYyyyok','kyYyyyok','koooooOk','.kkkkkk.'];
function clIco(cv,k){const B=CLB[k],S=3,P={k:'#17110a',l:B.l,c:B.c,d:B.d,y:'#f0c24a',Y:'#fff3b0',o:'#c8861a',O:'#8a5a12'};cv.width=8*S;cv.height=11*S;const g=cv.getContext('2d');CLP.forEach((r,y)=>[...r].forEach((q,x)=>{if(P[q]){g.fillStyle=P[q];g.fillRect(x*S,y*S,S,S)}}))}
/* ---- disparo: sale del canon, viaja y pega ---- */
function clTiro(i,id,k,x,and){const a=tbFoes();if(!a.length)return 0;let e=x.e&&!x.e.dead&&a.includes(x.e)?x.e:lNear();if(!e)return 0;x.e=e;
 const B=CLB[k],p=x.p,z=ART[id],f=feet(i),mx=f.x+(and?z.umx:z.mx)*SK,my=f.y+(and?z.umy:z.my)*SK,last=x.n===x.L-1,gr=k==='d'&&last&&x.L>2,E=k==='r'&&(p==='f'||p==='h')?p:k,bo=and?CLB.and:1,T=.17;
 SFX.play(k==='d'?'crit':'hit');shk=Math.max(shk,and?.35:.22);
 clVuela(mx,my,()=>[e.x+(e.pl||0),e.y-lH(e)*.12],k,T);
 LX(T,()=>{if(e.dead){return}const c=CLB[E],r=lHit(id,e,B.m*bo*(gr?CLB.gracia:1),k==='d'?1:0);clPum(e,k,gr);if(!r)return;clEfe(id,e,E,r[0]);if(gr)lLab(e,'¡TIRO DE GRACIA!','#ffc93f');
  if(k==='f'&&p==='h'){shk=Math.max(shk,.8);lLab(e,'¡EXPLOSIÓN!','#ff8a3d');SFX.play('boss');clExp(e.x+(e.pl||0),e.y-lH(e)*.1);for(const q of tbFoes())if(!q.dead)lHit(id,q,CLB.expl*bo)}
  if(k==='h'&&p==='f'&&!e.dead){if(lOk(e)){e.stun=1;lLab(e,'¡ATURDIDO!','#ffd23f')}else lLab(e,'RESISTE','#cfd6e6')}
  if(k==='r'){const o=tbFoes().filter(q=>q!==e).slice(0,2);if(!o.length&&!e.dead)LX(.14,()=>{if(e.dead)return;lHit(id,e,CLB.r.solo*bo);clPum(e,k)});
   let A=e;o.forEach((q,j)=>{const D=A;LX(.02+j*.16,()=>{if(q.dead)return;clVuela(D.x+(D.pl||0),D.y-lH(D)*.12,()=>[q.x+(q.pl||0),q.y-lH(q)*.12],k,.15,c.c);LX(.15,()=>{if(q.dead)return;const w=lHit(id,q,CLB.r.sal*bo);clPum(q,k);if(w)clEfe(id,q,E,w[0])})});A=q})}});
 return 1}
function clEfe(id,e,k,d){if(e.dead)return;if(k==='f'){e.brn=2;e.bnd=Math.round(Math.max(e.bnby===id?e.bnd||0:0,d*CLB.f.q));e.bnby=id;fxFire(e.x+(e.pl||0),e.y,.45)}
 else if(k==='h'){if(!tbOn())e.slow=2;else if(tbGet(e)!=null&&!e.clh){e.clh=1;tbSet(e,tbGet(e)+CLB.h.dl*1e4/tbSpd(e));lLab(e,'¡HELADO!','#a8e8ff')}}}
/* bala con estela en cuadritos de 2 px */
function clVuela(x0,y0,to,k,T,col){const B=CLB[k],c=col||B.c;fx.push({k:'cb',t:T,T,d:f=>{const p=1-f.t/f.T,[x1,y1]=to(),a=Math.atan2(y1-y0,x1-x0);ctx.save();
  for(let i=9;i>=0;i--){const q=Math.max(0,p-i*.045),x=x0+(x1-x0)*q,y=y0+(y1-y0)*q;ctx.globalAlpha=i?.75-i*.07:1;const z=i>6?2:i>2?4:6;ctx.fillStyle=i<2?B.l:i<5?c:B.d;ctx.fillRect(Math.round((x-z/2)/2)*2,Math.round((y-z/2+(i>3&&k!=='d'?Math.sin(i*2+f.t*60)*2:0))/2)*2,z,z)}
  const x=x0+(x1-x0)*p,y=y0+(y1-y0)*p;ctx.globalAlpha=1;ctx.fillStyle=B.l;for(let j=0;j<4;j++)ctx.fillRect(Math.round((x+Math.cos(a)*j*2)/2)*2,Math.round((y+Math.sin(a)*j*2)/2)*2-1,2,4);ctx.restore()}})}
function clPum(e,k,big){const B=CLB[k],P={c:B.c,l:B.l,d:B.d,w:'#ffffff',k:B.d},x=e.x+(e.pl||0),y=e.y-lH(e)*.12;RZ.chispas(x,y,big?22:9,P,big?80:42);RZ.onda(x,y,big?64:26,P);if(k==='d')RZ.brillo(x,y,big?64:34,P)}
function clExp(x,y){const P={c:'#ff7a2a',l:'#ffd84a',d:'#c8301a',w:'#ffffff',k:'#5a1408'};RZ.chispas(x,y,26,P,120);RZ.onda(x,y,96,P);RZ.fx(.42,p=>{const R=46*Math.sin(Math.min(1,p*1.6)*1.57);for(let i=0;i<46;i++){const a=i*2.4,r=R*Math.sqrt(i/46),z=p>.55?(i%3?0:4):i%3?6:8;if(!z)continue;ctx.fillStyle=r<R*.4?P.w:r<R*.7?P.l:i%2?P.c:P.d;RZ.b(x+Math.cos(a)*r-z/2,y+Math.sin(a)*r*.85-z/2-p*8,z)}})}
/* ---- turno ---- */
/* A (hasta 3 balas): su clip regresa al cuadro del fogonazo por cada bala. U (6): un tiro cada 7 cuadros */
const CLT={a:17/24,dt:.42,u:16/24,ud:7/24};
function clDispara(i,id,L,and){const S=hs(id);CLD.run={i,id,L,and,n:0,x:{L:L.length,n:0,p:'',e:null},z:0};for(const e of foes)e.clh=0;S.m=and?3:1;S.t=and?0:Math.max(0,CLT.a-.72);S.f=1;S.cb=null;S.hk=99}
function clTick(){const R=CLD.run;if(!R)return;const S=hs(R.id);if(S.m!==(R.and?3:1)){const v=R.and&&R.n<R.L.length;CLD.run=null;if(v)return;if(tbOn()&&!R.and&&!clLeft()&&tbFoes().length)clRecarga(R.i,R.id);return}
 S.f=1;S.hk=99;const t=R.and?CLT.u+R.n*CLT.ud:CLT.a;if(R.n<R.L.length&&!R.z&&S.t>=t){const k=R.L[R.n];R.x.n=R.n;
   if(clTiro(R.i,R.id,k,R.x,R.and)){R.x.p=k;R.n++;R.z=R.and?0:1}else{/* ya no hay a quien darle: las que sobran vuelven al tambor */for(;R.n<R.L.length;R.n++){const h=CLD.b.indexOf(null);if(h>=0)CLD.b[h]=R.L[R.n]}}}
 else if(!R.and&&R.n&&R.n<R.L.length&&S.t>=CLT.a+CLT.dt){S.t=CLT.a;R.z=0}}
function clRecarga(i,id){const S=hs(id);S.m=2;S.t=0;S.f=0;S.hk=0;S.cb=()=>{CLD.b=clNew();CLD.sel=[];CLD.rec=0;const f=feet(i);SFX.play('equip');nums.push({x:Math.max(64,f.x+6),y:f.y-84,t:1.3,txt:'¡RECARGA!',c:'#ffc93f',big:1});RZ.chispas(f.x+14,f.y-34,10,{c:'#ffc93f',l:'#fff3b0',d:'#c8861a',w:'#fff'},40)}}
/* cierra su turno igual que cualquier accion (equipo, Torre, Titanes) */
function clFin(id,k){twAct(id);eqAct(id,k);TB.ph='act';TB.t=0;TB.k=k;ttUse(id,k);tbUI(1)}
function clAct(sel){const id='claude',i=s.team.indexOf(id);if(!tbOn()||TB.ph!=='hero'||TB.cur!==id||i<0)return;TB.na=(TB.na||0)+1;
 if(CLD.rec||!clLeft()){clFin(id,'atk');clRecarga(i,id);return}
 if(!sel.length)sel=CLD.b.map((b,j)=>b?j:-1).filter(j=>j>=0).slice(0,CLB.max);
 const and=sel.length===6;if(!and)sel=sel.slice(0,CLB.max);const L=sel.map(j=>CLD.b[j]);for(const j of sel)CLD.b[j]=null;CLD.sel=[];if(and){CLD.rec=1;ovU=i;cutStart(i,id,'¡Andanada!')}
 const f=feet(i),C=clCombo(L),n=and?'Andanada':L.map(k=>CLB[k].n).join(' + ');nums.push({x:Math.max(f.x,8+n.length*7.5),y:f.y-118,t:1.7,txt:n,c:RD[id].c,big:2});if(C.length)nums.push({x:Math.max(f.x,8+C[0].length*6),y:f.y-94,t:1.7,txt:C.join(' · '),c:'#fff'});
 clFin(id,and?'ult':'atk');clDispara(i,id,L,and)}
{const r0=tbReset;tbReset=function(){const r=r0.apply(this,arguments);CLD.b=clNew();CLD.sel=[];CLD.rec=0;CLD.run=null;return r};
 const d0=tbDo;tbDo=function(k){if(TB.cur!=='claude'||TB.ph!=='hero'||k==='tm')return d0.apply(this,arguments);return clAct(s.auto?[]:CLD.sel.slice())};
 const a0=tbAuto;tbAuto=function(){return TB.cur==='claude'?tmAuto('claude')?tbDo('tm'):tbDo('atk'):a0.apply(this,arguments)};
 const x0=lxTick;lxTick=function(dt){x0(dt);clTick()};
 /* despues de la Andanada su turno se va en recargar, solo */
 const k0=tbTick;tbTick=function(dt){const r=k0.apply(this,arguments);if(tbOn()&&TB.ph==='hero'&&TB.cur==='claude'&&CLD.rec&&TB.t>.45)clAct([]);return r};
 const l0=skList;skList=function(id){if(id!=='claude')return l0(id);const L=l0(id).filter(q=>q.cl==='t');return[
  {ic:'cl_f',cl:'b',n:'Tambor',tag:'Hasta 3 balas por turno',d:'No tiene básico, habilidad ni Ultimate: tiene 6 balas a la vista y tú eliges cuáles dispara y en qué orden. Fuego quema 2 turnos. Hielo retrasa al enemigo. Rebote salta a otros 2. Dorada siempre es crítica. Al acabarse, el monito recarga gratis con balas nuevas.'},
  {ic:'cl_h',cl:'s',n:'Combos',tag:'Salen del orden',d:'Hielo y luego Fuego: explosión a todos. Fuego y luego Hielo: aturde. Fuego o Hielo y luego Rebote: el rebote lleva ese efecto. Dorada al final de 3 o más: tiro de gracia, 50% más de daño.'},
  {ic:'cl_d',cl:'u',n:'Andanada',tag:'Con el tambor lleno',d:'Dispara las 6 balas en el orden que elijas, con 10% más de daño. Su siguiente turno lo gasta en recargar.'},...L]};
 const i0=skIco;skIco=function(cv,k){if(!/^cl_/.test(k))return i0(cv,k);const t=document.createElement('canvas');clIco(t,k[3]);cv.width=cv.height=48;const g=cv.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(t,8,2,32,44)};
 const h0=skillsEl&&nuBat;nuBat=function(){h0();if(tbOn()){const i=s.team.indexOf('claude'),w=i>=0&&skillsEl.querySelectorAll('.skw')[i];if(w){const u=(clLeft()/6*100).toFixed(0)+'%';if(w.style.getPropertyValue('--u')!==u)w.style.setProperty('--u',u)}}}}
/* sin turnos (Mazmorra, Boveda y Horda): dispara sola y su boton suelta la Andanada */
LMX.claude={sk:(i,id)=>LMX.claude.u(i,id),u:(i,id)=>{if(!tbFoes().length)return;ovU=i;cutStart(i,id,'¡Andanada!');clDispara(i,id,clNew(),1)}};LRT.claude=16;LR_C.claude='#ffc93f';PFX.claude='px_dakota_a';ULB.claude='6 balas';
/* ---- menu: el tambor ---- */
{const f0=nuFan;nuFan=function(mi,id){const on=id==='claude';mi.classList.toggle('cldr',on);if(!on)return f0.apply(this,arguments);
  if(CLD.rec||!clLeft()){mi.innerHTML='<b class="clm">Recarga…</b>';return true}
  const S=CLD.sel,L=S.map(j=>CLD.b[j]),C=clCombo(L),n=S.length,full=clLeft()===6,tm=tmBtn(id);
  mi.innerHTML=`<div class="clw">${CLD.b.map((k,j)=>{const a=(j*60-90)*Math.PI/180,x=74+Math.cos(a)*50,y=74+Math.sin(a)*50,o=S.indexOf(j);return `<button data-cl="${j}" class="${k?'':'no'}${o>=0?' on':''}" ${k?'':'disabled'} style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px" aria-label="${k?'Bala de '+CLB[k].n:'Vacía'}">${k?`<canvas data-b="${k}"></canvas>`:''}${o>=0?`<em>${o+1}</em>`:''}</button>`}).join('')}<button data-cl="go" class="clgo" ${n?'':'disabled'}>${n?'¡Fuego!':'Elige'}</button></div>`+
   `<p class="clh">${C.length?C.slice(0,2).join(' + '):n?CLB[L[n-1]].n+': '+CLB[L[n-1]].t:'Hasta 3 balas'}</p>`+(full?`<button data-cl="all" class="clall">${n===6?'¡Andanada!':'Usar las 6'}</button>`:'')+(tm?`<button data-tb="tm" class="cltm" ${/disabled/.test(tm)?'disabled':''}>${TMD[id].n}</button>`:'');
  mi.querySelectorAll('canvas[data-b]').forEach(c=>clIco(c,c.dataset.b));
  {const fw=$('#field').clientWidth||W;mi.style.left=Math.round(Math.min(fw-82,Math.max(82,fw*.42)))+'px';const fh=$('#field').clientHeight||FH,t=parseFloat(mi.style.top)||0;mi.style.top=Math.round(Math.max(210,Math.min(fh-190,t)))+'px'}return true};
 $('#tbmini').addEventListener('click',e=>{const b=e.target.closest('[data-cl]');if(!b||b.disabled||s.auto||TB.ph!=='hero'||TB.cur!=='claude')return;const k=b.dataset.cl,S=CLD.sel;
  if(k==='go'||k==='all'&&S.length===6)return clAct(S.slice());
  if(k==='all'){/* completa las que falten, sin mover las que ya elegiste */for(let j=0;j<6;j++)if(!S.includes(j))S.push(j)}
  else{const j=+k,o=S.indexOf(j);if(o>=0)S.splice(S.length>CLB.max?0:o,S.length>CLB.max?6:1);else if(S.length<CLB.max)S.push(j);else{S.shift();S.push(j)}}
  try{SFX.play('coin')}catch(_){}tbUI(1)})}
/* ---- pelea de prueba: te la presta una pelea en tu etapa, sin recompensas y sin guardar nada ---- */
let CLX=null;
function clProbar(){if(mode!=='farm'||fighting||KBT||APT||RPL||CLX||ALB.on||s.own.claude){toast('Termina la pelea actual primero');return}if(minNo())return;
 CLX={team:s.team.slice()};RPL={st:s.stage,k:s.kills,bf:s.bossFail};const l=Math.max(1,...s.team.map(id=>(s.own[id]||{l:1}).l));s.own.claude={l,c:0,p:0};s.team=['claude',...s.team.filter(id=>id!=='claude')].slice(0,Math.max(1,Math.min(TMX,CLX.team.length)));
 closeSheet();warmHero('claude');buildSkills();for(const id of s.team)HH[id]=hhMax(id);hp=hhSum();s.kills=NEED;s.bossFail=false;foes=[];startBoss();if(mode==='boss')fighting=true;else clVuelve()}
function clVuelve(){if(!CLX)return;s.team=CLX.team;delete s.own.claude;delete HH.claude;CLX=null;if(RPL){s.stage=RPL.st;s.kills=RPL.k;s.bossFail=RPL.bf;RPL=null}buildSkills();hhSync();save();setTab(tab)}
{const e0=endMode;endMode=function(){const r=e0.apply(this,arguments);if(CLX&&mode==='farm'&&!RPL)clVuelve();return r};
 const q0=LAY.sq;LAY.sq=function(){const h=q0.apply(this,arguments);if(s.own.claude||!s.tut.d)return h;return h.replace('<div class="ntrh',`<button class="clb" data-nu="clp"><i style="background-image:url(a/n_claude_p.webp)"></i><span><b>Claude</b><small>Héroe de temporada · pronto en el ranking</small></span><u>Probar</u></button><div class="ntrh`)};
 NUA.clp=()=>clProbar()}
{const c=document.createElement('style');c.textContent=`
#tbmini.cldr{width:148px;margin-left:-74px;gap:3px}
#tbmini.cldr button{position:relative;min-width:0;max-width:none;min-height:0;margin:0;padding:0;border:0;pointer-events:auto;justify-content:center}#tbmini.cldr button::before{content:none!important}
.clw{position:relative;width:148px;height:148px;border-radius:50%;background:radial-gradient(#5b4a35 0 26%,#8c7a60 27% 92%,#6a5a44 93%);border:3px solid #17110a;box-sizing:border-box;box-shadow:inset 0 3px 0 #b8a482,0 3px 0 #17110a66}
#tbmini.cldr .clw>button{position:absolute;width:44px;height:44px;margin:-25px 0 0 -25px;border:3px solid #17110a;border-radius:50%;background:#fff4dc;box-shadow:inset 0 -3px 0 #dcc69a;display:grid;place-items:center;opacity:1;box-sizing:border-box}
#tbmini.cldr .clw>button.no{background:#2c2218;box-shadow:inset 0 3px 0 #17110a}#tbmini.cldr .clw>button.on{background:#ffc93f;box-shadow:inset 0 -3px 0 #d98f1c,0 0 0 2.5px #fff}
.clw canvas{width:21px;height:29px;image-rendering:pixelated;display:block}.clw em{position:absolute;right:-6px;top:-7px;width:19px;height:19px;border:2.5px solid #17110a;border-radius:50%;background:#e8452f;color:#fff;font:400 13px/18px "Lilita One",sans-serif;text-align:center;box-sizing:content-box}
#tbmini.cldr .clw>.clgo{left:71px;top:71px;width:50px;height:50px;background:#e8452f;box-shadow:inset 0 -3px 0 #a8281a;color:#fff;font:400 13px/1 "Lilita One",sans-serif}#tbmini.cldr .clw>.clgo:disabled{background:#8c806c;box-shadow:none}
.clh,.clm{margin:0;max-width:170px;font:400 13px/1.05 "Lilita One",sans-serif;color:#fff;text-align:center;text-shadow:-1.5px 0 #17110a,1.5px 0 #17110a,0 -1.5px #17110a,0 1.5px #17110a,-1.2px -1.2px #17110a,1.2px 1.2px #17110a,-1.2px 1.2px #17110a,1.2px -1.2px #17110a}
#tbmini.cldr>button{height:34px;padding:0 14px 2px;border:3px solid #17110a;border-radius:11px;background:#ffc93f;box-shadow:inset 0 -3px 0 #d98f1c;color:#17110a;text-shadow:none;font:400 14px/1 "Lilita One",sans-serif}
.clb{display:flex;align-items:center;gap:10px;width:calc(100% - 20px);margin:8px 10px 0;padding:6px 10px;border:3px solid #17110a;border-radius:14px;background:#ffc93f;box-shadow:inset 0 -3px 0 #d98f1c;color:#17110a;text-align:left;font-family:"Lilita One",Fredoka,sans-serif}
.clb i{flex:none;width:44px;height:44px;border:2.5px solid #17110a;border-radius:10px;background:#3a62b8 center/cover no-repeat;image-rendering:pixelated}.clb span{flex:1;min-width:0}.clb b{display:block;font-weight:400;font-size:18px;line-height:1}.clb small{font:600 12px/1.1 Fredoka,sans-serif}.clb u{flex:none;text-decoration:none;padding:7px 12px 9px;border:2.5px solid #17110a;border-radius:10px;background:#fff4dc;box-shadow:inset 0 -3px 0 #dcc69a;font-size:15px}
/* titulo HÉROES: azul plateado con un brillo que cruza de izquierda a derecha */
.hti{position:relative;display:block;width:max-content;margin:0 0 3px;font:400 clamp(23px,7vw,30px)/1 "Lilita One",Fredoka,sans-serif;letter-spacing:.06em;color:#17110a;-webkit-text-stroke:7px #17110a;paint-order:stroke;filter:drop-shadow(0 3px 0 #17110a88)}
.hti::after{content:attr(data-t);position:absolute;left:0;top:0;-webkit-text-stroke:0;color:transparent;background:linear-gradient(105deg,#fff0 40%,#fff 46%,#fff 54%,#fff0 60%) 130% 0/250% 100% no-repeat,linear-gradient(#f6fbff 8%,#b9d6f4 44%,#5f93d6 52%,#a9cdf2 78%,#e6f3ff);-webkit-background-clip:text;background-clip:text;animation:htib 2.6s linear infinite}
@keyframes htib{0%{background-position:130% 0,0 0}60%,100%{background-position:-40% 0,0 0}}
.nfn:has(.hti) .nfr{display:none}
.lph{display:inline-block;margin:-1px -3px;padding:1px 5px;border-radius:5px;color:#12264a;text-shadow:none;background:linear-gradient(105deg,#fff0 40%,#fff 50%,#fff0 60%) 130% 0/250% 100% no-repeat,linear-gradient(#eef7ff,#9cc4ee 55%,#cfe5fb);animation:htib 2.6s linear infinite}
@media (prefers-reduced-motion:reduce){.hti::after,.lph{animation:none}}`;document.head.appendChild(c)}
