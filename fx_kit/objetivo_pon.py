"""mete objetivo.js en index.html, despues de enfurecido.js.  python3 fx_kit/objetivo_pon.py"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
h=open(R+'index.html',encoding='utf8').read();t=open(R+'fx_kit/objetivo.js',encoding='utf8').read().strip()
a,b='/* ===== OBJETIVO (fx_kit/objetivo.js)','/* fin objetivo.js */'
def pon(x,y,n=1):
    global h
    assert h.count(x)==n,(h.count(x),x);h=h.replace(x,y)
if a in h:h=h[:h.index(a)]+t+h[h.index(b)+len(b):]
else:
    pon('/* fin enfurecido.js */','/* fin enfurecido.js */\n'+t)
    pon("const nearest=()=>{if(CRB){const t=crTgt();if(t)return t}if(HC){const t=hcTgt();if(t)return t}","const nearest=()=>{if(CRB){const t=crTgt();if(t)return t}if(HC){const t=hcTgt();if(t)return t}{const t=objTgt();if(t)return t}")
    pon("const lNear=()=>{if(CRB){const t=crTgt();if(t)return t}if(HC){const t=hcTgt();if(t)return t}","const lNear=()=>{if(CRB){const t=crTgt();if(t)return t}if(HC){const t=hcTgt();if(t)return t}{const t=objTgt();if(t)return t}")
    pon("S.rt=L.length?L.reduce(","S.rt=L.length?mkTgt()||L.reduce(")
    pon("t=sp&&sp.e||a.reduce((m,e)=>e.hp>m.hp?e:m,a[0]),mz=muz(i);","t=mkTgt()||sp&&sp.e||a.reduce((m,e)=>e.hp>m.hp?e:m,a[0]),mz=muz(i);")
    pon("const one=o.one?CRB&&crTgt()||al.reduce(","const one=o.one?mkTgt()||al.reduce(")
    pon("S.tg:q.full&&tbFoes().find(e=>e.hp>=e.max*.99)||CRB&&crTgt()||tbFoes().reduce(","S.tg:mkTgt()||q.full&&tbFoes().find(e=>e.hp>=e.max*.99)||tbFoes().reduce(")
    pon("strong=()=>mt&&!mt.dead?mt:CRB&&crTgt()?crTgt():a.reduce(","strong=()=>mt&&!mt.dead?mt:mkTgt()||a.reduce(")
    pon("if(r.type==='snipe'){const t=a.reduce(","if(r.type==='snipe'){const t=mkTgt()||a.reduce(")
    pon("efFuerte=()=>tbFoes().reduce(","efFuerte=()=>mkTgt()||tbFoes().reduce(")
    pon("twDraw();hcDraw();","twDraw();hcDraw();objDraw();")
open(R+'index.html','w',encoding='utf8').write(h)
