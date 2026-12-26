// mide a las 72: node mide72.js parte de nivel "perfil" [tonto]  (tonto = AUTO sin seguir el truco). perfil "su" = el del capitulo donde despierta
const D='/home/claude/heroes/',P=require(D+'enemigos_kit/balance/modos/pelea.js'),PF=require(D+'enemigos_kit/balance/modos/perfiles.js');
const[,,parte,de,lv,pf0,tonto,R0]=process.argv,g=P.nuevo({}),{E}=g,CH=E('T7CH'),C=[10,15,20,30,40,50,60],R=+R0||2;if(tonto==='tonto')E('for(const f in T7F)delete T7F[f].auto');
E('T7K').filter((k,i)=>i%de==parte).forEach(k=>{const p=C.filter(x=>x<=CH[k]).pop(),q=[];for(const t of['LR','LIM'])for(let r=0;r<R;r++){P.perfil(g,PF[pf0==='su'?`c${p} ${t}`:pf0]);g.s.ug=g.s.ug||{};g.s.ug['tt_'+k]=1;const x=P.titan(g,k,+lv,0);q.push(x.err?x.err:(x.win?'G'+x.r+'('+Math.round(x.mn*100)+')':'p'+x.r+'['+Math.round(x.q*100)+']'))}console.log(k.padEnd(9),'cap',CH[k],'n'+lv,q.join(' '))});
if(g.err.length)console.log('ERR',g.err.slice(0,2));process.exit(0)
