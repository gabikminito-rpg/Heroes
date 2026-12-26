// usa el tomo de cada una de las 72 en una pelea y mira que haga lo que dice: node prueba_tomos.js parte de nivel
const D='/home/claude/heroes/',P=require(D+'enemigos_kit/balance/modos/pelea.js'),PF=require(D+'enemigos_kit/balance/modos/perfiles.js');
const[,,parte,de,lv]=process.argv,g=P.nuevo({}),{E,s}=g;let mal=0;
const paso=E("(n)=>{for(let k=0;k<n;k++){HSTOP=0;USM=0;hstop=0;update(1/25)}}");
E(`window.__v=(id)=>{const H={},t=tbFoes()[0]||{};for(const h of s.team)H[h]={hp:HH[h],uc:TB.uc[h]||0,cd:(TB.cd||{})[h]||0,av:tbGet(h),hb:Object.assign({},HB[h]),ev:Object.assign({},EVS[h])};
 return{H,x:TB.tx||{},tn:TB.tn&&TB.tn.id,xt:TB.xt&&TB.xt.n,xq:(TB.xq||[]).length,TBU,f:tbFoes().map(e=>({hp:e.hp,stun:e.stun||0,slp:e.slp||0,brn:e.brn||0,bld:e.bld||0,v8:!!e.v8,b8:!!e.b8,av:tbGet(e),e:JSON.stringify([e.ven,e.vens,e.efs,e.ef,e.mal,e.ceg,e.bai,e.pes,e.cos])}))}}`);
const V=(a,b,T)=>{const hs=Object.keys(a.H),som=f=>hs.some(h=>f(a.H[h],b.H[h])),tod=f=>hs.every(h=>f(a.H[h],b.H[h])),fo=f=>b.f.some((x,i)=>f(a.f[i]||{},x));const sube=som((x,y)=>y.hp>x.hp+1);
 const C={cura:()=>tod((x,y)=>y.hp>x.hp),uni:()=>sube,yo:()=>sube,rep:()=>sube,reb:()=>sube,reg:()=>tod((x,y)=>y.hb.reg),esc:()=>tod((x,y)=>y.hb.esp),inm:()=>tod((x,y)=>y.hb.inm),ref:()=>tod((x,y)=>y.hb.ref),ctr:()=>tod((x,y)=>y.hb.ctr),esq:()=>tod((x,y)=>y.hb.esq),limp:()=>tod((x,y)=>!y.ev.slow&&!y.ev.bld),fin:()=>b.x.fin>0,aut:()=>b.x.aut>0,pro:()=>!!b.tn,fue:()=>!!b.x.fue,cri:()=>!!b.x.cri,sk2:()=>!!b.x.sk2,ul2:()=>!!b.x.ul2,vida:()=>!!b.x.vid,inv:()=>!!b.x.inv,
 ulti:()=>som((x,y)=>y.uc>x.uc),lle:()=>som((x,y)=>y.uc>=b.TBU),cd:()=>tod((x,y)=>!y.cd),pri:()=>som((x,y)=>x.av!=null&&y.av<x.av),xt:()=>b.xt>(a.xt||0),alia:()=>b.xq>a.xq,dob:()=>b.xq>a.xq&&b.xt>(a.xt||0),
 dan:()=>fo((x,y)=>y.hp<x.hp),uno:()=>fo((x,y)=>y.hp<x.hp),ven2:()=>fo((x,y)=>y.hp<x.hp),bom:()=>fo((x,y)=>y.b8),que:()=>fo((x,y)=>y.brn),san:()=>fo((x,y)=>y.bld),vul:()=>fo((x,y)=>y.v8),stun:()=>fo((x,y)=>y.stun>0),dor:()=>fo((x,y)=>y.stun>0&&y.slp),ret:()=>fo((x,y)=>y.av>x.av),rob:()=>true,sue:()=>true,reg2:()=>true};
 return T.map(q=>[q[0],C[q[0]]?C[q[0]]():fo((x,y)=>y.e!==x.e)])};
E('T7K').filter((k,i)=>i%de==parte).forEach(k=>{const n0=g.err.length,p=Object.assign({},PF['c40 LIM']),r=['centella','mary','rider'].filter(x=>x!==k);p.tm=[k,r[0],r[1]];p.tomo=+lv;P.perfil(g,p);s.auto=false;s.stage=300;
 s.tit={d:E('today()'),n:0,w:{},b:{}};E('ttStart')('garra');P.arr(E);s.auto=false;let i=0,ok=false;
 for(;i<400;i++){paso(5);g.reloj(200);if(E('TB.ph')==='hero'){if(E('TB.cur')===k&&E('TB.rnd')>=1){ok=true;break}E("tbDo('atk')")}}
 if(!ok){console.log(k,'NO LLEGÓ SU TURNO',E('TB.ph'),E('String(TB.cur)'));mal++;return}
 E(`for(const h of s.team){HH[h]=hhMax(h)*(h==='${k}'?.3:.45);EVS[h]={slow:2,bld:2};TB.cd[h]=2;TB.uc[h]=0}hp=hhSum();TB.cd['${k}']=0`);const a=E('window.__v()');
 let r0;try{E('tmUse()')}catch(e){r0=String(e.stack).slice(0,200)}const T=E(`T72['${k}'].t[1]`),fr=Math.round((1.17+T.length*.45+.75)*25);let b=null,ho=[];for(let q=0;q<fr;q++){paso(1);if(q>30&&E('TB.ph')!=='foe')b=E('window.__v()')}
 const R=V(a,b,T),M=R.filter(x=>!x[1]).map(x=>x[0]);s.auto=true;let v=0;for(let q=0;q<140&&!E('!TTN||TTN.done');q++){paso(25);g.reloj(1000)}
 if(E('TTN&&!TTN.done')){E('foes[0].hp=1;foes[0].z&&(foes[0].z.g=0)');for(let q=0;q<60&&E('TTN&&!TTN.done');q++){paso(25);g.reloj(1000)}}for(let q=0;q<4;q++)g.reloj(1000);
 const er=g.err.slice(n0);if(M.length||r0||er.length){mal++;console.log('MAL',k,M.join(','),r0||'',er[0]||'',M.length?JSON.stringify([a.f,b.f]).slice(0,300):'')}else console.log('ok',k,T.map(x=>x[0]).join('+'))});
console.log('parte',parte,'malas',mal);process.exit(0)
