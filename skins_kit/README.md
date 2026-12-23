# Skins dibujadas por código
## `lana_luna/` · Lana "Dulces sueños" (premio del piso 30 de la Torre Hardcore)
Es la Lana original vestida: usa sus mismos cuadros (`a/nl_lana_*.webp`), no una figura nueva.
- `seg.py`: separa cada cuadro por color. `track.py`: sigue cabeza, vestido, oveja y cayado. `viste.py`: repinta la ropa y pega los accesorios. Ver: `python3 viste.py ver a "[0,8,20]" 2 3`.
- `exporta_figura.py` → `a/ln_luna_*.webp`. `exporta_fx.py` → `a/px_lana_luna_*.webp`.
- `GAN` en `viste.py`: posición del cayado puesta a mano donde el video original lo corta o lo deforma. `BOL`: lo mismo con la bolita del ataque.
- `lana.py` y `anim.py`: paleta y piezas (luna, moño, oveja) que usan `viste.py` y `fx.py`. `fx.py`: efectos (`a` luna creciente, `s` canción de cuna, `u` contar ovejas).
- `skin.json`: lo que va en `SKINA.lana.luna` de `index.html` (`lk` = piso de Hardcore que la desbloquea, `nm`/`ds` = nombres y textos de sus ataques).
## `limited/` · skins de las Limited (mismo método: sus cuadros originales vestidos)
Aprobadas: Mary "Eclipse", Brisa "Capitana del cielo", Astra "Reina del sol", Freya "Dragona de magma", Aurora "Truco o trato", Bridget "Rosa escarlata". `<id>.py` = diseño sobre el cuadro 0 de reposo.
- `vt.py`: máscaras por color, rampas de luz, zonas y piezas en la rejilla del pixel. `hojas.py`: hojas para revisar.
- **Freya (lista):** `gtrack.py`/`gnorm.py` siguen la cabeza, `garra2.py` viste cada cuadro (cuernos, cola con flama, lava), `garra_fx.py a|s|u` hace los efectos con `fx_kit` y `exporta.py garra` saca `a/gr_magma_*.webp`.
- En `index.html`: `SKINA.garra.magma`, `VSI.garra`, `VBG.magma`, `VAN.brasas`, `VSP.garra` y los `VX px_garra_magma_*`. Fondo de ficha: `garra_magma` en `fichas_kit/r7.py`.
- **Brisa (lista):** `btrack.py`/`bnorm.py` siguen gorra (con giro) y torso, `brisa2.py` viste (el fajín sigue el filo del saco cuadro por cuadro), `brisa_fx.py a|s|u` y `exporta.py brisa` -> `a/br_cielo_*.webp`. Fondo `brisa_cielo` en `fichas_kit/r7.py`, `VBG.cielo`, `VAN.plumas`.
- `gv.py <id> <skin> "Nombre" durA durS durU`: graba el video de Vestidor + pelea y saca hojas de revisión (necesita `_t.html` de pruebas y el servidor local).
- Ojo: si cambia el ancho del cuadro hay que poner `cA`,`cS`,`cU` (columnas de cada hoja) en `SKINA`; reposo siempre en una sola fila. Un efecto de otro tamaño que el original lleva su propio `V('px_<id>_<skin>_x',...)`.
- **Astra (lista):** `astrack.py`, `astrk2.py`, `astrk3.py` (cabeza por el broche, punta del cetro con puntos a mano), `astra2.py` viste, `astra_fx.py a|s|u|w` (w = alas de fuego, `px_alas_astra_sol`), `exporta.py astra` -> `a/as_sol_*.webp`.
- `fxbase.py` = arranque común de los efectos; `mete_skin.py` = mete una skin nueva en `index.html` (SKINA, VSI, VBG, VAN, VSP, VX, FHP) desde un dict.
- **Aurora (lista):** `ovtrack.py` (cabeza y bola), `ovillo2.py` viste, `ovillo_fx.py a|s|u`, `exporta.py ovillo` -> `a/ov_truco_*.webp`.
- **Bridget (lista):** `bgtrack.py` (cabeza, línea del florete, moño), `brigid2.py` viste, `brigid_fx.py a|s|u`, `exporta.py brigid` -> `a/bg_rosa_*.webp`.
- **Mary (lista):** `mary2.py` (reposo y ataque), `mary3.py` (hoja de su pose de habilidad/ulti, `ub` en SKINA), `exporta_mary.py`, `mary_fx.py a|s|b|u` (reusa `fx_kit/mr.py` con paleta de eclipse).
