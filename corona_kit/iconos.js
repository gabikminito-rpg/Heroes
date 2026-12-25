/* joyas del tesoro y sellos de tipo, a mano en cuadritos */
const KRPA={w:'#ffffff',y:'#ffd23f',Y:'#fff3a8',o:'#ec9e1e',b:'#a65a12',r:'#f0342f',d:'#9c1220',p:'#ffc2b4',g:'#6cc24a',h:'#2f7a34',l:'#d2f08a',s:'#e6eaec',t:'#aeb4bb',u:'#6d727c',c:'#a8ecf4',C:'#45aecb',n:'#b9793c',N:'#6b3f22',m:'#d86ae6',M:'#7d2c96',e:'#fff4dc',E:'#d8c08e',k:'#17110a',i:'#ff9a2a'};
const KRJI={
rubi:['..prrrd..','.pwrrrrd.','pwprrrrdd','rrrrrrrdd','.rprrrdd.','..rprdd..','...rrd...','....d....'],
filo:['.........ws','........wst','.......wst.','......wst..','.....wst...','....wst....','.y.wst.....','..yst......','..oyy......','.nN..y.....','nN.........'],
reloj:['...ooo...','....y....','..yyyyy..','.yeeeeeo.','yeeekeeeo','yeeekeeeo','yeeekkkeo','yeeeeeeeo','yeeeeeeeo','.yeeeeeo.','..ooooo..'],
varita:['........Y..','.......Yy..','.....YYyyyo','......yyyo.','.....Yyo.o.','.....nN....','....nN.....','...nN......','..nN.......','.nN........','nN.........'],
escudo:['yyyyyyyyo','yrrrdrrro','yrrywyrro','yrywywyro','yrrywyrro','yrrrdrrro','.yrrdrro.','.yrrrrro.','..yrrro..','...yoo...'],
bolsa:['...ebe...','..ebbee..','...yyo...','..nnnnN..','.nnnynnN.','nnnyyonnN','nnnyonnnN','nnnyyonnN','nnnnynnnN','.nnnnnNN.'],
cofre:['..nnnnnnnn..','.nYnnnnnnyN.','nnynnnnnnoNN','nnynnyynnoNN','yyyyyookyyoo','nnynnyynnoNN','nnynnnnnnoNN','nnynnnnnnoNN','NNoNNNNNNoNN'],
espejo:['..yyyyo..','.ycccwwo.','yccccwwco','yCccwwcco','yCcwwccco','yCCcccwco','.yCCcwco.','..yyyoo..','....o....','....y....','...yyo...'],
trono:['.y..Y..y.','.yyyyyyo.','.yrrrrdo.','.yrrrrdo.','.yrrrrdo.','.yrrrrdo.','YyyyyyyyoY'.slice(0,9),'yrrrrrrdo','yyyyyyyoo','.b.....b.','.b.....b.'],
dado:['....ww....','..wwwwww..','wwwkkwwwww','wwwwwwwwww','sswwwwwwtt','sksswwtttt','sssssttktt','ssskstttttt'.slice(0,10),'.sssstktt.','...sstt...'],
corazon:['.pr..rrd.','pwrrrrrrd','prrrrrrrd','rrrwrrrrd','.rwwwrrd.','..rwrrd..','...rrd...','....d....'],
colmillo:['eeeeeeeee','rrrrrrrrr','wws...wws','wws...wws','wws...wws','.ws...ws.','.ws...ws.','..s...s..','..r......','..r......'],
cristal:['....c.....','...cwC....','...cwC....','.c.cwC.c..','cwCcwCcwC.','cwCcwCcwC.','cwCccCcwC.','.cCccCcC..','..ccCCC...','.nnnnnNN..'],
trebol:['..gg.gg...','.gllggggh.','.gggggggh.','..gggggh..','.gglgggggh','gglggggggh','gggghggggh','.ggh.hggh.','....h.....','...hh.....','..hh......'],
espinas:['.h..h..h..','..n..n..h.','h.nnnnnn..','.nnNNNNnn.','nnN....Nnn','nN.h..h.nN','nnN....nnN','.nnnnnnnN.','h.NNNNNN.h','.h..h..h..'],
estandarte:['Y........','nyyyyyyyo','nrrrrrrrd','nrrywyrrd','nrywywyrd','nrrywyrrd','nrrrrrrrd','nrrd.rrrd','nrd...rrd','n.......d','n........'],
medalla:['.rr...rr.','.rrr.rrd.','..rrrrd..','...yyo...','..yYyyo..','.yYyyyoo.','.yyywyyo.','.yywwwyo.','..yyyoo..','...ooo...'],
vela:['....i....','...iyi...','...yYi...','....Y....','...sks...','...ees...','...eeE...','...eeE...','.y.eeE.y.','.yyyyyyo.','..ooooo..'],
tinta:['.......ws','......wst','.....wst.','.....st..','..kks....','.kttkk...','..uuk....','.uuuuuk..','uukkkkkk.','ukkkkkkk.','ukkkkkkk.','.kkkkkk..'],
telar:['s....s....s','.s...s...s.','..stttttss.','..ts.s.st..','..t.sss.t..','sssss.sssss','..t.sss.t..','..ts.s.st..','.sstttttss.','.s...s...s.','s....s....s'],
libro:['.eeee.eeee.','eeeeeeeeeee','ettteetttte','eeeeeEeeeee','ettteEtttte','eeeeeEeeeee','ettteEttee.','eeeeeEeeeee','rrrrrdrrrrr','.dddd.dddd.'],
favorita:['.....Y.....','.....y.....','....Yyy....','YYYYyyyyyyo','.YYrrrrryo.','..Yrrrrro..','..yyrrryo..','..yyyryyo..','.yyyo.yyoo.','.yo.....oo.'],
lupa:['..yyyyo...','.ycwcccoo.','ycwcccCCo.','ywcccccCo.','ycccccCCo.','.ycccCCo..','..ooooonN.','.......nnN','........nn'],
cupon:['rrrrrrrrrrr','rwrrrrrrrwr','rrwwrryrrrr','.rrrryyyrr.','.rwrryyyrr.','.rrrrryrrr.','rrwwrrrrrrr','rwrrrrrrrwr','ddddddddddd']};
const KRTI={F:['....1....','...11....','...11.1..','..111.11.','.1111111.','.11111111','.111.1111','..11..11.','...1111..'],A:['....1....','....1....','...111...','..11111..','.1111111.','.1.11111.','.11.1111.','..11111..','...111...'],P:['......111','...111111','..1111.11','.1111.111','.111.1111','.11.1111.','.1.1111..','.1111....','1........'],T:['....1111.','...1111..','..1111...','.1111111.','....111..','...111...','..111....','..11.....','..1......'],L:['....1....','.1..1..1.','..11111..','..11111..','111111111','..11111..','..11111..','.1..1..1.','....1....'],N:['..1111...','.111.....','111......','111......','111......','1111....1','.1111111.','..11111..','.........'],
G:['111111111','1111.1111','1111.1111','11.....11','1111.1111','.111.111.','.1111111.','..11111..','....1....'],E:['.......11','......111','.....111.','....111..','1..111...','.1111....','..11.....','.1..1....','1........'],B:['..11111..','.1.1.1.1.','11.1.1.11','11.1.1.11','1111111.1','1......11','11111111.','.1111111.','..11111..'],D:['...111...','.11.1.11.','.1..1..1.','1.......1','111.1.111','1.......1','.1..1..1.','.11.1.11.','...111...'],M:['....1....','....1....','...111...','..11111..','111111111','..11111..','...111...','....1....','....1....'],S:['...111...','...111...','...111...','111111111','111111111','111111111','...111...','...111...','...111...']};
const KRIC={};
/* joya en lienzo, z píxeles por cuadrito, 14x14 */
function krJo(k,z){const q='j'+k+z;if(KRIC[q])return KRIC[q];const L=KRJI[k],w=Math.max(...L.map(l=>l.length)),G=krGrid(14,14);G.st(Math.floor((14-w)/2),Math.floor((14-L.length)/2),L,KRPA);G.ink('#17110a');return KRIC[q]=krLz(G,z)}
/* sello de tipo: cuadrito redondeado del color del tipo con su dibujo en tinta, 13x13 */
function krTi(k,z,off){const q='t'+k+z+(off?'o':'');if(KRIC[q])return KRIC[q];const G=krGrid(13,13),c=off?'#8d7a64':KRE[k].c;for(let y=0;y<13;y++)for(let x=0;x<13;x++){const e=(x===0||x===12)&&(y===0||y===12);if(!e)G.p(x,y,x===0||y===0||x===12||y===12?'#17110a':c)}KRTI[k].forEach((l,j)=>[...l].forEach((v,i)=>{if(v==='1')G.p(i+2,j+2,'#17110a')}));return KRIC[q]=krLz(G,z)}
function krLz(G,z){const c=document.createElement('canvas');c.width=G.w*z;c.height=G.h*z;const x=c.getContext('2d');G.g.forEach((r,j)=>r.forEach((v,i)=>{if(v){x.fillStyle=v;x.fillRect(i*z,j*z,z,z)}}));return c}
