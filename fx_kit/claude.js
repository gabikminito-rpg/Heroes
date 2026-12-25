/* ===== CLAUDE, heroe de temporada (fx_kit/claude.js): pelea con un tambor de 6 balas, sin basico, habilidad ni Ultimate =====
   En su turno eliges hasta 3 balas y el orden (los combos salen del orden), o las 6 de un jalon (Andanada).
   Al gastar la ultima, el monito recarga gratis; despues de la Andanada, recargar le cuesta su siguiente turno.
   CLB: numeros para ajustar (m = veces su dano). CLD: estado de la pelea. */
const CLB={
 f:{n:'Fuego',m:2.4,q:.16,c:'#ff7a2a',l:'#ffd84a',d:'#c8301a',t:'quema 2 turnos'},
 h:{n:'Hielo',m:2,dl:.3,c:'#6fd8ff',l:'#ffffff',d:'#2a78d8',t:'retrasa su turno'},
 r:{n:'Rebote',m:2,sal:1.7,solo:.8,c:'#8ee05a',l:'#f0ffd0',d:'#2f8a3a',t:'salta a 2 más'},
 d:{n:'Dorada',m:2.3,c:'#ffc93f',l:'#fff8c8',d:'#c8861a',t:'siempre crítica'},
 expl:2.2,gracia:1.5,max:3,
 /* Andanada: cada bala va a un enemigo distinto (and) y el canonazo del galeon le pega a todos los demas (can); si solo queda uno, le pega a ese (can1) */and:.9,can:2,can1:.5};
/* laminas finas de fx_kit/claude_fx.py (1 pixel = 2/3 de pixel del juego). Los nombres llevan la huella del archivo: si cambia el dibujo cambia el nombre, y el celular nunca mezcla uno viejo con el codigo nuevo. Lo escribe claude_pon.py */
const CLV=/*laminas*/{"c":["a/cl_c_7aefb1.webp",450,450,20,9],"d":["a/cl_d_695800.webp",300,324,30,13],"f":["a/cl_f_7d6ad8.webp",300,324,28,13],"g":["a/cl_g_8ff290.webp",450,450,1,1],"h":["a/cl_h_58be00.webp",300,324,32,13],"k":["a/cl_k_53119c.webp",450,450,1,1],"r":["a/cl_r_2b2053.webp",300,300,26,13],"s":["a/cl_s_7ec375.webp",234,255,40,17],"u":["a/cl_u_c944ef.webp",510,354,14,8],"vd":["a/cl_vd_52920d.webp",225,72,12,12],"vf":["a/cl_vf_bb2a19.webp",225,72,12,12],"vh":["a/cl_vh_313ee8.webp",225,72,12,12],"vr":["a/cl_vr_b40af2.webp",225,72,12,12],"x":["a/cl_x_f63999.webp",435,450,30,9]}/*fin*/,CLN={vf:[122,24],vh:[122,24],vr:[122,24],vd:[122,24],f:[100,192],h:[100,196],r:[100,100],d:[100,196],x:[145,264],s:[78,80],u:[170,208],c:[150,150],g:[150,150],k:[150,150]};
for(const k in CLV){const[src,cw,ch,fn,cols]=CLV[k];VX['px_claude_'+k]={src,cw,ch,ax:CLN[k][0]*1.5,ay:CLN[k][1]*1.5,fn,cols}}
/* carga por adelantado; si una imagen falla por la red, la vuelve a pedir */
const clPide=src=>{const im=limg(src);if(im&&!im._v){im._v=1;im.addEventListener('error',()=>{if((im._r=(im._r||0)+1)<6)setTimeout(()=>{im.src=src+'?r='+im._r},500*im._r)})}return im},clVa=im=>!!(im&&im.complete&&im.naturalWidth),clFx=k=>{const im=clPide(VX['px_claude_'+k].src);return clVa(im)?im:null};
const CLD={b:[],sel:[],rec:0,run:null,k:''};
const clNew=()=>{const o=['f','h','r','d'];while(o.length<6)o.push('fhr'[Math.floor(Math.random()*3)]);for(let i=5;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}return o};
const clLeft=()=>CLD.b.filter(Boolean).length;
/* combos de una lista de balas, en orden */
function clCombo(L){const o=[];L.forEach((k,i)=>{const p=L[i-1];if(k==='f'&&p==='h')o.push('Explosión');else if(k==='h'&&p==='f')o.push('Aturde');else if(k==='r'&&p==='f')o.push('Rebote de fuego');else if(k==='r'&&p==='h')o.push('Rebote helado');else if(k==='d'&&i===L.length-1&&i>1)o.push('Tiro de gracia')});return o}
/* bala en pixel, igual en el menu y en la pelea */
const CLP=['..kkkk..','.kllcck.','klccccdk','klccccdk','kyyyyyok','kyYyyyok','kyYyyyok','kyYyyyok','kyYyyyok','koooooOk','.kkkkkk.'];
function clIco(cv,k){const B=CLB[k],S=3,P={k:'#17110a',l:B.l,c:B.c,d:B.d,y:'#f0c24a',Y:'#fff3b0',o:'#c8861a',O:'#8a5a12'};cv.width=8*S;cv.height=11*S;const g=cv.getContext('2d');CLP.forEach((r,y)=>[...r].forEach((q,x)=>{if(P[q]){g.fillStyle=P[q];g.fillRect(x*S,y*S,S,S)}}))}
/* ---- disparo: sale del canon, viaja y pega ---- */
function clTiro(i,id,k,x,and,gx){const a=tbFoes();if(!a.length)return 0;let e=and?a[x.n%a.length]:x.e&&!x.e.dead&&a.includes(x.e)?x.e:lNear();if(!e)return 0;x.e=e;
 const B=CLB[k],p=x.p,z=ART[id],f=feet(i),mx=f.x+(gx?106:and?z.umx:z.mx)*SK,my=f.y+(gx?-124:and?z.umy:z.my)*SK,last=x.n===x.L-1,gr=!and&&k==='d'&&last&&x.L>2,E=k==='r'&&(p==='f'||p==='h')?p:k,bo=and?CLB.and:1,T=gx?.2:.26,ex=k==='f'&&p==='h';
 SFX.play(k==='d'?'crit':'hit');shk=Math.max(shk,and?.35:.22);clDest(mx,my,gx?54:34,B.c,B.l);if(and){const o=a.filter(q=>q!==e),O=o.length?o:[e];O.forEach((q,j)=>{clCanon(x.n,()=>[q.x+(q.pl||0),q.y-lH(q)*.1],T+.05,j);LX(T+.05,()=>{if(q.dead)return;lHit(id,q,o.length?CLB.can:CLB.can1);clDest(q.x+(q.pl||0),q.y-lH(q)*.1,46,'#ff9a3a','#fff3b0',.24);RZ.chispas(q.x+(q.pl||0),q.y-lH(q)*.1,6,{c:'#ffb040',l:'#fff3b0',d:'#c8601a',w:'#fff'},34)})})}
 clVuela(mx,my,()=>[e.x+(e.pl||0),e.y-lH(e)*.12],k,T);
 LX(T,()=>{if(e.dead){return}const c=CLB[E],r=lHit(id,e,B.m*bo*(gr?CLB.gracia:1),k==='d'?1:0);if(!ex)clPum(e,k,gr,and);if(and&&last&&!gr)clFinal(tbFoes().length?tbFoes():[e]);if(!r)return;clEfe(id,e,E,r[0]);if(gr)lLab(e,'¡TIRO DE GRACIA!','#ffc93f');
  if(ex){shk=Math.max(shk,1.2);lLab(e,'¡EXPLOSIÓN!','#ff8a3d');SFX.play('boss');clExp(tbFoes().length?tbFoes():[e]);for(const q of tbFoes())if(!q.dead)lHit(id,q,CLB.expl*bo)}
  if(k==='h'&&p==='f'&&!e.dead){if(lOk(e)){e.stun=1;lLab(e,'¡ATURDIDO!','#ffd23f')}else lLab(e,'RESISTE','#cfd6e6')}
  if(k==='r'&&!and){const o=tbFoes().filter(q=>q!==e).slice(0,2);if(!o.length&&!e.dead)LX(.2,()=>{if(e.dead)return;lHit(id,e,CLB.r.solo*bo);clPum(e,E,0,1)});
   let A=e;o.forEach((q,j)=>{const D=A;LX(.02+j*.24,()=>{if(q.dead)return;clVuela(D.x+(D.pl||0),D.y-lH(D)*.12,()=>[q.x+(q.pl||0),q.y-lH(q)*.12],k,.22);LX(.22,()=>{if(q.dead)return;const w=lHit(id,q,CLB.r.sal*bo);clPum(q,E,0,1);if(w)clEfe(id,q,E,w[0])})});A=q})}});
 return 1}
function clEfe(id,e,k,d){if(e.dead)return;if(k==='f'){e.brn=2;e.bnd=Math.round(Math.max(e.bnby===id?e.bnd||0:0,d*CLB.f.q));e.bnby=id;fxFire(e.x+(e.pl||0),e.y,.45)}
 else if(k==='h'){if(!tbOn())e.slow=2;else if(tbGet(e)!=null&&!e.clh){e.clh=1;tbSet(e,tbGet(e)+CLB.h.dl*1e4/tbSpd(e));CLD.run&&CLD.run.and||lLab(e,'¡HELADO!','#a8e8ff')}}}
/* destello delgado de 4 puntas */
function clPunta(x,y,R,c,rot,w){ctx.fillStyle=c;ctx.beginPath();for(let i=0;i<8;i++){const a=rot+i*Math.PI/4,r=i%2?R*(w||.09):R*(i%4?.62:1);ctx.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}ctx.closePath();ctx.fill()}
function clDest(x,y,R,c,l,T){fx.push({k:'cb',t:T||.2,T:T||.2,d:f=>{const p=1-f.t/f.T,r=R*(.5+.7*Math.min(1,p*3))*(1-p*p);ctx.globalAlpha=.9;clPunta(x,y,r,c,.1);clPunta(x,y,r*.6,l,.1);clPunta(x,y,r*.55,l,.1+Math.PI/4);ctx.globalAlpha=1;clPunta(x,y,r*.4,'#ffffff',.1,.14)}})}
/* si la lamina todavia no llega, por lo menos salen chispas y un aro: nunca se queda sin efecto */
function clLam(k,x,y,fps,z){if(clFx(k)){pxFx('px_claude_'+k,x,y,{sc:(z||1)*2/3,fps});return 1}const B=CLB[k]||CLB.d,P={c:B.c,l:B.l,d:B.d,w:'#ffffff',k:B.d};RZ.chispas(x,y-40,20,P,70);RZ.onda(x,y-40,60,P);return 0}
/* rosa de los vientos: dos dibujos que giran al reves uno del otro. piso = acostada en el suelo */
function clRosa(x,y,z,T,piso){RZ.back(T,(p,e)=>{const A=clFx('g'),K=clFx('k');if(!A||!K)return;const u=1-Math.pow(1-Math.min(1,e/.24),4),o=Math.max(0,Math.min(1,(T-e)/.35)),q=z*u*(1+.12*(1-o))*2/3;ctx.globalAlpha=Math.ceil(o*6)/6;ctx.imageSmoothingEnabled=true;ctx.translate(x,y);if(piso)ctx.scale(1,.26);
  for(const[im,v]of[[K,-1.1],[A,.75]]){ctx.save();ctx.rotate(v*(e+(1-u)*2));ctx.drawImage(im,-225*q,-225*q,450*q,450*q);ctx.restore()}ctx.globalAlpha=1});if(ovU!=null)fx[fx.length-1].mb=1}
/* la bala vuela girada hacia donde va */
function clVuela(x0,y0,to,k,T){const m=VX['px_claude_v'+k],B=CLB[k];clFx('v'+k);fx.push({k:'cb',t:T,T,d:f=>{const im=clFx('v'+k),p=Math.min(1,1-f.t/f.T),[x1,y1]=to(),n=Math.floor((f.T-f.t)*30)%m.fn,z=2/3;ctx.translate(x0+(x1-x0)*p,y0+(y1-y0)*p);ctx.rotate(Math.atan2(y1-y0,x1-x0));
  /* sale del canon: la cola no se ve atras de ella */const L=Math.min(m.ax,(Math.hypot(x1-x0,y1-y0)*p+6)/z);if(im){ctx.imageSmoothingEnabled=false;ctx.drawImage(im,n%m.cols*m.cw+m.ax-L,Math.floor(n/m.cols)*m.ch,m.cw-m.ax+L,m.ch,-L*z,-m.ay*z,(m.cw-m.ax+L)*z,m.ch*z);ctx.imageSmoothingEnabled=true}
  else{for(const[w,c]of[[4,B.d],[2.6,B.c],[1.2,B.l]]){ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(-L*z,0);ctx.lineTo(0,-w);ctx.lineTo(9,0);ctx.lineTo(0,w);ctx.fill()}}}})}
/* golpe de cada bala; big = Tiro de gracia; r = rapido (rebotes y Andanada) */
function clPum(e,k,big,r){const x=e.x+(e.pl||0),cy=e.y-lH(e)*.12;if(big){const X=Math.min(Math.max(x,96),Math.max(96,W-96)),Y=Math.max(130,cy-8);clRosa(X,Y,.92,1.9);clLam('c',X,Y,22);clLam('d',X,footY(e)+4,22);LX(.1,()=>{if(clFx('s'))pxFx('px_claude_s',X,Y,{sc:2/3,fps:24})});shk=Math.max(shk,1.3);if(!RZ.low())fx.push({k:'flash',t:.18,c:'#fff3b0'});LX(1.25,()=>{shk=Math.max(shk,.6);SFX.play('crit');clDest(X,Y,120,'#ffd75a','#fffbe2',.3)});return}
 if(k==='d')clRosa(x,cy,.52,1.15);clLam(k,x,k==='r'?cy:footY(e)+4,r?30:25)}
function clExp(al){const c=pxMid(al);clLam('x',Math.min(c.x,W-104),c.y+6,22);if(!RZ.low())fx.push({k:'flash',t:.16,c:'#ffe0a0'})}
/* cierre de la Andanada: la rosa grande sobre todo el grupo */
function clFinal(al){const c=pxMid(al),x=Math.min(c.x,W-104),y=Math.max(140,c.cy-10);clRosa(x,y,1.12,1.7);clLam('c',x,y,20,1.1);shk=Math.max(shk,1.4);SFX.play('boss');if(!RZ.low())fx.push({k:'flash',t:.2,c:'#fff3b0'});LX(1.1,()=>{})}
/* ---- el galeon de la Andanada: sale de la neblina atras de los enemigos y suelta un canonazo por cada bala ---- */
const CLG={x:0,y:0};
function clGaleon(){const m=VX.px_claude_u,al=tbFoes();if(!al.length)return;const T=3.5;CLG.x=Math.round(Math.min(Math.max(pxMid(al).x-20,120),W-110));CLG.y=Math.round(Math.max(196,Math.min(...al.map(footY))-66));
 RZ.back(T,(p,e)=>{const im=clFx('u');if(!im)return;const n=Math.floor(e*13)%m.fn,o=Math.min(1,e/.42,(T-e)/.5),u=1-Math.pow(1-Math.min(1,e/.55),3);ctx.globalAlpha=Math.ceil(Math.max(0,o)*7)/7;ctx.imageSmoothingEnabled=false;ctx.drawImage(im,n%m.cols*m.cw,Math.floor(n/m.cols)*m.ch,m.cw,m.ch,CLG.x-170-(1-u)*70+Math.max(0,e-T+.5)*60,CLG.y-208+(1-u)*10,340,236);ctx.imageSmoothingEnabled=true;ctx.globalAlpha=1});fx[fx.length-1].mb=1/* encima del oscurecido de la ulti */}
function clCanon(n,to,T,j){const x0=CLG.x-72+n*28,y0=CLG.y-38,A=p=>{const[x1,y1]=to();return[x0+(x1-x0)*p,y0+(y1-y0)*p-Math.sin(Math.PI*p)*52]};if(!j)clDest(x0,y0,30,'#ff9a3a','#fff3b0',.24);
 if(!j)fx.push({k:'cb',t:.7,T:.7,d:f=>{const p=1-f.t/f.T;for(let i=0;i<6;i++){const a=.5+i*.34,r=(3+i%3*2)*(1-p)+1,d=6+(16+i*4)*(1-(1-p)**3);ctx.globalAlpha=Math.ceil((1-p)*4)/5;ctx.fillStyle=i%2?'#dbe8ff':'#9cb8ee';ctx.beginPath();ctx.arc(x0+Math.cos(a)*d*.8,y0+Math.sin(a)*d*.4-p*12,r,0,7);ctx.fill()}ctx.globalAlpha=1}});
 fx.push({k:'cb',t:T,T,d:f=>{const p=1-f.t/f.T;for(const[w,c]of[[3.4,'#e8961a'],[2,'#ffd75a'],[.9,'#fffbe2']]){ctx.fillStyle=c;ctx.beginPath();const Q=[],N=[];for(let i=0;i<=10;i++){const q=Math.max(0,p-.42*i/10),[x,y]=A(q),[X,Y]=A(Math.min(1,q+.02)),L=Math.hypot(X-x,Y-y)||1,h=w*(1-i/10);Q.push([x-(Y-y)/L*h,y+(X-x)/L*h]);N.unshift([x+(Y-y)/L*h,y-(X-x)/L*h])}for(const z of Q.concat(N))ctx.lineTo(z[0],z[1]);ctx.fill()}
  const[x,y]=A(p);ctx.fillStyle='#17112e';ctx.beginPath();ctx.arc(x,y,4.4,0,7);ctx.fill();ctx.fillStyle='#8fb8f4';ctx.beginPath();ctx.arc(x-1.3,y-1.5,1.4,0,7);ctx.fill()}})}
/* ---- poses propias: b = en la cuerda (al doble, se ve de cerca), e = cae y gira la pistola, g = Tiro de gracia, v = Victoria (ART.claude.x, de skins_kit/lr/clips/poses.py) ---- */
const CLK={k:'',t:0,w:0,go:0,d:0},CLA=1.15;/* e: espera a que se quite el letrero de la etapa; CLA = segundos en la cuerda */
const clIm=k=>{const im=clPide(ART.claude.x[k].src);return clVa(im)?im:null};
{const h0=hero;hero=function(i){if(!CLK.k||CRB||s.team[i]!=='claude'||!CAPM&&tbOn()&&!hhAlive('claude'))return h0.apply(this,arguments);const en=CLK.k==='e',a=ART.claude.x[CLK.k],im=clIm(CLK.k);if(en&&(!CLK.go||CLK.t<CLA))return;if(!im)return h0.apply(this,arguments);
  const n=Math.min(a.n-1,Math.floor((en?CLK.t-CLA:CLK.t)*24)),f=feet(i),q=dpr||1;shd(f.x,f.y-1,17,5);ctx.drawImage(im,n%a.c*a.fw,Math.floor(n/a.c)*a.fh,a.fw,a.fh,Math.round((f.x-a.ax*SK)*q)/q,Math.round((f.y-a.ay*SK)*q)/q,a.fw*SK,a.fh*SK)}}
/* entra columpiandose por el frente de la pantalla, grande, y se va haciendo chica hasta caer en su lugar */
function clEntra(i){const a=ART.claude.x.b,f=feet(i),E1=a.mv[10],F=[f.x+E1[0]*SK,f.y+E1[1]*SK],P0=[-70,Math.min(FH*.80,f.y+300)],P1=[W*1.12,Math.min(FH*.62,f.y+190)],B=u=>[P0[0]*(1-u)*(1-u)+2*P1[0]*u*(1-u)+F[0]*u*u,P0[1]*(1-u)*(1-u)+2*P1[1]*u*(1-u)+F[1]*u*u];
 fx.push({k:'cb',t:CLA,T:CLA,d:fz=>{const im=clIm('b'),t=1-fz.t/fz.T;if(!im)return;const D=(u,al)=>{if(u<0)return;const e=u<.5?1.9*u*u*.55+u*.45*1:0,w=u*u*(3-2*u)*.45+u*.55,n=Math.min(9,Math.floor(u*10)),z=1+1.75*Math.pow(1-w,1.35),K=SK*z,[bx,by]=B(w),m=a.mv[n],X=bx-m[0]*K,Y=by-m[1]*K,ro=(.5-w)*.34;ctx.save();ctx.translate(bx,by);ctx.rotate(ro);ctx.translate(-bx,-by);ctx.globalAlpha=al;
   if(al===1){const[cx,cm]=a.cu[n],x0=X+cx*K,y0=Y-239*K,L=y0+Y0+160;if(L>0){for(const[g,c]of[[2.1*z,'#4a2a14'],[1.2*z,'#b98648'],[.4*z,'#f0cc8a']]){ctx.strokeStyle=c;ctx.lineWidth=g;ctx.beginPath();ctx.moveTo(x0,y0+2);ctx.lineTo(x0+cm*L,y0-L);ctx.stroke()}ctx.strokeStyle='#6a4222';ctx.lineWidth=.8*z;ctx.beginPath();for(let d=0;d<L;d+=5*z){ctx.moveTo(x0+cm*d-1.1*z,y0-d);ctx.lineTo(x0+cm*(d+2.6*z)+1.1*z,y0-d-2.6*z)}ctx.stroke()}}
   ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';ctx.drawImage(im,n%a.c*a.fw,Math.floor(n/a.c)*a.fh,a.fw,a.fh,X-a.ax*K/2,Y-a.ay*K/2,a.fw*K/2,a.fh*K/2);ctx.restore()};
  /* estelas de viento finas */for(let i=0;i<7;i++){const q=t-.05-i*.012,o=(i-3)*13*(1.6-t);if(q<.06)continue;const G=v=>{const w=v*v*(3-2*v)*.45+v*.55,[x,y]=B(w);return[x-o*.3,y+o]};ctx.strokeStyle=i%2?'#ffffff':'#ffe9a8';ctx.globalAlpha=.6*(1-t*.6);ctx.lineWidth=i%3?1:1.8;ctx.beginPath();for(let j=0;j<=8;j++){const[x,y]=G(Math.max(0,q-.20*j/8));ctx.lineTo(x,y)}ctx.stroke()}ctx.globalAlpha=1;
  if(!RZ.low()){D(t-.10,.18);D(t-.05,.34)}D(t,1)}})}
/* letrero de presentacion: HÉROES en azul plateado con el brillo que cruza */
function clLetrero(){const T=1.9;fx.push({k:'cb',t:T,T,d:f=>{const e=f.T-f.t,i=1-Math.pow(1-Math.min(1,e/.3),3),o=Math.min(1,(T-e)/.25),y=FH*.30,H=66,w=W*i;ctx.globalAlpha=o;const G=ctx.createLinearGradient(0,0,W,0);G.addColorStop(0,'#101a4000');G.addColorStop(.2,'#101a40e6');G.addColorStop(.8,'#101a40e6');G.addColorStop(1,'#101a4000');ctx.fillStyle=G;ctx.fillRect(0,y-H/2,W,H);
  for(const s of[-1,1]){const L=ctx.createLinearGradient(W/2-w/2,0,W/2+w/2,0);L.addColorStop(0,'#ffd75a00');L.addColorStop(.5,'#ffd75a');L.addColorStop(1,'#ffd75a00');ctx.fillStyle=L;ctx.fillRect(W/2-w/2,y+s*H/2-.7,w,1.4);ctx.fillRect(W/2-w/2,y+s*(H/2-4)-.35,w,.7)}
  const A=clFx('g');if(A)for(const s of[-1,1]){ctx.save();ctx.translate(W/2+s*(W*.5-34)*i,y);ctx.rotate(s*e*1.4);ctx.imageSmoothingEnabled=true;ctx.drawImage(A,-29,-29,58,58);ctx.restore()}
  ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';const dx=(1-i)*60;const tx=(s,x,y,z,fi,lw)=>{ctx.font=`400 ${z}px "Lilita One",sans-serif`;if(lw){ctx.lineWidth=lw;ctx.strokeStyle='#0c1230';ctx.strokeText(s,x,y)}ctx.fillStyle=fi;ctx.fillText(s,x,y)};
  const V=ctx.createLinearGradient(0,y-24,0,y-6);V.addColorStop(0,'#f6fbff');V.addColorStop(.5,'#b9d6f4');V.addColorStop(.56,'#5f93d6');V.addColorStop(1,'#e6f3ff');tx('HÉROES',W/2-dx,y-16,17,V,4);const c=W/2-60+((e-.25)/.8)*150,S=ctx.createLinearGradient(c-16,0,c+16,0);S.addColorStop(0,'#ffffff00');S.addColorStop(.5,'#ffffff');S.addColorStop(1,'#ffffff00');tx('HÉROES',W/2-dx,y-16,17,S);tx('Claude',W/2+dx,y+9,32,'#ffffff',5);ctx.globalAlpha=1}})}
{const h0=nuHp;nuHp=function(){const i=CLK.k==='e'&&!CLK.d?s.team.indexOf('claude'):-1;if(i<0)return h0.apply(this,arguments);s.team[i]=null;try{h0.apply(this,arguments)}finally{s.team[i]='claude'}}}
const CLT0=['vf','vh','vr','vd','f','h','r','d','c','g','k','x','s','u'];function clWarm(){clIm('b');clIm('e');for(const k of CLT0)clFx(k);clIm('g')}
const clListo=()=>!!clIm('b')&&!!clIm('e')&&CLT0.every(k=>clFx(k));
/* ---- turno ---- */
/* El Tiro de gracia cambia a su propia pose (espejo, de espaldas) y pega una vez en el fogonazo.
   A (hasta 3 balas): su clip regresa al cuadro del fogonazo por cada bala. U (6): un tiro cada 7 cuadros */
const CLT={a:17/24,dt:.42,u:16/24,ud:7/24};
function clDispara(i,id,L,and){const S=hs(id);CLD.run={i,id,L,and,n:0,x:{L:L.length,n:0,p:'',e:null},z:0};for(const e of foes)e.clh=0;S.m=and?3:1;S.t=and?0:Math.max(0,CLT.a-.72);S.f=1;S.cb=null;S.hk=99;if(and)clGaleon()}
function clTick(){const R=CLD.run;if(!R){if(CLK.k==='g')CLK.k='';return}const S=hs(R.id);
 if(CLK.k==='g'){const a=ART.claude.x.g;if(S.m!==1){CLK.k='';return}S.f=1;S.hk=99;S.t=CLT.a+.1;if(R.n<R.L.length&&CLK.t*24>=a.f){R.x.n=R.n;const k=R.L[R.n];if(clTiro(R.i,R.id,k,R.x,0,1))R.n++;else{const h=CLD.b.indexOf(null);if(h>=0)CLD.b[h]=k;R.L.length=R.n}}
  if(CLK.t*24>=a.n){CLK.k='';S.t=99}return}
 if(!R.and&&R.n===R.L.length-1&&R.n>1&&R.L[R.n]==='d'&&S.m===1&&S.t>=CLT.a+CLT.dt&&tbFoes().length&&clIm('g')){CLK.k='g';CLK.t=0;return}
if(S.m!==(R.and?3:1)){const v=R.and&&R.n<R.L.length;CLD.run=null;if(v)return;if(tbOn()&&!R.and&&!clLeft()&&tbFoes().length)clRecarga(R.i,R.id);return}
 S.f=1;S.hk=99;const t=R.and?CLT.u+R.n*CLT.ud:CLT.a;if(R.n<R.L.length&&!R.z&&S.t>=t){const k=R.L[R.n];R.x.n=R.n;
   if(clTiro(R.i,R.id,k,R.x,R.and)){R.x.p=R.and?'':k;/* sin combos en la Andanada */R.n++;R.z=R.and?0:1}else{/* ya no hay a quien darle: las que sobran vuelven al tambor */for(;R.n<R.L.length;R.n++){const h=CLD.b.indexOf(null);if(h>=0)CLD.b[h]=R.L[R.n]}}}
 else if(!R.and&&R.n&&R.n<R.L.length&&S.t>=CLT.a+CLT.dt){S.t=CLT.a;R.z=0}}
function clRecarga(i,id){const S=hs(id);S.m=2;S.t=0;S.f=0;S.hk=0;S.cb=()=>{CLD.b=clNew();CLD.sel=[];CLD.rec=0;const f=feet(i);SFX.play('equip');nums.push({x:Math.max(64,f.x+6),y:f.y-84,t:1.3,txt:'¡RECARGA!',c:'#ffc93f',big:1});RZ.chispas(f.x+14,f.y-34,10,{c:'#ffc93f',l:'#fff3b0',d:'#c8861a',w:'#fff'},40)}}
/* cierra su turno igual que cualquier accion (equipo, Torre, Titanes) */
function clFin(id,k){twAct(id);eqAct(id,k);TB.ph='act';TB.t=0;TB.k=k;ttUse(id,k);tbUI(1)}
/* lo que elegiria un buen jugador: las 6 si hay 3 o mas enemigos; si no, el mejor combo que tenga */
function clMejor(){const N=tbFoes().length;if(clLeft()===6&&N>2)return[0,1,2,3,4,5];const S=[],u=k=>{const j=CLD.b.findIndex((b,i)=>b===k&&!S.includes(i));if(j<0)return 0;S.push(j);return 1},h=k=>CLD.b.includes(k);if(h('h')&&h('f')){u('h');u('f')}else if(N>1&&h('r')){if(h('f'))u('f');u('r')}if(S.length===2)N>1&&u('r')||u('d');for(const k of['f','h','r','d'])while(S.length<Math.min(CLB.max,clLeft())&&u(k));if(S.length===3&&CLD.b[S[0]]==='d')S.push(S.shift());return S}
function clAct(sel){const id='claude',i=s.team.indexOf(id);if(!tbOn()||TB.ph!=='hero'||TB.cur!==id||i<0)return;TB.na=(TB.na||0)+1;
 if(CLD.rec||!clLeft()){clFin(id,'atk');clRecarga(i,id);return}
 if(!sel.length)sel=clMejor();
 const and=sel.length===6;if(!and)sel=sel.slice(0,CLB.max);const L=sel.map(j=>CLD.b[j]);for(const j of sel)CLD.b[j]=null;CLD.sel=[];if(and){CLD.rec=1;ovU=i;cutStart(i,id,'¡Andanada!')}
 const f=feet(i),C=and?['A todos los enemigos']:clCombo(L),n=and?'Andanada':L.map(k=>CLB[k].n).join(' + ');nums.push({x:Math.max(f.x,8+n.length*7.5),y:f.y-118,t:1.7,txt:n,c:RD[id].c,big:1});if(C.length)nums.push({x:Math.max(f.x,8+C[0].length*6),y:f.y-94,t:1.7,txt:C.join(' · '),c:'#fff'});
 clFin(id,and?'ult':'atk');clDispara(i,id,L,and)}
{const r0=tbReset;tbReset=function(){const r=r0.apply(this,arguments);CLD.b=clNew();CLD.sel=[];CLD.rec=0;CLD.run=null;CLK.k='';if(s.team.includes('claude')&&!CRB&&!MIN.on){clWarm();CLK.k='e';CLK.t=CLK.w=CLK.go=CLK.d=0}return r};
 const d0=tbDo;tbDo=function(k){if(TB.cur!=='claude'||TB.ph!=='hero'||k==='tm')return d0.apply(this,arguments);return clAct(s.auto?[]:CLD.sel.slice())};
 const a0=tbAuto;tbAuto=function(){return TB.cur==='claude'?tmAuto('claude')?tbDo('tm'):tbDo('atk'):a0.apply(this,arguments)};
 const x0=lxTick;lxTick=function(dt){x0(dt);if(CLK.k==='e'){const i=s.team.indexOf('claude');if(!CLK.go){CLK.w+=dt;if(clIm('b')&&clIm('e')&&CLK.w>.6&&(!bn||bn.t>1.1)&&i>=0){CLK.go=1;clEntra(i);SFX.play('whoosh')}else if(CLK.w>5)CLK.k=''}else CLK.t+=dt;if(i<0||hs('claude').m||!tbOn())CLK.k='';else if(CLK.go&&!CLK.d&&CLK.t>=CLA){CLK.d=1;const f=feet(i),P={c:'#ffd75a',l:'#fff3b0',d:'#c8861a',w:'#ffffff',k:'#8a5a12'};shk=Math.max(shk,.9);SFX.play('hit');clRosa(f.x,f.y-1,.62,1.7,1);RZ.chispas(f.x,f.y-6,16,P,64);clDest(f.x,f.y-20,60,'#ffd75a','#fffbe2',.26);clLetrero()}if(CLK.t>=CLA+ART.claude.x.e.n/24)CLK.k=''}else if(CLK.k)CLK.t+=dt;clTick()};
 /* despues de la Andanada su turno se va en recargar, solo */
 const k0=tbTick;tbTick=function(dt){/* nadie ataca hasta que termine de entrar; con Autopasar solo hasta que cae */if(CLK.k==='e'&&!(s.ap&&CLK.d&&CLK.t>CLA+.3)&&tbOn()&&TB.on&&TB.ph==='wait'&&TB.md===mode&&(TB.clw=(TB.clw||0)+dt)<6.5){tbFX=.18;return}if(CLK.k!=='e')TB.clw=0;const r=k0.apply(this,arguments);if(tbOn()&&TB.ph==='hero'&&TB.cur==='claude'&&CLD.rec&&TB.t>.45)clAct([]);return r};
 const l0=skList;skList=function(id){if(id!=='claude')return l0(id);const L=l0(id).filter(q=>q.cl==='t');return[
  {ic:'cl_f',cl:'b',n:'Tambor',tag:'Hasta 3 balas por turno',d:'No tiene básico, habilidad ni Ultimate: tiene 6 balas a la vista y tú eliges cuáles dispara y en qué orden. Fuego quema 2 turnos. Hielo retrasa al enemigo. Rebote salta a otros 2. Dorada siempre es crítica. Al acabarse, el monito recarga gratis con balas nuevas.'},
  {ic:'cl_h',cl:'s',n:'Combos',tag:'Con 2 o 3 balas · mejor contra uno',d:'Salen del orden y le pegan duro al mismo enemigo. Hielo y luego Fuego: explosión a todos. Fuego y luego Hielo: aturde. Fuego o Hielo y luego Rebote: el rebote lleva ese efecto. Dorada al final de 3 o más: tiro de gracia, 50% más de daño.'},
  {ic:'cl_d',cl:'u',n:'Andanada',tag:'Con el tambor lleno · mejor contra grupos',d:'Dispara las 6 balas, cada una a un enemigo distinto, y su galeón les pega a todos los demás con cada cañonazo. No hace combos y su siguiente turno lo gasta en recargar.'},...L]};
 const i0=skIco;skIco=function(cv,k){if(!/^cl_/.test(k))return i0(cv,k);const t=document.createElement('canvas');clIco(t,k[3]);cv.width=cv.height=48;const g=cv.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(t,8,2,32,44)};
 const h0=skillsEl&&nuBat;nuBat=function(){h0();if(tbOn()){const i=s.team.indexOf('claude'),w=i>=0&&skillsEl.querySelectorAll('.skw')[i];if(w){const u=(clLeft()/6*100).toFixed(0)+'%';if(w.style.getPropertyValue('--u')!==u)w.style.setProperty('--u',u)}}}}
/* sin turnos (Mazmorra, Boveda y Horda): dispara sola y su boton suelta la Andanada */
LMX.claude={sk:(i,id)=>LMX.claude.u(i,id),u:(i,id)=>{if(!tbFoes().length)return;ovU=i;cutStart(i,id,'¡Andanada!');clDispara(i,id,clNew(),1)}};LRT.claude=16;LR_C.claude='#ffc93f';PFX.claude='px_dakota_a';ULB.claude='6 balas';
/* ---- menu: el tambor ---- */
{const f0=nuFan;nuFan=function(mi,id){const on=id==='claude';mi.classList.toggle('cldr',on);if(!on)return f0.apply(this,arguments);
  if(CLD.rec||!clLeft()){mi.innerHTML='<b class="clm">Recarga…</b>';return true}
  const S=CLD.sel,L=S.map(j=>CLD.b[j]),n=S.length,C=n===6?[]:clCombo(L),full=clLeft()===6,tm=tmBtn(id);
  mi.innerHTML=`<div class="clw">${CLD.b.map((k,j)=>{const a=(j*60-90)*Math.PI/180,x=74+Math.cos(a)*50,y=74+Math.sin(a)*50,o=S.indexOf(j);return `<button data-cl="${j}" class="${k?'':'no'}${o>=0?' on':''}" ${k?'':'disabled'} style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px" aria-label="${k?'Bala de '+CLB[k].n:'Vacía'}">${k?`<canvas data-b="${k}"></canvas>`:''}${o>=0?`<em>${o+1}</em>`:''}</button>`}).join('')}<button data-cl="go" class="clgo" ${n?'':'disabled'}>${n?'¡Fuego!':'Elige'}</button></div>`+
   `<p class="clh">${n===6?'A todos, sin combos':C.length?C.slice(0,2).join(' + '):n?CLB[L[n-1]].n+': '+CLB[L[n-1]].t:'Hasta 3 balas'}</p>`+(full?`<button data-cl="all" class="clall">${n===6?'¡Andanada!':'Las 6: a todos'}</button>`:'')+(tm?`<button data-tb="tm" class="cltm" ${/disabled/.test(tm)?'disabled':''}>${TMD[id].n}</button>`:'');
  mi.querySelectorAll('canvas[data-b]').forEach(c=>clIco(c,c.dataset.b));
  {const fw=$('#field').clientWidth||W;mi.style.left=Math.round(Math.min(fw-82,Math.max(82,fw*.42)))+'px';const fh=$('#field').clientHeight||FH,t=parseFloat(mi.style.top)||0;mi.style.top=Math.round(Math.max(210,Math.min(fh-190,t)))+'px'}return true};
 $('#tbmini').addEventListener('click',e=>{const b=e.target.closest('[data-cl]');if(!b||b.disabled||s.auto||TB.ph!=='hero'||TB.cur!=='claude')return;const k=b.dataset.cl,S=CLD.sel;
  if(k==='go'||k==='all'&&S.length===6)return clAct(S.slice());
  if(k==='all'){/* completa las que falten, sin mover las que ya elegiste */for(let j=0;j<6;j++)if(!S.includes(j))S.push(j)}
  else{const j=+k,o=S.indexOf(j);if(o>=0)S.splice(S.length>CLB.max?0:o,S.length>CLB.max?6:1);else if(S.length<CLB.max)S.push(j);else{S.shift();S.push(j)}}
  try{SFX.play('coin')}catch(_){}tbUI(1)})}
/* ---- ventana de victoria: solo ella, grande, bailando a 24 cuadros por segundo (el ciclo cierra parejo) y el monito aventando monedas ---- */
{const n0=nuTeam;nuTeam=function(T,h){const o=n0(T,h);return (T||[]).includes('claude')?o.replace('<div class="ntm">','<div class="ntm clsol"><canvas class="clv"></canvas>'):o};
 const mon=(g,x,y,r,a)=>{const c=Math.abs(Math.cos(a)),B=(f,X,Y,w,h)=>{g.fillStyle=f;g.fillRect(Math.round(X/4)*4,Math.round(Y/4)*4,w,h)};for(const[R,f]of[[r+4,'#2e1408'],[r,'#b2620e'],[r-4,'#ffd454']])for(let j=-R;j<R;j+=4){const w=Math.max(4,Math.round(Math.sqrt(R*R-(j+2)*(j+2))*c/4)*4)+(R>r?4:0);B(f,x-w,y+j,w*2,4)}if(c>.4){B('#fff0a8',x-r*c*.5,y-r*.5,4,8);B('#b2620e',x,y-4,4,8)}};
 function paso(now){const L=document.querySelectorAll('#mbox .nvic:not(.lose) canvas.clv');if(!L.length){on=0;return}requestAnimationFrame(paso);const a=ART.claude.x.v,im=clIm('v');if(!im)return;
  for(const c of L){const d=Math.min(3,window.devicePixelRatio||1),h=c.clientHeight,w=c.clientWidth;if(!h||!w)continue;if(c._t==null)c._t=now;const t=(now-c._t)/1000,W2=Math.round(w*d),H2=Math.round(h*d);if(c.width!==W2||c.height!==H2){c.width=W2;c.height=H2}
   /* 1 a 1 o al doble cuando se puede: siempre nitida */let k=H2/(a.fh+66);const z=Math.round(k);if(z>=1&&Math.abs(k/z-1)<.09)k=z;const g=c.getContext('2d'),f=Math.floor(t*24)%a.n;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W2,H2);g.setTransform(k,0,0,k,Math.round(W2/2-8*k),H2-Math.round(6*k));g.imageSmoothingEnabled=k<1;g.imageSmoothingQuality='high';
   g.fillStyle='#17110a44';for(const[x,y,q]of[[-84,-12,168],[-100,-8,200],[-84,-4,168]])g.fillRect(x,y,q,4);
   const M=fr=>{for(let i=0;i<8;i++){const u=(t*.62+i/8)%1;if(t<i*.2||(i%3===0)!==fr)continue;const x=96+(i%2?1:-1)*(34+i*13%52)*u*1.6+20*u,y=-268-Math.sin(Math.min(1,u*1.25)*Math.PI)*(104+i*17%46)+(u>.8?(u-.8)*5*230:0);if(y<-14)mon(g,x,y,i%3?12:16,t*7+i*1.3)}};
   M(false);g.drawImage(im,f%a.c*a.fw,Math.floor(f/a.c)*a.fh,a.fw,a.fh,-Math.round(a.ax),-Math.round(a.ay),a.fw,a.fh);M(true)}}
 /* se encoge lo necesario para que quepan titulo, premios y botones */
 function cabe(){const v=document.querySelector('#mbox .nvic:not(.lose)'),b=v&&v.querySelector('.clsol'),A=document.querySelector('#mbox .acts');if(!b||!A)return;b.style.removeProperty('--clh');const K=[...v.children].filter(e=>e.offsetHeight&&getComputedStyle(e).position!=='absolute');if(!K.length)return;const y0=Math.min(...K.map(e=>e.offsetTop)),y1=Math.max(...K.map(e=>e.offsetTop+e.offsetHeight)),z=parseFloat(getComputedStyle(v).zoom)||1,sob=(y1-y0)*z-(innerHeight-A.offsetHeight-34);if(sob>0)b.style.setProperty('--clh',Math.max(90,b.offsetHeight-sob)+'px')}
 let on=0;const s0=showModal;showModal=function(){const r=s0.apply(this,arguments);if(document.querySelector('#mbox canvas.clv')){cabe();setTimeout(cabe,350);if(!on){on=1;requestAnimationFrame(paso)}}return r};
 const c=document.createElement('style');c.textContent=`#modal #mbox .nvic .clsol .clv{display:block;width:min(100%,330px)!important;height:calc(var(--clh) + 22px)!important}#modal #mbox .nvic .clsol{--clh:226px;height:var(--clh)!important;overflow:visible}.clsol span{display:none}#modal #mbox .nvic .obg:has(>.obc:nth-child(5):last-child){flex-wrap:nowrap!important;gap:4px!important}#modal #mbox .nvic .obg:has(>.obc:nth-child(5):last-child)>.obc{flex:1 1 0!important;min-width:0!important}#modal #mbox .nvic.lose .clv{display:none!important}.nvic.lose .clsol span{display:block}#modal #mbox .nvic.lose .clsol{height:150px!important}`;document.head.appendChild(c)}
/* ---- pelea de prueba: te la presta una pelea en tu etapa, sin recompensas y sin guardar nada ---- */
let CLX=null;
let clEsp=0;function clProbar(n){if(clEsp&&!n)return;if(mode!=='farm'||fighting||KBT||APT||RPL||CLX||ALB.on||s.own.claude){clEsp=0;toast('Termina la pelea actual primero');return}if(!n&&minNo())return;
 /* primero carga todo su arte, para que la prueba nunca salga sin entrada ni efectos */clWarm();if(!clListo()&&(n||0)<60){if(!n)toast('Cargando a Claude…');clEsp=1;setTimeout(()=>clProbar((n||0)+1),200);return}clEsp=0;
 CLX={team:s.team.slice()};RPL={st:s.stage,k:s.kills,bf:s.bossFail};const l=Math.max(1,...s.team.map(id=>(s.own[id]||{l:1}).l));s.own.claude={l,c:0,p:0};s.team=['claude',...s.team.filter(id=>id!=='claude')].slice(0,Math.max(1,Math.min(TMX,CLX.team.length)));
 closeSheet();warmHero('claude');buildSkills();for(const id of s.team)HH[id]=hhMax(id);hp=hhSum();s.kills=NEED;s.bossFail=false;foes=[];startBoss();if(mode==='boss')fighting=true;else clVuelve()}
function clVuelve(){if(!CLX)return;s.team=CLX.team;delete s.own.claude;delete HH.claude;CLX=null;if(RPL){s.stage=RPL.st;s.kills=RPL.k;s.bossFail=RPL.bf;RPL=null}buildSkills();hhSync();save();setTab(tab)}
{const e0=endMode;endMode=function(win){const T=CLX&&s.team.slice(),r=e0.apply(this,arguments);if(CLX&&mode==='farm'&&!RPL){clVuelve();if(win)clGano(T)}return r};
 /* al ganar la prueba tambien baila; sin recompensas */
 const clGano=T=>{const t0=s.team;s.team=T;try{resWin('Prueba de Claude',3,'',[['Volver','close'],['Otra vez','clr']],{clr:()=>{modal.classList.remove('show');clProbar()}},'Es el premio de la Temporada 1.')}finally{s.team=t0}};
 const q0=LAY.sq;LAY.sq=function(){const h=q0.apply(this,arguments);if(s.own.claude||!s.tut.d)return h;return h.replace('<div class="ntrh',`<button class="clb" data-nu="clp"><i style="background-image:url(a/n_claude_p.webp)"></i><span><b>Claude</b><small>Premio de la Temporada 1</small></span><u>Probar</u></button><div class="ntrh`)};
 NUA.clp=()=>clProbar();if(s.team.includes('claude'))setTimeout(clWarm,2500)}
{const c=document.createElement('style');c.textContent=`
#tbmini.cldr{width:148px;margin-left:-74px;gap:3px}
#tbmini.cldr button{position:relative;min-width:0;max-width:none;min-height:0;margin:0;padding:0;border:0;pointer-events:auto;justify-content:center}#tbmini.cldr button::before{content:none!important}
.clw{position:relative;width:148px;height:148px;border-radius:50%;background:radial-gradient(#5b4a35 0 26%,#8c7a60 27% 92%,#6a5a44 93%);border:3px solid #17110a;box-sizing:border-box;box-shadow:inset 0 3px 0 #b8a482,0 3px 0 #17110a66}
#tbmini.cldr .clw>button{position:absolute;width:44px;height:44px;margin:-25px 0 0 -25px;border:3px solid #17110a;border-radius:50%;background:#fff4dc;box-shadow:inset 0 -3px 0 #dcc69a;display:grid;place-items:center;opacity:1;box-sizing:border-box}
#tbmini.cldr .clw>button.no{background:#2c2218;box-shadow:inset 0 3px 0 #17110a}#tbmini.cldr .clw>button.on{background:#ffc93f;box-shadow:inset 0 -3px 0 #d98f1c,0 0 0 2.5px #fff}
.clw canvas{width:21px;height:29px;image-rendering:pixelated;display:block}.clw em{position:absolute;right:-6px;top:-7px;width:19px;height:19px;border:2.5px solid #17110a;border-radius:50%;background:#e8452f;color:#fff;font:400 13px/18px "Lilita One",sans-serif;text-align:center;box-sizing:content-box}
#tbmini.cldr .clw>.clgo{left:71px;top:71px;width:50px;height:50px;background:#e8452f;box-shadow:inset 0 -3px 0 #a8281a;color:#fff;font:400 13px/1 "Lilita One",sans-serif}#tbmini.cldr .clw>.clgo:disabled{background:#8c806c;box-shadow:none}
.clh,.clm{margin:0;max-width:170px;font:400 13px/1.05 "Lilita One",sans-serif;color:#fff;text-align:center;text-shadow:-1.5px 0 #17110a,1.5px 0 #17110a,0 -1.5px #17110a,0 1.5px #17110a,-1.2px -1.2px #17110a,1.2px 1.2px #17110a,-1.2px 1.2px #17110a,1.2px -1.2px #17110a}
#tbmini.cldr>button{height:34px;padding:0 14px 2px;border:3px solid #17110a;border-radius:11px;background:#ffc93f;box-shadow:inset 0 -3px 0 #d98f1c;color:#17110a;text-shadow:none;font:400 14px/1 "Lilita One",sans-serif}
.clb{display:flex;align-items:center;gap:10px;width:calc(100% - 20px);margin:8px 10px 0;padding:6px 10px;border:3px solid #17110a;border-radius:14px;background:#ffc93f;box-shadow:inset 0 -3px 0 #d98f1c;color:#17110a;text-align:left;font-family:"Lilita One",Fredoka,sans-serif}
.clb i{flex:none;width:44px;height:44px;border:2.5px solid #17110a;border-radius:10px;background:#3a62b8 center/cover no-repeat;image-rendering:pixelated}.clb span{flex:1;min-width:0}.clb b{display:block;font-weight:400;font-size:18px;line-height:1}.clb small{font:600 12px/1.1 Fredoka,sans-serif}.clb u{flex:none;text-decoration:none;padding:7px 12px 9px;border:2.5px solid #17110a;border-radius:10px;background:#fff4dc;box-shadow:inset 0 -3px 0 #dcc69a;font-size:15px}
/* titulo HÉROES: azul plateado con un brillo que cruza de izquierda a derecha */
.hti{position:relative;display:block;width:max-content;margin:0 0 3px;font:400 clamp(23px,7vw,30px)/1 "Lilita One",Fredoka,sans-serif;letter-spacing:.06em;color:#17110a;-webkit-text-stroke:7px #17110a;paint-order:stroke;filter:drop-shadow(0 3px 0 #17110a88)}
.hti::after{content:attr(data-t);position:absolute;left:0;top:0;-webkit-text-stroke:0;color:transparent;background:linear-gradient(105deg,#fff0 40%,#fff 46%,#fff 54%,#fff0 60%) 130% 0/250% 100% no-repeat,linear-gradient(#f6fbff 8%,#b9d6f4 44%,#5f93d6 52%,#a9cdf2 78%,#e6f3ff);-webkit-background-clip:text;background-clip:text;animation:htib 2.6s linear infinite}
@keyframes htib{0%{background-position:130% 0,0 0}60%,100%{background-position:-40% 0,0 0}}
.nfn:has(.hti) .nfr{display:none}
.lph{display:inline-block;margin:-1px -3px;padding:1px 5px;border-radius:5px;color:#12264a;text-shadow:none;background:linear-gradient(105deg,#fff0 40%,#fff 50%,#fff0 60%) 130% 0/250% 100% no-repeat,linear-gradient(#eef7ff,#9cc4ee 55%,#cfe5fb);animation:htib 2.6s linear infinite}
@media (prefers-reduced-motion:reduce){.hti::after,.lph{animation:none}}`;document.head.appendChild(c)}
