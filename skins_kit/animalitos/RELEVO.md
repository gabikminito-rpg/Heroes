# Relevo: limpieza de las 27 skins de animalitos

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

## Solo visto en muestra (unos 50 cuadros por heroína, a tamaño normal, no ampliados)

En las 27 el traje ya sale parejo y sin las manchas de antes. Falta mirarlas ampliadas y en todos sus cuadros, así que ninguna está terminada.

**Sin nada feo a la vista en la muestra:** Kagura, Kiko, Tama, Zenobia (le queda algo naranja junto a la mejilla en A5 a A14 y B3 a B16; ver si es del original).

**Casi limpias, con detalles:**

| Heroína | Qué queda y dónde |
|---|---|
| Yuzu | manchita oscura bajo la barbilla: I3, I8, I11 |
| Pip | rayita naranja en el cuello: A24, A27 |
| Mika | bola naranja borrosa sobre la cara: S6 |
| Nori | revoltijo en la cara con el martillo: A8 a A11; martillo gris medio borrado: A22 |
| Mary | líneas finas en la cintura: B13, B25; manos: B10, B29 a B35 |
| Apolonia | línea verde en el cuello: A17 a A22; puntos negros junto al cuello |
| Adama | pedacitos junto a la quijada derecha en casi todos; brazo hecho línea: A7 a A13 |
| Atena | puntitos claros en la orilla derecha de la capucha; pedacitos de capa |
| Susanoa | pedacito café suelto en el pie: A7, B16 a B22 |
| Cipria | cuadritos negros en manos y barbilla: A5 a A12, B16 a B25 |
| Thordis | guantes con pedazos negros: B10, B16; cubo azul en la mano: A11 |
| Brisa | puntos blancos en la mano izquierda: A27 a A54; dorso oscuro al girar: U44, U49 |
| Lana | bota y manga azul sin cubrir: S16, S22; raya en la panza: U38; puntitos en los pies: S60, U0, U5 |

**Todavía con cosas feas:**

| Heroína | Qué queda y dónde |
|---|---|
| Freya (`garra`) | U31 está mal: gira y la capucha no cae en la cabeza (revisar U28 a U36). Restos naranjas en la cara: S35, S40. Mancha azul en el ojo de la capucha: U37. Pelo sobre la capucha con el hacha: S9, A10, A14. Hacha cortada: A19, U42 a U68 |
| Centella | puño gigante: roto en U14 y bloque blanco sin contorno en U16 a U22. Destello amarillo sin teñir: S15. Segunda mano teñida como efecto: A31, A37 |
| Rider | cuerpo tapado por una franja lisa: U16; revuelto: U22. Espada cortada: B6 a B13. Rojitos en el pecho: A8 |
| Rin | guitarra comida por el traje: S12 a S26. Mano: S29. Blancos sueltos en el pie: B29 a B35 |
| Lubu | alabarda en pedazos: A6, A21, A23, B6, B22, B25 |
| Sora | pelo y brazo derechos azul plano y cara blanqueada: A5 a A12. Brazo oscuro sobre la capucha: S3 a S12. Mancha junto a la mejilla: I3 a I8 |
| Bridget | pedazos de la careta en la panza: S12, S18, S24, S41, S65, S71. Zapato blanco: I0, U22 |
| Aurora (`ovillo`) | trozo rojo oscuro en la panza y raya rosa en la cara: S38. Negro junto a la mano del bastón: S11 a S32. Contorno de la mano derecha: U22, U44 a U60. Morado en el pie: U49 a U60 |
| Astra | contorno roto en los pies: U27, U33, U38. Mango oscuro sobre la cara: S27, U5. Botas originales: S32 a S43 |
| Lienza | torso revuelto: S27. Pincel sobre la cara: I8. Manos de pintura con cortes: A47 a A58 |

Antes de "arreglar" algo de estas tablas, compáralo con el original en `v2.py`: caras deslavadas, destellos en los ojos y manos frente a la cara pueden venir así en el dibujo original, y esos no se tocan.

**Sin revisar de cerca en esta ronda:** efectos (`a/px_*_animal_*`), animales gigantes, retratos (`a/an_*_p.webp`), peluches (`a/an_peluches.webp`) y fondos de ficha.

## Hojas del juego

- Rehechas y puestas en `a/`: **ninguna**. Faltan las 27 (I, A, S, U y B, según cada una).
- `saca.py` se probó con Kiko y Yuzu: corrió y pesó menos que lo de hoy (Kiko 620 a 546 KB, Yuzu 379 a 320 KB). Esas hojas no se guardaron.

## Cómo quedó mi última edición

Entró completa: `limpia.py` es el archivo que corre. Lo último fue (1) quitar el amarillo sin teñir de Freya en U11 a U39, que en U21 ya no sale, y (2) el puño de Centella en U13 a U23, que sigue flojo.

## Qué sigue

1. Trae lo nuevo de main a esta rama.
2. Corrige en `limpia.py` lo de las tablas, empezando por Freya, Centella, Rider, Rin, Lubu y Sora.
3. Revisa las 27 ampliadas y en todos sus cuadros (`tira.py id todo` y `v2.py` con zoom 3 o 4), comparadas con la heroína sin skin y a tamaño de celular.
4. Revisa efectos, animales gigantes, retratos, peluches y fichas. `retratos.py` rehace retratos y peluches cuando ya están las 27 en `sal_limpio/`; no lo he probado desde esta carpeta.
5. Rehaz las hojas con `saca.py`. Guarda en webp calidad 86: decide si conviene subirla y mira cuánto cambia el peso (hoy las hojas `an_*` pesan 42 MB).
6. Copia las hojas a `a/` y **cambia sus medidas en `index.html`**: la celda y el apoyo pueden cambiar unos px (Kiko: `fw` 187 a 184, `ax` 89.8 a 86.8). Están en el bloque "Animalitos: una skin por cada heroina con movimiento". De cada `sal_limpio/<id>_<HOJA>.json`: I y A comparten `fw fh ax ay` (y `cA` si hay varias filas); S usa `sfw sfh sax say cS`; U usa `ufw ufh uax uay cU`; B usa `bw bh bax bay`. `B` siempre va en 6 columnas. No corras `mete_animal.py`: mete todo desde cero y el juego ya lo tiene. Actualiza también `juego/medidas.json`, pero después de tomar las fotos: `v2.py` lo usa para el "antes".
7. Pruébalas con `pruebas/` (batalla, Vestidor, ficha) y saca fotos ampliadas de antes y después donde se note la diferencia.
8. Repórtale: la causa, qué tenía cada una y cuáles eran las peores, qué quedó limpio, qué sigue flojo y por qué, si cambió el peso y qué no pudiste probar. Espera su "súbelo".
