/* ===== TEMPORADA (fx_kit/temporada.js): una barra que sube por el mastil con todo tu avance; al llenarla ganas a la heroina de la temporada =====
   SSN: numeros para ajustar. max = puntos para ganarla; F = de donde salen (v = cuanto llevas, t = tope, p = puntos por cada uno) */
const SSN={id:1,h:'claude',n:'Temporada 1',max:1000,F:[
 {k:'c',n:'Campaña',c:'#ff9a3a',d:'#c4601a',l:'#ffd08a',p:1,t:600,v:()=>unlSt()-1,tx:v=>v+(v===1?' etapa':' etapas'),go:'m_map'},
 {k:'h',n:'Heroínas',c:'#ff6a9c',d:'#b83060',l:'#ffc0d6',p:5,t:0,v:()=>Object.keys(s.own).filter(q=>RD[q]&&q!==SSN.h).length,tx:(v,t)=>v+' de '+t,go:'rec'},
 {k:'t',n:'Torre',c:'#8a7cf0',d:'#4f3fb0',l:'#cfc6ff',p:1,t:300,v:()=>Math.max(0,(s.tower||1)-1),tx:v=>'Piso '+v,go:'m_tower'}]};
SSN.F[1].t=ROSTER.filter(r=>r.id!==SSN.h).length;
const ssN=n=>n.toLocaleString('en-US'),ssGet=()=>SSN.F.map(f=>Math.max(0,Math.min(f.t,f.v()|0))),ssPts=()=>ssGet().reduce((q,v,i)=>q+v*SSN.F[i].p,0),ssHas=()=>!!(s.ssn&&s.ssn[SSN.id])||!!s.own[SSN.h]&&!CLX,ssDot=()=>!ssHas()&&ssPts()>=SSN.max;
{const e=['m_ssn','star','Temporada',()=>ssDot(),null,null];RAILS[0].splice(Math.max(0,RAILS[0].findIndex(q=>q[0]==='m_mev')),0,e);EVT.splice(1,0,e)}
SCRT.m_ssn=SSN.n;UNL.m_ssn=15;UNLN[15]=SSN.n;NU.m_ssn={if:()=>true};
LEC.splice(LEC.findIndex(q=>q.k==='l_nov'),0,{k:'l_ssn'+SSN.id,n:15,si:()=>!ssHas(),L:[lIr('¡Empezó la Temporada 1! El premio es Claude.','#lobby .lbb[data-go="m_ssn"]','m_ssn'),lVe('m_ssn','Todo lo que avances llena la barra: cada etapa y cada piso de la Torre dan 1 punto, y cada heroína distinta da 5. Con 1,000 te llevas a Claude.')]});
/* ---- pantalla ---- */
let SSG=null;
LAY.m_ssn=()=>{const G=ssGet(),P=ssPts(),got=ssHas(),q=Math.min(1,P/SSN.max),PN=$('#panel'),W=PN.clientWidth||innerWidth,H=Math.max(560,PN.clientHeight||innerHeight-110),h=RD[SSN.h],bx=Math.round(W*.25),yt=236,yb=H-150,yf=Math.round(yb-(yb-yt)*q),me=lobHid();
 SSG={W,H,bx,yt,yb,G,q};setTimeout(ssAnim,0);if(typeof clWarm==='function')setTimeout(clWarm,400);
 return `<div class="nu n-ssn" style="height:${H}px"><canvas id="sscv" style="width:${W}px;height:${H}px"></canvas>${nttl(SSN.n)}
 <div class="ssh" style="left:${bx-84}px;top:${yt-22-136}px">${uh(SSN.h,136,168)}</div>
 ${got?'':`<div class="ssm" style="left:${Math.min(bx+6,W-60)}px;top:${Math.max(yt-20,yf-46)}px">${uh(me,52,56)}</div>`}
 <div class="ssn"><em class="hti" data-t="HÉROES">HÉROES</em><b>${h.n}</b><small>${got?'¡Ya es tuya!':P>=SSN.max?'¡Ya la puedes reclamar!':'Llena la barra y es tuya'}</small></div>
 <div class="ssf" style="top:${yt+2}px;left:${bx+Math.round(W*.185)}px">${SSN.F.map((f,i)=>`<button data-nu="ssgo" data-k="${f.go}" style="--c:${f.c};--d:${f.d}"><span><b>${f.n}</b><small>${f.tx(G[i],f.t)}</small></span><em>+${G[i]*f.p}</em></button>`).join('')}<p>Cada etapa y cada piso dan 1 punto. Cada heroína distinta da 5.</p></div>
 <div class="ssb"><div class="nrow"><b>${got?`¡${h.n} ya está en tu equipo!`:P>=SSN.max?'¡Llenaste la barra!':`Te faltan ${ssN(SSN.max-P)} puntos`}</b><span>${ssN(Math.min(P,SSN.max))} de ${ssN(SSN.max)}</span></div><div class="nxbt">${got?nb('Ver a '+h.n,'data-nu="ssver"','big'):P>=SSN.max?nb('Reclamar a '+h.n,'data-nu="ssget"','big'):nb('Probar a '+h.n,'data-nu="clp"','c')+nb('Seguir jugando','data-nu="ssplay"','big')}</div></div></div>`};
Object.assign(NUA,{ssgo:d=>{setTab(d.k);$('#panel').scrollTop=0},ssplay:()=>closeSheet(),ssver:()=>heroCard(SSN.h),
 ssget:()=>{if(!ssDot())return;(s.ssn=s.ssn||{})[SSN.id]=Date.now();obtQ=[];mevHero(SSN.h);save();setTab('m_ssn');obtWin(RD[SSN.h].n+' se une a ti',SSN.n);SFX.play('rare')}});
/* escena: cielo de atardecer, mar, cubierta, red de cuerdas y el mastil que se llena. Todo en pixeles de 2 */
function ssAnim(){if(SSG.on)return;SSG.on=1;const me=SSG;let la=0;const A=ssFondo(me);const step=now=>{const c=document.getElementById('sscv');if(!c||SSG!==me||tab!=='m_ssn')return;requestAnimationFrame(step);if(now-la<80)return;la=now;/* la barra de flechas acorta la pantalla al abrir */{const h=$('#panel').clientHeight;if(h>0&&Math.max(560,h)!==me.H){setTab('m_ssn');return}}ssDraw(c,A,me,now/1000)};requestAnimationFrame(step)}
const ssR=n=>{let a=n;return()=>(a=(a*16807+7)%2147483647)/2147483647};
function ssFondo(M){const w=Math.ceil(M.W/2),h=Math.ceil(M.H/2),c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),P=(f,x,y,a,b)=>{g.fillStyle=f;g.fillRect(Math.round(x),Math.round(y),a,b)},R=ssR(77),hz=Math.round(M.yb/2+4);
 const C=['#1b1f4e','#2b2d6e','#46408c','#6d4f9e','#a45f9c','#dc7a86','#f9a070','#ffcb7a'],B=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]];
 for(let y=0;y<hz;y+=2)for(let x=0;x<w;x+=2){const v=Math.pow(y/hz,1.15)*(C.length-1),i=Math.floor(v),f=(v-i)*16>B[(y/2)&3][(x/2)&3]?1:0;P(C[Math.min(C.length-1,i+f)],x,y,2,2)}
 for(let i=0;i<46;i++){const x=R()*w,y=R()*hz*.5;P(R()<.3?'#ffffff':'#b8b4f0',x,y,1,1);if(i%9===0){P('#fff',x-1,y,3,1);P('#fff',x,y-1,1,3)}}
 {const mx=Math.round(w*.80),my=Math.round(hz*.90),r=30;for(let y=-r;y<=r;y++){const z=Math.floor(Math.sqrt(r*r-y*y));if(my+y<hz)P(y<-10?'#fff6c8':y<8?'#ffe796':'#ffd070',mx-z,my+y,z*2,1)}}
 const nube=(x,y,n,a,b)=>{const q=[];for(let i=0;i<n;i++)q.push([x+i*9+R()*4,y-R()*5,5+R()*6*Math.sin((i+.5)/n*3.14)+3]);for(const[X,Y,r]of q)for(let j=-r;j<=r*.5;j++){const z=Math.sqrt(r*r-j*j);P(b,X-z,Y+j+2,z*2,1)}for(const[X,Y,r]of q)for(let j=-r;j<=r*.3;j++){const z=Math.sqrt(r*r-j*j);P(a,X-z,Y+j,z*2,1)}};
 nube(w*.62,hz*.36,6,'#8a6ab4','#5f4c96');nube(-6,hz*.52,5,'#c87ca4','#94609e');nube(w*.70,hz*.62,7,'#f0a08c','#c87490');nube(w*.02,hz*.80,5,'#ffc48c','#ea9080');
 /* red de cuerdas a los dos lados del mastil */
 const bx=M.bx/2,t=M.yt/2+4,b=M.yb/2+6,L=(x0,y0,x1,y1,f,z)=>{const n=Math.max(1,Math.round(Math.hypot(x1-x0,y1-y0)));for(let i=0;i<=n;i++)P(f,x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,z,z)};
 for(const d of[-1,1]){const X=(k,y)=>bx+d*(9+k*(5+27*(y-t)/(b-t)));for(let y=t+8;y<b;y+=9){L(X(.1,y),y,X(1,y),y+1,'#3a2418',2);L(X(.1,y),y,X(1,y),y+1,'#c89a5a',1)}for(const k of[.45,1]){L(X(k,t),t,X(k,b),b,'#3a2418',3);L(X(k,t),t,X(k,b),b,'#d8ac68',1)}}
 /* mastil */
 P('#17110a',bx-12,t-6,24,b-t+30);P('#7a4a26',bx-11,t-6,22,b-t+30);P('#a86c38',bx-11,t-6,4,b-t+30);P('#54301a',bx+8,t-6,3,b-t+30);
 /* cofa */
 const ny=M.yt/2-13;P('#17110a',bx-37,ny-1,74,16);P('#a86c38',bx-36,ny,72,5);P('#d89a58',bx-36,ny,72,1);P('#7a4a26',bx-32,ny+5,64,9);for(let i=0;i<8;i++)P('#54301a',bx-32+i*9,ny+5,1,9);P('#ffc93f',bx-33,ny+7,66,2);P('#17110a',bx-22,ny+15,44,3);
 return{c,w,h,hz,P}}
function ssDraw(c,A,M,t){if(c.width!==A.w){c.width=A.w;c.height=A.h}const g=c.getContext('2d'),{w,h,hz}=A,P=(f,x,y,a,b)=>{g.fillStyle=f;g.fillRect(Math.round(x),Math.round(y),Math.round(a),Math.round(b))};g.drawImage(A.c,0,0);const bx=Math.round(M.bx/2),y0=Math.round(M.yt/2)+8,y1=Math.round(M.yb/2),H=y1-y0;
 /* mar */
 for(const[i,f]of['#3f8fc0','#2c6ea8','#1f5490'].entries()){const by=hz+i*9;for(let x=0;x<w;x+=2){const y=by+Math.round(Math.sin(x*.09+t*(1.2-i*.3)+i*2)*2);P(f,x,y,2,h-y);P(i?'#8fd0ea':'#ffe0a0',x,y,2,1)}}
 /* cubierta */
 const dk=Math.round(M.yb/2)+16;P('#17110a',0,dk-1,bx+62,h);P('#b87a44',0,dk,bx+61,3);P('#8a5630',0,dk+3,bx+61,h);for(let y=dk+9;y<h;y+=9)P('#6a3f22',0,y,bx+61,1);P('#17110a',bx+61,dk,2,h);
 /* barra: tubo de vidrio dentro del mastil, un color por fuente */
 P('#17110a',bx-8,y0-2,16,H+4);P('#2a1c3a',bx-6,y0,12,H);let y=y1,z=0;const k=H/SSN.max;
 M.G.forEach((v,i)=>{const F=SSN.F[i],e=Math.min(v*F.p,SSN.max-z),n=e*k;if(n<=0)return;z+=e;P(F.c,bx-6,y-n,12,n);P(F.l,bx-5,y-n,2,n);P(F.d,bx+4,y-n,2,n);y-=n;if(n>3)P('#ffffff',bx-6,y,12,1)});
 if(z){const n=z*k;for(let i=0;i<7;i++){const u=(t*.22+i*.37)%1;P('#ffffff',bx-3+(i*5)%8,y1-n*u,1,2)}const s0=((t*.45)%1.4)*n;if(s0<n-4)P('#ffffff66',bx-6,y1-s0-4,12,4);if(z<SSN.max){P('#fff3b0',bx-6,y,12,2);if(Math.floor(t*3)%2)P('#ffffff',bx-8,y,16,1)}}
 for(let i=0;i<20;i++){const Y=y1-H*i/20;if(i)P('#17110a',bx-6,Y,i%5?3:12,1)}
 /* banderin de la calavera, arriba a la derecha de la cofa */
 }
/* ---- globo en el inicio ---- */
{const b=document.createElement('button');b.className='lbb ssl nlx';b.dataset.go='m_ssn';b.innerHTML='<span class="nlf"></span><span class="tg2">Temporada</span><em>1</em><small></small>';$('#lobby').appendChild(b);let k='',n=0;
 const n0=nuLob;nuLob=function(){n0.apply(this,arguments);if(!LOB.on)return;if(!(++n%20))b.classList.toggle('dot',unlOk('m_ssn')&&ssDot());const A=$('#app'),R=A.getBoundingClientRect(),z=[NLB.k,ssPts(),ssHas()].join();if(z===k)return;k=z;
  const u=parseFloat(A.style.getPropertyValue('--u'))||1,y=parseFloat(A.style.getPropertyValue('--y0'))+60+Math.round(50*u)+Math.round(34*u),o=(b.offsetParent||A).getBoundingClientRect(),w=Math.round(92*u);b.style.setProperty('--x',Math.round(12*u-(o.left-R.left))+'px');b.style.setProperty('--y',Math.round(y-(o.top-R.top))+'px');b.style.setProperty('--w',w+'px');
  if(!b.querySelector('.uh'))b.querySelector('.nlf').innerHTML=uh(SSN.h,Math.round(70*u),Math.round(84*u));b.querySelector('small').textContent=ssHas()?'¡Ya es tuya!':`${ssN(Math.min(ssPts(),SSN.max))} de ${ssN(SSN.max)}`}}
{const c=document.createElement('style');c.textContent=`
.n-ssn{position:relative;overflow:hidden;background:#1b1f4e}#sscv{position:absolute;left:0;top:0;image-rendering:pixelated}
.ssh,.ssm,.ssn,.ssf,.ssb{position:absolute}.ssh{width:168px;text-align:center;pointer-events:none}.ssm{pointer-events:none;filter:drop-shadow(0 0 0 #17110a)}
.ssn{left:50%;right:10px;top:74px}.ssn b{display:block;font:400 34px/1 "Lilita One",sans-serif;color:#fff;text-shadow:-2.5px 0 #17110a,2.5px 0 #17110a,0 -2.5px #17110a,0 3.5px #17110a,-1.8px -1.8px #17110a,1.8px 1.8px #17110a,-1.8px 1.8px #17110a,1.8px -1.8px #17110a}.ssn small{display:block;margin-top:7px;font:600 14px/1.15 Fredoka,sans-serif;color:#fff;text-shadow:0 1px 2px #17110a,0 0 4px #17110a}.ssn .hti{font-size:26px}
.ssf{right:12px;display:grid;gap:9px}.ssf button{display:flex;align-items:center;justify-content:space-between;gap:6px;margin:0;padding:8px 10px 10px 15px;border:3.5px solid #17110a;border-radius:14px;background:linear-gradient(90deg,var(--c) 0 8px,#fff4dc 8px);box-shadow:inset 0 -3px 0 #dcc69a;color:#17110a;text-align:left;text-shadow:none;min-height:54px}.ssf button::before{content:none!important}
.ssf b{display:block;font:400 17px/1 "Lilita One",sans-serif}.ssf small{display:block;margin-top:3px;font:600 13px/1.1 Fredoka,sans-serif;color:#7b5a30}.ssf em{font:400 20px/1 "Lilita One",sans-serif;font-style:normal;color:var(--d)}.ssf p{margin:0!important;padding:6px 9px;border-radius:10px;background:#17110acc;font:600 12.5px/1.25 Fredoka,sans-serif;color:#fff}
.ssb{left:12px;right:12px;bottom:12px;padding:11px 13px 13px;border:4px solid #17110a;border-radius:18px;background:#fff4dc}.ssb .nrow{margin:0 0 9px}.ssb .nxbt{display:flex;gap:9px}.ssb .nxbt .nb{flex:1}
#app#app#app#app.lob .nlx.ssl::before{background:radial-gradient(#cfe4ff,#3f6fc8)!important;box-shadow:0 3px 0 #1a2f6a!important}#app#app#app#app.lob .nlx.ssl .tg2,#app#app#app#app.lob .nlx.ssl em{color:#fff!important;text-shadow:-2px 0 #1a2f6a,2px 0 #1a2f6a,0 -2px #1a2f6a,0 2px #1a2f6a,-1.5px -1.5px #1a2f6a,1.5px 1.5px #1a2f6a,-1.5px 1.5px #1a2f6a,1.5px -1.5px #1a2f6a!important}#app#app#app#app.lob .nlx.ssl .tg2{top:52%;left:-6%;right:-6%;font-size:calc(var(--u)*18px)!important}#app#app#app#app.lob .nlx.ssl em{right:auto;left:42%;top:65%;font-size:calc(var(--u)*21px)!important;color:#ffe07a!important}#app#app#app#app.lob .nlx.ssl small{top:86%;left:-2%;right:-2%;background:#3a5fb8}`;document.head.appendChild(c)}
/* fin temporada.js */
