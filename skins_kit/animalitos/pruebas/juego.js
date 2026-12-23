// corre el index.html real en Node: DOM de jsdom + lienzo de Skia. Reloj a mano, sin navegador
const fs=require('fs'),path=require('path'),{JSDOM,VirtualConsole}=require('jsdom'),C=require('@napi-rs/canvas');
exports.abre=async function(o={}){
 const R=o.raiz||'/home/claude/heroes/',W=390,H=844,D=o.dpr||2;let html=fs.readFileSync(R+'index.html','utf8');
 html=html.replace(/<link[^>]+(googleapis|gstatic)[^>]*>/g,'');{const i=html.lastIndexOf('</script>'),j=html.lastIndexOf('}',i);html=html.slice(0,j)+';window.__E=x=>eval(x);\n'+html.slice(j)}
 const vc=new VirtualConsole(),err=[];vc.on('jsdomError',e=>{const m=String(e.detail&&e.detail.stack||e.stack||e);if(!/Not implemented/.test(m))err.push(m.slice(0,600))});vc.on('error',(...a)=>err.push('console '+a.map(x=>x&&x.stack||x).join(' ').slice(0,500)));if(o.log)vc.on('log',(...a)=>console.log('·',...a));
 let now=1000;const raf=[];let rid=1;const timers=new Map();const falta=new Set(),usa=new Map();
 const cache=new Map();
 const dom=new JSDOM(html,{url:'http://localhost/index.html',runScripts:'dangerously',pretendToBeVisual:false,virtualConsole:vc,beforeParse(w){
  Object.defineProperty(w,'innerWidth',{value:W});Object.defineProperty(w,'innerHeight',{value:H});Object.defineProperty(w,'devicePixelRatio',{value:D});
  w.requestAnimationFrame=f=>{raf.push([rid,f]);return rid++};w.cancelAnimationFrame=i=>{const k=raf.findIndex(r=>r[0]===i);if(k>=0)raf.splice(k,1)};
  const t0=Date.UTC(2026,11,23,20,0,0);const RD=w.Date;w.performance.now=()=>now;RD.now=()=>t0+now;
  w.setTimeout=(f,ms=0,...a)=>{timers.set(rid,{t:now+Math.max(0,+ms||0),f,a});return rid++};w.setInterval=(f,ms=0,...a)=>{timers.set(rid,{t:now+ms,f,a,i:Math.max(16,ms)});return rid++};w.clearTimeout=w.clearInterval=i=>timers.delete(i);
  w.matchMedia=q=>({matches:false,media:q,addEventListener(){},removeEventListener(){},addListener(){},removeListener(){}});
  w.ResizeObserver=class{observe(){}unobserve(){}disconnect(){}};w.IntersectionObserver=class{observe(){}unobserve(){}disconnect(){}};
  w.fetch=()=>Promise.reject(new Error('sin red'));w.scrollTo=()=>{};w.HTMLElement.prototype.scrollTo=function(){};w.HTMLElement.prototype.scrollIntoView=function(){};w.HTMLElement.prototype.setPointerCapture=function(){};w.HTMLElement.prototype.animate=()=>({finished:Promise.resolve(),cancel(){},onfinish:null,addEventListener(){}});
  w.HTMLMediaElement.prototype.play=()=>Promise.resolve();w.HTMLMediaElement.prototype.pause=()=>{};w.HTMLMediaElement.prototype.load=()=>{};
  w.Path2D=C.Path2D;w.ImageData=C.ImageData;w.OffscreenCanvas=undefined;
  if(o.guarda)w.localStorage.setItem(o.guarda[0],o.guarda[1]);
  // medidas a mano (jsdom no acomoda la pagina)
  const caja=e=>{const id=e.id,t=e.tagName;if(id==='cv'||id==='field')return[0,0,W,o.fh||700];if(id==='top')return[0,0,W,o.top||84];if(id==='bot')return[0,o.bot||520,W,180];if(t==='NAV')return[0,H-56,W,56];if(id==='vsv')return[20,120,350,286];if(id==='modal')return[0,0,W,H];if(e.classList&&(e.classList.contains('mbox')||id==='mbox'))return[16,60,358,720];const ow=parseFloat(e.style&&e.style.width),oh=parseFloat(e.style&&e.style.height);return[0,0,ow||(t==='CANVAS'?e.width:60),oh||(t==='CANVAS'?e.height:30)]};
  w.HTMLElement.prototype.getBoundingClientRect=function(){const[x,y,a,b]=caja(this);return{x,y,left:x,top:y,width:a,height:b,right:x+a,bottom:y+b}};
  for(const[k,i]of[['clientWidth',2],['clientHeight',3],['offsetWidth',2],['offsetHeight',3],['scrollWidth',2],['scrollHeight',3]])Object.defineProperty(w.HTMLElement.prototype,k,{configurable:true,get(){return caja(this)[i]}});
  // imagenes desde el disco
  const carga=s=>{const f=R+decodeURIComponent(s.split(/[?#]/)[0]);if(cache.has(f))return cache.get(f);let im=null;try{const b=fs.readFileSync(f);im=new C.Image();im.src=b;usa.set(s,b.length)}catch(e){falta.add(s)}cache.set(f,im);return im};
  const PI=w.HTMLImageElement.prototype,ds=Object.getOwnPropertyDescriptor(PI,'src');
  Object.defineProperty(PI,'src',{configurable:true,get(){return this.__s||''},set(v){this.__s=String(v);this.setAttribute('data-src',v);if(/^data:/.test(v)){try{const q=new C.Image();q.src=Buffer.from(v.split(',')[1],'base64');this.__n=q}catch(e){}}else if(!/^(https?|blob):/.test(v))this.__n=carga(this.__s);const s=this;if(this.__n&&this.__n.decode&&!this.__n.__l){this.__n.__l=this.__n.decode().catch(()=>{})}w.setTimeout(()=>{const ok=s.__n;const e=new w.Event(ok?'load':'error');s.dispatchEvent(e)},1)}});
  Object.defineProperty(PI,'complete',{configurable:true,get(){return true}});for(const k of['naturalWidth','width'])Object.defineProperty(PI,k,{configurable:true,get(){return this.__n?this.__n.width:0},set(){}});for(const k of['naturalHeight','height'])Object.defineProperty(PI,k,{configurable:true,get(){return this.__n?this.__n.height:0},set(){}});
  PI.decode=function(){return Promise.resolve()};
  // lienzos
  const PC=w.HTMLCanvasElement.prototype,nat=c=>{if(!c.__c){c.__c=C.createCanvas(Math.max(1,c.__w||300),Math.max(1,c.__h||150))}return c.__c};
  for(const[k,q,d]of[['width','__w',300],['height','__h',150]])Object.defineProperty(PC,k,{configurable:true,get(){return this[q]===undefined?d:this[q]},set(v){v=Math.max(0,Math.floor(+v||0));this[q]=v;if(this.__c){this.__c[k]=Math.max(1,v)}}});
  PC.getContext=function(t){if(t!=='2d')return null;const c=nat(this);if(this.__x)return this.__x;const g=c.getContext('2d'),cel=this,un=x=>x&&x.__n?x.__n:x&&x.tagName==='CANVAS'?nat(x):x;const di=g.drawImage.bind(g);g.drawImage=(i,...a)=>{const q=un(i);if(!q||!q.width||a.some(z=>!isFinite(z)))return;if(a.length>=6&&(a[2]<=0||a[3]<=0))return;try{di(q,...a)}catch(e){err.push('drawImage '+(i.__s||'lienzo')+' '+a.join(',')+' '+e.message)}};const cp=g.createPattern.bind(g);g.createPattern=(i,r)=>cp(un(i),r||'repeat');try{Object.defineProperty(g,'canvas',{get:()=>cel})}catch(e){}this.__x=g;return g};
  PC.toDataURL=function(){return nat(this).toDataURL('image/png')};PC.toBlob=function(f){f(null)};
 }});
 const w=dom.window,J={w,err,falta,usa,ev:x=>w.__E(x),get now(){return now},
  async paso(ms,n=1){for(let k=0;k<n;k++){now+=ms;for(const[i,t]of[...timers]){if(t.t<=now&&timers.has(i)){if(t.i)t.t=now+t.i;else timers.delete(i);try{typeof t.f==='function'&&t.f(...t.a)}catch(e){err.push('timer '+(e.stack||e).slice(0,500))}}}const L=raf.splice(0);for(const[,f]of L)try{f(now)}catch(e){err.push('raf '+(e.stack||e).slice(0,700))}if(k%5===0)await new Promise(r=>setImmediate(r))}},
  foto(id,f){const c=typeof id==='string'?w.document.getElementById(id):id;const b=c.__c.toBuffer('image/png');if(f)fs.writeFileSync(f,b);return b},
  listas:async()=>{for(const i of cache.values())if(i&&i.__l)await i.__l}};
 return J};
