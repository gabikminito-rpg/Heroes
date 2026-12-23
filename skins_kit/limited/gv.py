"""gv.py id skin "Nombre del video" durA durS durU | ficha y Vestidor + pelea, y hoja de cuadros"""
from twb import *
import subprocess,sys
ID,SK,NOM=sys.argv[1:4];DA,DS,DU=[float(x) for x in sys.argv[4:7]];MZ=len(sys.argv)>7
F=20;ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(F),'-i','-','-vf','scale=720:-2:flags=neighbor','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast','-movflags','+faststart',f'/tmp/t/{NOM}.mp4'],stdin=subprocess.PIPE);K=[];K2=[]
OC='#toast,#tut,#tuto{display:none!important}'
with sync_playwright() as p:
    b,pg,er,bad=abre(p);pg.clock.install()
    def g(s,q=0,clip=None,L=K):
        for i in range(int(s*F)):
            pg.clock.run_for(1000//F);j=pg.screenshot(type='jpeg',quality=92,clip=clip);ff.stdin.write(j)
            if q and i%q==0:L.append(Image.open(io.BytesIO(j)).convert('RGB').resize((240,240)))
    V={'x':20,'y':138,'width':350,'height':350}
    ini(pg,20,(ID,'pip','nori'),40,1);pg.evaluate("([i])=>{const s=__t.s;s.d7=1;s.skn={};__t.ev('vestidor(\"'+i+'\")')}",[ID]);pg.add_style_tag(content=OC);pg.clock.run_for(800);pg.wait_for_timeout(1200);pg.clock.pause_at(pg.evaluate("Date.now()")+300)
    g(1.2,12,V);pg.evaluate("k=>__t.ev('vsPick(\"'+k+'\")')",SK)
    for _ in range(12):pg.clock.run_for(50);pg.wait_for_timeout(60);ff.stdin.write(pg.screenshot(type='jpeg',quality=92,clip=V))
    pg.wait_for_timeout(1200);g(2.4,16,V);TX=foto(pg)
    for m,s in((1,DA),(2,DS),(3,DU)):pg.evaluate("m=>__t.ev('vsGo('+m+')')",m);pg.clock.run_for(50);pg.wait_for_timeout(1100);g(s,8,V)
    B={'x':0,'y':252,'width':390,'height':390}
    ini(pg,20,(ID,'pip','nori'),40,1);pg.evaluate("([i,k])=>{const s=__t.s;s.skn={[i]:k};s.d7=1;__t.ev('skinApply(\"'+i+'\")');__t.buildSkills();__t.ev('heroCard(\"'+i+'\")')}",[ID,SK]);pg.add_style_tag(content=OC);pg.clock.run_for(900);pg.wait_for_timeout(900);pg.clock.run_for(300);C1=foto(pg)
    ini(pg,20,(ID,'pip','nori'),40,1);pg.evaluate("([i,k])=>{const s=__t.s;s.skn={[i]:k};s.d7=1;__t.ev('skinApply(\"'+i+'\")');__t.buildSkills();s.stage=14;__t.startBoss()}",[ID,SK]);pg.add_style_tag(content=OC);pg.clock.run_for(4200);pg.wait_for_timeout(2500);pg.clock.run_for(300)
    for k,s in(('atk',DA-.2),('sk',DS-.2),('ult',DU)):
        pg.evaluate("([k,i])=>{for(const e of __t.foes())e.hp=e.max=1e12;__t.ev('TB.ph=\"hero\"');__t.ev('TB.cur=\"'+i+'\"');__t.ev('TB.cd={}');__t.ev('TB.uc.'+i+'=3');__t.ev('tbDo(\"'+k+'\")')}",[k,ID]);pg.clock.run_for(50);pg.wait_for_timeout(900);g(s,8,B,K2)
    print('errores:',er[:3],list(bad)[:3]);b.close()
ff.stdin.close();ff.wait();tira(K,f'/tmp/t/gv1.png',10);tira(K2,f'/tmp/t/gv2.png',10);tira([TX,C1],'/tmp/t/gv3.png')
