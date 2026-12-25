/* solo en la versión oculta de prueba: órdenes por la dirección (#krx:orden) */
{const f=()=>{const h=decodeURIComponent(location.hash);if(!/^#krx:/.test(h))return;for(const o of h.slice(5).split('/')){const[a,b,c]=o.split('-');
  if(a==='z'){s.tut.d=1;for(const q of LEC)s.tut.tp[q.k]=1;s.stage=Math.max(s.stage,60);s.eqNews=2;'pip nori kiko rider mary cipria lubu kagura sora mika centella ovillo atena rin tama yuzu brasa flora'.split(' ').forEach(i=>{if(!s.own[i])s.own[i]={l:20,c:0,p:0}});s.team=['rider','mary','kiko'];buildSkills();save();sheet.classList.add('open');setTab('modes')}
  if(a==='t'){sheet.classList.add('open');subT.cor=b||'';setTab(c||'m_cor')}
  if(a==='lec'){delete s.tut.tp.l_cor;save()}
  if(a==='f'){const c0=krS();c0.f=+b;c0.mx=Math.max(c0.mx,+b);c0.pr=krLi(c0.mx);save()}
  if(a==='w'){krS().w={id:b,k:c};s.lobH=b;save()}
  if(a==='m'){krS().ms[krMk()]={n:+b};save()}
  if(a==='ir')krJugar();
  if(a==='ia'){const m=KV.m,p=m.pl[0];p.q=.9;p.st=0;krAI(m,p);save();krRe()}
  if(a==='pe')krPelear();
  if(a==='v'){krS().sp=+b;save()}
  if(a==='tes'){krTes(KV.m);save();krTeso()}
  if(a==='sel'){KV.sel=KV.m.pl[0].un[+b||0];krRe()}
  if(a==='gana'){const m=KV.m;m.pl.forEach((p,i)=>{if(i){p.pl=9-i;p.hp=0}});m.pl[0].pl=1;krPremio(m);krFinV()}
  if(a==='x'){krCierra();sheet.classList.remove('open')}
  if(a==='b'){prepOpen();prepGo()}}};window.addEventListener('hashchange',()=>{try{f()}catch(e){toast(e.message)}});setTimeout(()=>{try{f()}catch(e){toast(e.message)}},6000)}
