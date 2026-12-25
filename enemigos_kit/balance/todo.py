"""Capítulos 20 a 60 con TODO lo que da fuerza: nivel, copias, 6 piezas con set y atributos, reliquias, laboratorio, Colección, títulos y tomos.
Uso, desde la raíz del repo:  python3 enemigos_kit/balance/todo.py ["cap 50,cap 60"] ['{"h":[[1,.34],...],"k":[...]}' otras curvas de ENE.aj]"""
import os,sys,json,medir
from playwright.sync_api import sync_playwright
# equipo, nivel, copias, rareza y + del equipo, reliquias, laboratorio, heroínas que tiene, torre, hardcore, nivel de tomo, etapas a probar
PF={
 'cap 20 LIM':(['brigid','centella','solenne'],46,0,3,5,2,7,40,110,1,0,[200,230]),
 'cap 20 LR':(['centella','lubu','solenne'],46,0,3,5,2,7,40,110,1,0,[200,230]),
 'cap 30 LIM':(['garra','brigid','solenne'],50,1,3,7,2,8,52,170,7,1,[300,340]),
 'cap 30 LR':(['centella','lubu','solenne'],50,1,3,7,2,8,52,170,7,1,[300,340]),
 'cap 40 LIM':(['garra','brigid','solenne'],54,2,3,10,2,10,60,240,12,3,[400,440]),
 'cap 40 LR':(['centella','lubu','solenne'],54,2,3,10,2,10,60,240,12,3,[400,440]),
 'cap 50 LIM':(['rider','garra','solenne'],56,1,3,10,2,10,64,290,18,2,[480,500,540]),
 'cap 50 LR':(['centella','lubu','solenne'],56,2,3,10,2,10,64,290,18,2,[480,500,540]),
 'cap 60 LIM':(['rider','garra','lana'],60,2,3,10,3,10,68,310,31,3,[580,600]),
 'cap 60 LR':(['centella','lubu','solenne'],60,3,3,10,3,10,68,310,31,3,[580,600]),
 'cap 30 sin limpia':(['centella','lubu','merengue'],50,1,3,7,2,8,52,170,7,1,[300,340]),
 'cap 30 sin cura':(['centella','lubu','susanoa'],50,1,3,7,2,8,52,170,7,1,[300,340]),
 'cap 50 sin limpia':(['centella','lubu','merengue'],56,2,3,10,2,10,64,290,18,2,[480,500,540]),
 'cap 50 sin cura':(['centella','lubu','susanoa'],56,2,3,10,2,10,64,290,18,2,[480,500,540]),
 'cap 50 SSR':(['roxy','arcana','lumina'],56,2,3,10,2,10,64,290,18,2,[480,500,540]),
 'cap 60 tope':(['rider','garra','lana'],65,5,4,10,3,10,75,310,31,5,[600]),
}
# estrellas y nivel de habilidades de cada caso (la columna copias ya no manda)
ES={k:({'20':(3,4),'30':(3,5),'40':(4,6),'50':(4,7),'60':(5,8)}[k[4:6]] if 'tope' not in k else (6,10)) for k in PF}
JS=medir.JS.replace("async ([tm,l,c,er,el,rl,lab,mode,st,maxr])=>{","async ([tm,l,c,er,el,rl,lab,mode,st,maxr,X])=>{").replace("W.build();","""{const A=E('ROSTER').filter(r=>E('ART')[r.id]).map(r=>r.id);for(const id of A)if(!s.own[id]&&Object.keys(s.own).length<X[0])s.own[id]={l:1,c:0,p:0};
 s.tower=X[1];s.hc=X[2];s.tits=st>=200?['graduada','guardiana'].concat(st>=400?['leyenda']:[]):[];s.st.kills=6000;s.st.bosses=st;s.tomo={};if(X[3])for(const id of tm)if(E('TMD')[id])s.tomo[id]={l:X[3],e:1,n:0}}for(const id of tm){const o=s.own[id];o.e=Math.min(E('esTop')(id),X[4]);o.h=[X[5],X[5],X[5]].map(v=>Math.min(v,E('haTop')(id)));o.c=E('esC')(id)}W.build();""",1).replace("s.st.kills=l>=20?2000:0;s.st.bosses=l>=20?20:0;","").replace("pw:E('teamDps()')","pw:E('teamDps()'),ti:E(\"tBon('atk')\"),co:E('colBonus()')")
if __name__=='__main__':
    url=medir.sirve();sol=sys.argv[1] if len(sys.argv)>1 else '';H=json.loads(sys.argv[2]) if len(sys.argv)>2 else None
    with sync_playwright() as p:
        ex='/usr/bin/google-chrome';b=p.chromium.launch(args=['--no-sandbox'],**({'executable_path':ex} if os.path.exists(ex) else {}));pg=b.new_page(viewport={'width':390,'height':844})
        for k,a in PF.items():
            if sol and not any(q in k for q in sol.split(',')):continue
            o=[]
            for st in a[11]:
                w=[]
                for _ in range(2):
                    pg.goto(url);pg.wait_for_timeout(250);H and pg.evaluate("h=>{const E=__t.ev('ENE').aj;for(const k in h)E[k]=h[k]}",H);w.append(pg.evaluate(JS,[a[0],a[1],a[2],a[3],a[4],a[5],[a[6],a[6],a[6]],'st',st,12,[a[7],a[8],a[9],a[10],*ES[k]]]))
                if 'err' in w[0]:o.append(f"{st} ERR {w[0]}");continue
                g=sum(x['win'] for x in w);o.append(f"{st} {['no','a veces','SI'][g]} (rondas {'/'.join(str(min(12,x['r'])) for x in w)}, vida {max(x['mn'] for x in w)})")
            print(k,f"| Colección +{w[0].get('co',0):.0%} títulos +{w[0].get('ti',0):.0%} |",' · '.join(o),flush=True)
        b.close()
