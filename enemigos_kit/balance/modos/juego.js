// Carga index.html del juego en Node (sin navegador ni dibujo) para jugar peleas reales con sus propias reglas.
const fs=require('fs'),path=require('path'),{JSDOM,VirtualConsole}=require('jsdom');
const RAIZ=process.env.HEROES||path.join(__dirname,'..','..','..');
const dims={};
function webp(f){if(f in dims)return dims[f];let r=null;try{const b=fs.readFileSync(path.join(RAIZ,f)),t=b.toString('latin1',12,16);
  if(t==='VP8X')r=[1+b.readUIntLE(24,3),1+b.readUIntLE(27,3)];else if(t==='VP8 ')r=[b.readUInt16LE(26)&0x3fff,b.readUInt16LE(28)&0x3fff];else if(t==='VP8L'){const v=b.readUInt32LE(21);r=[(v&0x3fff)+1,((v>>14)&0x3fff)+1]}else r=[64,64]}catch(e){r=null}return dims[f]=r}
let src=null;
function fuente(parche){
  if(!src)src=fs.readFileSync(path.join(RAIZ,'index.html'),'utf8');let s=src;
  const pon=(a,b)=>{if(s.split(a).length!==2)throw new Error('no encontré una sola vez: '+a.slice(0,80));s=s.replace(a,()=>b)};
  pon("buildSkills();togs();setTab('sq');lootTick();save();requestAnimationFrame(loop);","window.__t={s,ev:x=>eval(x),TB,start:startBoss,build:buildSkills};buildSkills();togs();setTab('sq');lootTick();save();");
  for(const [a,b] of parche||[])pon(a,b);return s}
function abre(o={}){
  const vc=new VirtualConsole(),err=[];vc.on('jsdomError',e=>{const m=String((e.detail&&e.detail.stack)||e.message||e);if(!/Not implemented|Could not parse CSS/.test(m))err.push(m.slice(0,600))});
  const dom=new JSDOM(fuente(o.parche),{url:'http://localhost/',runScripts:'dangerously',virtualConsole:vc,pretendToBeVisual:false,beforeParse(w){
    if(o.antes)w.eval(o.antes);let z=o.seed||1;if(o.seed!=null)w.Math.random=()=>{z|=0;z=z+0x6D2B79F5|0;let t=Math.imul(z^z>>>15,1|z);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
    w.requestAnimationFrame=()=>0;w.cancelAnimationFrame=()=>{};w.scrollTo=()=>{};w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});
    w.ResizeObserver=class{observe(){}unobserve(){}disconnect(){}};w.fetch=()=>Promise.reject(new Error('sin red'));w.navigator.vibrate=()=>true;
    const g=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k==='measureText'?()=>({width:20}):k==='getImageData'?(x,y,a,b)=>({width:a,height:b,data:new Uint8ClampedArray(4*Math.max(1,a|0)*Math.max(1,b|0))}):k==='createImageData'?(a,b)=>({width:a,height:b,data:new Uint8ClampedArray(4*a*b)}):k==='canvas'?{width:300,height:150}:g,set:()=>true,apply:()=>g});
    w.HTMLCanvasElement.prototype.getContext=()=>g;w.HTMLCanvasElement.prototype.toDataURL=()=>'data:,';w.HTMLCanvasElement.prototype.toBlob=()=>{};
    const R={x:0,y:0,left:0,top:0,right:390,bottom:844,width:390,height:844,toJSON(){}};
    w.Element.prototype.getBoundingClientRect=function(){const i=this.id;if(i==='top')return{...R,bottom:92,height:92};if(i==='bot')return{...R,top:650,bottom:790,height:140};return R};
    w.Element.prototype.scrollIntoView=()=>{};
    for(const[k,v]of[['clientWidth',390],['clientHeight',844],['offsetWidth',390],['offsetHeight',52]])Object.defineProperty(w.HTMLElement.prototype,k,{get(){return v},configurable:true});
    // imágenes: no se dibujan, solo se avisa que ya cargaron, con sus medidas reales
    w.Image=class{constructor(){this._s='';this.complete=true;this.naturalWidth=0;this.naturalHeight=0;this.L=[];this.style={}}get src(){return this._s}set src(v){this._s=v;const d=/^a\//.test(v)?webp(v):[64,64];this.width=this.naturalWidth=d?d[0]:0;this.height=this.naturalHeight=d?d[1]:0;const ok=!!d;w.setTimeout(()=>{const f=ok?this.onload:this.onerror;f&&f.call(this,{});for(const[k,q]of this.L)if(k===(ok?'load':'error'))q({})},0)}addEventListener(k,f){this.L.push([k,f])}removeEventListener(){}decode(){return Promise.resolve()}setAttribute(){}getAttribute(){return null}};
    w.Audio=class{play(){return Promise.resolve()}pause(){}addEventListener(){}};
  }});
  const w=dom.window,T=w.__t;if(!T)throw new Error('el juego no arrancó: '+err.slice(0,3).join('\n'));
  return{w,E:T.ev,s:T.s,TB:T.TB,err,cierra:()=>w.close()}}
module.exports={abre,RAIZ,fuente};
