"""mete las colecciones 'fruta' y 'monstruo' al juego: copia sal_l/ y sal_fx/ a a/ y escribe sus bloques en index.html (se puede repetir)
Claude (monstruo) va en su propio bloque 'm4': trae laminas extra (e, g, v, b) y sus balas con hueso (claude_lam.py)"""
import json,os,re,shutil,glob,sys
AQ=os.path.dirname(os.path.abspath(__file__))+'/';G=AQ+'../';R=os.path.abspath(AQ+'../../..')+'/';sys.path.insert(0,AQ);import textos as TT;OR=TT.OR
P=R+'index.html';t=open(P,encoding='utf8').read();J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
TC=' Se carga con cada turno y se usa con su botón.'
def bloque(n,cuerpo,ancla,antes=0):
    global t
    a,b=f'/* gorritos {n} */\n',f'/* fin gorritos {n} */\n';z=a+cuerpo.rstrip('\n')+'\n'+b
    if a in t:t=t[:t.index(a)]+z+t[t.index(b)+len(b):]
    else:
        assert t.count(ancla)==1,(t.count(ancla),ancla);t=t.replace(ancla,z+ancla if antes else ancla+z)
BURB="for(let i=0;i<13;i++){const v=6+vRnd(i)*8,y=H-(vRnd(i+20)*H+t*v)%(H+10)+4,x=vRnd(i+50)*W+Math.sin(t*1.3+i*2)*5,r=1+i%3;vRing(g,x,y,r,i%3?ac:'#fff');vR(g,x-1,y-r,1,1,'#fff')}"
FUEGO="for(let i=0;i<9;i++){const v=5+vRnd(i)*7,y=H-(vRnd(i+20)*H+t*v)%(H+12)+5,x=vRnd(i+50)*W+Math.sin(t*1.1+i*2)*7,r=1+i%2,f=Math.floor(t*5+i)%2;vR(g,x-r,y-r,r*2+1,r*2+1,ac);vR(g,x-r+f,y-r-2,r*2-1,2,ac);vR(g,x,y,1,1,'#fff')}for(let i=0;i<5;i++){const x=(vRnd(i+70)*W+t*(9+i*3))%(W+16)-8,y=10+vRnd(i+80)*H*.4+Math.sin(t*2+i)*4,u=Math.floor(t*7+i)%2;vR(g,x-1,y,3,2,'#1a1220');vR(g,x-4,y-(u?2:0),3,1,'#1a1220');vR(g,x+2,y-(u?2:0),3,1,'#1a1220')}"
COLS=[('fruta','FR','orden.json','','Frutas y postres','fr',['hiedra','patina'],{'disco':12},BURB),('monstruo','MO','orden_m.json','m','Monstruitos','mo',['claude','dakota','aramis','hoplita'],{'estoque':13,'flecha':12},FUEGO)]
for SK,DIC,ORD,PR,NOM,VA,YA,FPS,AN in COLS:
    FR=getattr(TT,DIC);O=json.load(open(G+'datos/'+ORD));IDS=[i for r in('SR','SSR','UR','LR','LIM') for i in O.get(r,[])];TOD=IDS;IDS=[i for i in IDS if i!='claude'];E={};V=[]
    for h in IDS:
        n,tt,ac,nm,ds,_,_=FR[h];m={k:json.load(open(f'{G}sal/{h}_{k}.json')) for k in 'IASU'};I,A=m['I'],m['A'];assert (I['w'],I['h'],I['ax'],I['ay'])==(A['w'],A['h'],A['ax'],A['ay']) and I['c']==I['n']
        e={'n':n,'nm':nm,'ds':ds[:2]+[ds[2]+TC],'px':1,'ff':1,'P':f'a/go_{h}_p.webp','fw':A['w'],'fh':A['h'],'ax':A['ax'],'ay':A['ay'],'cA':A['c'],'pj':f'px_{h}_{SK}_a'}
        for k,p in(('S','s'),('U','u')):q=m[k];e.update({p+'fw':q['w'],p+'fh':q['h'],p+'ax':q['ax'],p+'ay':q['ay'],'c'+k:q['c']})
        for k in 'IASU':e[k]='a/'+m[k]['f'];shutil.copy(G+'sal_l/'+m[k]['f'],R+'a/')
        E[h]=e
        for z in 'asu':
            f=f'px_{h}_{SK}_{z}';shutil.copy(f'{G}sal_fx/{f}.webp',R+'a/')
            if z!='a':w,hh,ax,ay,fn,c=json.load(open(f'{G}sal_fx/{f}.json'));V.append([f,w,hh,ax,ay,fn,c])
    bloque(PR+'1',"/* coleccion "+NOM+" (skins_kit/gorritos) */\nfor(const[k,v]of Object.entries("+J(E).replace('},"','},\n"')+"))(SKINA[k]=SKINA[k]||{})."+SK+"=v;","(SKINA[k]=SKINA[k]||{}).animal=v;\n")
    bloque(PR+'2',f"for(const q of {J(V)})V(...q);\nfor(const id of {J(IDS)}){{const k='px_'+id+'_{SK}_a';SLX[k]={{src:'a/'+k+'.webp',cw:264,ch:176,ax:190,fn:16,en:10,cols:9,ar:1}};Object.defineProperty(SLX[k],'im',{{get:()=>limg('a/'+k+'.webp')}});SZ[k]=1;VX['px_'+id+'_{SK}_u'].pie=1}}","for(const h of['astra','ovillo','brigid'])VX[`px_${h}_navi_u`].pie=1;\n",1)
    TX={h:[FR[h][0],FR[h][1],FR[h][2],FR[h][5],FR[h][6]] for h in IDS}
    bloque(PR+'3',f"""{{const TX={J(TX)},OR={J(OR)};
 for(const id in TX){{const[n,tt,ac]=TX[id];if(!VSI[id])VSI[id]={{'':{{n:'Original',tt:OR[id]||'',ac:RD[id].c,im:'a/fh_'+id+'.webp',oy:0}}}};VSI[id].{SK}={{n,tt,ac,im:'a/fh_'+id+'_{SK}.webp',oy:0,an:'{VA}_'+id}};
  FHP[id+'_{SK}']=[['aro',8,ac+',#fff'],['des',6,'#fff,'+ac]];
  VAN['{VA}_'+id]=(g,W,H,t)=>{{{AN}}}}}
 LRCS(Object.keys(TX).filter(id=>LR_C[id]&&!{J(YA)}.includes(id)));
 const enElla=(v,f)=>{{const q=v.fx.length;f();for(const z of v.fx.slice(q)){{const d=z.d;z.d=(g,e)=>{{g.save();g.translate(v.hx-v.dx,0);d(g,e);g.restore()}}}}}},yy=(v,z)=>{{const m=VX['px_'+v.id+'_'+(v.k?v.k+'_':'')+z];return m&&m.ch-m.ay>34?-62:4}};
 for(const id in TX){{const H=TX[id],o=VSP[id],q={{a(v){{vsPj(v,SLX[v.k?SKINA[id][v.k].pj:PFX[id]],v.a.fireT)}},
  s(v){{const t=v.a.skFireT||.6,f=()=>vsPx(v,'px_'+id+'_s',t,yy(v,'s'),1.5,{J(FPS)}[id]||20);if(H[3]){{f();vsH(v,H[3].map(x=>x+t))}}else enElla(v,f)}},
  u(v){{const t=(v.a.uFireT||v.a.fireT||.6)*.8+.05,f=()=>vsPx(v,'px_'+id+'_u',t,yy(v,'u'),1.5,20,!H[4]);if(H[4]){{f();vsH(v,H[4].map(x=>x+t))}}else enElla(v,f)}}}};
  VSP[id]=o?{{a(v){{(v.k==='{SK}'?q:o).a(v)}},s(v){{(v.k==='{SK}'?q:o).s(v)}},u(v){{(v.k==='{SK}'?q:o).u(v)}}}}:q}}}}""","/* --- estado --- */\nlet VSW=null;",1)
    print(SK,len(TOD),'heroinas')
# ---- Claude
n,tt,ac=TT.MO['claude'][:3];m={k:json.load(open(f'{G}sal/claude_{k}.json')) for k in 'IASUegvb'};I,A=m['I'],m['A'];X0=json.load(open(G+'datos/art.json'))['claude']['x']
e={'n':n,'ff':1,'P':'a/go_claude_p.webp','fw':A['w'],'fh':A['h'],'ax':A['ax'],'ay':A['ay'],'cA':A['c']}
for k,p in(('S','s'),('U','u')):q=m[k];e.update({p+'fw':q['w'],p+'fh':q['h'],p+'ax':q['ax'],p+'ay':q['ay'],'c'+k:q['c']})
for k in 'IASU':e[k]='a/'+m[k]['f']
e['x']={k:dict({z:v for z,v in X0[k].items() if z in('cu','mv','f','rt')},src='a/'+m[k]['f'],fw=m[k]['w'],fh=m[k]['h'],ax=m[k]['ax'],ay=m[k]['ay'],n=m[k]['n'],c=m[k]['c']) for k in 'egvb'}
for k in m:shutil.copy(G+'sal_l/'+m[k]['f'],R+'a/')
L=json.load(open(G+'datos/claude_m.json'))
bloque('m4',f"""SKINA.claude.monstruo={J(e)};Object.assign(CLV,{J(L)});for(const k in {J(L)}){{const[src,cw,ch,fn,cols]=CLV[k],A=CLN[k.slice(1)];VX['px_claude_'+k]={{src,cw,ch,ax:A[0],ay:A[1],fn,cols}}}}
VSI.claude.monstruo={{n:{J(n)},tt:{J(tt)},ac:{J(ac)},im:'a/fh_claude_monstruo.webp',oy:0,an:'mo_claude'}};FHP.claude_monstruo=[['aro',8,'{ac},#fff'],['des',6,'#fff,{ac}']];VAN.mo_claude=(g,W,H,t)=>{{const ac='{ac}';{FUEGO}}};
if((s.skn||{{}}).claude==='monstruo')skinApply('claude');""","const CLD={b:[],sel:[],rec:0,run:null,k:''};",1)
def una(a,b):   # cambios sueltos de una sola vez
    global t
    if b in t:return
    assert t.count(a)==1,(t.count(a),a[:90]);t=t.replace(a,b)
una("clK=k=>clNavi()&&CLV['N'+k]?'N'+k:k;","clK=k=>{const z=clNavi()?'N':(s.skn||{}).claude==='monstruo'?'M':'';return z&&CLV[z+k]?z+k:k};")
una("if(s.skn&&s.skn.claude&&(!SKINA.claude[s.skn.claude]||!clNv()))delete","if(s.skn&&s.skn.claude&&s.skn.claude!=='monstruo'&&(!SKINA.claude[s.skn.claude]||!clNv()))delete")
if "const z=v.k?'N':''" in t:
    assert t.count("const z=v.k?'N':''")==3;t=t.replace("const z=v.k?'N':''","const z=v.k==='navi'?'N':v.k?'M':''")
una("Las de animalitos y las de frutas y postres se cosen con telas en la Sastrería","Las de animalitos, frutas y postres y monstruitos se cosen con telas en la Sastrería")
open(P,'w',encoding='utf8').write(t)
