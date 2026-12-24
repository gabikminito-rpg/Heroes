import base64,glob,json
css=open('f.css').read()
ic={f[2:-4]:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in glob.glob('i_*.png')}
RC=['#8fa3b0','#4fae68','#3f8fe0','#f0a81c','#e2405a']
def I(k,w,st=''):return f'<img src="{ic[k]}" style="width:{w}px;height:{w}px;image-rendering:pixelated;{st}">'
def rider(h,st=''):
    k=h/187;return f'<div style="width:{round(134*k)}px;height:{h}px;background:url(a/3123512b6d.webp) {-15*k}px {-2*k}px/{6084*k}px {191*k}px no-repeat;{st}"></div>'
B='box-sizing:border-box;'
P=[('sam_w','Katana de luna',4,12,'Ataque +64%'),('sam_h','Kabuto',3,9,'Vida +22%'),('sam_c','Armadura',3,9,'Aguante +12%'),('rock_g','Guantes rockeros',2,6,'Crítico +8%'),('rock_b','Botas de concierto',2,6,'Rapidez +9'),('sam_a','Abanico',4,12,'Jefes +30%')]
SN=['Arma','Casco','Traje','Guantes','Botas','Accesorio']
def btn(t,c='#ffd23f',st='',tc='#17110a'):return f'<div class="b" style="background:{c};color:{tc};{st}">{t}</div>'
def atras(st=''):return f'<div class="b" style="position:absolute;left:12px;top:12px;width:38px;padding:0;height:36px;font-size:20px;z-index:9;{st}">‹</div>'
def pie(t,n):return ''
X={}
# 1 -------- PROBADOR
def sl1(i,x,y):
    k,n,r,l,s=P[i];return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:84px;text-align:center"><div style="{B}width:66px;height:66px;margin:auto;border:3px solid #17110a;border-radius:14px;background:{RC[r]};box-shadow:inset 0 0 0 3px #ffffff55,0 4px 0 #17110a;display:grid;place-items:center;position:relative">{I(k,48)}<i class="lv">+{l}</i></div><div class="f" style="font-size:12px;margin-top:6px;color:#fff;text-shadow:0 1px 0 #17110a,0 0 3px #17110a">{s}</div></div>'''
inv=[('mag_h',3,3),('nin_g',3,0),('pir_c',2,4),('nin_b',2,0),('mag_a',2,2),('pir_h',1,0),('mag_g',1,0),('nin_a',1,1)]
def pz(k,r,l,w=58,x=''):return f'<div style="{B}width:{w}px;height:{w}px;border:3px solid #17110a;border-radius:12px;background:{RC[r]};box-shadow:inset 0 0 0 2px #ffffff44;display:grid;place-items:center;position:relative;flex:none">{I(k,48 if w>54 else 24 if w<44 else 48)}{f"<i class=lv>+{l}</i>" if l else ""}{x}</div>'
flecha='<i style="position:absolute;right:-6px;top:-8px;background:#3fbf5a;border:2px solid #17110a;border-radius:8px;color:#fff;font:700 11px Fredoka;padding:0 4px">▲</i>'
X['1. El probador']=f'''<div style="position:absolute;inset:0;background:#7a2348"></div>
<div style="position:absolute;inset:0 0 260px 0;background:repeating-linear-gradient(90deg,#8f2b55 0 22px,#7a2348 22px 44px)"></div>
<div style="position:absolute;left:92px;top:66px;width:176px;height:330px;border:5px solid #17110a;border-radius:90px 90px 12px 12px;background:linear-gradient(160deg,#dff4ff 0 30%,#bfe4f7 30% 48%,#dff4ff 48% 60%,#a9d6ee 60%);box-shadow:0 0 0 6px #ffd23f,0 0 0 9px #17110a"></div>
<div style="position:absolute;left:97px;top:358px;width:176px;height:36px;background:#c9956a;border-top:3px solid #17110a"></div>
{rider(187,'position:absolute;left:113px;top:190px')}
<div class="l" style="position:absolute;left:0;right:0;top:92px;text-align:center;font-size:24px">Rider</div><div class="f" style="position:absolute;left:0;right:0;top:122px;text-align:center;font-size:14px;color:#17110a">Poder <b style="font-size:17px">219K</b></div>
{sl1(0,2,74)}{sl1(1,2,176)}{sl1(2,2,278)}{sl1(3,274,74)}{sl1(4,274,176)}{sl1(5,274,278)}
<div class="w l" style="position:absolute;left:58px;top:14px;font-size:24px">El probador</div>
{btn('Equipar lo mejor','#ffd23f','position:absolute;right:12px;top:12px;height:36px;font-size:13px;padding:0 10px')}
<div style="{B}position:absolute;left:0;right:0;top:412px;bottom:0;background:#fff3dc;border-top:5px solid #17110a;border-radius:22px 22px 0 0;padding:12px 12px">
<div style="display:flex;gap:8px"><div class="set" style="background:#c0283a"><b>Samurái 4 de 6</b><span>Primer golpe +40%</span></div><div class="set" style="background:#443a58"><b>Rockera 2 de 6</b><span>Ultimate más rápida</span></div></div>
<div style="display:flex;gap:5px;margin:10px 0 8px">{''.join(f'<div class="tab" style="{"background:#17110a;color:#fff" if i==1 else ""}">{t}</div>' for i,t in enumerate(['Arma','Casco','Traje','Guantes','Botas','Accs.']))}</div>
<div style="display:flex;gap:7px">{pz('mag_h',3,3,x=flecha)}{pz('pir_h',2,0)}{pz('nin_h',2,4)}{pz('rock_h',1,0)}{pz('mag_h',0,0)}</div>
<div style="{B}margin-top:10px;background:#fff;border:3px solid #17110a;border-radius:14px;padding:8px 10px;display:flex;align-items:center;gap:10px"><div class="f" style="flex:1;font-size:13px;line-height:1.25"><b style="font-size:15px">Sombrero de bruja +3</b><br>Vida +26% <b style="color:#1f9a45">▲4</b><br>Crítico +3%, Rapidez +2</div>{btn('Poner','#3fbf5a','height:40px;font-size:16px','#fff')}</div></div>{atras()}'''
# 2 -------- MALETA
def hue(i,x,y,w,h):
    k,n,r,l,s=P[i];return f'''<div style="{B}position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;background:#3c2a52;box-shadow:inset 0 5px 0 #281a3a,0 0 0 3px {RC[r]};display:flex;flex-direction:column;align-items:center;justify-content:center">{I(k,72)}<i class="lv" style="right:6px;bottom:auto;top:5px">+{l}</i><div class="f" style="font-size:12px;color:#fff;line-height:1.1;margin-top:3px">{s}</div></div>'''
X['2. La maleta']=f'''<div style="position:absolute;inset:0;background:#4aa8a0"></div><div style="position:absolute;inset:0;background:repeating-linear-gradient(45deg,#ffffff12 0 14px,transparent 14px 28px)"></div>
<div style="{B}position:absolute;left:12px;right:12px;top:58px;height:216px;background:#b5522e;border:5px solid #17110a;border-radius:22px 22px 6px 6px"></div>
<div style="{B}position:absolute;left:24px;right:24px;top:70px;height:192px;background:#f4d9a6;border:3px solid #17110a;border-radius:12px;background-image:radial-gradient(#e6c184 2px,transparent 2px);background-size:16px 16px"></div>
<div style="{B}position:absolute;left:36px;top:78px;width:132px;height:176px;background:#fff;border:3px solid #17110a;transform:rotate(-4deg);padding:7px"><div style="height:128px;background:#ffb3c4;overflow:hidden;position:relative">{rider(187,'position:absolute;left:-10px;top:4px')}</div><div class="l" style="text-align:center;font-size:19px;margin-top:3px">Rider</div></div>
<div class="f" style="position:absolute;left:184px;top:82px;width:140px;font-size:14px;line-height:1.35;color:#17110a"><span style="font-size:12px;color:#8a5a30">Poder</span><br><b class="l" style="font-size:28px">219K</b><br>Ataque +64%<br>Vida +22%<br>Rapidez 121</div>
<div class="stk" style="left:178px;top:200px;background:#c0283a;transform:rotate(3deg)">Samurái 4/6</div><div class="stk" style="left:188px;top:229px;background:#443a58;transform:rotate(-3deg)">Rockera 2/6</div>
<div style="{B}position:absolute;left:12px;right:12px;top:274px;height:256px;background:#b5522e;border:5px solid #17110a;border-radius:6px 6px 22px 22px"></div>
<div style="{B}position:absolute;left:24px;right:24px;top:284px;height:232px;background:#5a4276;border:3px solid #17110a;border-radius:10px"></div>
{hue(0,33,293,93,102)}{hue(1,134,293,93,102)}{hue(2,235,293,93,102)}{hue(3,33,405,93,102)}{hue(4,134,405,93,102)}{hue(5,235,405,93,102)}
<div style="position:absolute;left:68px;top:266px;width:34px;height:22px;background:#ffd23f;border:3px solid #17110a;border-radius:5px"></div><div style="position:absolute;right:68px;top:266px;width:34px;height:22px;background:#ffd23f;border:3px solid #17110a;border-radius:5px"></div>
<div class="w l" style="position:absolute;left:58px;top:14px;font-size:24px">Maleta de Rider</div>
<div style="{B}position:absolute;left:12px;right:12px;top:544px;height:92px;background:#fff3dc;border:4px solid #17110a;border-radius:16px;padding:12px 10px;display:flex;gap:7px;overflow:hidden">{''.join(pz(*q) for q in inv[:6])}</div>
<div style="position:absolute;left:12px;right:12px;bottom:14px;display:flex;gap:10px">{btn('Vaciar','#fff3dc','width:90px;height:46px')}{btn('Empacar lo mejor','#ffd23f','flex:1;height:46px;font-size:18px')}</div>{atras()}'''
# 3 -------- TENDEDERO
def pin(i,x,y,rot):
    k,n,r,l,s=P[i];return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:100px;text-align:center;transform:rotate({rot}deg);transform-origin:50% 0"><div style="position:relative;display:inline-block">{I(k,72)}<div class="pz" style="left:14px;background:{RC[r]}"></div><div class="pz" style="right:14px;background:{RC[r]}"></div></div><div style="{B}display:inline-block;margin-top:-2px;background:#fff;border:2.5px solid #17110a;border-radius:8px;padding:1px 6px;font:700 11.5px Fredoka;color:#17110a;line-height:1.15;border-bottom:5px solid {RC[r]}">{s}<br><b style="font-size:12px">+{l}</b></div></div>'''
nub=lambda x,y,w:f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w*.32}px;background:#fff;border-radius:99px;box-shadow:{w*.2}px -{w*.14}px 0 -2px #fff"></div>'
X['3. El tendedero']=f'''<div style="position:absolute;inset:0;background:linear-gradient(#58b8f0 0 45%,#a8e0fa 45% 66%,#6cc05a 66%)"></div>{nub(24,96,70)}{nub(250,268,80)}{nub(150,60,54)}
<div style="position:absolute;left:0;right:0;top:474px;bottom:0;background:#5aa84a"></div>
<div style="position:absolute;left:8px;top:80px;width:11px;height:420px;background:#8a5a30;border:3px solid #17110a"></div><div style="position:absolute;right:8px;top:80px;width:11px;height:420px;background:#8a5a30;border:3px solid #17110a"></div>
<svg style="position:absolute;left:0;top:0" width="360" height="500"><path d="M16 104 Q180 128 344 104" fill="none" stroke="#17110a" stroke-width="4"/><path d="M16 250 Q180 274 344 250" fill="none" stroke="#17110a" stroke-width="4"/></svg>
{pin(0,22,104,-3)}{pin(1,130,111,1)}{pin(2,238,105,3)}{pin(3,22,250,2)}{pin(4,130,257,-1)}{pin(5,238,251,-3)}
<div class="w l" style="position:absolute;left:58px;top:14px;font-size:24px">El tendedero</div><div style="position:absolute;right:12px;top:14px" class="f w"><b style="font-size:17px">219K</b> poder</div>
{rider(187,'position:absolute;left:14px;top:404px')}
<div style="{B}position:absolute;left:146px;right:12px;top:408px;background:#fff3dc;border:3px solid #17110a;border-radius:14px;padding:8px 10px" class="f"><div style="font-size:14px;font-weight:700">Samurái 4 de 6</div>{'<div class="bar"><i style="width:66%;background:#c0283a"></i></div>'}<div style="font-size:12.5px">Primer golpe +40%</div><div style="font-size:14px;font-weight:700;margin-top:6px">Rockera 2 de 6</div>{'<div class="bar"><i style="width:33%;background:#5a4c74"></i></div>'}<div style="font-size:12.5px">Ultimate más rápida</div></div>
<div style="position:absolute;left:146px;right:12px;top:542px">{btn('Tender lo mejor','#ffd23f','height:44px;font-size:17px')}</div>
<div style="{B}position:absolute;left:12px;right:12px;bottom:14px;height:98px;background:repeating-linear-gradient(0deg,#d9a860 0 10px,#c08a44 10px 20px);border:4px solid #17110a;border-radius:10px 10px 26px 26px"></div>
<div style="position:absolute;left:26px;right:26px;bottom:38px;display:flex;gap:6px;overflow:hidden">{''.join(pz(*q) for q in inv[:5])}</div>
<div class="b" style="position:absolute;left:112px;bottom:100px;height:24px;font-size:12px;padding:0 10px;background:#fff">Cesto: 34 piezas</div>{atras()}'''
# 4 -------- CAJA DE COLECCION
def bur(i,x,y):
    k,n,r,l,s=P[i];return f'''<div style="{B}position:absolute;left:{x}px;top:{y}px;width:88px;height:98px;border-radius:18px;border:3px solid #17110a;background:linear-gradient(135deg,#ffffff 0 18%,{RC[r]}66 18% 30%,#ffffffcc 30% 40%,{RC[r]}55 40%);display:flex;flex-direction:column;align-items:center;justify-content:center">{I(k,48,'margin-top:4px')}<i class="lv" style="right:5px;top:4px;bottom:auto">+{l}</i><div class="f" style="font-size:11px;line-height:1.1;margin-top:4px;color:#17110a;font-weight:700">{s}</div></div>'''
X['4. Figura de colección']=f'''<div style="position:absolute;inset:0;background:#ffcf3f"></div><div style="position:absolute;inset:0;background:conic-gradient(from 0deg at 50% 45%,{','.join(f'#ffcf3f {a}deg {a+10}deg,#ffba1c {a+10}deg {a+20}deg' for a in range(0,360,20))})"></div>
<div style="{B}position:absolute;left:14px;right:14px;top:56px;height:500px;background:#e2405a;border:5px solid #17110a;border-radius:18px"></div>
<div style="position:absolute;left:150px;top:62px;width:60px;height:15px;background:#ffcf3f;border:4px solid #17110a;border-radius:12px"></div>
<div class="w l" style="position:absolute;left:30px;top:86px;font-size:38px;line-height:1">RIDER</div><div class="f w" style="position:absolute;left:32px;top:124px;font-size:13px">Edición Samurái. Incluye 6 piezas.</div>
<div class="l" style="position:absolute;right:26px;top:88px;background:#ffd23f;border:3px solid #17110a;border-radius:50%;width:62px;height:62px;display:grid;place-items:center;text-align:center;font-size:18px;line-height:.95;transform:rotate(10deg)"><div>219K<div style="font-size:11px">poder</div></div></div>
<div style="{B}position:absolute;left:24px;right:24px;top:156px;height:324px;background:#8fd8f4;border:3px solid #17110a;border-radius:14px"></div>
<div style="{B}position:absolute;left:125px;top:166px;width:110px;height:304px;border:3px solid #17110a;border-radius:50px;background:linear-gradient(120deg,#ffffffd9 0 14%,#ffffff55 14% 22%,#ffffff99 22% 28%,#ffffff33 28%)"></div>
{rider(187,'position:absolute;left:113px;top:232px')}
{bur(0,32,166)}{bur(1,32,270)}{bur(2,32,374)}{bur(3,240,166)}{bur(4,240,270)}{bur(5,240,374)}
<div style="position:absolute;left:28px;right:28px;top:490px;display:flex;gap:8px"><div class="set" style="background:#8a1626"><b>Samurái 4 de 6</b><span>Primer golpe +40%</span></div><div class="set" style="background:#443a58"><b>Rockera 2 de 6</b><span>Ultimate más rápida</span></div></div>
<div class="f" style="position:absolute;left:18px;top:566px;font-size:14px;font-weight:700">Piezas sueltas</div>
<div style="position:absolute;left:14px;right:0;top:588px;display:flex;gap:7px;overflow:hidden;padding-top:0">{''.join(pz(*q) for q in inv[:6])}</div>
<div style="position:absolute;left:14px;right:14px;bottom:12px;display:flex;gap:10px">{btn('Quitar todo','#fff3dc','width:112px;height:44px')}{btn('Armar lo mejor','#3fbf5a','flex:1;height:44px;font-size:18px','#fff')}</div>
<div class="l" style="position:absolute;left:58px;top:14px;font-size:24px">Figura de colección</div>{atras()}'''
# 5 -------- TALLER
def gan(i,x,y,sel=0):
    k,n,r,l,s=P[i];return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:76px;text-align:center"><div style="width:14px;height:8px;border:3px solid #17110a;border-bottom:0;border-radius:8px 8px 0 0;margin:auto;background:#cfd6e4"></div><div style="{B}width:68px;height:62px;margin:auto;border-radius:12px;display:grid;place-items:center;{'background:#ffd23f;border:3px solid #17110a' if sel else 'background:#ffffff40;border:3px solid '+RC[r]}">{I(k,48)}</div><div style="display:inline-block;margin-top:-7px;position:relative;background:{RC[r]};border:2px solid #17110a;border-radius:7px;color:#fff;font:700 12px Fredoka;padding:0 6px;text-shadow:0 1px 0 #17110a">+{l}</div></div>'''
def sub(a,b,n):return f'<div style="display:flex;justify-content:space-between;font-size:13.5px;border-bottom:1.5px dashed #d8b98a;padding:2px 0"><span>{a}</span><b>{b}{n}</b></div>'
up=lambda t:f' <span style="color:#1f9a45">{t}</span>'
X['5. El taller']=f'''<div style="position:absolute;inset:0;background:#d8a868;background-image:radial-gradient(#b5834a 2.5px,transparent 3px);background-size:18px 18px"></div>
<div style="{B}position:absolute;left:0;right:0;top:0;height:56px;background:#17110a"></div><div class="w l" style="position:absolute;left:58px;top:14px;font-size:24px">El taller</div><div class="f" style="position:absolute;right:12px;top:18px;color:#ffd23f;font-size:15px;font-weight:700">1,240 piezas</div>
<div style="{B}position:absolute;left:10px;top:66px;width:112px;height:176px;background:#fff3dc;border:4px solid #17110a;border-radius:14px;overflow:hidden">{rider(140,'position:absolute;left:3px;top:28px')}<div class="l" style="text-align:center;font-size:18px;margin-top:4px">Rider</div></div>
{gan(0,124,64,1)}{gan(1,202,64)}{gan(2,280,64)}{gan(3,124,152)}{gan(4,202,152)}{gan(5,280,152)}
<div style="{B}position:absolute;left:0;right:0;top:254px;bottom:0;background:#7a4a28;border-top:5px solid #17110a"></div><div style="position:absolute;left:0;right:0;top:259px;height:12px;background:#a86a3c"></div>
<div style="{B}position:absolute;left:12px;right:12px;top:284px;height:260px;background:#fff3dc;border:4px solid #17110a;border-radius:18px"></div>
<div style="{B}position:absolute;left:26px;top:298px;width:112px;height:112px;border:4px solid #17110a;border-radius:16px;background:{RC[4]};box-shadow:inset 0 0 0 4px #ffffff55;display:grid;place-items:center">{I('sam_w',96)}</div>
<div class="f" style="position:absolute;left:150px;top:296px;width:186px"><div class="l" style="font-size:21px">Katana de luna</div><div style="font-size:13px;color:#b0283e;font-weight:700">Mítica, set Samurái</div>{'<div class="bar" style="margin:7px 0 3px;height:12px"><i style="width:80%;background:#f0a81c"></i></div>'}<div style="font-size:13px;font-weight:700">Nivel 12 de 15</div><div style="font-size:12px;color:#8a5a30">En el 15 mejora un atributo</div></div>
<div class="f" style="position:absolute;left:28px;right:28px;top:420px">{sub('Ataque','64%',up('→ 70%'))}{sub('Crítico','6%','')}{sub('Daño crítico','18%','')}{sub('Rapidez','4','')}</div>
<div style="position:absolute;left:12px;right:12px;top:556px;display:flex;gap:8px">{btn('Mejorar<br><small>96 piezas</small>','#ffd23f','flex:1.3;height:54px;font-size:17px')}{btn('Fusionar<br><small>3 iguales</small>','#9a6af0','flex:1;height:54px;font-size:15px','#fff')}{btn('Reforjar<br><small>20 núcleos</small>','#3f8fe0','flex:1;height:54px;font-size:15px','#fff')}</div>
<div class="f w" style="position:absolute;left:14px;top:618px;font-size:13px;font-weight:700">Cambiar por otra arma</div><div style="position:absolute;left:12px;right:0;top:640px;display:flex;gap:7px;overflow:hidden">{pz('pir_w',3,6)}{pz('nin_w',3,0,x='')}{pz('mag_w',2,3)}{pz('rock_w',2,0)}{pz('sam_w',1,0)}{pz('pir_w',0,0)}</div>{atras()}'''
H=f'''<!doctype html><meta charset=utf8><style>{css}*{{margin:0}}body{{background:#17110a;width:{5*384+24}px}}.ph{{position:relative;width:360px;height:717px;overflow:hidden;border-radius:26px;margin:0 0 0 24px;float:left}}
.f{{font-family:Fredoka;font-weight:500;color:#17110a}}.l{{font-family:"Lilita One";color:#17110a}}.w{{color:#fff!important;text-shadow:0 2px 0 #17110a,2px 0 0 #17110a,-2px 0 0 #17110a,0 -2px 0 #17110a}}
.b{{box-sizing:border-box;border:3px solid #17110a;border-radius:13px;box-shadow:0 4px 0 #17110a;font:400 15px/1.05 "Lilita One";display:grid;place-items:center;text-align:center;padding:0 12px;background:#fff3dc;color:#17110a;flex:none}}.b small{{font:600 11px Fredoka}}
.lv{{position:absolute;right:2px;bottom:1px;font:700 13px/1 Fredoka;color:#fff;font-style:normal;text-shadow:0 0 2px #17110a,1px 1px 0 #17110a,-1px 1px 0 #17110a,1px -1px 0 #17110a,-1px -1px 0 #17110a}}
.set{{flex:1;border:3px solid #17110a;border-radius:12px;padding:5px 9px;color:#fff;font:500 12px/1.2 Fredoka}}.set b{{display:block;font:400 15px/1.1 "Lilita One"}}.tab{{flex:1;text-align:center;border:2px solid #17110a;border-radius:9px;font:600 12px/24px Fredoka;background:#fff}}
.stk{{position:absolute;border:3px solid #17110a;border-radius:9px;color:#fff;font:400 15px/1.5 "Lilita One";padding:0 10px}}.pz{{position:absolute;top:-10px;width:9px;height:22px;border:2.5px solid #17110a;border-radius:3px}}.bar{{height:10px;border:2.5px solid #17110a;border-radius:9px;background:#e6d3b0;overflow:hidden;margin:3px 0}}.bar i{{display:block;height:100%}}h1{{font:400 24px "Lilita One";color:#ffd23f;height:52px;line-height:52px;text-align:center;width:360px;margin-left:24px;float:left}}</style>
'''+''.join(f'<h1>{k}</h1>' for k in X)+''.join(f'<div class=ph id=p{i}>{v}</div>' for i,v in enumerate(X.values()))
open('/home/claude/heroes/_eq.html','w').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);pg=b.new_page(viewport={'width':5*384+24,'height':790},device_scale_factor=2);pg.goto('http://localhost:8766/_eq.html');pg.wait_for_timeout(1500);pg.screenshot(path='todo.png')
    b.close()
from PIL import Image
im=Image.open('todo.png');im.crop((0,0,2328,1580)).save('a.png');im.crop((2304,0,im.width,1580)).save('b.png')
