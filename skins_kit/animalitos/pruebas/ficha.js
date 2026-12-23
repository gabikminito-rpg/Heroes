// abre la ficha de las 27 con y sin animalito, retrato incluido; busca errores y faltantes
const{abre}=require('./juego.js');(async()=>{const J=await abre({dpr:1});await J.paso(16,3);const e=x=>J.ev(x);
e(`(()=>{bootOn=false;const b=document.getElementById('boot');if(b)b.remove();s.tut.d=1;s.d7=1;for(const q in SKINA)s.own[q]={l:40,c:0,p:0};s.skn={}})()`);
const T=e('Object.keys(SKINA).filter(q=>SKINA[q].animal).join()').split(',');console.log(T.length);let n=0;for(const id of T)for(const k of['animal','']){e(`(()=>{s.skn=${k?`{${id}:'${k}'}`:'{}'};skinApply('${id}');heroCard('${id}')})()`);await J.paso(33,6);await J.listas();n++;e(`modal.classList.remove('show')`)}
e(`(()=>{s.skn=Object.fromEntries(${JSON.stringify(T)}.map(q=>[q,'animal']));for(const q in SKINA)skinApply(q)})()`);await J.paso(33,10);await J.listas();
console.log('fichas',n,'errores',[...new Set(J.err)].slice(0,4),'falta',[...J.falta]);process.exit(0)})()
