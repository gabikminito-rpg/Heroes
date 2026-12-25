"""Salón de El Museo (fondo de pelea y de la pantalla): python3 salon.py -> ../../a/bg_museo.webp (240x427, piso como los otros fondos)"""
import os,math
from PIL import Image,ImageDraw
W,H=240,427;im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
h=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4));K=h('17110a')
A,B,C_,D=h('3a2f63'),h('463a76'),h('2b2348'),h('56488c')
d.rectangle((0,0,W,H),fill=A)
for y in range(0,178,12):
    for x in range((y//12%2)*8-8,W,16):d.point((x+4,y+5),fill=B);d.point((x+5,y+5),fill=B)
d.rectangle((0,146,W,178),fill=h('4a2c3c'));d.rectangle((0,144,W,147),fill=h('b8804e'));d.rectangle((0,148,W,149),fill=h('7a4a30'))
for x in range(6,W,38):d.rectangle((x,153,x+28,172),fill=h('5a3848'));d.rectangle((x,153,x+28,154),fill=h('6e4a5a'));d.rectangle((x+2,156,x+26,170),outline=h('3c2230'))
def arco(x,w,y0,y1,c):
    r=w//2;d.pieslice((x,y0,x+w,y0+2*r),180,360,fill=c);d.rectangle((x,y0+r,x+w,y1),fill=c)
def vent(x,w,y0,y1,luna=0):
    arco(x-5,w+10,y0-5,y1+3,h('b8804e'));arco(x-2,w+4,y0-2,y1,K);arco(x,w,y0,y1,h('16143a'))
    for i in range(14):
        a,b=x+4+(i*37)%(w-8),y0+14+(i*23)%(y1-y0-22);d.point((a,b),fill=h('c8d0ff') if i%3 else h('ffffff'))
    if luna:cx,cy=x+w//2+4,y0+26;d.ellipse((cx-11,cy-11,cx+11,cy+11),fill=h('fff3c4'));d.ellipse((cx-6,cy-13,cx+14,cy+7),fill=h('16143a'))
    d.line((x+w//2,y0,x+w//2,y1),fill=h('8a5a3a'),width=2);d.line((x,(y0+y1)//2,x+w,(y0+y1)//2),fill=h('8a5a3a'),width=2);d.rectangle((x-9,y1+1,x+w+9,y1+6),fill=h('b8804e'));d.rectangle((x-9,y1+6,x+w+9,y1+7),fill=K)
vent(18,42,46,130,1);vent(180,42,46,130)
def cuadro(x,y,w,q,c1,c2,c3):
    d.rectangle((x-4,y-4,x+w+4,y+q+4),fill=K);d.rectangle((x-3,y-3,x+w+3,y+q+3),fill=h('e8c25a'));d.rectangle((x-1,y-1,x+w+1,y+q+1),fill=h('9a6a1c'));d.rectangle((x,y,x+w,y+q),fill=c1);d.polygon([(x,y+q),(x+w*.35,y+q*.45),(x+w*.6,y+q*.7),(x+w*.8,y+q*.5),(x+w,y+q)],fill=c2);d.ellipse((x+w*.6,y+q*.12,x+w*.6+9,y+q*.12+9),fill=c3)
cuadro(94,50,50,34,h('7accc4'),h('2f7a5a'),h('ffd23f'));cuadro(90,102,20,26,h('ff9a6a'),h('8a2c4a'),h('fff3c4'));cuadro(128,102,20,26,h('8a7ae0'),h('3a2a7a'),h('ffffff'))
for x in(76,164):   # columnas
    d.rectangle((x-9,24,x+9,178),fill=K);d.rectangle((x-7,24,x+7,178),fill=h('d8cfe8'));d.rectangle((x-7,24,x-3,178),fill=h('f4eeff'));d.rectangle((x+3,24,x+7,178),fill=h('a89cc8'))
    for q in(-2,1):d.line((x+q,42,x+q,162),fill=h('b8acd4'))
    for y,z in((22,13),(32,10),(166,11),(174,14)):d.rectangle((x-z-1,y-1,x+z+1,y+8),fill=K);d.rectangle((x-z,y,x+z,y+7),fill=h('e8c25a'));d.rectangle((x-z,y,x+z,y+1),fill=h('fff0a8'));d.rectangle((x-z,y+6,x+z,y+7),fill=h('9a6a1c'))
d.rectangle((0,0,W,18),fill=C_);d.rectangle((0,18,W,21),fill=h('e8c25a'));d.rectangle((0,22,W,22),fill=K)
for x in range(0,W,20):d.polygon([(x,18),(x+10,9),(x+20,18)],fill=h('3a2f63'))
# piso con alfombra
d.rectangle((0,178,W,H),fill=h('6a4658'));vx,vy=120,96
for i in range(-9,10):d.line((vx+i*17,178,vx+i*17+(i*17)*((H-178)/(178-vy)),H),fill=h('553646'),width=2)
for y in(186,197,212,232,260,298,350,414):d.line((0,y,W,y),fill=h('553646'))
d.polygon([(92,178),(148,178),(232,H),(8,H)],fill=h('a8283c'));d.polygon([(92,178),(95,178),(19,H),(8,H)],fill=h('e8c25a'));d.polygon([(145,178),(148,178),(232,H),(221,H)],fill=h('e8c25a'))
for i in range(12):y=188+i*i*1.85;x=120;z=3+i*.8;d.polygon([(x,y-z),(x+z*1.6,y),(x,y+z),(x-z*1.6,y)],fill=h('c23a4e'))
d.rectangle((0,178,W,180),fill=K)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','a','bg_museo.webp'),lossless=True);im.resize((480,854),0).save('/tmp/inv/salon.png')
