/* ===== Rareza en los efectos (fx_kit/rareza.js): cada categoria suma UN escalon a la anterior, sin fondos ni sellos =====
   0 R y SR: ulti chica · 1 SSR: mediana y chispas · 2 UR: completa y una onda · 3 LR: columna de luz · 4 Limited: grietas · 5 Limited Plus: segunda onda, destello grande
   k: tamaño de la lamina de la ulti (nunca agranda); ch: chispas; sh: sacudida */
const RZN={R:0,SR:0,SSR:1,UR:2,LR:3,LIM:4},RZ={
 k:[.6667,.8334,1,1,1,1],ch:[0,6,10,14,20,30],sh:[.3,.5,.7,.9,1.1,1.4],
 lv:id=>LPL[id]?5:RZN[(RD[id]||{}).r]||0,low:()=>s.jg===0||typeof jgLento==='function'&&!!jgLento(),
 mix(c,o,q){const n=parseInt(c.slice(1),16),m=parseInt(o.slice(1),16),f=z=>Math.round((n>>z&255)*(1-q)+(m>>z&255)*q);return`rgb(${f(16)},${f(8)},${f(0)})`},
 pal(id){const c=/^#[0-9a-f]{6}$/i.test(LR_C[id]||'')?LR_C[id]:(RD[id]||{}).c||'#ffffff';return{c,l:RZ.mix(c,'#ffffff',.62),d:RZ.mix(c,'#1a0c30',.5),w:'#ffffff',k:RZ.mix(c,'#0a0618',.84)}},
 /* todo cae en una rejilla de 2 px: pixel art parejo, sin difuminar */
 b(x,y,w,h){ctx.fillRect(Math.round(x/2)*2,Math.round(y/2)*2,Math.max(2,Math.round(w/2)*2),Math.max(2,Math.round((h||w)/2)*2))},
 fx(T,d,dl){fx.push({k:'cb',t:T+(dl||0),T,d:f=>{const e=f.T-f.t;if(e>=0)d(e/f.T,e)}})},
 back(T,d){fx.push({k:'cb',t:T,T,d:()=>{},bk:f=>d((f.T-f.t)/f.T,f.T-f.t)})},
 elip(x,y,rx,ry,z,sk,a0){const n=Math.max(16,Math.round((rx+ry)*1.7/Math.max(2,z)));for(let i=0;i<n;i++){if(sk&&i%sk===0)continue;const a=i/n*6.2832+(a0||0);RZ.b(x+Math.cos(a)*rx,y+Math.sin(a)*ry,z)}},
 lin(x,y,X,Y,z){const n=Math.max(1,Math.round(Math.hypot(X-x,Y-y)/2));for(let i=0;i<=n;i++)RZ.b(x+(X-x)*i/n,y+(Y-y)*i/n,z)},
 /* onda que crece y se ahueca */
 onda(x,y,R,P,dl,pl){RZ.fx(.5,p=>{const q=1-(1-p)**3,z=p<.35?6:p<.65?4:2,k=p>.6?3:0;ctx.fillStyle=p<.25?P.w:p<.6?P.l:P.c;RZ.elip(x,y,R*q,R*q*(pl||1),z,k)},dl)},
 chispas(x,y,n,P,R){const G=Array.from({length:RZ.low()?n>>1:n},(_,i)=>({a:i/n*6.2832+Math.random()*.5,v:R*(.45+Math.random()*.6),z:Math.random()<.35?4:2,c:i%3}));
  RZ.fx(.7,p=>{const q=1-(1-p)**2.4;for(const g of G){if(p>.7&&(g.c+Math.floor(p*20))%2)continue;const r=g.v*q,X=x+Math.cos(g.a)*r,Y=y+Math.sin(g.a)*r+46*p*p;ctx.fillStyle=p<.2?P.w:g.c?P.l:P.c;RZ.b(X,Y,g.z);if(p<.5)RZ.b(X-Math.cos(g.a)*5,Y-Math.sin(g.a)*5,2)}})},
 /* columna de luz que sube del piso del enemigo */
 col(x,y,w,P,dl,T){RZ.fx(T||.6,(p,e)=>{const a=p<.15?p/.15:p<.5?1:1-(p-.5)/.5,h=Math.min(y+Y0-10,w*8.5)*Math.min(1,p*7),n=Math.ceil(h/6);for(const[q,c]of[[1.35,P.d],[1,P.c],[.62,P.l],[.3,P.w]]){ctx.fillStyle=c;for(let i=0;i<n;i++){const u=i/n,z=w*a*q*(1-u**2.2)*(.82+.18*Math.sin(i*.9-e*26))+(i<3?(3-i)*w*.22*a*q:0);if(z<2||u>.6&&(i+Math.floor(e*22))%3===0)continue;RZ.b(x-z/2+Math.sin(i*.5-e*14)*2,y-i*6-6,z,6)}}
   for(let i=0;i<8;i++){const u=(i*.137+e*1.3)%1;ctx.fillStyle=i%2?P.l:P.w;RZ.b(x+(i%2?1:-1)*(w*.7+i%3*5),y-u*h,2,u<.6?8:4)}},dl)},
 /* grietas de luz en el piso */
 grieta(x,y,n,R,P){const G=[];for(let i=0;i<n;i++){let a=i/n*6.2832+Math.random()*.4,X=x,Y=y;const S=[[X,Y]];for(let j=0;j<4;j++){a+=(Math.random()-.5)*.9;X+=Math.cos(a)*R/4;Y+=Math.sin(a)*R/4*.4;S.push([X,Y])}G.push(S)}
  RZ.back(1.1,p=>{const m=Math.min(4,1+Math.floor(p*16));for(const S of G)for(let j=0;j<m;j++){if(p>.7&&(j+Math.floor(p*24))%2)continue;ctx.fillStyle=P.d;RZ.lin(S[j][0],S[j][1]+2,S[j+1][0],S[j+1][1]+2,4);ctx.fillStyle=p<.5?P.w:P.l;RZ.lin(S[j][0],S[j][1],S[j+1][0],S[j+1][1],2)}})},
 /* destello de 4 puntas */
 brillo(x,y,R,P,dl){RZ.fx(.4,p=>{const r=R*(p<.25?p*4:1-(p-.25)/.75);for(let d=0;d<r;d+=2){const z=Math.max(2,(1-d/r)*R*.16);ctx.fillStyle=d<r*.55?P.w:P.l;RZ.b(x+d-z/2,y-z/2,z);RZ.b(x-d-z/2,y-z/2,z);RZ.b(x-z/2,y+d-z/2,z);RZ.b(x-z/2,y-d-z/2,z)}},dl)},
 /* golpe final de la ulti */
 fin(id,F){const L=RZ.lv(id),P=RZ.pal(id);if(!F.length)return;const x=F.reduce((v,f)=>v+f.x,0)/F.length,y=F.reduce((v,f)=>v+f.y,0)/F.length,yp=Math.max(...F.map(f=>f.p));
  LX(.02,()=>{shk=L<2?Math.min(shk,RZ.sh[L]):Math.max(shk,RZ.sh[L])});if(!L)return;
  RZ.chispas(x,y,RZ.ch[L],P,[0,50,75,95,115,140][L]);if(L>1)RZ.onda(x,y,[0,0,70,90,115,145][L],P);
  if(L>2)F.slice(0,4).forEach((f,k)=>RZ.col(f.x,f.p,[0,0,0,16,24,34][L],P,.05+k*.07,[0,0,0,.45,.6,.8][L]));
  if(L>3)RZ.grieta(x,yp,L>4?9:6,L>4?140:95,P);if(L>4){RZ.onda(x,y,200,P,.12);RZ.brillo(x,y,90,P);if(!RZ.low())fx.push({k:'flash',t:.22,c:P.l})}},
 /* golpe de una habilidad: lo mismo pero en chico */
 toque(id,e){const L=RZ.lv(id);if(L<2)return;const P=RZ.pal(id),x=e.x+(e.pl||0),y=e.y,p=footY(e);RZ.chispas(x,y,[0,0,6,8,11,15][L],P,[0,0,38,46,56,68][L]);if(L>2)RZ.onda(x,y,[0,0,0,38,48,60][L],P);if(L>3)RZ.col(x,p,[0,0,0,0,11,16][L],P,.02,.36);if(L>4)RZ.grieta(x,p,5,60,P)},
 foes:()=>tbFoes().map(e=>({x:e.x+(e.pl||0),y:e.y,p:footY(e)}))};
{const f0=pxFx,h0=lrHits,l0=limScene,t0=pxTeam,d0=lHit;
 const mia=(id,m)=>id&&s.team.includes(id)&&!CRB?hs(id).m===m||ovU!=null&&s.team[ovU]===id:id&&s.team.includes(id);
 pxFx=function(k,x,y,o){const q=/^px_([a-z]+)_([su])\d?$/.exec(k),id=q&&q[1];if(!q||!RD[id]||!mia(id,q[2]==='u'?3:2))return f0.apply(this,arguments);const L=RZ.lv(id);
  if(q[2]==='u'&&W>=330&&RZ.k[L]<1)o={...o,sc:((o&&o.sc)||1)*RZ.k[L]};
  return f0.call(this,k,x,y,o)};
 lrHits=function(id,o){if(o.H.length)LX(Math.max(...o.H)-.001,()=>RZ.fin(id,RZ.foes()));return h0.apply(this,arguments)};
 limScene=function(id,o){LX(Math.max(...o.H)-.001,()=>RZ.fin(id,RZ.foes()));return l0.apply(this,arguments)};
 const p0=pxUlt;pxUlt=function(i,id,o){const n=o.H.length-1;let d=0;return p0(i,id,{...o,m:k=>{if(k===n&&!d){d=1;RZ.fin(id,RZ.foes())}return o.m(k)}})};
 pxTeam=function(id){t0.apply(this,arguments);LX(1.2,()=>RZ.fin(id,s.team.map((h,j)=>h&&hhAlive(h)?feet(j):null).filter(Boolean).map(f=>({x:f.x,y:f.y-34,p:f.y}))))};
 lHit=function(id,e){const r=d0.apply(this,arguments);if(r&&s.team.includes(id)&&hs(id).m===2&&ovU==null)RZ.toque(id,e);return r};}
