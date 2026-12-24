# correcciones de posicion de la cabeza (px) donde el seguimiento fallo
AJ={('centella','U',15):dict(dx=40,dy=26),('centella','U',16):dict(dx=21,dy=50),('centella','U',17):dict(dx=26,dy=45),('centella','U',18):dict(dx=-1,dy=35)}
for j in (18,19,20):AJ['rin','A',j]=dict(dx=12)
for j in (21,22,23):AJ['rin','A',j]=dict(dx=35)
AJ['lienza','S',24]=dict(dx=-27)
# Freya, giro de la ultimate: la cabeza se va a la derecha y arriba
for j,d in {30:(15,-21),31:(39,-36),32:(38,-42),33:(39,-40),34:(35,-26),35:(12,-21)}.items():AJ['garra','U',j]=dict(dx=d[0],dy=d[1])
# Brisa, golpe de la ultimate: la cabeza se va a la derecha y arriba (medido en la gorra; celda de 4.85 px)
_G={44:(23.0,-6.5),45:(25.1,-7.5),46:(26.3,-7.9),47:(27.9,-8.6),48:(27.3,-7.5),49:(25.9,-5.7),50:(26.9,-8.4),51:(28.8,-9.8),52:(28.1,-11.4),53:(21.5,-5.5),54:(13.7,1.8)}
for j,(x,y) in _G.items():AJ['brisa','U',j]=dict(dx=int(round((x-11.1)*4.85)),dy=int(round((y-.6)*4.85)))
