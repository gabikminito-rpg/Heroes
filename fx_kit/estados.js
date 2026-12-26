/* ===== EFECTOS EN BATALLA (fx_kit/estados.js) =====
   Primera parte: las 37 heroinas R, SR y SSR. Solo en peleas por turnos.
   EFN: numeros para ajustar. e.ef = efectos del enemigo, HB[id] = efectos de la heroina ({clave:{n:turnos,...}}).
   Los que ya existian (aturdir, congelar, quemar, sangrar, marca, arenga, escudo) siguen con su propio codigo. */
const EFN={ctl:.85,deb:.95,/* acierto: perder turno y los demas; lo que suman estrellas y nivel de la habilidad sale de haAci */
 jefe:.3,/* a los jefes, en vez de perder turno, se les retrasa esta parte */
 rot:.2,dom:.3,ceg:.4,cegJ:.2,ele:.25,cos:.3,bai:.35,conf:.5,color:.15,bomba:2.5,brn:.25,bld:.25,
 prisa:.6,cafe:.75,sol:.12,reg:.03,ctr:1.2,prov:.6,pes:.7};
const HB={};let EFX=0;
Object.assign(STI,{pri:{n:'Prisa',c:'#8fe8ff'},prov:{n:'Provoca',c:'#ff8a5a'},ele:{n:'Electrizado',c:'#cfa4ff'},conf:{n:'Confundido',c:'#ffb0e0'},ceg:{n:'Cegado',c:'#b8c0d0'},cos:{n:'Cosido',c:'#ff7a8a'},esq:{n:'Esquiva',c:'#8ff0b0'},reg:{n:'Regenera',c:'#5fe3a1'},sol:{n:'Sol',c:'#ffd84a'},pes:{n:'Pesado',c:'#8ab8ff'},sil:{n:'Ensordecido',c:'#c0a0a8'},rot:{n:'Defensa rota',c:'#ff9a6a'},sel:{n:'Sellado',c:'#cfa4f4'},ctr:{n:'Contraataque',c:'#ffb84a'},bai:{n:'Bailando',c:'#ff9ad0'},bom:{n:'Bomba',c:'#e8c070'},dom:{n:'Domado',c:'#d8b48a'}});
/* iconos en pixeles, 9x9 */
const EFI={pri:['#...#....','##..##...','###.###..','#######..','########.','#######..','###.###..','##..##...','#...#....'],
 prov:['...###...','...###...','...###...','...###...','...###...','.........','...###...','...###...','.........'],
 ele:['....###..','...###...','..###....','.######..','....##...','...##....','..##.....','..#......','.........'],
 conf:['..####...','.##..##..','.....##..','....##...','...##....','...##....','.........','...##....','...##....'],
 ceg:['.........','#......#.','.#....#..','..####...','.##..##..','########.','..#..#...','.#....#..','.........'],
 cos:['##....##.','##....##.','.##..##..','..####...','...##....','..####...','.##..##..','##....##.','##....##.'],
 esq:['...#.....','..##.....','.#######.','..##...#.','...#..##.','.##..#...','.#...##..','.#######.','.....##..'],
 reg:['.........','...###...','...###...','.#######.','.#######.','.#######.','...###...','...###...','.........'],
 sol:['....#....','.#.....#.','...###...','..#####..','#.#####.#','..#####..','...###...','.#.....#.','....#....'],
 pes:['...###...','...#.#...','..#####..','.#######.','.#######.','#########','#########','#########','.........'],
 sil:['...##...#','..###..#.','#####.#..','#####....','####.#...','##.####..','.#..###..','#....##..','.........'],
 rot:['#########','##..#..##','##.##..##','##..#..##','.#.##..#.','.##.#.##.','..#.##.#.','...#.##..','....#....'],
 sel:['..#####..','.##...##.','.#..##.#.','.#.##..#.','.#..##.#.','.##...##.','..#####..','.#######.','.........'],
 ctr:['..#####..','.##...##.','##.....#.','#........','#...#....','##.##....','.######..','..##.....','...#.....'],
 bai:['...#####.','...#...#.','...#...#.','...#...#.','...#...#.','.###.###.','####.###.','.##...#..','.........'],
 bom:['......##.','.....#...','....#....','..####...','.######..','.######..','.######..','..####...','.........'],
 dom:['.##...##.','.##...##.','.........','##.....##','##.###.##','..#####..','.#######.','.##...##.','.........']};
{const g0=stG;stG=function(g,k,x,y,z){const B=EFI[k];if(!B)return g0(g,k,x,y,z);const D=STI[k],r=z*.22;g.save();g.translate(x,y);
  g.fillStyle='#17110a';g.beginPath();g.roundRect?g.roundRect(0,0,z,z,r):g.rect(0,0,z,z);g.fill();g.fillStyle=D.c;g.beginPath();g.roundRect?g.roundRect(z*.09,z*.09,z*.82,z*.82,r*.7):g.rect(z*.09,z*.09,z*.82,z*.82);g.fill();
  const u=z*.7/9,o=z*.15;g.fillStyle='#17110a';B.forEach((l,j)=>{for(let i=0;i<l.length;i++)if(l[i]==='#')g.fillRect(o+i*u,o+j*u,u+.05,u+.05)});g.restore()}}
const efPc=q=>Math.round(q*100)+'%';
{const d0=stDesc;stDesc=function(k,n){if(!EFI[k])return d0(k,n);const t=n>0?' · '+n+' t':'';return({pri:'su siguiente turno llega antes',prov:'los enemigos le pegan a ella',ele:efPc(EFN.ele)+' del daño que recibe salta a otro'+t,conf:efPc(EFN.conf)+' de pegarle a los suyos'+t,ceg:'puede fallar sus golpes'+t,cos:efPc(EFN.cos)+' de su daño le llega a los otros cosidos'+t,esq:'evita el siguiente golpe',reg:'cura '+efPc(EFN.reg)+' de su vida cada turno'+t,sol:'+'+efPc(EFN.sol)+' de crítico'+t,pes:'es más lento'+t,sil:'no puede poner efectos'+t,rot:'recibe más daño'+t,sel:'no se puede curar'+t,ctr:'devuelve cada golpe',bai:efPc(EFN.bai)+' de perder su turno'+t,bom:'explota al llegar a 0'+t,dom:'-'+efPc(EFN.dom)+' de daño'+t})[k]||''}}
{const f0=stOf;stOf=x=>{const L=f0(x),o=tbIsH(x)?HB[x]:x&&x.ef;if(o)for(const k in o)if(o[k])L.push([k,o[k].n>50?0:o[k].n]);/* congelado ya dice que pierde turno */if(!tbIsH(x)&&x.stun>0&&x.slow>0){const i=L.findIndex(q=>q[0]==='stun');if(i>=0)L.splice(i,1)}return L}}
/* ---- avisos en la pelea: etiqueta chiquita con su icono; si salen varias juntas se acomodan una sobre otra ---- */
const EFT={},efTop=e=>e.hbF>=FRM-2?e.hbY:e.y-lH(e);
function efChip(key,x,y,txt,c,k){const L=(EFT[key]||[]).filter(q=>q.f.t>0&&fx.includes(q.f));if(L.some(q=>q.txt===txt&&q.f.t>.5))return;let j=0;while(L.some(q=>q.j===j))j++;
  const f={k:'cb',t:1.35,T:1.35,d:f=>{const el=f.T-f.t,p=el<.1?.6+.7*(el/.1):el<.2?1.3-.3*((el-.1)/.1):1,z=13;ctx.save();ctx.globalAlpha=Math.min(1,f.t*4);ctx.font='400 11px "Lilita One",sans-serif';const w=ctx.measureText(txt).width+(k?z+4:0)+8,cx=Math.max(w/2+3,Math.min(W-w/2-3,x)),cy=Math.max(74,y-j*18);
    ctx.translate(Math.round(cx),Math.round(cy));ctx.scale(p,p);ctx.fillStyle='#17110aee';ctx.beginPath();ctx.roundRect?ctx.roundRect(-w/2,-8,w,16,5):ctx.rect(-w/2,-8,w,16);ctx.fill();ctx.strokeStyle=c;ctx.lineWidth=1.5;ctx.stroke();
    if(k)stG(ctx,k,-w/2+2,-z/2,z);ctx.fillStyle='#fff';ctx.textAlign='left';ctx.textBaseline='middle';ctx.fillText(txt,-w/2+4+(k?z+2:0),.5);ctx.restore();ctx.textAlign='left';ctx.textBaseline='alphabetic'}};
  L.push({f,j,txt});EFT[key]=L;fx.push(f)}
const efLim=t=>{t=t.replace(/[¡!]/g,'');return t[0]+t.slice(1).toLowerCase()};
let EFQ=0;const efLab=(e,txt,c,k)=>efChip(e.efq||(e.efq='e'+(++EFQ)),e.x+(e.pl||0),efTop(e)-26,efLim(txt),c||STI[k].c,k);
const hbLab=(id,txt,c,k)=>{const i=s.team.indexOf(id);if(i<0)return;const f=feet(i);efChip(id,f.x+58,f.y-40,efLim(txt),c||STI[k].c,k)};
/* ---- poner ---- */
const efMio=id=>EFK.has(id);
const efPr=(id,p)=>Math.min(.97,p+haAci(id));/* siempre queda algo de fallo */
const efJefe=e=>!!(e.boss||e.dg);
function ef(e,k,n,id,o){if(!tbOn()||!e||e.dead||e.dgd||e.vault)return false;if(id&&Math.random()>efPr(id,EFN.deb)){efLab(e,'FALLÓ','#cfd6e6');return false}
  if(k!=='bom')n+=haDu();const E=e.ef||(e.ef={}),a=E[k];E[k]=Object.assign(a||{},{n:Math.max(n,a?a.n:0),id},o||{});if(k==='rot')E[k].m=Math.min(2,((a&&a.m)||0)+1);if(k==='sel')E[k].h=e.hp;if(k==='pes'&&!a){e.tsp0=tbEs(e);e.tsp=e.tsp0*EFN.pes}
  efLab(e,'¡'+STI[k].n.toUpperCase()+'!',0,k);return true}
function hb(id,k,n,o){if(!tbOn()||!id||!RD[id]||!hhAlive(id))return;if(n<50&&k!=='esq')n+=haDu();const E=HB[id]||(HB[id]={});E[k]=Object.assign({n},o||{});hbLab(id,'¡'+STI[k].n.toUpperCase()+'!',0,k)}
function efQuita(e,k){if(e.ef&&e.ef[k]){if(k==='pes'&&e.tsp0){e.tsp=e.tsp0;e.tsp0=0}delete e.ef[k]}}
const efViv=()=>s.team.filter(h=>h&&RD[h]&&hhAlive(h));
/* quita efectos malos: L = cuales, m = cuantos por heroina */
const EFMAL=['stun','slp','brn','bld','vul','slow'];
function efLimpia(L,m){let q=0;for(const h of efViv()){const o=EVS[h];if(!o)continue;let c=0;for(const k of L)if(o[k]>0&&c<m){o[k]=0;c++}if(c){q=1;hbLab(h,'¡LIMPIA!','#bff5ff')}}return q}
/* perder turno: puede fallar; al jefe se le retrasa */
{const l0=lStun;lStun=(e,t,c)=>{const id=TB.cur;if(!tbOn()||!tbIsH(id)||!efMio(id))return l0(e,t,c);if(!e||e.dead)return;
  if(lOk(e)){if(Math.random()<=efPr(id,EFN.ctl)){e.stun=1;efLab(e,t,c,/CONG/.test(t)?'slow':'stun')}else{e.slow=0;efLab(e,'FALLÓ','#cfd6e6')}return}
  if(e.vault||e.cap){efLab(e,'RESISTE','#cfd6e6');return}
  e.slow=0;tbSet(e,(tbGet(e)||0)+EFN.jefe*1e4/tbSpd(e));efLab(e,'¡RETRASADO!','#a8c8ff')}}
/* ---- cuentas: los efectos bajan cuando su dueño termina su turno ---- */
function efBaja(x){if(!x)return;const h=tbIsH(x),E=h?HB[x]:x.ef;if(!E)return;for(const k in E){if(['pri','prov','ctr','bom','ref','dor'].includes(k))continue;if(--E[k].n<=0){if(h)delete E[k];else efQuita(x,k)}}}
{const p0=tbPick;tbPick=function(){const a=TB.efp;TB.efp=null;if(a)efBaja(a);const b=p0();if(!b)return b;TB.efp=b;
  if(tbIsH(b)){const E=HB[b];if(E){delete E.pri;delete E.prov;delete E.ctr;if(E.reg&&hhAlive(b)&&HH[b]<hhMax(b)){const g=Math.min(hhMax(b)-HH[b],hhMax(b)*EFN.reg);HH[b]+=g;hp=hhSum();BST.hl+=g;hbLab(b,'+'+fmt(g),'#7fe3a8')}}return b}
  for(const o of [b]){const E=o.ef;if(!E)break;
    if(E.bom&&--E.bom.n<=0){o.brn=1;o.bnd=E.bom.d;o.bnby=E.bom.id;o.bmt=1;delete E.bom}
    if(E.bai&&!(o.stun>0)&&Math.random()<EFN.bai){if(efJefe(o)){tbSet(o,(tbGet(o)||0)+EFN.jefe*1e4/tbSpd(o));efLab(o,'¡BAILA!',0,'bai')}else{o.stun=1;efLab(o,'¡BAILA!',0,'bai')}}}
  /* la marca baja con el turno de quien la puso; si ya cayó, con el del marcado */
  if(b.mk>0&&b.mkb&&!(s.team.includes(b.mkb)&&hhAlive(b.mkb)))b.mk--;
  return b}}
{const r0=tbReset;tbReset=function(){for(const k in HB)delete HB[k];for(const k in EFT)delete EFT[k];TB.efp=null;return r0.apply(this,arguments)}}
/* ---- golpes a enemigos: defensa rota, colores, electrizado y cosido ---- */
const efNum=e=>stOf(e).length;
{const h0=hit;hit=function(e,d,crit){if(EFX||!tbOn()||!e||e.dead||e.inv||e.tw)return h0(e,d,crit);const by=hitBy||(TB.ph==='act'&&tbIsH(TB.cur)?TB.cur:null),E=e.ef,sk=TB.ph==='act'&&TB.k==='sk'&&by===TB.cur;
  if(E&&E.rot)d*=1+EFN.rot*(E.rot.m||1);if(sk&&by==='paleta')d*=1+EFN.color*efNum(e);
  const esc=e.esc;if(sk&&by==='cromo'&&esc>0){e.esc=0;efLab(e,'¡PERFORA!','#ffa050')}
  h0(e,d,crit);if(sk&&by==='cromo'&&esc>0)e.esc=esc;
  if(!E||TB.ph!=='act'||!by)return;const c=foes.filter(o=>o!==e&&!o.dead&&!o.inv&&!o.tw&&!o.hid);if(!c.length)return;
  if(E.ele){const o=c[Math.floor(Math.random()*c.length)],x0=e.x,y0=e.y-24;fx.push({k:'cb',t:.22,T:.22,d:f=>{ctx.globalAlpha=1;for(let i=0;i<=16;i++){const u=i/16;lPx(x0+(o.x-x0)*u,y0+(o.y-24-y0)*u+Math.sin(i*2.3+f.t*60)*6,i%3?'#cfa4ff':'#ffffff',3)}}});efDa(o,d*EFN.ele,by)}
  if(E.cos)for(const o of c)if(o.ef&&o.ef.cos)efDa(o,d*EFN.cos,by)}}
function efDa(o,d,by){EFX++;try{hitBy=by;hit(o,d,false)}finally{EFX--}}
/* la marca de Estela pasa a otro */
{const k0=kill;kill=function(e){const p=tbOn()&&e.mk>0&&e.mkb==='estela'&&!e.mkp;k0(e);if(p){e.mkp=1;const o=foes.filter(q=>q!==e&&!q.dead&&!q.dgd&&!q.tw&&!(q.mk>0)).sort((a,b)=>b.hp-a.hp)[0];if(o){o.mk=e.mk;o.mkb='estela';efLab(o,'¡MARCADO!','#ffd23f','mk')}}}}
/* ---- golpes a heroinas: provocar, cegar, domar, esquivar y contraataque ---- */
const efProv=()=>s.team.findIndex(h=>h&&HB[h]&&HB[h].prov&&hhAlive(h));
const efFoe=()=>tbOn()&&TB.cur&&typeof TB.cur==='object'&&!TB.cur.dead?TB.cur:null;
{const t0=tbLn;tbLn=function(e){const c=e.ef&&e.ef.conf;if(c&&Math.random()<EFN.conf){const L=tbFoes().filter(o=>o!==e),o=L.length?L[Math.floor(Math.random()*L.length)]:e;efLab(e,L.length?'¡LE PEGA A LOS SUYOS!':'¡SE PEGA SOLO!',0,'conf');TB.t=-.7;
    LX(.35,()=>{if(o.dead)return;pxImp(o,'#ffb0e0',6);shk=Math.max(shk,.4);efDa(o,c.d,c.id)});return}
  t0(e);const L=e.ln,q=efProv();if(L&&q>=0&&L.i!==q){L.i=q;const f=feet(q);if(!L.rg){L.tx=f.x+44+e.r;L.ty=f.y-(e.sl?30:GB[gbId(e)].m.dh/2)}}};
 const s0=squadHit;squadHit=function(d,ti){const e=efFoe(),q=e?efProv():-1;if(q>=0&&ti!==q){ti=q;d*=EFN.prov}return s0(d,ti)};
 const e0=eqTake;eqTake=function(id,d){const e=efFoe();if(!e||TB.ph!=='foe')return e0(id,d);const E=e.ef||{},B=HB[id];
  if(E.ceg&&Math.random()<(efJefe(e)?EFN.cegJ:EFN.ceg)){hbLab(id,'¡FALLA!','#cfd6e6');return 0}
  if(B&&B.esq){delete B.esq;hbLab(id,'¡ESQUIVA!',0,'esq');return 0}
  if(E.dom)d*=1-EFN.dom;d=e0(id,d);
  if(d>0&&d<HH[id]&&B&&B.ctr&&B.ctr.e!==TB.clk){B.ctr.e=TB.clk;LX(.12,()=>{if(e.dead||!hhAlive(id))return;hbLab(id,'¡CONTRAATACA!',0,'ctr');pxImp(e,LR_C[id]||'#fff',6);hitBy=id;hit(e,stDmg(id)*EFN.ctr*(B.ctr&&B.ctr.cr?2:1),!!(B.ctr&&B.ctr.cr))})}
  return d}}
/* ensordecido: sus golpes no ponen efectos */
{const v0=evHitHeroes;evHitHeroes=function(e){if(!(e.ef&&e.ef.sil))return v0.apply(this,arguments);const b=JSON.stringify(EVS);v0.apply(this,arguments);for(const k in EVS)delete EVS[k];Object.assign(EVS,JSON.parse(b))}}
{const d0=dmgRoll;dmgRoll=function(id,m){const r=d0(id,m),b=HB[id]&&HB[id].sol;if(b&&!r[1]&&Math.random()<EFN.sol){r[1]=true;r[0]*=2+.05*cpC(id)+pkSum('cdmg',id)}return r}}
{const t0=lxTick;lxTick=function(dt){if(tbOn())for(const e of foes){const q=e.ef&&e.ef.sel;if(!q||e.dead)continue;if(e.hp>q.h+1){e.hp=q.h;if(T-(q.t||0)>1){q.t=T;efLab(e,'SIN CURA',0,'sel')}}else q.h=e.hp}t0(dt)}}
/* iconos sobre los enemigos: mas grandes, con los turnos que quedan */
stEnDraw=function(){if(!tbOn())return;for(const e of foes){e.stR=null;if(e.dead||!(e.hbF>=FRM-1))continue;const L=stOf(e).slice(0,6);if(!L.length)continue;const z=14,gp=2,w=L.length*(z+gp)-gp,x0=Math.max(2,Math.min(W-w-2,Math.round(e.hbX-w/2))),y0=Math.round(e.hbY-z-3);
  ctx.save();ctx.font='400 9px "Lilita One",sans-serif';ctx.textAlign='center';ctx.textBaseline='alphabetic';ctx.lineWidth=2.5;ctx.lineJoin='round';ctx.strokeStyle='#17110a';L.forEach(([k,n],j)=>{const x=x0+j*(z+gp);stG(ctx,k,x,y0,z);if(n>0){ctx.strokeText(n,x+z-1,y0+z+1);ctx.fillStyle='#fff';ctx.fillText(n,x+z-1,y0+z+1)}});ctx.restore();e.stR=[x0-8,y0-10,w+16,z+18]}};
{const c=document.createElement('style');c.textContent='#skills .skst{min-height:16px}#skills .skst img{width:16px;height:16px;image-rendering:auto}';document.head.appendChild(c)}
/* ---- que hace cada heroina ---- */
const efQuema=(e,id)=>{e.brn=2+haDu();e.bnd=Math.round(stDmg(id)*EFN.brn*2);e.bnby=id;efLab(e,'¡QUEMADURA!','#ff8a3d','brn')},
 efSangra=(e,id)=>{e.bld=2+haDu();e.bdd=Math.round(stDmg(id)*EFN.bld*2);e.bby=id;efLab(e,'¡SANGRADO!','#ff3a4a','bld')},
 efDel=(e,q)=>{tbSet(e,(tbGet(e)||0)+(q||.6)*1e4/tbSpd(e));efLab(e,'¡RETRASADO!','#a8c8ff')},
 efMark=(e,id)=>{e.mk=2+haDu();e.mkb=id;e.mkp=0;efLab(e,'¡MARCADO! +30%','#ffd23f','mk')},
 efPlata=e=>{let q=0;for(const k of['esc','esh','era'])if(e[k]>0){e[k]=0;q=1}if(e.ef&&e.ef.esp){delete e.ef.esp;q=1}if(e.fu>0){e.fu=0;q=1}if(q)efLab(e,'¡SIN MEJORAS!','#e8f0ff')};
const EFSK={/* a un enemigo, al terminar la Habilidad */
 kiko:efMark,yuzu:lrFrz,brasa:lrFrz,coral:lrFrz,hogaza:urStun,
 sora:(e,id)=>{efDel(e);ef(e,'pes',2,id)},anzuelo:e=>{lPull([e],feet(0).x+90,.5);efDel(e)},clic:(e,id)=>{efDel(e);ef(e,'ceg',2,id)},faro:(e,id)=>{efDel(e);ef(e,'ceg',2,id)},
 cronia:e=>{efDel(e);let q=0;if(e.ef)for(const k in e.ef){if(k!=='bom'){e.ef[k].n++;q=1}}for(const k of['brn','bld','mk'])if(e[k]>0){e[k]++;q=1}if(q)efLab(e,'¡+1 TURNO!','#ffd890')},
 roxy:(e,id)=>{urStun(e);ef(e,'rot',2,id)},tomo:(e,id)=>{efMark(e,id);ef(e,'sel',3,id)},estela:efMark,vesper:efPlata,
 arcana:(e,id)=>{efMark(e,id);const L=['brn','bld','dom','ceg','rot','pes'],k=L[Math.floor(Math.random()*L.length)];k==='brn'?efQuema(e,id):k==='bld'?efSangra(e,id):ef(e,k,2,id)},
 disco:(e,id)=>ef(e,'bai',2,id),flecha:efSangra,chispa:efQuema,circa:(e,id)=>{urStun(e);ef(e,'dom',2,id)},
 reloja:(e,id)=>{efDel(e);ef(e,'bom',2,id,{d:Math.round(stDmg(id)*EFN.bomba)})},
 aguja:(e,id)=>{const o=tbFoes().filter(q=>q!==e&&!q.dead).sort((a,b)=>b.hp-a.hp)[0];if(o){ef(e,'cos',2);ef(o,'cos',2)}},
 pip:(e,id)=>efPrisa(id),dojo:(e,id)=>hb(id,'ctr',99)};
const efPrisa=id=>{hb(id,'pri',99);TB.av[id]=(tbGet(id)||0)*EFN.prisa};
const EFMU={/* a cada enemigo que toca */tama:(e,id)=>ef(e,'ele',2,id),rin:(e,id)=>ef(e,'sil',1,id),confeti:(e,id)=>ef(e,'conf',1,id,{d:stDmg(id)*2})};
const EFAL={/* al equipo */nori:id=>hb(id,'prov',99),aurelia:id=>hb(id,'prov',99),flora:()=>efViv().forEach(h=>hb(h,'reg',3)),girasol:()=>efViv().forEach(h=>hb(h,'sol',1)),
 moka:()=>efViv().forEach(h=>{hbLab(h,'¡CAFEÍNA!','#ffc890','pri');if(tbGet(h)!=null)TB.av[h]=tbGet(h)*EFN.cafe}),
 curita:()=>efLimpia(['bld','brn','ven'],3),lumina:()=>efLimpia(EFMAL,1),mariposa:()=>{const h=efViv().sort((a,b)=>HH[a]/hhMax(a)-HH[b]/hhMax(b))[0];if(h)hb(h,'esq',3)},mika:()=>{}};
const EFK=new Set([...Object.keys(EFSK),...Object.keys(EFMU),...Object.keys(EFAL),'cromo','paleta']);
/* mio: a quien si le puede fallar el efecto (las que curan o marcan no fallan) */Object.assign(ESH,{mio:(L=>id=>L.has(id))(new Set('yuzu,brasa,coral,hogaza,sora,clic,faro,roxy,tomo,arcana,disco,circa,tama,rin,confeti,reloja'.split(','))),n:efNum,dur:(L=>id=>L.has(id))(new Set('sora,clic,faro,roxy,tomo,estela,kiko,arcana,disco,flecha,chispa,circa,aguja,tama,rin,confeti,flora,girasol'.split(',')))});
/* tiempos de cada Habilidad (los mismos de antes) */
{const O={pip:{mid:1,H:[.2]},kiko:{mid:1,H:[.75]},yuzu:{mid:1,H:[.6]},sora:{H:[.8]},roxy:{mid:1,H:[.4]},cronia:{H:[.8]},tomo:{mid:1,H:[.9]},brasa:{mid:1,H:[.8]},vesper:{mid:1,H:[.4]},estela:{mid:1,H:[.9]},faro:{mid:1,H:[.4]},dojo:{mid:1,H:[.4]},disco:{mid:1,fps:12,H:[.58,1.25]},hogaza:{mid:1,H:[.45]},arcana:{mid:1,H:[.8]},anzuelo:{mid:1,H:[.5]},flecha:{mid:1,fps:12,H:[.67,1.42]},reloja:{mid:1,H:[.7]},coral:{mid:1,H:[.6]},clic:{mid:1,H:[.6]},aguja:{mid:1,H:[.35,.9]},chispa:{mid:1,H:[.5]},circa:{mid:1,H:[.45]}};
 /* los clones de la Cruzada leen los tiempos del texto de la funcion: se deja el de antes */const tx=(id,f)=>{const a=String(LMX[id].sk);f.toString=()=>a;LMX[id].sk=f};
 for(const id in O)tx(id,(i,h)=>lrOne(h,Object.assign({},O[id],{fin:e=>EFSK[id](e,id)})));
 const pre={brasa:()=>efLimpia(['brn'],1),dojo:id=>LX(.5,()=>hb(id,'ctr',99)),pip:id=>LX(.5,()=>efPrisa(id))};
 /* Pip y Akemi se ponen su efecto aunque el golpe mate */
 for(const id of ['dojo','pip'])tx(id,(i,h)=>{if(!tbFoes().length)return;lrOne(h,O[id]);pre[id](h)});
 {const b=LMX.brasa.sk;tx('brasa',(i,h)=>{b(i,h);LX(.8,pre.brasa)})}
 {const v=LMX.vesper.sk;LMX.vesper.sk=v}
 const l0=lHit;lHit=function(id,e){const r=l0.apply(this,arguments);if(r&&EFMU[id]&&tbOn()&&TB.cur===id&&TB.k==='sk'&&!e.dead)EFMU[id](e,id);return r};
 const n0=nsCast;nsCast=function(i,id){const r=n0(i,id);if(NSN&&EFAL[id]&&tbOn())LX(.35,()=>EFAL[id](id));return r}}
/* ---- textos de la ficha y del letrero ---- */
{NSK.flora.hl=.08;NSK.paleta.c=2;const P=q=>'('+efPc(q)+' de acierto)',C=P(EFN.ctl),D=P(EFN.deb);
 /* SKEF: el efecto extra de cada Habilidad; tambien se agrega a la descripcion de las skins */
 const X={pip:['Prisa: su siguiente turno llega antes.','320% + prisa'],nori:['Provoca: hasta su siguiente turno los enemigos le pegan a ella.','Escudo + provoca'],kiko:['','Marca +30%'],
 yuzu:['Congelar puede fallar '+C+'; a los jefes solo los retrasa.','Daño + congela'],tama:['Electriza 2 turnos '+D+': '+efPc(EFN.ele)+' del daño que recibe salta a otro enemigo.','2 golpes + electriza'],mika:['',''],
 brasa:['Además apaga las quemaduras del equipo. Congelar puede fallar '+C+'; a los jefes solo los retrasa.','Congela + apaga fuego'],flora:['','Cura 8% + regenera'],confeti:['Confunde 1 turno '+D+': puede pegarle a los suyos. No funciona con jefes grandes.','3 pelotas + confunde'],
 girasol:['Sol: +'+efPc(EFN.sol)+' de probabilidad crítica a todas en su siguiente turno.','+25% daño + crítico'],curita:['Quita el sangrado, el veneno y las quemaduras del equipo.','Cura 15% + venda'],hogaza:['Aturdir puede fallar '+C+'; a los jefes solo los retrasa.','Daño + aturde'],
 anzuelo:['','Jala + retrasa'],moka:['Cafeína: el siguiente turno de todas llega antes.','+25% daño + rapidez'],clic:['Ciega 2 turnos '+D+': puede fallar sus golpes.','Retrasa + ciega'],aguja:['Cose al enemigo con otro 2 turnos: '+efPc(EFN.cos)+' del daño de uno le llega al otro.','2 puntadas + cose'],
 chispa:['Quema 2 turnos.','260% + quema'],mariposa:['La heroína con menos vida esquiva el siguiente golpe.','Cura 14% + esquiva'],
 sora:['Lo deja pesado 2 turnos '+D+': es más lento.','Retrasa + pesadez'],rin:['Ensordece 1 turno '+D+': no puede poner efectos.','2 golpes + ensordece'],aurelia:['Provoca: hasta su siguiente turno los enemigos le pegan a ella.','Escudo + provoca'],
 roxy:['Rompe su defensa 2 turnos '+D+': recibe '+efPc(EFN.rot)+' más de daño (se junta 2 veces). Aturdir puede fallar '+C+'; a los jefes solo los retrasa.','Aturde + rompe defensa'],lumina:['Quita 1 efecto malo a cada heroína.','Cura 14% + limpia'],
 cronia:['Alarga 1 turno los efectos que ya tenga.','Retrasa + alarga efectos'],tomo:['Sella 3 turnos '+D+': no se puede curar.','Marca + sella'],vesper:['Quita escudos y mejoras.','240% + quita mejoras'],estela:['Si el marcado cae, la marca pasa a otro.','Marca que se pasa'],
 faro:['Ciega 2 turnos '+D+': puede fallar sus golpes.','Retrasa + ciega'],dojo:['Contraataque: hasta su siguiente turno devuelve los golpes con '+efPc(EFN.ctr)+' de daño.','280% + contraataque'],disco:['Lo pone a bailar 2 turnos '+D+': '+efPc(EFN.bai)+' de perder su turno.','2 golpes + baila'],
 cromo:['Perfora: ignora escudos.','260% + perfora'],arcana:['Le pone además un efecto malo al azar.','Marca + efecto al azar'],flecha:['Lo hace sangrar 2 turnos.','2 flechas + sangra'],reloja:['Le deja una bomba que explota en su segundo turno: '+efPc(EFN.bomba)+' de daño.','Retrasa + bomba'],
 paleta:['Pega '+efPc(EFN.color)+' más por cada efecto que tenga el enemigo.','2 golpes + color'],coral:['Encerrar puede fallar '+C+'; a los jefes solo los retrasa.','Daño + encierra'],circa:['Doma 2 turnos '+D+': pega '+efPc(EFN.dom)+' menos. Aturdir puede fallar '+C+'; a los jefes solo los retrasa.','Aturde + doma']};
 NSK.flora.d='Regadera: cura 8% de la vida del escuadrón y cada heroína se cura '+efPc(EFN.reg)+' de su vida al empezar sus siguientes 3 turnos.';
 for(const id in X){const q=NSK[id];if(!q){console.error('sin NSK',id);continue}if(X[id][0]){q.d+=' '+X[id][0];SKEF[id]=X[id][0]}if(X[id][1])q.lb=X[id][1]}}
/* fin estados.js */
