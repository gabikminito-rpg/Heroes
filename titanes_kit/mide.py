# mide las 6 titanes con los perfiles de jugador del balance nuevo (equipo, reliquias, laboratorio). auto = AUTO del juego, listo = usa el truco
import sys,json,os; sys.path.insert(0,'/home/claude/gabikminito-rpg/heroes/enemigos_kit/balance'); sys.argv=[sys.argv[0]]+sys.argv[1:]
import medir; from medir import *; from multiprocessing import Pool
PF['b2 ch10 Nv42']=(['lubu','susanoa','merengue'],42,0,3,3,2,(6,6,5)); PF['b3 ch12 LIM']=(['rider','centella','merengue'],43,0,3,3,2,(7,7,6)); PF['b4 ch12 sin cura']=(['rider','centella','mary'],43,0,3,3,2,(7,7,6)); PF['f2 final RCM']=(['rider','centella','mary'],60,2,3,10,3,(10,10,12)); PF['i inicio ch10 debil']=(['susanoa','rin','merengue'],40,0,2,2,2,(5,5,4))
JS2="""async ([tm,l,c,er,el,rl,lab,k,lv,listo,tomo,mul])=>{const W=__t,s=W.s,E=W.ev;
 s.tut=s.tut||{};s.tut.d=1;s.tut.sc=2;s.auto=true;s.tb=1;s.spd=1;s.inv=[];s.eq={};s.rel={};s.uid=1;for(const id of tm){s.own[id]={l,c,p:0};s.got[id]=1;
  if(er>=0){const a={u:s.uid++,sl:'w',r:er,l:el,nm:'Vaso cósmico'},b={u:s.uid++,sl:'a',r:er,l:el,nm:'Moño'};s.inv.push(a,b);s.eq[id]={w:a.u,a:b.u}}s.rel[id]=[0,1,2].map(i=>i<rl?1:0)}
 s.team=tm.slice();Object.assign(s.lab,{atk:lab[0],hp:lab[1],boss:lab[2],ult:lab[0]>5?2:0,cdt:lab[0]>5?1:0});s.st.kills=2000;s.st.bosses=20;s.stage=95;s.dif=0;s.tomo={};if(tomo)for(const q of tm)s.tomo[q]={l:tomo,p:0,e:1};s.tit={d:E('today()'),n:0,w:{[k]:lv-1}};W.build();
 E('mode="farm";VIC=0;TTN=null;LXQ=[];foes=[];shots=[];fighting=false;modal.classList.remove("show")');tm.forEach(i=>delete E('HH')[i]);E('hp=maxHp()');E("setTimeout=(f)=>f()");
 if(listo)E(`tbAuto=()=>{const id=TB.cur,r=RD[id],e=ttE();if(!e)return tbDo('atk');const sk=!((TB.cd||{})[id]>0),ul=!!HU(id)&&(TB.uc[id]||0)>=TBU,h=r.type==='heal',low=hp<maxHp()*.7;
   if(tmAuto(id)&&!(e.tk==='lana'&&e.ov.some(v=>v)&&id!=='lana'))return tbDo('tm');
   if(ttMk(id)&&sk)return tbDo('sk');if(h&&low&&(ul||sk))return tbDo(ul?'ult':'sk');
   if(e.tk==='lana'&&e.ov.some(v=>v))return tbDo('atk');
   if(e.tk==='brigid'&&e.duel&&id!==e.duel&&!h)return tbDo(sk&&r.type==='buff'?'sk':'atk');
   if(ul&&!h)return tbDo('ult');if(sk&&!h&&(e.tk!=='astra'||(TB.cd[id]||0)<1&&tbSc(id)-(s.lab.cdt||0)<=1))return tbDo('sk');return tbDo('atk')}`);
 E('ttStart')(k);if(E('mode')!=='boss')return{err:1};const x=E('foes')[0];if(mul){x.hp*=mul[0];x.max*=mul[0];x.atk*=mul[1]}
 E('for(const q in DGM)DG[q]={ok:true,m:DGM[q],im:{}}');let n=0,mn=1,t0=performance.now();const up=E('update');let ult=0,ls='',hh=1;
 while(n<30000&&E('TTN&&!TTN.done')){for(let q=0;q<60&&E('TTN&&!TTN.done');q++){E('if(HSTOP>0)HSTOP=0;if(USM>0)USM=0');hh=E('TTN.done')?hh:E('hp/maxHp()');up(1/25);n++;if(x.dgs!==ls){ls=x.dgs;if(ls==='ult')ult++}}await new Promise(r=>r())}
 return{win:x.hp<=0||x.dead||x.dgd?1:0,r:E('TB.rnd'),d:Math.round(100*(1-Math.max(0,x.hp)/x.max)),hp:Math.round(100*hh),n,ult,tn:x.n}}"""
def uno(a):
    url,pf,k,lv,listo,tomo,mul,reps=a
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox']); g=b.new_page(viewport={'width':390,'height':844}); W=[]
        for _ in range(reps):
            g.goto(url); g.wait_for_timeout(250); W.append(g.evaluate(JS2,[*pf[1][:6],list(pf[1][6]),k,lv,listo,tomo,mul]))
        b.close()
    return pf[0],k,lv,listo,tomo,W
def tabla(PS,KS,LV,modos=(0,1),tomo=0,mul=None,reps=3):
    url=sirve(); J=[(url,(n,PF[n]),k,lv,m,tomo,(mul or {}).get(k),reps) for n in PS for lv in LV for m in modos for k in KS]
    R={}
    with Pool(2) as P:
        for n,k,lv,m,t,W in P.imap_unordered(uno,J): R[n,lv,m,k]=W
    for n in PS:
        for lv in LV:
            for m in modos: print(f"{n:22s} T{lv} {'listo' if m else 'auto '} | "+' | '.join(f"{k[:6]} {sum(w['win'] for w in R[n,lv,m,k])}/{reps} {min(w['d'] for w in R[n,lv,m,k])}-{max(w['d'] for w in R[n,lv,m,k])}% r{max(w['r'] for w in R[n,lv,m,k])} v{sum(w['hp'] for w in R[n,lv,m,k])//reps} u{max(w['ult'] for w in R[n,lv,m,k])}" for k in KS),flush=True)
if __name__=='__main__':
    A=eval('dict('+sys.argv[1]+')'); q=A.pop('p').split(','); PS=[n for n in PF if n.split()[0] in q]; tabla(PS,**A)
