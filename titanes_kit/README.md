# Titanes: heroínas gigantes chibi dibujadas por código
Copiar esta carpeta a `/home/claude/titan` (los scripts usan esa ruta) y crear `/home/claude/titan/juego/a`.
- `rig_<h>.py`: el cuerpo articulado. `an_<h>.py`: sus movimientos (ent, idle, a1, a2/cub, ult, furia, ko).
- `chibi/rigc.py`: lo vuelve Titán Chibi (cabeza grande, ojos encendidos). `chibi/animc.py`: ajustes de movimientos.
- Ver poses: `python3 chibi/tirac.py rider idle:0 a1:8,15 ult:30` → `/tmp/v/ch.png`.
- Exportar: `python3 chibi/exporta.py rider` → `juego/a/tt_rider_*.webp` y `juego/meta.json`. `chibi/piezas.py`: katanas, tambores, alas, lanzas, tajos y tomos. `chibi/arenas.py`: fondos. `chibi/icono.py`: ícono del modo.
- Los tajos salen del tajo de fuego de Rider (`tajo_r.py`): nacen chicos y crecen.

En `index.html` todo empieza en `/* ===== TITANES`:
- `TTK` (lista), `TTD` (textos, truco, ataques), `TMD` (tomos), `TTG` (medidas), `ttMove` (qué hace en su turno), `ttAct` (golpes y efectos), `ttTake` (trucos al recibir daño), `tmUse` (tomos en batalla).
- Dificultad: `TTHP` y `TTAT` (vida y ataque por nivel 1 a 5). Son fijos, no suben con la etapa.
- Guardado: `s.tit` (victorias del día y por titán) y `s.tomo` (nivel, páginas y si está puesto).
