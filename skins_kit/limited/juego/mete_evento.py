P='/home/claude/heroes/index.html';t=open(P,encoding='utf8').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
A='/* ===== Navidad Mochi:';Z='/* fin Navidad Mochi */\n';J=open('/tmp/x/ev.js',encoding='utf8').read()+Z;C=open('/tmp/x/ev.css',encoding='utf8').read()
CA='/* navidad mochi */\n';CZ='/* fin navidad mochi css */\n'
if A in t:
    i=t.index(A);k=t.index(Z,i)+len(Z);t=t[:i]+J+t[k:];i=t.index(CA);k=t.index(CZ,i)+len(CZ);t=t[:i]+CA+C+CZ+t[k:]
else:
    i=t.index("if(s.adm)admGrant();buildSkills();togs();setTab('sq');offline()");t=t[:i]+J+t[i:]
    i=t.index('.evbw{padding:2px 0 8px}');t=t[:i]+CA+C+CZ+t[i:]
    # candado: lk = piso de Hardcore, ev = evento de Navidad
    rep("const skLk=(id,k)=>!!(k&&SKINA[id][k].lk&&(s.hc||1)<=SKINA[id][k].lk);","const skEv=(id,k)=>!!(k&&SKINA[id][k].ev&&!xmHas(id)),skLk=(id,k)=>!!(k&&SKINA[id][k].lk&&(s.hc||1)<=SKINA[id][k].lk)||skEv(id,k);")
    rep("b.classList.toggle('eq',b.dataset.k===on)});","b.classList.toggle('eq',b.dataset.k===on);b.classList.toggle('lkd',skLk(v.id,b.dataset.k))});")
    rep("g.disabled=!own||eq||lk;g.textContent=lk?`Se gana","const ev=skEv(v.id,v.nk),eo=ev&&xmOpen();g.disabled=ev?!eo:!own||eq||lk;g.textContent=ev?(eo?'Ganarla en Navidad Mochi':xmOn()?unlMsg('m_xm'):'Vuelve el 20 de diciembre'):lk?`Se gana")
    rep("function vsWear(){const v=VSW,id=v.id;","function vsWear(){const v=VSW,id=v.id;if(skEv(id,v.nk)){if(!xmOpen())return;VSW=null;mbox.style.removeProperty('--ac');modal.classList.remove('show');if(mode!=='farm'||fighting)return toast('Termina la pelea y entra a Eventos');xmGo(id);return}")
    # Eventos
    rep("const EVT=[['m_evb'","const EVT=[['m_xm','xm','Navidad'],['m_evb'")
    rep("()=>e[0]==='m_guide'?nvDot():","()=>e[0]==='m_xm'?xmDot():e[0]==='m_guide'?nvDot():")
    rep("e[0]==='m_guide'?()=>nvPct()<100||tab==='m_guide':null","e[0]==='m_xm'?()=>xmOn():e[0]==='m_guide'?()=>nvPct()<100||tab==='m_guide':null")
    rep("tab==='m_pass'||tab==='m_evb')","tab==='m_pass'||tab==='m_evb'||tab==='m_xm')")
    rep("setTab(b.dataset.go==='m_cal'&&nvPct()<100?'m_guide':b.dataset.go)","setTab(b.dataset.go==='m_cal'?s.tut.d&&xmOpen()?'m_xm':nvPct()<100?'m_guide':'m_cal':b.dataset.go)")
    rep("!!(nvDot()||calCan()","!!(xmDot()||nvDot()||calCan()")
    rep("ev:{m_guide:'Novato:","ev:{m_xm:'Navidad: junta esferas y gana las 7 skins de Navidad.',m_guide:'Novato:")
    # al apagar el modo administrador se quitan las que no se ganaron
    rep("else{s.gems=0;for(const id of Object.keys(s.own))","else{s.gems=0;for(const h of XMS)if(s.skn&&s.skn[h]==='navi'&&!xmGot(h)){delete s.skn[h];skinApply(h)}for(const id of Object.keys(s.own))")
open(P,'w',encoding='utf8').write(t);print('ok')
