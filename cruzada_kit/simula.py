"""Juega capítulos completos de la Cruzada sin dibujar y dice en cuántas peleas y días se gana cada uno.
Uso, desde la raíz del repo:  python3 cruzada_kit/simula.py [perfiles] [repeticiones] [capitulos]
Balance en el bloque v-cru de index.html: CRPQ (poder que pide), CRV (vida), CRA (golpe), CRHEAL (cura del cofre), +.4 de nivel por capítulo."""
import sys,json,os,threading,functools,http.server
from playwright.sync_api import sync_playwright
RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
s=open(RAIZ+'/index.html',encoding='utf8').read()
def pon(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
pon("buildSkills();togs();setTab('sq');lootTick();save();","window.__t={s,ev:x=>eval(x),TB,build:buildSkills};buildSkills();togs();setTab('sq');lootTick();save();");pon("function loop(now){","function loop(now){return;")
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        if self.path!='/_sim.html':return super().do_GET()
        b=s.encode();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=RAIZ));threading.Thread(target=sv.serve_forever,daemon=True).start()
PF={'nuevo':(['roxy','tama','pip'],['kiko','nori'],18,0),'medio':(['thordis','rin','cipria'],['sora','yuzu','roxy'],40,1),'fuerte':(['atena','lubu','cipria'],['thordis','rin','sora'],60,3),'tope':(['mary','rider','lana'],['atena','garra','cipria'],66,5)}
ks=sys.argv[1].split(',') if len(sys.argv)>1 else list(PF);N=int(sys.argv[2]) if len(sys.argv)>2 else 2;CP=int(sys.argv[3]) if len(sys.argv)>3 else 2
INI="""([T,X,l,c])=>{const o=window.setTimeout;window.setTimeout=(f,t,...a)=>o(f,(t||0)*.02,...a);const W=__t,s=W.s;s.tut=s.tut||{};s.tut.d=1;s.eqNews=1;s.stage=200;s.auto=true;s.spd=1;W.ev("tab='m_cru'");s.own={};for(const i of [...T,...X])s.own[i]={l,c,p:0};s.team=T.slice();s.inv=[];W.build();document.querySelectorAll('#boot,.tut,#tut').forEach(e=>e.remove());s.cru=null;const k=W.ev('crS')();k.on=1;return [Math.round(W.ev('pwr')()),k.lv]}"""
PASO="""()=>{const W=__t,c=W.ev('crS')(),s0=W.s.team,hp=W.ev('crHp');document.querySelector('#modal').classList.remove('show');if(!c.on)c.on=1;if(W.ev('crNeed')(c)){const id=c.op[c.pre.length][Math.floor(Math.random()*3)];c.pre.push(id);c.hp[id]=1}
 let dia=0;W.ev('crFill')(c);let P=W.ev('crPool')(c);if(!P.some(i=>hp(c,i)>0)){c.hp={};dia=1;P=W.ev('crPool')(c)}
 {const D={};W.ev('crWith')(s0,()=>{for(const i of P)D[i]=W.ev('stDmg')(i)});P=P.filter(i=>hp(c,i)>0).sort((a,b)=>(hp(c,b)>.25)-(hp(c,a)>.25)||D[b]-D[a])}
 c.tm=P.slice(0,3);const st=c.st,cp=c.cp,lv=c.lv,R=W.ev('crRec')(lv,st),pw=W.ev('crLv')(c),tm=c.tm.slice();W.ev('crStart')();W.ev('hold=null');W.s.auto=true;const U=W.ev('update');let t=0;while(W.ev('CRB')&&!W.ev('CRB').done&&t<900){U(1/30);t+=1/30}
 const g=W.ev('foes').every(e=>e.dead);return {cp,st,g,r:W.TB.rnd,dia,t:Math.round(t),v:tm.map(i=>Math.round((c.hp[i]||0)*100)),q:+(pw/R).toFixed(2),lv}}"""
with sync_playwright() as p:
    ex='/usr/bin/google-chrome';b=p.chromium.launch(args=['--no-sandbox'],**({'executable_path':ex} if os.path.exists(ex) else {}));g=b.new_page(viewport=dict(width=390,height=844));E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    for k in ks:
        T,X,l,c=PF[k]
        for z in range(N):
            g.goto(f'http://127.0.0.1:{sv.server_port}/_sim.html');g.wait_for_timeout(700);r=g.evaluate(INI,[T,X,l,c]);cap={}
            for q in range(26*CP):
                a=g.evaluate(PASO);g.wait_for_timeout(90)
                if a['cp']>CP:break
                w=cap.setdefault(a['cp'],dict(p=0,d=1,L=[],lv=a['lv'],s=0));w['p']+=1;w['d']+=a['dia'];w['s']+=a['t'];w['L'].append(f"{a['st']}{'' if a['g'] else 'x'}(r{a['r']} {'/'.join(map(str,a['v']))})")
            for n,w in cap.items():print(k,'poder',r[0],'cap',n,'nv',w['lv'],'| peleas',w['p'],'dias',w['d'],f"{w['s']//60}min",'|',' '.join(w['L']),flush=True)
    print(E[:3]);b.close()
