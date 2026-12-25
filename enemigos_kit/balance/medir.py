"""Mide hasta qué etapa llega cada equipo, jugando la pelea real sin dibujar (unos segundos por pelea).
Uso, desde la raíz del repo:  python3 enemigos_kit/balance/medir.py
Probar otra curva sin tocar el juego:  python3 enemigos_kit/balance/medir.py '{"h":1.35}'
Los números de la curva están en ENE.cv de index.html: n etapa donde empieza, h vida, a daño, g oro.
"""
import sys,json,os,threading,functools,http.server
from playwright.sync_api import sync_playwright
RAIZ=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
s=open(RAIZ+'/index.html').read()
def pon(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
pon("buildSkills();togs();setTab('sq');lootTick();save();","window.__t={s,ev:x=>eval(x),TB,start:startBoss,build:buildSkills};buildSkills();togs();setTab('sq');lootTick();save();")
pon("function loop(now){","function loop(now){return;")
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        if self.path!='/_medir.html':return super().do_GET()
        b=s.encode();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
def sirve():
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=RAIZ));threading.Thread(target=sv.serve_forever,daemon=True).start()
    return f'http://127.0.0.1:{sv.server_port}/_medir.html'
# equipo, nivel, copias, rareza del equipo (-1 nada, 4 mítico), + del equipo (de 10: se pasa a 15; 6 piezas del mismo set), reliquias, laboratorio (atacar, vida, jefes)
PF={
 'a ch5 Nv33':(['lubu','rin','lumina'],33,0,2,2,1,(4,4,3)),
 'b ch8 Nv40':(['lubu','susanoa','merengue'],40,0,3,2,2,(6,6,5)),
 'c ch17 Nv45':(['brigid','carmin','merengue'],45,1,3,4,2,(8,8,7)),
 'd ch30 Nv52':(['garra','brisa','lumina'],52,0,3,6,2,(10,10,9)),
 'e ch40 Nv56':(['brigid','lubu','lana'],56,0,3,8,2,(10,10,11)),
 'f final Nv60 LIM':(['rider','brigid','lana'],60,1,3,10,3,(10,10,12)),
 'g final Nv60 LR':(['lubu','centella','solenne'],60,2,3,10,3,(10,10,12)),
 'h final Nv60 UR':(['susanoa','thordis','merengue'],60,4,4,10,3,(10,10,12)),
}
JS="""async ([tm,l,c,er,el,rl,lab,mode,st,maxr])=>{const W=__t,s=W.s,E=W.ev;
 s.tut=s.tut||{};s.tut.d=1;s.tut.sc=2;s.auto=true;s.tb=1;s.spd=1;s.inv=[];s.eq={};s.rel={};s.uid=1;for(const id of tm){s.own[id]={l,c,p:0};s.got[id]=1;
  if(er>=0){const z=E(`RD['${id}'].type`)==='heal'?'cos':er<3?'arq':'sam';s.eq[id]={};for(const sl of E('EQSL')){const it=E(`eqMk('${z}','${sl}',${er},${Math.round(el*1.5)})`);if('cgb'.includes(sl))it.m={c:'red',g:'crit',b:'cd'}[sl];if(sl==='a'&&z!=='cos')it.m='cdmg';s.inv.push(it);s.eq[id][sl]=it.u}E('eqDirty()')}s.rel[id]=[0,1,2].map(i=>i<rl?1:0)}
 s.team=tm.slice();Object.assign(s.lab,{atk:lab[0],hp:lab[1],boss:Math.min(10,lab[2]),ult:lab[0]>5?2:0,sk:lab[0],cr:Math.min(10,lab[0]),spd:lab[0]>5?5:2});s.st.kills=l>=20?2000:0;s.st.bosses=l>=20?20:0;s.stage=st;s.dif=0;W.build();
 E('mode="farm";VIC=0;foes=[];shots=[];fighting=false;modal.classList.remove("show")');E('HH')&&tm.forEach(i=>delete E('HH')[i]);E('hp=maxHp()');
 E('startBoss()');if(E('mode')!=='boss')return {err:E('mode')};E('fighting=true');s.auto=true;
 const inf=mode==='dmg';let n=0,t0=performance.now(),mn=1;const up=E('update'),D=E('(()=>BST)');let hpT=0;
 if(inf){const b=E('foes')[0];for(const e of E('foes').slice(1))e.dead=true;E('foes=foes.slice(0,1)');b.hp=b.max=1e30;b.atk=0;E('foes')[0].atk=1e-9}
 else hpT=E('foes').reduce((a,e)=>a+e.max,0);
 let last=0;const bst=()=>E('BST');let res=null;const RN=()=>E('TB.rnd');
 while(n<60000){for(let k=0;k<40;k++){if(E('mode')!=='boss')break;if(inf)E('hp=maxHp();for(const i of s.team)HH[i]=hhMax(i)');
   E('if(HSTOP>0)HSTOP=0;if(USM>0)USM=0');up(1/25);n++;if(!inf)mn=Math.min(mn,E('hp/maxHp()'));}
   if(E('mode')!=='boss')break;last=bst().d;await new Promise(r=>setTimeout(r,0));if(performance.now()-t0>25000){res='tiempo';break}}
 const o={d:bst().d,r:RN(),n,ms:Math.round(performance.now()-t0),mn:+mn.toFixed(2),hpT,stage:s.stage,win:s.stage>st,h:Object.fromEntries(tm.map(i=>[i,bst().h[i]||0])),pw:E('teamDps()'),mhp:E('maxHp()'),res};
 E('mode="farm";VIC=0;foes=[];fighting=false');return o}"""

ET={'a':[20,30,40,50],'b':[60,80,100,120],'c':[100,130,150,170],'d':[200,250,300],'e':[250,300,350,400],'f':[400,500,550,600],'g':[400,500,550,600],'h':[300,400,500,600]}
if __name__=='__main__':
    cv=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
    url=sirve()
    with sync_playwright() as p:
        ex='/usr/bin/google-chrome';b=p.chromium.launch(args=['--no-sandbox'],**({'executable_path':ex} if os.path.exists(ex) else {}));pg=b.new_page(viewport={'width':390,'height':844})
        for k,L in ET.items():
            nm=next(x for x in PF if x[0]==k);a=PF[nm];o=[]
            for st in L:
                w=[]
                for _ in range(2):
                    pg.goto(url);pg.wait_for_timeout(250);pg.evaluate("c=>Object.assign(__t.ev('ENE.cv'),c)",cv)
                    w.append(pg.evaluate(JS,[*a[:3],a[3],a[4],a[5],a[6],'st',st,12]))
                g=sum(x['win'] for x in w);o.append(f"{st} {['no','a veces','SI'][g]} (ronda {min(12,w[0]['r'])}, vida {max(x['mn'] for x in w)})")
            print(nm,'|',' · '.join(o),flush=True)
        b.close()
