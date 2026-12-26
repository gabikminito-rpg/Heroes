"""a/sas_animales.webp: las 27 en reposo para la Sastreria (9 columnas de 200x252, orden TELO de fx_kit/telas.js). Corre despues de saca.py"""
import re
from motor import *
from hoja_final import cuadros
from hojas_c import *
from rutas import RAIZ
T=re.search(r"TELO=\[(.*?)\]",open(RAIZ+'fx_kit/telas.js',encoding='utf8').read())[1].replace("'",'').split(',');o=Image.new('RGBA',(1800,756))
for n,i in enumerate(T):
    (im,),d=cuadros(i,'I',[0]);b=im.getbbox();im=im.crop(b);x=(200-im.width)//2
    c=Image.new('RGBA',(200,252));c.paste(im,(x,251-im.height));o.paste(c,(n%9*200,n//9*252))
    if im.width>200 or im.height>251:print(i,im.size)
o.save(RAIZ+'a/sas_animales.webp',lossless=True,quality=90,method=6)
