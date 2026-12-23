"""mete_skin.py: agrega una skin nueva a index.html a partir de un dict (ver llamadas)"""
import json
P='/home/claude/heroes/index.html'
def mete(id,sk,A,vx='',orig=None,vsi=None,vbg='',van='',vsp='',fhp=None,proy=True,extra=()):
    s=open(P,encoding='utf8').read()
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
    assert f'px_{id}_{sk}_' not in s,'ya esta'
    if vx:rep("V('px_brisa_cielo_u',",vx+"V('px_brisa_cielo_u',")
    if proy:rep("'lana_luna','brisa_cielo'",f"'lana_luna','{id}_{sk}','brisa_cielo'")
    rep(' brisa:{cielo:{"n":',f' {id}:{{{sk}:'+json.dumps(A,ensure_ascii=False)+'},\n brisa:{cielo:{"n":')
    rep(" brisa:{'':{n:'Original'",f" {id}:{{'':{orig},\n  {sk}:{vsi}}},\n brisa:{{'':{{n:'Original'")
    rep(" cielo:{f(g,W,H){vGrad(",vbg+" cielo:{f(g,W,H){vGrad(");rep("VAN.plumas=",van+"VAN.plumas=");rep("VSP.brisa={",vsp+"VSP.brisa={")
    for a,b in extra:rep(a,b)
    open(P,'w',encoding='utf8').write(s)
    for p in(P,'/home/claude/heroes/fichas_kit/mov.js'):
        t=open(p,encoding='utf8').read();k=t.index(" brisa_cielo:[[");open(p,'w',encoding='utf8').write(t[:k]+fhp+t[k:])
