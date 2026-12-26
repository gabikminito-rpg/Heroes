"""Jugador de prueba: juega día por día con las reglas reales (recluta, sube niveles, equipo, laboratorio,
campaña, Normal, Difícil, Torre, mazmorras y evento) y dice a qué ritmo avanza.
Uso, desde la raíz del repo:  python3 enemigos_kit/balance/jugador.py nombre días peleas_por_día
Ejemplo:                      python3 enemigos_kit/balance/jugador.py casual 60 12
Empieza con 300 gemas y 50 de oro (sin las gemas de prueba).
"""
import sys,json,time
import medir
from playwright.sync_api import sync_playwright
INIT="""(()=>{const D=Date;window.__off=0;class F extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}}window.Date=F})();"""
BOT="""()=>{const W=__t,E=W.ev,s=W.s;const B=window.BOT={log:{}};
 E("setTab=()=>{};gachaShow=()=>{G={}};showModal=()=>{};obtWin=()=>{obtQ=[]};resWin=()=>{obtQ=[]};vicWin=()=>{VIC=0};toast=()=>{};eqChest=()=>{};defeatWin=()=>{VIC=0};netSync=()=>{}");
 const act=(a,d)=>{try{E('extAct')(a,{dataset:d||{}})}catch(e){B.err=String(e).slice(0,160)}};
 const RD=E('RD'),up=E('update');
 B.sleep=()=>new Promise(r=>setTimeout(r,0));
 // una pelea real, en auto
 B.fight=async start=>{E("mode='farm';VIC=0;foes=[];shots=[];fighting=false;TB.on=0;QP=0;ovs=[];ults.length=0;late.length=0;LXQ.length=0;UXA.length=0");E('hp=maxHp()');for(const i of s.team){delete E('HH')[i];E('hs')(i).m=0}start();E('hold=null');const md=E('mode');if(md==='farm')return null;s.auto=true;s.spd=1;let n=0;
  while(n<12000){for(let k=0;k<40&&E('mode')===md;k++){E('if(HSTOP>0)HSTOP=0;if(USM>0)USM=0');up(1/25);n++}if(E('mode')!==md)break;await B.sleep()}
  const b=E('BST'),o={d:b.d,r:E('TB.rnd'),ok:E('mode')==='farm'};if(!o.ok)E("QT=1;try{endMode(false)}finally{QT=0}");E('VIC=0');B.n=(B.n||0)+1;return o};
 B.titan=async k=>{E("mode='farm';VIC=0;foes=[];shots=[];fighting=false;TB.on=0;QP=0;TTN=null");E('hp=maxHp()');for(const i of s.team){delete E('HH')[i];E('hs')(i).m=0}s.auto=true;E('ttStart')(k);s.auto=true;let n=0;
  while(n<16000&&E('TTN&&!TTN.done')){s.auto=true;for(let q=0;q<40&&E('TTN&&!TTN.done');q++){E('if(HSTOP>0)HSTOP=0;if(USM>0)USM=0');up(1/25);n++}await B.sleep()}
  if(E('TTN&&!TTN.done'))E("QT=1;try{endMode(false)}finally{QT=0}");for(let q=0;q<60&&E("mode")!=='farm';q++)await new Promise(r=>setTimeout(r,60));E('VIC=0');B.n++};
 const own=()=>Object.keys(s.own).filter(i=>RD[i]&&E('ART')[i]);
 const F={R:.35,SR:.5,SSR:.75,UR:1,LR:1.35,LIM:1.6};
 const pot=id=>RD[id].atk*F[RD[id].r]*(1+.05*s.own[id].c)*Math.pow(1.05,2*s.own[id].c)*(1+.03*s.own[id].c);
 B.team=()=>{const L=own().sort((a,b)=>pot(b)-pot(a)),h=L.filter(i=>RD[i].type==='heal'),d=L.filter(i=>RD[i].type!=='heal');const t=d.slice(0,h.length?2:3);if(h.length)t.push(h[0]);s.team=t.slice(0,3);W.build()};
 B.claim=()=>{for(const q of E('DQ'))act('dq',{k:q.k});for(let i=0;i<5;i++)if(E('dChOk')(i))act('dqbox',{i});act('dqall');for(const q of E('WQ'))act('wq',{k:q.k});for(let i=0;i<5;i++)if(E('wChOk')(i))act('wqbox',{i});
  for(const q of E('ACH'))for(let i=0;i<4;i++)act('ach',{k:q.k});for(let i=0;i<6;i++)act('reg');for(let d=1;d<8;d++)for(let j=0;j<4;j++)act('nvt',{d,j});for(let i=0;i<5;i++)if(E('unlOk')('m_guide')&&E('nvBoxOk')(i)&&!s.nv.bx.includes(i))act('nvbox',{i});
  if(E('unlOk')('m_story'))for(let q=0;q<3;q++){for(let j=0;j<4;j++)act('cht',{j});act('chend')}act('passall');
  const FS=E('FS');if(E('unlOk')('m_fair'))for(const f of FS)for(let i=0;i<f.lim;i++)act('fbuy',{k:f.k})};
 B.spend=()=>{ // reclutar
  let g=0;while((s.tix.n>=10||s.gems>=900)&&g++<60)E('pull')(10);while(s.tix.p>=1&&g++<200)E('pull')(1,1);
  // estrellas y esencia
  for(const id of own())while(E('esSube')(id));
  B.team();for(const id of s.team){const c=E('ESSC')[E('cpR')(id)];while((s.ebuy||0)<5&&(s.ess||0)>=c&&E('esFalta')(id)>0){s.ess-=c;s.ebuy=(s.ebuy||0)+1;s.own[id].p++}while(E('esSube')(id));}
  // libros: lo mas barato primero, la habilidad antes que el basico
  for(let q=0;q<90;q++){let b=null;for(const id of s.team)for(const i of[1,2,0])if(E('haPuede')(id,i)){const c=E('haPide')(id,i)*(i?1:1.6);if(!b||c<b[2])b=[id,i,c]}if(!b)break;E('haSube')(b[0],b[1])}
  // niveles parejos
  for(let q=0;q<900;q++){let b=null;for(const id of s.team)if(s.own[id].l<E('lvCap')(id)&&(!b||s.own[id].l<s.own[b].l))b=id;if(!b)break;const c=E('lvCost')(b);if(s.gold<c)break;s.gold-=c;s.own[b].l++;E('addStat')('ups')}
  // equipo, reliquias, laboratorio
  if(s.stage>=7){E('eqBest')();act('iscrall');for(let q=0;q<80;q++){const L=s.team.flatMap(id=>E('EQSL').map(z=>E('eqIt')(id,z))).filter(i=>i&&i.l<E("eqTop")(i)).sort((a,b)=>E('upC')(a)-E('upC')(b));const it=L.find(i=>s.scrap>=E('upC')(i));if(!it)break;{s.scrap-=E('upC')(it);it.l++;if(it.l%3===0)E('eqMile')(it);E('eqDirty')()}}}
  s.rel=s.rel||{};for(const id of s.team)if(E('relHas')(id)){const a=(s.rel[id]||[]).slice();E('RELL').forEach((L,i)=>{if(s.own[id].l>=L)a[i]=1});s.rel[id]=a}
  if(E('unlOk')('m_lab'))for(let q=0;q<40;q++){const L=['atk','sk','cr','hp','boss','ult','spd'].map(k=>[k,E('labC')(k),E('LAB').find(x=>x.k===k).max]).filter(x=>!x[2]||s.lab[x[0]]<x[2]).sort((a,b)=>a[1]-b[1]);if(!L.length||s.cores<L[0][1])break;act('lab',{k:L[0][0]})}};
 B.day=async(maxF,off)=>{const o={f:0};window.__off+=864e5;E('newDay()');if(s.wk!==E('weekId()'))E('newWeek()');B.n=0;
  // oro sin conexión
  const secs=off.reduce((a,h)=>a+Math.min(8,h)*3600,0),kps=Math.min(1,E('teamDps()')/E('enemyHp()'));const g0=secs*kps*E('goldKill()')*(E('ENE.ofl')||.2);s.gold+=g0;o.off=g0;
  act('cal');E('addStat')('ads');B.claim();B.spend();
  let fails=0;while(o.f<maxF&&fails<2){const a=s.stage;s.dif=0;const r=await B.fight(()=>{s.kills=15;s.bossFail=false;W.start()});if(!r){o.e='no abrió';break}o.f++;if(s.stage===a)fails++;else{fails=0;if(o.f%4===0||s.stage<12)B.spend()}}
  for(const d of[1,2]){let q=0;if(!E('unlOk')('dif')||!E('difOk')(d))continue;s.dst=s.dst||{};while(o.f<maxF+10&&q<1&&!E('difDone')(d)){const a=s.dst[d]||1;s.dif=d;const r=await B.fight(()=>{s.kills=15;E('difIn()');W.start()});s.dif=0;if(!r)break;o.f++;if((s.dst[d]||1)===a)q++}}
  s.dif=0;if(E('unlOk')('torre')){let q=0,m=0;while(q<1&&m++<8){const a=s.tower;await B.fight(()=>E('startTower()'));o.f++;if(s.tower===a)q++;for(const [n,r] of E('twPend()')){s.twc=(s.twc||[]).concat(n);E('grant')({hero:{UR:'carmin',LR:'lubu',LIM:'rider'}[r]})}}}
  // Torre Hardcore: hasta perder
  if(E('hcOpen')(E('hcN()'))&&E('hcN()')<=30){let q=0,m=0;while(q<1&&m++<3){const a=E('hcN()');await B.fight(()=>E('startHC')(a));if(E('hcN()')===a)q++;o.f++}}
  // Titanes: 3 victorias al día; al perder prueba con otro
  if(s.stage>=91){let bad={};for(let z=0;z<4;z++){const S=E('ttSt()');if(S.n>=3)break;const k=['rider','mary','centella'].filter(k=>!bad[k]).sort((a,b)=>(s.team.includes(b)?1:0)-(s.team.includes(a)?1:0)||E('ttLvl')(a)-E('ttLvl')(b))[0];if(!k)break;const n=S.n;await B.titan(k);o.f++;if(E('ttSt()').n===n)bad[k]=1}}
  o.dun={};for(const [k,u] of[['gold','mazmorra'],['cores','boveda'],['gems','horda']])if(E('unlOk')(u)){let n=0;while(s.dkeys[k]>0&&n++<3){const l=(s.dl&&s.dl[k])||1;const kk=s.dkeys[k];await B.fight(()=>E('startDungeon')(k));if(s.dkeys[k]===kk)s.dkeys[k]--;o.f++}}
  if(!E('unlOk')('m_evb')){}else if(B.evd==null||B.dn%3===0){B.evd={};for(const k of E('EVK')){const r=await B.fight(()=>E('evStart')(k));B.evd[k]=r?E('evTier')(r.d):0;if(r)B.evm=Math.max(k===E('EVK')[0]?0:B.evm||0,r.d)}}else for(const k of E('EVK')){s.ess=(s.ess||0)+E('evEss')(B.evd[k],k)}
  B.claim();B.spend();B.dn=(B.dn||0)+1;
  return Object.assign(o,{st:s.stage,team:s.team.map(i=>RD[i].n+' '+RD[i].r+' Nv'+s.own[i].l+' '+E('esDe')(i)+'* h'+(s.own[i].h||[1,1,1]).join('/')),dst:s.dst,lib:s.lib,tower:s.tower-1,hc:(s.hc||1)-1,tomo:Object.entries(s.tomo||{}).map(([k,t])=>k[0]+t.l).join(''),dl:s.dl,gold:s.gold,gems:s.gems,pulls:s.st.pulls,ess:s.ess,lab:s.lab,kills:s.dq.kills,ev:B.evm,tier:Object.values(B.evd||{}).join(''),dqc:s.dqc.length,wqc:s.wqc.length,cores:s.cores,scrap:s.scrap,tela:s.tela||0,eq:s.team.map(id=>E('EQSL').map(z=>{const i=E('eqIt')(id,z);return i?i.r+'+'+i.l:'-'}).join(',')).join(' '),err:B.err,n:B.n,nlim:own().filter(i=>RD[i].r==='LIM').length,nlr:own().filter(i=>RD[i].r==='LR').length,nur:own().filter(i=>RD[i].r==='UR').length})};
}"""
def play(cfg,days,maxF,off,cv=None,tag='',every=1):
    with sync_playwright() as p:
        ex='/usr/bin/google-chrome';b=p.chromium.launch(args=['--no-sandbox'],**({'executable_path':ex} if __import__('os').path.exists(ex) else {}));cx=b.new_context(viewport={'width':390,'height':844});cx.add_init_script(INIT);pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
        pg.goto(medir.sirve());pg.wait_for_timeout(1200)
        pg.evaluate("()=>{const s=__t.s;s.tut.d=1;s.tut.sc=2;s.tut.rp=1;s.adm=0;s.gems=300;s.gold=50}")
        if cv:pg.evaluate("c=>{const E=__t.ev;for(const k in c)eval;Object.assign(E('ENE.cv'),c)}",cv)
        pg.evaluate(BOT);rows=[];t0=time.time()
        for d in range(1,days+1):
            pg.evaluate("([m,o])=>{window.__R=null;BOT.day(m,o).then(r=>window.__R=r,e=>window.__R={fatal:String(e.stack||e).slice(0,400)})}",[maxF,off])
            while True:
                pg.wait_for_timeout(100);r=pg.evaluate("()=>window.__R")
                if r:break
            rows.append(r)
            if 'fatal' in r:print(tag,d,r,flush=True);break
            if d%every==0 or d<4:print(f"{tag} día {d}: cap {(r['st']-1)//10+1}-{(r['st']-1)%10+1} | {' / '.join(r['team'])} | eq {r['eq']} | Normal {(r['dst'] or {}).get('1',1)} Dif {(r['dst'] or {}).get('2',1)} | torre {r['tower']} hc {r['hc']} tomos {r['tomo'] or '-'} | maz {r['dl']} | oro {r['gold']:.3g} | recl {r['pulls']} LIM{r['nlim']} LR{r['nlr']} UR{r['nur']} | ev {r['tier']} {r.get('ev') or 0:.3g} | kills {r['kills']} dq{r['dqc']} wq{r['wqc']} | lab {r['lab']['atk']}/{r['lab']['hp']}/{r['lab']['boss']} | {r['n']} peleas {time.time()-t0:.0f}s {r['err'] or ''}",flush=True)
        b.close()
        if er:print('ERR',set(er))
        return rows
if __name__=='__main__':
    play(None,int(sys.argv[2]),int(sys.argv[3]),[8,6],json.loads(sys.argv[4]) if len(sys.argv)>4 else None,tag=sys.argv[1],every=3)
