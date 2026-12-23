import sys,json
from playwright.sync_api import sync_playwright
PF={'nuevo':(['roxy','tama','pip'],['kiko','nori'],18,0),'medio':(['thordis','rin','cipria'],['sora','yuzu','roxy'],40,1),'fuerte':(['atena','lubu','cipria'],['thordis','rin','sora'],60,3),'tope':(['mary','rider','lana'],['atena','garra','cipria'],66,5)}
OFF=[float(x) for x in (sys.argv[1] if len(sys.argv)>1 else '0').split(',')];N=int(sys.argv[2]) if len(sys.argv)>2 else 3
JS="""([T,X,l,c,off])=>{const W=__t,s=W.s;s.tut=s.tut||{};s.tut.d=1;s.eqNews=1;s.stage=200;s.auto=true;s.spd=1;W.ev("tab='m_cru'");s.own={};for(const i of [...T,...X])s.own[i]={l,c,p:0};s.team=T.slice();s.inv=[];W.build();document.querySelectorAll('#boot,.tut,#tut').forEach(e=>e.remove());s.cru=null;const k=W.ev('crS')();const P=W.ev('pwr')();let lv=1;while(W.ev('crRec')(lv+1,3)<=P)lv++;k.lv=Math.max(1,lv+off);k.top=99;k.on=1;k.n=1;return [P,k.lv]}"""
STEP="""()=>{const W=__t,c=W.s.cru,s0=W.s.team;document.querySelector('#modal').classList.remove('show');if(!c.on)return 'fin';if(W.ev('crNeed')(c)){const id=c.op[c.st-1][Math.floor(Math.random()*3)];c.pre.push(id);c.hp[id]=1}
 W.ev('crFill')(c);const P=W.ev('crPool')(c).filter(i=>W.ev('crHp')(c,i)>.25);{const D={};W.ev('crWith')(s0,()=>{for(const i of P)D[i]=W.ev('stDmg')(i)});P.sort((a,b)=>D[b]-D[a])}c.tm=P.slice(0,3);if(!c.tm.length)W.ev('crFill')(c);const st=c.st;W.ev('crStart')();const U=W.ev('update');let t=0;while(W.ev('CRB')&&!W.ev('CRB').done&&t<900){U(1/30);t+=1/30}
 const win=W.foes().every(e=>e.dead);return [st,win?'G':'p',W.TB.rnd,Math.round(c.tm.reduce((a,i)=>a+(c.hp[i]||0),0)/c.tm.length*100),c.tm.filter(i=>!(c.hp[i]>0)).length,Math.round(t)]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=390,height=844));E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    g.goto('http://127.0.0.1:8767/_t.html');g.wait_for_timeout(1200)
    for k,(T,X,l,c) in PF.items():
        for off in OFF:
            for z in range(N):
                r=g.evaluate(JS,[T,X,l,c,off]);L=[]
                for q in range(7):
                    a=g.evaluate(STEP);
                    if a=='fin':break
                    L.append(a);g.wait_for_timeout(1900)
                ok=len([x for x in L if x[1]=='G'])
                print(k,'poder',r[0],'nv',r[1],'etapas',ok,' '.join(f"{a[0]}{a[1]} r{a[2]} vida{a[3]} ko{a[4]} {a[5]}s" for a in L),flush=True)
    print(E[:3]);b.close()
