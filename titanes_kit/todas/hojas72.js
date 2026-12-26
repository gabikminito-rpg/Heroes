// foto de cada titan en su pantalla del juego: node hojas72.js salida parte de  -> salida/<id>.png (390x530)
const F=require('./foto.js');(async()=>{const[,,out,parte,de]=process.argv;require('fs').mkdirSync(out,{recursive:true});const{b,p}=await F.abre({w:390,h:844});await F.jugador(p,['mary','rider','lana'],{todas:1});
 await p.evaluate(()=>{const E=__t.ev;E('s.tit={d:today(),n:0,w:{},b:{}};for(const k of TTK)s.ug["tt_"+k]=1;sheet.classList.add("open")')});
 const L=await p.evaluate((a,b)=>__t.ev('T7K').filter((k,i)=>i%b==a),+parte,+de);
 for(const k of L){await p.evaluate(k=>{__t.ev('NUR').ttv=0;__t.ev('NUA').t7v({k})},k);await p.evaluate(()=>__paso(10,40));for(let i=0;i<20;i++){await F.esp(60);if(await p.evaluate(()=>__t.ev('Object.keys(LIMG).every(k=>LIMG[k].complete)')))break}await p.evaluate(()=>__paso(6,40));await F.esp(120);await p.evaluate(()=>__paso(3,40));
  await p.screenshot({path:`${out}/${k}.png`,clip:{x:0,y:46,width:390,height:530}})}
 console.log(L.length,'errores',p.err.length,p.err.slice(0,3));await b.close();process.exit(0)})().catch(e=>{console.log('FALLO',e.stack);process.exit(1)});
