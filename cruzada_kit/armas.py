from lib import *
G=dict(
laptop=['WWWWW.','WwwwW.','WwwwWW','.WWWWW'],consola=['ggggg','gCCCg','ggggg'],boba=['..R..','WWWWW','.TTT.','.MMM.','.jMj.'],vaso=['.W.','WWW','MMM','MMM'],bolso=['MMMM','MmmM','MMMM'],
celu=['jj.','jC.','jC.'],libro=['WW...WW','NNW.WNN','NNNWNNN','UNNWNNU','.UUUUU.'],regadera=['..cc....','.c..c..C','ccccc.c.','cCCCcc..','ccccc...'],farol=['.yy.','y..y','YYYY','YNNY','YNNY','yyyy'],
escudoc=['..WWWWW','.WYYYYW','.WYRRYW','.WYRRYW','.WYYYYW','..WYYW.','...WW..'],escudob=['.GGGGG.','GBBWBBG','GBWWWBG','GBBWBBG','.GBWBG.','..GGG..'],escudoh=['.yyyy.','yMRRMy','yRMMRy','yRMMRy','yMMMMy','.yyyy.'],escudoe=['.jjjj.','jgGgGj','jGgGgj','jgGgGj','.jjjj.'],
pan=['.TTTT.','TNTNTT','tTTTTt'],maletin=['..KK..','RRRRRR','RRWWRR','RWWWWR','RRRRRR'],camara=['.gg.g.','jjjjjj','jGCGjj','jGGGjj','jjjjjj'],paleta=['.MMMM.','MRMYMM','MMMMBM','MVM.MM','.MMMM.'],
girasol=['.YY.YY.','YmmYmmY','YmmYmmY','.YYVYY.','..VYmY.','.VVVY..'],bola=['..G..','.GWG.','GWGWG','WGWGW','.GWG.'],panal=['YYYYY','YyOyY','YOyOY','YyOyY','YYYYY'],violin=['.....M','....M.','.MMM..','MmMM..','MMmM..','.MM...'],gato=['O..O.','OOOO.','KOKO.','OOOOO','.OOOO'],
pastel=['..R..','.WWW.','WPPPW','NNNNN'],cuchara=['.MM.','MMMM','MMMM','.MM.','.M..','.M..','.M..','.M..'],lupa=['.jjj.','jCWCj','jWCCj','jCCCj','.jjj.','....j','....j'],pistola=['GGGGGC','.GgGG.','.gG...'],blaster=['jjj....','jOjjj..','.jjOjjO','...jjjO'],
cartas=['.WW.WW.','WPWPWPW','WPWUWPW','.WWUWW.','..WWW..'],reloj=['..Y..','.YYY.','YWWWY','YWKWY','YWWKY','.YYY.'],arena=['YYYYY','.WTW.','..T..','.WTW.','YYYYY'],taza=['WWW.','WMWW','WWWW','WWW.'],choco=['mmm','mMm','mmm','mMm'],balon=['.WKW.','WWWWW','KWKWK','WWWWW','.WKW.'],
soga=['.TTT.','T...T','T.t.T','T...T','.TTT.'],nunchaku=['..GG','.G.M','MM.M','MM.M','M..M'],tetera=['.B.'],hacha=['..RRG','.mRRG','.m.RG','.m...','.m...','.m...','.m...'],baston=['m'],sol=['..Y.Y..','Y.YYY.Y','.YNNNY.','YYNNNYY','.YNNNY.','Y.YYY.Y','..Y.Y..'],
corazon=['RR.RR','RPRRR','RRRRR','.RRR.','..R..'],estrella=['..Y..','.YYY.','YYYYY','.YYY.','.Y.Y.'],rosa=['.PP.','PPPP','YPPY','.YY.'],cristal=['.B.','BCB','BCB','.B.'],miel=['.YYY.','YyYyY','YYyYY','.YYY.'],hojag=['..VV','.VVV','VVv.','.v..'],lana=['.PPP.','PpPPp','PPpPP','PpPPP','.PPP.'],
flama=['.C.','CWC','.CB'],gafas=['.'],catalejo=['...YY','..yYY','.YYy.','yYY..','yy...'],astra=['..C..','.CWC.','.CWC.','CWWWC','.CWC.','..C..'],abanico=['R.....','RR....','RYR...','RRYRR.','.RRYRR'],abeja=['.ww.','YKYK','YKYK'],pelota=['.X.'],copo=['.C.'])
def pal(c,k,x,y,f=False):c.ini();c.T(G[k],round(x),round(y),f);c.fin()
def palo(c,x,y0,y1,col='M',top=None,dx=0,dy=0):
    c.ini();c.L(x,y0,x,y1,col);c.fin()
    if top:
        g=G[top];pal(c,top,x-len(g[0])//2+dx,y0-len(g)+2+dy)
def arma(c,d,q,at):
    """q = (nombre, lado) ; at = pose de ataque: la mano sube y va hacia adelante"""
    n,s=(q if isinstance(q,(list,tuple)) else(q,1));ax,ay=(2,-3) if at else(0,0);x=CX+(8.5 if s>0 else -8.5)+(ax if s>0 else 0);y=BY+3+ay;by,bh=BY,BH
    if s==0:x,y=CX,BY+3
    R=lambda k,ox=0,oy=0,f=False:pal(c,k,x+ox-(len(G[k][0])-1)/2,y+oy-(len(G[k])-1)/2,f)
    if n in('laptop','consola','boba','vaso','celu','libro','escudoc','escudob','escudoh','escudoe','pan','camara','paleta','girasol','panal','violin','gato','pastel','lupa','pistola','blaster','cartas','reloj','arena','taza','choco','lana','catalejo'):R(n,1 if s>0 else -1 if s<0 else 0,1)
    elif n in('regadera','farol','maletin','bola','bolso','soga','nunchaku'):R(n,2 if s>0 else -2,3)
    elif n=='balon':pal(c,'balon',CX+5+ax*2,by+bh-1+ay)
    elif n=='espada':
        c.ini()
        if at:c.L(x,y,x+9,y-6,'#e8eef6');c.L(x+1,y+1,x+10,y-5,'#a8b4c8')
        else:c.L(x-1,y+1,x+7,y+8,'#e8eef6');c.L(x-1,y+2,x+7,y+9,'#a8b4c8')
        c.fin();c.ini();c.L(x-2,y+2,x+1,y-1,'Y');c.fin()
    elif n=='estoque':
        c.ini();c.L(x,y,x+(11 if at else 7),y-(2 if at else -8),'#dfe8f4');c.fin();c.ini();c.E(x,y,1.7,1.7,'G');c.fin()
    elif n=='katana':
        if at:c.ini();c.L(x-1,y+1,x+11,y-7,'#e8eef6');c.L(x-1,y+2,x+11,y-6,'#a8b4c8');c.fin();c.ini();c.L(x-5,y+4,x-2,y+2,'#c8283c',2);c.fin()
        else:c.ini();c.L(CX-7,by+1,CX+12,by+8,'#e8eef6');c.L(CX-7,by+2,CX+12,by+9,'#a8b4c8');c.fin();c.ini();c.L(CX-10,by,CX-7,by+1,'#c8283c',2);c.px(CX-6,by+1,'Y');c.px(CX-7,by+3,'Y');c.fin(False)
    elif n=='sable':c.ini();[c.px(x+i*.8,y+(-i*.9 if at else i*.9)+(i*i*.05 if not at else -i*i*.02),'#e8eef6') for i in range(12)];[c.px(x+i*.8+1,y+(-i*.9 if at else i*.9)+(i*i*.05 if not at else -i*i*.02),'#a8b4c8') for i in range(12)];c.fin();c.ini();c.R(x-1,y-1,3,2,'Y');c.fin()
    elif n=='hachag':
        c.ini();c.L(x-1,y+7,x+2,y-6,'M');c.fin();c.ini();c.P([(x+2,y-8),(x+6,y-10),(x+8,y-6),(x+6,y-2),(x+2,y-4)],'G');c.L(x+8,y-9,x+8,y-3,'#f4f8ff');c.fin()
    elif n=='hachar':c.ini();c.L(x,y+7,x+1,y-3,'m');c.fin();c.ini();c.P([(x+1,y-4),(x+5,y-5),(x+5,y),(x+1,y-1)],'R');c.L(x+6,y-5,x+6,y,'#f4f8ff');c.fin()
    elif n=='lanza':c.ini();c.L(x+1,by-12+ay,x+1,by+bh+2+ay,'M');c.fin();c.ini();c.P([(x+1,by-19+ay),(x-1,by-13+ay),(x+3,by-13+ay)],'#dfe8f4');c.fin()
    elif n=='alabarda':c.ini();c.L(x+1,by-12+ay,x+1,by+bh+2+ay,'r');c.fin();c.ini();c.P([(x+1,by-19+ay),(x-1,by-13+ay),(x+3,by-13+ay)],'#dfe8f4');c.P([(x+2,by-13+ay),(x+6,by-15+ay),(x+6,by-8+ay),(x+2,by-10+ay)],'#dfe8f4');c.fin()
    elif n=='lanzad':c.ini();c.L(x+1,by-12+ay,x+1,by+bh+2+ay,'Y');c.fin();c.ini();c.P([(x+1,by-19+ay),(x-1,by-12+ay),(x+3,by-12+ay)],'#fff0b0');c.fin()
    elif n=='tridente':c.ini();c.L(x+1,by-9+ay,x+1,by+bh+2+ay,'Y');[c.L(x+1+i,by-10+ay,x+1+i,by-(17 if i==0 else 15)+ay,'Y') for i in(-3,0,3)];c.L(x-2,by-10+ay,x+4,by-10+ay,'y');c.fin()
    elif n=='bsol':palo(c,x+1,by-5+ay,by+bh+2+ay,'M','sol')
    elif n=='brama':c.ini();c.L(x+1,by-8+ay,x+1,by+bh+2+ay,'m');c.L(x+1,by-8+ay,x-1,by-10+ay,'m');c.fin();pal(c,'hojag',x+1,by-13+ay)
    elif n=='palob':c.ini();c.L(x+1,by-10+ay,x+1,by+bh+2+ay,'M');c.L(x+1,by-11+ay,x+4,by-13+ay,'M');c.fin()
    elif n=='bmago':c.ini();c.L(x+1,by-5+ay,x+1,by+bh+2+ay,'M');c.L(x+1,by-5+ay,x-1,by-7+ay,'M');c.L(x-1,by-8+ay,x-1,by-10+ay,'M');c.L(x+4,by-7+ay,x+3,by-6+ay,'M');c.fin();pal(c,'cristal',x+1,by-11+ay)
    elif n=='cayado':
        c.ini();c.L(x+1,by-3+ay,x+1,by+bh+2+ay,'M');[c.px(x+1+i,by-j+ay,'M') for i,j in((0,4),(0,5),(1,6),(2,7),(3,7),(4,6),(4,5),(4,4))];c.fin()
    elif n=='oveja':c.ini();sx,sy=CX-11,by+bh;c.E(sx,sy,3.4,2.6,'#ffffff');c.px(sx-1,sy+3,'#3a2c2a');c.px(sx+2,sy+3,'#3a2c2a');c.fin();c.ini();c.R(sx-4,sy-1,2,2,'#ffe6d8');c.px(sx-4,sy-1,K);c.fin(False)
    elif n=='bastra':palo(c,x-1 if s<0 else x+1,by-8+ay,by+bh+2+ay,'b','astra')
    elif n=='rueca':c.ini();c.L(x-1,by-9+ay,x-1,by+bh+2+ay,'M');c.fin();c.ini();c.E(x-1,by-8+ay,2.4,3.6,'#b98ae0');c.fin()
    elif n in('corazon','estrella','rosa','miel'):palo(c,x+1,y-3,y+5,'Y',n)
    elif n=='pincel':c.ini();c.L(x-1,y+3,x+5,y-5,'M');c.fin();c.ini();c.P([(x+4,y-5),(x+8,y-10),(x+7,y-4)],'R');c.fin()
    elif n=='pincelg':c.ini();c.L(x,y+7,x,y-5,'M');c.fin();c.ini();c.R(x-1,y-8,3,4,'B');c.fin()
    elif n=='sombri':
        c.ini();c.L(x,y+4,x+4,y-9,'M');c.fin();c.ini();c.P([(x-1,y-12),(x+5,y-17),(x+13,y-13),(x+14,y-6)],'P');c.L(x+5,y-16,x+9,y-9,'#ffd0e0');c.L(x+5,y-16,x+3,y-12,'#ffd0e0');c.fin()
    elif n=='ballesta':c.ini();c.L(x-3,y+2,x+5,y+2,'M',1);c.L(x+4,y-3,x+6,y+2,'m');c.L(x+6,y+2,x+4,y+7,'m');c.fin()
    elif n=='arco':c.ini();[c.px(x+1+4*math.cos((i-7)/7*1.35),y+8*math.sin((i-7)/7*1.35),'M') for i in range(15)];c.fin();c.ini();c.L(x+2,y-7,x+2,y+7,'#fff4dc');c.fin(False)
    elif n=='cana':c.ini();c.L(x,y+4,x+7,y-13,'M');c.fin();c.ini();c.L(x+7,y-13,x+8,y+1,'#dfe8f4');c.fin(False);c.ini();c.R(x+7,y+1,3,2,'C');c.fin()
    elif n=='escoba':c.ini();c.L(x+1,by-10+ay,x+1,by+bh-3+ay,'M');c.fin();c.ini();c.P([(x,by+bh-4+ay),(x+2,by+bh-4+ay),(x+5,by+bh+2+ay),(x-3,by+bh+2+ay)],'T');c.L(x-1,by+bh-3+ay,x+3,by+bh-3+ay,'R');c.fin()
    elif n=='cuchara':pal(c,'cuchara',x-3,y-6)
    elif n=='abanicos':pal(c,'abanico',CX+5+ax,by+3+ay,True);pal(c,'abanico',CX-11-ax,by+3+ay)
    elif n=='guantes':[(c.ini(),c.E(CX+t*(7+(ax if t>0 else 0)),by+1+(ay if t>0 else 0),3.4,3.2,'R'),c.px(CX+t*(7+(ax if t>0 else 0))-1,by-1+(ay if t>0 else 0),'#ff9a9a'),c.fin()) for t in(-1,1)]
    elif n=='punos':[(c.ini(),c.E(CX+t*(6.5+(ax if t>0 else 0)),by+3+(ay if t>0 else 0),2,1.9,'#ffffff'),c.fin()) for t in(-1,1)]
    elif n=='rayo':c.ini();c.P([(x+3,y-7),(x,y-2),(x+2,y-2),(x,y+3),(x+5,y-3),(x+3,y-3)],'#ffe14a');c.fin()
    elif n=='rayog':[(c.ini(),c.P([(CX+t*9+1,by-4+ay),(CX+t*9-1,by),(CX+t*9+1,by),(CX+t*9-1,by+4)],'#ffe14a'),c.fin()) for t in(-1,1)]
    elif n=='pelotas':[(c.ini(),c.E(px,py,2.1,2.1,k),c.fin()) for px,py,k in((CX-9,by+2+ay,'R'),(CX+9,by+2+ay,'B'),(CX+11,by-5+ay,'Y'))]
    elif n=='tabla':c.ini();c.E(x+3,by+1+ay,3.4,10.5,'#3fc0b8');c.L(x+1,by-6+ay,x+5,by+6+ay,'O',2);c.fin()
    elif n=='aguja':c.ini();c.L(x,y+6,x+5,y-8,'G');c.px(x+5,y-8,'K');c.fin();c.ini();[c.px(x+6+2*math.sin(i*.6),y-7+i,'R') for i in range(14)];c.fin()
    elif n=='soplete':c.ini();c.L(x,y+1,x+4,y+3,'g',2);c.fin();c.ini();c.T(G['flama'],round(x+6),round(y+2));c.fin(False)
    elif n=='red':c.ini();c.L(x,y+6,x+3,y-5,'M');c.fin();c.ini();c.E(x+5,y-8,4.4,4,'#f4f0e0');[c.px(x+3+i*2,y-9+j*2+(i%2),'#b8b0a0') for i in range(3) for j in range(2)];c.fin()
    elif n=='latigo':c.ini();[c.px(x+3*math.cos(i*.45),y+3+4*math.sin(i*.45),'M') for i in range(14)];c.fin()
    elif n=='abejas':[pal(c,'abeja',px,py) for px,py in((CX-19,by-13),(CX+14,by-6))]
    elif n=='notas':[(c.ini(),c.L(px,py,px,py-4,k),c.R(px-1,py,2,2,k),c.R(px,py-4,3,1,k),c.fin()) for px,py,k in((CX-17,by-10,'U'),(CX+15,by-12,'Y'))]
    elif n=='mariposas':[(c.ini(),c.T(['X.X'.replace('X',k),'.%s.'%k],px,py),c.fin(False)) for px,py,k in((CX-18,by-14,'O'),(CX+17,by-13,'P'),(CX-18,by+4,'C'))]
