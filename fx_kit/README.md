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

## Ultis grandes de las Limited
`brisa_u.py`: huracán de Brisa, 260x300, 104 cuadros a 22 por segundo. Mismos tiempos de golpe que antes. Las skins conservan su lámina.

## Rareza (`rareza.js`)
Copia del bloque `RZ` de `index.html`. Cada categoría suma un solo escalón al golpe final: SR ulti chica, SSR mediana y chispas, UR completa y una onda, LR columna de luz, Limited grietas, Limited Plus segunda onda y destello. Sin fondos, rayos ni sellos (se probaron y no gustaron).
- Freya, Bridget, Lana, Astra y Aurora: `SZ=260,300 python3 limited_u.py garra brigid lana astra ovillo` (260x300, 88 cuadros a 20 por segundo; `orilla` deshace el borde). Las skins siguen con su lamina propia.
- `claude.js`: tambor de 6 balas de Claude (heroe de temporada). Se incrusta al final de `index.html`. Numeros en `CLB`. Con 3 balas hay combos (mejor contra uno); la Andanada le pega a todos, sin combos (mejor contra 3). Dano por turno con 1, 2 y 3 enemigos: Rider 8.9, 12.3, 16.0; Claude combos 11.0, 14.2, 16.6; Andanada 9.3, 14.3, 20.4. En automatico elige sola (`clMejor`).
- `temporada.js`: pantalla Temporada (barra en el mástil). Números en `SSN`: 1 punto por etapa y por piso de la Torre, 5 por heroína distinta, 1,000 para ganar a la heroína. Se incrusta después de `claude.js`.
- `claude_fx.py` + `claude_dib.py`: efectos de Claude con el acabado de este kit (las referencias que mando el usuario: Rappenem y similares). **No usar trazos delgados de luz**: esa version no le gusto. Piezas nuevas: `hongo` (humo con textura, lumbre abajo y rayos rojos), `nube` (explosion de muchas bolas), `hoyo` (hoyo negro de oro con disco inclinado), `doble` (remolino de dos colores), galeon fantasma (`g_u`). 1 pixel de lamina = 1 pixel del juego.
- `claude_pon.py`: mete `claude.js` y `temporada.js` en `index.html` y guarda el arte con su huella en el nombre (`cl_f_7d6ad8.webp`). **Nunca reemplaces una imagen con el mismo nombre**: el celular guarda la vieja unos minutos y la mezcla con el código nuevo.
