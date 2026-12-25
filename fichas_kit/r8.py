"""Heroes de temporada"""
from cosas import *
from fk import _U
S={}
def ficha(id):return lambda g:S.setdefault(id,g)
@ficha('claude')
def _():   # cubierta del barco pirata al atardecer, con su botin
    N=(44,24,40);f=F(77,66,N);f.cielo(['#3a2a78','#7a3a8a','#c8506a','#f4884a','#ffc860'],0,50);f.estrellas(14,16,('#fff','#ffd8c0'),cruz=2)
    f.halo(132,46,46,40,'#fff0b0',.55);f(lambda l:l.e(132,47,13,13,'#fff2b8',(0,49)),o=None)
    nube(f,100,15,.9,'#e88aa0');nube(f,166,24,1.,'#f0a088');nube(f,10,20,.8,'#c86a98')
    f.r(0,49,W,68,'#3a4a90')
    for y,k in((51,3),(55,7),(60,1),(64,9)):[f.r(x+on(1,y)*2.4,y,x+on(1,y)*2.4+f.R.randint(3,8),y,'#ffb878' if 108<x<158 else '#6a78c0') for x in range(k,W,12)]
    # otro barco a lo lejos
    f(lambda l:(l.p([(92,50),(114,50),(111,55),(95,55)],'#4a2a38'),l.r(102,34,103,50,'#4a2a38'),l.p([(104,35),(113,47),(104,47)],'#fff0dc'),l.p([(101,37),(94,47),(101,47)],'#f0d8c4')),mov=flota(1.1))
    [f(ave,x,y,s,o=None) for x,y,s in((150,17,.7),(161,12,.6),(118,24,.6))]
    # mastil, vela y bandera con calaca
    f(lambda l:(l.r(38,-2,45,70,'#8a5a38'),l.r(38,-2,39,70,'#b07c50'),l.r(44,-2,45,70,'#6a4028')))
    f(lambda l:(l.p([(6,8),(78,8),(74,24),(78,44),(6,44),(10,24)],'#f8ead0'),[l.r(x,10,x+7,42,'#d8404a') for x in(12,28,48,64)],l.r(2,4,82,7,'#8a5a38'),l.r(6,44,78,46,'#8a5a38')),mov=flota(.6))
    f(lambda l:calaca(l,42,25,1.7),mov=flota(.6))
    l=C();[l.ln([(46,-2),(96,66)],'#5a3a30'),l.ln([(46,4),(112,68)],'#5a3a30')];[l.ln([(52+i*9,8+i*12),(57+i*10.5,8+i*12)],'#5a3a30') for i in range(5)];f.pon(l,None)
    # borda y cubierta
    f(lambda l:([l.r(x,54,x+3,68,'#a06a40') for x in range(4,W,14)],l.r(0,51,W,54,'#b87c4a'),l.r(0,51,W,51,'#dca068')))
    f.r(0,66,W,68,'#6a4028');f.hy=69;f.piso(tablas(('#b8804e','#ac7446','#c48c58'),'#7a4c30',18,1.4));f.haz(42,20,46,44,66,150,'#ffe0a0',.2)
    # canon, cofre con monedas, barril
    f(lambda l:(l.r(136,90,164,99,'#8a5a38'),l.r(136,90,164,91,'#b07c50'),l.p([(162,92),(126,80),(124,88),(156,97)],'#4a4a5c'),l.p([(162,92),(126,80),(125,83),(161,95)],'#7a7a90'),l.e(125,84,2.2,4.4,'#22222e'),l.e(142,100,5,5,'#6a4028'),l.e(158,100,5,5,'#6a4028'),l.e(142,100,1.6,1.6,'#f0c24a'),l.e(158,100,1.6,1.6,'#f0c24a')),som=(2,1,.8))
    f(cofre,103,102,24,16,som=(1,1,.8));f(lambda l:([l.e(x,y,2.2,1.5,'#ffd84a') for x,y in((94,87),(99,85),(104,86),(109,84),(112,87),(101,88),(90,103),(118,103),(122,105))],l.e(106,85,1.7,1.7,'#e8384a')))
    f(barril,12,100,15,20,som=(1,1,.8));f(lambda l:(l.e(28,101,3.6,3.6,'#3a3a4c'),l.e(35,101,3.6,3.6,'#3a3a4c'),l.e(31.5,95.4,3.6,3.6,'#3a3a4c'),l.px(27,99,'#a0a0b8'),l.px(34,99,'#a0a0b8'),l.px(30,94,'#a0a0b8')),som=(1,1,.8))
    for i,(x,y) in enumerate(((99,83),(110,81),(120,101))):
        if on(2,i*2)>.4:f(brillo,x,y,2,o=None)
    def g(l,x,y,d,i):
        if i%2:l.e(x,y,4,4,'#e8a82a');l.e(x,y,3,3,'#ffd84a');l.r(x-.5,y-1.6,x+.5,y+1.6,'#c8861a')
        else:calaca(l,x,y,.95)
    orilla(f,g,y0=114,paso=20,des=9);return f
