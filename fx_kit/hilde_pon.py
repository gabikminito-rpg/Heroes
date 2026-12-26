"""mete hilde.js en index.html, copia sus laminas con huella y registra a Hilde.  python3 hilde_pon.py (se puede correr las veces que sea)"""
import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import hashlib,glob
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def pon(base,b):
    n=f'a/{base}_{hashlib.sha1(b).hexdigest()[:6]}.webp'
    for v in glob.glob(R+f'a/{base}_*.webp'):
        if R+n!=v and re.fullmatch(re.escape(base)+r'_[0-9a-f]{6}\.webp',os.path.basename(v)):os.remove(v)
    open(R+n,'wb').write(b);return n
J=json.load(open(R+'fx_kit/hilde.json'))
for k in 'scug':
    f=R+f'fx_kit/game/hx_{k}.webp'
    if os.path.exists(f):J['x'+k]=pon('hx_'+k,open(f,'rb').read())
if os.path.exists(R+'a/n_hilde_p.webp'):J['P']=pon('n_hilde_p',open(R+'a/n_hilde_p.webp','rb').read());os.remove(R+'a/n_hilde_p.webp')
json.dump(J,open(R+'fx_kit/hilde.json','w'))
c=open(R+'fx_kit/hilde.js',encoding='utf8').read();c=re.sub(r'/\*hojas\*/.*?/\*fin\*/',lambda m:'/*hojas*/'+json.dumps({k:v for k,v in J.items() if k!='P'},separators=(',',':'))+'/*fin*/',c,flags=re.S);open(R+'fx_kit/hilde.js','w',encoding='utf8').write(c)
h=open(R+'index.html',encoding='utf8').read()
def cam(a,b,n=1):
    global h
    if b in h:return
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
I,A,S,U,hf=(J[k] for k in('I','A','S','U','hf'))
art=dict(bxI=1,fw=A['fw'],fh=A['fh'],ax=A['ax'],ay=A['ay'],ni=I['n'],na=A['n'],cA=A['c'],cI=I['c'],fpsI=12,fpsA=24,fireT=1.575,dur=3.0,mx=40.0,my=-70.0,I=I['src'],A=A['src'],P=J['P'],S=S['src'],ns=S['n'],sfw=S['fw'],sfh=S['fh'],sax=S['ax'],say=S['ay'],fpsS=24,cS=S['c'],skDur=3.72,U=U['src'],nu=U['n'],ufw=U['fw'],ufh=U['fh'],uax=U['ax'],uay=U['ay'],fpsU=24,cU=U['c'],uDur=3.68,skFireT=1.03,uFireT=.99,mel=1,mT0=.7,mT1=.6)
# el motor usa la misma caja para el reposo y el basico: el reposo se guarda en la caja del basico
im=Image.open(R+I['src']).convert('RGBA');o=Image.new('RGBA',(A['fw']*I['n'],A['fh']));dx,dy=round(A['ax']-I['ax']),round(A['ay']-I['ay'])
for i in range(I['n']):o.paste(im.crop((i*I['fw'],0,(i+1)*I['fw'],I['fh'])),(i*A['fw']+dx,dy))
o.save('/tmp/hi/_i.webp',quality=92,method=6,alpha_quality=100,exact=False);art['I']=pon('hi_r',open('/tmp/hi/_i.webp','rb').read());art['cI']=I['n']
q=json.dumps(art,separators=(',',':'))
h=re.sub(r'"hilde":\{"bxI":1[^}]*\},','',h);i=h.index('"claude":{"bxI":1');h=h[:i]+'"hilde":'+q+','+h[i:]
cam(" {id:'claude',n:'Claude',r:'LIM'"," {id:'hilde',n:'Hilde',r:'LIM',c:'#a05cff',role:'Segadora de sombras',atk:55,rate:.65,sk:'Noche eterna',cd:12,type:'burst',pj:'slash',bd:'Se hunde en su sombra, sale frente al enemigo y lo corta 2 veces.',nw:1},\n {id:'claude',n:'Claude',r:'LIM'")
cam('const LPL={mary:1,rider:1,claude:2}','const LPL={mary:1,rider:1,claude:2,hilde:3}')
cam("rkS=(id,r)=>LPL[id]===2?","rkS=(id,r)=>LPL[id]===3?'DARK KNIGHT':LPL[id]===2?")
cam("rkT=(id,r,k)=>LPL[id]===2?","rkT=(id,r,k)=>LPL[id]===3?`<span class=\"ldk\">${k?'DARK':'DARK KNIGHT'}</span>`:LPL[id]===2?")
cam("const NSK={","const NSK={hilde:{ic:'hd_s',d:'Manos de sombra jalan a todos los enemigos y los parte con un corte giratorio. Cura 12% al equipo.',n:'Cosecha',t:'pull',m:2.9,c:3,lb:'Jala, corta y cura'},")
x,y=round(A['ax']-hf['ax']/2,2),round(A['ay']-hf['ay']/2,2);h=re.sub(r'const HFB=\{"hilde":\[[^\]]*\],','const HFB={',h);cam('const HFB={','const HFB={"hilde":'+json.dumps([x,y,hf['fw']/2,hf['fh']/2,hf['c'],hf['src']],separators=(',',':'))+',')
h=re.sub(r'HBAL=\{hilde:[\d.]+,','HBAL={',h);cam('const HBAL={','const HBAL={hilde:1.22,')
cam("LPL[id]===2?'Héroes':LPL[id]?","LPL[id]===3?'Dark Knight':LPL[id]===2?'Héroes':LPL[id]?")
cam("const alDon=id=>{const r=RD[id];return ","const alDon=id=>{const r=RD[id];return LPL[id]===3?['Es el premio por completar el Álbum Pixel.']:")
cam("function crRoll(c){const A=ROSTER.filter(r=>ART[r.id]),","function crRoll(c){const A=ROSTER.filter(r=>ART[r.id]&&LPL[r.id]!==3),")
cam("SSN.F[1].t=ROSTER.filter(r=>r.id!==SSN.h).length","SSN.F[1].t=ROSTER.filter(r=>r.id!==SSN.h&&r.id!=='hilde').length")
cam("ok:()=>ROSTER.filter(r=>ART[r.id]).every(r=>s.own[r.id])","ok:()=>ROSTER.filter(r=>ART[r.id]&&!LPL[r.id]).every(r=>s.own[r.id])")
# album: 78 heroinas; las especiales van aparte y sin contar; Hilde en la primera pagina
cam("LAY.m_col=()=>{const A=ROSTER.filter(r=>ART[r.id]),own=","LAY.m_col=()=>{const A=ROSTER.filter(r=>ART[r.id]&&!LPL[r.id]),X=ROSTER.filter(r=>ART[r.id]&&LPL[r.id]&&LPL[r.id]!==3),own=")
cam("const pg=[];let nn=0;for(const R of ['LIM','LR','UR','SSR','SR','R']){","const pg=[['HD']];let nn=0;for(const R of ['LIM','LR','UR','SSR','SR','R']){")
cam("pg.push([R,L.slice(i,i+9),Math.floor(i/9)+1,Math.ceil(L.length/9)])}\n","pg.push([R,L.slice(i,i+9),Math.floor(i/9)+1,Math.ceil(L.length/9)])}pg.push(['EX',X.map(r=>[r,'★']),1,1]);\n")
cam("[R,L,pi,pt]=pg[p],h=L.filter(x=>s.own[x[0].id]).length,C=NUAL[R];","[R,L=[],pi,pt]=pg[p],h=L.filter(x=>s.own[x[0].id]).length,C=NUAL[R]||['#ffd23f','#17110a'];")
cam('<div class="nalb"><div class="nalh" style="background:${C[0]};--t:${C[1]}"><strong>${R===\'LIM\'?\'Limited\':R}</strong>','<div class="nalb">${R===\'HD\'?`<div class="hdp">${hdPag()}</div>`:`<div class="nalh" style="background:${C[0]};--t:${C[1]}"><strong>${R===\'EX\'?\'Extras\':R===\'LIM\'?\'Limited\':R}</strong>')
cam("${h===L.length?'¡Página completa!':`Llevas ${h} de ${L.length}<br>en esta página`}","${R==='EX'?'De eventos.<br>No cuentan para los 78':h===L.length?'¡Página completa!':`Llevas ${h} de ${L.length}<br>en esta página`}")
cam("<span><b>${r.n}</b><em>${n}</em></span></button>`).join('')}</div></div>\n  <div class=\"nalf\">${`<button class=\"nb c\" data-nu=\"alb\"","<span><b>${r.n}</b><em>${n}</em></span></button>`).join('')}</div>`}</div>\n  <div class=\"nalf\">${`<button class=\"nb c\" data-nu=\"alb\"")
# recuadro de la Ultimate y conteos
cam("const t=C.t,d=C.d,c=CUTC[r.r]||r.c;","const t=C.t,d=C.d,dk=LPL[C.id]===3,rn=dk?'DARK KNIGHT':r.r,c=dk?r.c:CUTC[r.r]||r.c;")
cam("const rw=ctx.measureText(r.r).width+12;","const rw=ctx.measureText(rn).width+12;");cam("ctx.fillText(r.r,tx+nw+14,cy-7)","ctx.fillText(rn,tx+nw+14,cy-7)")
cam("${Object.keys(s.own).filter(q=>RD[q]).length} de ${ROSTER.length} ›","${hdN()} de ${hdA().length} ›")
cam("v:()=>Object.keys(s.own).filter(q=>RD[q]&&q!==SSN.h).length","v:()=>Object.keys(s.own).filter(q=>RD[q]&&q!==SSN.h&&q!=='hilde').length")
# mini de la Cruzada
cam("aramis sakura - pixie","aramis sakura hilde pixie");cam("14,14,13,9,9,13,14,14,11,9,8,12,3","14,14,13,9,9,10,14,14,11,9,8,12,3")
h=h.replace("a/mini_l.webp","a/mini_l2.webp").replace("a/mini_o.webp","a/mini_o2.webp").replace("'a/mini_'+(o?'o':'l')+'.webp'","'a/mini_'+(o?'o2':'l2')+'.webp'").replace("['mini_l','mini_o']","['mini_l2','mini_o2']")
from hilde_mini import hojas
for v,m in hojas():m.save(R+f'a/mini_{v}2.webp',lossless=True,method=6)
# el enlace secreto del dueno tambien la da
cam("skinApply('claude');buildSkills();save();\n let n=0;const F=()=>{if(bootOn&&n++<60)return setTimeout(F,500);toast('Listo: ya tienes a Claude y su skin navideña')}","skinApply('claude');if(!s.own.hilde)s.own.hilde={l:1,c:0,p:0};buildSkills();save();\n let n=0;const F=()=>{if(bootOn&&n++<60)return setTimeout(F,500);toast('Listo: ya tienes a Claude y a Hilde')}")
a,z='/* ===== HILDE, Dark Knight','/* fin hilde.js */'
if a in h:h=h[:h.index(a)]+h[h.index(z)+len(z)+1:]
i=h.index('/* fin temporada.js */')+len('/* fin temporada.js */\n');h=h[:i]+c.rstrip()+'\n'+z+'\n'+h[i:]
open(R+'index.html','w',encoding='utf8').write(h);print('listo')
