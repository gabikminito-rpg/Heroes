/* ===== movimiento de los fondos de ficha: a/fm_<id>.webp trae lo que se mueve de la escena (FHA) y FHP las particulas de cada una.
   Se dibuja a 180 px de ancho, igual que el fondo, detras de todo. Mary y Rider no llevan. ===== */
const FHA=__FHA__;
const FHP={
 pip:[['bit',14,'#ff8a2c,#6fe0ff'],['des',6,'#ffd98a,#6fe0ff',{r:[10,30,74,56]}]],
 nori:[['cor',6,'#ff7aa4,#ffb0c8,#8a6fd0'],['des',5,'#fff']],
 kiko:[['hoj',16,'#e88a4a,#f0a850,#c8603a']],
 yuzu:[['cop',60,'#fff'],['des',5,'#a8e4fa',{r:[120,88,178,106]}]],
 tama:[['aro',8,'#b088e0,#8a5ab8'],['des',5,'#ffe14d',{r:[116,66,178,90]}]],
 mika:[['met',1,'#ffe9a8'],['des',9,'#fff,#ffe9a8',{r:[0,0,180,54]}],['bra',12,'',{r:[145,86,159,96]}]],
 sora:[['des',10,'#fff,#c8f0fa,#e8b8ff'],['pol',14,'#a8e8ff,#e8b8ff',{v:[-2,2,-9,-3]}]],
 rin:[['not',6,'#ff4d6a,#ffd84a,#c8a0ff'],['des',6,'#fff,#ffd84a']],
 thordis:[['tru',1,'#ffe14d',{x:[100,168],y:56}],['chi',7,'#8fe8ff,#fff',{p:[148,88],w:14,g:60}],['des',7,'#fff,#fff6d0',{r:[80,70,178,108]}]],
 zenobia:[['tru',1,'#ffe27a',{x:[112,172],y:58}],['des',9,'#fff,#ffe27a']],
 cipria:[['pet',22,'#ff5a8a,#ffb0cc,#fff'],['cor',3,'#ff5a8a']],
 apolonia:[['pol',16,'#ffe27a,#fff6c0'],['des',7,'#fff',{r:[132,64,170,100]}]],
 adama:[['hoj',7,'#8fd36a,#5fae58'],['pol',8,'#fffbd0'],['des',6,'#fff',{r:[86,66,124,78]}]],
 susanoa:[['llu',26,'#c8e0f0'],['tru',1,'#dff0ff',{x:[96,170],y:52,e:5}]],
 lienza:[['got',8,'#ff4d7a,#ff9a3d,#ffd84a,#5fd07a,#4fb0ff,#9a6cff',{r:[2,8,178,20]}],['aro',6,'#ff6ad5,#4fb0ff,#ffb02e']],
 centella:[['tru',1,'#ffe14d',{x:[108,176],y:46}],['ray',8,'#ffe14d,#fff6b0',{r:[0,50,180,100]}]],
 atena:[['hoj',7,'#8aa86a,#9ab87a'],['pol',9,'#fff4c8']],
 lubu:[['bra',24,'',{r:[0,90,180,226],v:[-6,10,-34,-16],l:[2,5]}]],
 kagura:[['llu',40,'#a8b8e8'],['hum',7,'#fff',{r:[136,60,168,66]}]],
 lana:[['cop',12,'#fff',{v:[3,8,-3,4]}],['des',5,'#fff,#fff0b8'],['mar',2,'#ff9ac8,#8ac8ff']],
 lana_luna:[['met',1,'#fff0b8',{e:5}],['des',11,'#fff,#ffe9b0,#c8b8ff',{r:[0,0,180,40]}],['luc',13,'#fff0a8,#ffc4e8'],['cop',7,'#e8dcff',{v:[2,6,-4,3]}]],
 brisa:[['ray',8,'#fff',{r:[0,4,180,108]}],['pol',6,'#fff0b8']],
 astra:[['met',1,'#8ff7e0'],['des',14,'#fff,#8ff7e0,#c8b8ff',{r:[0,0,180,62]}],['orb',6,'#ffe9a8,#8ff7e0,#fff',{p:[150,82],q:[17,6]}]],
 garra:[['bra',16,'',{r:[144,86,158,98],v:[-7,7,-34,-16],l:[1,3]}],['bra',7,'',{r:[0,110,180,220],l:[3,6]}]],
 astra_sol:[['bra',14,'',{r:[0,30,180,226],v:[-4,6,-18,-7],l:[2,5]}],['des',7,'#fff0b0,#ffc02e',{r:[0,0,180,100]}],['pol',7,'#ffe27a,#ff9a3a']],
 ovillo_truco:[['pol',12,'#ffb43a,#8aff5a,#b684f6'],['des',4,'#fff6d8,#ffb43a',{r:[0,0,180,60]}]],
 brigid_rosa:[['pol',12,'#ffb4c4,#ff6a84,#ffd45a'],['des',4,'#fff0f2,#ffd45a',{r:[130,74,172,92]}]],
 mary_eclipse:[['pol',14,'#ffb45a,#ff8ac8,#d8a8ff'],['des',5,'#fff0b8,#ff8ac8']],
 brisa_cielo:[['pet',9,'#f4fffa,#8ae8e0'],['pol',10,'#fff0b8,#ffd45a'],['des',4,'#fff6c8,#ffd45a',{r:[0,0,180,60]}]],
 astra_navi:[['cop',44,'#fff'],['des',7,'#fff,#ffe27a,#ff8ad0',{r:[10,4,76,70]}]],
 mary_navi:[['cop',30,'#fff'],['des',12,'#fff,#ffe9a0',{r:[0,0,180,100]}],['pol',10,'#ffe9a0,#fff']],
 lana_navi:[['cop',40,'#fff'],['des',6,'#fff,#a8ffdc',{r:[0,0,180,40]}]],
 brisa_navi:[['cop',44,'#fff'],['des',5,'#fff,#ffe27a',{r:[0,0,180,60]}]],
 garra_navi:[['cop',46,'#fff'],['bra',16,'',{r:[16,84,32,98],v:[-6,7,-32,-14],l:[1,3]}],['des',4,'#fff,#8fdcff',{r:[128,72,168,96]}]],
 ovillo_navi:[['bra',12,'',{r:[120,50,148,66],v:[-4,4,-16,-7],l:[1,2.4]}],['luc',11,'#ffe27a,#ffb04a'],['des',5,'#fff,#ffe27a',{r:[90,4,178,30]}]],
 brigid_navi:[['con',14,'#ff5a5a,#ffd23f,#5fd8ff,#7dff8a'],['des',8,'#fff,#ffe27a',{r:[0,10,180,100]}]],
 garra_magma:[['bra',26,'',{r:[0,30,180,226],v:[-6,10,-30,-12],l:[2,5]}],['bra',12,'',{r:[146,80,170,98],v:[-5,5,-24,-10],l:[1,3]}],['des',4,'#ffd45a,#ff8a3a',{r:[0,0,180,60]}]],
 ovillo:[['pol',10,'#c8a8ff,#ff9ac0'],['cor',2,'#ff9ac0,#b894e8'],['des',5,'#fff',{r:[16,10,68,50]}]],
 brigid:[['pol',18,'#e8ecff,#c8bcff'],['des',6,'#fff',{r:[130,74,172,92]}]],
 dakota:[['are',14,'#ffe8b8,#c88a54'],['rod',0,'#a8743e']],
 solenne:[['pol',18,'#fff6d0,#ffc83a'],['des',5,'#fff',{r:[136,64,164,96]}]],
 hiedra:[['luc',16,'#f4ffb0,#a8ffd8']],
 perla:[['cor',4,'#ff7aa4,#a88ae8'],['des',8,'#fff',{r:[136,68,166,90]}],['des',4,'#fff,#ffe9a0']],
 aramis:[['pol',16,'#ffe9a8,#fff'],['des',4,'#fff',{r:[112,8,146,30]}]],
 sakura:[['pet',42,'#ff9ac0,#ffc4da,#fff']],
 marea:[['gav',3,'#fff'],['des',8,'#fff6b0,#fff',{r:[126,78,172,108]}]],
 pixie:[['luc',9,'#fff6a8,#c8ffd8'],['des',12,'#fff,#fff6a8,#ffc4e8']],
 patina:[['cop',50,'#fff'],['des',7,'#fff',{r:[132,68,172,106]}]],
 lupa:[['nie',6,'#c4ccd0']],
 hoplita:[['are',12,'#fff0c8,#c08a54'],['pol',8,'#fff0c0']],
 merengue:[['con',28,'#ff8ab4,#ffd84a,#7ad0ff,#9ae0c8,#c8a0ff'],['des',4,'#fff',{r:[134,66,168,100]}]],
 cosmo:[['met',1,'#fff'],['des',16,'#fff,#a8c4f0,#ffd8a8',{r:[0,0,180,60]}],['hum',5,'#e4e8f4',{r:[142,102,160,106]}]],
 morgana:[['aro',8,'#a8f07a,#c8ff9a',{r:[138,72,162,84],l:[1.5,3]}],['mur',4,'#120e26'],['bra',6,'',{r:[136,98,164,106]}]],
 nova:[['bit',12,'#6ff0ff,#ff8ac0'],['chi',7,'#6ff0ff,#fff',{p:[177,84],w:3,g:70}]],
 mei:[['pet',9,'#ff8ab0,#ffd0e0'],['pol',12,'#ffd84a,#fff0a8'],['des',5,'#fff6c0',{r:[128,66,176,106]}]],
 carmin:[['pet',22,'#e8283f,#ff5a6a,#fff'],['cor',3,'#e8283f']],
 miel:[['abe',5,'#ffc93a'],['pol',9,'#fff6d0,#ffd84a']],
 melodia:[['not',7,'#ffd84a,#7ff0d4,#ff9ac8'],['luc',5,'#ffe8a0']],
 ancla:[['gav',3,'#fff'],['ray',4,'#fff',{r:[0,4,180,60]}]],
 chilena:[['con',18,'#ff4d4d,#fff,#ffd84a'],['des',9,'#fff',{r:[0,24,180,56],l:[.25,.5]}]],
 ola:[['gav',2,'#fff'],['des',12,'#fff,#d4f6ff',{r:[64,0,92,54],l:[.3,.8]}],['des',5,'#fff',{r:[96,52,180,64]}]],
 tala:[['des',9,'#fff',{r:[0,0,180,46]}],['luc',6,'#8ff0e0',{r:[6,4,80,60]}],['are',8,'#e8a070']],
 bigotes:[['cor',5,'#ff8a8a,#4fc0a4,#ffc84a'],['pol',8,'#fff']],
 zumbi:[['abe',4,'#ffc93a'],['got',5,'#ff9a1a',{r:[86,14,172,30]}],['pol',9,'#fff0a8']],
 estoque:[['pol',12,'#fff'],['des',8,'#fff,#ffe9a0',{r:[130,66,174,94]}]],
 malva:[['met',2,'#ffe9a8'],['des',10,'#fff,#ffe9a8,#ff9ad0'],['orb',5,'#ffe9a8,#fff,#ff9ad0',{p:[151,86],q:[16,6]}]],
 aurelia:[['pol',14,'#fff8d0',{r:[134,0,172,100]}],['des',4,'#fff',{r:[145,74,159,98]}],['pet',5,'#8ab8ff,#fff']],
 roxy:[['des',10,'#fff',{r:[0,24,180,60],l:[.2,.45]}],['con',10,'#e8343a,#fff,#3f66c8,#ffd84a']],
 lumina:[['pol',20,'#ffe9a0,#fff'],['des',5,'#fff',{r:[136,66,168,96]}]],
 cronia:[['pol',14,'#ffe9a8,#c8a0ff'],['des',5,'#ffe9a8']],
 tomo:[['des',9,'#8ff0d0,#ffe9a8,#c8a0ff',{r:[134,46,176,66]}],['pol',11,'#ffe8b0,#c8a0ff']],
 brasa:[['chi',16,'#7ad0ff,#d4f2ff',{p:[104,86],w:4,g:90,v:[-46,-8,-26,6]}],['bra',7,'',{r:[0,110,180,226],l:[3,6]}]],
 flora:[['pet',9,'#ff7aa4,#ffd84a,#c8a0ff'],['pol',9,'#fffbd0'],['mar',2,'#ffb43a,#ff9ac8']],
 confeti:[['con',44,'#ff6a6a,#ffd84a,#6fd08a,#6fb0ff,#c88aff']],
 vesper:[['mur',6,'#120a1c'],['nie',4,'#a890b8']],
 estela:[['met',1,'#ffe9a8'],['des',16,'#fff,#ffe9a8,#c8b0ff'],['pol',8,'#c8b0ff']],
 faro:[['llu',22,'#8fb0d0'],['des',6,'#fff',{r:[92,66,180,106]}]],
 dojo:[['hoj',10,'#7ac06a,#a8d878'],['pol',8,'#fff']],
 girasol:[['pet',7,'#ffc93a,#ffe27a'],['pol',12,'#ffe9a0,#fff'],['mar',2,'#fff,#ff9a4d']],
 disco:[['luz',26,'#ff9ae4,#ffe9a8,#a8f0ff,#c8a0ff'],['des',7,'#fff',{r:[24,10,60,48]}]],
 curita:[['cor',6,'#ff4a5e,#ff9aa4'],['des',4,'#fff']],
 hogaza:[['hum',8,'#fff6e4',{r:[126,66,162,74]}],['pol',8,'#fff6e4'],['bra',6,'',{r:[26,38,60,52]}]],
 cromo:[['llu',36,'#7a88c8'],['bit',9,'#ff8a3d,#6fe8ff']],
 arcana:[['des',9,'#ffe9a8,#c8a0ff'],['pol',9,'#ffe9a8,#c8a0ff'],['orb',5,'#ffe9a8,#fff,#c8a0ff',{p:[152,80],q:[15,5]}]],
 anzuelo:[['des',12,'#fff',{r:[86,64,180,108]}],['chi',10,'#d4f6f8,#fff',{p:[154,102],w:10,g:90,v:[-22,22,-44,-18]}],['gav',1,'#fff']],
 flecha:[['luc',9,'#fbffd0'],['hoj',8,'#8fd36a,#d8c84a']],
 reloja:[['pol',16,'#fff0c0'],['des',5,'#ffe9a8']],
 paleta:[['pet',12,'#ff8a3d,#ffd84a'],['mar',2,'#ff6ad5,#ff8a3d']],
 moka:[['hum',6,'#fff',{r:[121,74,129,82]}],['hum',7,'#fff',{r:[140,72,158,80]}],['pol',6,'#ffe8b8']],
 coral:[['aro',16,'#e4ffff'],['pol',9,'#d8ffff']],
 clic:[['fla',1,'#fff',{p:[150,79],e:3.4}],['pol',12,'#ff9a7a']],
 aguja:[['pol',9,'#ff8ac0,#8fe0c0'],['des',5,'#fff'],['cor',2,'#ff8ac0']],
 chispa:[['chi',26,'#fff,#ffe08a,#ffb04a,#ff8a3d',{p:[158,86],w:2,g:120,v:[-34,44,-62,-10]}],['hum',5,'#8a8ea2',{r:[146,62,160,72],l:[1.5,2.6]}]],
 mariposa:[['mar',7,'#ff9ac8,#8fc8ff,#ffb84a,#c8a0ff'],['pol',10,'#fff,#fff6d0']],
 circa:[['con',14,'#ffc93a,#e8303a,#fff'],['bra',11,'',{r:[134,62,166,92]}],['des',5,'#fff']]
};
/* v=[vx0,vx1,vy0,vy1] px/s · s=[amplitud,ciclos/s] del vaivén · l=[vida0,vida1] s (sin l: cruza la ficha y vuelve a entrar) */
const FHD={bit:{v:[0,0,-16,-6],l:[2,4]},cor:{v:[-2,2,-13,-6],s:[2.5,.5],l:[2.5,4.5]},des:{v:[0,0,0,0],l:[.6,1.5]},hoj:{v:[-13,-5,10,19],s:[5,.45]},cop:{v:[-5,3,12,28],s:[3,.4]},
 aro:{v:[-1,1,-17,-7],s:[1.6,.6]},bra:{v:[-5,5,-28,-12],s:[1.5,.8],l:[.8,2.2]},pol:{v:[-3,3,-5,2],s:[3,.2],l:[3,6]},not:{v:[3,9,-13,-6],s:[2.4,.6],l:[2.5,4.5]},llu:{v:[-34,-26,150,200]},pet:{v:[5,14,10,21],s:[4,.5]},
 ray:{v:[-170,-100,0,0]},luc:{v:[-5,5,-5,3],s:[4,.2],l:[2,5]},hum:{v:[-1,3,-12,-7],s:[1.4,.6],l:[1,2]},are:{v:[-95,-50,-2,5]},mur:{v:[14,26,-1,1],s:[6,.35]},gav:{v:[7,13,0,0],s:[2,.3]},
 con:{v:[-3,3,15,30],s:[2.5,.7]},abe:{v:[-16,16,-2,2],s:[6,.45]},mar:{v:[-10,10,-2,2],s:[6,.4]},nie:{v:[4,10,0,0]},luz:{v:[9,20,0,0]}},
 FHB={not:['..##.','..#.#','..#..','###..','##...'],cor:['##.##','#####','.###.','..#..'],m0:['#..#..#','###.###','..###..'],m1:['..#.#..','.#####.','##.#.##'],g0:['##...##','..###..'],g1:['...#...','###.###'],
 b0:['..w.','k#k#','k#k.'],b1:['.ww.','k#k#','k#k.'],p0:['##.##','##k##','.#k#.'],p1:['.#k#.','.#k#.','..k..']};
const fhR=(a,b)=>a+Math.random()*(b-a);
function fhNew(p,o,S,ini){const v=o.v||[0,0,0,0],r=o.r||[0,0,180,S.h],l=o.l;p.vx=fhR(v[0],v[1]);p.vy=fhR(v[2],v[3]);p.c=S.pal(o);p.f=Math.random()*6.283;p.k=Math.random();p.x=fhR(r[0],r[2]);p.y=fhR(r[1],r[3]);p.L=l?fhR(l[0],l[1]):0;p.t=ini&&l?Math.random()*p.L:0;
 if(!l&&!ini){if(Math.abs(p.vx)>Math.abs(p.vy)*1.5)p.x=p.vx>0?-12:192;else p.y=p.vy>0?-6:S.h+6}
 if(o.w!=null){p.x=o.p[0]+fhR(-o.w,o.w);p.y=o.p[1]+fhR(-2,2);p.t=0;p.L=fhR(.25,.75)}return p}
function fhMk(id,h){if(!FHI[id])(FHI[id]=new Image()).src=fhSrc(id);const S={id,h,t:0,fx:[]};S.pal=o=>o.c[Math.random()*o.c.length|0];
 for(const [k,n,c,q] of FHP[id]||[]){const o=Object.assign({},FHD[k],k==='chi'?{v:[-30,30,-40,-6]}:null,q);o.k=k;o.c=(c||'#fff').split(',');o.e=o.e||3.2;o.nx=k==='met'||k==='tru'||k==='fla'?fhR(.4,o.e*.8):0;
  o.P=k==='met'||k==='tru'||k==='fla'?[]:Array.from({length:n},()=>fhNew({},o,S,1));o.n=n;if(k==='orb')o.P.forEach((p,i)=>p.f=i*6.283/n);S.fx.push(o)}return S}
function fhBit(g,a,x,y,c){for(let j=0;j<a.length;j++)for(let i=0;i<a[j].length;i++){const q=a[j][i];if(q!=='.'){g.fillStyle=q==='k'?'#2a1a24':q==='w'?'#eef8ff':c;g.fillRect(x+i,y+j,1,1)}}}
function fhStep(S,g,dt){const w=S.w,h=S.h,R=(x,y,a,b)=>g.fillRect(Math.round(x),Math.round(y),a,b);S.t+=dt;g.globalAlpha=1;g.clearRect(0,0,w,h);
 const bg=FHI[S.id];if(bg&&bg.complete&&bg.naturalWidth)g.drawImage(bg,0,0);   // el fondo va en el mismo lienzo para que todo caiga en el mismo pixel
 const A=FHA[S.id],im=S.im;if(A&&im&&im.complete&&im.naturalWidth){const f=Math.floor(S.t*8)%A[0];g.drawImage(im,0,f*A[2],180,A[2],0,A[1],180,A[2]);
  if(!S.L)for(const [x,y] of [[0,0],[w-16,0],[0,h-16],[w-16,h-16]])g.clearRect(x,y,17,17)}   // deja ver los adornos dorados de las esquinas
 for(const o of S.fx){const k=o.k;
  if(k==='met'||k==='tru'||k==='fla'){o.nx-=dt;if(o.nx<=0){o.nx=fhR(o.e*.6,o.e*1.4);
     if(k==='met')o.P.push({x:fhR(60,190),y:fhR(-4,22),t:0,L:.8});else if(k==='fla')o.P.push({t:0,L:.42});
     else{const x=fhR(o.x[0],o.x[1]),b=[[x,0]],n=8;let q=x;for(let i=1;i<=n;i++){q+=fhR(-6,6);b.push([q,o.y*i/n])}o.P.push({b,t:0,L:.34,c:S.pal(o)})}}
   o.P=o.P.filter(p=>(p.t+=dt)<p.L);
   for(const p of o.P){const u=p.t/p.L;
    if(k==='met'){const x=p.x-u*70,y=p.y+u*38;for(let i=0;i<16;i++){g.globalAlpha=(1-i/16)*(1-u*u);g.fillStyle=i<2?'#fff':o.c[0];R(x+i*1.84,y-i,2,1)}}
    else if(k==='fla'){g.globalAlpha=.42*(1-u);g.fillStyle='#fff0e4';R(0,0,w,h);g.globalAlpha=1-u;g.fillStyle='#fff';const z=Math.round(22*(1-u));R(o.p[0]-z,o.p[1],z*2+1,1);R(o.p[0],o.p[1]-z,1,z*2+1);R(o.p[0]-3,o.p[1]-3,7,7)}
    else{if(p.t<.09||p.t>.16&&p.t<.2){g.globalAlpha=.28;g.fillStyle='#fff';R(0,0,w,h)}g.globalAlpha=u<.7?1:.5;
     for(const [e,c] of [[1,p.c],[0,'#fffbe8']])for(let i=1;i<p.b.length;i++){const [x0,y0]=p.b[i-1],[x1,y1]=p.b[i],n=Math.max(1,Math.ceil(Math.max(Math.abs(x1-x0),y1-y0)));g.fillStyle=c;for(let q=0;q<=n;q++)R(x0+(x1-x0)*q/n-e,y0+(y1-y0)*q/n,1+2*e,1)}}}
   continue}
  for(const p of o.P){
   if(k==='orb'){const a=p.f+S.t*1.5,x=o.p[0]+Math.cos(a)*o.q[0],y=o.p[1]+Math.sin(a)*o.q[1],b=Math.sin(a)<0;g.globalAlpha=b?.4:1;g.fillStyle=p.c;R(x,y,b?1:2,b?1:2);continue}
   p.t+=dt;if(o.g)p.vy+=o.g*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;
   if(p.L?p.t>=p.L:p.y>h+8||p.y<-8||p.x<-40||p.x>200)fhNew(p,o,S,0);
   const s=o.s,x=p.x+(s&&k!=='mur'&&k!=='gav'&&k!=='abe'&&k!=='mar'?Math.sin(p.f+S.t*6.283*s[1])*s[0]:0),y=p.y+(s&&(k==='mur'||k==='gav'||k==='abe'||k==='mar')?Math.sin(p.f+S.t*6.283*s[1])*s[0]:0),u=p.L?p.t/p.L:0,fd=p.L?Math.min(1,u*5,(1-u)*4):1,fr=Math.floor(p.f*2+S.t*8);
   g.globalAlpha=fd;g.fillStyle=p.c;
   switch(k){
    case'bit':g.globalAlpha=fd*.85;R(x,y,1,p.k<.5?1:3);break;
    case'des':{const z=u<.2||u>.8?0:u<.35||u>.65?1:p.k<.5?2:1;R(x-z,y,z*2+1,1);R(x,y-z,1,z*2+1);if(z){g.fillStyle='#fff';R(x,y,1,1)}break}
    case'hoj':{const q=(fr>>1)%4;if(q===0){R(x,y,3,1);R(x+1,y+1,2,1)}else if(q===1){R(x,y,2,1);R(x+1,y+1,2,1)}else if(q===2){R(x+1,y-1,1,3);R(x,y,1,1)}else{R(x,y+1,2,1);R(x+1,y,2,1)}break}
    case'pet':{const q=(fr>>1)%4;if(q===0){R(x,y,2,1);R(x+1,y+1,1,1)}else if(q===1)R(x,y,1,2);else if(q===2){R(x,y,2,1);R(x,y+1,1,1)}else R(x,y,2,1);break}
    case'cop':{const z=p.k<.55?1:2;R(x,y,z,z);break}
    case'con':(fr>>1)%2?R(x,y,2,1):R(x,y,1,2);break;
    case'aro':{const q=p.k<.35?1:p.k<.75?2:3;if(q===1){R(x-1,y,1,1);R(x+1,y,1,1);R(x,y-1,1,1);R(x,y+1,1,1)}else{const m=q-1;R(x-m,y-q,m*2+1,1);R(x-m,y+q,m*2+1,1);R(x-q,y-m,1,m*2+1);R(x+q,y-m,1,m*2+1);g.fillStyle='#fff';R(x-m+1-(q<3),y-m,1,1)}break}
    case'bra':g.fillStyle=u<.3?'#fff0a8':u<.65?'#ffb04a':'#ff6a2c';R(x,y,p.k<.3&&u<.6?2:1,p.k<.3&&u<.6?2:1);break;
    case'pol':g.globalAlpha=fd*.8;R(x,y,1,1);break;
    case'luc':{const a=fd*(.55+.45*Math.sin(p.f+S.t*5));g.globalAlpha=a*.4;R(x-1,y,3,1);R(x,y-1,1,3);g.globalAlpha=a;R(x,y,1,1);break}
    case'not':case'cor':fhBit(g,FHB[k],Math.round(x),Math.round(y),p.c);break;
    case'llu':g.globalAlpha=.6;R(x+1,y,1,2);R(x,y+2,1,3);break;
    case'ray':{const n=10+p.k*22|0;g.globalAlpha=.65;R(x,y,n,1);g.globalAlpha=.3;R(x+n,y,n*.6|0,1);break}
    case'are':g.globalAlpha=.7;R(x,y,p.k<.4?3:2,1);break;
    case'hum':{const z=1+Math.round(u*2.4);g.globalAlpha=fd*.55;R(x-z/2,y,z+1,z);break}
    case'got':break;
    case'chi':g.globalAlpha=u<.7?1:.6;R(x,y,1,1);if(p.k<.4)R(x-p.vx*.02,y-p.vy*.02,1,1);break;
    case'mur':fhBit(g,(fr>>1)%2?FHB.m0:FHB.m1,Math.round(x),Math.round(y*.42),p.c);break;
    case'gav':fhBit(g,(fr>>2)%2?FHB.g0:FHB.g1,Math.round(x),Math.round(y*.28)+3,p.c);break;
    case'abe':fhBit(g,fr%2?FHB.b0:FHB.b1,Math.round(x),Math.round(y*.5)+4,p.c);break;
    case'mar':fhBit(g,(fr>>1)%3?FHB.p0:FHB.p1,Math.round(x),Math.round(y*.52)+4,p.c);break;
    case'nie':{const n=60+p.k*50|0;g.globalAlpha=.16;for(let i=0;i<4;i++)R(x-20+i*5,y*.5+40+i*2,n-i*10,8-i*4>0?8-i*4:2);break}
    case'luz':{const q=(S.t*.8+p.f)%1;g.globalAlpha=.35+.5*Math.abs(q-.5);R(x,y*.5,2,2);break}
   }}
  if(k==='got')for(const p of o.P){if(p.g==null){p.g=0;p.y=o.r[1]+p.k*(o.r[3]-o.r[1]);p.w=fhR(.2,3)}if((p.w-=dt)<0){p.g+=160*dt;p.z=(p.z||0)+p.g*dt}const y=p.y+(p.z||0);if(y>h){p.z=0;p.g=0;p.w=fhR(.4,3);p.x=fhR(o.r[0],o.r[2])}g.globalAlpha=1;g.fillStyle=p.c;R(p.x,y,2,3);R(p.x,y-2,1,2)}}
 if(S.rod===undefined)S.rod=S.fx.find(o=>o.k==='rod')||null;
 if(S.rod){const q=(S.t/7)%1,x=200-q*230,b=Math.abs(Math.sin(S.t*3.4))*9,y=97-b,a=-S.t*5;g.globalAlpha=1;for(let j=-5;j<=5;j++)for(let i=-5;i<=5;i++){const d=i*i+j*j;if(d<=27){const e=Math.atan2(j,i)+a,z=d>19||Math.abs(Math.sin(e*2.5+Math.sqrt(d)))<.42;if(z){g.fillStyle=d>19?'#6a4424':'#c8945a';R(x+i,y+j,1,1)}}}}
 g.globalAlpha=1}
let FHS=null;
function fhSize(S){const m=mbox,L=m.classList.contains('fhl'),b=L?0:m.clientLeft,s=(m.clientWidth+b*2)/180,w=Math.floor((m.clientWidth+b)/s+.001),h=Math.floor((m.clientHeight+b)/s+.001);S.L=L;if(S.w===w&&S.h===h&&S.s===s&&S.cv.width===w)return;S.w=S.cv.width=w;S.h=S.cv.height=h;S.s=s;const c=S.cv.style;c.width=w*s+'px';c.height=h*s+'px';c.left=c.top=-12-b+'px'}
function fhMov(id){let S=FHS&&FHS.id===id?FHS:null;if(!S){S=FHS=fhMk(id,230);if(FHA[id])(S.im=new Image()).src=`a/fm_${id}.webp`}
 const d=document.createElement('div');d.className='fhw';S.cv=document.createElement('canvas');d.appendChild(S.cv);mbox.prepend(d);const cv=S.cv,g=cv.getContext('2d');let la=performance.now();S.g=g;
 const tk=n=>{if(FHS!==S||S.cv!==cv||!cv.isConnected)return;if(!modal.classList.contains('show'))return;requestAnimationFrame(tk);if(n-la<45)return;const dt=Math.min(.1,(n-la)/1000);la=n;if(S.pa)return;fhSize(S);fhStep(S,g,dt)};
 requestAnimationFrame(tk)}
