"""mete la coleccion 'fruta' al juego: copia sal/ y sal_fx/ a a/ y escribe 3 bloques en index.html (se puede repetir)"""
import json,os,re,shutil,glob,sys
AQ=os.path.dirname(os.path.abspath(__file__))+'/';G=AQ+'../';R=os.path.abspath(AQ+'../../..')+'/';sys.path.insert(0,AQ);from textos import FR,OR
SK='fruta';O=json.load(open(G+'datos/orden.json'));IDS=[i for r in('SR','SSR','UR','LR') for i in O[r]]
P=R+'index.html';t=open(P,encoding='utf8').read();J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
TC=' Se carga con cada turno y se usa con su botón.'
def bloque(n,cuerpo,ancla,antes=0):
    global t
    a,b=f'/* gorritos {n} */\n',f'/* fin gorritos {n} */\n';z=a+cuerpo.rstrip('\n')+'\n'+b
    if a in t:t=t[:t.index(a)]+z+t[t.index(b)+len(b):]
    else:
        assert t.count(ancla)==1,(t.count(ancla),ancla);t=t.replace(ancla,z+ancla if antes else ancla+z)
E={};V=[]
for h in IDS:
    n,tt,ac,nm,ds,_,_=FR[h];m={k:json.load(open(f'{G}sal/{h}_{k}.json')) for k in 'IASU'};I,A=m['I'],m['A'];assert (I['w'],I['h'],I['ax'],I['ay'])==(A['w'],A['h'],A['ax'],A['ay']) and I['c']==I['n']
    e={'n':n,'nm':nm,'ds':ds[:2]+[ds[2]+TC],'px':1,'ff':1,'P':f'a/go_{h}_p.webp','fw':A['w'],'fh':A['h'],'ax':A['ax'],'ay':A['ay'],'cA':A['c'],'pj':f'px_{h}_{SK}_a'}
    for k,p in(('S','s'),('U','u')):q=m[k];e.update({p+'fw':q['w'],p+'fh':q['h'],p+'ax':q['ax'],p+'ay':q['ay'],'c'+k:q['c']})
    for k in 'IASU':e[k]='a/'+m[k]['f'];shutil.copy(G+'sal_l/'+m[k]['f'],R+'a/')
    E[h]=e
    for z in 'asu':
        f=f'px_{h}_{SK}_{z}';shutil.copy(f'{G}sal_fx/{f}.webp',R+'a/')
        if z!='a':w,hh,ax,ay,fn,c=json.load(open(f'{G}sal_fx/{f}.json'));V.append([f,w,hh,ax,ay,fn,c])
bloque('1',"/* coleccion Frutas y postres (skins_kit/gorritos) */\nfor(const[k,v]of Object.entries("+J(E).replace('},"','},\n"')+"))(SKINA[k]=SKINA[k]||{}).fruta=v;","(SKINA[k]=SKINA[k]||{}).animal=v;\n")
bloque('2',f"for(const q of {J(V)})V(...q);\nfor(const id of {J(IDS)}){{const k='px_'+id+'_fruta_a';SLX[k]={{src:'a/'+k+'.webp',cw:264,ch:176,ax:190,fn:16,en:10,cols:9,ar:1}};Object.defineProperty(SLX[k],'im',{{get:()=>limg('a/'+k+'.webp')}});SZ[k]=1;VX['px_'+id+'_fruta_u'].pie=1}}","for(const h of['astra','ovillo','brigid'])VX[`px_${h}_navi_u`].pie=1;\n",1)
TX={h:[FR[h][0],FR[h][1],FR[h][2],FR[h][5],FR[h][6]] for h in IDS}
bloque('3',f"""{{const TX={J(TX)},OR={J(OR)};
 for(const id in TX){{const[n,tt,ac]=TX[id];if(!VSI[id])VSI[id]={{'':{{n:'Original',tt:OR[id]||'',ac:RD[id].c,im:'a/fh_'+id+'.webp',oy:0}}}};VSI[id].fruta={{n,tt,ac,im:'a/fh_'+id+'_fruta.webp',oy:0,an:'fr_'+id}};
  FHP[id+'_fruta']=[['aro',8,ac+',#fff'],['des',6,'#fff,'+ac]];
  VAN['fr_'+id]=(g,W,H,t)=>{{for(let i=0;i<13;i++){{const v=6+vRnd(i)*8,y=H-(vRnd(i+20)*H+t*v)%(H+10)+4,x=vRnd(i+50)*W+Math.sin(t*1.3+i*2)*5,r=1+i%3;vRing(g,x,y,r,i%3?ac:'#fff');vR(g,x-1,y-r,1,1,'#fff')}}}}}}
 LRCS(Object.keys(TX).filter(id=>LR_C[id]&&!['hiedra','patina'].includes(id)));
 const enElla=(v,f)=>{{const q=v.fx.length;f();for(const z of v.fx.slice(q)){{const d=z.d;z.d=(g,e)=>{{g.save();g.translate(v.hx-v.dx,0);d(g,e);g.restore()}}}}}},yy=(v,z)=>{{const m=VX['px_'+v.id+'_'+(v.k?v.k+'_':'')+z];return m&&m.ch-m.ay>34?-62:4}};
 for(const id in TX){{const H=TX[id],o=VSP[id],q={{a(v){{vsPj(v,SLX[v.k?SKINA[id][v.k].pj:PFX[id]],v.a.fireT)}},
  s(v){{const t=v.a.skFireT||.6,f=()=>vsPx(v,'px_'+id+'_s',t,yy(v,'s'),1.5,id==='disco'?12:20);if(H[3]){{f();vsH(v,H[3].map(x=>x+t))}}else enElla(v,f)}},
  u(v){{const t=(v.a.uFireT||v.a.fireT||.6)*.8+.05,f=()=>vsPx(v,'px_'+id+'_u',t,yy(v,'u'),1.5,20,!H[4]);if(H[4]){{f();vsH(v,H[4].map(x=>x+t))}}else enElla(v,f)}}}};
  VSP[id]=o?{{a(v){{(v.k==='fruta'?q:o).a(v)}},s(v){{(v.k==='fruta'?q:o).s(v)}},u(v){{(v.k==='fruta'?q:o).u(v)}}}}:q}}}}""","/* --- estado --- */\nlet VSW=null;",1)
open(P,'w',encoding='utf8').write(t);print(len(IDS),'heroinas al juego')
