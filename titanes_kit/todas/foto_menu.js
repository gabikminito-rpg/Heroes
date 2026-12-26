// fotos de las pantallas del modo: lista de titanes, su entrada y la ficha con el tomo. node foto_menu.js salida
const F=require('./foto.js');(async()=>{const out=process.argv[2];const{b,p}=await F.abre({w:390,h:844,d:+process.argv[3]||1});await F.jugador(p,['claude','lienza','pip'],{todas:1,tomo:3});require('fs').mkdirSync(out,{recursive:true});
 const ev=x=>p.evaluate(x=>{try{return String(__t.ev(x)).slice(0,300)}catch(e){return'ERR '+e.message}},x),f=async n=>{await p.evaluate(()=>__paso(12,40));await F.esp(500);await p.evaluate(()=>__paso(6,40));await p.screenshot({path:out+'/'+n+'.png'})};
 console.log(await ev("s.tit={d:today(),n:0,w:{},b:{}};for(const k of TTK)s.ug['tt_'+k]=1;s.tit.b.pip=2;'k'"));
 for(const q of JSON.parse(process.argv[4]||'[]')){console.log(q[0],await ev(q[1]));await f(q[0])}
 console.log('errores',p.err.length,p.err.slice(0,3));await b.close();process.exit(0)})().catch(e=>{console.log('FALLO',e.stack);process.exit(1)});
