# Skins de las LR
Hechas sobre la heroina original (mismos cuadros, misma medida de hoja). El dano no cambia.

1. `s1..s4.py` + `poster.py`: propuesta de las 15 (figura quieta).
2. `viste4.py`: viste TODOS los cuadros de Atena, Lubu, Kagura y Lienza por color. `sale4.py` exporta `a/lr_<id>_<skin>_{i,a,b|s,u}.webp`.
3. `cuerda.py`: la cuerda de pintura de Lienza en neon.
4. `fx/`: efectos (`python3 fx/<id>.py a|s|u`); usan `fx_kit/{eng,lrlib,tajo,srlib,kit}.py` copiados a `/tmp/fx4`. Los cuadros de golpe son los del juego: si se mueve uno, se mueve el otro.
5. `fichas.py`: fondos de ficha `a/fh_<id>_<skin>.webp`, sacados del escenario del Vestidor (`VBG`).

En `index.html`: `SKINA` (B = cuerpo de la habilidad, ov = basico, rp = cuerda, ff:1 = trae fondo de ficha; OJO: `fh` ya es la altura del cuadro), `VX` con medidas propias, `VSI/VBG/VAN/VSP/FHP`.
Faltan las 11 LR de imagen fija.
