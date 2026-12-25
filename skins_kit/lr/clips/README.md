# Clips de Aramis, Dakota, Helena, Hiedra y Nieves
`python3 corta.py [heroina...]` lee los clips de fondo verde (1280x720, 24 cuadros), quita el fondo y arma `o/nl_<id>_{i,a,s,u}.webp` y `o/m.json` con las medidas para `ART`.
- `CF`: numero de clip, cuadros que se usan en cada animacion (sin esperas; se repiten para caer con los golpes de `LMX`) y cuales se funden al reposo (`fin`).
- `mascara`: borra lo que sale disparado de la mano (lazo, esfera, hojas) porque de ahi sigue el efecto del juego.
- `tono`: auras de Helena a dorado y de Nieves a azul hielo. `hiedra_u`: quita las flores gigantes y deja su cuerpo.
- `sst:1` en `ART` (Helena): la habilidad se hace en su lugar, sin saltar al enemigo.
- Pixie, Sakura, Solenne y Victoria (`lupa`): clips 1000112062 a 1000112077, mismo proceso. `N4` pasa los brillos verdosos a su color; en el reposo de Sakura los pies quedan fijos.
- Perla y Marea salieron del juego (24-dic-2026). Sus casillas en `mini_l`/`mini_o` quedan vacias para no mover las demas.
- Isabela (`estoque`), Kiara (`ola`), Marina (`ancla`), Mei y Melisa (`zumbi`): clips 1000112104 a 1000112123 (en Marina y Melisa la ulti viene antes que la habilidad). `ojos`: Melisa conserva los ojos de barrita en el reposo. `piernas`: Marina no marcha en el reposo. `gota.py`: el basico de Melisa es la gota de miel de su clip.
- Melodía, Miel, Morgana, Nova y Tala: clips 1000112126 a 1000112145 (el idle de Morgana es el 133 y la ulti de Miel el 134). `pelo` cuida el cabello menta de Melodía, `ojosm` los ojos verdes de Morgana y `baja` regresa a Miel a su piso cuando cae del brinco en su básico.
- SSR Akemi (`dojo`), Alba (`faro`), Arcana, Aurelia y Circa: clips 1000112147 a 1000112166 (la ulti de Akemi es el 149 y su habilidad el 154). `piso`: Akemi crecia y bajaba en habilidad y ulti. Su ulti repite los punos para que sean 6 golpes. Aurelia lleva `sst:1` porque su habilidad es escudo.
- SSR Coral, Cronia, Diana (`flecha`), Estela y Frida (`paleta`): clips 1000112167 a 1000112186 (el 186, a 640x360, es el basico de Estela). `sirena`: el reposo de Coral traia botas; se le pone la cola del cuadro 10 de su ulti y la aleta se mece. Las flechas que ya salieron del arco de Diana se borran: las pone el juego.
- SSR Lumina, Minerva (`tomo`), Nadia (`cromo`), Paola (`disco`), Roxy, Vesper y Agata (`reloja`): clips 1000112188 a 1000112215 (en Roxy el 204 es el basico y el 205 el reposo). Nadia y Roxy repiten disparos y golpes en la ulti para que sean 6. Paola y Vesper crecian: `piso`.
