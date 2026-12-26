// fotos de un tomo usado en pelea: node foto_tomo.js ids salida
const F=require('./foto.js');(async()=>{const[,,ids,out]=process.argv;require('fs').mkdirSync(out,{recursive:true});const{b,p}=await F.abre({w:390,h:844});
 for(const k of ids.split(',')){await F.jugador(p,[k,'rider','lana'].filter((x,i,a)=>a.indexOf(x)===i).slice(0,3),{todas:1,tomo:3});await F.titan(p,'garra');
  const ok=await p.evaluate(k=>{const E=__t.ev;for(let i=0;i<900;i++){__paso(1,40);if(E('TB.ph')==='hero'&&!E('foes[0].inv>0')){if(E('TB.cur')===k){E(`for(const h of s.team)HH[h]=hhMax(h)*.45;hp=hhSum();tmUse()`);return 1}E("tbDo('atk')")}}return 0},k);
  for(const[i,t]of[14,22,18,14].entries()){await p.evaluate(t=>__paso(t,40),t);if(i===0)await F.esp(150);await p.screenshot({path:`${out}/${k}_t${i}.png`})}console.log(k,ok)}
 console.log('errores',p.err.length,p.err.slice(0,3));await b.close();process.exit(0)})().catch(e=>{console.log('FALLO',e.stack);process.exit(1)});
