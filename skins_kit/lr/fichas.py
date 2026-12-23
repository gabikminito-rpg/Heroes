import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
M={'templo':'atena_buho','jade':'lubu_jade','farol':'kagura_farol','muro':'lienza_neon'};A={'templo':'plumas','jade':'jade','farol':'confeti','muro':'gotitas'}
X=r'''(g,k)=>{const D=(x,y,w,h,c)=>vR(g,x,y,w,h,c);
 if(k==='templo'){for(let y=132;y<318;y+=62)for(const x of[14,166])if(1){vDisc(g,x,y+30,9,'#0a0c28',4);vDisc(g,x,y+29,8,'#a8b8ea',3);D(x-4,y+6,9,22,'#0a0c28');D(x-3,y+6,7,21,'#c6d2f6');D(x-3,y+6,2,21,'#eef3ff');D(x-6,y+3,13,4,'#0a0c28');D(x-5,y+4,11,2,'#ffd45a');vDisc(g,x,y-1,4,'#5cc8ff',5);vDisc(g,x,y,2,'#eaffff',3)}
  for(let i=0;i<3;i++){const y=172+i*56;vRing(g,90,y,15,'#ffd45a',5);vDisc(g,90,y,9,'#ffe9a8',3);vDisc(g,94,y-1,8,'#141a58',2)}for(let i=0;i<18;i++){const x=20+vRnd(i)*140,y=130+vRnd(i+7)*180;D(x,y,3,1,i%2?'#c8d8ff':'#8a9cf0');D(x+3,y-1,1,1,'#fff')}}
 if(k==='jade'){for(let y=126;y<318;y+=48)for(const x of[13,167]){D(x-3,y+8,7,22,'#08110f');D(x-2,y+9,5,20,'#c8362e');D(x-2,y+9,1,20,'#f0665a');D(x-5,y+5,11,4,'#08110f');D(x-4,y+6,9,2,'#ffd45a');D(x-6,y+29,13,4,'#08110f');D(x-5,y+30,11,2,'#ffd45a');vDisc(g,x,y,4,'#1fae7a',6);vDisc(g,x,y+1,2,'#a8ffd0',4)}
  for(let i=0;i<3;i++){const y=172+i*56;for(let q=0;q<3;q++)vRing(g,90,y,18-q*6,q&1?'#ffd45a':'#5fe8a8',6-q*2)}}
 if(k==='farol'){const C=[['#c42a30','#ff5a3e','#ffe9a0'],['#c46a10','#ffb02e','#fff6c8'],['#9a2a86','#f060bc','#ffe0f4'],['#1c6ab8','#48b8f0','#e4faff']];for(const x of[10,170]){D(x,122,1,196,'#17110a');for(let i=0;i<8;i++){g.globalAlpha=.18;vDisc(g,x,134+i*25,11,'#ffb648');g.globalAlpha=1;vFarol(g,x,134+i*25,6,C[(i+(x>90?2:0))&3],1)}}for(let i=0;i<34;i++){const x=24+vRnd(i+3)*132,y=118+vRnd(i+11)*194;D(x,y,i%2?2:1,1,['#ff5a3e','#ffd23f','#f060bc','#48b8f0'][i&3])}}
 if(k==='muro'){for(const[x,y,r,q]of[[30,168,19,'#38e2e8'],[150,192,21,'#ff4fb0'],[48,232,16,'#9cff3a'],[140,268,20,'#38e2e8'],[26,290,18,'#ff4fb0'],[96,300,14,'#9cff3a']]){const h=Math.round(r*.4);vDisc(g,x,y+1,r+1,'#17110a',h+1);vDisc(g,x,y,r,q,h);for(let i=0;i<6;i++){const a=i*1.05+x;vDisc(g,x+Math.cos(a)*(r+5),y+Math.sin(a)*(h+4),2,q)}D(x-r*.5,y-h*.5,r*.6,2,'#fff')}const K=['#ff4fb0','#9cff3a','#38e2e8','#ffd23f','#a06cff'];for(let i=0;i<16;i++)for(const x of[0,172]){D(x,112+i*13,8,12,'#17110a');D(x+1,113+i*13,6,10,K[(i+(x?2:0))%5]);D(x+1,113+i*13,6,2,'#ffffff88')}}}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=390,height=844));E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.goto('http://127.0.0.1:8767/_t.html');g.wait_for_timeout(2000)
    o=Image.new('RGB',(180*8,143*2*2+280*1),(0,0,0));im=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
    for i,(k,f) in enumerate(M.items()):
        for j,t in enumerate((1.3,4.9)):
            u=g.evaluate("([k,a,t])=>__t.ev(`(()=>{const c=document.createElement('canvas');c.width=180;c.height=143;const G=c.getContext('2d');VBG.${k}.f(G,180,143);VBG.${k}.a(G,180,143,${t});VAN.${a}(G,180,143,${t});return c.toDataURL()})()`)",[k,A[k],t]);o.paste(im(u).resize((360,286),0),(i%2*720+j*360,i//2*286))
        u=g.evaluate("k=>__t.ev(`(()=>{const c=document.createElement('canvas');c.width=180;c.height=318;const G=c.getContext('2d');VBG.${k}.f(G,180,318);(${X})(G,'${k}');return c.toDataURL()})()`)".replace('${X}',X),k);q=im(u).crop((0,38,180,318));q.save(f'/home/claude/heroes/a/fh_{f}.webp',lossless=True);o.paste(q,(i*190,572))
    o.save('/tmp/sk/q.png');print(E,o.size);b.close()
