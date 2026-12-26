/* ===== OBJETIVO (fx_kit/objetivo.js) =====
   En pelea se toca a un enemigo y el equipo lo ataca: basico, Habilidad y Ultimate de un solo objetivo. Dura hasta que cae o se toca a otro (tocarlo otra vez lo suelta).
   Hardcore (HCT) y Cruzada (CRB.tg) ya tenian el suyo: ahi sus Habilidades de un objetivo ahora tambien le hacen caso. */
let OBJ=null,OBJt=0;
const objOn=()=>(tbOn()||mode==='horde')&&!HC&&!CRB&&!TTN&&!ALB.on;
const objTgt=()=>{if(!OBJ)return null;if(OBJ.dead||!foes.includes(OBJ)){OBJ=null;return null}return objOn()&&tbFoes().includes(OBJ)?OBJ:null};
/* el elegido por el jugador, para las que buscan al de mas vida */
const mkTgt=()=>CRB?crTgt():HC?(HCT&&hcOk(HCT)?HCT:null):objTgt();
const objBox=e=>{if(e.dg&&!e.tt){const G=DGS[e.dk||DGK],m=G.M.idle,k=m.k*(e.sc||1);return{x:e.x-m.ax*k,X:e.x+(m.fw-m.ax)*k,t:e.y+G.fo-m.fy*k,b:e.y+(G.sh||30)}}const b=foeBox(e),f=footY(e);return{x:e.x-b[0],X:e.x+b[1],t:f-b[2],b:f}};
document.addEventListener('pointerdown',ev=>{if(ev.target!==cv||!objOn())return;const R=cv.getBoundingClientRect(),x=(ev.clientX-R.left-vT.x)/vT.k,y=(ev.clientY-R.top-vT.y)/vT.k,L=tbFoes();if(L.length<2)return;let b=null,bd=1e9;
  for(const e of L){const q=objBox(e);if(x<q.x-12||x>q.X+12||y<q.t-18||y>q.b+16)continue;const d=Math.hypot(x-(q.x+q.X)/2,y-(q.t+q.b)/2);if(d<bd){bd=d;b=e}}
  if(b){OBJ=OBJ===b?null:b;OBJt=T;SFX.play('btn')}});
/* flechas rojas a los pies y punta arriba */
function objDraw(){const e=objTgt();if(!e||dcOn())return;const q=objBox(e),R=(x,y,w,h,c)=>{ctx.fillStyle=c;ctx.fillRect(Math.round(x),Math.round(y),w,h)},s0=Math.max(0,1-(T-OBJt)/.2)*14,cx=(q.x+q.X)/2,w=Math.max(20,(q.X-q.x)/2)+3+Math.round(Math.sin(T*6)*2)+s0,by=q.b-2;
  for(const[o,c]of[[2,'#17110a'],[0,'#ff3a4a']])for(const d of[-1,1]){const X=cx+d*w,B=(x,y,W,H)=>R(x-o,y-o,W+o*2,H+o*2,c);B(X-(d>0?13:0),by-13,13,4);B(X-(d>0?4:0),by-13,4,9);B(X-(d>0?13:0),by+6,13,4);B(X-(d>0?4:0),by+1,4,9)}
  const ty=Math.max(H*.14,Math.min(q.t,e.hbF>=FRM-1?e.hbY:q.t)-16)+Math.round(Math.sin(T*6)*2);for(const[o,c]of[[2,'#17110a'],[0,'#ff3a4a']])for(let i=0;i<4;i++)R(cx-12+i*3-o,ty-4+i*3-o,24-i*6+o*2,3+o*2,c)}
LEC.push({k:'c_obj',on:()=>s.stage>=6,L:[lIr('En la batalla puedes tocar a un enemigo para que todas lo ataquen primero. Tócalo otra vez para soltarlo.','#fgo')]});
/* fin objetivo.js */
