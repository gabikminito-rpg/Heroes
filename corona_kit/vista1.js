/* ---- La Corona: datos guardados, ligas y tabla ---- */
if(typeof SCRT!=='undefined')SCRT.m_cor='La Corona';
NU.m_cor={};
let KRX=null;/* efectos de "jugo", se llena al final del archivo */
const KRF=[40,26,16,8,0,-6,-12,-18],KRGE=[60,45,35,25,15,10,10,10],KRMW=3;
/* capitanas de la Tabla: heroínas del juego con su fama inicial (no son jugadores) */
const KRRV=[['mary',1190],['rider',1100],['centella',1020],['astra',940],['zenobia',870],['lubu',800],['lana',735],['kagura',670],['cipria',610],['atena',550],['garra',495],['sakura',440],['thordis',390],['solenne',342],['morgana',298],['marea',256],['mei',216],['aurelia',180],['arcana',148],['adama',118],['sora',90],['confeti',64],['mika',42],['tama',22]];
const krMk=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')},krMi=()=>new Date().getMonth(),krMq=()=>{const d=new Date();return new Date(d.getFullYear(),d.getMonth()+1,0).getDate()-d.getDate()+1},krMc=k=>'m'+(+String(k).split('-')[1]);
const krLi=f=>{let i=0;for(let k=1;k<KRLG.length;k++)if(f>=KRLG[k][1])i=k;return i};
function krS(){let c=s.cor;if(!c||c.v!==1)c=s.cor={v:1,cap:'',f:0,mx:0,w1:0,n:0,ms:{},w:null,q:0,t:{},d:dayN(),dy:{d:dayN(),n:0},pr:0,m:null,res:null,sp:1,tu:{},h:[]};
  KRRV.forEach(([id,f])=>{if(c.t[id]==null)c.t[id]=f});const n=dayN();if(c.d!==n){krDia(c,Math.max(1,Math.min(10,n-c.d)));c.d=n}if(c.dy.d!==n)c.dy={d:n,n:0};
  if(!c.cap||!s.own[c.cap]||!KRT[c.cap])c.cap=(s.team||[]).find(id=>KRT[id]&&s.own[id]&&ART[id])||Object.keys(s.own).find(id=>KRT[id]&&ART[id])||'kiko';
  if(c.w&&(!s.own[c.w.id]||!ART[c.w.id]))c.w=null;return c}
/* cada día las capitanas también juegan. Si tú eres la Reina, las de arriba te persiguen */
function krDia(c,k){while(k-->0){const L=Object.keys(c.t).sort((a,b)=>c.t[b]-c.t[a]),q=c.f>0&&c.f>=c.t[L[0]],B=Object.fromEntries(KRRV);L.forEach((id,i)=>{let d=(Math.random()-.5)*22+((B[id]||100)-c.t[id])*.06;if(q&&i<4)d=4+Math.random()*9+(c.f-c.t[id])*[.11,.09,.06,.04][i];c.t[id]=Math.max(8,Math.round(c.t[id]+d))})}}
const krPos=c=>1+Object.values(c.t).filter(f=>f>c.f).length,krReina=c=>c.f>0&&krPos(c)===1;
const krTop=c=>krReina(c)?'q':krLi(c.mx)?'l'+krLi(c.mx):0;
/* coronas ganadas: ligas (se quedan), Reina (solo mientras vas primera) y las del mes */
function krMias(c){const L=[];for(let i=1;i<KRLG.length;i++)if(c.mx>=KRLG[i][1])L.push('l'+i);if(krReina(c))L.push('q');for(let i=1;i<=12;i++)if(krMg(c,i))L.push('m'+i);return L}
const krMg=(c,i)=>Object.keys(c.ms).filter(k=>+k.split('-')[1]===i&&c.ms[k].n>=KRMW).sort()[0]||0;
const krNm=k=>k==='q'?'Corona de la Reina':k[0]==='l'?KRLG[+k.slice(1)][0]:KRMS[+k.slice(1)-1][0];
/* las coronas ya no van sobre la heroína: se presumen en la tarjeta del jugador (krTarj). krSel = la que va al frente */
function krSel(c){const M=krMias(c);return c.w&&M.includes(c.w.k)?c.w.k:krTop(c)||M[0]||0}
function krPuesta(){return 0}
/* aura de cada corona: [claro, medio, oscuro] */
const KRAU={l1:['#ffd2a6','#e8803a','#8a3a12'],l2:['#ffffff','#b8d0ea','#4f6f9a'],l3:['#fff8c4','#ffc62a','#c86a08'],l4:['#ffd0c0','#ff3a3a','#8a0c22'],l5:['#ffffff','#5cf0e0','#1c7f9c'],q:['#fff3a8','#ff4a3a','#a01070'],m1:['#fff8c4','#c95ae0','#4a1c96'],m2:['#ffe3ea','#ff5a8c','#a01450'],m3:['#ffe8f0','#ff8ab8','#b03a78'],m4:['#fff3a8','#6ad84a','#1f7a34'],m5:['#fffbd0','#ffb81c','#b05a08'],m6:['#e4fbff','#45c0ea','#1450a0'],m7:['#ffffff','#ff5ad0','#4a2ac8'],m8:['#fffbd0','#ff8a1c','#c02a10'],m9:['#d4ffb8','#2fc85a','#c8202c'],m10:['#ffe0a0','#ff7a1c','#5a1c78'],m11:['#ffe58a','#ff9a1c','#8a1c5a'],m12:['#ffffff','#8ad8ff','#2a5ad0']};
/* corona con su aura en cuadritos. x = centro, y = base, z = puntos por cuadrito, dp = puntos por px, n = 2 grande con rayos, 1 chica */
function krAura(g,k,x,y,z,dp,t,n){const A=KRAU[k]||KRAU.l3,p=z/dp,R=v=>Math.round(v*dp)/dp,P=(a,b,w,h,c)=>{g.fillStyle=c;g.fillRect(R(x+a*p),R(y+b*p),w*p,h*p)},ef=s.jg!==0,a0=g.globalAlpha,bo=ef?Math.round(Math.sin(t*2.2)):0;
 if(n>1)for(let b=-34;b<=34;b+=2)for(let a=-44;a<=44;a+=2){const d=Math.hypot(a*.8,b);if(d>34||d<7)continue;const q=((Math.atan2(b,a)+(ef?t*.35:0))/Math.PI*7%2+2)%2;if(q<1){g.globalAlpha=a0*(1-d/34)*.55;P(a,b-13,2,2,A[1])}}
 /* llamas: lenguas que suben y ondean alrededor */
 for(let a=-22;a<=22;a+=2){const e=Math.cos(a/24*1.5),v=ef?t:1.3,l=Math.abs(Math.sin(a*.23+Math.sin(v*1.7)*.5+v*.8)),h=e*(17+(n>1?6:3)+l*l*(n>1?19:15)+2*Math.sin(v*9+a)),b0=Math.round(a*a/110)*2;for(let b=b0;b<h;b+=2){const u=b/h,q=Math.round(Math.sin(v*3.4+b*.16)*u*1.3)*2;g.globalAlpha=a0*(u>.86?.55:.92);P(a+q,3-b,2,2,u<.16||u>.8?A[2]:l>.72&&u>.3&&u<.6?A[0]:A[1])}}
 if(ef)for(let i=0;i<(n>1?14:6);i++){const u=(t*(.5+i%3*.13)+i*.283)%1,a=Math.round(Math.sin(i*4.7)*20+Math.sin(t*3+i)*2),f=u<.5&&i%3===0?2:1;g.globalAlpha=a0*(1-u);P(a,2-Math.round(u*(n>1?44:34)),f,f,i%2?A[0]:A[1])}
 g.globalAlpha=a0;const C=krCor(k,z),w=C.width/dp,h=C.height/dp,X=R(x-w/2),Y=R(y-h+(1+bo)*p),sm=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;g.drawImage(C,X,Y,w,h);
 if(ef){const j=k.charCodeAt(0)+k.charCodeAt(k.length-1)*.31,v=(t+j)%2.4;if(v<.45){const i=Math.floor((t+j)/2.4)%4,f=v<.15||v>.3?1:2,sx=X+[7,23,15,11][i]*p,sy=Y+[10,8,6,19][i]*p;g.fillStyle='#fff';g.fillRect(sx,sy-f*p,p,(f*2+1)*p);g.fillRect(sx-f*p,sy,(f*2+1)*p,p)}}g.imageSmoothingEnabled=sm}
/* ---- coronas en la tarjeta del jugador: la elegida al centro y las demás a los lados ---- */
const krTarj=()=>{if(!KRON||!unlOk('corona'))return'';const c=krS(),M=krMias(c),k=krSel(c);return`<h4>Coronas ganadas${M.length?' <small>'+M.length+'</small>':''}</h4><button class="tjk" data-m="tjk" aria-label="${M.length?'Ver mis coronas. Al frente: '+krNm(k):'Ir a La Corona'}"><canvas id="tjkc"></canvas><b>${M.length?krNm(k):'Gana la primera en La Corona'}</b>${M.length>5?`<i>+${M.length-5}</i>`:''}</button>`};
let KRTF=0;
function krTarjD(n){KRTF=0;const v=document.getElementById('tjkc');if(!v||!modal.classList.contains('show'))return;KRTF=requestAnimationFrame(krTarjD);if(n-(v._n||0)<33)return;v._n=n;const w=v.clientWidth,h=v.clientHeight,d=Math.min(3,window.devicePixelRatio||1);if(!w)return;if(v.width!==Math.round(w*d)){v.width=Math.round(w*d);v.height=Math.round(h*d)}const g=v.getContext('2d'),t=n/1000,c=krS(),M=krMias(c),k=krSel(c);g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,w,h);
 if(!M.length){const C=krCor('l1',Math.round(d*2)),W=C.width/d,H=C.height/d;g.imageSmoothingEnabled=false;g.globalAlpha=.3;g.drawImage(C,Math.round((w-W)/2),Math.round(h-H-26),W,H);g.globalAlpha=1;return}
 const V=q=>q==='q'?0:q==='l'+krLi(c.mx)?1:q[0]==='m'?2:9-(+q.slice(1)),L=M.filter(q=>q!==k).sort((a,b)=>V(a)-V(b)).slice(0,4),z=Math.max(1,Math.round(d*2)),z1=Math.max(1,Math.round(d*1.2)),y=h-25,S=[-1,1,-2,2];L.map((q,i)=>[q,S[i]]).reverse().forEach(([q,j])=>krAura(g,q,w/2+Math.sign(j)*w*(.055+Math.abs(j)*.165),y-(Math.abs(j)>1?0:4),z1,d,t+j*.7,1));krAura(g,k,w/2,y,z,d,t,2)}
/* ---- coronas sobre la cabeza ---- */
const KRHQ=new Map(),KRHO={kagura:[11,7,-3]};
function krHc(id,im,sx,sy,fw,fh,ax){const q=im.src+'|'+sx+'|'+sy;let h=KRHQ.get(q);if(h===undefined){h=krHead(im,sx,sy,fw,fh,ax);if(h&&KRHO[id]){const o=KRHO[id],k=fh/240;h=[h[0]+o[0]*k,h[1]+o[1]*k,h[2]+o[2]*k]}if(KRHQ.size>900)KRHQ.clear();KRHQ.set(q,h)}return h}
const KRSM={};
/* dibuja la corona de la heroína sobre su cuadro. X,Y = esquina del cuadro en el lienzo, K = escala, dp = puntos por pixel css */
function krCorD(g,id,k,im,sx,sy,fw,fh,X,Y,K,dp,ax,sl,al){if(!im||!im.complete||!im.naturalWidth)return;const h=krHc(id,im,sx,sy,fw,fh,ax);if(!h)return;const n=performance.now(),q=sl+id;let m=KRSM[q];if(!m||n-m.n>400||m.K!==K)m=KRSM[q]={x:h[0],y:h[1],r:h[2],K};else{const u=Math.min(1,(n-m.n)/70);m.x+=(h[0]-m.x)*u;m.y+=(h[1]-m.y)*u;m.r+=(h[2]-m.r)*u*.5}m.n=n;
  krPin(g,k,X+m.x*K,Y+(m.y-m.r*.78)*K,m.r*K,dp,al)}
/* corona con la base en x,y para una cabeza de radio r */
function krPin(g,k,x,y,r,dp,al){const z=Math.max(1,Math.round(r*1.5*dp/21)),c=krCor(k,z),w=c.width/dp,h=c.height/dp,sm=g.imageSmoothingEnabled,R=v=>Math.round(v*dp)/dp,a0=g.globalAlpha;g.imageSmoothingEnabled=false;if(al!=null)g.globalAlpha=a0*al;const X=R(x-w/2),Y=R(y-h*.86);g.drawImage(c,X,Y,w,h);
  if(s.jg!==0){const t=performance.now()/1000,u=t%2.3;if(u<.42){const i=Math.floor(t/2.3)%4,p=z/dp,f=u<.14||u>.28?1:2,sx=X+[7,23,15,11][i]*p,sy=Y+[10,8,6,19][i]*p;g.fillStyle='#fff';g.fillRect(sx,sy-f*p,p,(f*2+1)*p);g.fillRect(sx-f*p,sy,(f*2+1)*p,p)}}g.globalAlpha=a0;g.imageSmoothingEnabled=sm}
/* en la pelea: se ve mientras está quieta; al atacar se esconde un momento para no estorbar */
const KRBA={};
function krBat(i){const id=s.team[i],k=krPuesta(id);if(!k||CRB||CAPM)return;if(tbOn()&&!hhAlive(id))return;const a=ART[id],S=hs(id),im=a&&a.imI,q=!!(S.m===0&&!ultOf(id)&&!(eyeA&&eyeA.i===i)),n=performance.now(),A=KRBA[id]||(KRBA[id]={v:0,n});A.v=Math.max(0,Math.min(1,A.v+(q?1:-3)*Math.min(.1,(n-A.n)/1000)*5));A.n=n;if(!q||A.v<=0||!im)return;const f=feet(i),fr=Math.floor(S.it*a.fpsI)%a.ni;krCorD(ctx,id,k,im,fr*a.fw,0,a.fw,a.fh,Math.round((f.x-a.ax*SK)*dpr)/dpr,Math.round((f.y-a.ay*SK)*dpr)/dpr,SK,dpr,a.ax,'b',A.v)}
if(KRON){const h0=hero;hero=function(i){h0(i);try{krBat(i)}catch(e){}}}
/* imágenes chicas para la pantalla */
const KRU={};
const krUr=(q,f)=>KRU[q]||(KRU[q]=f().toDataURL()),krPx=(u,w,c,st)=>`<img class="krpx ${c||''}" src="${u}" alt="" style="width:${w}px;${st||''}">`;
const krCoH=(k,z,c)=>krPx(krUr('c'+k,()=>krCor(k,1)),KRW*z,c),krJoH=(k,z,c)=>krPx(krUr('j'+k,()=>krJo(k,1)),14*z,c),krTiH=(k,z,c)=>krPx(krUr('t'+k,()=>krTi(k,1)),13*z,c);
const krMo=z=>krPx(krUr('mon',()=>{const G=krGrid(11,11);G.ov(5,5,4,4,'#ffd23f');G.ov(5,5,2,2,'#ec9e1e');G.r(5,3,1,5,'#fff3a8');G.p(3,2,'#fff3a8');G.p(2,3,'#fff3a8');G.p(8,7,'#a65a12');G.p(7,8,'#a65a12');G.ink('#17110a');return krLz(G,1)}),11*z,'mo');
const krVi=z=>krPx(krUr('vid',()=>{const G=krGrid(11,10);G.st(1,1,['.pr..rr..','pwrrrrrd.','prrrrrrd.','.rrrrrd..','..rrrd...','...rd....','....d....'].map(l=>l),KRPA);G.ink('#17110a');return krLz(G,1)}),11*z,'vi');
const krEs=(n,z)=>`<span class="kres">${krPx(krUr('est',()=>{const G=krGrid(9,9);G.st(1,1,['...Y...','..Yyo..','YYyyyoo','.Yyyyo.','.YyyyO.','.yo.oo.','.......'].map(l=>l.replace('O','o')),KRPA);G.ink('#17110a');return krLz(G,1)}),9*z).repeat(n)}</span>`;
const krNo=id=>id==='yo'?prof().n:RD[id].n;
const krPt=(id,z,c)=>`<img class="krpt ${c||''}" decoding="sync" src="${(ART[id]||{}).P||''}" alt="" style="width:${z}px;height:${z}px">`;
const krEntr=()=>{const c=krS();setTab('m_cor');$('#panel').scrollTop=0};
/* ---- tarjeta en Modos ---- */
const krCardM=()=>{if(!KRON)return'';const ok=unlOk('corona'),c=s.cor&&s.cor.v===1?s.cor:null,t=c&&c.t?Object.keys(c.t).sort((a,b)=>c.t[b]-c.t[a]):KRRV.map(x=>x[0]),q=c&&krReina(c)?c.cap:t[0],L=t.filter(x=>x!==q).slice(0,2);return`<button class="stn2 krmc${ok?'':' nl'}" data-n="corona"><span class="krmt"><i style="--i:0">${mnE(L[0],0,2)}</i><i class="q" style="--i:1">${krCoH('q',2)}${mnE(q,0,2)}</i><i style="--i:2">${mnE(L[1],0,2)}</i></span><strong>La Corona</strong><em>${ok?(c&&c.m?'Partida pendiente':c&&krReina(c)?'Eres la Reina':'¡Modo nuevo!'):'Etapa '+stLabelOf(UNL.corona)}</em><b>8 capitanas. Una se corona.</b></button>`};
/* ---- pantalla del modo ---- */
const krWk=()=>`${krMq()===1?'Último día':'Quedan '+krMq()+' días'}`;
LAY.m_cor=()=>{const c=krS(),v=subT.cor;if(v==='cap')return krVCap(c);if(v==='cor')return krVCor(c);if(v==='tab')return krVTab(c);
  const l=krLi(c.mx),R=krReina(c),nx=l+1<KRLG.length?KRLG[l+1]:null,p0=l?KRLG[l][1]:0,pr=nx?Math.max(3,(c.f-p0)/(nx[1]-p0)*100):100,L=Object.keys(c.t).sort((a,b)=>c.t[b]-c.t[a]),mk=krMk(),mc=krMc(mk),mn=(c.ms[mk]||{n:0}).n,me=c.dy.n,T=RD[c.cap].type;
  const li=R?`Vas primera con ${fmt(c.f)} de fama. ${krNo(L[0])} te sigue con ${fmt(c.t[L[0]])}`:nx?`Te faltan ${nx[1]-c.f} de fama para la ${nx[0]}`:`Te faltan ${c.t[L[0]]-c.f+1} de fama para quitarle el trono a ${krNo(L[0])}`;
  return`<div class="nu n-cor">${nttl('La Corona')}${ncur([krCoH('l3',.6),fmt(c.f)])}<div class="krsc"><canvas id="krhall"></canvas><div class="krpl q"><small>${R?'La Reina eres tú':'La Reina'}</small><b>${R?escH(prof().n):krNo(L[0])}</b></div>${R?'':`<div class="krpl y"><small>Tú</small><b>Lugar ${krPos(c)} de 25</b></div>`}</div>
  <div class="krpn"><div class="krlg">${l||R?krCoH(krTop(c),2):`<span class="sil">${krCoH('l1',2)}</span>`}<div><b>${R?'Eres la Reina':l?'Liga de '+KRLG[l][0].replace('Corona de ',''):'Sin corona todavía'}</b>${nbar(R?100:nx?pr:c.f/Math.max(1,c.t[L[0]])*100)}<small>${li}</small></div>${nx?`<span class="sil nx">${krCoH('l'+(l+1),1.4)}</span>`:R?'':`<span class="sil nx">${krCoH('q',1.4)}</span>`}</div>
  <button class="krms" data-nu="krv" data-k="cor">${krCoH(mc,2)}<div><em>Solo en ${KRMS[krMi()][1]} · ${krWk()}</em><b>${KRMS[krMi()][0]}</b><span class="krpi">${Array.from({length:KRMW},(_,i)=>`<i class="${i<mn?'on':''}"></i>`).join('')}<small>${mn>=KRMW?'¡Ya es tuya!':`Gana ${KRMW-mn} ${KRMW-mn===1?'vez':'veces'} para quedártela`}</small></span></div></button>
  <button class="krcp" data-nu="krv" data-k="cap">${krPt(c.cap,54)}<div><small>Tu capitana</small><b>${RD[c.cap].n} ${krTiH(krEl(c.cap),1.4)}${krTiH(krCl(c.cap),1.4)}</b><span><u>${KRC[T][0]}:</u> ${KRC[T][1]}</span></div><i>Cambiar</i></button>
  <div class="krgo">${nb(c.m?'Seguir la partida':'¡JUGAR!',`data-nu="krgo"`,'big r')}<small>${c.m?`Vas en la ronda ${c.m.r} con ${c.m.pl[0].hp} de vida`:me<3?`${me===0?'Tus primeras 3 partidas del día':me===2?'Una partida más hoy':'2 partidas más hoy'} dan gemas: de 10 a 60 según tu lugar`:'Ya cobraste las gemas de hoy. La fama sigue contando'}</small></div>
  <div class="krft">${nb('Tabla','data-nu="krv" data-k="tab"','c')}${nb('Mis coronas','data-nu="krv" data-k="cor"','c')}${nb('Cómo se juega','data-nu="krhow"','c')}</div></div></div>`};
NUA.krv=d=>{subT.cor=d.k;setTab('m_cor');$('#panel').scrollTop=0};
NUA.krgo=()=>krJugar();
NUA.krhow=()=>krReglas();
/* elegir capitana: agrupadas por su ventaja */
function krVCap(c){const G={};Object.keys(s.own).filter(id=>KRT[id]&&ART[id]&&RD[id]).forEach(id=>(G[RD[id].type]=G[RD[id].type]||[]).push(id));
  return`<div class="nu n-cor krx">${nttl('Tu capitana')}<div class="krin"><p>En La Corona no cuenta tu nivel ni tu equipo: todas empiezan igual. Tu capitana solo da una ventaja, según cómo pelea.</p>${Object.keys(KRC).filter(t=>G[t]).map(t=>`<h4>${KRC[t][0]}<small>${KRC[t][1]}</small></h4><div class="krgr">${G[t].map(id=>`<button class="${c.cap===id?'on':''}" data-nu="krcap" data-k="${id}">${krPt(id,58)}<b>${RD[id].n}</b></button>`).join('')}</div>`).join('')}</div></div>`}
NUA.krcap=d=>{const c=krS();if(c.m){toast('Termina la partida para cambiar de capitana');return}c.cap=d.k;save();subT.cor='';setTab('m_cor')};
/* mis coronas: cuáles tengo, cómo se ganan y quién la lleva puesta */
let KRSE='';
function krVCor(c){const M=krMias(c),wk=krSel(c),all=['l1','l2','l3','l4','l5','q'],mi=krMi()+1,ms=Array.from({length:12},(_,i)=>'m'+((mi-1+i)%12+1)),sel=KRSE||wk||all[krLi(c.mx)]||'l1',ok=M.includes(sel);
  const how=k=>k==='q'?'La lleva solo quien va en primer lugar de la Tabla. Si alguien te rebasa, se la queda':k[0]==='l'?`Llega a ${fmt(KRLG[+k.slice(1)][1])} de fama. Es para siempre`:+k.slice(1)===mi?`Queda en primer lugar ${KRMW} veces en ${KRMS[mi-1][1]}. ${krWk()}`:`Solo se gana en ${KRMS[+k.slice(1)-1][1]}`;
  const it=k=>{const g=M.includes(k),y=k[0]==='m'&&g?krMg(c,+k.slice(1)).split('-')[0]:'';return`<button class="${k===sel?'on':''}${g?'':' no'}${k==='m'+mi?' hoy':''}" data-nu="krsel" data-k="${k}">${krCoH(k,1.7)}<b>${krNm(k).replace(/^Corona (de |del )?(la |los )?/,'')}</b>${y?`<em>${y}</em>`:k===wk&&g?'<em>Al frente</em>':k==='m'+mi&&!g?`<em class="r">${(c.ms[krMk()]||{n:0}).n} de ${KRMW}</em>`:''}</button>`};
  const mg=sel[0]==='m'?krMg(c,+sel.slice(1)):0,mst=mg?c.ms[mg].n:0;
  return`<div class="nu n-cor krx">${nttl('Mis coronas')}<div class="krve"><canvas id="krvc" data-k="${sel}" class="${ok?'':'no'}"></canvas><div><b>${krNm(sel)}</b>${mg?krEs(mst>=25?3:mst>=10?2:1,2):''}<p>${ok&&sel!=='q'?(mg?`Ganada en ${KRMS[+sel.slice(1)-1][1]} de ${mg.split('-')[0]}`:'Ya es tuya para siempre'):how(sel)}</p>${ok?`<div class="krbt">${wk===sel?'':nb('Poner al frente',`data-nu="kron" data-k="${sel}"`,'s')}${nb('Ver mi tarjeta','data-nu="krtj"','s c')}</div>`:''}</div></div>
  <div class="krin"><p>Tus coronas se presumen en tu tarjeta. La que pongas al frente sale más grande.</p><h4>De liga</h4><div class="krco">${all.map(it).join('')}</div><h4>Del mes<small>Cada una vuelve hasta el próximo año</small></h4><div class="krco">${ms.map(it).join('')}</div>${M.length?`<div class="krgo">${nb('Presumir mi corona','data-nu="krpre"','c')}</div>`:''}</div></div>`}
const krCorT=()=>{const p=$('#panel'),y=p.scrollTop;setTab('m_cor');p.scrollTop=y};
NUA.krsel=d=>{KRSE=d.k;krCorT();$('#panel').scrollTop=0};
NUA.kron=d=>{krPon(krS().cap,d.k);krCorT()};
NUA.krtj=()=>profOpen();
NUA.krpre=()=>krPres();
function krPon(id,k){const c=krS();c.w={id,k};save();SFX.play('equip');vib(20);toast(krNm(k)+' al frente de tu tarjeta')}
/* tabla del reino */
function krVTab(c){const L=Object.keys(c.t).map(id=>({id,f:c.t[id],n:RD[id].n})),me={id:c.w?c.w.id:c.cap,f:c.f,n:prof().n,me:1};L.push(me);L.sort((a,b)=>b.f-a.f||(b.me||0)-(a.me||0));const cr=(x,i)=>i===0&&x.f>0?'q':krLi(x.me?c.mx:x.f)?'l'+krLi(x.me?c.mx:x.f):0;
  return`<div class="nu n-cor krx">${nttl('Tabla')}<div class="krin"><p>Las capitanas son heroínas del juego y también juegan todos los días. La número 1 es la Reina hasta que alguien la rebase.</p><div class="krtb">${L.map((x,i)=>{const k=cr(x,i);return`<div class="${x.me?'me':''}${i===0?' q':''}"><i>${i+1}</i><span class="im">${krPt(x.id,42)}${k?krCoH(k,1,'c'):''}</span><b>${escH(x.n)}</b><em>${fmt(x.f)}</em></div>`}).join('')}</div>${c.h.length?`<h4>Tus últimas partidas</h4><div class="krhi">${c.h.slice(0,10).map(p=>`<i class="p${p}">${p}.º</i>`).join('')}</div>`:''}</div></div>`}
/* regresar: de una pantalla de adentro a la principal y de ahí a Modos */
{const b=$('#scrBack'),f=b.onclick;b.onclick=()=>{if(tab==='m_cor'){if(subT.cor){subT.cor='';KRSE='';setTab('m_cor')}else setTab('modes');return}f()}}
function krReglas(){showModal(`<div class="krwh krhw"><h2>Cómo se juega</h2>
  <div class="r">${krMo(3)}<p><b>Compra heroínas</b> con monedas y ponlas en tu tablero. Pelean solas: las de golpe adelante, las demás atrás.</p></div>
  <div class="r">${krEs(1,3)}<p><b>3 iguales se juntan</b> y suben de estrella. Hay pocas copias de cada una y las demás capitanas también las quieren.</p></div>
  <div class="r">${krTiH('F',2)}<p><b>2 o 3 del mismo tipo</b> dan un bono a tu equipo. Toca los sellos para ver qué hace cada uno.</p></div>
  <div class="r">${krJoH('rubi',2)}<p><b>El tesoro</b> sale en las rondas 3, 6 y 9. Hay una joya de cada una. Escoge primero quien va ganando y luego quien va perdiendo.</p></div>
  <div class="r">${krVi(3)}<p><b>Si pierdes la pelea</b> bajas de vida. Con 0 quedas fuera. La última de pie se corona.</p></div></div>`,[['Entendido','close']])}
/* ---- salón del trono, dibujado por código ---- */
const KRH2={};
function krSalon(w,h){const q=w+'x'+h;if(KRH2.q===q)return KRH2.c;const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),P=(x,y,a,b,k)=>{g.fillStyle=k;g.fillRect(Math.round(x),Math.round(y),Math.round(a),Math.round(b))},m=Math.floor(w/2);
  P(0,0,w,h,'#4a1420');for(let x=0;x<w;x+=16)for(let y=0;y<h;y+=16){P(x+7,y+5,2,6,'#5a1c28');P(x+5,y+7,6,2,'#5a1c28')}
  /* ventanales con luz */
  for(const x of[m-62,m+62]){P(x-15,14,30,64,'#17110a');P(x-13,16,26,60,'#f2b04a');P(x-13,16,26,20,'#ffd98a');P(x-1,16,2,60,'#17110a');P(x-13,38,26,2,'#17110a');P(x-13,58,26,2,'#17110a');P(x-15,12,30,4,'#e89a1c');P(x-11,20,8,14,'#fff0c0');P(x+3,42,8,12,'#ffd98a')}
  /* columnas de oro */
  for(const x of[m-94,m-34,m+34,m+94]){P(x-8,0,16,h,'#17110a');P(x-6,0,12,h,'#e0a02c');P(x-6,0,3,h,'#ffd978');P(x+3,0,3,h,'#a65a12');for(let y=10;y<h;y+=22)P(x-6,y,12,2,'#c9861e');P(x-10,h*.6,20,6,'#17110a');P(x-9,h*.6+1,18,4,'#ffd23f')}
  /* estandartes */
  for(const x of[m-112,m+112]){P(x-11,8,22,50,'#17110a');P(x-9,8,18,46,'#c8232c');P(x-9,8,4,46,'#ef4a42');for(let i=0;i<9;i++)P(x-9+i,54+(i<9?0:0),1,0,'#c8232c');P(x-9,8,18,3,'#ffd23f');P(x-4,24,8,8,'#ffd23f');P(x-2,26,4,4,'#c8232c')}
  const y0=Math.round(h*.6);/* piso y escalones con alfombra */
  for(let i=0;i<5;i++){const y=y0+i*Math.round((h-y0)/5),hh=Math.round((h-y0)/5)+1,a=46+i*17;P(m-a-2,y-1,a*2+4,hh+1,'#17110a');P(m-a,y,a*2,hh,'#e8c98a');P(m-a,y,a*2,3,'#fff0c8');P(m-a,y+hh-4,a*2,4,'#b98a4a');const b=20+i*5;P(m-b,y,b*2,hh,'#d02a30');P(m-b,y,b*2,3,'#ff6a5a');P(m-b,y+hh-4,b*2,4,'#8a1420');P(m-b,y,2,hh,'#ffd23f');P(m+b-2,y,2,hh,'#ffd23f')}
  /* trono */
  P(m-25,y0-66,50,67,'#17110a');P(m-23,y0-64,46,64,'#ec9e1e');P(m-23,y0-64,5,64,'#ffe08a');P(m+18,y0-64,5,64,'#a65a12');P(m-17,y0-56,34,56,'#b81f2c');P(m-17,y0-56,34,4,'#7a1020');for(let y=0;y<4;y++)for(let x=0;x<3;x++)P(m-11+x*10,y0-46+y*11,2,2,'#ff8a78');for(const x of[m-25,m,m+25]){P(x-4,y0-74,8,10,'#17110a');P(x-2,y0-72,4,6,'#ffd23f')}P(m-3,y0-80,6,8,'#17110a');P(m-1,y0-78,3,5,'#f0342f');
  KRH2.q=q;return KRH2.c=c}
/* mini en un lienzo de baja resolución */
const krMi2=(g,id,fr,x,y,fl,ob)=>{const im=limg(mnU(ob?1:0));if(!im||!im.complete||!im.naturalWidth)return false;const q=(MNI[id]||0)*6+fr;g.save();g.translate(Math.round(x),Math.round(y));if(fl)g.scale(-1,1);g.drawImage(im,q%24*52,Math.floor(q/24)*52,52,52,-26,-45,52,52);g.restore();return true};
function krHallD(cv,t){const r=cv.parentNode.getBoundingClientRect(),d=Math.min(3,window.devicePixelRatio||1),dw=Math.round(r.width*d),dh=Math.round(r.height*d);if(!dw||!dh)return;const S=Math.max(1,Math.round(dw/215)),w=Math.ceil(dw/S),h=Math.ceil(dh/S);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;cv.style.width=w*S/dw*100+'%';cv.style.height=h*S/dh*100+'%'}const g=cv.getContext('2d'),c=krS(),m=Math.floor(w/2),y0=Math.round(h*.6),st=Math.round((h-y0)/5),R=krReina(c),L=Object.keys(c.t).sort((a,b)=>c.t[b]-c.t[a]),me=c.w?c.w.id:c.cap;g.imageSmoothingEnabled=false;g.drawImage(krSalon(w,h),0,0);
  /* luz de los ventanales */
  g.save();g.globalAlpha=.1+.03*Math.sin(t);g.fillStyle='#ffd98a';for(const x of[m-62,m+62])for(let y=30;y<h;y+=2)g.fillRect(x-13+(x<m?1:-1)*(y-30)*.35,y,26,2);g.restore();
  const fr=(i)=>{const q=(t+i*.37)%3.1;return q>2.9?2:Math.floor((t+i*.37)*1.8)%2},pn=(id,x,y,fl,k,i)=>{g.fillStyle='#17110a66';g.fillRect(x-12,y-1,24,3);krMi2(g,id,fr(i),x,y,fl);if(k){const cc=krCor(k,1),b=fr(i)===1?1:0;g.drawImage(cc,Math.round(x-15),Math.round(y-45+(MNT[id]||12)-17+b))}};
  const q=R?me:L[0],o=(R?L:L.slice(1)).filter(x=>x!==me),lg=f=>krLi(f)?'l'+krLi(f):0;pn(q,m,y0+Math.round(st*.55),0,'q',0);pn(o[0],m-46,y0+st*2,0,lg(c.t[o[0]]),1);pn(o[1],m+46,y0+st*2,1,lg(c.t[o[1]]),2);
  if(!R){const l=krLi(c.mx),y=Math.round(Math.min(h-5,Math.max(y0+st*(4.55-l*.42),y0+st*.55+60)));pn(me,m,y,0,krTop(c),3)}
  if(s.jg!==0)for(let i=0;i<10;i++){const x=(i*47+t*5*(i%3+1))%w,y=(i*31+t*(6+i%4))%h;g.fillStyle=i%2?'#ffe9a8':'#ffd23f';if(Math.sin(t*2+i*2)>0)g.fillRect(Math.round(x),Math.round(y),1,1)}}
/* vista de la corona elegida, con su aura */
function krVcD(cv,t){const w=cv.clientWidth,h=cv.clientHeight,d=Math.min(3,window.devicePixelRatio||1);if(!w)return;if(cv.width!==Math.round(w*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}const g=cv.getContext('2d');g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,w,h);krAura(g,cv.dataset.k,w/2,h*.74,Math.max(1,Math.round(Math.min(w/52,h/54)*d)),d,t,2)}
/* heroína con corona, parada en x,y y con altura máxima H. Regresa dónde queda la cabeza */
function krFig(g,id,k,x,y,H,d,t,sl){const a=ART[id];idleNeed(id);const b=idleBox(id);if(!b||!a.imI||!a.imI.complete)return null;const bh=a.ay-b.y0,K=nuK(Math.min(2.4,H/bh),d),f=Math.floor(t*a.fpsI)%a.ni,q=v=>Math.round(v*d)/d,X=q(x-a.ax*K),Y=q(y-a.ay*K);g.imageSmoothingEnabled=K*d<1;g.imageSmoothingQuality='high';g.fillStyle='#17110a44';g.beginPath();g.ellipse(x,y-1,H*.2,4,0,0,7);g.fill();g.drawImage(a.imI,f*a.fw,0,a.fw,a.fh,X,Y,a.fw*K,a.fh*K);const h=krHc(id,a.imI,f*a.fw,0,a.fw,a.fh,a.ax);if(k)krCorD(g,id,k,a.imI,f*a.fw,0,a.fw,a.fh,X,Y,K,d,a.ax,sl);return h?{x:X+h[0]*K,y:Y+h[1]*K,r:h[2]*K}:null}
let krLT=0;
function krPan(n){requestAnimationFrame(krPan);if(n-krLT<66||!sheetOpen()||tab!=='m_cor'||KV.on||document.hidden)return;krLT=n;const h=$('#krhall'),v=$('#krvc');try{if(h)krHallD(h,n/1000);if(v)krVcD(v,n/1000)}catch(e){}}
/* ---- presumir: imagen para compartir ---- */
function krPres(){const c=krS(),k=krSel(c);if(!k){toast('Aún no tienes corona');return}const W=1080,H=1350,cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(krSalon(216,270),0,0,W,H);g.fillStyle='#17110a55';g.fillRect(0,0,W,H);
  g.save();g.translate(W/2,640);for(let i=0;i<14;i++){g.rotate(Math.PI/7);g.fillStyle=i%2?'#ffd23f22':'#fff4dc18';g.beginPath();g.moveTo(0,0);g.lineTo(-90,-900);g.lineTo(90,-900);g.fill()}g.restore();krAura(g,k,W/2,860,20,1,1.1,2);
  const T=(t,y,z,f)=>{g.font=`400 ${z}px "Lilita One",Fredoka,sans-serif`;g.textAlign='center';g.lineJoin='round';g.lineWidth=z*.24;g.strokeStyle='#17110a';g.strokeText(t,W/2,y);g.fillStyle=f;g.fillText(t,W/2,y)};T(k==='q'?'LA REINA':'CORONADA',150,120,'#ffd23f');T(krNm(k),1130,76,'#fff4dc');T(`${prof().n} · lugar ${krPos(c)} · ${c.w1} ${c.w1===1?'victoria':'victorias'}`,1205,46,'#ffd98a');T('World Pixel Heroes',1295,44,'#ffffff');
  const u=cv.toDataURL('image/png'),A={krsh:()=>{cv.toBlob(b=>{try{const f=new File([b],'mi-corona.png',{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],title:'Mi corona'}).catch(()=>{});return}}catch(e){}const a=document.createElement('a');a.href=u;a.download='mi-corona.png';a.click();toast('Se guardó la imagen')})}};A._keep=['krsh'];
  showModal(`<div class="krwh"><img src="${u}" alt="Mi corona" class="krpr"></div>`,[['Cerrar','close'],['Compartir','krsh']],A)}
