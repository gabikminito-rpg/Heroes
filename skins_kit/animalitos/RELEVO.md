# Limpieza de las 27 skins de animalitos: TERMINADA (falta su "súbelo")

23 dic 2026, rama `limpieza-animalitos`. Las 98 hojas, 27 retratos, los peluches y 85 láminas de efectos ya están rehechos dentro de `a/` y las medidas de `index.html` al día, **solo en esta rama**. `main` y el juego publicado siguen con las viejas hasta que Gabriel diga "súbelo".

**Para subirlo:** `git fetch origin main`, fusionar `main` en esta rama, correr otra vez `cuadros/pon.py` si `index.html` chocó, probar (`pruebas/`) y llevarla a `main` sin force push.

## Cómo quedó

- Las 27 se vieron ampliadas en todos sus cuadros; correcciones por heroína en `cuadros/limpia.py`.
- Cuadros que venían barridos en el clip original se cambian por el vecino nítido (`CAM` en `limpia.py`).
- `motas()` en `motor2.py` quita puntos negros sueltos que no están en el dibujo original.
- Las hojas se guardan webp sin pérdida (con pérdida se embarraban las orillas).
- Efectos: el animal gigante se va desvaneciendo parejo, ya no en puntitos; sin motitas junto a orejas y nariz.
- Fichas (`fh_*_animal`), cuerda de Lienza y alas de Astra: revisadas, no se tocaron.

## Comandos nuevos (dentro de `cuadros/`)

```
python3 vr.py lienza:U:8-20 2 2560          # original | limpia -> fotos/x.png (con un 4o argumento: solo la limpia)
./todas.sh lienza tama                      # rehace hojas, una heroína por proceso (la memoria no da para más)
python3 exacto.py lienza                    # la hoja guardada es igual al dibujo
python3 retratos.py                         # 27 retratos y peluches
python3 fotos_ad.py                         # antes y después; correr ANTES de pon.py
python3 pon.py                              # copia todo a a/ y actualiza medidas de index.html
```

En `limpia.py` los nombres `_algo` que guardan la regla anterior no se deben repetir: rompen la regla de otra heroína (pasó con Lana y Thordis; `exacto.py` lo detecta).

---

# Nota original del relevo

Fecha: 23 dic 2026. Rama `limpieza-animalitos`, sacada de main en `7f27406`. **El juego publicado no ha cambiado: aquí solo hay herramientas, ninguna hoja nueva.**

## Qué pidió Gabriel (sus palabras)

> "Ya subiste todos, pero se ven no se ven nítidos. En algunos se ven como manchitas negras, no se ve limpio en todos. Así que hazlo microscópicamente, busca que se vean mejor. Hazlo microscópicamente, limpia las cosas que se vean malas en estas skins que subimos. De las 27. Y me avisas cómo quedan, si encontraste algo y todo."

Límites:
- Nada borroso y nunca agrandar imágenes. Si falta resolución, decírselo.
- Sin videos. Fotos sí.
- Lubu, Cipria y Susanoa se quedan con su primera versión: se limpian, no se rediseñan.
- No borrar líneas, ojos anime ni sombras que son del diseño. El traje no debe parpadear ni despegarse.
- Partir de lo más nuevo de main (otros chats suben ahí). **No subir a main hasta que él diga "súbelo".**
- Hablarle en español, corto y sincero, sin estimaciones de tiempo.

## La causa

El diseño aprobado está pintado en cuadritos de pixel art. Al animarlo, `motor.py` pintó el cuerpo punto por punto, según el color de cada punto del dibujo original. Eso dejó orillas rotas, puntos negros sueltos y manchas. La capucha sí iba en cuadritos, por eso siempre se vio limpia.

## El arreglo

`motor2.py` decide el traje por cuadrito completo (unos 5 px; 2 px en las seis Limited `lana brisa astra garra ovillo brigid`) y luego pinta relleno, sombra, contorno y panza con los colores del diseño. Cara, pelo y arma salen del dibujo original sin tocar.

| Archivo en `cuadros/` | Para qué |
|---|---|
| `motor2.py` | pinta un cuadro: `viste(id, hoja, cuadro)` |
| `reglas.py` | reglas base por heroína (de la primera vez) |
| `limpia.py` | **correcciones por heroína (`LIM`), mandan sobre `reglas.py`. Aquí se trabaja** |
| `espada.py` | línea de la espada de Bridget y Rider en cada cuadro |
| `ajustes.py` | cuadros donde la cabeza estaba mal ubicada (px) |
| `datos/` | entradas ya calculadas: piezas, seguimiento de cabeza, colas |

`motor.py` se queda porque `motor2.py` usa sus funciones.

## Comandos (dentro de `skins_kit/animalitos/cuadros`)

Necesita `python3 -m pip install numpy pillow opencv-python-headless`.

```
mkdir -p fotos
python3 v2.py lienza:U:24,kiko:I:0 3 1 fotos/x.png     # original | como está en el juego | limpia
python3 cla.py lienza:U:24 3 1 fotos/x.png             # qué cree que es cada parte (para saber qué regla corregir)
python3 ori.py lienza:U:24 3 1 fotos/x.png             # original con regla, para escribir coordenadas
ANC=150 python3 tira.py lienza                         # muestra de unos 50 cuadros: fotos/t_lienza.png
ANC=150 python3 tira.py lienza todo                    # TODOS sus cuadros
python3 saca.py lienza                                 # rehace todas sus hojas en sal_limpio/ (no toca el juego)
```

`saca.py` acepta hojas sueltas (`python3 saca.py lienza S`), pero `I` y `A` van siempre juntas (`IA`): comparten celda, y una sola no guarda nada.

Hojas: `I` reposo, `A` ataque, `S` habilidad, `U` ultimate, `B` pose de ultimate. `fotos/` y `sal_limpio/` no entran a git.

Ids: mary, rider, lana, brisa, astra, garra (Freya), ovillo (Aurora), brigid (Bridget), centella, lienza, atena, lubu, kagura, thordis, zenobia, cipria, apolonia, adama, susanoa, sora, rin, yuzu, tama, mika, pip, nori, kiko.

## Comprobado

- La causa: se compararon el diseño, la hoja publicada y la nueva en los mismos cuadros.
- Desde un clon limpio de esta rama corren `v2.py`, `cla.py` y `ori.py`, y `motor2.py` pinta los 3,752 cuadros de las 27 sin errores (3,284 de reposo, ataque, habilidad y ultimate, más las poses `B`). Eso prueba que corre, no que se vea bien. Centella S21 sale vacío porque el original también lo está.
- `tira.py` y `saca.py` corren (`saca.py` solo con Kiko y Yuzu).
- El juego sale de main: las últimas 100 publicaciones de GitHub Pages son todas de main, y la otra rama que ya existía no ha publicado nunca. La configuración de Pages no la pude abrir.
