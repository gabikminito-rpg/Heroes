# Cruzada: mini cabezonas y clones oscuros

- `datos.py`: un renglón por heroína (pelo, ropa, gorro, arma). **Heroína nueva = agregar su renglón aquí.**
- `lib.py` pelo, gorros, cuerpos y caras; `armas.py` lo que traen en la mano; `hacer.py` arma los 6 cuadros y el clon.
- `ros.json`: lista de heroínas con arte (id, nombre, color). Actualizarla al agregar una.
- `python3 exporta.py` escribe `a/mini_l.webp` (heroínas) y `a/mini_o.webp` (clones). Celda 52x52, piso en y=45, cuadros: reposo, respira, parpadeo, agachada, ataque, dolor. Imprime el orden en `idx.json`; ese orden va en `MNI`/`MNT` de `index.html`.
- Las rutas de `hacer.py` y `exporta.py` apuntan a `/tmp/g/...`: cambiarlas si se corre en otro lado.
- En `index.html` todo está en el bloque `v-cru`. Balance: `CRHK` (vida), `CRA` (golpe por etapa), `CRV` (vida por etapa), `crRec` (poder por nivel). `simula.py` juega cruzadas completas.
- Los ataques de los clones salen solos de `LMX`/`NSK` de cada heroína (`crKit`).
