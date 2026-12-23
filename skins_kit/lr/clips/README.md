# Clips de Aramis, Dakota, Helena, Hiedra y Nieves
`python3 corta.py [heroina...]` lee los clips de fondo verde (1280x720, 24 cuadros), quita el fondo y arma `o/nl_<id>_{i,a,s,u}.webp` y `o/m.json` con las medidas para `ART`.
- `CF`: numero de clip, cuadros que se usan en cada animacion (sin esperas; se repiten para caer con los golpes de `LMX`) y cuales se funden al reposo (`fin`).
- `mascara`: borra lo que sale disparado de la mano (lazo, esfera, hojas) porque de ahi sigue el efecto del juego.
- `tono`: auras de Helena a dorado y de Nieves a azul hielo. `hiedra_u`: quita las flores gigantes y deja su cuerpo.
- `sst:1` en `ART` (Helena): la habilidad se hace en su lugar, sin saltar al enemigo.
