/* ===== Limited con su chibi de Cruzada: papel rasgado, abre los ojos y ataca (96x54, un pixel del chibi = un pixel de la escena) =====
   CHJ.draw(g,id,t,im,n): im = a/mini_l.webp, n = lugar en MNI. Al inicio la cámara está cerca (x2) y se aleja al rasgarse */
const CHJ=(()=>{const W=96,H=54,K='#17110a',M={},CX=48,FY=48;let g;
const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const h2=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mx=(c,t,f)=>{const a=h2(c),b=h2(t);return'#'+a.map((v,i)=>Math.round(v+(b[i]-v)*f).toString(16).padStart(2,'0')).join('')},lt=(c,f)=>mx(c,'#ffffff',f);
const P=(c,x,y,w=1,h=1)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};
const Y=(c,p)=>{const ys=p.map(q=>q[1]),a=Math.max(-2,Math.floor(Math.min(...ys))),b=Math.min(H+2,Math.ceil(Math.max(...ys)));for(let y=a;y<b;y++){const X=[];for(let i=0;i<p.length;i++){const[x0,y0]=p[i],[x1,y1]=p[(i+1)%p.length];if((y0<=y+.5)!==(y1<=y+.5))X.push(x0+(y+.5-y0)/(y1-y0)*(x1-x0))}X.sort((m,n)=>m-n);for(let i=0;i+1<X.length;i+=2){const l=Math.round(X[i]),r=Math.round(X[i+1]);if(r>l)P(c,l,y,r-l,1)}}};
const DD={lana:['#5a86d8','#3f66b4','#dcebff','#3f9fe0','lana'],brisa:['#d8424a','#a82834','#ffe4e0','#1f9ae0','aire'],astra:['#16285a','#0d1a40','#d2f4f2','#18b4c4','star'],garra:['#b8622a','#8a4418','#ffe8c4','#f0a01c','tajo'],ovillo:['#8a5cd0','#6a3fae','#f0e4ff','#8f52e0','hilo'],brigid:['#5a68c0','#3f4c9e','#e4e8ff','#7a5cf0','pica']};
/* borde del papel: picos fijos */
const RZ=[0,1].map(q=>{let s=q*977+31;const r=()=>(s=(s*16807+7)%2147483647)/2147483647,p=[];for(let x=0;x<=W+20;x+=3+Math.floor(r()*7))p.push([x,(r()-.5)*7]);return Array.from({length:W+1},(_,x)=>{let i=0;while(i<p.length-2&&p[i+1][0]<=x)i++;const a=p[i],b=p[i+1];return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])})});
const ez=u=>1-Math.pow(1-Math.max(0,Math.min(1,u)),3);
/* cuadro del chibi con el iris de su color; se busca solo en los ojos abiertos (columnas oscuras de 2 pixeles dentro de la cara) */
function cel(id,im,n,f){const k=id+f;if(M[k])return M[k];const c=mk(52,52),q=c.getContext('2d'),z=n*6+f;q.drawImage(im,z%24*52,Math.floor(z/24)*52,52,52,0,0,52,52);
  const D=q.getImageData(0,0,52,52),d=D.data,o=(x,y)=>{const i=(y*52+x)*4;return d[i+3]>99&&d[i]+d[i+1]+d[i+2]<130},I=h2(DD[id][3]),J=h2(lt(DD[id][3],.45)),V=[];
  if(f===0||f===1||f===4)for(let y=20;y<34;y++)for(let x=18;x<38;x++)if(o(x,y)&&o(x+1,y)&&o(x,y+1)&&o(x+1,y+1)&&!o(x-1,y+1)&&!o(x+2,y+1)&&!o(x,y+3)&&o(x,y+2)&&o(x+1,y+2))V.push([x,y]);
  for(const[x,y]of V)for(let j=1;j<3;j++)for(let i=0;i<2;i++){const C=j===2?J:I,p=((y+j)*52+x+i)*4;d[p]=C[0];d[p+1]=C[1];d[p+2]=C[2]}
  q.putImageData(D,0,0);return M[k]=c}
function fondo(id){const k=id+'f';if(M[k])return M[k];const[a,b]=DD[id],c=mk(),o=g;g=c.getContext('2d');P(a,0,0,W,H);for(let y=1;y<H;y+=4)for(let x=(y>>2)%2*2;x<W;x+=4){const d=Math.abs(y-(33-x*.13))-11;if(d>0)P(b,x,y,d>16?3:d>7?2:1,d>16?2:d>7?2:1)}
  for(const[x,y,s]of[[6,8,1],[88,6,-1],[12,50,-1],[84,47,1]]){Y(K,[[x,y],[x+7*s,y-4],[x+4*s,y+4]]);Y('#ffffff',[[x+9*s,y+1],[x+13*s,y-2],[x+10*s,y+3]])}g=o;return M[k]=c}
const br=(x,y,s,c)=>{x=Math.round(x);y=Math.round(y);for(let i=0;i<=s;i++){const w=i<s*.35&&s>5?3:1,k=(w-1)/2;P(c,x-i,y-k,1,w);P(c,x+i,y-k,1,w);if(i<=s*.7){P(c,x-k,y-i,w,1);P(c,x-k,y+i,w,1)}}};
/* efecto propio de cada una alrededor, u = 0..1 del ataque */
function fx(id,u,c){const T=(a,b,r,w,cl,ry=.75)=>{for(let i=0;i<=40;i++){const q=a+(b-a)*i/40,z=Math.max(1,w*Math.sin(Math.PI*i/40));P(cl,CX+Math.cos(q)*r-z/2,30+Math.sin(q)*r*ry-z/2,z,z)}},e=ez(u*1.6),f=u>.6?(u-.6)/.4:0,k=DD[id][4];
  if(k==='tajo'){T(-2.6,-2.6+3.6*e,34,7*(1-f),'#ff9a2e');T(-2.5,-2.5+3.4*e,34,3.5*(1-f),'#fff3b0')}
  else if(k==='aire'){for(let j=0;j<3;j++){const s=u*9+j*2.1;T(s,s+2.2,25+j*6,2.6*(1-f),j%2?'#ffffff':'#7fd8f4',.5)}}
  else if(k==='star')for(let j=0;j<8;j++){const a=j/8*6.283+u*1.5,r=14+26*e;br(CX+Math.cos(a)*r*1.3,29+Math.sin(a)*r*.72,(j%2?3:5)*(1-f),j%2?'#fff0a0':'#5ff0e8')}
  else if(k==='pica')for(let j=0;j<5;j++){const y=13+j*8,x=56+e*30-(j%2)*9,l=26*(1-f);P('#b8a4ff',x-l,y,l,2);P('#ffffff',x-l*.6,y,l*.7,1);if(f<.6)br(x+2,y,3,'#ffffff')}
  else if(k==='hilo'){for(let i=0;i<150;i++){const q=i/150;if(q>e*1.05||q<f)continue;const x=q*W,y=28+Math.sin(q*13+u*3)*14;P('#b0325e',x,y+1,2,1);P('#ff6a9c',x,y,2,1)}}
  else for(let j=0;j<9;j++){const a=j/9*6.283+.3,r=12+28*e,x=CX+Math.cos(a)*r*1.3,y=30+Math.sin(a)*r*.68-Math.sin(u*3.14)*6,s=f>.5?1:2+j%2*2;P('#8fa6d4',x-s-1,y-s+1,s*2+2,s*2-1);P('#8fa6d4',x-s,y-s,s*2,s*2+1);P('#ffffff',x-s,y-s+1,s*2,s*2-1);if(s>1)P('#ffffff',x-s+1,y-s,s*2-2,1)}}
function draw(G,id,t,im,n){const D=DD[id],o=g;g=G;g.imageSmoothingEnabled=false;g.drawImage(fondo(id),0,0);
  const op=ez(t/.35),r2=ez((t-.75)/.3),hw=op*9+r2*15.5,wide=t>=.8,lp=t<2.4?-1:(t-2.4)%4,atk=t>=.95&&t<1.75?(t-.95)/.8:lp>=2.6&&lp<3.4?(lp-2.6)/.8:-1;
  let f=t<.95?2:atk>=0?(atk<.75?4:3):Math.floor(t*1.8)%2;if(atk<0&&t>=1.75&&t%2.7<.13)f=2;
  const L=mk(),q=L.getContext('2d');g=q;q.imageSmoothingEnabled=false;P(D[2],0,0,W,H);const R=Math.floor(t*10)%3;for(let i=0;i<34;i++){const a=i/34*6.283+R*.06+(i*7%5)*.03,r=30+(i*29%17);Y(i%3?mx(D[2],D[0],.4):K,[[CX+Math.cos(a)*r*1.3,28+Math.sin(a)*r],[CX+Math.cos(a-.02)*130,36+Math.sin(a-.02)*130],[CX+Math.cos(a+.02)*130,36+Math.sin(a+.02)*130]])}
  const c=cel(id,im,n,f),jy=atk>=0?-Math.round(Math.sin(Math.min(1,atk/.6)*Math.PI)*5):0;
  if(!wide)q.drawImage(c,CX-52-2,27-56,104,104);else{P(mx(D[2],D[0],.55),CX-17,FY-1,34,2);P(mx(D[2],D[0],.55),CX-14,FY-2,28,4);if(atk>=0&&id!=='brigid')fx(id,atk,D);q.drawImage(c,CX-26,FY-45+jy);if(atk>=0&&id==='brigid')fx(id,atk,D)}
  const cy=x=>33-x*.13+(1-r2),N=mk(),m=N.getContext('2d'),ed=(x,s)=>Math.round(cy(x)+s*hw+RZ[s<0?0:1][x]*Math.min(1,op)*(1-.35*r2));for(let x=0;x<W;x++){const a=ed(x,-1),b=ed(x,1);if(b>a)m.fillRect(x,a,1,b-a)}m.globalCompositeOperation='source-in';m.drawImage(L,0,0);
  g=G;const sh=t>=.95&&t<1.2?Math.round(Math.sin(t*95)):0;if(op>.02)for(let x=0;x<W;x++){const a=ed(x,-1),b=ed(x,1),w=2+Math.round(Math.abs(RZ[1][W-x])*.5),v=2+Math.round(Math.abs(RZ[0][W-x])*.5);P(K,x,a-w-1,1,w+1);P('#ffffff',x,a-w,1,w);P(K,x,b,1,v+1);P('#ffffff',x,b,1,v)}g.drawImage(N,sh,0);
  /* destello al abrir los ojos */
  if(t>=.95&&t<1.35){const s=Math.sin((t-.95)/.4*Math.PI),y=FY-45+27+jy;P(lt(D[3],.5),0,y,W,s>.6?2:1);for(const e of[-3,5]){br(CX+e,y,4+15*s,lt(D[3],.4));br(CX+e,y,2+10*s,'#ffffff')}}
  if(t>1.2)for(let i=0;i<9;i++){const u=(t*(.2+i%4*.05)+i*.137)%1,x=(i*29.7+Math.sin(t*1.3+i)*3)%W,y=H*(1-u);if(Math.sin(u*Math.PI)>.35)i%3?P(i%2?lt(D[3],.35):'#ffffff',x,y):br(x,y,1,'#ffffff')}g=o}
return{draw,W,H,ids:Object.keys(DD),col:id=>DD[id][0]}})();
