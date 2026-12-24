// Mide Torre, Hardcore, Titanes, Jefes de la semana, Cruzada y mazmorras con TODO lo que da fuerza, jugando peleas reales en AUTO, sin navegador.
// Necesita jsdom (npm i jsdom en una carpeta de arriba, fuera del repo, o NODE_PATH). Desde la raíz del repo:
//   node enemigos_kit/balance/modos/medir.js torre "c20 LR,c60 LIM" 2     (perfiles en perfiles.js; el número es cuántas veces juega cada pelea)
//   modos: torre · hardcore · titanes · jefes · cruzada · mazmorras
const lote=require('./lote'),PF=require('./perfiles');const[,,modo,n0,r0]=process.argv,N=n0?n0.split(','):Object.keys(PF),R=+r0||2;
const TT=['rider','centella','mary','lana','garra','astra','brisa','ovillo','brigid'],fm=n=>n>=1e6?Math.round(n/1e6)+'M':Math.round(n/1e3)+'K';
const T={torre:[...Array(90)].map((_,i)=>['torre',[5*(i+1)],5*(i+1)]),hardcore:[...Array(30)].map((_,i)=>['hard',[i+1],i+1]),titanes:TT.flatMap(k=>[1,2,3,4,5].map(v=>['titan',[k,v,0],k+v])),jefes:['einstein','zeus','newton'].map(k=>['evento',[k],k]),cruzada:[['cruz',[],'capítulo']],mazmorras:['gold','cores','gems'].flatMap(k=>[...Array(25)].map((_,i)=>['mazmorra',[k,i+1],k+(i+1)]))}[modo];
if(!T){console.log('Falta el modo: torre, hardcore, titanes, jefes, cruzada o mazmorras');process.exit(1)}
const J=[];for(const p of N)for(const t of T)J.push({p,f:t[0],a:t[1],R});
lote(J).then(o=>{let i=0;for(const p of N){let l=p.padEnd(9);for(const t of T){const q=o[i++];if(q[0].err){l+=' '+t[2]+':ERROR '+q[0].err;continue}
  if(modo==='jefes')l+=` ${t[2]} ${fm(Math.min(...q.map(x=>x.d)))}-${fm(Math.max(...q.map(x=>x.d)))} tramo ${q.map(x=>x.tier).join('')} ·`;
  else if(modo==='cruzada')l+=' '+q.map(x=>`${x.p} peleas en ${x.d} día(s): ${x.L.join(' · ')}`).join('\n          ');
  else if(modo==='mazmorras'){if(q.some(x=>x.win))l+=' '+t[2]+':'+q.filter(x=>x.win).length+'/'+R}
  else{const w=q.filter(x=>x.win);l+=` ${t[2]}:${w.length?w.length+'/'+R+'r'+Math.min(...w.map(x=>x.r)):'no'}`}}console.log(l)}process.exit(0)});
