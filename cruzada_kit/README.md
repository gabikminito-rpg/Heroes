# Cruzada: mini cabezonas y clones oscuros

- `datos.py`: un renglón por heroína (pelo, ropa, gorro, arma). **Heroína nueva = agregar su renglón aquí.**
- `lib.py` pelo, gorros, cuerpos y caras; `armas.py` lo que traen en la mano; `hacer.py` arma los 6 cuadros y el clon.
- `ros.json`: lista de heroínas con arte (id, nombre, color). Actualizarla al agregar una.
- `python3 exporta.py` escribe `a/mini_l.webp` (heroínas) y `a/mini_o.webp` (clones). Celda 52x52, piso en y=45, cuadros: reposo, respira, parpadeo, agachada, ataque, dolor. Imprime el orden en `idx.json`; ese orden va en `MNI`/`MNT` de `index.html`.
- Las rutas de `hacer.py` y `exporta.py` apuntan a `/tmp/g/...`: cambiarlas si se corre en otro lado.
- `python3 cruzada_kit/mapas.py` dibuja los mapas por código: `a/crm_1..4.webp` (240x470, sin niebla), las piezas `a/crp_*.png` y `mapas.json` con el lugar de cada etapa. Un mapa nuevo = otra llamada a `valle(...)` o `islas(...)` con su paleta y otro renglón en `CRMP` de `index.html`.
- En `index.html` todo está en el bloque `v-cru`. Cada capítulo son 10 etapas (capitana en la 5, jefa en la 10), cofres en 3, 6, 9 y 10, prestadas en 1, 4 y 7. La niebla la pinta `crFog` en el momento. Balance: `CRPQ` (poder que pide), `CRV` (vida), `CRA` (golpe), `CREM`/`CRCF` (premios), `CRHEAL` (cura del cofre); cada capítulo sube .4 de nivel (9% de poder). `CRBN` sube la vida y el golpe de los clones por lo que el poder no cuenta (sets, reliquias, laboratorio, tomos); se mide con `enemigos_kit/balance/modos/medir.js cruzada`. `simula.py` juega capítulos completos.
- Los ataques de los clones salen solos de `LMX`/`NSK` de cada heroína (`crKit`).
