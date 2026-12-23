# Skins de las LR
Hechas sobre la heroina original (mismos cuadros, misma medida de hoja). El dano no cambia.

1. `s1..s4.py` + `poster.py`: propuesta de las 15 (figura quieta).
2. `viste4.py`: viste TODOS los cuadros de Atena, Lubu, Kagura y Lienza por color. `sale4.py` exporta `a/lr_<id>_<skin>_{i,a,b|s,u}.webp`.
3. `cuerda.py`: la cuerda de pintura de Lienza en neon.
4. `fx/`: efectos (`python3 fx/<id>.py a|s|u`); usan `fx_kit/{eng,lrlib,tajo,srlib,kit}.py` copiados a `/tmp/fx4`. Los cuadros de golpe son los del juego: si se mueve uno, se mueve el otro.
5. `fichas.py`: fondos de ficha `a/fh_<id>_<skin>.webp`, sacados del escenario del Vestidor (`VBG`).

En `index.html`: `SKINA` (B = cuerpo de la habilidad, ov = basico, rp = cuerda, ff:1 = trae fondo de ficha; OJO: `fh` ya es la altura del cuadro), `VX` con medidas propias, `VSI/VBG/VAN/VSP/FHP`.
## Segunda tanda: LR con clip (Aramis rosa, Dakota galaxia, Helena fenix, Hiedra otono, Nieves cisne)
1. `clips/corta.py --cuadros` saca los cuadros sin perdida a `/tmp/s5` (y `o/m.json` se copia como `/tmp/s5/m0.json`).
2. `animadas/base5.py` sigue la cabeza cuadro por cuadro; `animadas/v5.py` viste (`python3 v5.py ver aramis a 0,5,9 3 5`); `animadas/sale5.py` arma `lr_<id>_<skin>_{i,a,s,u}.webp` con las medidas de la original (Hiedra: la habilidad trae 10 px mas de aire arriba, `sfh`/`say`).
3. `fx/<id>.py a|s|u` + `fx/base5.py`: efectos, en `/tmp/fx4`. Medidas propias en `VX` (junto a `VX.px_aramis_rosa_a`).
4. `fichas5.py`: fondos de ficha.

Faltan 6 LR de imagen fija: Solenne, Perla, Sakura, Marea, Pixie y Victoria.
