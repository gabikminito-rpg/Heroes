# Titanes: heroínas gigantes chibi dibujadas por código
Copiar esta carpeta a `/home/claude/titan` (los scripts usan esa ruta) y crear `/home/claude/titan/juego/a`.
- `rig_<h>.py`: el cuerpo articulado. `an_<h>.py`: sus movimientos (ent, idle, a1, a2/cub, ult, furia, ko).
- `chibi/rigc.py`: lo vuelve Titán Chibi (cabeza grande, ojos encendidos). `chibi/animc.py`: ajustes de movimientos.
- Ver poses: `python3 chibi/tirac.py rider idle:0 a1:8,15 ult:30` → `/tmp/v/ch.png`.
- Exportar: `python3 chibi/exporta.py rider` → `juego/a/tt_rider_*.webp` y `juego/meta.json`. `chibi/piezas.py`: katanas, tambores, alas, lanzas, tajos y tomos. `chibi/arenas.py`: fondos. `chibi/icono.py`: ícono del modo.
- Los tajos salen del tajo de fuego de Rider (`tajo_r.py`): nacen chicos y crecen.

En `index.html` todo empieza en `/* ===== TITANES`:
- `TTK` (lista), `TTD` (textos, truco, ataques), `TMD` (tomos), `TTG` (medidas), `ttMove` (qué hace en su turno), `ttAct` (golpes y efectos), `ttTake` (trucos al recibir daño), `tmUse` (tomos en batalla).
- Dificultad: `TTHP` y `TTAT` (vida y ataque por nivel 1 a 5, un renglón por cada grupo de 3 titanes). Son fijos, no suben con la etapa.
- Guardado: `s.tit` (victorias del día y por titán) y `s.tomo` (nivel, páginas y si está puesto).

## Lana, Freya (garra) y Astra
- `chibi/nuevas.py`: los 3 dibujos completos (`NU[h](parte,**q)`). `chibi/an_nuevas.py`: sus movimientos (`ANN`). Ver poses: `python3 chibi/tiran.py lana a1:0,15,18 ult:20 /tmp/v/x.png`.
- `chibi/piezas_n.py`: ovejas, notas, llamas de rabia, picos de roca, tajo de lava, rueda y estrellas, meteoro y sus tomos (se suman a `piezas.json`). `chibi/exporta.py lana,garra,astra` saca las hojas.
- Trucos en `ttTake` (ovejas `e.ov`, rabia `e.rb`) y `ttUse`/`ttMark` (marca de Astra `e.mks`). Tomos: `tmUse`, `tmMul`, `tmHit`.

## Medir la dificultad
`python3 titanes_kit/mide.py "p='b3,c,f',KS=['lana','garra','astra'],LV=[1,5],modos=(0,1),reps=3"` juega las peleas sin dibujar con los perfiles de `enemigos_kit/balance/medir.py` (modo 0 = AUTO, 1 = usando el truco). `TTML` ajusta vida y ataque de cada titán.

## Las otras 72 heroínas (`todas/`)
Un solo motor dibuja y mueve a las 72; cada una pone su ficha, su truco, sus ataques, su arena y su tomo.
- Dibujo: `mot.py` (lienzo), `cuerpo.py` (cara, pelo, brazos), `titan.py` (arma la figura), `g_lr/ur/ssr/sr.py` (ficha y piezas de cada heroína). Ver: `python3 todas/fotos72.py id,id salida.png columnas`.
- Movimiento: `mov.py` (26 estilos compartidos) y `an.json` (cuáles usa cada una). Exportar hojas: `python3 todas/expo.py id,id` → `juego/a/` y `meta.json`.
- `piezas.py` (proyectiles, símbolos, gigantes, portadas y caritas), `arenas.py` y `arenas2.py` (72 fondos), `ola.py` (la ola). Lo que salga en `juego/a` se copia a `a/`.
- Juego: `tt72_datos.js` (textos y números), `tt72_motor.js` (trucos y ataques), `tt72_lista.js` (cuándo despierta cada una, vida y la pantalla con todas), `tt72_tomos.js` (tomos). **No se edita ese bloque en `index.html`**: se cambia aquí y se corre `sh todas/junta.sh`, que lo vuelve a meter sobre el `index.html` de `origin/main` (o `python3 todas/integra.py index.html` para meterlo en el actual).
- Dificultad: `node todas/mide72.js 0 1 1 su` juega contra cada una con el equipo del capítulo donde despierta; `calibra.js` ajusta y deja los números en `mult.json`.
- Pruebas: `node todas/prueba_tomos.js 0 1 3` usa los 72 tomos y revisa que hagan lo que dicen. Fotos: `foto.js`, `foto_menu.js`, `foto_tomo.js`.
