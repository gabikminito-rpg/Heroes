# Equipo: El taller
6 espacios (w arma, h casco, c traje, g guantes, b botas, a accesorio), 60 piezas en 10 sets, nivel 15.
- Todo vive en `index.html`: busca `EQUIPO: 6 espacios` (piezas, atributos, botín), `eqVal` (Lo mejor), `eqStart/eqTake/eqHit/eqAft/eqAct/eqTurn` (bonos en pelea) y `LAY.m_tal` (pantalla).
- `motor.js`, `motor2.js`, `taller.js`, `taller.css`: copia de lo que se metió, solo de referencia.
- Números: `EQT` bonos de set, `EQV/EQVA/EQRG` atributo principal, `EQR` atributos extra, `EQDR` qué set suelta cada modo.
- Iconos: `a/eq_iconos.webp` (24 px, 6 columnas x 10 sets), hechos con `ico.py`/`mk.py`.
- La partida vieja se convierte sola en `eqMig` (s.eqv=2).
- Dificultad: `enemigos_kit/balance/medir.py` ya viste 6 piezas.

## v3: principal que cambia y Metas
- `EQMN`: qué atributo principal puede salir en traje, guantes, botas y accesorio (se guarda en `it.m`). Arma = Ataque y casco = Vida, siempre. Las piezas de antes no tienen `m` y conservan Aguante, Crítico y Rapidez.
- `EQRES=0`: la Resistencia a efectos ya está hecha, pero no sale hasta que los enemigos del capítulo 20 tengan efectos. Al ponerlos: `EQRES=1`.
- `EQMT` escalones de la Meta por papel (at, he, ta), `eqMetas/eqTip` y `NUA.tmt` (ventana con todos los números).
- `eqMig3` sube las tiradas de Crítico viejas a la medida nueva (s.eqv=3).

## El Museo
- En `index.html` todo está en el bloque `EL MUSEO` (prefijo `mz`, y `mp` para Mandar a hacer). `MZD` jefes, trucos y golpes; `MZE/MZH/MZA` a qué etapa equivale cada dificultad y ajuste de vida y golpe; `MZR` rarezas; `MZW` poder recomendado; `MZV/MZX/MZP/MZN` vueltas por día, tope, vueltas por pedido y piezas por vuelta. Se guarda en `s.mus`.
- Dibujos: `enemigos_kit/museo/`. `villanos.py` los 10 jefes, `mov.py` sus movimientos (`python3 mov.py exporta` saca `a/mu_*.webp` y `jefes.json`, que va en `MZG`), `salon.py` el fondo, `museo.py` los monstruos que no se usaron.
- Medir: `museo(g,set,nivel)` en `enemigos_kit/balance/modos/pelea.js`.
- Falta: quitar las piezas de los otros modos y los efectos de los enemigos (con `EQRES=1`).
