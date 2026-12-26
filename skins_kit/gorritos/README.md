# Gorritos: Frutas y postres (27) y Monstruitos (27)
Las 54 heroinas sin animalito. Frutas ya esta en el juego; Monstruitos se integro el 25 dic 2026. disenos.py: gorro, cola, colores y efecto de cada una. Sobre el cuadro 0 de reposo; falta seguir la cabeza en todos los cuadros y hacer los efectos.

## Orden para una coleccion nueva
`pista.py` (cabezas) → `ajustes.py` + `lam.py` (revisar) → `saca.py` (hojas en `sal/`) → `ligero.py` (`sal_l/`, 256 colores, mitad de peso; es lo que va al juego) → `efectos.py` → `retratos.py` → `juego/pon.py` (copia a `a/` y escribe index.html, se puede repetir). `rev.py` arma laminas desde las hojas ya guardadas. La tienda esta en `fx_kit/telas.js` (`SASC`).

## Monstruitos
`fija.py` pone a mano la cabeza donde el rastreo falla (chispa, lupa, arcana, bigotes, claude). `efectos_m.py` son sus efectos (`sal_fx/`). Claude lleva hojas extra (e, g, v, b) y `claude_lam.py` hace su calavera y sus balas de hueso (`a/cl_M*.webp`, `datos/claude_m.json`). `retratos.py monstruo` saca retratos, fichas y la lamina de la tienda.

## Descripciones
El texto propio de cada skin (`ds`) solo cuenta el golpe; el efecto extra se le suma solo desde `SKEF` (lo llenan `fx_kit/estados.js` y `estados2.js`). No escribirlo en `textos.py`.
