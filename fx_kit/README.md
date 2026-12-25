# fx_kit: efectos pixel art hechos con código

Genera las láminas `.webp` de los ataques de World Pixel Heroes. Se corre **dentro de esta carpeta** (`cd fx_kit`) y necesita `numpy` y `Pillow`.

```
python3 demo.py             # muestra 12 efectos del kit (k0.png y k1.png)
python3 nuevas.py thordis   # rehace los ataques de una heroína -> game/px_*.webp
```
Después se copia el `.webp` de `game/` a `../a/`. `s_susanoa.py` deja el archivo aquí y `rayo_tama.py` lo escribe directo en `../a/`.

## Reglas del acabado
1. Color plano, 3 o 4 tonos, y orilla de color contrario. Sin degradados ni desenfoque.
2. Cuadro de impacto: silueta blanca y luego negra.
3. El golpe sale enorme en 2 a 4 cuadros y tarda más en irse.
4. El final se ahueca, queda en ganchitos y luego en puntos.
5. Brillo por escalones de píxel: `resplandor(cuadros)`.

## Efectos (`kit.py`)
| Función | Qué es |
|---|---|
| `trueno` / `rayo` | Trueno a pluma: hilo, cuerpo doble, destello, vacío, otra forma, ganchitos |
| `chispazo` | El mismo trueno en chiquito, alrededor de un punto |
| `zap`, `arco` | Rayitos de un cuadro y rayitos sueltos |
| `impacto`, `burbujas`, `corona` | Golpe, explosión de bolas, anillo de picos |
| `vortice` | Remolino vivo; con `hoyo=True` traga, con `hoyo=False` avienta fuego |
| `eclipse`, `charco`, `dominio` | Astro que gotea luz, mancha de luz, círculo en el piso |
| `alas` | Alas que nacen, truenan y sueltan plumas. Van detrás de la heroína |
| `cometa`, `pincel`, `tajo_rayo` | Proyectil, brochazo, tajo con rayitos |
| `reflejo` | Espejo en el piso |

Paletas: `P('fuego')`, vacio, rayo, hielo, agua, sangre, luz, hoja, rosa. Orden: oscuro, base, claro, núcleo, orilla, humo.

Los tajos y estocadas de llama están en `tajo.py` (`tajo`, `punta`).

## Archivos
- `nuevas.py`: Solenne, Astra (alas), Renata (`chispa`), Marea, Yuzu, Tama, Thordis, Centella y Zenobia.
- `s_susanoa.py`, `rayo_tama.py`: ulti de Susanoa y básico de Tama.
- `mr.py`: Mary y Rider. `lr*.py`, `ur*.py`, `sr*.py`: las demás. Para las heroínas de `nuevas.py` usa ese archivo, no los viejos.

En el juego, `lVort` es el jalón que hace girar y traga a los enemigos.

## Rareza (`rareza.js`)
Copia del bloque `RZ` de `index.html`. Capa por rareza en habilidades y ultis (R/SR, SSR, UR, LR, Limited, Limited Plus): las tablas `k`, `dim`, `ch`, `an` y `sh` dicen tamaño, oscuridad, chispas, ondas y sacudida. Todo se dibuja en rejilla de 2 px con el color `LR_C` de cada heroína. Con "pocos efectos" en Ajustes se quitan rayos y cuadros de impacto.
