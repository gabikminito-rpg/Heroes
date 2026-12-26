/* ===== EFECTOS EN BATALLA, PARTE 2 (fx_kit/estados2.js) =====
   UR, LR, Limited, Plus y Claude, y los efectos de los enemigos desde el capitulo 20 de la Campaña. Usa lo de estados.js. */
Object.assign(EFN,{jui:.5,tor:.3,flo:.25,mal:.3,moj:.3,ven:.18,venM:5,frg:.6,dor:.25,fur:.5,ref:.8,reb:1.2,met:2,emp:.6,esp:.4,
 /* enemigos: probabilidad de poner su efecto y lo que hace cada uno */
 en:.35,enE:.5,enJ:.6,venH:.035,deb:EFN.deb,debH:.25,rob:.06,furR:.15});
Object.assign(STI,{ven:{n:'Veneno',c:'#9fe05a'},flo:{n:'Flotando',c:'#a8c8ff'},mal:{n:'Maldito',c:'#c08aff'},moj:{n:'Mojado',c:'#5ab8ff'},dor:{n:'Dormido',c:'#9fd0ff'},esp:{n:'Protección',c:'#7fc8ff'},inm:{n:'Inmune',c:'#fff0a0'},ref:{n:'Reflejo',c:'#d8e8ff'},mud:{n:'Silencio',c:'#e0b0ff'},deb:{n:'Debilitada',c:'#c8a08a'},hir:{n:'Herida',c:'#ff7a9a'},fur:{n:'Furia',c:'#ff5a3a'}});
Object.assign(EFI,{ven:['..#####..','.#######.','.#..#..#.','.#..#..#.','.#######.','..##.##..','..#####..','..#.#.#..','.........'],
 flo:['....#....','...###...','..#####..','.#######.','....#....','...###...','..#####..','.#######.','.........'],
 mal:['.........','.##...##.','#..#.#..#','#.##.##.#','.##...##.','.........','..#####..','.#.....#.','.........'],
 moj:['....#....','....#....','...###...','..#####..','.#######.','.#######.','.##.####.','..#####..','.........'],
 dor:['.........','.#####...','....#....','...#.....','..#..###.','.#####.#.','......#..','.....###.','.........'],
 esp:['.#######.','.#######.','.##...##.','.##...##.','.##...##.','.###.###.','..#####..','...###...','....#....'],
 inm:['....#....','....#....','...###...','.#######.','..#####..','..#####..','.###.###.','.#.....#.','.........'],
 ref:['..#####..','.#....##.','.#...#.#.','.#..#..#.','.#.#...#.','.##....#.','..#####..','....#....','...###...'],
 mud:['.........','..#####..','.#######.','.#.#.#.#.','.##.#.##.','.#.#.#.#.','.#######.','..#####..','.........'],
 deb:['...###...','...###...','...###...','...###...','.#######.','..#####..','...###...','....#....','.........'],
 hir:['.........','.##..##..','####.####','###.#####','####.####','.##.####.','..##.##..','...#.#...','.........'],
 fur:['....#....','...##....','...###...','..####.#.','.#######.','.#######.','.##.#.##.','..#...#..','.........']});
{const d0=stDesc;stDesc=function(k,n){const t=n>0?' · '+n+' t':'',x={ven:'pierde vida en cada turno; se junta hasta '+EFN.venM+' veces',flo:'recibe '+efPc(EFN.flo)+' más de daño'+t,mal:'pega '+efPc(EFN.mal)+' menos'+t,moj:'los rayos le pegan '+efPc(EFN.moj)+' más'+t,dor:'pierde turnos hasta que la golpeen'+t,esp:'recibe menos daño'+t,inm:'no le ponen efectos malos'+t,ref:'regresa parte del golpe',mud:'no puede poner efectos'+t,deb:'pega '+efPc(EFN.debH)+' menos'+t,hir:'solo se cura la mitad'+t,fur:'pega más en cada ronda'}[k];return x||d0(k,n)}}
{const f0=stOf;stOf=x=>{const L=f0(x);if(tbIsH(x)){const o=evOn()&&EVS[x];if(o)for(const k of['ven','deb','hir'])if(o[k]>0)L.push([k,o[k]])}else if(x&&x.fu>0)L.push(['fur',0]);return L}}
EFMAL.push('ven','deb','hir');
/* ---- herramientas ---- */
const efAll=f=>efViv().forEach(f),efFuerte=()=>tbFoes().reduce((m,e)=>!m||e.hp>m.hp?e:m,null);
function efCura(id,p){if(!hhAlive(id))return;const g=Math.min(hhMax(id)-HH[id],hhMax(id)*p*(1+(eqTot(id).heal||0)/100)*(evOn()&&EVS[id]&&EVS[id].hir>0?.5:1));if(!(g>=1))return;HH[id]+=g;hp=hhSum();BST.hl+=g;hbLab(id,'+'+fmt(g),'#7fe3a8')}
function efVen(e,id,m,ca){if(!tbOn()||e.dead||e.vault)return;if(!ca&&Math.random()>efPr(id,EFN.deb)){efLab(e,'FALLÓ','#cfd6e6');return}const E=e.ef||(e.ef={}),a=E.ven;E.ven={n:3+haDu(),m:Math.min(EFN.venM,(a?a.m:0)+m),d:Math.max(a?a.d:0,stDmg(id)*EFN.ven),id};efLab(e,'¡VENENO x'+E.ven.m+'!',STI.ven.c,'ven')}
function efDor(e,id){if(!e||e.dead)return;if(!lOk(e)){efDel(e,EFN.jefe);return}if(Math.random()>efPr(id,EFN.ctl)){efLab(e,'FALLÓ','#cfd6e6');return}ef(e,'dor',2);if(e.ef&&e.ef.dor)e.ef.dor.na=TB.na}
/* sangrado que se junta (Rider): hasta 3 veces */
const efSanJ=(e,id)=>{const b=Math.round(stDmg(id)*EFN.bld*2);e.bdd=Math.min(b*3,(e.bld>0&&e.bby===id?e.bdd:0)+b);e.bld=2+haDu();e.bby=id;efLab(e,'¡SANGRADO!','#ff3a4a','bld')};
const efPrT=k=>efAll(h=>{hbLab(h,k,'#8fe8ff','pri');if(tbGet(h)!=null)TB.av[h]=tbGet(h)*EFN.cafe});
const RAYO=new Set(['tama','thordis','centella','chispa']);
/* a cada enemigo que toco, cuando ya no le pega mas en esa accion */
const EFF={apolonia:{sk:efQuema},morgana:{sk:(e,id)=>ef(e,'mal',2,id)},nova:{ult:(e,id)=>ef(e,'rot',2,id)},ancla:{ult:efMark},zumbi:{sk:(e,id)=>efVen(e,id,2),ult:(e,id)=>efVen(e,id,2)},
 ola:{sk:(e,id)=>ef(e,'moj',2,id),ult:(e,id)=>ef(e,'moj',2,id)},centella:{sk:(e,id)=>ef(e,'ele',2,id)},atena:{sk:e=>efPlata(e),ult:e=>efPlata(e)},lubu:{sk:(e,id)=>ef(e,'rot',2,id)},kagura:{sk:(e,id)=>ef(e,'ceg',2,id)},
 dakota:{sk:efMark},hiedra:{sk:(e,id)=>efVen(e,id,2)},aramis:{sk:efSangra},sakura:{sk:(e,id)=>{efSangra(e,id);if(e===efFuerte())efDor(e,id)}},rider:{sk:efSanJ},
 chilena:{sk:(e,id)=>{const o=tbFoes().filter(q=>q!==e).sort((a,b)=>b.hp-a.hp)[0];if(!o)return;const x0=e.x,y0=e.y-20;fx.push({k:'cb',t:.28,T:.28,d:f=>{const u=1-f.t/f.T,x=x0+(o.x-x0)*u,y=y0+(o.y-20-y0)*u-Math.sin(u*Math.PI)*34;ctx.globalAlpha=1;lPx(x,y,'#17110a',9);lPx(x,y,'#ffffff',6);lPx(x,y,'#17110a',2)}});LX(.28,()=>{if(o.dead)return;shk=Math.max(shk,.4);pxImp(o,'#ffffff',5);efLab(o,'¡REBOTE!','#ffffff');efDa(o,stDmg(id)*EFN.reb,id)})}},
 ovillo:{sk:e=>{const o=tbFoes().filter(q=>q!==e).sort((a,b)=>b.hp-a.hp)[0];if(o){ef(e,'cos',2);ef(o,'cos',2)}},ult:e=>{if(tbFoes().length>1)ef(e,'cos',2)}},
 astra:{sk:(e,id)=>{if(!(e.n0>0))return;const x=e.x;fx.push({k:'cb',t:.3,T:.3,d:f=>{const u=1-f.t/f.T;ctx.globalAlpha=1;for(let i=0;i<9;i++)lPx(x+(1-u)*70+i*5,e.y-20-(1-u)*130-i*9,i<2?'#fff':i<5?'#ffd23f':'#b48cff',8-i*.6)}});LX(.3,()=>{if(e.dead)return;shk=Math.max(shk,.7);pxImp(e,'#ffd23f',8);efLab(e,'¡METEORO!','#ffd23f');efDa(e,stDmg(id)*EFN.met,id)})}}};
/* veneno que se junta con cada golpe */
const EFG={miel:(e,id)=>efVen(e,id,1)};
/* a ella o al equipo: [segundo, que hace] */
const EFQ2={cipria:{sk:[.9,id=>{const e=tbFoes().reduce((m,q)=>!m||(q.atk||0)>(m.atk||0)?q:m,null);if(e)lStun(e,'¡ENCANTADO!','#ffb0d8')}]},merengue:{sk:[.9,()=>efPrT('¡AZÚCAR!')]},
 mei:{sk:[1,id=>hb(id,'esq',3)],ult:[2.6,id=>hb(id,'esq',3)]},carmin:{sk:[1,id=>efCura(id,.15)],ult:[3,id=>efCura(id,.25)]},melodia:{sk:[.9,id=>tbFoes().forEach(e=>ef(e,'mud',1,id))]},
 tala:{sk:[.8,()=>{const h=efViv().sort((a,b)=>HH[a]/hhMax(a)-HH[b]/hhMax(b))[0];if(h)hb(h,'esp',2,{p:.5})}]},
 bigotes:{sk:[.9,()=>{const q=h=>EFMAL.filter(k=>EVS[h]&&EVS[h][k]>0).length,h=efViv().sort((a,b)=>q(b)-q(a))[0];if(h&&q(h)){for(const k of EFMAL)EVS[h][k]=0;hbLab(h,'¡LIMPIA!','#bff5ff')}}]},
 estoque:{sk:[1.1,id=>hb(id,'ctr',99,{cr:1})]},atena:{sk:[1.3,()=>efAll(h=>hb(h,'esp',2,{p:.25}))]},kagura:{sk:[1.5,id=>hb(id,'ref',99)]},solenne:{sk:[.9,()=>efAll(h=>{for(const k of EFMAL)if(EVS[h])EVS[h][k]=0;hb(h,'inm',2)})]},
 aramis:{sk:[.75,id=>{let k=0;efAll(h=>{if(h===id||h==='claude')return;const t=.18*k++;LX(t,()=>{if(!tbFoes().length||hs(h).m)return;const S=hs(h);S.m=1;S.t=0;S.f=0;hbLab(h,'¡TODAS PARA UNA!','#ffd23f')})})}]},
 pixie:{sk:[.8,()=>{const D=[h=>hb(h,'sol',2),h=>hb(h,'reg',2),h=>hb(h,'esq',3),h=>hb(h,'inm',2)];const f=D[Math.floor(Math.random()*D.length)];efAll(f)}]},lupa:{sk:[1,id=>hb(id,'esq',3)]},hoplita:{sk:[.8,id=>{hb(id,'prov',99);hb(id,'ctr',99)}]},
 mary:{sk:[1.2,()=>efLimpia(EFMAL,9)]},rider:{sk:[1.5,id=>{if(foes.some(e=>!e.dead&&e.bld>0))efCura(id,.12)}],ult:[3,id=>efCura(id,.2)]},lana:{sk:[.9,id=>{efAll(h=>hb(h,'reg',2));efDor(efFuerte(),id)}]},brisa:{sk:[1.4,()=>efPrT('¡VIENTO A FAVOR!')],ult:[3,()=>efPrT('¡VIENTO A FAVOR!')]},brigid:{sk:[2,id=>hb(id,'ctr',99)]}};
for(const L of[Object.keys(EFF),Object.keys(EFG),Object.keys(EFQ2),'thordis,adama,cosmo,patina,ola,tala,chilena,hiedra,lienza,astra,ovillo,zenobia,susanoa,garra'.split(',')])for(const id of L)EFK.add(id);
{const m0=ESH.mio,d0=ESH.dur,M=new Set('thordis,cipria,adama,cosmo,morgana,nova,miel,melodia,chilena,ola,tala,zumbi,lienza,centella,lubu,kagura,hiedra,sakura,patina,lana,astra,ovillo'.split(',')),D=new Set('apolonia,cosmo,morgana,miel,melodia,ola,zumbi,centella,lubu,kagura,dakota,hiedra,aramis,sakura,lupa,ancla,rider,solenne,lana,atena,tala'.split(','));ESH.mio=id=>m0(id)||M.has(id);ESH.dur=id=>d0(id)||D.has(id)}
{LMX.cosmo.sk=(i,id)=>lrOne(id,{H:[.7],fin:e=>{lStun(e,'¡FLOTA!','#a8c8ff');ef(e,'flo',2,id)}})}
/* Zenobia busca al que mas daño ha hecho */
const efPeor=()=>tbFoes().reduce((m,e)=>(e.dhe||0)>(m?m.dhe||0:0)?e:m,null);
efObj=id=>id==='zenobia'&&TB.k==='sk'?efPeor():null;
/* ---- golpes a enemigos ---- */
{const h0=hit;hit=function(e,d,crit){if(EFX||!tbOn()||!e||e.dead||e.inv||e.tw)return h0(e,d,crit);const by=hitBy||(TB.ph==='act'&&tbIsH(TB.cur)?TB.cur:null),ac=TB.ph==='act'&&by&&by===TB.cur,k=ac?TB.k:'',E=e.ef;
  if(ac&&e.efa!==TB.na){e.efa=TB.na;e.n0=efNum(e);e.efk=0;e.efd=0}
  if(E){if(E.esp){if(by==='claude'&&crit||by==='cromo'&&k==='sk'){if(e.pfn!==TB.na){e.pfn=TB.na;efLab(e,'¡PERFORA!','#ffa050')}}else d*=1-EFN.esp}
   if(E.flo)d*=1+EFN.flo;if(E.moj&&RAYO.has(by))d*=1+EFN.moj;if(E.dor&&E.dor.na!==TB.na){delete E.dor;d*=1+EFN.dor;efLab(e,'¡DESPIERTA!','#9fd0ff','dor')}}
  if(e.frg&&e.frg!==TB.na){e.frg=0;if(e.stun>0){d*=1+EFN.frg;efLab(e,'¡SE ROMPE EL HIELO!','#bff0ff','slow');pxImp(e,'#bff0ff',7)}}
  if(by){if(by==='zenobia'&&k==='sk'&&e===efPeor()&&e.dhe>0){d*=1+EFN.jui;efLab(e,'¡JUICIO!','#ffd23f')}
   if(by==='susanoa'&&e.bld>0&&!crit&&Math.random()<EFN.tor){crit=true;d*=2}
   if((by==='lubu'||by==='garra')&&HH[by]>0)d*=1+EFN.fur*(1-Math.min(1,HH[by]/hhMax(by)));
   if(TB.ph==='act'&&TB.cur==='aramis'&&by!=='aramis')d*=EFN.emp}
  h0(e,d,crit);if(!ac)return;
  if(e.dead||e.hp<=0){if(by==='centella'&&!TB.xt&&TB.cxr!==TB.rnd){TB.cxr=TB.rnd;TB.xt={id:by,n:1};TB.xf=1;hbLab(by,'¡OTRO TURNO!','#ffe04a','pri')}return}
  if(EFG[by]&&(k==='sk'||k==='ult'))EFG[by](e,by);
  const F=EFF[by]&&EFF[by][k];if(F&&!e.efd){const q=++e.efk,n=TB.na;LX(.5,()=>{if(e.dead||e.efk!==q||e.efd||e.efa!==n)return;e.efd=1;F(e,by)})}}}
/* congelada por Nieves: el siguiente golpe la rompe */
{const l0=lStun;lStun=(e,t,c)=>{const a=e&&e.stun;l0(e,t,c);if(TB.cur==='patina'&&tbOn()&&e&&!e.dead&&e.stun>0&&!a)e.frg=TB.na}}
/* el veneno de Melisa pasa a los demas */
{const k0=kill;kill=function(e){const v=tbOn()&&e.ef&&e.ef.ven&&e.ef.ven.id==='zumbi'&&!e.vps?e.ef.ven:null;k0(e);if(v){e.vps=1;for(const o of foes)if(o!==e&&!o.dead&&!o.dgd&&!o.tw)efVen(o,'zumbi',v.m,1)}}}
{const d0=tbDo;tbDo=function(k){const id=TB.cur,h=TB.ph==='hero',n=TB.na,r=d0.apply(this,arguments);if(h&&tbOn()&&TB.ph==='act'&&TB.cur===id&&TB.k===k&&TB.na!==n){const Q=EFQ2[id]&&EFQ2[id][k];if(Q)LX(Q[0],()=>{if(tbOn()&&hhAlive(id)&&tbFoes().length)Q[1](id)})}return r}}
/* el veneno pega cuando termina el turno del enemigo */
{const t0=tbStart;tbStart=function(){const a=TB.efp;if(a&&!tbIsH(a)&&TB.efvk!==a){TB.efvk=a;const v=a.ef&&a.ef.ven;if(v&&!a.dead&&tbOn()){efLab(a,'¡VENENO!',STI.ven.c,'ven');pxImp(a,STI.ven.c,4);efDa(a,v.d*v.m,v.id)}}return t0.apply(this,arguments)}}
{const p0=tbPick;tbPick=function(){const b=p0();TB.efvk=null;if(!b)return b;if(tbIsH(b)){if(HB[b])delete HB[b].ref;return b}
  const E=b.ef;if(E&&E.dor){b.stun=1;efLab(b,'ZZZ','#9fd0ff','dor');if(--E.dor.n<=0)delete E.dor}
  if(EFEN&&!(b.stun>0))enTurno(b);return b}}
/* Claude: el monito roba una mejora */
{const r0=clRecarga;clRecarga=function(i,id){r0(i,id);if(!tbOn())return;LX(.7,()=>{const e=tbFoes().find(q=>q.ef&&q.ef.esp||q.esh>0||q.fu>0);if(!e)return;efPlata(e);hb(id,'esp',2,{p:.3});hbLab(id,'¡ROBADO!','#ffc93f')})}}
/* ---- golpes a heroinas ---- */
{const e0=eqTake;eqTake=function(id,d){const e=efFoe(),B=HB[id],fo=e&&TB.ph==='foe';if(fo&&e.ef&&e.ef.mal)d*=1-EFN.mal;if(fo&&e.fu>0)d*=1+e.fu;if(B&&B.esp&&tbOn())d*=1-B.esp.p;d=e0(id,d);if(!tbOn()||!(d>0))return d;
  if(TB.efht)d=Math.max(0,Math.min(d,HH[id]-1));
  if(d>=HH[id]&&!TB.mry&&HH[id]>1&&s.team.includes('mary')&&hhAlive('mary')&&s.own.mary){TB.mry=1;d=HH[id]-1;hbLab(id,'¡MILAGRO!','#fff0a0');const i=s.team.indexOf(id),f=feet(i);fx.push({k:'ring',x:f.x,y:f.y-24,r:20,t:.8,c:'#fff0a0'})}
  if(fo){e.dhe=(e.dhe||0)+d;if(B&&B.ref&&B.ref.e!==TB.clk&&d<HH[id]){B.ref.e=TB.clk;LX(.12,()=>{if(e.dead)return;hbLab(id,'¡REFLEJA!',0,'ref');pxImp(e,'#d8e8ff',5);efDa(e,stDmg(id)*EFN.ref,id)})}
   if(EFEN&&d<HH[id])enPone(e,id)}
  return d}}
/* inmunes y enemigos en silencio: no se quedan los efectos */
const efGuarda=(f,mu)=>{const I=s.team.filter(h=>h&&HB[h]&&HB[h].inm);if(!mu&&!I.length)return f();const b=JSON.parse(JSON.stringify(EVS)),r=f();for(const k of mu?s.team:I){if(b[k])EVS[k]=b[k];else delete EVS[k];if(!mu)hbLab(k,'¡INMUNE!',0,'inm')}return r};
{const v0=evHitHeroes;evHitHeroes=function(e){const a=arguments;return efGuarda(()=>v0.apply(this,a),!!(e.ef&&e.ef.mud))}}
{const c0=crSt;crSt=function(j){const h=s.team[j];if(HB[h]&&HB[h].inm){hbLab(h,'¡INMUNE!',0,'inm');return}const e=efFoe();if(e&&e.ef&&(e.ef.mud||e.ef.sil))return;return c0.apply(this,arguments)}}
{const d0=dmgRoll;dmgRoll=function(id,m){const r=d0(id,m);if(evOn()&&EVS[id]&&EVS[id].deb>0)r[0]*=1-EFN.debH;return r}}
{const r0=tbReset;tbReset=function(){const a=EFEN;EFEN=mode==='boss'&&!EVB&&!TTN&&!CRB&&!MUB&&!KBT&&!APT&&!HC&&!TWA&&!DFV&&s.stage>190?Math.min(4,Math.floor((Math.ceil(s.stage/10)-20)/10)+1):0;if(a||EFEN)for(const k in EVS)delete EVS[k];TB.mry=0;TB.cxr=0;TB.efvk=null;TB.efht=0;return r0.apply(this,arguments)}}
/* ===== ENEMIGOS =====  EFEN: 1 = capitulos 20 a 29, 2 = 30 a 39, 3 = 40 a 49, 4 = 50 a 60 */
const ENP=[null,['brn','ven','slow'],['vul','hir'],['mud','rob'],['brn','ven','slow','vul','hir','mud','rob']],ENJ=[null,['deb'],['stun'],['deb','rob'],['deb','stun']];
const ENTX={brn:['¡QUEMADA!','#ff8a3d',2],ven:['¡ENVENENADA!','#9fe05a',3],slow:['¡LENTA!','#8fe0ff',2],vul:['¡DEFENSA ROTA!','#ff5a6e',2],hir:['¡HERIDA!','#ff7a9a',2],mud:['¡SILENCIADA!','#e0b0ff',1],deb:['¡DEBILITADA!','#c8a08a',2],stun:['¡ATURDIDA!','#b07aff',1]};
const enTipo=e=>{if(e.en)return e.en;const i=Math.max(0,foes.indexOf(e)),J=efJefe(e),P=J?ENJ[EFEN]:ENP[EFEN],n=EFEN===4&&!J?2:1,o=[];for(let k=0;k<n;k++)o.push(P[(s.stage+i+k*3)%P.length]);return e.en=J?P.slice():[...new Set(o)]};
function enPone(e,id){if(e.ef&&(e.ef.sil||e.ef.mud))return;if(e.enk!==TB.clk){e.enk=TB.clk;e.enh={}}if(e.enh[id])return;e.enh[id]=1;const J=efJefe(e),L=enTipo(e),k=L[Math.floor(Math.random()*L.length)];if(Math.random()>(J?EFN.enJ*(k==='stun'?.6:1):e.elite?EFN.enE:EFN.en))return;
  if(k==='rob'){const g=e.max*EFN.rob*(J?.4:1);if(e.ef&&e.ef.sel||e.hp>=e.max)return;e.hp=Math.min(e.max,e.hp+g);efLab(e,'¡ROBA VIDA!','#7fe3a8');return}
  if(HB[id]&&HB[id].inm){hbLab(id,'¡INMUNE!',0,'inm');return}
  if(Math.random()*100<Math.min(60,eqTot(id).res||0)){hbLab(id,'¡RESISTE!','#cfe8ff');return}
  const X=ENTX[k],o=EVS[id]||(EVS[id]={});if(k==='mud'){TB.cd=TB.cd||{};TB.cd[id]=Math.min(9,Math.max(1,TB.cd[id]||0)+1)/* su habilidad espera un turno mas */}else if(k==='ven'){o.ven=Math.max(o.ven||0,X[2]);o.venM=Math.min(3,(o.venM||0)+1)}else o[k]=Math.max(o[k]||0,X[2]);hbLab(id,X[0],X[1],k)}
function enTurno(e){const J=efJefe(e);e.ent=(e.ent||0)+1;const esc=()=>{ef(e,'esp',2)};
  if(!J){if(e.elite&&EFEN>=2&&e.ent===1)esc();return}
  if(EFEN===2&&e.ent%3===1)esc();
  if(EFEN===3&&e.ent%3===0){let q=0;if(e.ef)for(const k in e.ef)if(k!=='esp'){efQuita(e,k);q=1}for(const k of['bld','brn','mk'])if(e[k]>0){e[k]=0;q=1}if(q)efLab(e,'¡SE LIMPIA!','#bff5ff')}
  if(EFEN===4){const f=Math.min(1,EFN.furR*(TB.rnd-1));if(f>(e.fu||0)&&TB.rnd!==e.fur){e.fur=TB.rnd;e.fu=f;efLab(e,'¡FURIA +'+Math.round(f*100)+'%!',0,'fur')}}}
{const v0=evHT;evHT=function(id){if(!EFEN)return v0(id);const o=EVS[id];if(!o)return false;const j=s.team.indexOf(id);TB.efht=1;try{if(o.ven>0){o.ven--;hbLab(id,'¡VENENO!',0,'ven');squadHit(hhMax(id)*EFN.venH*(o.venM||1),j);if(!o.ven)o.venM=0}else o.venM=0;for(const k of['deb','hir'])if(o[k]>0)o[k]--;return v0(id)}finally{TB.efht=0}}}
/* ---- textos ---- */
{const P=q=>'('+efPc(q)+' de acierto)',C=P(EFN.ctl),D=P(EFN.deb),CT=' puede fallar '+C+'; a los jefes solo los retrasa.';
 const X={thordis:['Aturdir'+CT,'300% + aturde'],zenobia:['Juicio: busca al enemigo que más daño te ha hecho y le pega '+efPc(EFN.jui)+' más.','240% + juicio'],cipria:['Encanta al enemigo que más pega '+C+': no ataca en su siguiente turno; a los jefes solo los retrasa.','Cura 15% + encanta'],
 apolonia:['Los quema 2 turnos.','2 golpes + quema'],adama:['Atrapar'+CT,'Daño + atrapa'],susanoa:['Tormenta: contra enemigos que sangran tiene '+efPc(EFN.tor)+' más de crítico.','2 cortes + tormenta'],merengue:['Azúcar: el siguiente turno de todas llega antes.','Cura 15% + rapidez'],
 cosmo:['Flota: pierde su turno '+C+' y recibe '+efPc(EFN.flo)+' más de daño 2 turnos.','220% + flota'],morgana:['Lo maldice 2 turnos '+D+': pega '+efPc(EFN.mal)+' menos.','Marca + maldición'],nova:['Su Ultimate rompe la defensa de todos 2 turnos '+D+'.','300% de daño'],mei:['Danza: esquiva el siguiente golpe. También con su Ultimate.','2 golpes + esquiva'],
 carmin:['Roba vida: se cura 15%; con su Ultimate, 25%.','240% + roba vida'],miel:['Cada piquete envenena '+D+'; se junta hasta '+EFN.venM+' veces.','3 piquetes + veneno'],melodia:['Silencia a todos 1 turno '+D+': no pueden poner efectos.','Cura 15% + silencio'],ancla:['Su Ultimate marca a todos.','Marca +30%'],
 chilena:['Rebota a otro enemigo con '+efPc(EFN.reb)+' de daño. Aturdir'+CT,'300% + aturde + rebota'],ola:['Moja 2 turnos '+D+': los rayos le pegan '+efPc(EFN.moj)+' más. Congelar'+CT,'Congela + moja'],tala:['Un espíritu cuida a la heroína con menos vida: recibe 50% menos de daño 2 turnos. Aturdir'+CT,'Aturde + protege'],
 bigotes:['Le quita todos los efectos malos a la heroína que tenga más.','Cura 15% + limpia'],zumbi:['Envenena '+D+'. Si el enemigo cae, el veneno pasa a los demás.','2 piquetes + veneno'],estoque:['Contraataque: hasta su siguiente turno devuelve los golpes con crítico.','2 estocadas + contraataque'],
 lienza:['A los jefes solo los retrasa.','Jala + aturde'],centella:['Electriza 2 turnos '+D+'. Si derrota a alguien, juega otra vez (1 vez por ronda).','3 golpes + electriza'],dakota:['Lo marca 2 turnos: recibe +30% de daño.','Lazo + marca'],solenne:['Quita los efectos malos y nadie los recibe durante 2 turnos.','Cura 19% + inmunidad'],
 hiedra:['Lo envenena. Atrapar'+CT,'Atrapa + veneno'],aramis:['Lo hace sangrar 2 turnos y las demás atacan con ella ('+efPc(EFN.emp)+' de su daño básico).','2 golpes + ataque en equipo'],sakura:['Los hace sangrar y puede dormir al más fuerte '+C+': pierde turnos hasta que lo golpeen.','3 pétalos + sangra + duerme'],
 pixie:['Además un deseo al azar para todas: crítico, regeneración, esquivar o inmunidad.','Escudo + deseo'],patina:['El hielo se rompe con el siguiente golpe: '+efPc(EFN.frg)+' más de daño. Congelar'+CT,'Congela + se rompe'],lupa:['Ella esquiva el siguiente golpe.','Marca + esquiva'],hoplita:['Provoca y contraataca hasta su siguiente turno.','Escudo + provoca + contraataque'],
 lana:['Todas se curan '+efPc(EFN.reg)+' por turno 2 turnos y duerme al más fuerte '+C+'; a los jefes solo los retrasa.','Cura 22% + duerme'],brisa:['El siguiente turno de todas llega antes. También con su Ultimate.','3 remolinos + prisa'],astra:['Si ya tenía un efecto, le cae un meteoro de '+efPc(EFN.met)+'. Aturdir'+CT,'420% + aturde + meteoro'],
 garra:['Furia: pega más mientras menos vida tenga, hasta '+efPc(EFN.fur)+'.','3 golpes + quema + furia'],ovillo:['Lo une con otro 2 turnos: '+efPc(EFN.cos)+' del daño de uno le llega al otro. Amarrar'+CT,'2 latigazos + amarra + une'],brigid:['Contraataque: hasta su siguiente turno devuelve los golpes.','3 estocadas + contraataque']};
 for(const id in X){const q=NSK[id];if(!q){console.error('sin NSK',id);continue}q.d+=' '+X[id][0];SKEF[id]=X[id][0];q.lb=X[id][1]}
 /* las que no tienen NSK (su Habilidad sale del tipo) */
 const Y={atena:'Quita escudos y mejoras. Todas reciben 25% menos de daño 2 turnos.',lubu:'Rompe defensas 2 turnos '+D+'. Pega más mientras menos vida tenga, hasta '+efPc(EFN.fur)+'.',kagura:'Ciega 2 turnos '+D+': pueden fallar sus golpes. Hasta su siguiente turno refleja los golpes.',mary:'Quita todos los efectos malos del equipo. Una vez por pelea evita que alguien caiga.',rider:'Hace sangrar y se junta hasta 3 veces. Si hay enemigos sangrando, se cura 12%; con su Ultimate, 20%.'};
 const l0=skList;skList=function(id){const L=l0(id),q=L.find(z=>z.cl==='s');if(q&&SKEF[id]&&skinOn(id)&&!q.d.includes(SKEF[id]))q.d+=' '+SKEF[id];if(q&&Y[id]&&!q.y2){q.d+=' '+Y[id];q.y2=1}
  if(id==='claude'&&L[0]&&!L[0].y2){L[0].d=L[0].d.replace('Dorada siempre es crítica.','Dorada siempre es crítica e ignora escudos.').replace(/$/,' Al recargar, el monito le roba una mejora a un enemigo.');L[0].y2=1}return L}}
/* fin estados2.js */
