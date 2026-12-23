// Vestidor y ficha reales. node vest.js id,id -> v_<n>.png
const{abre}=require('./juego.js'),C=require('@napi-rs/canvas'),fs=require('fs');(async()=>{const ids=process.argv[2].split(',');const J=await abre({dpr:2});await J.paso(16,3);const e=x=>J.ev(x);
e(`(()=>{bootOn=false;const b=document.getElementById('boot');if(b)b.remove();s.tut.d=1;s.d7=1;for(const q in SKINA)s.own[q]={l:40,c:0,p:0};s.skn={}})()`);
const W=350,H=286,o=C.createCanvas(W*6,H*ids.length),g=o.getContext('2d');
for(const[r,id]of ids.entries()){e(`(()=>{s.skn={};skinApply('${id}');vestidor('${id}')})()`);await J.paso(33,30);await J.listas();const f=async c=>{await J.listas();const v=J.w.document.getElementById('vsv');const im=await C.loadImage(v.__c.toBuffer('image/png'));g.drawImage(im,c*W,r*H,W,H)};
 e(`vsPick('animal')`);await J.paso(33,60);await J.listas();await J.paso(33,50);await f(0);
 for(const[m,L]of[[1,[1.5]],[2,[1.5,2.2]],[3,[2.6,3.6]]]){e(`vsGo(${m})`);let t=0;for(const q of L){await J.paso(25,Math.round((q-t)*40));t=q;await f(m===1?1:m===2?(q===L[0]?2:3):(q===L[0]?4:5))}await J.paso(33,150)}
 if(r===0){fs.writeFileSync('vest.html',J.w.document.getElementById('mbox')?J.w.document.getElementById('mbox').innerHTML:'')}e(`modal.classList.remove('show')`);await J.paso(33,5)}
fs.writeFileSync(process.argv[3]||'v_1.png',o.toBuffer('image/png'));console.log([...new Set(J.err)].slice(0,4),[...J.falta]);process.exit(0)})()
