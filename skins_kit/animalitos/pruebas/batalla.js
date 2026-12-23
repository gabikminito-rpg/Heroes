// node batalla.js id[,id] [skin] -> b_<id>.png : tira de cuadros reales de pelea (ataque, habilidad, ultimate)
const{abre}=require('./juego.js'),C=require('@napi-rs/canvas'),fs=require('fs');
(async()=>{const ids=process.argv[2].split(','),SK=process.argv[3]===undefined?'animal':process.argv[3],GR=process.env.GR;
for(const id of ids){const J=await abre({dpr:2,bot:560,top:84});await J.paso(16,3);const e=x=>J.ev(x);
 const eq=[id,...['pip','nori','mika'].filter(q=>q!==id)].slice(0,3);
 e(`(()=>{bootOn=false;const b=document.getElementById('boot');if(b)b.remove();s.tut.d=1;s.tb=1;s.auto=false;for(const q of ${JSON.stringify(eq)})s.own[q]={l:40,c:0,p:0};s.team=${JSON.stringify(eq)};s.skn=${SK?`{${id}:'${SK}'}`:'{}'};s.d7=1;s.lv.hp=60;s.lv.atk=20;for(const q in SKINA)skinApply(q);buildSkills();s.stage=${process.env.ET||14};warmHero('${id}');startBoss();modal.classList.remove('show')})()`);
 await J.paso(33,130);await J.listas();const L=[];const toma=async(n)=>{L.push([n,await C.loadImage(J.foto('cv'))])};await toma('reposo');
 const T={a:[.3,.9,1.3,1.7],sk:[.5,1,1.4,1.9,2.4],ult:[.9,1.6,2.3,2.8,3.3,3.8,4.3]};const pr={rider:1,mary:1,brisa:1,garra:1};
 for(const k of['a','sk','ult']){e(`(()=>{for(const q of foes){q.hp=q.max=1e12;q.stun=0}hp=maxHp();TB.ph='hero';TB.cur='${id}';TB.cd={};TB.uc['${id}']=3;tbDo(${k==='a'?"'atk'":`'${k}'`})})()`);
  let t=0,f=[0];const n0=J.err.length;for(const q of T[k]){const n=Math.round((q*(k==='ult'&&pr[id]?1.15:1)-t)*1000/25);await J.paso(25,n);await J.listas();t+=n*.025;await toma(k+' '+t.toFixed(1))}await J.paso(33,90)}
 const z=.5,w=390,h=Math.round(700*1),col=6,rows=Math.ceil(L.length/col),o=C.createCanvas(w*col*z*1.6|0,rows*(h*.80*z*1.6)|0),g=o.getContext('2d');const Z=z*1.6;g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
 L.forEach(([n,im],i)=>{const x=i%col*w*Z,y=(i/col|0)*h*.80*Z;g.drawImage(im,0,h*2*.02,w*2,h*2*.80,x,y,w*Z,h*.80*Z);g.fillStyle='#ff0';g.font='16px sans';g.fillText(id+' '+n,x+4,y+16)});
 fs.writeFileSync(`b_${id}.png`,o.toBuffer('image/png'));if(GR)L.forEach(([n,im])=>{const c=C.createCanvas(im.width,im.height);c.getContext('2d').drawImage(im,0,0);fs.writeFileSync(`g_${id}_${n.replace(/ /g,'')}.png`,c.toBuffer('image/png'))});
 console.log(id,o.width+'x'+o.height,'err',JSON.stringify([...new Set(J.err)].slice(0,3)),'falta',[...J.falta].join(' '));}
process.exit(0)})()
