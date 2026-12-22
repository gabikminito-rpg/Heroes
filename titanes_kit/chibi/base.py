import sys; sys.path[:0]=['/home/claude/titan','/home/claude/rider','/home/claude/titan/chibi']
from lib2 import *
import lib2
# paletas por heroina: (luz, base, sombra, linea)
PAL=dict(
 rider=dict(pelo=('#8a5a50','#5a3c3c','#3c2a2e','#241a20'),piel=('#fff0de','#fddfc2','#efae93','#a8624e'),ropa=('#5c5f72','#363844','#23242e','#15151c'),ropa2=('#ffffff','#f6f0e8','#cfc6d2','#8a7f90'),acento=('#ff6a5e','#cc2438','#8c1428','#560a1a'),oro=('#fff0b0','#f2bd45','#b8792a','#6e4218'),metal=('#ffffff','#dfe9f2','#9db0c4','#4a5a70'),obi=('#c39c74','#957058','#6b4c3f','#3f2c28'),ojo=('#ff8f7a','#e8283e','#7d0f20','#2a0810')),
 centella=dict(pelo=('#5c5870','#35313f','#211e29','#100e15'),piel=('#ffe8c8','#fbcf9f','#e39f70','#a05a3a'),ropa=('#ff7a68','#dc2f36','#9c1a2c','#5e0f20'),ropa2=('#ffffff','#f0eef6','#bdbacb','#7e7b92'),acento=('#ff7a68','#dc2f36','#9c1a2c','#5e0f20'),oro=('#fff0b0','#f2bd45','#b8792a','#6e4218'),metal=('#e4ebf6','#98a4bd','#59637d','#2c3348'),obi=('#6c6a80','#3a3948','#25242f','#14131b'),ojo=('#fff6b0','#ffc21e','#b06a0c','#4a2606')),
 mary=dict(pelo=('#fff0b8','#f7c65c','#dc9836','#8a5418'),piel=('#fff6ea','#ffe3cc','#f6bfa0','#b87258'),ropa=('#ffffff','#f5f6fc','#c6d4ec','#7486b0'),ropa2=('#ffffff','#f5f6fc','#c6d4ec','#7486b0'),acento=('#eaffff','#7ff3ff','#2fb4d8','#13607e'),oro=('#fff2b8','#f4c351','#bd8230','#754a1c'),metal=('#ffffff','#7ff3ff','#2fb4d8','#13607e'),obi=('#fff2b8','#f4c351','#bd8230','#754a1c'),ojo=('#d8ffff','#3cc8ea','#14688c','#0a3448')))
NEG='#17121a'
class Lapiz:
    """como se pinta cada pieza segun el estilo"""
    def __init__(s,p,hero,modo): s.p,s.P,s.m,s.h=p,PAL[hero],modo,hero
    def z(s,m,rol,k=None,ol=None):
        p=s.p; L,B,S_,O=s.P[rol] if isinstance(rol,str) else rol; e=max(1,round(p._k()))
        if s.m=='juego': p.part(m,B,ol or NEG); p.put(m&~sh(m,-1,-1),S_); p.put(m&~sh(m,1,1)&~(m&~sh(m,-1,-1)),L if k=='luz' else B)
        elif s.m=='mochi':
            p.part(m,B,ol or O); q=k or 4; p.put(m&~sh(m,-2,-q),S_); p.put(m&~sh(m,2,3)&~sh(m,1,1)&ero(m,1),L)
        elif s.m=='sticker':
            o=dil(dil(m,1,True),1)&~m; p.put(o,ol or '#1c1420'); p.put(m,B); q=k or 5; p.put(m&~sh(m,-q,-q+1),S_)
        else: p.vol(m,(L,B,S_,O),k or 2,ol or NEG)
        return m
    def poly(s,P,rol,k=None,**a): return s.z(s.p.poly(P,**a),rol,k)
    def tap(s,P,w,rol,k=None): return s.z(s.p.taper(P,w),rol,k)
def norm(cx,cy,r,ry=None):
    ry=ry or r; return lambda P:[(cx+x[0]*r,cy+x[1]*ry)+tuple(x[2:]) for x in P]
# ---- pelo en coordenadas de cabeza (radio 1) ----
CAPA=dict(
 rider=[(-1.02,.30),(-1.12,-.30),(-.92,-.86),(-.36,-1.2),(.26,-1.22),(.82,-.92),(1.12,-.34),(1.12,.24),(1.2,.86,c),(.98,.62),(.92,.14),(.78,-.20,c),(.62,.02),(.46,.16,c),(.36,-.06),(.2,-.24,c),(.02,.04),(-.24,.2,c),(-.3,-.02),(-.46,-.16,c),(-.62,.06),(-.72,.3),(-.74,.92,c),(-.98,.66)],
 centella=[(-1.0,.16),(-1.1,-.34),(-.9,-.86),(-.36,-1.16),(.26,-1.18),(.82,-.9),(1.1,-.34),(1.1,.1),(1.2,.6,c),(.98,.42),(.9,.0),(.74,-.26,c),(.6,-.02,c),(.46,-.26,c),(.28,.04,c),(.12,-.26,c),(-.1,.02,c),(-.26,-.26,c),(-.44,.0,c),(-.56,-.22,c),(-.72,.06),(-.8,.5,c),(-.96,.36)],
 mary=[(-1.04,.4),(-1.14,-.26),(-.94,-.86),(-.36,-1.2),(.26,-1.22),(.84,-.92),(1.14,-.3),(1.12,.36),(1.16,.9),(.92,1.02,c),(.94,.5),(.9,.02),(.74,-.26,c),(.56,.0),(.32,.12,c),(.22,-.1),(.08,-.28,c),(-.08,.0),(-.34,.14,c),(-.4,-.08),(-.52,-.24,c),(-.7,.06),(-.8,.5),(-.72,1.0,c),(-1.04,.92)])
def estrella_ojo(p,x,y,r,col):
    for d in range(-r,r+1): p.dot(x+d,y,col); p.dot(x,y+d,col)
