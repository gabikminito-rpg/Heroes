"""mete a las 72 en index.html. Parte siempre del index.html de origin/main (o el que se le diga), asi se puede repetir.
   python3 integra.py [archivo de entrada]"""
import json,sys,subprocess,re,os
D='/home/claude/heroes/titanes_kit/todas/'; R='/home/claude/heroes/'
sys.path.insert(0,D); os.chdir(D); import mov
s=open(sys.argv[1]).read() if len(sys.argv)>1 else subprocess.run(['git','-C',R,'show','origin/main:index.html'],capture_output=True,text=True,check=True).stdout
A='/* ===== TITANES72'; Z='/* fin titanes72 */\n'
if A in s: s=s[:s.index(A)]+s[s.index(Z)+len(Z):]
def e(a,b,n=1,op=0):
    global s
    if b in s and a not in s: return
    if op and a not in s: print('no estaba:',a[:60]); return
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
e("const ttU=k=>{const i=TTK.indexOf(k);return i<3?","const ttU=k=>{const i=TTK.indexOf(k);return UNL['tt_'+k]?'tt_'+k:i<3?")
e("const ttHp=(lv,k)=>{const m=","const ttHp=(lv,k)=>{if(TTK.indexOf(k)>8)return t7Hp(lv,k);const m=")
e("brigid:[23,53]}[e.tk];e.ii=e.ii||0;","brigid:[23,53]}[e.tk]||t7Ini(e.tk);e.ii=e.ii||0;")
e("if(e.dz&&st==='idle'&&e.tk==='rider')return['ko',M.ko.n-1];","if(e.dz&&st==='idle'&&e.tk==='rider')return['ko',M.ko.n-1];if(e.dz&&st==='idle'&&T72[e.tk])return['ko',Math.min(24,M.ko.n-1)];")
e("  if(st&&hhAlive(id)){const o=EVS[id]||(EVS[id]={});o[st]=Math.max(o[st]||0,sn);","  if(st&&hhAlive(id)&&HB[id]&&HB[id].inm){hbLab(id,'¡INMUNE!',0,'inm');return}\n  if(st&&hhAlive(id)){const o=EVS[id]||(EVS[id]={});o[st]=Math.max(o[st]||0,sn);")
e("txt:{bld:'¡SANGRADO!',slow:'¡LENTA!',slp:'¡SE DURMIÓ!'}[st],c:{bld:'#ff3a4a',slow:'#8fe0ff',slp:'#9fd0ff'}[st]","txt:{bld:'¡SANGRADO!',slow:'¡LENTA!',slp:'¡SE DURMIÓ!',brn:'¡QUEMADA!',vul:'¡VULNERABLE!',stun:'¡ATURDIDA!'}[st],c:{bld:'#ff3a4a',slow:'#8fe0ff',slp:'#9fd0ff',brn:'#ff8a3d',vul:'#ff5a6e',stun:'#ffe27a'}[st]")
e("if(k==='lana')ttOvs(q,'idle',x,y,g,t);ttBack(q","if(k==='lana')ttOvs(q,'idle',x,y,g,t);if(T72[k])t7Emb(k,g,x,y,'idle',0,t);ttBack(q")
e("if(!im.complete||!im.naturalWidth)return;const b=nujBox(kk,im,m)","if(!im.complete||!im.naturalWidth)return;if(D.em&&t7Uj(g,im,m,D,w,h,d,t))return;const b=nujBox(kk,im,m)")
e("¡Despertaron los últimos 3 titanes: Brisa, Aurora y Bridget!","¡Despertaron 3 titanes más: Brisa, Aurora y Bridget!")
e("NUR.al,NUR.tt,NUR.ev","NUR.al,NUR.tt,NUR.ttv,NUR.ttf,NUR.ev",1,1)
e("function ttDsc(x,y,r,c){const B=2;ctx.fillStyle=c;for(let j=-r;j<r;j+=B){","function ttDsc(x,y,r,c){const B=2;ctx.fillStyle=c;ctx.beginPath();for(let j=-r;j<r;j+=B){")
e("if(w>0)ctx.fillRect(Math.round((x-w)/B)*B,Math.round((y+j)/B)*B,w*2,B)}}","if(w>0)ctx.rect(Math.round((x-w)/B)*B,Math.round((y+j)/B)*B,w*2,B+.6)}ctx.fill()}")
T={k:None for k in mov.E}
an=json.load(open('an.json')); us={'in','idle','idle2','furia','ko'}|{x for v in an.values() for x in v}
for k in list(T):
    if k not in us: T.pop(k); continue
    U,S,X,Y=mov.sec(k); q=dict(n=mov.E[k]['n'],h=mov.E[k]['h'])
    if S!=list(range(len(S))) or any(X) or any(Y): q.update(s=S); (q.update(x=X) if any(X) else 0); (q.update(y=Y) if any(Y) else 0)
    T[k]=q
J=lambda v:json.dumps(v,separators=(',',':'),ensure_ascii=False)
meta=json.load(open('meta.json')); assert len(meta)==72
B=A+""": las heroinas que faltaban. Dibujos, movimientos y arenas: titanes_kit/todas (README). Este bloque lo arma integra.py ===== */
/* movimientos: n cuadros a 15 por segundo, h = cuadros en que pega, s = cuadro de la hoja, x/y = cuánto se mueve */
const TTS="""+J(T)+";\n/* hojas: [ancho, alto, eje x, piso]; em = emblema de atrás */\nconst TTX="+J(meta)+";\nconst TT7P="+J(json.load(open('pry.json')))+",TT7G="+J(json.load(open('gra.json')))+",TT7B="+J(json.load(open('bx.json')))+";\n"
B+=open('tt72_datos.js').read().rstrip()+"\n"
B+="Object.assign(TTML,"+J(json.load(open('mult.json')))+");\n"
m=open('tt72_motor.js').read(); i=m.index('/* ---- registro:'); B+=m[:i].rstrip()+"\n"
l=open('tt72_lista.js').read(); j=l.index('/* lo que se abre en cada'); k=l.index('/* ---- la pantalla con todas')
B+=l[:j]+m[i:].rstrip()+"\n"+l[j:].rstrip()+"\n"
B+=open('tt72_tomos.js').read().rstrip()+"\n"+Z
p=s.rindex('</script>'); p=s.rindex('}',0,p); s=s[:p]+B+s[p:]   # todo el juego vive en un solo bloque { }: va justo antes de cerrarlo
open(R+'index.html','w').write(s); print('bloque',len(B)//1024,'KB; index',len(s)//1024,'KB')
