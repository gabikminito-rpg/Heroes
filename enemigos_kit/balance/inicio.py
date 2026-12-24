"""Un jugador nuevo juega sus primeros días: dice cuántas rondas y segundos tarda cada etapa.
Uso, desde la raíz del repo:  python3 enemigos_kit/balance/inicio.py días peleas_por_día"""
import sys,os,jugador as J
B=J.BOT.replace("const b=E('BST'),o=","B.lg=B.lg||[];if(md==='boss'&&!s.dfz&&!E('DFV'))B.lg.push([B.s0,E('TB.rnd'),Math.round(n/25),E('mode')==='farm'&&s.stage>B.s0?1:0]);const b=E('BST'),o=").replace("start();E('hold=null')","B.s0=s.stage;start();E('hold=null')").replace("return Object.assign(o,{st:","const LG=B.lg;B.lg=[];return Object.assign(o,{lg:LG,pw:E('pwr()'),st:")
J.BOT=B
R=J.play(None,int(sys.argv[1]),int(sys.argv[2]),[8,6],tag='nuevo',every=1)
for d,r in enumerate(R,1):
    if 'lg' in r:print('día',d,' '.join(f"{(a-1)//10+1}-{(a-1)%10+1}:{b}r/{c}s{'' if g else ' X'}" for a,b,c,g in r['lg']))
