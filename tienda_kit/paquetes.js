/* ===== Tienda: paquetes (tienda_kit/) =====
   PKPAY=0: los de dinero se ven pero no se entregan; pasa a 1 hasta que haya cobro de verdad comprobado en un servidor.
   PKQ: g = grupo (e especiales, s seguido), p = precio (0 gratis), l = límite [veces, '1' única | 'd' día | 'w' semana | 'm' mes],
   r = premios de grant(), eq = [set, rareza, rareza del arma]: las 6 piezas */
const PKPAY=0;
const PKQ=[
 {k:'bien',g:'e',n:'Bienvenida',d:'Un regalo para empezar con todo',p:0,l:[1,'1'],c:'#ff9fc8',h:'sora',r:{hero:'sora',tn:5},eq:['apr',1,2]},
 {k:'ini',g:'e',n:'Primer impulso',d:'Lana (LIMITED) por menos de un dólar',p:.99,l:[1,'1'],c:'#8fd8a0',h:'lana',r:{hero:'lana',gm:300,tn:10,it:3}},
 {k:'mag',g:'e',n:'Noche de brujas',d:'Morgana (UR) con su set completo',p:4.99,l:[1,'1'],c:'#b49af8',h:'morgana',r:{hero:'morgana',gm:800},eq:['mag',2,2]},
 {k:'ley',g:'e',n:'Leyenda',d:'Elige la Limited que tú quieras',p:14.99,l:[1,'1'],c:'#ffb35a',h:'garra',pick:['lana','brisa','astra','garra','ovillo','brigid'],r:{tp:10},eq:['sam',3,3]},
 {k:'pase',g:'e',n:'Pase premium',d:'Abre la fila premium: Thordis (UR) en el nivel 30',p:4.99,l:[1,'1'],c:'#ffd36a',i:'s-crown',r:{},ps:1},
 {k:'dia',g:'s',n:'Antojo del día',d:'Chiquito y cambia tu día',p:.99,l:[1,'d'],c:'#ffd36a',i:'s-coins',r:{tn:3,co:15,goldK:300}},
 {k:'tal',g:'s',n:'Caja del Taller',d:'Para mejorar equipo',p:1.99,l:[2,'w'],c:'#9ad0f0',i:'s-gear',r:{co:60,sc:150,it:2}},
 {k:'sem',g:'s',n:'Despensa semanal',d:'Un poco de todo para la semana',p:4.99,l:[1,'w'],c:'#a8e0b0',i:'s-pot',r:{tn:15,tp:2,co:40}},
 {k:'lim',g:'s',n:'Limited segura',d:'30 dorados alcanzan para una garantizada',p:12.99,l:[1,'m'],c:'#ff9a8a',h:'astra',r:{tp:30}}];
/* gemas: la primera compra de cada una da el doble */
const PKGM=[[300,.99],[620,1.99],[1650,4.99],[3500,9.99],[7500,19.99],[20000,49.99]];
const pkSt=()=>s.shop.pk||(s.shop.pk={}),pkPer=t=>t==='d'?today():t==='w'?'w'+weekId():t==='m'?new Date().getFullYear()+'-'+(new Date().getMonth()+1):'1';
const pkLeft=q=>{if(q.ps)return s.pass.prem?0:1;const x=pkSt()[q.k];return q.l[0]-(x&&x.t===pkPer(q.l[1])?x.n:0)};
const pkN=n=>n.toLocaleString('en-US');
const pkPr=p=>p?'$'+p.toFixed(2):'Gratis',pkLim=q=>{const n=pkLeft(q);return n<=0?({1:'Ya es tuyo',d:'Vuelve mañana',w:'Vuelve la otra semana',m:'Vuelve el otro mes'})[q.l[1]]:q.l[1]==='1'?'Solo una vez':`Queda${n>1?'n':''} ${n} ${({d:'hoy',w:'esta semana',m:'este mes'})[q.l[1]]}`};
const pkRw=(q,z)=>{const r=q.r,o=[];if(q.pick)o.push([ux('s-crown',z),'1 Limited a elegir']);if(r.hero)o.push([npt(r.hero,z+4),RD[r.hero].n+(s.own[r.hero]?' (copia)':'')]);if(q.eq)o.push([eqi(EQT[q.eq[0]].p[0],z),`Set ${EQT[q.eq[0]].n}, 6 piezas`]);if(r.gm)o.push([ux('s-gem',z),fmt(r.gm)+' gemas']);if(r.tn)o.push([tkIco('n'),r.tn+' tickets']);if(r.tp)o.push([tkIco('p'),r.tp+' dorados']);if(r.co)o.push([ux('s-pot',z),r.co+' núcleos']);if(r.sc)o.push([ux('s-gear',z),r.sc+' piezas']);if(r.goldK)o.push([ux('s-coins',z),fmt(goldKill()*r.goldK)+' oro']);if(r.it!=null)o.push([ux('p-sq',z),'1 equipo '+RAR[r.it].n.toLowerCase()+' o mejor']);return `<div class="pkr">${o.map(x=>`<span>${x[0]}${x[1]}</span>`).join('')}</div>`};
function pkGive(q,id,tb){if(q.pick&&!q.pick.includes(id))return;const x=pkSt(),t=pkPer(q.l[1]);if(pkLeft(q)<=0)return;x[q.k]={t,n:(x[q.k]&&x[q.k].t===t?x[q.k].n:0)+1};obtQ=[];if(q.ps){s.pass.prem=true;obPush(ux('s-crown',34),'Fila premium')}grant(q.pick?Object.assign({hero:id},q.r):q.r);
  if(q.eq)EQSL.forEach(sl=>{const it=eqMk(q.eq[0],sl,sl==='w'?q.eq[2]:q.eq[1],0),g=gainItem(it);obPush(eqi(it.nm,34),g?it.nm:it.nm+' → piezas',RAR[it.r].c)});
  save();if(!tb)setTab('m_shop');obtWin(q.n,'')}
/* paquetes con heroína a elegir */
function pkPick(q,id){const A={buy:()=>PKPAY?pkGive(q,id):pkSoon(q.n+' con '+RD[id].n,q.p)};q.pick.forEach(k=>A['pk_'+k]=()=>pkPick(q,k));
  showModal(`<div class="pkm"><h2>Elige tu Limited</h2><div class="pkp">${q.pick.map(k=>`<button class="${k===id?'on':''}" data-m="pk_${k}">${npt(k,64)}<b>${RD[k].n}</b><small>${s.own[k]?'Ya la tienes: copia':'Nueva'}</small></button>`).join('')}</div><p class="note">También trae el set ${EQT[q.eq[0]].n} legendario y ${q.r.tp} tickets dorados.</p></div>`,[['Volver','close'],[`${RD[id].n} por ${pkPr(q.p)}`,'buy']],A)}
const pkSoon=(n,p)=>showModal(`<div class="pkm"><h2>${n}</h2><p>Este paquete costará ${pkPr(p)}.</p><p class="note">Todavía no se puede comprar. Muy pronto.</p></div>`,[['Entendido','close']]);
const pkCard=q=>{const n=pkLeft(q);return `<div class="pkc${n<=0?' dn':''}" style="--c:${q.c}"><div class="pka">${q.h?uh(q.h,104,92):ux(q.i,62)}</div><div class="pkx"><b>${q.n}</b><small>${q.d}</small>${pkRw(q,18)}<div class="pkf"><small>${pkLim(q)}</small>${nb(n<=0?'Listo':pkPr(q.p),`data-nu="pkb" data-k="${q.k}" ${n<=0?'disabled':''}`,q.p?'':'g')}</div></div></div>`};
const pkFree=()=>unlOk('m_shop')&&PKQ.some(q=>!q.p&&pkLeft(q)>0);
function pkHtml(){const v=subT.pk||'e';return `<div class="nu n-tie pks">${ncur(nGm(),nGo())}<div class="ntol"></div><div class="pkch">${[['e','Especiales'],['s','Día y semana'],['g','Gemas']].map(([k,n])=>`<button class="${v===k?'on':''}" data-nu="pkt" data-k="${k}">${n}</button>`).join('')}</div>
  <div class="pkl">${v==='g'?`<div class="pkg">${PKGM.map(([g,p],i)=>`<div class="pkq">${ux('s-gem',44+i*4)}<b>${pkN(g)}</b><small>La primera vez: ${pkN(g*2)}</small>${nb(pkPr(p),`data-nu="pkgm" data-i="${i}"`)}</div>`).join('')}</div>`:PKQ.filter(q=>q.g===v&&(q.p||pkLeft(q)>0)).sort((a,b)=>(pkLeft(a)<=0)-(pkLeft(b)<=0)).map(pkCard).join('')}</div>
  <div class="nmos"><div class="ntbs"><button data-act="sub" data-g="shop" data-k="gem">Con gemas</button><button class="on" data-act="sub" data-g="shop" data-k="off">Paquetes</button><button data-nu="shp" data-k="ad" class="gr">50 gemas gratis</button></div></div></div>`}
{const o=LAY.m_shop;LAY.m_shop=()=>subT.shop==='off'?pkHtml():o().replace('>Ofertas</button>','>Paquetes</button>')}
NUA.pkt=d=>{subT.pk=d.k;setTab('m_shop')};
NUA.pkb=d=>{const q=PKQ.find(x=>x.k===d.k);if(!q||pkLeft(q)<=0)return;if(q.pick){pkPick(q,q.pick.find(k=>!s.own[k])||q.pick[0]);return}if(!q.p||PKPAY)pkGive(q);else pkSoon(q.n,q.p)};
NUA.pkgm=d=>{const g=PKGM[+d.i];pkSoon(pkN(g[0])+' gemas',g[1])};
/* la Bienvenida también llega por correo en la 1-7, cuando se abre el Equipo (la Tienda abre después); se reclama una vez, en cualquiera de los dos */
MAILS.bienv={t:'Tu paquete de bienvenida',f:'El equipo de Clemente Games',b:'¡Ya se abrió el Equipo! Para que lo estrenes, te mandamos a Sora, un set completo de 6 piezas y 5 tickets de reclutar.'};
{const S0=mailSync,R0=mailRead,q=PKQ.find(x=>x.k==='bien');
mailSync=function(){s.mail=s.mail||{};if(!s.mail.bienv&&unlOk('eq')&&pkLeft(q)>0)s.mail.bienv={c:0,t:Date.now()};if(s.mail.bienv&&pkLeft(q)<=0)s.mail.bienv.c=1;return S0()};
mailRead=function(k){if(k!=='bienv')return R0(k);const M=MAILS[k],m=s.mail[k];showModal(`<div class="mlw"><h2>${M.t}</h2><p class="mlf">De: ${M.f}</p><p class="mlb">${M.b}</p>${pkRw(q,22)}</div>`,m.c?[['Volver','mlback']]:[['Volver','mlback'],['Reclamar','mlget']],{mlback:()=>mailOpen(),mlget:()=>{if(m.c)return;m.c=1;pkGive(q,null,1);mailSync()}})}}
/* puntito en la Tienda del inicio mientras haya un paquete gratis */
setInterval(()=>{const b=document.querySelector('#lobby .lbb[data-go="m_shop"]');if(b)b.classList.toggle('dot',pkFree())},1500);
