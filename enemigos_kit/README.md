# Enemigos y jefes dibujados por código (capítulos 7 a 20)
- `motor.py`: motor de los enemigos (idle, caminar y ataque; contorno, patas, partículas). `motorg.py`: el mismo, con lienzo grande para jefes.
- `c07.py` … `c20.py`: los 40 enemigos por capítulo. `jefes.py` y `jefes2.py`: los 14 jefes.
- Ver: `python3 ver.py salida.png c07` · jefes: `python3 verj.py i` o `python3 verj.py a 0 7`.
- Exportar todo a `../a/sl_<nombre>_<i|w|a>.webp` y `meta.json`: `python3 exporta.py` (correr dentro de esta carpeta).
- `entradas.py`: entrada (60 cuadros) y ulti (45 cuadros, golpe en el 25) de cada jefe. Exportar: `python3 exporta_jefes.py` → `../a/b_<jefe>_<in|idle|a1|ult>.webp` y `jefes.json`.
- En `index.html`: `CHNM`/`CHNB` (medidas), `CHD` (qué sale en cada capítulo), `BGT` (tinte de los fondos), `DGS.b_*` (jefes: título, frase, ulti, medidas).

## Para agregar capítulos (21 en adelante) sin tocar los anteriores
1. Fondo: otra entrada en `BGN` (y su tinte en `BGT`, mismo orden) y el nombre en `REG`.
2. Enemigos: medidas con `Object.assign(SLM,…)` y `Object.assign(SLB,…)`, y qué sale en `CHD[21]={k:[…],m:'…',e:'…'}` (sin `e` = mezcla).
3. Jefe: `DGS.b_nombre={…}`, `DGST[210]='b_nombre'`; élites de mezcla en `DGEL`. Nombre en `BOSSN`.
4. Mapa: subir `MAPN`.

# Capítulos 21 a 40 (`cap21_40/`)
Correr todo dentro de `enemigos_kit/cap21_40/`. No depende de los archivos de 7 a 20.
- Fondos: `fe.py` (motor), `f21.py`, `f27.py`, `f31.py`, `f36.py` (escenas). `python3 exf.py` → `a/bgc_21..40.webp` y `bgn.json`.
- Enemigos: `motor.py`, `e21.py` (21 a 28) y `e30.py` (30 a 40), 56 en total. Ver: `python3 ver2.py salida.png e30`.
- Jefes: `motorj.py` (motor), `j21.py` (21 a 30), `j31.py` (31 a 40) con idle, a1, a2 y ult; `ent.py` = una entrada distinta por jefe (72 cuadros). Ver: `python3 verj.py salida.png j31 j40` y `python3 vere.py salida.png j40`.
- Exportar: `python3 exporta40.py [enem|jefes]` → hojas en `a/`, `enem.json` y `jefes.json`.
- `integra40.py`: con esto se armó `index.html` (parte del commit 2c9be52). Solo de referencia: correrlo de nuevo borra lo que se haya cambiado después.
- En `index.html`: `REG`, `BOSSN`, `BGN`, `C40M`/`C40B`, `CHD[21..40]`, `DGS.b_*` (`tl.c` = colores del título), `DGST`, `DGEL`, `MAPN=40`.

# Capítulos 41 a 60 (`cap41_60/`)
Correr todo dentro de `enemigos_kit/cap41_60/`. No depende de las carpetas anteriores.
- Fondos: `fe.py` y `ut.py` (motor), `g41.py`, `g47.py`, `g53.py` (escenas). `python3 exf.py` → `a/bgc_41..60.webp` y `bgn.json`.
- Enemigos: `motor.py`, `e41.py` (41 a 48) y `e50.py` (50 a 60), 56 en total. Ver: `python3 ver2.py salida.png e50`.
- Jefes: `motorj.py` y `utj.py` (motor), `j41.py`, `j47.py`, `j51.py`, `j56.py`; `ent.py` = una entrada distinta por jefe. Ver: `python3 verj.py salida.png j56 j60` y `python3 vere.py salida.png j60`.
- Exportar: `python3 exporta60.py [enem|jefes]` → hojas en `a/`, `enem.json` y `jefes.json`.
- `integra60.py`: con esto se armó `index.html` (parte del commit 9c072d8). Solo de referencia: correrlo de nuevo borra lo que se haya cambiado después.
- Mezclas: 43, 46, 49, 52, 55 y 58. En `index.html`: `C60M`/`C60B`, `CHD[41..60]`, `MAPN=60`; `fmt` llega hasta `an`.

# Torre Hardcore (`hardcore/`)
- `jtorre.py`: LA TORRE VIVA, jefe final del piso 30 (idle, a1, a2, ult y entrada). Usa el motor de `cap41_60`. Ver: `python3 jtorre.py salida.png idle|ult|in`. Exportar: `python3 exporta.py` → `a/b_viva_*.webp` y `jefe.json`.
- Ojo: `b_torre` es otro jefe (capítulo 17); este es `b_viva`.
- En `index.html`: `HCF` (jefes, mecánicas y vida de cada piso), `HCM` (textos e íconos de las mecánicas), `HCX` (fuerza de cada mecánica, ronda de la fusión, rondas máximas).

## Balance

Todo se mueve con los números de `ENE` en `index.html`:

- `DFO`: cuántas etapas más adelante pelean Normal (+45) y Difícil (+95).
- `cv`: capítulos 1 a 3 (etapas 1 a 30) suben como siempre; de la 31 a la 600 cada vez más despacio. `h` vida, `a` daño, `g` oro, `d` vida de mazmorras y horda: más alto = sube más.
- `aj`: ajuste por tramos `[etapa, cuánto]`. `h` vida: los capítulos 1 y 2 van rápidos (2 a 5 rondas) y del 4 al 35 sube un poco por el equipo de 6 piezas. `a` golpe: más suave hasta la etapa 36.
- `lv`: todas las heroínas llegan a nivel 60 con oro (+1 de tope por copia, hasta 70). Del nivel 36 en adelante cada nivel cuesta bastante más, para que el 60 llegue ya cerca del final de la campaña.
- `ofl`: cuánto oro se gana sin estar conectado.
- Tramos del evento de jefes: `EVTR`.

Para medir:

- `python3 enemigos_kit/balance/medir.py`: hasta qué etapa llega cada equipo.
- `python3 enemigos_kit/balance/inicio.py 4 14`: un jugador nuevo; dice rondas y segundos de cada etapa.
- `python3 enemigos_kit/balance/todo.py`: capítulos 20 a 60 con todo lo que da fuerza (nivel, copias, equipo, reliquias, laboratorio, Colección, títulos, tomos). Los títulos ganados suman todos a la vez.
- `python3 enemigos_kit/balance/jugador.py casual 60 12`: un jugador de prueba juega 60 días a 12 peleas por día, con todos los modos.

Al agregar algo que dé fuerza (tomos, etc.), correr los dos y, si queda fácil, subir `h`.

Torre, Hardcore, Titanes, Jefes de la semana y Cruzada, con todos los bonos y sin navegador (Node + jsdom):

- `node enemigos_kit/balance/modos/medir.js torre "c20 LR,c60 LIM" 2` (también `hardcore`, `titanes`, `jefes`, `cruzada`, `mazmorras`). Los equipos por capítulo están en `modos/perfiles.js`.
- Hasta dónde debe llegar cada quien: Torre piso 90 en el capítulo 10, 150 en el 20, 200 en el 30, 250 en el 40, 280 en el 50 y 300 en el 60. Hardcore 1 a 10 entre los capítulos 15 y 40; del 11 al 30, después del 60.
- Torre: `TWHP` (vida), `TWPW` (poder que se recomienda) y `TWDU` (golpe en los duelos). Hardcore: el tercer número de `HCF`.

## Guía, lecciones y Libreta (en `index.html`)

- `UNL`: en qué etapa se abre cada cosa, repartido del capítulo 1 al 30 (Gabriel pidió que no salga todo en los primeros 5). `UNLN`: el nombre que sale al ganar. `UNL0`/`s.ug`: lo que ya tenía abierto quien jugaba antes; no se le cierra.
- `CPS3`: heroína a elegir al terminar los capítulos 40, 50 y 60. `ttU`: los titanes se abren de 3 en 3.
- `TUT`: guía principal, de la 1-1 a la 2-1. Es paso a paso y con manita.
- `LEC`: una lección corta por cada cosa que se abre después (`n` = etapa) y otras que salen cuando ya te sirven (`on`): copias, mejorar, fusionar, reforjar, reliquias, tomos, pisos malditos...
- `LIB`: la Libreta de Pip, todo el juego explicado. Se abre en Ajustes y con el `?` de cada pantalla (`t`).
- **Al agregar un modo o sistema:** ponerlo en `UNL`, `UNLN`, `LEC` y `LIB`.

## Estrellas, libros y efectos (balance)

- `HBAL` (fx_kit/estrellas.js): empareja lo que pega cada heroína en peleas por turnos. Medido con las 81 en la misma pelea. Al agregar una heroína, medirla y ponerla ahí.
- `ENE.aj.h` (vida) y `ENE.aj.k` (tope de golpe desde el capítulo 20). El daño ya va topado: subir `aj.a` no cambia nada.
- `EFN` (fx_kit/estados.js y estados2.js): números de los efectos. `ENP` y `ENJ`: qué pone cada enemigo y jefe por tramo de 10 capítulos.
- Cruzada: un capítulo por día (`c.fin`). `CRA` golpe de los clones, `CRV` vida.
- En `modos/perfiles.js`, `e` son estrellas y `h` el nivel de habilidades.
