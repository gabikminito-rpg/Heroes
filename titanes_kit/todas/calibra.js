// ajusta vida y ataque de cada titan: juega en AUTO con los equipos del capitulo donde despierta hasta que la pelea dure lo que se quiere
// node calibra.js parte de cuantas vueltas  (necesita jsdom en NODE_PATH)
const D='/home/claude/heroes/',P=require(D+'enemigos_kit/balance/modos/pelea.js'),PF=require(D+'enemigos_kit/balance/modos/perfiles.js'),fs=require('fs');
const[,,parte,de,vu,solo]=process.argv;const g=P.nuevo({}),{E}=g,CH=E('T7CH'),cv=(L,c)=>E(`t7Cv(${L},${c})`);
const C=[10,15,20,30,40,50,60],META={R:7.5,SR:8,SSR:8.5,UR:9,LR:10,LIM:11};let ini={};try{ini=JSON.parse(fs.readFileSync(__dirname+'/cal.json'))}catch(e){}
const ids=(solo?solo.split(','):E('T7K')).filter((k,i)=>i%de==parte);
for(const k of ids){const c=CH[k],p=C.reduce((a,b)=>Math.abs(b-c)<Math.abs(a-c)?b:a),b0=E(`TTML['${k}']||[1,1]`),fh=cv('T7HP',p)/cv('T7HP',c)/b0[0],fa=cv('T7AT',p)/cv('T7AT',c)/b0[1],me=META[E(`RD['${k}'].r`)];
  let m=ini[k]?ini[k].m:[1,1],best=null,inf='';
  for(let v=0;v<+vu;v++){const q=[];for(const pf of['c'+p+' LR','c'+p+' LIM'])for(let r=0;r<2;r++){P.perfil(g,PF[pf]);g.s.ug=g.s.ug||{};g.s.ug['tt_'+k]=1;const x=P.titan(g,k,1,0,[fh*m[0],fa*m[1]]);if(x.err)throw new Error(k+x.err);q.push(x)}
    const rn=q.map(x=>x.win?x.r:Math.min(40,x.r/Math.max(.15,x.q))),rr=Math.exp(rn.reduce((a,x)=>a+Math.log(x),0)/q.length),mn=q.reduce((a,x)=>a+(x.win?x.mn:-.25*(1-x.q)),0)/q.length,w=q.filter(x=>x.win).length;
    const sc=Math.abs(Math.log(rr/me))+Math.abs(mn-.42)*1.6+(4-w)*.5;if(!best||sc<best.sc)best={sc,m:m.slice(),rr:+rr.toFixed(1),mn:+mn.toFixed(2),w,p};inf=q.map(x=>(x.win?'G':'p')+x.r).join(' ');
    if(sc<.14)break;m=[Math.max(.12,Math.min(6,m[0]*Math.pow(me/rr,.8))),Math.max(.15,Math.min(5,m[1]*Math.max(.55,Math.min(1.5,1+(mn-.42)*1.1))))]}
  console.log(JSON.stringify([k,{m:best.m.map(x=>+x.toFixed(3)),rr:best.rr,mn:best.mn,w:best.w,p,sc:+best.sc.toFixed(2)}]))}
if(g.err.length)console.log('ERR',g.err.slice(0,2));process.exit(0)
