// Cruzada: juega un capítulo completo con el perfil (y sus 5 mejores de banca) y dice peleas, días y vida
const P=require('./pelea');
module.exports=function cruz(g,p,CP=1){const{E,s}=g;P.perfil(g,p);const L=p.l,own=Object.keys(s.own);
  // las demás que tiene: suben por detrás del equipo principal
  const pot=id=>E('RD')[id].atk;const ban=own.filter(i=>!p.tm.includes(i)).sort((a,b)=>pot(b)-pot(a)).slice(0,6);ban.forEach((id,i)=>{s.own[id].l=Math.max(1,Math.round(L*(i<2?.85:.7)))});
  s.cru=null;E("tab='m_cru'");let c=E('crS')();c.on=1;const out={lv:c.lv,pw:E('pwr()'),p:0,d:1,L:[]};const cp0=c.cp;let g2=0;
  while(c.cp<cp0+CP&&g2++<40){if(!c.on){c.on=1}if(E('crNeed')(c)){const D=c.op[c.pre.length];const id=D[Math.floor(Math.random()*3)];c.pre.push(id);c.hp[id]=1}
    E('crFill')(c);let pool=E('crPool')(c);const hp=i=>E('crHp')(c,i);if(!pool.some(i=>hp(i)>0)){c.hp={};out.d++;pool=E('crPool')(c)}
    const D={};E('crWith')(s.team,()=>{for(const i of pool)D[i]=E('stDmg')(i)});pool=pool.filter(i=>hp(i)>0).sort((a,b)=>(hp(b)>.25)-(hp(a)>.25)||D[b]-D[a]);
    c.tm=pool.slice(0,3);const st=c.st,tm=c.tm.slice();E('crStart()');P.arr(E);const r=P.corre(g,E('(()=>!CRB||CRB.done)'),{max:30000});const win=E('foes').every(e=>e.dead);const rd=E('TB.rnd');for(let i=0;i<4;i++)g.reloj(1000);out.p++;out.L.push(st+(win?'':'x')+'r'+rd+' '+tm.map(i=>Math.round(100*(c.hp[i]||0))).join('/'))}
  return out};
