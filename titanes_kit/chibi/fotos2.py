import sys,re; from nuevas2 import *; from PIL import ImageDraw, ImageFont, ImageFilter
FN=lambda s:ImageFont.truetype('/tmp/v/lil.ttf',s); G='/home/claude/gabikminito-rpg/heroes/'; S_=open(G+'index.html',encoding='utf8').read(); I0=S_.index('const ART=')
def actual(h):
    d=re.search(r'"%s":\{([^{}]*)\}'%h,S_[I0:]).group(1); g=lambda q:int(float(re.search(r'"%s": ?([\d.]+)'%q,d).group(1))); I=re.search(r'"I": ?"([^"]+)',d).group(1)
    a=np.array(Image.open(G+I).convert('RGBA').crop((0,0,g('fw'),g('fh')))); a[a[...,3]<110]=0; im=Image.fromarray(a); return im.crop(im.getbbox())
INF=dict(brisa=('TITÁN BRISA','PILOTO DEL HURACÁN','#9adcff',0),ovillo=('TITÁN AURORA','TEJEDORA DEL DESTINO','#ff9ad0',0),brigid=('TITÁN BRIDGET','LA ESGRIMISTA DE PLATA','#c8b4ff',0))
W,H=1080,1440
for h in sys.argv[1].split(','):
    n,sub,col,fl=INF[h]; bg=Image.open(f'/home/claude/titan/juego/a/bgtt_{h}.webp').convert('RGB'); bg=bg.resize((1200,2135),0).crop((60,150,1140,150+H)); d=ImageDraw.Draw(bg,'RGBA')
    im=corta(NU[h]()); im=im.crop(im.getbbox()).transpose(0); im=im.resize((im.width*3,im.height*3),0); x=min(W-im.width+30,W-im.width//2-430); y=1230
    x=max(60,(W-im.width)//2+50); d.ellipse((x+im.width//2-260,y-26,x+im.width//2+260,y+30),fill=(8,8,24,120)); bg.paste(im,(x,y-im.height+fl*3),im)
    s=actual(h); d.ellipse((20,1370,200,1406),fill=(8,8,24,130)); bg.paste(s,(110-s.width//2,1390-s.height),s)
    d.text((W/2,26),n,font=FN(118),fill=col,anchor='ma',stroke_width=9,stroke_fill='#120c12'); d.text((W/2,158),sub,font=FN(42),fill='#ffffff',anchor='ma',stroke_width=5,stroke_fill='#120c12')
    bg.save(f"Titan_Chibi_{dict(brisa='Brisa',ovillo='Aurora',brigid='Bridget')[h]}.png"); print(h,im.size)
o=Image.new('RGB',(W*3,H)); [o.paste(Image.open(f'Titan_Chibi_{n}.png'),(i*W,0)) for i,n in enumerate(('Brisa','Aurora','Bridget'))]; o.resize((1950,867),Image.LANCZOS).save('/tmp/v/fn2.png')
