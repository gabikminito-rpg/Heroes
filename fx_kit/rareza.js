/* ===== Rareza en los efectos (fx_kit/rareza.js): mientras mas rara, mas epica se ve su habilidad y su ulti =====
   0 R y SR · 1 SSR · 2 UR · 3 LR · 4 Limited · 5 Limited Plus. No agranda dibujos: achica las ultis de abajo y suma capas arriba.
   k: tamaño de la lamina de la ulti; dim: cuanto oscurece; ch: chispas del golpe; an: ondas; sh: sacudida */
const RZN={R:0,SR:0,SSR:1,UR:2,LR:3,LIM:4},RZ={L:[],
 k:[.6667,.8334,1,1,1,1],dim:[.5,.75,1,1.1,1.2,1.25],ch:[0,8,16,26,38,54],an:[0,1,1,2,3,4],sh:[.3,.55,.8,1,1.3,1.6],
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
 /* sello en el piso: anillos, marcas que giran y estrella de n picos */
 sello(x,y,R,P,n,p,e){const q=Math.min(1,p*6),o=p>.85?(1-p)/.15:1,r=R*(1-(1-q)**3);if(o<1&&Math.floor(p*60)%2)return;ctx.fillStyle=P.d;RZ.elip(x,y+2,r,r*.36,4);ctx.fillStyle=P.c;RZ.elip(x,y,r,r*.36,2);RZ.elip(x,y,r*.8,r*.29,2,4,e*.8);ctx.fillStyle=P.l;for(let i=0;i<n*2;i++){const a=i/n*3.1416+e*.8;RZ.b(x+Math.cos(a)*r*.9,y+Math.sin(a)*r*.32,4)}
  const st=n>5?Math.floor(n/2)-(n%2?0:1):2;for(let i=0;i<n;i++){const a=i/n*6.2832-e*.5,b=(i+st)/n*6.2832-e*.5;RZ.lin(x+Math.cos(a)*r*.78,y+Math.sin(a)*r*.28,x+Math.cos(b)*r*.78,y+Math.sin(b)*r*.28,2)}},
 /* destello de 4 puntas */
 brillo(x,y,R,P,dl){RZ.fx(.4,p=>{const r=R*(p<.25?p*4:1-(p-.25)/.75);for(let d=0;d<r;d+=2){const z=Math.max(2,(1-d/r)*R*.16);ctx.fillStyle=d<r*.55?P.w:P.l;RZ.b(x+d-z/2,y-z/2,z);RZ.b(x-d-z/2,y-z/2,z);RZ.b(x-z/2,y+d-z/2,z);RZ.b(x-z/2,y-d-z/2,z)}},dl)},
 /* cuadro de impacto: un solo blanco y un solo negro con rayas hacia el golpe */
 impacto(x,y,P,L){RZ.fx(L>4?.2:.14,p=>{const B=p<.35;ctx.fillStyle=B?P.w:'#0a0612';ctx.globalAlpha=B?.7:.82;ctx.fillRect(-W,-H,W*3,H*4);ctx.globalAlpha=1;ctx.fillStyle=B?P.c:P.w;for(let i=0;i<(L>4?26:16);i++){const a=i*2.399+.2,r0=46+(i*31)%40,r1=r0+110+(i*53)%160;ctx.beginPath();ctx.moveTo(x+Math.cos(a)*r0,y+Math.sin(a)*r0);ctx.lineTo(x+Math.cos(a-.03)*r1,y+Math.sin(a-.03)*r1);ctx.lineTo(x+Math.cos(a+.03)*r1,y+Math.sin(a+.03)*r1);ctx.fill()}})},
 /* cielo roto (solo Limited Plus) */
 cielo(x,P,T){const G=[];let X=x-W*.62,Y=H*.16;while(X<x+W*.62){const n=[X+14+Math.random()*16,H*.16+(Math.random()-.5)*30];G.push([X,Y,n[0],n[1]]);X=n[0];Y=n[1]}
  return(p,e)=>{const o=p<.2?p/.2:p>.8?(1-p)/.2:1;for(const g of G){const c=1-Math.abs((g[0]+g[2])/2-x)/(W*.66),h=Math.max(0,c)*26*o;for(let k=0;k<=6;k++){const xx=g[0]+(g[2]-g[0])*k/6,yy=g[1]+(g[3]-g[1])*k/6;ctx.fillStyle=P.d;RZ.b(xx,yy-h/2-4,4,h+8);ctx.fillStyle=P.l;RZ.b(xx,yy-h/2-2,4,h+4);if(h>3){ctx.fillStyle=P.w;RZ.b(xx,yy-h/2+2,4,h-4)}}}}},
 /* escenario detras de la pelea mientras corre la ulti */
 cv:null,
 escena(id,L,x,y,yp,T){const P=RZ.pal(id),lo=RZ.low(),_=RZ.id=id,M=Array.from({length:lo?8:[0,0,14,26,40,60][L]},(_,i)=>({x:Math.random()*W,s:.35+Math.random()*.8,o:Math.random(),z:Math.random()<.3?4:2})),K=L>4?RZ.cielo(x,P,T):null;
  RZ.L.push({t:0,T,d:(p,e)=>{const o=Math.min(1,p*8,(1-p)*8);if(L>2)RZ.fondo(id,L,x,y,P,o,e,lo);if(K)K(p,e);
    if(L>3){const R=70+L*9;ctx.fillStyle=P.d;RZ.elip(x,y,R+4,R+4,4,0,0);ctx.fillStyle=P.l;RZ.elip(x,y,R,R,2,5,e*1.1);if(L>4){ctx.fillStyle=P.c;RZ.elip(x,y,R+14,R+14,4,3,-e*.7);for(let i=0;i<12;i++){const a=i/12*6.2832-e*.7;ctx.fillStyle=P.w;RZ.lin(x+Math.cos(a)*(R+20),y+Math.sin(a)*(R+20),x+Math.cos(a)*(R+(i%3?28:42)),y+Math.sin(a)*(R+(i%3?28:42)),2)}}}
    RZ.sello(x,yp,[0,0,92,116,134,150][L],P,[0,0,4,5,6,8][L],p,e);
    for(const m of M){const q=(m.o+e*m.s*.6)%1;ctx.fillStyle=q<.5?P.l:P.c;if(q<.85||Math.floor(e*20)%2)RZ.b(m.x+Math.sin(e*2+m.o*9)*6,yp+20-q*H*.62,m.z,m.z+(L>3?4:0))}}})},
 /* fondo de la ulti, sin rayos. A: solo la pelea a oscuras · B: noche de su color con particulas · C: foco de luz sobre el golpe */
 modo:'A',part:{lubu:'brasa',brisa:'viento',rider:'brasa'},
 fondo(id,L,x,y,P,o,e,lo){const M=RZ.modo;if(M==='A'){ctx.globalAlpha=o*[0,0,0,.3,.42,.55][L];ctx.fillStyle='#07040c';ctx.fillRect(-W,-H,W*3,H*4);ctx.globalAlpha=1;return}
  if(M==='B'){const n=14,h=(H+Y0)/n,c=RZ.pal(id).c;ctx.globalAlpha=o*.94;for(let i=0;i<n;i++){ctx.fillStyle=RZ.mix(c,'#07040f',.97-.3*(i/n)**1.5);ctx.fillRect(-W,Math.round(-Y0+i*h),W*3,Math.ceil(h)+1)}ctx.fillRect(-W,H-1,W*3,H);ctx.globalAlpha=o;
   for(let i=0;i<(lo?14:46);i++){const r=(i*.6180339)%1,q=(i*.7548777+e*(.1+r*.35))%1,k=RZ.part[id];if(k==='viento'){const X=((r+e*(.5+r))%1.2)*W*1.2-40,Y=-Y0+((i*.7548)%1)*(H+Y0);ctx.fillStyle=i%3?P.d:P.c;RZ.b(X,Y+Math.sin(X*.03+i)*6,14+i%4*10,2)}else{const X=r*W+Math.sin(e*2+i)*8,Y=H-q*(H+Y0);ctx.fillStyle=i%4?P.c:P.l;RZ.b(X,Y,i%5?2:4,i%5?2:4)}}ctx.globalAlpha=1;return}
  const c=RZ.cv||(RZ.cv=document.createElement('canvas')),w=Math.ceil(W/4)+6,h=Math.ceil((H+Y0)/4)+6;if(c.width!==w||c.height!==h){c.width=w;c.height=h}const g=c.getContext('2d');g.globalCompositeOperation='source-over';g.clearRect(0,0,w,h);const X=x/4+3,Y=(y+Y0)/4+3,R=(L>4?46:L>3?42:38)*Math.min(1,e*4)+Math.sin(e*9);
  for(const[k,a]of[[1.5,.96],[1.25,.8],[1,.45]]){g.globalCompositeOperation='source-over';if(k===1.5){g.fillStyle='rgba(5,3,10,.95)';g.fillRect(0,0,w,h)}g.globalCompositeOperation='destination-out';g.fillStyle='rgba(0,0,0,'+(k===1.5?.35:k===1.25?.5:.75)+')';for(let yy=-Math.ceil(R*k);yy<=R*k;yy++){const z=Math.floor(Math.sqrt(Math.max(0,(R*k)**2-yy*yy)));g.fillRect(Math.round(X)-z,Math.round(Y)+yy,z*2,1)}}
  ctx.imageSmoothingEnabled=false;ctx.globalAlpha=o;ctx.drawImage(c,-12,-Y0-12,w*4,h*4);ctx.globalAlpha=1;ctx.imageSmoothingEnabled=true},
 bg(){if(!RZ.L.length)return;if(!tbFoes().length&&!RZ.te&&RZ.L[0].t>.5)RZ.L[0].T=Math.min(RZ.L[0].T,RZ.L[0].t+.4);ctx.save();for(const z of RZ.L){try{z.d(Math.min(1,z.t/z.T),z.t)}catch(e){}}ctx.restore();ctx.globalAlpha=1;ctx.globalAlpha=1;for(const e of foes)if(!e.vt&&!e.dead)foe(e)},
 tick(dt){for(const z of RZ.L)z.t+=dt;if(RZ.L.length)RZ.L=RZ.L.filter(z=>z.t<z.T)},
 /* golpe final de la ulti */
 fin(id,F){const L=RZ.lv(id),P=RZ.pal(id),lo=RZ.low();if(!F.length)return;const x=F.reduce((v,f)=>v+f.x,0)/F.length,y=F.reduce((v,f)=>v+f.y,0)/F.length,yp=Math.max(...F.map(f=>f.p));
  LX(.02,()=>{shk=L<2?Math.min(shk,RZ.sh[L]):Math.max(shk,RZ.sh[L])});if(!L)return;
  if(L>3&&!lo)RZ.impacto(x,y,P,L);for(let k=0;k<RZ.an[L];k++)RZ.onda(x,y,[0,54,84,120,165,215][L]*(1-k*.16),P,k*.09);
  RZ.chispas(x,y,RZ.ch[L],P,[0,60,95,130,170,215][L]);if(L>1)RZ.brillo(x,y,[0,0,46,72,100,130][L],P,L>3?.1:0);
  if(L>2){F.slice(0,4).forEach((f,k)=>RZ.col(f.x,f.p,[0,0,0,22,32,42][L],P,.05+k*.07,L>4?.85:.6));RZ.grieta(x,yp,[0,0,0,5,7,10][L],[0,0,0,80,115,150][L],P);RZ.onda(x,yp,[0,0,0,110,150,190][L],P,.08,.36)}
  if(L>4){RZ.onda(x,y,240,P,.32);RZ.chispas(x,y-20,lo?10:30,{...P,l:'#fff3b0',c:'#ffd23f'},240)}},
 /* golpe de una habilidad */
 toque(id,e){const L=RZ.lv(id);if(!L)return;const P=RZ.pal(id),x=e.x+(e.pl||0),y=e.y,p=footY(e);RZ.chispas(x,y,[0,5,9,14,20,28][L],P,[0,34,48,62,78,96][L]);if(L>1)RZ.onda(x,y,[0,0,38,52,66,82][L],P);
  if(L>2){RZ.col(x,p,[0,0,0,12,18,24][L],P,.02,.42);RZ.onda(x,p,[0,0,0,46,62,78][L],P,.05,.36)}if(L>3){RZ.grieta(x,p,L+1,56+L*6,P);RZ.brillo(x,y,L*10,P);shk=Math.max(shk,.7)}if(L>4&&!RZ.low())fx.push({k:'flash',t:.16,c:P.l})},
 foes:()=>tbFoes().map(e=>({x:e.x+(e.pl||0),y:e.y,p:footY(e)}))};
{const f0=pxFx,h0=lrHits,l0=limScene,t0=pxTeam,d0=lHit;
 const mia=(id,m)=>id&&s.team.includes(id)&&!CRB?hs(id).m===m||ovU!=null&&s.team[ovU]===id:id&&s.team.includes(id);
 pxFx=function(k,x,y,o){const q=/^px_([a-z]+)_([su])\d?$/.exec(k),id=q&&q[1],n=fx.length;if(!q||!RD[id]||!mia(id,q[2]==='u'?3:2))return f0.apply(this,arguments);const L=RZ.lv(id);
  if(q[2]==='u'){const X=typeof x==='function'?x():x,F=RZ.foes(),yp=F.length?Math.max(...F.map(f=>f.p)):y,m=VX[pxSk(k)];if(L>1&&m){RZ.L.length=0;const te=RZ.te===id;RZ.escena(id,L,X,te?y-60:F.length?F.reduce((v,f)=>v+f.y,0)/F.length:y,te?y:yp,m.fn/((o&&o.fps)||20))}
   if(W>=330&&RZ.k[L]<1)o={...o,sc:((o&&o.sc)||1)*RZ.k[L]}}
  else if(L>2&&typeof x!=='function'||L>2&&T-(RZ.ts||-9)>.25){RZ.ts=T;const P=RZ.pal(id),R=[0,0,0,40,50,60][L];RZ.back(.9,(p,e)=>RZ.sello(typeof x==='function'?x():x,typeof x==='function'?(tbFoes().reduce((b,e)=>!b||Math.abs(e.x-x())<Math.abs(b.x-x())?e:b,null)||{y:y}).y+34:y,R,P,[0,0,0,5,6,8][L],p,e))}
  return f0.call(this,k,x,y,o)};
 lrHits=function(id,o){if(o.H.length)LX(Math.max(...o.H)-.001,()=>RZ.fin(id,RZ.foes()));return h0.apply(this,arguments)};
 limScene=function(id,o){LX(Math.max(...o.H)-.001,()=>RZ.fin(id,RZ.foes()));return l0.apply(this,arguments)};
 pxTeam=function(id){RZ.te=id;try{t0.apply(this,arguments)}finally{RZ.te=0}LX(1.2,()=>RZ.fin(id,s.team.map((h,j)=>h&&hhAlive(h)?feet(j):null).filter(Boolean).map(f=>({x:f.x,y:f.y-34,p:f.y}))))};
 lHit=function(id,e){const r=d0.apply(this,arguments);if(r&&s.team.includes(id)&&hs(id).m===2&&ovU==null)RZ.toque(id,e);return r};
 const u0=ultTick;ultTick=function(dt){RZ.tick(dt);return u0.apply(this,arguments)}}
