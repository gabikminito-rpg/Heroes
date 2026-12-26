# Skins de animalitos (27 heroínas con movimiento)

Clave de la skin en el juego: `animal`. Archivos: `a/an_<id>_*.webp` (cuadros y retrato), `a/px_<id>_animal_*.webp` (efectos), `a/fh_<id>_animal.webp` (ficha), `a/an_peluches.webp` (peluches del Vestidor).

**Limpieza terminada (23 dic 2026); cómo se hizo y comandos en `RELEVO.md`.**

- `cuadros/`: los diseños (a1..a5), el seguimiento de la cabeza (`pista.py`), las colas (`colas.py`), las reglas por heroína (`reglas.py`) y `saca.py`, que viste todos los cuadros y guarda las hojas con sus medidas.
- `efectos/`: `peluche.py` hace la cabeza gigante de cada animal; `fxa.py` son las piezas y `fxs.py` la lista de efectos de cada una (`python3 fxs.py id s,u`).
- `juego/`: `arma.py` junta medidas y copia las láminas a `a/`; `mete_animal.py` mete todo a `index.html` una sola vez; `fondos_an.js` son los escenarios y `vestidor_an.js` las fichas del Vestidor.
- `pruebas/`: corre el `index.html` real en Node sin navegador y saca fotos (`node batalla.js kiko`, `node vest.js kiko`, `node humo.js 0 1`). Necesita `jsdom` y `@napi-rs/canvas`.

`cuadros/` corre desde su propia carpeta (`rutas.py`; datos en `cuadros/datos/`). `efectos/` también usa rutas propias (sale a `efectos/sal_fx/`). `pruebas/` y `monta.sh` todavía apuntan a `/home/claude/heroes` y `/home/claude/w`.

## 25 dic 2026: gorrito, colita y ropa tenida (version actual)

Gabriel vio el traje completo muy pixeleado. Ahora el cuerpo es el dibujo ORIGINAL: `cuadros/motor3.py` solo le cambia el color a su ropa (cada punto conserva su luz) y le pone la capucha y la cola de `motor2.py`. Ajustes por heroina en `cuadros/tinte.py`.
Orden: `./todas.sh`, `python3 ../efectos/peluche.py`, `python3 retratos.py`, `python3 sastreria.py`, `python3 pon.py`. El efecto de caritas sobre el cuerpo se probo y lo descarto.
