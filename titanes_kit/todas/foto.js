// fotos de las peleas a paso controlado: node foto.js ids salida [movs]   (puppeteer en NODE_PATH, chromium en /tmp/chromium)
const pp=require('puppeteer-core')||0,http=require('http'),fs=require('fs'),path=require('path');const R='/home/claude/heroes';
const PF=require(R+'/enemigos_kit/balance/modos/perfiles.js');
const srv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,b)=>{if(!e&&/index\.html$/.test(f)){const a="buildSkills();togs();setTab('sq');lootTick();save();";b=String(b).replace(a,()=>'window.__t={s,ev:x=>eval(x),TB};'+a)}if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':{'.html':'text/html','.webp':'image/webp','.mp3':'audio/mpeg','.js':'text/javascript','.png':'image/png'}[path.extname(f)]||'application/octet-stream'});r.end(b)})});
async function abre(o={}){await new Promise(z=>srv.listening?z():srv.listen(0,z));const b=await pp.launch({executablePath:'/tmp/chromium',args:['--no-sandbox','--disable-gpu','--mute-audio'],headless:true});const p=await b.newPage();await p.setViewport({width:o.w||390,height:o.h||844,deviceScaleFactor:o.d||1});p.err=[];p.on('pageerror',e=>p.err.push(String(e.stack||e).slice(0,400)));p.on('console',m=>{if(m.type()==='error'&&!/Failed to load|net::/.test(m.text()))p.err.push('C '+m.text().slice(0,300))});
 await p.setRequestInterception(true);p.on('request',q=>{const u=q.url();if(u.startsWith('http://localhost')||u.startsWith('data:')||u.startsWith('blob:'))q.continue();else q.abort()});
 await p.evaluateOnNewDocument(()=>{let n=0;const Q=new Map();let id=1;window.__q=Q;window.requestAnimationFrame=f=>{Q.set(id,f);return id++};window.cancelAnimationFrame=i=>Q.delete(i);performance.now=()=>n;window.__paso=(k,dt)=>{for(let i=0;i<k;i++){n+=dt||40;const L=[...Q.values()];Q.clear();for(const f of L)f(n)}}});
 await p.goto('http://localhost:'+srv.address().port+'/index.html',{waitUntil:'load'});
 return{b,p}}
/* jugador listo para pelear: equipo, niveles, todo abierto */
async function jugador(p,tm,o={}){await p.evaluate((tm,o)=>{const W=__t,s=W.s,E=W.ev;s.tut.d=1;s.tut.sc=2;s.tut.rp=1;s.tut.lc=1;for(const q of E('LEC'))s.tut.tp[q.k]=1;s.auto=!!o.auto;s.tb=1;s.spd=1;s.own=s.own||{};for(const r of E('ROSTER'))if(E('ART')[r.id]&&(o.todas||tm.includes(r.id))){const z=s.own[r.id]={l:tm.includes(r.id)?(o.l||60):1,c:0,p:0};z.e=E('esTop')(r.id);z.h=[5,5,5]}
   s.team=tm.slice();s.stage=o.stage||601;s.ug={};Object.assign(s.lab,{atk:10,hp:10,boss:10,sk:10,cr:10,ult:2,spd:5});if(o.tomo)for(const k of tm)if(E('TMD')[k])(s.tomo=s.tomo||{})[k]={l:o.tomo,e:1,p:0};E('try{closeModal&&closeModal()}catch(e){}');E('modal.classList.remove("show")');E('buildSkills()');E('hhSync()');E('hp=maxHp()');E('bootOn=false');const q=document.getElementById('boot');if(q)q.remove();s.tut.d=1;E('closeSheet()')},tm,o)}
const esp=ms=>new Promise(z=>setTimeout(z,ms));
/* empieza la pelea y la deja en el primer cuadro */
async function titan(p,k,lv){await p.evaluate((k,lv)=>{const W=__t,E=W.ev,s=W.s;E('LXQ=[];TTN=null;mode="farm";foes=[];shots=[];VIC=0;hold=null;fighting=false;DGK=""');s.tit={d:E('today()'),n:0,w:{},b:{[k]:(lv||1)-1}};E('modal.classList.remove("show")');E('ttStart')(k);E('{const h=hold;hold=null;if(h&&h.go)h.go()}');E('for(const q in TTG.P)limg(TTG.P[q].src)')},k,lv);
  for(let i=0;i<60;i++){const ok=await p.evaluate(()=>{const E=__t.ev;return E('Object.values(DG).every(o=>o.ok)&&Object.keys(LIMG).filter(k=>/tt_|tt7|tomo/.test(k)).every(k=>LIMG[k].complete)')&&E('ttBX(TTN.k).f.complete')});if(ok)break;await esp(50)}}
module.exports={abre,srv,R,PF,jugador,titan,esp};
if(require.main===module)(async()=>{const[,,ids,out]=process.argv;const{b,p}=await abre({w:390,h:844});await jugador(p,['rider','garra','lana'],{todas:1});const fs=require('fs');fs.mkdirSync(out,{recursive:true});
  for(const k of ids.split(',')){await titan(p,k);
    /* entrada, quieta, y cada ataque en el cuadro del golpe */
    const h=await p.evaluate(k=>{const E=__t.ev;const e=E('foes')[0];return{in:E('DGX').dur.in,d:E('TTS'),an:E('T72')[k].an}},k);
    await p.evaluate(()=>__paso(24,40));await p.screenshot({path:`${out}/${k}_0.png`});
    await p.evaluate(n=>{const E=__t.ev;__paso(n,40);E('foes')[0].inv=0},Math.ceil(h.in*25)+8);await p.screenshot({path:`${out}/${k}_1.png`});
    for(const[i,st]of['a1','a2','ult'].entries()){const H=h.d[h.an[i]].h,t=Math.round((H[Math.min(H.length-1,1)]/15+.42)*25);await p.evaluate((st,t)=>{const E=__t.ev;E('HH');E('for(const k in HH)HH[k]=hhMax(k);hp=hhSum();TB.ph="foe";TB.t=-99;LXQ=[]');const e=E('foes')[0];e.q=[];e.n=1;E('ttGo')(e,st);__paso(t,40)},st,t);await p.screenshot({path:`${out}/${k}_${i+2}.png`});await p.evaluate(()=>{__paso(70,40)})}}
  console.log('errores',p.err.length,[...new Set(p.err)].slice(0,5));await b.close();process.exit(0)})().catch(e=>{console.log('FALLO',e.stack);process.exit(1)});
