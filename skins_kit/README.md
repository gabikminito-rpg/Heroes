# Skins dibujadas por código
## `lana_luna/` · Lana "Dulces sueños" (premio del piso 30 de la Torre Hardcore)
Es la Lana original vestida: usa sus mismos cuadros (`a/nl_lana_*.webp`), no una figura nueva.
- `seg.py`: separa cada cuadro por color. `track.py`: sigue cabeza, vestido, oveja y cayado. `viste.py`: repinta la ropa y pega los accesorios. Ver: `python3 viste.py ver a "[0,8,20]" 2 3`.
- `exporta_figura.py` → `a/ln_luna_*.webp`. `exporta_fx.py` → `a/px_lana_luna_*.webp`.
- `GAN` en `viste.py`: posición del cayado puesta a mano donde el video original lo corta o lo deforma. `BOL`: lo mismo con la bolita del ataque.
- `lana.py` y `anim.py`: paleta y piezas (luna, moño, oveja) que usan `viste.py` y `fx.py`. `fx.py`: efectos (`a` luna creciente, `s` canción de cuna, `u` contar ovejas).
- `skin.json`: lo que va en `SKINA.lana.luna` de `index.html` (`lk` = piso de Hardcore que la desbloquea, `nm`/`ds` = nombres y textos de sus ataques).
