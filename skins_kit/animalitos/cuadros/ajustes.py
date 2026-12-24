# correcciones de posicion de la cabeza (px) donde el seguimiento fallo
AJ={('centella','U',15):dict(dx=40,dy=26),('centella','U',16):dict(dx=21,dy=50),('centella','U',17):dict(dx=26,dy=45),('centella','U',18):dict(dx=-1,dy=35)}
for j in (18,19,20):AJ['rin','A',j]=dict(dx=12)
for j in (21,22,23):AJ['rin','A',j]=dict(dx=35)
AJ['lienza','S',24]=dict(dx=-27)
# Freya, giro de la ultimate: la cabeza se va a la derecha y arriba
for j,d in {30:(15,-21),31:(39,-36),32:(38,-42),33:(39,-40),34:(35,-26),35:(12,-21)}.items():AJ['garra','U',j]=dict(dx=d[0],dy=d[1])
