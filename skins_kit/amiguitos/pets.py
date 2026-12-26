"""81 amiguitos al pixel de las heroinas. bola(...) = cuerpo redondo con carita; ops = piezas (x,y,dibujo) sobre el cuerpo"""
import numpy as np,cv2
hx=lambda s:tuple(int(s[q:q+2],16) for q in(1,3,5))
PAL=dict(y='#ffd93a',Y='#d8a424',l='#fff3cc',b='#6a4a1c',r='#ee4a58',R='#a81f34',P='#ff9ab4',p='#ffd6de',g='#5fb84a',G='#2f7a3a',m='#d8f0b0',w='#ffffff',W='#c3cbe2',c='#8fd8f2',C='#2c4a80',o='#ff9a3c',O='#d8661e',K='#161a24',v='#9a78dc',V='#5a3f96',s='#8ba0bf',S='#5e7396',d='#ffcf4a',D='#3a2030',e='#f3e0b8',E='#c9a868',n='#8a5434',N='#5a3220',t='#e8b06a',T='#b87a3a',a='#a8b4c4',A='#5c6474',M='#8fe0c4',q='#3c9c8c',Q='#246a60',i='#c88af0',I='#9a5acc',z='#9be06a',Z='#54a844',f='#fff09a',k='#ff7cae',B='#4a8ce0',H='#2e60a8',u='#4af0ff')
CU=['..xxxxxxx..','.xxxxxxxxx.','xxxxxxxxxxx','xxxxxxxxxxx','xxxxxxxxxxx','xxxxxxxxxxx','.xxxxxxxxx.','..xxxxxxx..']
OX,OY=6,12
def lienzo():return np.zeros((24,25,4),np.uint8)
def put(a,x,y,s,c=None,solo=0):
    for j,r in enumerate(s.split('/')):
        for k,h in enumerate(r):
            if h=='.' :continue
            Y,X=OY+y+j,OX+x+k
            if 0<=Y<24 and 0<=X<25 and(not solo or a[Y,X,3]):
                a[Y,X]=(0,0,0,0) if h=='_' else (*hx((c or {}).get(h) or PAL[h]),255)
def fin(a):
    m=a[...,3]>0;o=(cv2.dilate(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0)&~m;a[o]=(*hx('#161a24'),255);ys=np.where(a[...,3].any(1))[0];xs=np.where(a[...,3].any(0))[0];return a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],OX+5-xs[0]   # dibujo y columna del centro
def cara(a,ch='P',boca='K',oj='K',y=4):
    if oj:put(a,3,y,f'{oj}...{oj}')
    if ch:put(a,1,y+1,f'{ch}.......{ch}')
    if boca:put(a,5,y+1,boca)
def bola(x,X,q,ops=(),atras=(),pies=None,cu=CU,**k):
    a=lienzo()
    for o in atras:put(a,*o)
    put(a,0,0,'/'.join(cu),{'x':x})
    for j,r in enumerate(cu):   # sombra a la izquierda y abajo, brillo arriba a la derecha
        p=r.find('x');put(a,p,j,'x',{'x':X})
        if j==len(cu)-1:put(a,p,j,'x'*r.count('x'),{'x':X})
    if q:put(a,8,1,'x/.x',{'x':q},1)
    if pies:put(a,2,8,f'{pies}{pies}...{pies}{pies}')
    for o in ops:put(a,*o)
    cara(a,**k);return fin(a)
def libre(s,ops=(),cx=5):
    a=lienzo();put(a,0,-2,s)
    for o in ops:put(a,*o)
    r,_=fin(a);return r,r.shape[1]//2
HO=(6,-2,'.gg/gg.');TA=(5,-2,'n/n')
L=libre
PETS=dict(
 # frutas y postres
 merengue=bola('#f7c6d9','#d995b4',None,[(0,0,'..nnnnnnn../.nynnnnncn./nnnnnnnnnnn/n.nn.n.nn.n'),(4,-3,'.w./rrr/RrR')]),
 hogaza=bola('#e8b06a','#b87a3a',None,[(0,0,'..kkkkkkk../.kfkkckkwk./kkkkkkkkkkk/kckkkkkkfkk/k..k...k..k')]),
 moka=bola('#d89a56','#a86a30','#f4c484',[(2,1,'NN'),(6,0,'NN'),(8,2,'N'),(1,3,'N'),(9,6,'N'),(4,6,'N')]),
 miel=L('....yyy..../....yyy..../.tttttttttt/TttttttttttO/OOttOtttOttt/.tKttttKtt./tPttttttPttt/TTTTTTTTTTTT/.tttttttttt./TttttttttttT'.replace('tKttttKtt.','ttKtttKttt').replace('tPttttttPttt','ttPttKttPttt'),[(1,0,'OOOOOOOOO'),(3,1,'OO'),(8,1,'O/O')]),
 zumbi=bola('#ffb52e','#e07e1e','#ffe08a',[TA,HO,(8,2,'oo/ooo/ooo')]),
 carmin=bola('#e23a3e','#a8202e','#ffb0a8',[(4,0,'R.R'),(5,-2,'n/n/n'),HO]),
 mei=bola('#f0408a','#b82468','#ff86b4',[(1,-1,'g...g...g/g...g...g'),(-1,3,'g'),(11,3,'g'),(0,2,'g'),(10,2,'g'),(5,-2,'z')],pies='g'),
 sakura=bola('#ffc6d6','#e094ae','#fff0f5',[(1,-1,'..GgggggG/GggggggggG/.Ggg..gg.')]),
 hiedra=L('....GGG..../...GgggG.../..GgmmmgG../..GmnnnmG../.GmmntnmmG./.GmmnnnmmG./GmmmmmmmmmG/GmmKmmmKmmG/GmPmmKmmPmG/.GmmmmmmmG./..GGGGGGG..'),
 flora=bola('#ee4358','#b52644','#ff9aa4',[(1,2,'f...f...f'),(3,0,'f...f'),(3,6,'f.f.f'),(1,-1,'...ggg/.ggggggg/g.gg.gg.g'),(5,-3,'G/G')],cu=CU[:6]+['..xxxxxxx..','....xxx....']),
 girasol=bola('#ffb088','#e0805a','#ffe0cc',[(5,0,'O/O/O'),TA,HO]),
 ola=bola('#f6bf38','#cf8a22',None,[(2,0,'Y.Y.Y.Y'),(1,1,'Y.Y.Y.Y.Y'),(0,2,'Y.Y.Y.Y.Y.Y'),(1,3,'Y.......Y'),(2,6,'Y.Y.Y.Y'),(1,-4,'....g..../.g..g..g./..g.g.g../..GgGgG../...GGG...')]),
 confeti=L('...PPPpp.../..PPPPPpc../.PPPPPPcccc/PPPPPPcccccc/PPKPPPKcccc/PkPPKPPkccc./.PPPPPcccc./..PPPcccc../.....W...../.....w...../.....W.....'.replace('PkPPKPPkccc.','PkPPKPPkcc.').replace('PPPPPPcccccc','PPPPPPccccc')),
 disco=L('....n.gg.../....nggg.../..vv.vv.vv./.VvvVvvVvv./.vvKvvvKvvv./.VPvvKvvPvv./..VvvVvvVv../...vvVvvV.../...VvvVvv.../....vvVv..../.....Vv.....'),
 tala=bola('#8a5c38','#5e3c24','#b08458',[(3,0,'N..N'),(5,1,'N'),(2,2,'N'),(8,3,'N'),(4,6,'N..N'),(1,3,'N')]),
 anzuelo=bola('#f8e04a','#d0ae26','#fff69a',[(5,-1,'Y'),(6,-2,'.gg/gg.'),(11,3,'y/y'),(-1,3,'Y/Y')]),
 paleta=L('..rrrrrrr../.rPrrrrrrr./.rPrrrrrrr./.yyyyyyyyy./.yyKyyyKyy./.yPyyKyyPy./.ccccccccc./.ccccccccc./..ccccccc../....eEe..../....eEe....'),
 curita=L('......gggg./.....ngg.../...nn.n..../..n....nn../.rrr.....n./rrrrr...rrr/rKrKr..rrrrr/rrKrr..rKrKr/RrrrR..rrKrr/.RRR...RrrrR/.........RRR'),
 mariposa=bola('#a8d078','#78a850','#cce8a0',[(2,0,'m..m..m'),(1,1,'.mm.mm.mm'),(0,2,'m..m..m..m'),(1,3,'m...m...m'),(3,6,'m.m.m'),(5,-2,'nn/n')]),
 clic=bola('#ff9a2e','#dc6e18','#ffd08a',[(3,1,'O'),(1,3,'O'),(9,3,'O'),(4,6,'O..O'),(5,-1,'G'),(6,-2,'gg/g')]),
 aguja=L('...MMMMM.../.MMMMMMwMM./MMMMMMMMwMM/MMMKMMMKMMM/MMPMMKMMPMM/.q.q.q.q.q./ppppppppppp/.q.q.q.q.q./MMMMMMMMMMM/.qqqqqqqqq.'),
 pixie=bola('#a8d84a','#9a7440',None,[(0,0,'..nnnnnnn../.nzzzzzzzn./nzKzKzKzKzn/nzzzlllzzzn/nz.lllll.zn/nz..lll..zn/.nzzzzzzzn./..nnnnnnn..'),(2,4,'z.....z/zz...zz')]),
 patina=L('.....rr..../...cccRcc../..cccccccw./..cPcccccc./.wcwcccwcww/.wwwwwwwwww/.wwKwwwKwww/.wPwwKwwPww/..tTtTtTtT./...TtTtTt../....tTtT...'),
 nova=bola('#5468c8','#38489a','#b8c8ff',[(2,-2,'C..C..C/.CCCCC./..CCC..')]),
 estela=L('.....rr..../....wRRw.../...wwwwww../..iiiiiiii./.iiIiiIiiwi/.iKiiiKiiii/iPiiKiiPiii/iiIiiIiiIii/IiiIiiIiiII/.IIIIIIIII.'.replace('.iKiiiKiiii','.iiKiiiKiii').replace('iPiiKiiPiii','iiPiiKiiPii')),
 chilena=L('rrrrrrrrrrr/grrKrrrKrrg/grPrrKrrPrg/gprrrrrrrpg/.gpprrrppg./..ggggggg../...GG.GG...'),
 faro=L('....ll..../...llll.../...llll.../..llllll../..lKllKl../..PlKKlP../y.llllll.y/yyyllllyyy/.yyyyyyyy./..YyyyyY..'),
 # monstruitos
 claude=bola('#f4f0e4','#c4bca4','#ffffff',[(0,0,'..rrrrrrr../.rrwrrwrrw./rrrrrrrrrrr'),(-3,2,'rr./.rr/r..'),(2,3,'KKK.KKK/KrK.KrK'),(5,5,'K'),(3,7,'K.K.K')],oj=None,boca=None),
 dakota=bola('#e4c27a','#b08c44',None,[(-3,1,'nnnnnnnnnnnnnnnnn/.NNNNNNNNNNNNNNN.'),(1,-3,'...nnn.../..nnnnn../..nnnnn../.rrrrrrr.'),(4,6,'K.K')]),
 solenne=bola('#6cc880','#3e8e54','#a4ecac',[(1,1,'ddddddddd')],[(-1,-3,'gg...gg...gg./yg...yg...yg./.g..g....g../.gg.gg..gg../..ggggggg..')]),
 aramis=bola('#a8b4c4','#5c6474','#dce4f0',[(2,2,'KK...KK'),(0,-2,'A.........A/AA.......AA/.A.......A.'),(4,6,'w.w'),(-3,3,'AAA/.AA/..A'),(11,3,'AAA/AA./A..')],oj='o',boca=None),
 lupa=bola('#6a9ae0','#4470b0','#a4c8f8',[(3,1,'.www./wwVww/wVKVw/wwVww/.www.'),(5,-2,'e/e'),(5,6,'K')],oj=None,boca=None),
 hoplita=bola('#9a6238','#6a4022','#c48a58',[(3,5,'ppppp/pKpKp'),(4,0,'NNN'),(2,3,'wK...Kw'),(-3,-2,'e............./e...........e'[:0] or 'e...............e/ee.............ee/.ee...........ee.'.replace('ee.............ee','ee.............ee')[:0] or 'e...............e/ee.............ee/.eee.........eee.')],boca=None,ch=None),
 cosmo=bola('#8ce06a','#54a844','#c4f8a0',[(2,3,'KK...KK/KwK.KwK/.KK.KK.'),(1,-4,'y.......y/.g.....g./..g...g../..g...g..'),(5,6,'K')],oj=None,boca=None),
 morgana=bola('#f08a24','#c4601a','#ffc868',[(4,-2,'.G./gg.'),(3,0,'O...O'),(1,2,'O.......O'),(2,3,'KK...KK/.K...K.'),(3,6,'KKKKK/.K.K.')],oj=None,boca=None,ch=None),
 melodia=bola('#5a3a8c','#3c2464','#8462bc',[(-2,0,'VVVVVVVVVVVVVVV/.VVVVVVVVVVVVV.'),(2,-5,'.....vv./...vvvv./..vvvv../..vvvv../.zzyyzzz'),(2,2,'ppppppp/ppppppp/ppppppp/ppppppp/.ppppp.')]),
 ancla=bola('#5a9c5e','#3a6e44','#8cc884',[(3,3,'yy.yy'),(2,3,'yy..yyy/yK...Ky'[:0] or 'yy...yy/yK...Ky'),(3,-2,'..q../.qqq./qqqqq'),(-2,2,'qq/.q/qq/.q'),(11,2,'qq/q./qq/q.'),(3,6,'KKKKK')],oj=None,boca=None,ch=None),
 bigotes=bola('#94bc7c','#648a54','#c0e0a4',[(6,0,'PPP./.PkPP/PPkP'),(2,3,'www/wKw/www'),(7,4,'ww/Kw'),(4,6,'KwK')],oj=None,boca=None,ch=None),
 estoque=bola('#efe6cf','#c4b795','#fffaf0',[(2,0,'.EEEEE'),(0,2,'EEEEE'),(1,3,'KKKKKKKKK/KKyKKKyKK'),(0,6,'.....EEEEE'),(2,5,'EEE'),(10,6,'ee/.ee')],oj=None,boca=None,ch=None),
 aurelia=bola('#4a8ce0','#2e60a8','#8cc0ff',[(1,-3,'e.......e/ee.....ee/.ee...ee.'),(4,-1,'.o./oOo'),(3,6,'ccccc'),(-3,2,'BB./.BB/..B'),(11,2,'.BB/BB./B..')],oj='K'),
 roxy=L('.e.......e./.ee.....ee./..rrrrrrr../.rrrrrrrrr./.rrKrrrKrr./.rrrrrrrrr./.rPrwKwrPr./..RrrrrrR../...RR.RR...'),
 lumina=L('......o..../..o..oo..../..oo.ooo.o./.ooooyoooo./.oyyyyyyoo./oyyyyyyyyyo/oyyKyyyKyyo/oyPyyKyyPyo/.oyyfffyyo./..oyfffyo../...ooooo...'),
 cronia=bola('#3a3450','#231f36','#5c5480',[(3,-3,'.....vv/...VVV./..VVVV./.VVVVV.'),(2,2,'.wwwww./wwwwwww/wKKwKKw/wKKwKKw/.wwKww./.wKwKw.')],oj=None,boca=None,ch=None),
 tomo=L('..nnnnnnn../.nTnnnnnTn./.dTTdddTTd./KKKyKKKyKKK/wKwKwKwKwKw/KKKrrrrrKKK/KwKwrwrwKwK/dddddYddddd/nTnndYdnnTn/nTnnnnnnnTn/.NNNNNNNNN.'),
 vesper=bola('#f0e0f4','#a88cac',None,[(0,0,'..KKKKKKK../.KKKKKKKKK./KKKKKKKKKKK/KK..KKK..KK/K....K....K'),(4,6,'w.w')],[(-3,1,'R../RR./RrR/R.R'),(11,1,'..R/.RR/RrR/R.R')],oj='r',boca=None),
 dojo=L('....wwww.../..wwwwwww../.wwwwwwwww./.wwKwwwKww./.wPwwKwwPw./wwwwwwwwwww/.Wwwwwwwww./.WWwwwwwww./.W.ww.ww.w.'),
 cromo=L('.....r...../.....A...../.aaaaaaaaa./aaaaaaaaaaa/aKKKKKKKKKa/oKuKKKKKuKo/oKuKKKKKuKo/aKKKKKKKKKa/aaaaaaaaaaa/.AAAKKKAAA./..AA...AA..'),
 arcana=bola('#a45ae0','#7036a8','#f0d8ff',[(4,-2,'.i./iii'),(-1,7,'IIIIIIIIIIIII'),(-1,6,'I')],pies=None),
 flecha=bola('#eef6ff','#a8c0dc',None,[(-1,-1,'..w.w.w.w.w../.............'[:13]),(2,2,'ccccccc/ccccccc/ccccccc/.ccccc.'),(-1,3,'w.........../............/w'),(11,3,'w/./w'),(4,6,'w.w')],pies='W'),
 reloja=bola('#7cc45c','#4a8a38','#b0ec8c',[(-4,1,'gg.../gPgg./.gPPg/..ggg'),(11,1,'..gg/ggPg/PPg./gg..'),(2,3,'yy...yy/yK...Ky'),(3,6,'KwKwK')],oj=None,boca=None,ch=None),
 coral=L('...kkkkk.../..kkkkpkk../.kkkkkkpkk./.kkkkkkkkk./.kKkkkKkkk./.kPkkKkkPk./.kkkkkkkkk./kkkkkkkkkkk/kRkkRkRkkRk/k.k.k.k.k.k'.replace('.kKkkkKkkk.','.kkKkkkKkk.')),
 circa=bola('#fbf4f0','#d0c0c4',None,[(4,-4,'.y./.k./kkk/kyk'),(-3,1,'.oo/ooo/ooO/.oo'),(11,1,'oo./ooo/Ooo/oo.'),(3,3,'B...B'),(4,5,'rr/rr'[:0] or '.r.'),(3,6,'KkkkK')],boca=None),
 brasa=bola('#5a4c5c','#322a36','#8a7a8c',[(2,-1,'AA..AA'),(2,0,'o..o'),(3,1,'yo.o'),(8,2,'oo/.o'),(0,3,'o/oo'),(4,6,'oyo'),(9,6,'o')],oj='y',boca='o',ch='O'),
 chispa=L('.KKKKKKKKK./.KKKKKKKKK./.KzKKzKKzK./.gzzzzzzzz./agzKzzzKzzga/agzPzKzPzzga/.gzzzzzKzz./.gzzKKKKzz./..gggggggg.'.replace('agzKzzzKzzga','agzKzzzKzza').replace('agzPzKzPzzga','agPzzKzzPza')),
 # animalitos
 pip=bola('#98a2b6','#5c6474','#c3cbe2',[(0,-2,'AA.......AA/AaA.....AaA/AA.......AA'),(1,3,'wwwwwwwww/KKKKwKKKK/wKKwwwKKw/..wwKww..'),(3,4,'w...w')],oj=None,boca=None,ch=None),
 nori=L('..ww...ww../..wP...Pw../..wP...Pw../.wwwwwwwww./.wwKwwwKww./.wPwwPwwPw./.wwwwwwwww./wwwwwwwwwww/.WWwwwwwWW.'),
 kiko=bola('#ff9a3c','#d8661e',None,[(0,-2,'oo.......oo/ooo.....ooo/oPoo...ooPo'),(1,3,'ww.....ww/.........'),(0,5,'wwwwwwwwwww/.wwwKwwww./..wwwwwww..')],boca='K'),
 yuzu=bola('#a8744a','#74482a','#c8946a',[(0,-1,'nn.......nn/n.........n'),(4,-4,'..gg/.oo./oooo/OooO'),(4,5,'NNN/NNN'),(2,4,'KK...KK')],oj=None,boca=None),
 tama=bola('#a8a4c0','#7a7698','#d0cce0',[(-3,-1,'aaaa/aPPa/aPPa/.aa.'),(10,-1,'aaaa/aPPa/aPPa/.aa.'),(4,4,'.K./KKK/KKK')],boca=None),
 mika=bola('#6ccc4a','#3a8a34','#b8f08a',[(0,-2,'.ggg...ggg./.wwg...gww./.Kwg...gwK.'),(2,5,'KKKKKKK'),(3,6,'mmmmm/mmmmm')],oj=None,boca=None),
 sora=L('.....ss....../....sss....../..ssssssss..s/.ssssssssssss/.sKsssKsssss./.PwKKKwPsssSS/..wwwwwwsS..S'),
 rin=bola('#f26a24','#b8441a',None,[(0,-3,'K.........K/oo.......oo/oPo.....oPo/oPoo...ooPo'),(0,4,'ww.......ww/wwww...wwww/.wwwKwwww./..wwwwwww..'),(3,4,'K...K')],boca=None,ch=None),
 thordis=bola('#f7f0e0','#cbbfa0','#ffffff',[(1,-3,'n.......n/nn.....nn/.nn...nn.'),(-2,2,'ww/.w'),(11,2,'ww/w.'),(4,5,'PPP'),(4,7,'eee/.e.')]),
 zenobia=bola('#ffffff','#c3cbe2',None,[(1,-2,'e.......e/ee.....ee'),(-2,1,'KK/.K'),(11,1,'KK/K.'),(0,1,'.KKK/KKKK/KKKK/.KK'),(8,0,'KK/KKK'),(2,5,'PPPPPPP/PPkPkPP/.PPPPP.'),(3,3,'w')],ch=None,boca=None),
 cipria=L('...kkkk...../..kkkKkk..../..kkPkee..../.kkk..KK..../.kkk......../.kkkk.kkkk../..kkkkkkkkkk/..kkkkkPkkkk/...kkkkkkkk./.....r.r....'),
 apolonia=bola('#ffc04a','#d88a24',None,[(3,5,'lllll/.lll.'),(2,0,'NN...NN'[:0] or 'y.....y')],[(-2,-2,'...O.O.O.O.O.../..OOOOOOOOOOO../.OOOOOOOOOOOOO./OOOOOOOOOOOOOOO/.OOOOOOOOOOOOO./OOOOOOOOOOOOOOO/.OOOOOOOOOOOOO./OOOOOOOOOOOOOOO/.OOOOOOOOOOOOO./..OOOOOOOOOOO..')],ch='o'),
 adama=bola('#8a5434','#5a3220','#b07a50',[(1,2,'.eee.eee./eeeeeeeee/eeeeeeeee/eeeeeeeee/.eeeeeee.'),(-3,2,'nnn/nen/nnn'),(11,2,'nnn/nen/nnn'),(4,-2,'.n./nn.')]),
 susanoa=L('...wwwww.../..wvwwwvw../.wwwwwwwww./.wyKwwwyKw./.wwwwwwwww./..wPwwwPw../...wwrww.../.vww.rwwww./wwwvwr.wvww/WwwwwwwwwwW/.WvWWWvWWW.'),
 centella=bola('#ffa83a','#d0741e',None,[(0,-2,'oo.......oo/oKo.....oKo/oo.......oo'),(3,0,'K.K.K/.KKK.'),(0,3,'KK.......KK'),(0,6,'.KK.....KK.'),(3,5,'wwwww/wwwww')]),
 atena=bola('#f0d8b0','#c8a478',None,[(0,0,'..nnnnnnn../.nnnnnnnnn./nnn.nnn.nnn/n....n....n'),(5,5,'K')],[(-2,-2,'..n..n..n..n../.nNnNnNnNnNnN./..NnNnNnNnNnNn/nNnNnNnNnNnNnNn/.NnNnNnNnNnNnN./nNnNnNnNnNnNnNn/.NnNnNnNnNnNnN./nN...........Nn')]),
 lubu=bola('#c8343c','#8a1e2c','#f0707a',[(0,-2,'rr.......rr/rRr.....rRr'),(4,-3,'yyy/yyyy/.yyy/.yyy/..yy'),(2,5,'eeeeeee/eKeeeKe/.eeeee.')],ch=None,boca=None),
 kagura=bola('#ffffff','#c3cbe2',None,[(0,-2,'KKK.....KKK/KKK.....KKK/.K.......K.'),(2,3,'KKK.KKK/KwK.KwK/KK...KK'),(5,5,'K')],oj=None,boca=None,ch=None),
 lienza=L('...oooooo../.oooooooooo/..kkkkkkk../.kkkkkkkkk./.kkKkkkKkk./.kPkkKkkPk./.kkkkkkkkk./.kpkkpkkpk./k.kk.k.kk.k'),
 rider=bola('#6a4aa8','#3c2464','#9a78dc',[(0,-3,'V.........V/VV.......VV/VrV.....VrV'),(4,6,'w.w')],[(-3,2,'V../VV./VrV/V.V'),(11,2,'..V/.VV/VrV/V.V')],oj='y'),
 astra=bola('#ffb0cc','#e07aa0','#ffe0ec',[(-3,0,'k.../.kkk/k.../.kkk/..../.kk.'[:0] or 'k../.kk/k../.kk/.../.k.'),(11,0,'..k/kk./..k/kk./.../.k.')]),
 garra=bola('#f4f8ff','#b7c8e0',None,[(0,-2,'www.....www/wcw.....wcw/ww.......ww'),(3,5,'WWWWW'),(5,4,'K')]),
 ovillo=bola('#ffffff','#c3cbe2',None,[(0,-2,'o.........K/oo.......KK/oPo.....KPK'),(0,0,'..oooo/.ooooo/ooooo/oooo'),(7,0,'KK/KKK/KKKK/.KKK'),(3,4,'K...K')],boca='k'),
 brigid=bola('#5aa8e0','#3474b0','#a8dcff',[(5,-5,'..e/..E/.e/.E/e'),(1,5,'wwwwwwwww/.wwwwwww.'),(-2,4,'cc/.c'),(11,4,'cc/c.')]),
 mary=bola('#ffd23f','#d89a20','#fff09a',[(1,-3,'K.......K/.K.....K./..K...K..'),(1,1,'KKKKKKKKK'),(0,6,'.KKKKKKKKK.'),(-3,0,'ww./www/.ww'),(11,0,'.ww/www/ww.')]),
 brisa=bola('#2c4a80','#1c2f58',None,[(1,3,'.www.www./wwwwwwwww/wwwwwwwww/.wwwwwww.'),(4,5,'ooo/.o.'),(1,-2,'.CCCCCCC./CCCCdCCCC/KKKKKKKKK')],boca=None,pies='o'),
 lana=bola('#8a94a8','#5c6474','#c3cbe2',[(0,-3,'A.........A/AA.......AA/APA.....APA/A.........A'),(0,4,'w.........w/wwww...wwww/.wwwKwwww./..wwwwwww..')],oj='y',boca=None,ch=None))
if __name__=='__main__':
    from PIL import Image,ImageDraw
    o=Image.new('RGBA',(12*150,7*150),(150,190,160,255));d=ImageDraw.Draw(o)
    for n,(i,(a,c)) in enumerate(PETS.items()):
        m=Image.fromarray(a);m=m.resize((m.width*7,m.height*7),0);x,y=n%12*150,n//12*150;o.alpha_composite(m,(x+75-m.width//2,y+146-m.height));d.text((x+2,y),f'{i} {a.shape[1]}x{a.shape[0]}',fill='black')
    print(len(PETS));o.convert('RGB').save('/tmp/pets.png')
