/* ===== Navidad Pixel: evento del 20 de diciembre al 6 de enero (se prende solo cada año). Misiones cortas dan esferas y cada skin de Navidad cuesta 100 ===== */
const XMS=['astra','mary','lana','brisa','garra','ovillo','brigid'],XMC=100;
for(const h of XMS)SKINA[h].navi.ev=1;   /* ev = se gana en este evento (la de Rider ya era libre y así se queda) */
const xmYr=()=>{const d=new Date(),m=d.getMonth()+1,q=d.getDate();return m===12&&q>=20?d.getFullYear():m===1&&q<=6?d.getFullYear()-1:0};
const xmOn=()=>xmYr()>0,xmOpen=()=>xmOn()&&unlOk('m_xm');
const xmLeft=()=>{const y=xmYr();if(!y)return 'Terminó';const h=Math.max(0,Math.floor((new Date(y+1,0,7)-Date.now())/36e5)),d=Math.floor(h/24);return 'Termina en '+(d?d+' d '+h%24+' h':h?h+' h':'menos de 1 h')};
/* p = avance propio, b = contadores al empezar, c = cobradas hoy, g = cobradas del evento, sk = skins ganadas */
function xmSt(){let x=s.xm;const y=xmYr();
 if(!x){x=s.xm={y:0,es:0,sk:[],d:'',c:[],g:[],b:{},p:{},py:{}};for(const h of XMS)if(s.skn&&s.skn[h]==='navi')x.sk.push(h)}   /* quien ya la traía puesta se la queda */
 if(y&&x.y!==y){Object.assign(x,{y,es:0,d:'',c:[],g:[],p:{},py:{},b:{}});for(const k of['kills','bosses','duns','ups'])x.b[k]=s.st[k]||0}
 if(x.d!==today()){x.d=today();x.c=[]}return x}
const xmGot=h=>xmSt().sk.includes(h),xmHas=h=>!!s.adm||xmGot(h);
const XMD=[{k:'xin',n:'Entra al evento',g:1,e:20},{k:'bosses',n:'Gana 3 etapas',g:3,e:10},{k:'kills',n:'Derrota 15 enemigos',g:15,e:10},{k:'duns',n:'Juega 1 mazmorra',g:1,e:10},{k:'ups',n:'Sube 5 niveles',g:5,e:10}];
const XMG=[{k:'xwel',n:'Regalo de bienvenida',g:1,e:40},{k:'xsk',n:'Gana 5 etapas con una skin de Navidad puesta',g:5,e:40},{k:'bosses',n:'Gana 30 etapas',g:30,e:40},{k:'kills',n:'Derrota 200 enemigos',g:200,e:40},{k:'duns',n:'Juega 10 mazmorras',g:10,e:40},{k:'ups',n:'Sube 40 niveles',g:40,e:40}];
const XMP=[{k:'tp',n:'Ticket dorado',d:'Para el banner Limitada',e:40,lim:5,r:{tp:1}},{k:'gm',n:'150 gemas',d:'Para reclutar',e:20,lim:5,r:{gm:150}}];
Object.assign(GQI,{xin:'🎁',xwel:'🎅',xsk:'🎄'});GQG.xsk='';UNL.m_xm=UNL.m_cal;SCRT.m_xm='Navidad Pixel';
const xmV=(q,big)=>{const x=xmSt();if(q.k==='xin'||q.k==='xwel')return 1;const v=q.k==='xsk'?x.p.xsk||0:big?(s.st[q.k]||0)-(x.b[q.k]||0):s.day===today()?s.dq[q.k]||0:0;return Math.max(0,Math.min(q.g,v))};
const xmCan=(q,big)=>xmV(q,big)>=q.g&&!xmSt()[big?'g':'c'].includes(q.k);
const xmRdy=()=>XMD.filter(q=>xmCan(q,0)).length+XMG.filter(q=>xmCan(q,1)).length;
const xmBuy=()=>xmSt().es>=XMC&&XMS.some(h=>!xmGot(h)),xmDot=()=>xmOpen()&&(xmRdy()>0||xmBuy());
{const a0=addStat;addStat=function(k,n){a0(k,n);if(k==='bosses'&&xmOn()&&s.team.some(h=>s.skn&&s.skn[h]==='navi')){const x=xmSt();x.p.xsk=(x.p.xsk||0)+(n||1)}}}
TIT.push({id:'navidad',n:'Reina de la Navidad',d:'Consigue las 7 skins del evento de Navidad',b:{gold:.1},ok:()=>(s.tits||[]).includes('navidad')});TCOL.navidad='#ff7a6a';
/* iconos en pixel */
const XMI={esf:['....yyy....','....y.y....','...yyyoo...','...rrrrd...','.rrrrrrrdd.','.rwwrrrrdd.','rrwwrrrrrdd','yyyyyyyyyoo','rrrrrrrrddd','yyyyyyyyyoo','.rrrrrrddd.','.rrrrrrddd.','...rrddd...'],
 pino:['......y.......','.....yyy......','......y.......','.....ggg......','....gGggd.....','...rGggddd....','....gGggd.....','...gGggbdd....','..gGgggdddd...','...gGggddd....','..yGggggrdd...','.gGgggggdddd..','gGggbgggdddrd.','.....ttt......']};
const XMK={y:'#ffd23f',o:'#d98a1a',r:'#e8384a',d:'#a81a2c',w:'#ffd0d4',g:'#2f9a54',G:'#5fd08a',b:'#5fb8ff',t:'#8a5630'},XMU={};
function xmImg(k){if(XMU[k])return XMU[k];const P=XMI[k],H=P.length+2,W=P[0].length+2,c=document.createElement('canvas'),z=4;c.width=W*z;c.height=H*z;const g=c.getContext('2d'),q=(x,y)=>P[y-1]&&P[y-1][x-1]&&P[y-1][x-1]!=='.'?P[y-1][x-1]:0;
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const v=q(x,y);let o=v?(k==='pino'&&v==='d'?'#1a6438':XMK[v]):0;if(!v&&(q(x+1,y)||q(x-1,y)||q(x,y+1)||q(x,y-1)))o='#17110a';if(o){g.fillStyle=o;g.fillRect(x*z,y*z,z,z)}}return XMU[k]=c.toDataURL()}
const xmEsf=()=>`<img class="xme" src="${xmImg('esf')}" alt="esferas">`;
try{document.documentElement.style.setProperty('--i-xm','url('+xmImg('pino')+')')}catch(e){}
/* escenario de arriba: el mismo del Vestidor, con la heroína elegida */
let XMV=null,xmRaf=0,XMSEL='';
const xmSel=()=>XMSEL||(XMSEL=XMS.find(h=>!xmGot(h)&&s.own[h])||XMS.find(h=>!xmGot(h))||XMS[0]);
function xmMk(id){const v={id,cu:1,cd:0,t:0,m:0,cl:performance.now()/1000,sp:0,dy:-1,dh:0,ds:0,cam:0,pt:[],lo:document.createElement('canvas'),bx:null};vsLoad(v,'navi');return v}
function xmAnim(){if(xmRaf)return;let la=performance.now();const step=now=>{const c=document.getElementById('xmcv');if(!c||tab!=='m_xm'||!sheetOpen()){xmRaf=0;XMV=null;return}
 xmRaf=requestAnimationFrame(step);if(now-la<30)return;const dt=Math.min(.06,(now-la)/1000);la=now;let v=XMV||(XMV=xmMk(xmSel()));
 if(v.id!==XMSEL){v.cu=Math.min(1,v.cu+dt/.2);if(v.cu>=1)v=XMV=xmMk(XMSEL)}else if(v.cu>0&&vsOk(v.im.I))v.cu=Math.max(0,v.cu-dt/.36);
 if(v.sp){v.sp=0;for(let i=0;i<40;i++){const a=vRnd(i)*6.283,p=70+vRnd(i+9)*170;v.pt.push({x:v.hx||150,y:(v.fy||180)-90,vx:Math.cos(a)*p,vy:Math.sin(a)*p-70,t:.6+vRnd(i+3)*.5,g:1})}}
 for(const p of v.pt){p.t-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=260*dt}v.pt=v.pt.filter(p=>p.t>0);try{vsPaint(v,c)}catch(e){console.error(e)}};xmRaf=requestAnimationFrame(step)}
function xmHtml(){if(!xmOn())return `<p class="note">La Navidad Pixel ya terminó. Vuelve el 20 de diciembre.</p>`;
 const x=xmSt(),h=xmSel(),q=VSI[h].navi,sub=subT.xm||'skins',n=x.sk.length,rd=xmRdy(),got=xmGot(h),own=!!s.own[h],on=s.skn&&s.skn[h]==='navi',mis=XMC-x.es;
 const top=`<div class="xmst"><canvas id="xmcv"></canvas><span class="xmt">${xmLeft()}</span></div>
  <div class="xmb" style="--c:${q.ac}"><div><b>${q.n}</b><small>${RD[h].n}</small></div><span>${xmEsf()}<b>${fmt(x.es)}</b></span></div>
  <div class="stabs">${[['skins','Skins',xmBuy()],['mis','Misiones',rd>0]].map(([k,t,d])=>`<button class="tg ${sub===k?'on':''}${d?' dot':''}" data-act="sub" data-g="xm" data-k="${k}">${t}</button>`).join('')}</div>`;
 if(sub==='mis'){const L=(Q,big)=>[...Q].sort((a,b)=>{const f=z=>xmSt()[big?'g':'c'].includes(z.k)?2:xmCan(z,big)?0:1;return f(a)-f(b)}).map(z=>gqCard(z.k,z.n,xmV(z,big),z.g,[[xmEsf(),'+'+z.e]],xmCan(z,big),xmSt()[big?'g':'c'].includes(z.k),big?'xmg':'xmd')).join('');
  return `<div class="xmw">${top}<div class="xmh"><b>Hoy</b><small>Se reinician cada día · 60 esferas</small></div>${L(XMD,0)}<div class="xmh"><b>Todo el evento</b><small>Una sola vez cada una</small></div>${L(XMG,1)}<button class="gqall" data-act="xmall" ${rd?'':'disabled'}>Reclamar todo${rd?' ('+rd+')':''}</button></div>`}
 const bt=got?(!own?`<button class="xmgo" disabled>Guardada · te falta ${RD[h].n}</button>`:on?'<button class="xmgo" disabled>Ya la trae puesta</button>':'<button class="xmgo ok" data-act="xmwear">Ponérsela</button>'):mis<=0?`<button class="xmgo" data-act="xmbuy">Canjear ${xmEsf()}${XMC}</button>`:`<button class="xmgo" disabled>Te faltan ${xmEsf()}${mis}</button>`;
 return `<div class="xmw">${top}<div class="xmg">${XMS.map(k=>{const g=xmGot(k);return `<button class="xmk${k===h?' on':''}${g?' got':''}" data-act="xmsel" data-k="${k}" style="--c:${VSI[k].navi.ac}" aria-label="${VSI[k].navi.n}, ${RD[k].n}"><i><img src="${SKINA[k].navi.P}" alt=""></i><b>${RD[k].n}</b>${g?'<em>Tuya</em>':''}</button>`}).join('')}<div class="xmk pz${n>=7?' got':''}"><i>👑</i><b>${n}/7</b></div></div>
  <div class="xma">${bt}<button class="xmgo sc" data-act="xmsee">Ver ataques</button></div>
  <p class="note">${!got&&!own?`Todavía no tienes a ${RD[h].n}. Si la canjeas, se te guarda para cuando salga. `:''}Las skins que ganes son tuyas para siempre. Con las 7 te llevas el título Reina de la Navidad (+10% oro).</p>
  <div class="xmh"><b>Otros premios</b><small>Si te sobran esferas</small></div>${XMP.map(p=>{const c=x.py[p.k]||0,o=c>=p.lim;return `<div class="gqc"><div class="gqi">${p.k==='tp'?tkIco('p'):'<span class="ico gm"></span>'}</div><div class="gqt"><b>${p.n}</b><div class="gqr"><span class="ch xmn">${p.d}</span><span class="ch xmn">${c}/${p.lim}</span></div></div><button class="gqbt${!o&&x.es>=p.e?' ok':''}" data-act="xmpz" data-k="${p.k}" ${o||x.es<p.e?'disabled':''}>${o?'Agotado':xmEsf()+p.e}</button></div>`}).join('')}</div>`}
LAY.m_xm=()=>{setTimeout(xmAnim,0);return xmHtml()};
const xmGive=(q,big)=>{if(!xmCan(q,big))return 0;const x=xmSt();x[big?'g':'c'].push(q.k);x.es+=q.e;return q.e};
const xmRe=()=>{save();setTab('m_xm')};
function xmWear(h){s.skn=s.skn||{};s.skn[h]='navi';skinApply(h);buildSkills();if(XMV)XMV.sp=1;SFX.play('equip');vib(20);toast(`${RD[h].n} ya trae ${VSI[h].navi.n}`);if(sheetOpen()&&tab==='m_xm')xmRe();else save()}
function xmGo(h){if(h)XMSEL=h;subT.xm='skins';sheet.classList.add('open');setTab('m_xm');$('#panel').scrollTop=0}
setTimeout(()=>{Object.assign(NTA,{
 xmsel:b=>{if(XMSEL===b.dataset.k)return;XMSEL=b.dataset.k;SFX.play('whoosh');setTab('m_xm')},
 xmd:b=>{const e=xmGive(XMD.find(q=>q.k===b.dataset.k),0);if(e){SFX.play('coin');toast('+'+e+' esferas')}xmRe()},
 xmg:b=>{const e=xmGive(XMG.find(q=>q.k===b.dataset.k),1);if(e){SFX.play('coin');toast('+'+e+' esferas')}xmRe()},
 xmall:()=>{let e=0;XMD.forEach(q=>e+=xmGive(q,0));XMG.forEach(q=>e+=xmGive(q,1));if(e){SFX.play('reward');toast('+'+e+' esferas')}xmRe()},
 xmpz:b=>{const p=XMP.find(q=>q.k===b.dataset.k),x=xmSt(),c=x.py[p.k]||0;if(!xmOn()||c>=p.lim||x.es<p.e)return;x.es-=p.e;x.py[p.k]=c+1;const t=grant(p.r);xmRe();obtWin('Premio de Navidad','',t)},
 xmwear:()=>{const h=xmSel();if(xmGot(h)&&s.own[h])xmWear(h)},
 xmsee:()=>{const h=xmSel();vestidor(h,null);setTimeout(()=>{if(VSW&&VSW.id===h&&VSW.nk!=='navi')vsPick('navi')},450)},
 xmbuy:()=>{const h=xmSel(),x=xmSt(),q=VSI[h].navi;if(!xmOn()||xmGot(h)||x.es<XMC)return;x.es-=XMC;x.sk.push(h);if(XMV)XMV.sp=1;obPush(`<img src="${SKINA[h].navi.P}" alt="">`,q.n,'#ffd23f');if(XMS.every(k=>x.sk.includes(k)))grant({tit:'navidad'});xmRe();const ch=obtQ.join('');obtQ=[];SFX.play('reward');
  showModal(`<div class="obt"><div class="obh">¡Obtuviste!</div><h2>Skin nueva para ${RD[h].n}</h2><div class="obg">${ch}</div>${s.own[h]?'':`<p class="note">Se te guarda para cuando tengas a ${RD[h].n}.</p>`}</div>`,s.own[h]?[['Luego','close'],['Ponérsela','xmw']]:[['Aceptar','close']],{xmw:()=>xmWear(h)})}})},0);
TIPS.unshift({k:'xm'+(xmYr()||0),on:()=>xmOpen()&&inLob()&&!xmSt().g.length,t:'¡Llegó la Navidad! Entra a Eventos, junta esferas con misiones cortas y cámbialas por skins navideñas.',at:'#lobby .lbb[data-go="m_cal"]',look:1});
xmSt();
