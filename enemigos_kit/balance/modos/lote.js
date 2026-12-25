// corre muchas peleas en paralelo. lote(jobs,{parche,n}) ; job={p:perfil|snap, f:'torre', a:[args], R:reps}
const{fork}=require('child_process'),fs=require('fs');
if(process.send){const P=require('./pelea'),PF=require('./perfiles');let g;process.on('message',m=>{if(m.ini){g=P.nuevo({parche:m.parche});if(m.ev)for(const e of m.ev)g.E(e);process.send({ok:1});return}
  const j=m.j,o=[];for(let k=0;k<(j.R||2);k++){let r;try{const p=typeof j.p==='string'?PF[j.p]:j.p;if(j.f==='cruz'){if(j.ev)g.E(j.ev);o.push(require('./cruzada')(g,p));continue}P.perfil(g,p);if(j.ev)g.E(j.ev);r=P[j.f](g,...j.a)}catch(e){r={err:String(e.stack).slice(0,300)}}o.push(r)}process.send({i:m.i,o})})}
module.exports=(jobs,o={})=>new Promise(R=>{const N=Math.min(o.n||+process.env.N||2,jobs.length),out=Array(jobs.length);let nx=0,dn=0;const orden=jobs.map((j,i)=>i);
  for(let q=0;q<N;q++){const c=fork(__filename);const da=()=>{if(nx<jobs.length){const i=orden[nx++];c.send({i,j:jobs[i]})}else c.kill()};c.on('message',m=>{if(m.ok)return da();out[m.i]=m.o;if(++dn===jobs.length){R(out)}da()});c.send({ini:1,parche:o.parche,ev:o.ev})}});
