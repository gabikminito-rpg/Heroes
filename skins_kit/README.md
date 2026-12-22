# Skins dibujadas por código
## `lana_luna/` · Lana "Dulces sueños" (premio del piso 30 de la Torre Hardcore)
- `lana.py`: la figura, pieza por pieza (pelo, cara, vestido, cayado, oveja). `python3 lana.py` hace una vista en /tmp/t/L0.png.
- `anim.py`: reposo, ataque, habilidad y ulti a 20 cuadros por segundo. Ver: `python3 anim.py ver a 0,10,25 2 3`.
- `fx.py`: efectos (`a` luna creciente, `s` canción de cuna, `u` contar ovejas). Ver: `python3 fx.py ver u 18,38,60 2 3`.
- `exporta.py`: hojas en `a/ln_luna_*.webp` y `a/px_lana_luna_*.webp`, y medidas en `skin.json` (van en `SKINA.lana.luna`).
- En `index.html`: `SKINA` (`lk` = piso de Hardcore que la desbloquea, `nm`/`ds` = nombres y textos de sus ataques), `VSI`, `VBG.luna`, `VSP.lana`.
